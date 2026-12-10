"""Conservative research bounds and bounded Alice 1.3.0 functional scenarios.

No country/save simulation or V2 projection. Pinned sources:
commands.cpp can_start_research/can_start_naval_unit_construction;
ai.cpp build_ships/update_ships; military.cpp is_*_better/upgrade_ship;
culture.cpp discover_inventions. All under schombert/Project-Alice v1.3.0.
"""
from collections import Counter, deque
from datetime import date
from fractions import Fraction
import re
import struct

from lib_1966_parser import ScriptError, member, scalar, parse_file, read_text
from lib_1966_semantics import ADOPTED, ALICE, ALICE_PROFILES, CANDIDATE


def alice_research_atom(node, definitions):
    """Resolve a supported equality using Alice's technology-first lookup."""
    if node.is_group or node.operator != '=':
        return None, None
    if node.keyword == 'invention':
        name, positive = node.value, True
    elif node.value.lower() in {'yes', '1', 'no', '0'}:
        name, positive = node.key, node.value.lower() in {'yes', '1'}
    else:
        return None, None
    for kind in ('technology', 'invention'):
        key = kind, name
        if key in definitions:
            return key, positive
    return None, None


def necessary_literals(nodes, definitions, *, disjunction=False, negate=False):
    """Necessary signed atoms only; De Morgan preserves conservative OR bounds.

    Alice NOT wraps an implicit OR (tr_scope_not), then inverts it: multiple
    direct children must all be false. Unknown predicates/scopes produce no atom,
    never an assumed truth.
    """
    parts = []
    for n in nodes:
        refs = set()
        if n.is_group and n.operator == '=':
            if n.keyword in {'and', 'or', 'not'}:
                refs = necessary_literals(n.children, definitions,
                    disjunction=n.keyword in {'or', 'not'}, negate=negate ^ (n.keyword == 'not'))
        else:
            key, positive = alice_research_atom(n, definitions)
            if key is not None:
                refs = {(key, positive != negate)}
        parts.append(refs)
    if not parts:
        return set()
    return set.intersection(*parts) if disjunction != negate else set.union(*parts)


def technology_predecessors(definitions):
    """Apply Alice's adjacent technology-ID check in registration order."""
    predecessors = {}
    previous, previous_area = None, None
    for key, node in definitions.items():
        if key[0] == 'technology':
            area = scalar(node, 'area', required=True)
            predecessors[key] = previous if previous_area == area else None
            previous, previous_area = key, area
    return predecessors


class ResearchDependencies:
    """Required effects under normal prefix research; extraordinary grants excluded.

    Bounds use necessary POSITIVE closure only; temporal negative conditions never
    remove final sets. A separate bounded search checks acquisition sequences.
    Neither uncertain transitions nor resource limits can prove exclusion.
    """
    def __init__(self, files):
        self.definitions, self.required, self.forbidden = {}, {}, {}
        for file in files:
            kind = 'technology' if '/technologies/' in '/' + file.replace('\\', '/') else 'invention'
            for node in parse_file(file).definitions:
                key = kind, node.key
                if key in self.definitions:
                    raise ScriptError(f'{node.start}: duplicate dependency definition {key}')
                self.definitions[key] = node
        self.predecessors = technology_predecessors(self.definitions)
        keys = set(self.definitions)
        for key, node in self.definitions.items():
            limit = member(node, 'limit') if key[0] == 'invention' else None
            atoms = necessary_literals(limit.children if limit else (), keys)
            self.required[key] = {k for k, positive in atoms if positive}
            self.forbidden[key] = {k for k, positive in atoms if not positive}
            if self.predecessors.get(key):
                self.required[key].add(self.predecessors[key])
        self._closures = {}

    def closure(self, key):
        if key not in self.definitions:
            return None
        if key not in self._closures:
            result, pending = set(), [key]
            while pending:
                item = pending.pop()
                if item not in result:
                    result.add(item)
                    pending.extend(self.required[item])
            self._closures[key] = frozenset(result)
        return self._closures[key]

    @staticmethod
    def owner(item):
        kind = 'technology' if '/technologies/' in '/' + item['source_file'].replace('\\', '/') else 'invention'
        return kind, item['invention']

    def _condition(self, nodes, acquired, op='and'):
        """Three-valued discovery-time predicate, never a final-state invariant.

        Known false AND unknown is false; known true OR unknown is true. Other
        unknowns remain unknown, including country, dates and unsupported scopes.
        This does not use necessary_literals to evaluate an entire condition.
        """
        values = []
        for n in nodes:
            value = None
            if n.operator == '=':
                if n.is_group and n.keyword in {'and', 'or', 'not'}:
                    value = self._condition(n.children, acquired,
                                            'or' if n.keyword in {'or', 'not'} else 'and')
                    if n.keyword == 'not' and value is not None:
                        value = not value
                elif not n.is_group:
                    key, positive = alice_research_atom(n, self.definitions)
                    if key is not None:
                        value = (key in acquired) == positive
            values.append(value)
        if op == 'or':
            return True if True in values else None if None in values else False
        return False if False in values else None if None in values else True

    def _references(self, nodes):
        """All boolean alternatives, including negative refs, for search support.

        Necessary-only closure is insufficient here: an optional OR branch may
        break a cycle. Chance modifiers are deliberately not prerequisite edges.
        """
        refs = set()
        for n in nodes:
            if n.operator != '=':
                continue
            if n.is_group and n.keyword in {'and', 'or', 'not'}:
                refs.update(self._references(n.children))
            elif not n.is_group:
                key, _ = alice_research_atom(n, self.definitions)
                if key is not None:
                    refs.add(key)
        return refs

    def _eligible(self, key, acquired):
        if key[0] == 'technology':
            prior = self.predecessors.get(key)
            # Untimed prefix research; country/date/completion are external.
            return prior is None or prior in acquired
        node = self.definitions[key]
        limit = member(node, 'limit')
        condition = self._condition(limit.children if limit else (), acquired)
        chance = member(node, 'chance')
        possible_chance = None
        if chance is None:
            possible_chance = True  # pinned default 1; never a discovery guarantee
        elif chance.is_group and len(chance.children) == 1:
            raw = scalar(chance, 'base')
            if raw is not None and re.fullmatch(r'[0-9]+(?:\.[0-9]+)?', raw):
                value = float(raw)
                # Only exact binary32 constants justify this int32 conversion.
                # Decimal rounding near 1 or INT32_MAX can change eligibility;
                # do not use host double precision to prove an edge impossible.
                if (value < 2**31 and Fraction(value) == Fraction(raw)
                        and struct.unpack('f', struct.pack('f', value))[0] == value):
                    possible_chance = int(value) > 0
        if condition is False or possible_chance is False:
            return False
        return True if condition is True and possible_chance is True else None

    def _search(self, roots, goal, *, max_definitions=16, max_states=4096):
        """Memoized acquisition states; unknown edges can never prove exclusion.

        Roots plus all modeled references form a closed support: omitted owners
        cannot change a modeled predicate or goal. States encode persistent techs
        and inventions separately by typed keys. Each transition adds one owner,
        tests its current eligibility, and never re-tests an already acquired one.
        Only fully known edges establish a possible static sequence. If an unknown
        edge is encountered, exhaustion is UNKNOWN rather than unreachable.
        """
        result = dict(status='unknown', sequence=None, acquired=None, visited_states=0,
                      scope='untimed static acquisition model; no national/runtime discovery guarantee')
        universe, pending = set(), list(sorted(roots))
        while pending:
            key = pending.pop()
            if key not in self.definitions:
                return dict(result, reason='unresolved acquisition owner')
            if key in universe:
                continue
            universe.add(key)
            if len(universe) > max_definitions:
                return dict(result, reason='definition limit')
            if key[0] == 'technology':
                prior = self.predecessors.get(key)
                if prior:
                    pending.append(prior)
            else:
                limit = member(self.definitions[key], 'limit')
                pending.extend(sorted(self._references(limit.children if limit else ())))
        if max_states < 1:
            return dict(result, reason='state limit')
        order = sorted(universe)
        empty = frozenset()
        paths, queue, unknown = {empty: ()}, deque([empty]), False
        while queue:
            acquired = queue.popleft()
            if goal(acquired):
                return dict(result, status='possibly_reachable', sequence=list(paths[acquired]),
                            acquired=sorted(acquired), visited_states=len(paths), reason='known transition sequence')
            for key in order:
                if key in acquired:
                    continue
                eligible = self._eligible(key, acquired)
                if eligible is None:
                    unknown = True
                if eligible is not True:
                    continue
                nxt = acquired | {key}
                if nxt in paths:
                    continue
                if len(paths) >= max_states:
                    return dict(result, visited_states=len(paths), reason='state limit')
                paths[nxt] = paths[acquired] + (key,)
                queue.append(nxt)
        return dict(result, status='unknown' if unknown else 'proven_unreachable',
                    visited_states=len(paths), reason='unknown transition semantics' if unknown else
                    'exhausted complete modeled state graph')

    def acquisition_path(self, targets, *, max_definitions=16, max_states=4096):
        """Existence of a sequence acquiring all targets, allowing support owners.

        POSSIBLY_REACHABLE means possible in this static model, not guaranteed
        discovery. PROVEN_UNREACHABLE is limited to the modeled ordinary path.
        """
        targets = frozenset(targets)
        return dict(self._search(targets, lambda state: targets <= state,
                                 max_definitions=max_definitions, max_states=max_states),
                    goal='all_targets_acquired', targets=sorted(targets))

    def lower_bound(self, projection, *, max_negative_owners=16,
                    max_definitions=16, max_states=4096):
        result = {'status': 'unverified', 'lower_bound': None,
                  'reachability': 'unverified', 'witness': None,
                  'bound_proof': None,
                  'scope': 'normal prefix research; histories, events, grants and saves not modelled'}
        if projection['status'] != 'applied' or projection['baseline'] is None:
            return dict(result, reason='incomplete applied projection')
        grouped = {}
        # Each owning definition is acquired as a whole. Do not select individual
        # negative fields while dropping positive bodies in that same definition.
        for x in projection['assignments']:
            key = self.owner(x)
            grouped[key] = grouped.get(key, 0.) + x['value']
        if any(k not in self.definitions for k in grouped):
            return dict(result, reason='unresolved contribution owner')
        negatives = sorted(k for k, value in grouped.items() if value < 0)
        if len(negatives) > max_negative_owners:
            return dict(result, reason='enumeration limit', negative_owners=len(negatives))
        lower, best = float('inf'), set()
        provenance = []
        for key in negatives:
            closure = self.closure(key)
            provenance.append({'owner': key, 'required': sorted(closure),
                'forced_positive': [{'owner': k, 'value': grouped[k]} for k in sorted(closure)
                                    if grouped.get(k, 0) > 0]})
        for mask in range(1 << len(negatives)):
            selected = [k for j, k in enumerate(negatives) if mask & (1 << j)]
            acquired = set().union(*(self.closure(k) for k in selected)) if selected else set()
            # Positive prerequisites persist, so their effects must be included.
            # Negative eligibility is temporal: NEVER reject a final set here.
            # Every real state's negative owners have such a positive closure;
            # omitted nonnegative-net owners can only raise its value. Taking the
            # minimum of all these closures is therefore a conservative bound.
            value = projection['baseline'] + sum(grouped.get(k, 0.) for k in sorted(acquired))
            if value < lower:
                lower, best = value, acquired
        search = self._search(grouped, lambda state: projection['baseline'] +
                              sum(grouped.get(k, 0.) for k in sorted(state)) < 0,
                              max_definitions=max_definitions, max_states=max_states) if lower < 0 else {
                                  'status': 'proven_unreachable', 'sequence': None, 'acquired': None,
                                  'visited_states': 0, 'reason': 'nonnegative conservative bound',
                                  'scope': 'normal prefix research only'}
        search['goal'] = 'negative_supply_state'
        witness = None
        if search['status'] == 'possibly_reachable':
            witness = {'value': projection['baseline'] + sum(grouped.get(k, 0.) for k in search['acquired']),
                       'acquired': search['acquired'], 'sequence': search['sequence']}
        return dict(result, status='conditional_bound', lower_bound=lower,
                    bound_proof='necessary_positive_closure_overapproximation',
                    minimizing_acquisition=sorted(best), enumerated_subsets=1 << len(negatives),
                    temporal_search=search, negative_dependencies=provenance,
                    reachability='reachable_in_static_research_model' if witness else 'unverified',
                    witness=witness)


def naval_port_ceiling(limit_per_port, minimum, owned_ports):
    """Finite national ceiling by class. None represents unlimited orders."""
    if limit_per_port is None or limit_per_port < 0:
        return None
    return limit_per_port * sum(level >= minimum for level in owned_ports) if minimum >= 0 else 0


def naval_ai_scenario(units, projections, active, ports, *, overseas=False, shortages=(), engine=ALICE, class_counts=None):
    """Given unlocks/ports, isolate selection from actual AI execution.

    Ties stay sets: the repository inventory does not establish engine unit-ID
    order. Refit excludes known shortages and primary-culture-only units as the
    default get_best_* calls do. Fleet budgets, ownership/control, disarmament,
    war, AI control, current queues and damage fractions are external conditions.
    """
    class_counts = class_counts or {}
    unlocked = {u for u, d in units.items() if d['unit_domain'] == 'naval' and (d['active'] or u in active)}
    rows = {}
    for category in ['transport', 'light_ship', 'big_ship']:
        candidates = sorted(u for u in unlocked if units[u]['unit_type'] == category)
        if not candidates:
            continue
        def base(u, stat):
            return projections[u]['stats'][stat]['baseline']
        if any(base(u, 'hull') is None for u in candidates):
            rows[category] = {'status': 'unverified'}
            continue
        maximum = max(base(u, 'hull') for u in candidates)
        build = [u for u in candidates if base(u, 'hull') == maximum]
        def can_build(u):
            level = base(u, 'min_port_level')
            if level is None or not any(p >= level for p in ports) or (overseas and not units[u]['can_build_overseas']):
                return False
            if engine in {ADOPTED, CANDIDATE}:
                limit = projections[u]['stats'].get('limit_per_port', {}).get('baseline')
                ceiling = naval_port_ceiling(limit, level, ports)
                return ceiling is None or class_counts.get(u, 0) < ceiling
            return True
        locally_buildable = [u for u in candidates if can_build(u)]
        if locally_buildable and engine in {ADOPTED, CANDIDATE}:
            eligible_hull = max(base(u, 'hull') for u in locally_buildable)
            selected_buildable = [u for u in locally_buildable if base(u, 'hull') == eligible_hull]
        else:
            selected_buildable = [u for u in build if u in locally_buildable]
        fields = {'big_ship': ['gun_power', 'hull', 'torpedo_attack'],
                  'light_ship': ['maximum_speed', 'gun_power', 'hull'],
                  'transport': ['maximum_speed', 'hull', 'gun_power']}[category]
        scores = {}
        for u in candidates:
            if units[u].get('primary_culture') or u in shortages:
                continue
            q = projections[u]['stats']
            evasion = q['evasion']
            if evasion['status'] != 'applied' or evasion['final'] is None:
                continue
            selected = 'final' if evasion['final'] > 0 else 'baseline'
            if any(q[s]['status'] != 'applied' or q[s][selected] is None for s in fields):
                continue
            scores[u] = tuple(q[s][selected] for s in fields)
        refit = sorted(u for u, score in scores.items() if score == max(scores.values())) if scores else []
        rows[category] = {'status': 'conditional_scenario', 'unlocked': candidates,
            'base_hull_scores': {u: base(u, 'hull') for u in candidates},
            'locally_buildable': locally_buildable,
            'new_build_candidates': build, 'selected_buildable': selected_buildable,
            'penalized_by_base_hull': [u for u in candidates if u not in build],
            'refit_score_fields': fields, 'refit_scores': scores,
            'refit_candidates': refit, 'refit_unverified': [u for u in candidates
                if u not in scores and not units[u].get('primary_culture') and u not in shortages],
            'assumed_shortages': sorted(shortages),
            'port_fallback': engine in {ADOPTED, CANDIDATE}, 'actual_execution': 'unverified',
            'refit_result': 'type replaced; strength=0.01; repair and fleet composition not simulated'}
    return rows


def campaign_end(inventory):
    source = inventory.selected.get('common/defines.lua')
    if source is None:
        return None
    return read_campaign_end(source.file)


def read_campaign_end(file):
    text = re.sub(r'--\[(=*)\[.*?\]\1\]', '\n', read_text(file), flags=re.DOTALL)
    text = re.sub(r'--[^\n]*', '', text)
    assignments = re.findall(r'^[ \t]*end_date[ \t]*=[ \t]*([^\n]*)', text, flags=re.MULTILINE)
    if len(assignments) != 1:
        raise ScriptError(f'{file}: unique quoted campaign end_date required')
    match = re.fullmatch(r"""(['"])([0-9]+\.[0-9]+\.[0-9]+)\1[ \t]*[,;]?[ \t]*""", assignments[0])
    if match is None:
        raise ScriptError(f'{file}: invalid campaign end_date')
    try:
        return date(*(int(v) for v in match[2].split('.')))
    except ValueError as exc:
        raise ScriptError(f'{file}: invalid campaign end_date') from exc


def horizon_inventory(dependencies, timing, end):
    rows = []
    for key, node in sorted(dependencies.definitions.items()):
        bounds = [timing[k].not_before for k in dependencies.closure(key) if timing[k].not_before is not None]
        year = max(bounds) if bounds else None
        anchor = date(year, 1, 1) if year is not None else None
        status = ('unverified' if anchor is None or end is None else
                  'no_ordinary_use_window' if anchor >= end else 'reference_before_end')
        rows.append({'kind': key[0], 'owner': key[1], 'source': str(node.start),
            'necessary_reference_year': year, 'status': status,
            'research_start_before_end': anchor < end if key[0] == 'technology' and anchor and end else None,
            'acquisition_and_use': 'unverified; completion, discovery and national exceptions not simulated',
            'probability_years_not_gates': list(timing[key].probability_years)})
    return rows


def report_functional(inventory, units, projections, files, timing, dependencies, rep, engine=ALICE):
    naval = {u for u, d in units.items() if d['unit_domain'] == 'naval'}
    # All-unlocked is an explicit stress scenario, not a dated nation or forecast.
    if naval and engine in ALICE_PROFILES:
        levels = sorted({int(projections[u]['stats']['min_port_level']['baseline']) for u in naval
                         if projections[u]['stats']['min_port_level']['baseline'] is not None} | {0})
        for level in levels:
            scenario = naval_ai_scenario(units, projections, naval, [level], engine=engine)
            rep.add('INFO', f'Alice naval AI: all-unlocked scenario, domestic port={level}; '
                'unlock, local eligibility, new-build choice and refit choice remain separate; '
                'no shortages, existing ships or queues assumed; actual execution unverified.',
                code='naval_ai_selection', category='mechanics', engine=engine, cause='naval_ai_selection',
                evidence='pinned_ai_and_military_consumers', data={'port_level': level, 'categories': scenario},
                uncertainty='no country/fleet/market or engine-ID tie ordering simulated; V2 unverified')
    horizon_engine = engine if engine in ALICE_PROFILES else ADOPTED
    end = campaign_end(inventory)
    rows = horizon_inventory(dependencies, timing, end)
    rep.add('INFO', f'Campaign horizon={end}; nominal tree inclusion is not ordinary acquisition or use. '
        f'Status counts={dict(sorted(Counter(r["status"] for r in rows).items()))}; '
        'end-day inclusion/continue-playing cannot supply research, discovery and operational time before the boundary.',
        code='campaign_horizon', category='availability', engine=horizon_engine, evidence='effective_end_date_and_research_gates',
        data={'end_date': end.isoformat() if end else None, 'definitions': rows})
    for row in rows:
        if row['status'] == 'no_ordinary_use_window':
            rep.add('WARN', f'{row["kind"]} {row["owner"]}: necessary reference {row["necessary_reference_year"]} '
                f'has no ordinary use window before {end}; not a guarantee of non-acquisition through grants/history.',
                code='horizon_no_use_window', category='availability', engine=horizon_engine, source=row['source'],
                cause='campaign_horizon', evidence='necessary_research_bound', data=row)
