"""Dependency/AI/horizon fixtures and an independent real-corpus supply oracle."""
from collections import defaultdict
from datetime import date
from pathlib import Path
import itertools
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'TGC/tools'))
import audit_1966_balance as audit
import lib_1966_parser as parser
from lib_1966_campaign import (AUTOMATIC_IDS, DECISIONS, EVENTS, EXTENSION, ORIGINAL, PENDING, RECOVER,
                               campaign_decisions,
                               temporal_contract, validate_campaign)
from lib_1966_diagnostics import Reporter
from lib_1966_functional import (ResearchDependencies, necessary_literals, naval_ai_scenario,
                                 horizon_inventory, campaign_end, report_functional)
from lib_1966_mechanics import necessary_references, report_consumers
from lib_1966_runtime import Source, compose_runtime, unit_definitions
from lib_1966_semantics import ADOPTED, ALICE, V2, VARIABLE, project_unit
from test_1966_applied import reference_tree
import test_1966_applied as independent


def dependencies(tech, invention=''):
    sources = {'fixture/technologies/t.txt': tech, 'fixture/inventions/i.txt': invention}
    with patch.object(parser, 'read_text', side_effect=lambda f, **kw: sources[f]):
        return ResearchDependencies(list(sources))


def projection(base, rows):
    return {'status': 'applied', 'baseline': base, 'assignments': [
        {'source_file': f'fixture/{"technologies" if kind == "technology" else "inventions"}/x.txt',
         'invention': owner, 'value': value} for kind, owner, value in rows]}


class DependencyFixtures(unittest.TestCase):
    def test_shared_id_is_ambiguous_generically_but_alice_prefers_technology(self):
        sources = {
            'fixture/technologies/t.txt': 'shared={ area=x year=1910 }',
            'fixture/inventions/i.txt': 'shared={} named={ limit={ shared=1 } } '
                                         'explicit={ limit={ invention=shared } }',
        }
        with patch.object(parser, 'read_text', side_effect=lambda f, **kw: sources[f]):
            raw = audit.build_year_inference(list(sources))
            alice = audit.build_year_inference(list(sources), engine=ALICE)
            model = ResearchDependencies(list(sources))
        technology = ('technology', 'shared')
        for key in (('invention', 'named'), ('invention', 'explicit')):
            with self.subTest(key=key):
                self.assertIsNone(raw[key].not_before)
                self.assertIn('ambiguous', ' '.join(raw[key].notes))
                self.assertEqual(alice[key].not_before, 1910)
                self.assertEqual(alice[key].references, (technology,))
                self.assertEqual(model.required[key], {technology})

    def test_predecessor_and_forced_positive_effects(self):
        d = dependencies('A={ area=x year=1900 } B={ area=x year=1910 }',
                         'C={ limit={ B=1 } chance={ base=3 } }')
        q = projection(.2, [('technology','A',.5), ('technology','B',.3), ('invention','C',-.7)])
        r = d.lower_bound(q)
        self.assertAlmostEqual(r['lower_bound'], .2)
        self.assertIn(('technology','A'), d.closure(('invention','C')))
        self.assertEqual(len(r['negative_dependencies'][0]['forced_positive']), 2)

    def test_only_adjacent_technology_in_the_same_area_is_required(self):
        d = dependencies('A1={area=x year=1900} B1={area=y year=1900} '
                         'A2={area=x year=1910} A3={area=x year=1920}')
        self.assertEqual(d.closure(('technology', 'A2')), {('technology', 'A2')})
        self.assertEqual(d.closure(('technology', 'A3')),
                         {('technology', 'A2'), ('technology', 'A3')})

    def test_whole_owner_not_individual_negative_bodies(self):
        d = dependencies('A={ area=x year=1900 }')
        self.assertAlmostEqual(d.lower_bound(projection(.4, [
            ('technology','A',-.8), ('technology','A',1)]))['lower_bound'], .4)

    def test_or_intersection_and_country_scopes_are_not_grants(self):
        d = dependencies('A={ area=x year=1900 } B={ area=y year=1900 }',
            'C={ limit={ OR={ A=1 B=1 } any_country={ A=1 } } chance={ base=3 } }')
        self.assertEqual(d.required['invention','C'], set())
        r = d.lower_bound(projection(.2, [('technology','A',1), ('invention','C',-.5)]))
        self.assertLess(r['lower_bound'], 0)
        self.assertEqual(r['reachability'], 'unverified')

    def test_negative_fixture_has_explicit_static_reachable_witness(self):
        d = dependencies('A={ area=x year=1900 }', 'C={ limit={ A=1 } chance={ base=3 } }')
        q = projection(.2, [('technology','A',.1), ('invention','C',-.6)])
        r = d.lower_bound(q)
        self.assertAlmostEqual(r['lower_bound'], -.3)
        self.assertEqual(r['reachability'], 'reachable_in_static_research_model')
        self.assertIn(('invention','C'), r['witness']['acquired'])

    def test_unknown_country_or_chance_does_not_prove_reachability(self):
        for limit, chance in [('A=1 tag=ABC','base=3'), ('A=1','base=0.5'),
                              ('A=1','base=3 modifier={factor=-5 war=yes}')]:
            d = dependencies('A={area=x year=1900}', 'C={limit={'+limit+'} chance={'+chance+'}}')
            r = d.lower_bound(projection(.2, [('invention','C',-.5)]))
            self.assertLess(r['lower_bound'],0)
            self.assertEqual(r['reachability'],'unverified')

    def test_mutually_exclusive_combinations_do_not_tighten_the_bound(self):
        d = dependencies('', 'A={limit={NOT={invention=B}} chance={base=3}} '
                              'B={limit={NOT={invention=A}} chance={base=3}}')
        r = d.lower_bound(projection(1.5,[('invention','A',-1),('invention','B',-1)]))
        self.assertEqual(r['lower_bound'],-.5)
        self.assertEqual(r['temporal_search']['status'],'proven_unreachable')

    def test_negated_or_and_alice_technology_first_lookup(self):
        text = 'L={ NOT={ OR={ invention=A invention=B } } }'
        nodes = parser.parse_script(text).definitions[0].children
        atoms = necessary_literals(nodes,{('technology','A'),('invention','A'),('invention','B')})
        self.assertEqual(atoms,{(('technology','A'),False),(('invention','B'),False)})

    def test_alice_uses_the_technology_for_both_trigger_spellings(self):
        technology = ('technology', 'A')
        target = ('invention', 'B')
        for trigger in ('A = 1', 'invention = A'):
            with self.subTest(trigger=trigger):
                model = dependencies('A = { area = x year = 1910 }',
                                     f'A = {{ chance = {{ base = 0 }} }} '
                                     f'B = {{ limit = {{ {trigger} }} chance = {{ base = 3 }} }}')
                limit = parser.member(model.definitions[target], 'limit')
                self.assertEqual(model.required[target], {technology})
                self.assertEqual(necessary_references(limit.children, set(model.definitions)),
                                 {technology})
                self.assertEqual(model.acquisition_path({target})['sequence'], [technology, target])

    def test_alice_not_has_implicit_or_children(self):
        d=dependencies('A={area=x year=1900} B={area=y year=1900}',
                       'C={limit={NOT={A=1 B=1}} chance={base=3}}')
        self.assertEqual(d.forbidden['invention','C'],{('technology','A'),('technology','B')})
        # C can be discovered before A; its NOT limit is not a lasting ban.
        r=d.acquisition_path({('technology','A'),('invention','C')})
        self.assertEqual(r['sequence'],[('invention','C'),('technology','A')])
        self.assertEqual(d.acquisition_path({('invention','C')})['status'],'possibly_reachable')

    def test_cycles_and_partial_or_large_inputs_are_not_reachability_proofs(self):
        d = dependencies('', 'A={limit={invention=B} chance={base=3}} '
                              'B={limit={invention=A} chance={base=3}}')
        q=projection(.2,[('invention','A',-.5)])
        self.assertEqual(d.lower_bound(q)['reachability'],'unverified')
        self.assertEqual(d.lower_bound(q,max_negative_owners=0)['status'],'unverified')
        self.assertEqual(d.lower_bound(dict(q,status='applied_subset'))['status'],'unverified')
        self.assertEqual(d.lower_bound(projection(.2,[('technology','missing',-.5)]))['status'],'unverified')

    def test_negative_consumer_finding_stays_visible(self):
        data = {'unit_type':'infantry','unit_domain':'land'}
        d = dependencies('A={area=x year=1900}')
        q = projection(.2,[('technology','A',-.5)])
        q.update(final=-.3,superseded=[],base_superseded=[])
        rep=Reporter();report_consumers({'u':data},{'u':{'stats':{'supply_consumption':q}}},rep,d)
        row=next(x for x in rep.diagnostics if x.code=='consumer_domain')
        self.assertEqual(row.level,'WARN')
        self.assertEqual(row.data['dependency_analysis']['reachability'],'reachable_in_static_research_model')


def navy_unit(category, hull, gun, speed, *, active=False, port=0, evasion=0):
    data={'unit_domain':'naval','unit_type':category,'active':active,
          'can_build_overseas':False,'primary_culture':False}
    values=dict(hull=hull,gun_power=gun,maximum_speed=speed,torpedo_attack=0,
                evasion=evasion,min_port_level=port)
    return data, {'stats':{s:{'baseline':v,'final':v,'status':'applied'} for s,v in values.items()}}


class NavalAIFixtures(unittest.TestCase):
    def fixture(self):
        pairs={k:navy_unit('big_ship',h,g,9,port=p) for k,h,g,p in
               [('carrier',65,21,7),('battleship',70,50,4),('dreadnought',80,60,5)]}
        return {k:v[0] for k,v in pairs.items()},{k:v[1] for k,v in pairs.items()}

    def test_adopted_fallback_obeys_exact_class_ceiling(self):
        from lib_1966_semantics import ADOPTED

        units, projections = self.fixture()
        projections['dreadnought']['stats']['limit_per_port'] = {'baseline': 1.}
        scenario = naval_ai_scenario(units, projections, set(units), [7],
                                     engine=ADOPTED, class_counts={'dreadnought': 1})['big_ship']
        self.assertEqual(scenario['selected_buildable'], ['battleship'])
        self.assertNotIn('dreadnought', scenario['locally_buildable'])
        self.assertTrue(scenario['port_fallback'])
        self.assertEqual(scenario['refit_candidates'], ['dreadnought'])

    def test_unlock_local_buildability_and_choice_are_distinct(self):
        units,p=self.fixture()
        self.assertEqual(naval_ai_scenario(units,p,set(),[7]),{})
        r=naval_ai_scenario(units,p,set(units),[7])['big_ship']
        self.assertEqual(r['locally_buildable'],['battleship','carrier','dreadnought'])
        self.assertEqual(r['new_build_candidates'],['dreadnought'])
        self.assertIn('carrier',r['penalized_by_base_hull'])
        self.assertEqual(r['refit_candidates'],['dreadnought'])
        r=naval_ai_scenario(units,p,{'carrier','battleship'},[7])['big_ship']
        self.assertEqual(r['new_build_candidates'],['battleship'])

    def test_port_filter_does_not_fallback_to_locally_buildable_runner_up(self):
        units,p=self.fixture();r=naval_ai_scenario(units,p,set(units),[4])['big_ship']
        self.assertEqual(r['locally_buildable'],['battleship'])
        self.assertEqual(r['selected_buildable'],[])
        self.assertEqual(r['refit_candidates'],['dreadnought']) # refit is not gated by port
        self.assertFalse(r['port_fallback'])

    def test_upgrade_uses_base_when_evasion_zero_and_applied_when_positive(self):
        units,p=self.fixture();p['carrier']['stats']['gun_power']['final']=999
        self.assertEqual(naval_ai_scenario(units,p,set(units),[7])['big_ship']['refit_candidates'],['dreadnought'])
        p['carrier']['stats']['evasion']['final']=.1
        self.assertEqual(naval_ai_scenario(units,p,set(units),[7])['big_ship']['refit_candidates'],['carrier'])
        # New construction still uses base hull, never the refit gun score.
        self.assertEqual(naval_ai_scenario(units,p,set(units),[7])['big_ship']['new_build_candidates'],['dreadnought'])

    def test_light_and_transport_use_speed_for_refit_not_construction(self):
        for category in ['light_ship','transport']:
            pairs={'fast':navy_unit(category,5,2,20),'armored':navy_unit(category,10,4,5)}
            units={k:v[0] for k,v in pairs.items()};p={k:v[1] for k,v in pairs.items()}
            r=naval_ai_scenario(units,p,set(units),[0]) [category]
            self.assertEqual(r['new_build_candidates'],['armored'])
            self.assertEqual(r['refit_candidates'],['fast'])

    def test_ties_shortages_overseas_and_primary_culture(self):
        units,p=self.fixture();p['carrier']['stats']['hull']['baseline']=80
        units['carrier']['primary_culture']=True
        r=naval_ai_scenario(units,p,set(units),[7],overseas=True,shortages={'dreadnought'})['big_ship']
        self.assertEqual(r['new_build_candidates'],['carrier','dreadnought'])
        self.assertEqual(r['selected_buildable'],[])
        self.assertEqual(r['refit_candidates'],['battleship'])
        self.assertEqual(r['actual_execution'],'unverified')


class HorizonFixtures(unittest.TestCase):
    def rows(self, tech, inv='', end=date(1966,1,1)):
        sources={'fixture/technologies/t.txt':tech,'fixture/inventions/i.txt':inv}
        with patch.object(parser,'read_text',side_effect=lambda f,**kw:sources[f]):
            d=ResearchDependencies(list(sources));timing=audit.build_year_inference(list(sources))
        return {r['owner']:r for r in horizon_inventory(d,timing,end)}

    def test_end_boundary_and_invention_dependency(self):
        r=self.rows('A={area=x year=1962} B={area=x year=1966}',
                    'C={limit={B=1} chance={base=3}}')
        self.assertEqual(r['A']['status'],'reference_before_end')
        self.assertEqual(r['B']['status'],'no_ordinary_use_window')
        self.assertEqual(r['C']['status'],'no_ordinary_use_window')

    def test_predecessor_can_delay_an_earlier_named_year(self):
        r=self.rows('A={area=x year=1966} B={area=x year=1960}')
        self.assertEqual(r['B']['necessary_reference_year'],1966)

    def test_chance_year_is_not_an_eligibility_gate_and_unknown_remains_unknown(self):
        r=self.rows('A={area=x year=1962}',
            'C={limit={A=1} chance={base=2 modifier={factor=4 year=1966}}} '
            'D={limit={year=1966} chance={base=3}} E={chance={base=3}}')
        self.assertEqual(r['C']['status'],'reference_before_end')
        self.assertEqual(r['C']['probability_years_not_gates'],[1966])
        self.assertEqual(r['D']['status'],'no_ordinary_use_window')
        self.assertEqual(r['E']['status'],'unverified')
        self.assertEqual(self.rows('A={area=x year=1966}',end=date(1966,2,1))['A']['status'],'reference_before_end')

    def test_effective_end_date_is_read_and_not_hardcoded(self):
        class Inventory:
            selected={'common/defines.lua':type('Source',(),{'file':'defines'})()}
        with patch('lib_1966_campaign.read_text',return_value="-- end_date='1900.1.1'\nend_date='1970.2.3'"):
            self.assertEqual(campaign_end(Inventory()),date(1970,2,3))
        with patch('lib_1966_campaign.read_text',return_value="--[=[\nend_date='1900.1.1'\n]=]\nend_date='1970.2.3'"):
            self.assertEqual(campaign_end(Inventory()),date(1970,2,3))
        with patch('lib_1966_campaign.read_text',return_value="end_date='1970.2.31'"):
            with self.assertRaises(parser.ScriptError):campaign_end(Inventory())


class CampaignRecapFixtures(unittest.TestCase):
    def passes(self, group, year, actor, players, global_flags, pending):
        def evaluate(node, country):
            self.assertEqual(node.operator, '=')
            if node.keyword == 'not':
                return not any(evaluate(child, country) for child in node.children)
            if node.keyword == 'and':
                return all(evaluate(child, country) for child in node.children)
            if node.keyword == 'or':
                return any(evaluate(child, country) for child in node.children)
            if node.keyword == 'any_country':
                return any(all(evaluate(child, other) for child in node.children)
                           for other in {'ENG', 'FRA', 'GER'} - {country})
            if node.key == 'tag':
                self.assertEqual(node.value, 'THIS')
                return country == actor
            if node.key == 'year':
                return year >= int(node.value)
            if node.key == 'ai':
                return (country not in players) == (node.value == 'yes')
            if node.key == 'has_global_flag':
                return node.value in global_flags
            if node.key == 'has_country_flag':
                self.assertEqual(node.value, PENDING)
                return country in pending
            self.fail(f'unmodeled recap gate: {node.start}')

        return all(evaluate(child, actor) for child in group.children)

    def test_voluntary_recap_prefers_the_latest_milestone(self):
        for timeline in (None, 'TGC_Timeline_1966'):
            inventory = compose_runtime(ROOT, timeline_root=timeline)
            decisions = campaign_decisions(inventory)
            for year in (1935, 1936, 1937, 1975, 1976, 1977, 1999):
                with self.subTest(timeline=timeline, year=year):
                    available = {key for key, decision in decisions.items()
                                 if all(self.passes(parser.member(decision, section), year, 'ENG',
                                                    {'ENG'}, {'multi_player_game'}, set())
                                        for section in ('potential', 'allow'))}
                    key = EXTENSION if timeline and year >= 1976 else ORIGINAL
                    self.assertEqual(available, set() if year < 1936 else {key})
                    self.assertLess(date(year, 1, 1), campaign_end(inventory))

    def alice_inventory(self, timeline):
        inv = compose_runtime(ROOT, timeline_root='TGC_Timeline_1966' if timeline else None)
        for path in (DECISIONS, EVENTS[ORIGINAL][0], EVENTS[EXTENSION][0]):
            if path in inv.selected:
                source = Path('tools/deploy/alice_recaps') / inv.require(path)
                inv.selected[path] = Source(path, source.as_posix(), 'alice', 'direct')
        return inv

    def test_automatic_recap_year_engine_multiplayer_and_pending_gates(self):
        for is_timeline in (False, True):
            with self.subTest(is_timeline=is_timeline):
                inv = self.alice_inventory(is_timeline)
                validate_campaign(inv, timeline=is_timeline, alice=True)
                for key, year in ((ORIGINAL, 1936), (EXTENSION, 1976)):
                    path, _ = EVENTS[key]
                    if key == EXTENSION and not is_timeline:
                        self.assertNotIn(path, inv.selected)
                        continue
                    manual, auto = parser.parse_file(inv.require(path)).definitions
                    self.assertEqual(parser.scalar(manual, 'is_triggered_only'), 'yes')
                    self.assertEqual(parser.scalar(auto, 'id'), AUTOMATIC_IDS[key])
                    self.assertEqual(parser.scalar(auto, 'fire_only_once'), 'yes')
                    gate = parser.member(auto, 'trigger')
                    for offset, players, flags, pending, accept in (
                        (-1, {'ENG'}, set(), set(), False),
                        (0, {'ENG'}, set(), set(), True),  # Also an unrecognized lone host.
                        (1, {'ENG'}, set(), set(), False),
                        (0, set(), set(), set(), False),
                        (0, {'ENG'}, {'multi_player_game'}, set(), False),
                        (0, {'ENG', 'FRA'}, set(), set(), False),
                        (0, {'ENG'}, {'project_alice'}, set(), False),
                        (0, {'ENG'}, {'project_alice', 'alice_single_player'}, set(), True),
                        (0, {'ENG'}, {'project_alice', 'alice_single_player', 'multi_player_game'}, set(), True),
                        (0, {'ENG'}, {'project_alice', 'alice_single_player'}, {'ENG'}, False),
                        (0, {'ENG'}, set(), {'ENG'}, False),
                        (0, {'ENG'}, set(), {'FRA'}, False),
                    ):
                        self.assertEqual(self.passes(gate, year + offset, 'ENG', players, flags, pending), accept)

    def test_dispatch_persists_ack_and_recovery_only_releases_pending(self):
        inv = self.alice_inventory(True)
        decisions = campaign_decisions(inv)
        for key, year in ((ORIGINAL, 1936), (EXTENSION, 1976)):
            path, event_id = EVENTS[key]
            manual, auto = parser.parse_file(inv.require(path)).definitions
            manual_effect = parser.member(decisions[key], 'effect')
            auto_effect = parser.member(auto, 'immediate')
            ack = parser.scalar(auto_effect, 'set_global_flag')
            self.assertEqual(parser.scalar(manual_effect, 'set_global_flag'), ack)
            self.assertEqual(parser.scalar(manual_effect, 'country_event'), event_id)
            self.assertEqual(parser.scalar(auto_effect, 'set_country_flag'), PENDING)
            self.assertEqual(parser.scalar(manual_effect, 'set_country_flag'), PENDING)
            # Round trip campaign and country flags, then switch to another player tag.
            globals_saved, pending_saved = {'flags': [ack]}, {'tags': ['ENG']}
            globals_loaded = set(globals_saved['flags'])
            pending_loaded = set(pending_saved['tags'])
            gate = parser.member(auto, 'trigger')
            allow = parser.member(decisions[key], 'allow')
            self.assertFalse(self.passes(gate, year, 'FRA', {'FRA'}, globals_loaded, pending_loaded))
            self.assertFalse(self.passes(allow, year, 'FRA', {'FRA'}, globals_loaded, pending_loaded))
            self.assertTrue(self.passes(parser.member(decisions[RECOVER], 'allow'), year,
                                        'FRA', {'FRA'}, globals_loaded, pending_loaded))
            self.assertFalse(self.passes(parser.member(decisions[RECOVER], 'allow'), year,
                                         'FRA', {'ENG', 'FRA'}, globals_loaded, pending_loaded))
            recovery = parser.member(decisions[RECOVER], 'effect')
            self.assertEqual(parser.scalar(recovery, 'clr_country_flag'), PENDING)
            self.assertEqual(parser.scalar(parser.member(recovery, 'any_country'), 'clr_country_flag'), PENDING)
            self.assertIsNone(parser.member(recovery, 'country_event'))
            self.assertIsNone(parser.member(recovery, 'clr_global_flag'))
            for event in (manual, auto):
                options = [n for n in event.children if n.key == 'option']
                self.assertEqual(parser.scalar(options[0], 'name'), 'tgc_campaign_continue')
                for option in options:
                    self.assertEqual(parser.scalar(option, 'clr_country_flag'), PENDING)
            # Timeout/default choice or recovery releases the window only.
            pending_loaded.clear()
            self.assertFalse(self.passes(gate, year, 'FRA', {'FRA'}, globals_loaded, pending_loaded))
            self.assertTrue(self.passes(allow, year, 'FRA', {'FRA'}, globals_loaded, pending_loaded))

    def test_moving_the_extension_gate_moves_the_audit_boundary_only(self):
        inv = compose_runtime(ROOT)
        dep = dependencies('A={area=x year=1976} B={area=y year=1980}')
        years = {key: int(parser.scalar(node, 'year')) for key, node in dep.definitions.items()}
        timing = {key: audit.YearEvidence(year, year, 'fixture') for key, year in years.items()}
        # Move the development date and the end of its notice window together.
        original_read = parser.read_text
        paths = {inv.require(DECISIONS), inv.require(EVENTS[EXTENSION][0])}
        for year in (1976, 1981):
            def read(file, **kwargs):
                text = original_read(file, **kwargs)
                return text.replace('1976', str(year)).replace('1977', str(year + 1)) if file in paths else text
            with patch.object(parser, 'read_text', side_effect=read):
                validate_campaign(inv, timeline=True)
                for engine in (ADOPTED, V2):
                    rep = Reporter()
                    report_functional(inv, {}, {}, [], timing, dep, rep, engine=engine)
                    info = next(d for d in rep.diagnostics if d.code == 'campaign_horizon')
                    self.assertEqual(info.engine, engine)
                    self.assertEqual(info.data['development_horizon'], f'{year}-01-01')
                    self.assertEqual(info.data['nominal_end_date'], '9999-01-01')
                    self.assertEqual(info.data['latest_representable_date'],
                                     '2015-06-05' if engine == ADOPTED else None)
                    self.assertEqual(sum(d.level == 'WARN' for d in rep.diagnostics), 2 if year == 1976 else 0)
                self.assertEqual(temporal_contract(inv)['extension_milestone'], date(year, 1, 1))


class FunctionalCorpus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inv=compose_runtime(ROOT);cls.files=[*cls.inv.technology_order,*cls.inv.files('inventions')]
        cls.paths=unit_definitions(cls.inv,ROOT)
        cls.units={u:audit.parse_unit_block(f,u) for u,f in cls.paths.items()}
        cls.naval={u for u,d in cls.units.items() if d['unit_domain']=='naval'}
        timing=audit.build_year_inference(cls.files);assignments=defaultdict(list)
        for f in cls.files:
            for u,xs in audit.parse_effect_unit_assignments(f,set(cls.units),VARIABLE,timing,
                {'navy_base':cls.naval,'army_base':set(cls.units)-cls.naval}).items():assignments[u].extend(xs)
        cls.projections={u:project_unit(d,assignments[u]) for u,d in cls.units.items()}

    def test_scholarships_requires_social_science_from_1870_in_both_inferences(self):
        scholarships = ('invention', 'scholarships')
        gate = ('technology', 'social_science')
        psychology = ('technology', 'social_psychology')
        model = ResearchDependencies(self.files)
        self.assertIn(('invention', 'experimental_social_psychology'), model.definitions)
        self.assertNotIn(('invention', 'social_psychology'), model.definitions)
        self.assertEqual(model.required[scholarships], {gate})
        end = temporal_contract(self.inv)['development_horizon']
        for options in ({}, {'engine': ALICE}):
            with self.subTest(options=options):
                timing = audit.build_year_inference(self.files, **options)
                self.assertEqual(timing[psychology].not_before, 1910)
                self.assertEqual(timing[gate].not_before, 1870)
                self.assertEqual(timing[scholarships].not_before, 1870)
                self.assertEqual(timing[scholarships].references, (gate,))
                row = next(row for row in horizon_inventory(model, timing, end)
                           if (row['kind'], row['owner']) == scholarships)
                self.assertEqual(row['necessary_reference_year'], 1870)
                self.assertEqual(row['status'], 'reference_before_end')

    def test_timeline_has_one_research_chain_per_area(self):
        graph = ResearchDependencies(self.files)
        areas = defaultdict(list)
        for key in graph.predecessors:
            area = parser.scalar(graph.definitions[key], 'area', required=True)
            areas[area].append(key)
        self.assertEqual(len(areas), 25)
        for area, chain in areas.items():
            with self.subTest(area=area):
                self.assertEqual(len(chain), 12)
                self.assertIsNone(graph.predecessors[chain[0]])
                for previous, current in zip(chain, chain[1:]):
                    self.assertEqual(graph.predecessors[current], previous)
                self.assertEqual(graph.closure(chain[-1]), set(chain))

    def test_supply_bounds_against_independent_literal_tree_enumeration(self):
        # Independent reader, owner aggregation and direct-positive closures. Real
        # negative-supply limits use direct references; extra conditions are relaxed.
        definitions={};previous=(None,None);pred={};effects=defaultdict(dict)
        # Select effective immediate files independently of compose_runtime and
        # read unit bases independently of parse_unit_block/project_unit.
        selected={}
        for root in ['TGC','TGC_Timeline_1966']:
            for directory in ['technologies','inventions','units']:
                for f in (ROOT/root/directory).glob('*.txt'):
                    selected[directory,f.name]=f.relative_to(ROOT).as_posix()
        bases={}
        for (directory,_),f in selected.items():
            if directory=='units':
                for name,body,_,_ in reference_tree((ROOT/f).read_text(encoding='utf-8-sig')):
                    fields={k:v for k,v,_,_ in body}
                    if fields['type']=='land':bases[name]=float(fields['supply_consumption'])
        folders = next(body for name,body,_,_ in
                       reference_tree((ROOT/'TGC/common/technology.txt').read_text(encoding='utf-8-sig'))
                       if name == 'folders')
        source_files = [selected['technologies', name + '.txt'] for name,_,_,_ in folders]
        source_files += sorted(f for (directory,_),f in selected.items() if directory=='inventions')
        for f in source_files:
            kind='technology' if '/technologies/' in f else 'invention'
            for name,body,_,_ in reference_tree((ROOT/f).read_text(encoding='utf-8-sig')):
                key=kind,name;definitions[key]=body
                if kind=='technology':
                    area=next(v for k,v,_,_ in body if k=='area')
                    pred[key]=previous[1] if previous[0]==area else None
                    previous=area,key
        for key,body in definitions.items():
            if key[0]=='invention':body=next((v for k,v,_,_ in body if k=='effect'),[])
            for scope,body0,_,_ in body:
                targets=set(bases) if scope=='army_base' else {scope} if scope in bases else set()
                if not targets or not isinstance(body0,list):continue
                vals=[float(v) for k,v,_,_ in body0 if k=='supply_consumption']
                if vals:
                    for u in targets:effects[u][key]=effects[u].get(key,0)+vals[-1]
        def closure(key):
            found={key};todo=[key]
            while todo:
                k=todo.pop();body=definitions[k]
                limit=next((v for n,v,_,_ in body if n=='limit'),[])
                refs=[]
                for n,v,_,_ in limit:
                    if isinstance(v,list):continue
                    target=v if n=='invention' else n if v in ['1','yes'] else None
                    refs.extend(z for z in definitions if z[1]==target)
                if pred.get(k):refs.append(pred[k])
                for r in refs:
                    if r not in found:found.add(r);todo.append(r)
            return found
        dep=ResearchDependencies(self.files)
        self.assertEqual(set(bases),set(self.units)-self.naval)
        for u in sorted(bases):
            q=self.projections[u]['stats']['supply_consumption']
            negatives=sorted(k for k,v in effects[u].items() if v<0);minimum=float('inf')
            for flags in itertools.product([False,True],repeat=len(negatives)):
                selected=[k for k,on in zip(negatives,flags) if on]
                acquired=set().union(*(closure(k) for k in selected)) if selected else set()
                # Omitting positive inventions is a separate, looser oracle.
                value=bases[u]+sum(v for k,v in effects[u].items() if k in acquired and (k[0]=='technology' or v<0))
                minimum=min(minimum,value)
            self.assertAlmostEqual(dep.lower_bound(q)['lower_bound'],minimum,u)
            self.assertAlmostEqual(minimum,.15,msg=u)
            self.assertGreater(minimum,0,u)

    def test_real_ai_and_horizon_are_conditional_and_do_not_change_data(self):
        scenario=naval_ai_scenario(self.units,self.projections,self.naval,[7])['big_ship']
        self.assertIn('aircraftcarrier',scenario['locally_buildable'])
        self.assertEqual(scenario['new_build_candidates'],['dreadnought'])
        self.assertEqual(scenario['refit_candidates'],['dreadnought'])
        self.assertEqual(campaign_end(self.inv),date(9999,1,1))

    def test_every_transport_subset_and_other_ship_times_independently(self):
        helper=independent.TransportRuntimeContracts()
        for layer in ['TGC','TGC_Timeline_1966']:
            _,units,rows=helper.inputs(layer)
            for u,base in units.items():
                cuts=[v for _,_,_,targets,v in rows if u in targets]
                if u.endswith('_transport'):
                    results=[base+sum(v for v,on in zip(cuts,flags) if on)
                             for flags in itertools.product([False,True],repeat=len(cuts))]
                    self.assertEqual(min(results),45 if layer=='TGC' else 35)
                    self.assertTrue(all(x>0 for x in results))
                else:
                    self.assertTrue(all(v==-10 for v in cuts),u)
                    self.assertEqual(len(cuts),9 if layer=='TGC' else 11)

    def test_transport_epoch_curve_and_schools_are_progressive(self):
        helper=independent.TransportRuntimeContracts()
        for layer in ['TGC','TGC_Timeline_1966']:
            _,units,rows=helper.inputs(layer)
            for u in ['clipper_transport','steam_transport']:
                for year,expected in [(1836,80),(1850,75),(1870,70),(1875,60),
                                      (1900,55),(1915,50),(1919,45),(1929,40),(1939,35)]:
                    if layer=='TGC' and year>=1929:expected=45
                    tech=sum(v for _,y,_,targets,v in rows if u in targets and y and y<=year)
                    schools=[v for n,_,_,targets,v in rows if u in targets and n in {'blue_water_school','brown_water_school'}]
                    for number in range(3 if year>=1875 else 1):
                        value=units[u]+tech+sum(schools[:number])
                        self.assertEqual(value,expected+(2-number)*5 if year>=1875 else expected)


if __name__=='__main__':
    unittest.main()
