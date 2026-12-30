"""Static contracts for Alice overlays and shared profile content."""
from collections import Counter
from datetime import date, timedelta
from fractions import Fraction
from itertools import product
from pathlib import Path
import csv
import re
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
TOOL = ROOT / "tools/deploy"
CORE = ROOT / "TGC"
sys.path[:0] = [str(TOOL), str(CORE / "tools")]

from deploy_tgc import (ALICE_CATALOG, ALICE_PROFILES, EXTENDER_CATALOGS, component_descriptor,
                        descriptor_values, load_catalog, payload_sources, selected_components)
import check_industry_contracts as industry
from lib_1966_campaign import EXTENSION, ORIGINAL, RECOVER, validate_campaign
from lib_1966_parser import parse_script, scalar, walk
from lib_1966_runtime import RuntimeInventory, Source

AID_PATH = "events/CountryAid.txt"
CHUNNEL_PATH = "events/Canals Construction.txt"
LOCALE_PATH = "localisation/tgc_alice_event_options.csv"
FACTORY_TRIGGER = "tgc_state_has_completed_factory"
FACTORY_PATH = f"scripted triggers/{FACTORY_TRIGGER}.txt"
FACTORY_EVENTS = {"events/GERFlavor.txt": ("200049", 1),
                  "events/LiberalRevolutions.txt": ("10150", 7)}
OVERLAY_PATHS = {AID_PATH, CHUNNEL_PATH, LOCALE_PATH, FACTORY_PATH, *FACTORY_EVENTS}
AID_PAGES = dict(zip(("100013", "100003", "100005", "100007", "100009"),
                     ("100014", "100015", "100016", "100017", "100018")))


def nodes(source):
    data = source if isinstance(source, bytes) else source.read_bytes()
    return parse_script(data.decode("latin-1"),
                        file="<generated payload>" if isinstance(source, bytes) else str(source)).nodes


def shape(items):
    return [(n.keyword, n.operator, shape(n.children) if n.is_group else n.value) for n in items]


def options(event):
    return [n for n in event.children if n.keyword == "option"]


def effects(option):
    return [n for n in option.children if n.keyword not in {"name", "ai_chance"}]


def child(parent, key):
    item, = (n for n in parent.children if n.keyword == key)
    return item


def ai_condition(node, funds):
    if node.keyword == "not":
        return not any(ai_condition(n, funds) for n in node.children)
    if node.keyword != "check_variable" or scalar(node, "which") != "total_chunnel_funds":
        raise AssertionError(f"Unexpected Chunnel condition: {node.start}")
    # Alice compiles a single '=' on this numeric trigger to >=.
    value = child(node, "value")
    if value.operator != "=":
        raise AssertionError(f"Unexpected Chunnel comparison: {value.start}")
    return funds >= int(value.value)


def weight(option, funds):
    ai = next((n for n in option.children if n.keyword == "ai_chance"), None)
    if ai is None:
        return 0
    result = int(scalar(ai, "factor"))
    for mod in (n for n in ai.children if n.keyword == "modifier"):
        if all(ai_condition(n, funds) for n in mod.children if n.keyword != "factor"):
            result *= int(scalar(mod, "factor"))
    return result


class AliceProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")[:-1]
        cls.inventories = {}
        # The transaction tests exercise the real scanning, staging and link checks.
        with patch("deploy_tgc.snapshot"):
            for profile in ("core", "core+1966", *EXTENDER_CATALOGS, *ALICE_PROFILES):
                filename = ALICE_CATALOG if profile in ALICE_PROFILES else EXTENDER_CATALOGS.get(
                    profile, "components.json"
                )
                catalog = load_catalog(TOOL / filename)
                component_files = {}
                for component in selected_components(catalog, profile, ()):
                    component_files.update(payload_sources(ROOT, component, tracked, catalog))
                    descriptor = component_descriptor(ROOT, component, catalog, tracked)
                    if profile in ALICE_PROFILES:
                        cls.assert_alice_descriptor(profile, descriptor)
                cls.inventories[profile] = component_files

        cls.original = {}
        cls.adapted = {}
        for name in (AID_PATH, CHUNNEL_PATH):
            cls.original.update((scalar(n, "id"), n) for n in nodes(CORE / name))
            cls.adapted.update((scalar(n, "id"), n) for n in nodes(cls.inventories["core+alice"][name]))

    @staticmethod
    def assert_alice_descriptor(profile, descriptor):
        text = descriptor.decode("utf-8")
        cid = ALICE_PROFILES[profile]
        core_text = (ROOT / "TGC.mod").read_text(encoding="utf-8")
        assert descriptor_values(text, "path") == [f"mod/{cid}"]
        assert descriptor_values(text, "user_dir") == [cid]
        assert descriptor_values(text, "replace_path") == descriptor_values(core_text, "replace_path")
        assert not descriptor_values(text, "load") and "dependencies" not in text

    def test_industry_profiles(self):
        matrix = ROOT / "docs/industry_0712"
        with (matrix / "Decisioni.tsv").open(encoding="utf-8") as source:
            rows = list(csv.DictReader(source, delimiter="\t"))
        with (matrix / "Parametri.tsv").open(encoding="utf-8") as source:
            params = list(csv.DictReader(source, delimiter="\t"))
        self.assertEqual(len(rows), 89)
        self.assertEqual(len(self.inventories), 6)
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                timeline = "1966" in profile
                tech = nodes(files["technologies/industry_tech.txt"])
                inventions = list(nodes(files["inventions/industry_inventions.txt"]))
                if timeline:
                    inventions.extend(nodes(files["inventions/NEW_industry_inventions.txt"]))
                areas = Counter(scalar(t, "area") for t in tech)
                self.assertEqual(len(areas), 5)
                self.assertEqual(set(areas.values()), {12 if timeline else 7})
                self.assertEqual(len(inventions), 176 if timeline else 146)
                ids = {n.key: n for n in [*tech, *inventions]}
                self.assertEqual(len(ids), len(tech) + len(inventions))
                for row in rows:
                    old, key = row["ID_attuale"], row["ID_proposto"]
                    if old != key:
                        self.assertNotIn(old, ids)
                    if row["scelta"] in ("accorpare", "ritirare"):
                        continue
                    self.assertEqual(key in ids, timeline or row["profilo"] == "entrambi", key)
                    if key not in ids:
                        continue
                    if row["tipo"] == "T":
                        self.assertEqual(scalar(ids[key], "cost"), row["RP"])
                        self.assertEqual(scalar(ids[key], "year"), row["anno_min"])
                    elif not row["chance"].startswith("base"):
                        chance = child(ids[key], "chance")
                        self.assertEqual(scalar(chance, "base"), row["chance"].split()[0])
                        actual = [(scalar(m, "factor"), m.children[1].value if m.children[1].key == "invention"
                                   else m.children[1].key) for m in chance.children if m.key == "modifier"]
                        self.assertEqual(actual, re.findall(r"\+(\d+) (\w+)", row["chance"]), key)
                totals = Counter()
                for source in [*tech, *(child(i, "effect") for i in inventions)]:
                    for item in source.children:
                        if item.key in ("factory_output", "factory_throughput", "factory_input", "cost"):
                            totals[item.key] += Fraction(item.value)
                        elif item.key in ("rgo_size", "rgo_goods_output"):
                            for entry in item.children:
                                totals[item.key, entry.key] += Fraction(entry.value)
                self.assertEqual(totals["cost"], 1836000 if timeline else 536000)
                self.assertEqual(totals["factory_output"], Fraction("0.30") if timeline else 0)
                self.assertEqual(totals["factory_throughput"], Fraction("1.77" if timeline else "1.39"))
                self.assertEqual(totals["factory_input"], Fraction("-0.015") if timeline else 0)
                for good in ("coal", "iron", "sulphur"):
                    self.assertEqual(totals["rgo_size", good], Fraction("1.25"))
                self.assertEqual(totals["rgo_goods_output", "cotton"], Fraction("0.95"))
                self.assertEqual(totals["rgo_goods_output", "precious_metal"], Fraction("1.05"))
                self.assertEqual(totals["rgo_size", "precious_metal"], 0)
                self.assertEqual(scalar(child(ids["nylon"], "limit"), "year"), "1936")
                self.assertNotIn("first_railroads", [n.key for n in nodes(files["history/countries/LSK - Alaska.txt"])])
                rail, = (n for n in nodes(files["common/buildings.txt"]) if n.key == "railroad")
                config = {r["campo"]: r["proposto"] for r in params if r["destinazione"] == "railroad"
                          and r["profilo"] == ("Timeline" if timeline else "Core")}
                for field in ("max_level", "movement_cost", "infrastructure"):
                    self.assertEqual(Fraction(scalar(rail, field)), Fraction(config[field]))
                gfx = nodes(files["interface/province_interface.gfx"])
                strip, = (n for n in walk(gfx) if n.keyword == "spritetype"
                          and scalar(n, "name") == "GFX_province_infra_strip")
                self.assertEqual(int(scalar(strip, "noofframes")), int(config["max_level"]) + 1)
                continents = {n.key: n for n in nodes(files["map/continent.txt"])}
                island, = (n for n in walk(nodes(files["map/terrain.txt"])) if n.key == "caribbean_island")
                areas = "north_america south_america east_indies south_africa australia_new_zealand".split()
                for field, value in (("mine_rgo_size", 1), ("farm_rgo_size", Fraction(1, 2))):
                    self.assertEqual(Fraction(scalar(island, field)), -value)
                    for key in areas:
                        self.assertEqual(Fraction(scalar(continents[key], field)), value)

    def test_industry_engine_contracts(self):
        for profile, files in self.inventories.items():
            tech = nodes(files["technologies/industry_tech.txt"])
            inventions = list(nodes(files["inventions/industry_inventions.txt"]))
            if "1966" in profile:
                inventions.extend(nodes(files["inventions/NEW_industry_inventions.txt"]))
            items = list(industry.assignments(tech, inventions))
            self.assertIn(("invention_contents", "walkable_cities", "chance"),
                          {(ctx, key, field.keyword) for ctx, key, field in items})
            specific = [(key, g.key, Fraction(g.value)) for ctx, key, field in items
                        if ctx == "technology_contents" and field.keyword == industry.TARGET
                        for g in field.children]
            expected = [("numerically_controlled_machining", "machine_parts", Fraction("0.05")),
                        ("high_temperature_alloys", "steel", Fraction("0.10"))] if "1966" in profile else []
            self.assertCountEqual(specific, expected, profile)
            historical = list(industry.diagnose(items, "7a0d9023"))
            self.assertCountEqual([label.split()[-1] for kind, label, _ in historical if kind == "FAIL"],
                                  [key for key, _, _ in expected])
            self.assertIn(("DISCARD", "inv_effect.factory_goods_input alite", "S"), historical)
            self.assertIn(("DISCARD", "inv_effect.factory_goods_input alite", "S"),
                          list(industry.diagnose(items, "adopted")))
            for column in ("native", "adopted"):
                self.assertFalse([x for x in industry.diagnose(items, column) if x[0] == "FAIL"], profile)

    def test_industry_parser_is_not_a_functional_verdict(self):
        defs = "technology_contents\ninv_effect\n factory_goods_throughput group inv member\n"
        items = list(industry.assignments(nodes(b"probe = { factory_goods_throughput = { steel = 0.1 } }"), []))
        self.assertEqual(industry.declaration(defs, "inv_effect", industry.TARGET), "declared")
        self.assertEqual(list(industry.diagnose(items, "adopted", defs))[0][2], "absent")
        defs = defs.replace("inv_effect", " factory_goods_throughput group tech member\ninv_effect")
        self.assertEqual(list(industry.diagnose(items, "7a0d9023", defs))[0][0], "FAIL")
        self.assertEqual(list(industry.diagnose(items, "adopted", defs)), [])
        discarded = defs.replace("tech member", "tech discard")
        self.assertEqual(list(industry.diagnose(items, "adopted", discarded))[0][2], "discard")
        errors = "unexpected value key steel found on line 1 of file technology file\nInvalid unit type factory_goods_throughput"
        self.assertEqual(sum(r[0] == "FAIL" for r in industry.diagnose(items, "adopted", defs, errors)), 2)

    def test_industry_handover(self):
        design = (ROOT / "docs/technology_design.md").read_text(encoding="utf-8")
        backlog = (ROOT / "docs/rebaseline_backlog.md").read_text(encoding="utf-8")
        for anchor, title in (("lezione0713b", "PLAUSIBILITÀ STORICA E CONFORMITÀ PROGETTUALE"),
                              ("lezione0715a", "CONFORMITÀ FUNZIONALE E CONTRATTI DEI MOTORI")):
            self.assertIn(f'name="{anchor}"', design)
            self.assertIn("LEZIONE METODOLOGICA — " + title, design)
            self.assertIn(f"technology_design.md#{anchor}", backlog)
        self.assertIn("campo × contesto × motore × percorso applicativo", design)

    def test_industry_artwork(self):
        core = {n.key for n in nodes(self.inventories["core"]["technologies/industry_tech.txt"])}
        for profile, files in self.inventories.items():
            timeline = "1966" in profile
            technologies = nodes(files["technologies/industry_tech.txt"])
            self.assertEqual(len(technologies), 60 if timeline else 35)
            roots = {}
            for key in files:
                if key.startswith("gfx/pictures/tech/"):
                    stem, _, ext = key.lower().rpartition(".")
                    if ext in ("dds", "tga", "png"):
                        roots.setdefault(stem, []).append(key)
            images = set()
            for tech in technologies:
                with self.subTest(profile=profile, technology=tech.key):
                    stem = "gfx/pictures/tech/" + tech.key
                    candidates = roots.get(stem, [])
                    self.assertEqual(len(candidates), 1, candidates)
                    path = candidates[0]
                    self.assertEqual(path, stem + (".dds" if tech.key in core else ".tga"))
                    data = files[path].read_bytes()
                    self.assertNotIn(data, images)
                    images.add(data)
                    if path.endswith(".dds"):
                        self.assertEqual(data[:4], b"DDS ")
                        self.assertEqual(int.from_bytes(data[12:16], "little"), 185)
                        self.assertEqual(int.from_bytes(data[16:20], "little"), 165)
                    else:
                        self.assertTrue(timeline and path.endswith(".tga"))
                        self.assertIn(data[2], (2, 10))
                        self.assertEqual(int.from_bytes(data[12:14], "little"), 165)
                        self.assertEqual(int.from_bytes(data[14:16], "little"), 185)
                        self.assertEqual(data[16], 24)
            strip = files["gfx/interface/province_infra_strip.dds"].read_bytes()
            width = 440 if timeline else 280
            self.assertEqual(strip[:4], b"DDS ")
            self.assertEqual(int.from_bytes(strip[12:16], "little"), 32)
            self.assertEqual(int.from_bytes(strip[16:20], "little"), width)
            self.assertEqual(int.from_bytes(strip[88:92], "little"), 32)
            self.assertEqual(len(strip), 128 + width * 32 * 4)
            cells = {b"".join(strip[128+4*(width*y+x):128+4*(width*y+x+40)]
                              for y in range(32)) for x in range(0, width, 40)}
            self.assertEqual(len(cells), width // 40)

    def test_industry_invention_windows(self):
        with (ROOT / "docs/industry_0712/Cronologia.tsv").open(encoding="utf-8") as source:
            rows = list(csv.DictReader(source, delimiter="\t"))
        self.assertEqual(len(rows), 176)
        self.assertEqual(len({r["ID"] for r in rows}), 176)
        for profile, files in self.inventories.items():
            timeline = "1966" in profile
            active = {r["ID"]: r for r in rows if timeline or r["profilo"] == "entrambi"}
            actual = list(nodes(files["inventions/industry_inventions.txt"]))
            if timeline:
                actual.extend(nodes(files["inventions/NEW_industry_inventions.txt"]))
            self.assertCountEqual([n.key for n in actual], list(active))
            for n in actual:
                row = active[n.key]
                with self.subTest(profile=profile, invention=n.key):
                    for key in ("limit", "chance"):
                        expected = parse_script(row[key]).nodes
                        self.assertEqual(shape(child(n, key).children), shape(expected))
                    for item in walk(child(n, "chance").children):
                        if item.keyword in ("factor", "base"):
                            self.assertEqual(Fraction(item.value).denominator, 1)
                    self.assertIn(row["classe"], list("ABCDEF"))
                    self.assertTrue(row["motivazione"].strip())

    def test_industry_paid_recipients(self):
        files = self.inventories["core"]
        checked = 0
        for filename in ("China", "UncivFlavor", "Economics"):
            for decision in nodes(files[f"decisions/{filename}.txt"])[0].children:
                if decision.key not in ("establish_the_kaiping_tramway", "establish_the_egyptian_railways") and not (
                        filename == "Economics" and decision.key.startswith("commodity_production_in_")
                        and decision.key != "commodity_production_in_new_zealand"):
                    continue
                checked += 1
                gate = child(decision, "allow").children[-1]
                relay = child(child(decision, "effect"), "random_owned")
                limit = child(relay, "limit")
                self.assertEqual(scalar(limit, "is_capital"), "yes")
                self.assertEqual(shape((gate,)), shape(child(limit, "owner").children))
                award = child(relay, "owner")
                self.assertLess(int(scalar(award, "treasury")), 0)
                if filename == "Economics":
                    expected = [shape(n.children) for n in child(gate, "or").children]
                else:
                    capital = child(gate, "can_build_railway_in_capital") if filename == "China" else gate
                    self.assertEqual(shape(capital.children), shape(child(award, "build_railway_in_capital").children))
                    expected = [shape(child(gate, "any_owned_province").children)] if filename == "China" else []
                actual = [shape(child(n, "limit").children) for n in award.children
                          if n.keyword == "random_owned" and scalar(child(n, "limit"), "province_id")]
                self.assertEqual(actual, expected)
        self.assertEqual(checked, 7)


    def test_railway_activation_precedes_all_increments(self):
        # V1: 3.04 can reset national capacity to one on activation during reload.
        # This checks script placement. Engine order and persistence require a runtime probe.
        chain = "first_railroads industrial_railroads the_iron_horse commercial_railroads arteries_of_commerce autobahn".split()
        base = "experimental_railroad early_railroad iron_railroad steel_railroad integral_rail_system limited_access_roads".split()
        extra = ("high_ways_free_ways interstate_roads national_highway_system arterial_logistics_planning "
                 "containerized_freight_networks integrated_freight_corridors").split()
        parsed = {}
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                techs, inventions, awards = [], [], []
                for path, source in files.items():
                    kind = path.split("/")[0]
                    if kind not in ("technologies", "inventions") or not path.endswith(".txt"):
                        continue
                    if source not in parsed:
                        parsed[source] = nodes(source)
                    for item in parsed[source]:
                        if kind == "technologies" and scalar(item, "area") == "tech_infrastructure":
                            techs.append(item.keyword)
                            if item.keyword == base[0]:
                                self.assertIn("railroad", [n.value for n in item.children
                                                           if n.keyword == "activate_building"])
                            elif item.keyword in extra and "1966" in profile:
                                self.assertEqual(scalar(item, "max_railroad"), "1")
                        if kind == "inventions" and item.keyword in chain:
                            inventions.append(item)
                        for field in walk(item.children):
                            if field.keyword == "max_railroad" or (
                                    field.keyword == "activate_building" and field.value == "railroad"):
                                awards.append((kind, item.keyword, field.keyword, field.value))
                later = extra if "1966" in profile else []
                self.assertEqual(techs, base + (later or extra[:1]))
                self.assertEqual([inv.keyword for inv in inventions], chain)
                expected = [("technologies", base[0], "activate_building", "railroad")]
                expected.extend(("technologies", name, "max_railroad", "1") for name in later)
                expected.extend(("inventions", name, "max_railroad", "1") for name in chain[1:])
                self.assertCountEqual(awards, expected)
                for i, inv in enumerate(inventions):
                    sections = {n.keyword: n for n in inv.children}
                    self.assertEqual(scalar(sections["limit"], base[i]), "1")
                    if i:
                        self.assertEqual(scalar(sections["effect"], "max_railroad"), "1")
                        self.assertIn(chain[i - 1], [n.value for n in walk(sections["chance"].children)
                                                     if n.keyword == "invention"])
                    else:
                        self.assertFalse(sections["effect"].children)
                reform, = (n for n in walk(nodes(files["common/issues.txt"])) if n.keyword == "yes_transport_improv")
                steps = [n for n in walk(reform.children) if n.keyword in (
                    "can_build_railway_in_capital", "activate_technology", "build_railway_in_capital")]
                self.assertEqual([n.keyword for n in steps], [
                    "can_build_railway_in_capital", "activate_technology", "build_railway_in_capital"])
                self.assertEqual(steps[1].value, base[0])
                for check in (steps[0], steps[2]):
                    self.assertEqual(scalar(check, "in_whole_capital_state"), "yes")
                    self.assertEqual(scalar(check, "limit_to_world_greatest_level"), "yes")

    def test_six_profiles_carry_safe_recaps_and_share_the_nominal_dates(self):
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                timeline = profile.endswith("+1966")
                sources = {
                    rel: Source(rel, source.relative_to(ROOT).as_posix(), profile, "context")
                    for rel, source in files.items()
                    if isinstance(source, Path)
                }
                dates = validate_campaign(RuntimeInventory(sources, [], [], []), timeline=timeline,
                                          alice=profile in ALICE_PROFILES)
                self.assertEqual(dates["original_milestone"], date(1936, 1, 1))
                self.assertEqual(dates["extension_milestone"], date(1976, 1, 1) if timeline else None)
                self.assertEqual(files["common/defines.lua"], CORE / "common/defines.lua")
                self.assertEqual(files["decisions/00_Setup.txt"], CORE / "decisions/00_Setup.txt")
                self.assertEqual(files["interface/backend.gui"], CORE / "interface/backend.gui")
                self.assertNotRegex(files["interface/backend.gui"].read_text(), r"The World in (1966|2000)")
                # A delimiter-free record can shift the legacy lookup for later files.
                for rel, source in files.items():
                    if rel.startswith("localisation/") and rel.endswith(".csv"):
                        for number, line in enumerate(source.read_bytes().splitlines(), 1):
                            self.assertIn(b";", line, f"{rel}:{number}")
                keys = set()
                for rel in ("localisation/tgc_campaign_milestones.csv",
                            "localisation/tgc_extension_milestone.csv"):
                    if rel in files:
                        header, *rows = (line.split(";") for line in
                                         files[rel].read_text(encoding="cp1252").splitlines())
                        for row in rows:
                            self.assertEqual(len(row), len(header), row[0])
                            self.assertTrue(row[header.index("ENGLISH")], row[0])
                            self.assertTrue(row[header.index("ITALIAN")], row[0])
                            self.assertFalse(row[header.index("SPANISH")], row[0])
                            self.assertNotIn(row[0], keys)
                            keys.add(row[0])
                for key in (ORIGINAL, EXTENSION):
                    for suffix in ("title", "desc", "text"):
                        self.assertEqual(key + "_" + suffix in keys, key == ORIGINAL or timeline)
                    for suffix in ("title", "desc"):
                        self.assertNotIn(key + "_notice_" + suffix, keys)
                self.assertIn(RECOVER + "_title", keys)
                self.assertIn(RECOVER + "_desc", keys)

    def test_baroda_orders_of_battle_use_each_countrys_own_recruits(self):
        expected = {
            "BER": ("Beroda", "1295", "Beroda", ["1st Baroda", "2nd Baroda", "3rd Baroda"]),
            "MAI": ("Idar", "1294", "Patan", ["1st Patan", "2nd Patan"]),
            "RPP": ("Rajpipla", "1292", "Rajkot", ["1st Rajkot"]),
            "SUR": ("Dharampur", "1296", "Surat", []),
        }
        for profile, files in self.inventories.items():
            india = {n.key: n for n in nodes(files["history/pops/1836.1.1/India.txt"])}
            defines = files["common/defines.lua"].read_bytes()
            minimum, step = (int(re.search(rb"\b" + key + rb"\s*=\s*(\d+)\b", defines)[1])
                             for key in (b"POP_MIN_SIZE_FOR_REGIMENT", b"POP_SIZE_PER_REGIMENT"))
            for tag, (country, home, province, names) in expected.items():
                with self.subTest(profile=profile, tag=tag):
                    history = nodes(files[f"history/countries/{tag} - {country}.txt"])
                    land = nodes(files[f"history/provinces/india/{home} - {province}.txt"])
                    listed = [(n.keyword, n.value) for n in land if not n.is_group]
                    self.assertIn(("owner", tag), listed)
                    self.assertIn(("controller", tag), listed)
                    self.assertIn(("add_core", tag), listed)
                    references = [n.value for n in walk(history) if n.keyword == "oob"]
                    filename = f"{tag}_oob.txt"
                    if not names:
                        self.assertFalse(references)
                        self.assertNotIn(f"history/units/{filename}", files)
                        continue
                    self.assertEqual(references, [filename])
                    army, = nodes(files[f"history/units/{filename}"])
                    self.assertEqual(army.keyword, "army")
                    self.assertEqual(scalar(army, "location"), home)
                    regiments = [n for n in army.children if n.keyword == "regiment"]
                    self.assertEqual([(scalar(n, "name"), scalar(n, "type"), scalar(n, "home"))
                                      for n in regiments],
                                     [(name, "irregular", home) for name in names])
                    soldiers = [int(scalar(n, "size")) for n in india[home].children if n.keyword == "soldiers"]
                    self.assertGreaterEqual(sum(size // step + 1 for size in soldiers if size >= minimum),
                                            len(regiments))

    def test_profiles_publish_only_the_expected_changes(self):
        for profile in ("core", "core+1966", *EXTENDER_CATALOGS):
            files = self.inventories[profile]
            self.assertEqual(files[AID_PATH], CORE / AID_PATH)
            self.assertEqual(files[CHUNNEL_PATH], CORE / CHUNNEL_PATH)
            self.assertNotIn(LOCALE_PATH, files)
        for alice, shared in (("core+alice", "core"), ("core+alice+1966", "core+1966")):
            actual, baseline = self.inventories[alice], self.inventories[shared]
            changed = {name for name, src in actual.items() if baseline.get(name) != src}
            recaps = {"decisions/TGC_Campaign_Milestones.txt", "events/TGC_Campaign_Milestones.txt"}
            if alice.endswith("+1966"):
                recaps.add("events/TGC_Extension_Milestone.txt")
            self.assertEqual(changed, OVERLAY_PATHS | recaps | {"map/default.map"})
            self.assertEqual(actual.keys(), baseline.keys() | {LOCALE_PATH, FACTORY_PATH})
            self.assertIn(f'../mod/{ALICE_PROFILES[alice]}/map/definition.csv'.encode(), actual["map/default.map"])
            self.assertEqual(actual["map/definition.csv"], baseline["map/definition.csv"])

    def test_cultural_progression_in_effective_profiles(self):
        def series(group, key):
            return [Fraction(scalar(n, key) or "0") for n in group]

        path = "technologies/culture_tech.txt"
        shared = "inventions/culture_inventions.txt"
        extra = "inventions/NEW_culture_inventions.txt"
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                timeline = "1966" in profile
                layer = ROOT / "TGC_Timeline_1966" if timeline else CORE
                self.assertEqual(files[path], layer / path)
                self.assertEqual(files[shared], CORE / shared)
                self.assertEqual(extra in files, timeline)
                tiers = 12 if timeline else 7
                groups = {}
                for tech in nodes(files[path]):
                    groups.setdefault(scalar(tech, "area"), []).append(tech)
                self.assertEqual(list(groups), ["aesthetics", "philosophy", "social_thought",
                                                "political_thought", "psychology"])
                self.assertEqual([len(g) for g in groups.values()], [tiers] * 5)
                self.assertEqual(1 + sum(series(groups["philosophy"], "increase_research")),
                                 10 if timeline else Fraction(13, 2))
                self.assertEqual(series(groups["social_thought"], "education_efficiency"),
                                 [Fraction(x, 100) for x in (5, 10, 10, 10, 10, 10, 20, 10, 20, 20, 10, 10)[:tiers]])
                self.assertEqual(groups["social_thought"][6].key, "social_psychology")
                shared_inv = {n.key: n for n in nodes(files[shared])}
                self.assertIn("experimental_social_psychology", shared_inv)
                self.assertNotIn("social_psychology", shared_inv)
                self.assertEqual(shape(child(shared_inv["scholarships"], "limit").children),
                                 [("social_science", "=", "1")])
                if not timeline:
                    continue
                self.assertEqual(files[extra], layer / extra)
                psychology = groups["psychology"][7:]
                self.assertEqual(series(psychology, "regular_experience_level"), [10, 10, 10, 10, 0])
                self.assertEqual(series(psychology, "reinforce_rate"), [Fraction(1, 10)] * 3 + [0, 0])
                late = nodes(files[extra])
                self.assertEqual(len(late), 42)
                self.assertEqual([n.key for n in late[-3:]],
                                 ["art_deco", "documentary_photography", "general_systems_theory"])
                self.assertFalse({"research_points_modifier", "increase_research", "factory_output"}
                                 & {n.keyword for n in walk([*psychology, *late])})
                by_id = {n.key: n for n in late}
                self.assertEqual(len(by_id), len(late))
                for name in ("human_rights_movements", "human_rights_organizations"):
                    self.assertEqual(scalar(by_id[name], "political_reform_desire"), "0.05")
                self.assertEqual(scalar(by_id["national_tv_networks"], "core_pop_consciousness_modifier"), "0.01")
                self.assertEqual(series(groups["political_thought"][7:], "max_national_focus"), [1] * 5)
                rewards = [child(n, "effect") for n in late if n.key.endswith("_program")]
                self.assertEqual(len(rewards), 12)
                self.assertEqual(len({tuple(shape(n.children)) for n in rewards}), 12)

    def test_university_investment_and_unmodified_state_limits(self):
        for profile, files in self.inventories.items():
            timeline = '1966' in profile
            cap = 8 if timeline else 6
            with self.subTest(profile=profile):
                uni, = (n for n in nodes(files['common/buildings.txt']) if n.keyword == 'university')
                for k, v in [('max_level', str(cap)), ('one_per_state', 'yes'), ('time', '800'),
                             ('cost', '15000'), ('research_points_modifier', '0.002')]:
                    self.assertEqual(scalar(uni, k), v)
                self.assertEqual({n.key: int(n.value) for n in child(uni, 'goods_cost').children},
                                 dict(steel=30, lumber=90, cement=90, paper=20))
                unlocks = [n.key for n in nodes(files['technologies/culture_tech.txt'])
                           if any((v.keyword, v.value) in [('activate_building', 'university'),
                                                          ('max_university', '1')] for v in n.children)]
                self.assertEqual(unlocks, ['malthusian_thought', 'positivism', 'functionalism', 'biologism',
                                           'social_science', 'social_alienation', 'universal_education',
                                           'universal_civic_schooling'][:cap])
                gfx = files['interface/province_interface.gfx'].read_bytes().split(b'GFX_province_university_strip')
                self.assertEqual(len(gfx), 2)
                self.assertIn(f'noOfFrames = {cap + 1}'.encode(), gfx[1][:120])
                path = 'gfx/interface/province_university_strip.dds'
                strip = files[path].read_bytes()
                width = (cap + 1) * 40
                self.assertEqual(strip[:4], b'DDS ')
                self.assertEqual(strip[84:88], b'DXT3')
                self.assertEqual(int.from_bytes(strip[12:16], 'little'), 32)
                self.assertEqual(int.from_bytes(strip[16:20], 'little'), width)
                self.assertEqual(len(strip), 128 + 32 * width)
                core = (CORE / path).read_bytes()
                for row in range(8):
                    start = 128 + row * width * 4
                    self.assertEqual(strip[start:start+1120], core[128+1120*row:1248+1120*row])

    def test_6200_requires_each_prerequisite_before_charging(self):
        event, = (n for n in nodes(CORE / 'events/BanksAndUniversities.txt') if scalar(n, 'id') == '6200')
        purchases = options(event)[1:]
        self.assertEqual(len(purchases), 6)
        for level, (tech, price) in enumerate(zip(
                ('malthusian_thought', 'positivism', 'functionalism', 'biologism', 'social_science', 'social_alienation'),
                (10000, 20000, 30000, 40000, 50000, 70000)), 1):
            item = purchases[level-1]
            self.assertEqual(scalar(item, 'university'), str(level))
            self.assertEqual(scalar(child(item, 'owner'), 'treasury'), str(-price))
            guards = child(item, 'ai_chance').children
            conditions = [shape(g.children) for g in guards if g.keyword == 'modifier']
            def veto(key, value):
                return [('factor', '=', '0'), ('owner', '=', [('not', '=', [(key, '=', value)])])]
            self.assertIn(veto(tech, '1'), conditions)
            if level > 1:
                self.assertIn(veto('money', str(price+10000)), conditions)
                self.assertEqual(scalar(item, 'remove_province_modifier'), f'uni_ai_{level-1}')
                self.assertIn([('factor', '=', '0'), ('not', '=', [
                    ('has_province_modifier', '=', f'uni_ai_{level-1}')])], conditions)


    def test_native_university_handoff_is_timeline_only(self):
        path = "events/TGC_University_Expansion.txt"
        base = "events/BanksAndUniversities.txt"
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                self.assertEqual(path in files, "1966" in profile)
                script = files[base].read_bytes()
                for tech in (b"universal_education", b"universal_civic_schooling"):
                    self.assertNotIn(tech, script)
                self.assertEqual(b"uni_ai_6" in script, "extender" not in profile)
        first, = (e for e in nodes(CORE / base) if scalar(e, "id") == "6200")
        self.assertEqual(len(options(first)), 7)
        late, = nodes(self.inventories["core+1966"][path])
        self.assertEqual((late.keyword, scalar(late, "id")), ("province_event", "6204"))
        for e in (first, late):
            self.assertIn(("not", "=", [("has_global_flag", "=", "project_alice")]),
                          shape(child(e, "trigger").children))
        self.assertEqual(shape(child(late, "mean_time_to_happen").children),
                         shape(child(first, "mean_time_to_happen").children))
        trigger = child(late, "trigger")
        self.assertEqual(scalar(trigger, "has_building"), "university")
        self.assertIn(("not", "=", [("has_province_modifier", "=", "university_cooldown")]),
                      shape(trigger.children))
        self.assertEqual(shape(child(trigger, "owner").children), [
            ("ai", "=", "yes"), ("civilized", "=", "yes"),
            ("universal_education", "=", "1"), ("money", "=", "100000")])
        branches = child(trigger, "or").children
        self.assertEqual([n.keyword for n in branches], ["and", "and"])
        self.assertEqual(shape(child(branches[1], "owner").children), [
            ("universal_civic_schooling", "=", "1"), ("money", "=", "120000")])
        refusal, seven, eight = options(late)
        self.assertEqual(shape(refusal.children), shape(options(first)[0].children))
        template = options(first)[5]
        for i, (choice, tech, price) in enumerate(((seven, "universal_education", 90000),
                                                   (eight, "universal_civic_schooling", 110000))):
            marker = f"uni_ai_{6+i}"
            self.assertEqual(scalar(branches[i], "has_province_modifier"), marker)
            self.assertEqual(scalar(child(branches[i], "not"), "has_province_modifier"), f"uni_ai_{7-i}")
            replacements = {"5": str(7+i), "uni_ai_4": marker, "uni_ai_5": "uni_ai_7",
                            "social_science": tech, "-50000": str(-price), "60000": str(price+10000)}

            def substitute(items):
                return [(replacements.get(key, key), op,
                         substitute(value) if isinstance(value, list) else replacements.get(value, value))
                        for key, op, value in items]

            expected = substitute(shape(template.children))
            if choice is eight:
                expected.remove(("add_province_modifier", "=", [
                    ("name", "=", "uni_ai_7"), ("duration", "=", "-1")]))
            self.assertEqual(shape(choice.children), expected)

    def test_supertankers_compensation_is_present_only_in_timeline_profiles(self):
        path = "inventions/NEW_navy_inventions.txt"
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                if "1966" not in profile:
                    self.assertNotIn(path, files)
                    continue
                self.assertEqual(files[path], ROOT / "TGC_Timeline_1966" / path)
                invention, = [node for node in nodes(files[path]) if node.key == "supertankers"]
                self.assertEqual(scalar(child(invention, "limit"), "sealift_doctrine"), "1")
                effect = child(invention, "effect")
                self.assertEqual(scalar(effect, "naval_attrition"), "-0.05")
                self.assertEqual(scalar(child(effect, "navy_base"), "default_organisation"), "2")
                self.assertIsNone(scalar(child(effect, "navy_base"), "naval_attrition"))

    def test_naval_grants_use_the_same_core_files_in_all_profiles(self):
        grant_counts = {
            "decisions/3_Clean-Up.txt": 59, "decisions/France.txt": 11,
            "decisions/SWE.txt": 1, "decisions/UncivFlavor.txt": 2,
            "events/China.txt": 7, "events/EIC.txt": 50,
            "decisions/JAP.txt": 16, "decisions/RUS.txt": 20,
        }
        for path, count in grant_counts.items():
            self.assertEqual(sum(node.key == "sub_unit" for node in walk(nodes(CORE / path))), count)
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                for path in (*grant_counts, "decisions/China.txt", "common/event_modifiers.txt",
                             "localisation/00_events_0090000.csv"):
                    self.assertEqual(files[path], CORE / path)

    def test_capture_chain_and_rebel_victories_use_core_scripts_in_all_profiles(self):
        paths = (
            "common/on_actions.txt", "common/rebel_types.txt", "events/MEXFlavor.txt",
            "events/Revolution_Event_Theocracy.txt", "events/USA_Minors.txt",
            "localisation/00_events_0040000.csv",
        )
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                for path in paths:
                    self.assertEqual(files[path], CORE / path)

    def test_amazon_region_has_unique_south_american_provinces_in_all_profiles(self):
        region_path = "map/region.txt"
        continent_path = "map/continent.txt"
        definition_path = "map/definition.csv"
        event_paths = ("events/BRZFlavor.txt", "events/Debug.txt")
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                for path in (region_path, continent_path, definition_path, *event_paths):
                    self.assertEqual(files[path], CORE / path)
                region, = (n for n in nodes(files[region_path]) if n.key == "THE_AMAZON_FOREST")
                south_america, = (n for n in nodes(files[continent_path]) if n.key == "south_america")
                provinces = [n.value for n in region.children]
                continental_ids = {n.value for n in child(south_america, "provinces").children}
                defined_ids = {
                    line.partition(";")[0]
                    for line in files[definition_path].read_text(encoding="latin-1").splitlines()
                }
                self.assertTrue(provinces)
                self.assertEqual(len(provinces), len(set(provinces)))
                self.assertLessEqual(set(provinces), continental_ids & defined_ids)
                self.assertTrue(set(provinces).isdisjoint({"1128", "1122", "1120", "1133"}))

    def test_unique_event_ids_option_limit_and_overlay_dependencies(self):
        new = set(AID_PAGES.values()) | {"37001"}
        self.assertEqual(self.adapted.keys(), self.original.keys() | new)
        ids = Counter()
        files = self.inventories["core+alice+1966"]
        for rel, path in files.items():
            if Path(rel).parent.as_posix() != "events" or Path(rel).suffix != ".txt":
                continue
            for event in nodes(path):
                if event.keyword not in {"country_event", "province_event"}:
                    continue
                event_id = scalar(event, "id", required=True)
                ids[event_id] += 1
                self.assertLessEqual(len(options(event)), 8, (rel, event_id))
        self.assertTrue(all(count == 1 for count in ids.values()))
        keys = Counter(
            line.partition(b";")[0].decode("latin-1")
            for rel, path in files.items()
            if Path(rel).parent.as_posix() == "localisation" and Path(rel).suffix == ".csv"
            for line in path.read_bytes().splitlines() if line
        )
        for ev in self.adapted.values():
            for n in walk(ev.children):
                if n.keyword == "country_event":
                    target = scalar(n, "id", required=True) if n.is_group else n.value
                    self.assertEqual(ids[target], 1, (n.start, target))
                if n.keyword in {"title", "desc", "name"} and n.value.startswith(("EVT", "TGC_ALICE_")):
                    self.assertEqual(keys[n.value], 1, (n.start, n.value))

    def test_country_aid_preserves_terminal_choices_and_routes_each_request(self):
        aid_navigation = """
            set_country_flag = tgc_alice_aid_page_donor
            FROM = { this_bounce = {
                if = { limit = { has_country_flag = tgc_alice_aid_page_donor } country_event = TARGET }
                any_defined_country = {
                    limit = { has_country_flag = tgc_alice_aid_page_donor } country_event = TARGET
                }
            } }
            clr_country_flag = tgc_alice_aid_page_donor
        """
        for event_id, target in AID_PAGES.items():
            original = options(self.original[event_id])
            first = options(self.adapted[event_id])
            page = self.adapted[target]
            second = options(page)
            self.assertEqual(shape(first[:-1] + second[1:]), shape(original))
            self.assertEqual(shape(second[:1]), shape(original[:1]))
            self.assertEqual(weight(first[-1], 0), 0)
            self.assertEqual(scalar(page, "allow_multiple_instances"), "yes")
            expected = parse_script(aid_navigation.replace("TARGET", target)).nodes
            self.assertEqual(shape(effects(first[-1])), shape(expected))
            self.assertEqual(scalar(page, "title"), scalar(self.original[event_id], "title"))
            self.assertEqual(scalar(page, "desc"), scalar(self.original[event_id], "desc"))

            # Alice's if handles self; any_defined_country visits every other
            # nation. Queue records capture primary/THIS by value before clearing.
            donor, requester_a, requester_b = "ENG", "FRA", "PRU"
            queued = []
            for requester in (requester_a, requester_b, donor):
                marked = {donor}
                candidates = [requester] + [n for n in (donor, requester_a, requester_b) if n != requester]
                queued.extend((target, primary, requester) for primary in candidates if primary in marked)
                marked.clear()
            self.assertEqual(queued, [(target, donor, n) for n in (requester_a, requester_b, donor)])
            self.assertEqual(len(set(queued)), 3)
            pending = set(queued)
            balances = Counter()
            requests = [(queued[1], second[3]), (queued[0], second[2]), (queued[2], second[0])]
            for event, option in requests:
                self.assertIn(event, pending)
                pending.remove(event)
                for effect in effects(option):
                    if effect.keyword == "treasury":
                        balances[event[1]] += int(effect.value)
                    else:
                        self.assertEqual(effect.keyword, "from")
                        self.assertTrue(all(n.keyword == "treasury" for n in effect.children))
                        balances[event[2]] += sum(int(n.value) for n in effect.children)
                self.assertNotIn(event, pending)  # A stale choice cannot execute again.
            step = int(scalar(original[1], "treasury")) * -1
            self.assertEqual(balances, {donor: -17 * step, requester_a: 8 * step, requester_b: 9 * step})
            self.assertFalse(pending)

    def test_factory_checks_are_scoped_and_cover_the_effective_factory_types(self):
        generic = b"has_factories = yes"
        predicate = f"test = {FACTORY_TRIGGER}".encode()
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                if profile not in ALICE_PROFILES:
                    self.assertNotIn(FACTORY_PATH, files)
                    for path in FACTORY_EVENTS:
                        self.assertEqual(files[path], CORE / path)
                    continue

                helper, = nodes(files[FACTORY_PATH])
                self.assertEqual(helper.key, FACTORY_TRIGGER)
                self.assertEqual(scalar(helper, "main_parameter"), "state")
                checks = child(helper, "or").children
                self.assertTrue(all(n.keyword == "has_building" for n in checks))
                factory_types = {n.key for n in nodes(files["common/buildings.txt"])
                                 if scalar(n, "type") == "factory"}
                self.assertTrue(factory_types)
                self.assertCountEqual([n.value for n in checks], factory_types)

                for path, (event_id, count) in FACTORY_EVENTS.items():
                    before = (CORE / path).read_bytes().replace(b"\r\n", b"\n")
                    after = files[path].read_bytes().replace(b"\r\n", b"\n")
                    self.assertEqual(before.count(generic), count)
                    self.assertEqual(after, before.replace(generic, predicate))
                    event, = (n for n in nodes(files[path]) if scalar(n, "id") == event_id)
                    state_contexts = [
                        child(n, "limit") if n.keyword == "random_state" else n
                        for n in walk(event.children)
                        if n.keyword in {"state_scope", "any_state", "random_state"}
                    ]
                    self.assertEqual(sum(scalar(n, "test") == FACTORY_TRIGGER
                                         for n in state_contexts), count)

    def test_chunnel_financing_times_construction_at_both_ends(self):
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                events = {scalar(n, "id"): n for n in nodes(files[CHUNNEL_PATH])}
                region, = (n for n in nodes(files["map/region.txt"]) if n.key == "ENG_300")
                self.assertEqual([n.value for n in region.children].count("301"), 1)
                sea, = (n for n in nodes(files["map/default.map"]) if n.key == "sea_starts")
                self.assertIn("2724", [n.value for n in sea.children])
                self.assertTrue(any(line.startswith(b"301;401;canal;2724;12;")
                                    for line in files["map/adjacencies.csv"].read_bytes().splitlines()))
                self.assertEqual(scalar(events["37002"], "is_triggered_only"), "yes")
                self.assertEqual(events["37002"].keyword, "province_event")
                self.assertEqual(effects(child(events["37002"], "option")), [])
                self.assertEqual(scalar(child(events["37000"], "trigger"), "has_country_flag"),
                                 "chunnel_pending_announcement")
                self.assertEqual(scalar(child(events["37000"], "immediate"), "clr_country_flag"),
                                 "chunnel_pending_announcement")
                self.assertEqual(effects(child(events["37000"], "option")), [])

                funded = ["36996", "36999"]
                if "37001" in events:
                    funded.append("37001")
                durations = set()
                whole_funding = []
                for event_id in funded:
                    for option in options(events[event_id]):
                        if scalar(option, "country_event") == "37001":
                            continue
                        gate = child(option, "eng_300")
                        self.assertEqual(shape(child(gate, "limit").children), [
                            ("province_id", "=", "301"),
                            ("has_global_flag", "=", "chunnel_under_discussion"),
                            ("not", "=", [("has_global_flag", "=", "chunnel_under_construction"),
                                          ("is_canal_enabled", "=", "12")]),
                        ])
                        financing = child(gate, "this")
                        self.assertEqual(scalar(financing, "set_global_flag"), "chunnel_under_construction")
                        self.assertEqual([n.value for n in financing.children if n.keyword == "clr_global_flag"],
                                         ["chunnel_under_discussion", "chunnel_offer_sent"])
                        rolls = child(financing, "random_list").children if event_id == "36999" else [financing]
                        lottery = []
                        for roll in rolls:
                            timer = child(child(roll, "2724"), "province_event")
                            days = scalar(timer, "days")
                            self.assertEqual(scalar(timer, "id"), "37002")
                            durations.add(int(days))
                            if event_id == "36999":
                                lottery.append((int(roll.key), int(days)))
                            for shore in ("301", "401"):
                                works = child(child(roll, shore), "add_province_modifier")
                                self.assertEqual(shape(works.children), [
                                    ("name", "=", "chunnel_construction"), ("duration", "=", days)
                                ])
                        if lottery:
                            whole_funding.append((int(scalar(financing, "treasury")), lottery))
                self.assertEqual(durations, set(range(1825, 5476, 365)))
                self.assertEqual(whole_funding, [
                    (-2000000, [(35, 2190), (30, 2555), (25, 2920), (5, 3285), (5, 3650)]),
                    (-1750000, [(30, 2190), (25, 2555), (25, 2920), (10, 3285), (10, 3650)]),
                    (-1500000, [(40, 3285), (15, 3650), (15, 2555), (15, 2920), (15, 2190)]),
                    (-1250000, [(30, 2920), (20, 3285), (20, 2555), (20, 3650), (10, 2190)]),
                    (-1000000, [(40, 3285), (35, 2920), (15, 3650), (5, 2190), (5, 2555)]),
                ])

    def test_chunnel_proposals_record_and_clear_only_original_parties(self):
        proposal = options(self.original["36988"])[0]
        negotiation, no_counterpart = [n for n in proposal.children if n.keyword == "eng_300"]
        partner = child(negotiation, "random_country")
        self.assertEqual(scalar(partner, "set_country_flag"), "chunnel_counterpart")
        self.assertEqual(scalar(child(partner, "this"), "set_country_flag"), "chunnel_proposer")
        self.assertEqual(scalar(child(partner, "this"), "prestige"), "5")
        self.assertIsNone(scalar(no_counterpart, "prestige"))
        self.assertEqual(scalar(partner, "country_event"), "36989")
        self.assertEqual(scalar(no_counterpart, "clr_global_flag"), "chunnel_under_discussion")
        for event_id, option_index, prestige in (("36991", 0, "-10"), ("36997", 1, "-10"), ("36998", 1, "5")):
            refusal = child(child(options(self.original[event_id])[option_index], "eng_300"), "this")
            self.assertEqual(scalar(refusal, "prestige"), prestige)
            self.assertEqual(scalar(refusal, "set_global_flag"), "chunnel_failed")
            self.assertCountEqual([n.value for n in refusal.children if n.keyword == "clr_global_flag"],
                                  ["chunnel_under_discussion", "chunnel_offer_sent"])
            for party in (refusal, child(refusal, "from")):
                self.assertCountEqual([n.value for n in party.children if n.keyword == "clr_country_flag"],
                                      ["chunnel_proposer", "chunnel_counterpart"])

    def test_chunnel_opening_and_recognition_after_territorial_changes(self):
        gate = child(child(self.original["37002"], "immediate"), "eng_300")
        self.assertEqual(shape(child(gate, "limit").children), [
            ("province_id", "=", "301"),
            ("has_global_flag", "=", "chunnel_under_construction"),
            ("not", "=", [("is_canal_enabled", "=", "12")]),
        ])
        self.assertEqual(scalar(gate, "enable_canal"), "12")
        self.assertEqual(shape([child(gate, coast) for coast in ("301", "401")]),
                         [(coast, "=", [("trade_goods", "=", "precious_goods")]) for coast in ("301", "401")])
        selectors = [n for n in gate.children if n.keyword == "random_country"]
        self.assertEqual([scalar(child(n, "limit"), "has_country_flag") for n in selectors],
                         ["chunnel_proposer", "chunnel_counterpart"])
        self.assertEqual(scalar(selectors[0], "set_global_flag"), "chunnel_recognition_paid")
        self.assertEqual(scalar(child(child(selectors[1], "limit"), "not"), "has_global_flag"),
                         "chunnel_recognition_paid")

        # The clocks model the persisted values traced in the two engines.
        # A territorial change removes both visible modifiers in the Alice case.
        start = date(1900, 1, 1)
        for days, engine, first, second, bilateral in product(
            range(1825, 5476, 365), ("3.04", "Alice"), ("P", "C", "third", None),
            ("P", "C", "third", None), (True, False)
        ):
            with self.subTest(engine=engine, days=days, owners=(first, second), bilateral=bilateral):
                due = start + timedelta(days=days)
                reload = start + timedelta(days=days // 2)
                restored_due = reload + (due - reload) if engine == "3.04" else due
                owners = {"301": first, "401": second}
                roles = {"chunnel_proposer": "P"}
                if bilateral:
                    roles["chunnel_counterpart"] = "C"
                opened = False
                recognition = []
                for now in (reload, restored_due - timedelta(days=1), restored_due, restored_due):
                    if now < restored_due or opened:
                        continue
                    opened = True
                    for selector in selectors:
                        limit = child(selector, "limit")
                        recipient = roles.get(scalar(limit, "has_country_flag"))
                        if recipient and any(owners[n.value] == recipient for n in child(limit, "or").children):
                            recognition.append((recipient, scalar(selector, "prestige"),
                                                scalar(selector, "set_country_flag")))
                            break
                    self.assertEqual(now, due)
                self.assertTrue(opened)
                recipient = "P" if "P" in owners.values() else "C" if bilateral and "C" in owners.values() else None
                self.assertEqual(recognition,
                                 [(recipient, "100", "chunnel_pending_announcement")] if recipient else [])

    def test_monthly_ghost_cleanup_marks_before_annexation_and_rearms_on_return(self):
        flag = "ghost_cleanup"
        marked = ("has_country_flag", "=", flag)
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                events = nodes(files["events/JANFlavor.txt"])
                start, = (n for n in events if scalar(n, "id") == "6210")
                monthly, = (n for n in events if scalar(n, "id") == "52")
                self.assertEqual(scalar(child(start, "trigger"), "tag"), "JAN")
                self.assertEqual(scalar(start, "fire_only_once"), "yes")
                self.assertEqual(scalar(monthly, "is_triggered_only"), "yes")
                calls = [(scalar(event, "id"), scalar(n, "days"))
                         for event in events for opt in options(event) for n in opt.children
                         if n.keyword == "country_event" and scalar(n, "id") == "52"]
                self.assertEqual(calls, [("6210", "0"), ("52", "30")])
                option = child(monthly, "option")
                self.assertEqual(scalar(child(option, "country_event"), "days"), "30")
                scopes = [n for n in option.children if any(v.value == flag for v in walk((n,)))]
                self.assertEqual(shape(scopes), [
                    ("any_country", "=", [
                        ("limit", "=", [
                            ("exists", "=", "no"), ("not", "=", [marked]),
                            ("or", "=", [("is_mobilised", "=", "yes"),
                                         ("total_amount_of_ships", "=", "1")])]),
                        ("set_country_flag", "=", flag), ("annex_to", "=", "JAN")]),
                    ("any_country", "=", [
                        ("limit", "=", [marked, ("exists", "=", "yes")]),
                        ("clr_country_flag", "=", flag)])])
                self.assertEqual(sum(n.value == flag for n in walk(events)), 4)

    def test_carrington_runs_once_independently_of_the_broadcaster(self):
        event_path = "events/NaturalDisasters.txt"
        daily_path = "events/JANFlavor.txt"
        for profile, files in self.inventories.items():
            with self.subTest(profile=profile):
                self.assertEqual(files[event_path], CORE / event_path)
                self.assertNotIn("decisions/Natural_Disasters.txt", files)
                daily, = (n for n in nodes(files[daily_path]) if scalar(n, "id") == "53")
                option = child(daily, "option")
                self.assertEqual(shape(child(option, "country_event").children),
                                 [("id", "=", "53"), ("days", "=", "1")])
                storm, = (n for n in option.children
                          if scalar(n, "set_global_flag") == "carrington_event_fired")
                self.assertEqual(storm.keyword, "random_owned")
                gate = child(child(storm, "limit"), "owner")
                self.assertEqual(shape(gate.children), [
                    ("year", "=", "1859"),
                    ("not", "=", [("year", "=", "1860"),
                                  ("has_global_flag", "=", "carrington_event_fired")]),
                    ("or", "=", [
                        ("and", "=", [("has_global_flag", "=", "project_alice"),
                                      ("month", "=", "9"), ("not", "=", [("month", "=", "10")])]),
                        ("and", "=", [("not", "=", [("has_global_flag", "=", "project_alice")]),
                                      ("month", "=", "8"), ("not", "=", [("month", "=", "9")])]),
                    ]),
                ])

                _, mark, affected, broadcaster = storm.children
                self.assertEqual([mark.keyword, affected.keyword, broadcaster.keyword],
                                 ["set_global_flag", "any_country", "random_country"])
                self.assertEqual(shape(child(affected, "limit").children), [
                    ("exists", "=", "yes"), ("early_railroad", "=", "1"),
                    ("invention", "=", "telegraph_coordination"),
                ])
                self.assertEqual(shape(child(affected, "add_country_modifier").children), [
                    ("name", "=", "magnetic_interference"), ("duration", "=", "60"),
                ])
                self.assertEqual(shape(child(broadcaster, "limit").children),
                                 [("exists", "=", "yes"), ("is_greater_power", "=", "yes")])
                self.assertEqual(scalar(broadcaster, "country_event"), "21501")

        event, = (n for n in nodes(CORE / event_path) if scalar(n, "id") == "21501")
        self.assertEqual(scalar(event, "is_triggered_only"), "yes")
        self.assertEqual(scalar(event, "news"), "yes")
        self.assertFalse(effects(child(event, "option")))
        self.assertFalse(any(n.keyword == "immediate" for n in event.children))

        for alice, marked, initially_eligible, great_power in product((False, True), repeat=4):
            with self.subTest(alice=alice, legacy_marked=marked,
                              initially_eligible=initially_eligible, great_power=great_power):
                fired = marked
                effects_dates, announcements = [], []
                start = date(1859, 8, 30)
                september = date(1859, 9, 1)
                for offset in range(402):
                    current = start + timedelta(days=offset)
                    month = current.month if alice else current.month - 1
                    expected_month = 9 if alice else 8
                    if fired or current.year != 1859 or month != expected_month:
                        continue
                    fired = True
                    if initially_eligible or current > september:
                        effects_dates.append(current)
                    if great_power:
                        announcements.append(current)
                self.assertEqual(effects_dates, [september] if initially_eligible and not marked else [])
                self.assertEqual(announcements, [september] if great_power and not marked else [])

    def test_chunnel_preserves_effects_and_normalized_weights(self):
        original = options(self.original["36996"])
        first, second = (options(self.adapted[event_id]) for event_id in ("36996", "37001"))
        self.assertEqual(shape(first[:-1] + second[1:]), shape(original))
        self.assertEqual(shape(effects(second[0])), shape(effects(original[0])))
        self.assertEqual(shape(effects(first[-1])), [("country_event", "=", "37001")])
        self.assertEqual(scalar(second[0], "name"), scalar(original[0], "name"))
        self.assertEqual(weight(second[0], 0), 0)
        for event_id in self.original.keys() - AID_PAGES.keys() - {"36996"}:
            self.assertEqual(shape([self.original[event_id]]), shape([self.adapted[event_id]]))

        set_funds = [int(scalar(child(child(o, "jan"), "set_variable"), "value"))
                     for o in options(self.original["36994"])]
        add_funds = [int(scalar(child(next(n for n in o.children if n.keyword == "jan"),
                                      "change_variable"), "value"))
                     for o in options(self.original["36995"])]
        pairs = list(product(set_funds, add_funds))
        self.assertEqual(len(pairs), 36)
        self.assertEqual({a + b for a, b in pairs}, set(range(10, 21)))
        for funds in [*(a + b for a, b in pairs), -1, 0, Fraction(19, 2), Fraction(23, 2), 21]:
            with self.subTest(funds=funds):
                raw = [weight(o, funds) for o in original]
                main = [weight(o, funds) for o in first]
                sub = [weight(o, funds) for o in second]
                self.assertEqual(main[-1], sum(raw[7:]))
                self.assertEqual(main[-1], sum(sub))
                self.assertGreater(sum(main), 0)
                distribution = [Fraction(w, sum(main)) for w in main[:-1]]
                distribution += [Fraction(main[-1], sum(main)) * Fraction(w, sum(sub)) for w in sub[1:]]
                self.assertEqual(distribution, [Fraction(w, sum(raw)) for w in raw])
