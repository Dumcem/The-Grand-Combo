"""Static contracts for scripted fleets and the protected Beiyang chain."""
import hashlib
from itertools import product
import json
import unittest

from test_1966_applied import ROOT, reference_tree
from lib_1966_runtime import compose_runtime


FLAG = [('NOT', [('has_global_flag', 'project_alice')])]
PATHS = (
    'decisions/China.txt', 'decisions/France.txt', 'decisions/SWE.txt',
    'decisions/UncivFlavor.txt', 'events/China.txt', 'events/EIC.txt',
    'decisions/JAP.txt', 'decisions/RUS.txt',
)
# Ordered decision trees from 739bcb895 as projected for Victoria II.
ORIGINAL_DECISIONS = {
    'SWE': '9b996e2f7accd23de1a601322b6ba9c510783c93b900bad2396f6c8915a85841',
    'JAP': '38efad67abb7ee387370a7ba6812624da301376501457d16bf4676ba898aa51a',
    'RUS': '18f74a460a2d32a3e7aff5cd32f06f24bfd8607bd97cec64453a6671938333f1',
    'UncivFlavor': '0e6369933c5a019e730de7d2ac208498f3b370a3cbf65d02acbc9bc9f8773f84',
    'France': '084feef75f5643e3f8bb253d5d1a105bbe1ffff99bc4c0b7d53ca971f3662687',
}


def shape(nodes):
    return [(key, shape(value) if isinstance(value, list) else value)
            for key, value, _, _ in nodes]


def fields(nodes, key):
    return [value for name, value in nodes if name == key]


def field(nodes, key):
    value, = fields(nodes, key)
    return value


def project_beiyang(nodes, *, alice):
    """Project the retained Beiyang guard with other conditions eligible."""
    result = []
    for key, value in nodes:
        if isinstance(value, list):
            if any(FLAG[0] in limit for limit in fields(value, 'limit')):
                if alice:
                    continue
                limit = [condition for condition in field(value, 'limit') if condition != FLAG[0]]
                value = [(name, item) for name, item in value if name != 'limit']
                if limit:
                    value.insert(0, ('limit', limit))
            value = project_beiyang(value, alice=alice)
        result.append((key, value))
    return result


def leaves(nodes):
    for key, value in nodes:
        if isinstance(value, list):
            yield from leaves(value)
        else:
            yield key, value


def ship_grants(nodes):
    for key, value in nodes:
        if key == 'sub_unit':
            yield value
        elif isinstance(value, list):
            yield from ship_grants(value)


class ScriptedNavalPaths(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trees = {
            path: shape(reference_tree((ROOT / 'TGC' / path).read_bytes()
                                       .removeprefix(b'\xef\xbb\xbf').decode('latin1')))
            for path in PATHS
        }

    def decision(self, file, name):
        return field(field(self.trees[f'decisions/{file}.txt'], 'political_decisions'), name)

    def event(self, file, event_id):
        event, = [node for node in fields(self.trees[f'events/{file}.txt'], 'country_event')
                  if ('id', event_id) in node]
        return event

    def test_effective_paths_are_shared_by_core_and_timeline(self):
        for timeline in (None, 'TGC_Timeline_1966'):
            inventory = compose_runtime(ROOT, timeline_root=timeline)
            for path in PATHS:
                with self.subTest(timeline=timeline, path=path):
                    self.assertFalse((ROOT / 'TGC_Timeline_1966' / path).exists())
                    self.assertEqual(inventory.require(path), 'TGC/' + path)

    def assert_original_decision(self, file, decision, allow_added=(), original_effect=None):
        original = [(key, [item for item in value if item not in allow_added] if key == 'allow'
                     else original_effect if key == 'effect' and original_effect is not None else value)
                    for key, value in decision]
        digest = hashlib.sha256(json.dumps(original, separators=(',', ':')).encode()).hexdigest()
        self.assertEqual(digest, ORIGINAL_DECISIONS[file])

    def test_fixed_ports_recheck_ownership_and_control_before_any_effect(self):
        for file, name, port, charges, fleets in (
            ('SWE', 'svenska_pansarbats_foreningen', '329', [], [['cruiser']]),
            ('JAP', 'imperial_japanese_navy', '1649', ['-80000'],
             [['ironclad'] * 2, ['ironclad'] * 6 + ['steam_transport'] * 8]),
            ('RUS', 'russian_navy_reforms', '994', ['-100000', '-150000'],
             [['ironclad'] * 8 + ['steam_transport'] * 8, ['ironclad'] * 4]),
        ):
            with self.subTest(name=name):
                decision = self.decision(file, name)
                required = [('owns', port), ('controls', port)]
                self.assertIn(required[0], field(decision, 'potential' if file == 'SWE' else 'allow'))
                self.assertIn(required[1], field(decision, 'allow'))
                destination = field(field(decision, 'effect'), port)
                self.assertEqual(field(decision, 'effect'), [(port, destination)])
                body = field(destination, 'THIS')
                self.assertEqual(destination, [('limit', [('owned_by', 'THIS'), ('controlled_by', 'THIS')]),
                                                ('THIS', body)])
                self.assertEqual(fields(list(leaves(body)), 'treasury'), charges)
                self.assert_original_decision(file, decision, required[1:] if file == 'SWE' else required,
                                              body)
                groups = fields(body, port) + [field(field(branch, 'owner'), port)
                                              for branch in fields(body, 'random_owned')]
                self.assertEqual([fields(list(leaves(group)), 'type') for group in groups], fleets)
                self.assertTrue(all(field(ship, 'value') == 'current' for ship in ship_grants(body)))
                for owner, controller in product(('decision country', 'third country'), repeat=2):
                    state = {'owned_by': owner, 'controlled_by': controller}
                    eligible = all(state[key] == 'decision country' for key, _ in field(destination, 'limit'))
                    self.assertEqual(eligible, owner == controller == 'decision country')

    def test_fishermen_select_only_controlled_ports_before_costs_and_rolls(self):
        fishermen = self.decision('UncivFlavor', 'conscript_fishermen')
        qualifying_port = [('port', 'yes'), ('controlled_by', 'THIS')]
        eligibility = ('any_owned_province', qualifying_port)
        self.assertIn(eligibility, field(fishermen, 'allow'))
        scope = field(field(fishermen, 'effect'), 'any_owned')
        fishing_effect = field(scope, 'owner')
        self.assertEqual(field(fishermen, 'effect'), [('any_owned', scope)])
        self.assertEqual(scope, [('limit', [('is_capital', 'yes'), ('owner', [eligibility])]),
                                 ('owner', fishing_effect)])
        self.assertEqual(field(fishing_effect, 'treasury'), '-10000')
        self.assertEqual(field(fishing_effect, 'add_country_modifier'),
                         [('name', 'law_changed_by_force'), ('duration', '3650')])
        port = field(fishing_effect, 'any_owned')
        self.assertEqual(field(port, 'limit'), qualifying_port)
        self.assertEqual([(field(branch, 'chance'), field(field(branch, 'sub_unit'), 'type'))
                          for branch in fields(port, 'random')],
                         [('75', 'frigate'), ('5', 'manowar')])
        self.assertTrue(all(field(ship, 'value') == 'current' for ship in ship_grants(port)))
        original_port = [(key, [('port', 'yes')] if key == 'limit' else value) for key, value in port]
        original_effect = [(key, original_port if key == 'any_owned' else value)
                           for key, value in fishing_effect]
        self.assert_original_decision('UncivFlavor', fishermen, [eligibility], original_effect)

    def test_french_colonial_effects_and_port_selection_survive(self):
        decision = self.decision('France', 'ai_french_west_africa')
        effect = field(decision, 'effect')
        self.assert_original_decision('France', decision)
        self.assertEqual(fields(effect, 'set_global_flag'), ['ai_french_west_africa'])
        self.assertEqual([field(branch, 'country_event') for branch in fields(effect, 'any_country')],
                         ['99954', '99959'])
        port = field(effect, 'random_owned')
        self.assertIn(('controlled_by', 'THIS'), field(port, 'limit'))
        self.assertEqual(field(port, 'owner'), [('badboy', '-15')])
        self.assertEqual(fields(port, 'sub_unit'),
                         [[('type', 'steam_transport'), ('value', 'current')]] * 11)

    def test_beiyang_modernization_survives_without_calling_the_supplier(self):
        effect = field(self.decision('China', 'establish_the_beiyang_fleet'), 'effect')
        alice = project_beiyang(effect, alice=True)
        original = project_beiyang(effect, alice=False)
        supplier = field(original, 'any_greater_power')
        self.assertEqual(field(supplier, 'country_event'), '99951')
        self.assertEqual(alice, [node for node in original if node[0] != 'any_greater_power'])
        self.assertIn(('set_country_flag', 'beiyang_fleet_established'), alice)
        self.assertIn(('military_reform', 'yes_foreign_navies'), list(leaves(alice)))

    def test_each_queued_beiyang_event_is_safe_even_if_dispatched_directly(self):
        # Alice dispatches queued events directly and executes the selected option.
        # A caller-only guard or a trigger on the event does not protect this case.
        for event_id, option_names in (
            ('99951', ['EVTOPTA99951', 'EVTOPTB99951']),
            ('99952', ['EVTOPTA99952']),
            ('99953', ['EVTOPTA99953']),
        ):
            with self.subTest(event_id=event_id):
                event = self.event('China', event_id)
                self.assertFalse(fields(event, 'immediate'))
                options = fields(event, 'option')
                self.assertEqual([field(option, 'name') for option in options], option_names)
                for option in options:
                    self.assertEqual(project_beiyang(option, alice=True),
                                     [node for node in option if node[0] in {'name', 'ai_chance'}])
        supplier, = [option for option in fields(self.event('China', '99951'), 'option')
                     if ('name', 'EVTOPTA99951') in option]
        supplier_terms = field(field(project_beiyang(supplier, alice=False), '1569'), 'THIS')
        self.assertIn(('treasury', '50000'), supplier_terms)
        self.assertEqual(field(field(supplier_terms, 'QNG'), 'country_event'),
                         [('id', '99952'), ('days', '5')])
        qing_option = project_beiyang(field(self.event('China', '99952'), 'option'), alice=False)
        qing = field(field(qing_option, '1569'), 'THIS')
        self.assertIn(('treasury', '-80000'), qing)
        self.assertEqual(field(qing, 'country_event'), [('id', '99953'), ('days', '730')])
        delivery = project_beiyang(field(self.event('China', '99953'), 'option'), alice=False)
        self.assertEqual(fields(field(delivery, '1569'), 'sub_unit'),
                         [[('type', 'ironclad'), ('value', 'current')]] * 7)

    def test_eic_queued_option_checks_british_colombo_after_transfer(self):
        option = field(self.event('EIC', '9990013'), 'option')
        colombo = field(option, '1321')
        self.assertEqual(option, [
            ('name', 'EVTOPTA9990013'),
            ('release', 'SRI'),
            ('ENG', [('inherit', 'SRI')]),
            ('1321', colombo),
        ])
        self.assertEqual(field(colombo, 'limit'), [('owned_by', 'ENG'), ('controlled_by', 'ENG')])
        fleet = fields(colombo, 'sub_unit')
        self.assertEqual(colombo, [('limit', field(colombo, 'limit'))] + [('sub_unit', ship) for ship in fleet])
        self.assertEqual([field(ship, 'type') for ship in fleet],
                         ['manowar'] * 21 + ['commerce_raider'] * 19 + ['steam_transport'] * 10)
        self.assertTrue(all(field(ship, 'value') == 'current' for ship in fleet))
