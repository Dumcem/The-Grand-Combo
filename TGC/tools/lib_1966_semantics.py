"""Evidence-scoped unit contracts for the selected runtime.

Pinned evidence: https://github.com/schombert/Project-Alice/blob/v1.3.0/
src/parsing/parser_defs.txt (unit_definition, unit_modifier_body), parsers.cpp
(parse_int), gamestate/modifiers.hpp, culture/culture.cpp, military/military.cpp,
economy/economy.cpp and economy/construction.cpp. V2 HoD manual documents roles
but not full script numeric types/aliases: these remain unverified here.
"""
from dataclasses import dataclass
import re
from lib_1966_parser import Node, ScriptError, number

ALICE = 'alice_1.3.0'
ADOPTED = 'alice-adopted'
PREVIOUS = 'alice-f126b642'
V2 = 'victoria_ii'
ALICE_PROFILES = (ALICE, PREVIOUS, ADOPTED)
PROFILES = {
    V2: 'Victoria II Steam 3.04',
    ALICE: 'Project Alice 1.3.0 (historical reference)',
    PREVIOUS: 'Dumcem Project Alice f126b642 (operational checkpoint)',
    ADOPTED: 'Dumcem Project Alice c11e519f (adopted, qualified in 07.15b)',
}


def add_profile_argument(parser):
    parser.add_argument('--profile', choices=PROFILES, default=ADOPTED,
                        type=lambda name: ADOPTED if name == 'alice-candidate' else name,
                        help='semantic profile (default: %(default)s); no engine is run')

VARIABLE = frozenset('default_organisation maximum_speed build_time supply_consumption attack defence support siege hull gun_power torpedo_attack reconnaissance fire_range maneuver evasion discipline'.split())
BASE_INTEGER = frozenset('build_time default_organisation colonial_points min_port_level supply_consumption_score icon naval_icon'.split())
BASE_IGNORED = frozenset('max_strength limit_per_port weighted_value priority move_sound select_sound floating_flag sprite sprite_mount sprite_mount_attach_node sprite_override transport sail'.split())
BASE_FLAGS = frozenset('active can_build_overseas capital primary_culture'.split())
BASE_TEXT = frozenset('type unit_type'.split())
BASE_GROUPS = frozenset({'build_cost', 'supply_cost'})
BASE_KNOWN = VARIABLE | BASE_INTEGER | BASE_IGNORED | BASE_FLAGS | BASE_TEXT | BASE_GROUPS
# Confirmed Alice alias only. Canonicalization in RAW inventory does not claim V2 equivalence.
ALIASES = {'defense': 'defence'}


@dataclass(frozen=True)
class PropertyEvidence:
    status: str
    numeric_type: str | None
    value: float | None
    note: str


def canonical_stat(key: str) -> str:
    key = key.lower()
    return ALIASES.get(key, key)


def property_evidence(key: str, raw: str, context: str, engine: str) -> PropertyEvidence:
    if context not in {'base', 'modifier'} or engine not in PROFILES:
        raise ValueError('unknown semantic context/engine')
    key = canonical_stat(key)
    if engine == V2:
        return PropertyEvidence('unverified', None, None, 'V2 script application/type not established by Alice sources')
    if key == 'max_strength' and engine == ADOPTED:
        value = fixed_decimal(raw, -2147483.648, 2147483.647, upper_inclusive=True)
        if value is None:
            return PropertyEvidence('invalid', 'real', None, 'outside candidate max_strength source format')
        return PropertyEvidence('applied', 'real', value, 'candidate maximum in standard points')
    port_cap = key == 'limit_per_port' and context == 'base' and engine in {PREVIOUS, ADOPTED}
    if context == 'base' and key in BASE_IGNORED and not port_cap:
        return PropertyEvidence('ignored', None, None, 'recognized then discarded by Alice unit-definition parser')
    if (context == 'modifier' and key not in VARIABLE) or (context == 'base' and key not in BASE_KNOWN):
        return PropertyEvidence('unsupported', None, None, 'not an applied property in the pinned Alice context')
    if context == 'base' and key in BASE_FLAGS | BASE_TEXT | BASE_GROUPS:
        return PropertyEvidence('non_numeric', None, None, 'outside numeric progression')
    is_int = port_cap or key in (BASE_INTEGER if context == 'base' else {'build_time', 'default_organisation'})
    if is_int:
        # std::from_chars(int) consumes the signed integer prefix. Alice checks
        # invalid_argument, not full consumption: 2.5 -> 2; .5/+2 are invalid.
        match = re.match(r'-?[0-9]+', raw)
        if match is None:
            return PropertyEvidence('invalid', 'integer', None, 'Alice integer parser has no valid prefix')
        value = int(match.group())
        if not -(2**31) <= value < 2**31:
            return PropertyEvidence('unverified', 'integer', None, 'integer overflow behavior is outside contract')
        note = 'integer prefix differs from raw token' if match.end() != len(raw) else 'applied integer'
        return PropertyEvidence('applied', 'integer', float(value), note)
    # The raw structural reader has already validated finite numeric syntax.
    if not re.fullmatch(r'-?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)', raw):
        return PropertyEvidence('unverified', 'real', None, 'raw number syntax outside verified Alice decimal subset')
    value = float(raw)
    if abs(value) > 3.4028234663852886e38:
        return PropertyEvidence('unverified', 'real', None, 'outside finite float32 representation')
    return PropertyEvidence('applied', 'real', value, 'applied additive statistic; real-number approximation of engine float32')


def fixed_decimal(raw, lower, upper, *, upper_inclusive=False):
    if not re.fullmatch(r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)', raw):
        return None
    value = float(raw)
    if lower <= value < upper or upper_inclusive and value == upper:
        return value
    return None


def research_supply_entries(node, goods):
    if not node.is_group or node.operator != '=':
        raise ScriptError(f'{node.start}: expected research supply_cost group')
    rows = []
    for good in node.children:
        value = (fixed_decimal(good.value, -(2**48), 2**48)
                 if good.key in goods and not good.is_group and good.operator == '=' else None)
        if value is None:
            raise ScriptError(f'{good.start}: invalid research supply quantity or commodity {good.key!r}')
        if value:
            rows.append({'commodity': good.key, 'value': value, 'raw': good.value, 'source': str(good.start)})
    return rows


def named_entries(node: Node) -> None:
    for child in node.children:
        if child.key is None:
            raise ScriptError(f'{child.start}: free entry outside list context')


def effect_body(definition: Node, kind: str) -> Node | None:
    from lib_1966_parser import member
    named_entries(definition)
    body = member(definition, 'effect') if kind == 'invention' else definition
    if body is not None:
        if not body.is_group or body.operator != '=':
            raise ScriptError(f'{body.start}: expected assigned effect group')
        named_entries(body)
    return body


def numeric_modifier_entries(scope: Node) -> list[tuple[Node, str, float | None]]:
    if not scope.is_group or scope.operator != '=':
        raise ScriptError(f'{scope.start}: expected assigned unit modifier group')
    result = []
    for child in scope.children:
        if child.key is None:
            raise ScriptError(f'{child.start}: free entry in unit modifier')
        key = canonical_stat(child.key)
        # Preserve repeated numeric assignments. Alice's generated member parser
        # assigns in source order; folding happens per physical block, not here.
        if child.operator != '=' or (child.is_group and key in VARIABLE):
            raise ScriptError(f'{child.start}: property outside scalar numeric unit-modifier contract: {child.key}')
        if child.is_group:
            # Preserve unsupported structures for an explicit semantic limitation;
            # never reinterpret commodity amounts as scalar unit-stat effects.
            result.append((child, key, None))
        else:
            result.append((child, key, number(child.value, child.start)))
    return result


# parser_defs.txt unit_definition/unit_modifier_body; modifiers.hpp 265-289.
# These names share storage, in BOTH parser contexts. The display name depends
# on the unit's domain, not on the spelling used by the script author.
SHARED_FIELDS = (('attack', 'gun_power'), ('defence', 'hull'),
                 ('reconnaissance', 'fire_range'), ('discipline', 'evasion'),
                 ('siege', 'torpedo_attack'))


def applied_stat(key: str, domain: str) -> str:
    if domain not in {'land', 'naval'}:
        raise ValueError('unit domain required')
    key = canonical_stat(key)
    for land, naval in SHARED_FIELDS:
        if key in {land, naval}:
            return land if domain == 'land' else naval
    return key


def strength_capacity(base, assignments, active):
    """Candidate capacity for one type and one explicit set of active research."""
    declared = base + sum(row['value'] for row in assignments
                          if active is None or (row['kind'], row['invention']) in active)
    return declared, max(1., declared)


def project_unit(data: dict, assignments: list[dict], engine: str = ADOPTED) -> dict:
    """Fold parser members first, then add distinct modifier bodies.

    RAW inventory is unchanged. Every applied, overwritten or excluded occurrence
    retains its physical source; unknown V2 semantics never produces numbers.
    Defaults reflect the initialized fields and the unit-definition finish step.
    They do not create baseline script occurrences. Float arithmetic approximates
    engine float32.
    """
    domain = data['unit_domain']
    if engine == V2:
        return {'engine': engine, 'stats': {}, 'status': 'unverified'}
    if engine not in ALICE_PROFILES:
        raise ValueError('unknown engine')
    keys = {applied_stat(s, domain) for s in VARIABLE}
    keys.update(data['raw_stats'])
    if engine == ADOPTED:
        keys.add('max_strength')
    if engine in {PREVIOUS, ADOPTED} and domain == 'naval':
        keys.add('limit_per_port')
    bases = {}
    base_shadowed = {}
    nodes = data.get('numeric_properties', list(data['property_nodes'].values()))
    for node in nodes:
        if canonical_stat(node.key) not in data['raw_stats'] and not (
                engine == ADOPTED and canonical_stat(node.key) == 'max_strength'):
            continue
        key = applied_stat(node.key, domain)
        if key in bases:
            base_shadowed.setdefault(key, []).append(bases[key])
        e = property_evidence(node.key, '' if node.is_group else node.value, 'base', engine)
        bases[key] = {'raw_stat': node.key, 'raw_value': node.value,
                      'source': str(node.start), 'value': e.value, 'status': e.status}

    # block_id is the physical scope occurrence (not just owner/scope spelling).
    # Distinct repeated scope blocks are accumulated by culture.cpp.
    groups = {}
    for index, item in enumerate(assignments):
        block = item.get('block_id', ('standalone', index))
        key = applied_stat(item['stat'], domain)
        groups.setdefault((block, key), []).append(item)
        keys.add(key)
    selected, shadowed, excluded = {}, {}, {}
    for (_, key), occurrences in groups.items():
        last = occurrences[-1]
        e = property_evidence(last.get('raw_stat', last['stat']), last['raw_value'], 'modifier', engine)
        winner = dict(last, source=f"{last['source_file']}:{last['line']}:{last['column']}",
                      applied_stat=key, value=e.value, status=e.status)
        shadowed.setdefault(key, []).extend(dict(x, applied_stat=key) for x in occurrences[:-1])
        (selected if e.status == 'applied' else excluded).setdefault(key, []).append(winner)
    stats = {}
    for key in sorted(keys):
        # Do not create a second projection under a cross-domain spelling.
        if applied_stat(key, domain) != key:
            continue
        b = bases.get(key)
        if b is None:
            # Only variable members have verified zero defaults here.
            b = {'value': 0., 'status': 'applied', 'source': 'engine zero default'} if key in {applied_stat(s, domain) for s in VARIABLE} else {'value': None, 'status': 'unverified', 'source': None}
            if key == 'max_strength' and engine == ADOPTED:
                b = {'value': 3.0 if domain == 'land' else 100.0,
                     'status': 'applied', 'source': 'engine domain default'}
            if key == 'limit_per_port' and engine in {PREVIOUS, ADOPTED}:
                b = {'value': -1.0, 'status': 'applied', 'source': 'engine unlimited default'}
        if key == 'discipline' and domain == 'land' and b['status'] == 'applied' and b['value'] <= 0:
            # Alice's unit_definition::finish normalizes land discipline before modifiers.
            b = dict(b, value=1.0, normalization='land base discipline at or below zero becomes 1')
        included = selected.get(key, [])
        omitted = excluded.get(key, [])
        stats[key] = {'status': ('applied_subset' if omitted else 'applied') if b['status'] == 'applied' else b['status'],
                      'baseline': b['value'],
                      'final': b['value'] + sum(x['value'] for x in included) if b['status'] == 'applied' else None,
                      'baseline_origin': b, 'base_superseded': base_shadowed.get(key, []),
                      'assignments': included, 'superseded': shadowed.get(key, []),
                      'excluded': len(omitted), 'excluded_assignments': omitted}
    if engine == ADOPTED:
        strength = stats['max_strength']
        if strength['final'] is not None:
            declared = strength['baseline']
            rows = strength['assignments']
            total, capacity = strength_capacity(declared, rows, active=None)
            strength.update(declared_baseline=declared, declared_final=total,
                            baseline=max(1., declared), final=capacity)
    return {'engine': engine, 'stats': stats, 'status': 'static_conditional_projection'}


def projected_stat(raw: str, stat: str, assignments: list[dict], engine: str) -> dict:
    """An applied additive subset, never a full battle/economy simulation."""
    base = property_evidence(stat, raw, 'base', engine)
    if base.status != 'applied':
        return {'status': base.status, 'baseline': None, 'final': None, 'assignments': [], 'excluded': len(assignments)}
    included = []
    excluded = 0
    for item in assignments:
        e = property_evidence(item.get('raw_stat', stat), item.get('raw_value', str(item['value'])), 'modifier', engine)
        if e.status == 'applied':
            included.append(dict(item, value=e.value))
        else:
            excluded += 1
    return {'status': 'applied_subset' if excluded else 'applied', 'baseline': base.value,
            'final': base.value + sum(x['value'] for x in included), 'assignments': included, 'excluded': excluded}


def report_modifier_semantics(files, known_units, rep, engine=ALICE, goods=()):
    """One finding per physical property, before global expansion; all properties
    are inspected, including those outside the normative catalog."""
    from lib_1966_parser import parse_file, unique_definitions
    count = 0
    for file in sorted(files):
        contextual: set[str] = set()
        kind = 'technology' if '/technologies/' in '/' + file.replace('\\', '/') else 'invention'
        for definition in unique_definitions(parse_file(file).definitions).values():
            body = effect_body(definition, kind)
            if body is None:
                continue
            for scope in body.children:
                if scope.key not in known_units | {'army_base', 'navy_base'}:
                    contextual.add(scope.key)
                    continue
                for node, key, value in numeric_modifier_entries(scope):
                    count += 1
                    if engine == ADOPTED and key == 'supply_cost':
                        research_supply_entries(node, goods)
                        continue
                    if engine == V2 and key != 'naval_attrition':
                        continue
                    e = property_evidence(node.key, node.value if not node.is_group else '', 'modifier', engine)
                    if node.keyword != key:
                        rep.add('INFO', f'{node.key} -> {key}: alias verified for Alice only; raw spelling retained',
                                code='confirmed_alias', category='engine_semantics', unit=scope.key if scope.key in known_units else None, scope=scope.key, stat=key,
                                source=str(node.start), engine=engine, evidence='pinned_engine_schema', uncertainty='V2 alias unverified')
                    if e.status != 'applied' or (value is not None and e.value != value):
                        rep.add('WARN', f'{scope.key} {key}: raw={node.value if not node.is_group else "group (preserved, not scalar)"}; {engine}={e.value}; {e.status}: {e.note}',
                                code='modifier_semantics', category='engine_semantics', engine=engine,
                                source=str(node.start), unit=scope.key if scope.key in known_units else None, scope=scope.key, stat=key, evidence='pinned_engine_source',
                                uncertainty='selected profile evidence only; see scoped native findings', cause=key)
        if contextual:
            rep.add('INFO', f'Non-unit fields/scopes inventoried, not added to unit stats: {", ".join(sorted(contextual))}',
                    code='context_effects', category='source_scope', source=file,
                    evidence='structural_inventory', uncertainty='national/production/metadata semantics outside additive model', cause='conditional_runtime')
    rep.add('INFO', f'Inspected {count} physical unit-modifier properties; unsupported/unmodelled properties are not promoted to applied common progression.',
            code='semantic_inventory', category='engine_semantics', engine=engine)
    return count
