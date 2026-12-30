"""Report industrial field/context risks. Parser declarations cannot certify behavior."""
import argparse
import csv
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "TGC/tools"))
from lib_1966_parser import parse_script

MATRIX = ROOT / "docs/industry_0712"
TARGET = "factory_goods_throughput"


def table(name):
    with (MATRIX / name).open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def contracts():
    rows = table("Contratti.tsv")
    result = {(row["contesto"], row["campo"]): row for row in rows}
    if len(result) != len(rows):
        raise ValueError("Duplicate field/context")
    return result


def assignments(tech, inventions):
    selected = {row["ID_proposto"] for row in table("Decisioni.tsv")} | {"experimental_railroad"}
    timing = {row["ID"] for row in table("Cronologia.tsv")
              if any(row[key] != row[key + "0713"] for key in ("limit", "chance"))}
    for kind, entries in (("technology_contents", tech), ("invention_contents", inventions)):
        for entry in entries:
            for n in entry.children:
                context = "inv_effect" if kind == "invention_contents" and n.keyword == "effect" else kind
                for field in n.children if context == "inv_effect" else [n]:
                    changed_window = entry.key in timing and field.keyword in ("limit", "chance")
                    if entry.key in selected or changed_window or field.keyword in (TARGET, "factory_goods_input"):
                        yield context, entry.key, field


def declaration(defs, context, key):
    # Explicit groups only. Absence of other fields can reflect #base inheritance.
    section = None
    for line in defs.splitlines():
        if line and not line[0].isspace():
            section = line.split()[0]
        words = line.split()
        if section == context and words[:2] == [key, "group"]:
            return "discard" if "discard" in words else "declared"
    return "absent"


def diagnose(items, column, defs=None, log=""):
    register = contracts()
    for context, key, field in items:
        row = register.get((context, field.keyword))
        status = row[column] if row else "U"
        label = f"{context}.{field.keyword} {key}"
        if field.keyword == TARGET and defs is not None:
            action = declaration(defs, context, TARGET)
            if action != "declared":
                yield "FAIL", label, action
                continue
        if status != "V":
            yield {"N": "FAIL", "S": "DISCARD", "D": "DIFF", "P": "PARTIAL", "U": "UNKNOWN"}[status], label, status
    for line in log.splitlines():
        if re.search(r"Invalid unit type factory_goods_throughput\b|unexpected value key (machine_parts|steel) .*technology file", line, re.I):
            yield "FAIL", "scenario", line


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=["native", "adopted", "candidate"], required=True)
    parser.add_argument("--parser", type=Path, help="Matching Alice parser_defs.txt")
    parser.add_argument("--log", type=Path, help="Matching scenario_errors.txt")
    parser.add_argument("--timeline", action="store_true")
    args = parser.parse_args()
    if args.target == "native" and (args.parser or args.log):
        parser.error("Alice evidence requires an Alice target")

    def read(name):
        f = ROOT / "TGC_Timeline_1966" / name
        if not args.timeline or not f.exists():
            f = ROOT / "TGC" / name
        return parse_script(f.read_bytes().decode("latin-1"), file=str(f)).nodes

    inv = list(read("inventions/industry_inventions.txt"))
    if args.timeline:
        inv.extend(read("inventions/NEW_industry_inventions.txt"))
    items = assignments(read("technologies/industry_tech.txt"), inv)
    issues = sorted(set(diagnose(items, args.target,
                                 args.parser.read_text(encoding="utf-8-sig") if args.parser else None,
                                 args.log.read_text(encoding="utf-8-sig", errors="replace") if args.log else "")))
    for issue in issues:
        print(*issue, sep="\t")
    return int(any(issue[0] == "FAIL" for issue in issues))


if __name__ == "__main__":
    sys.exit(main())
