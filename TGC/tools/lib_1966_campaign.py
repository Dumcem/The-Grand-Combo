"""Temporal contract of the campaign recap scripts and declared composition."""
from datetime import date
import re

from lib_1966_parser import ScriptError, member, parse_file, read_text, scalar, unique_definitions


ORIGINAL = 'tgc_original_campaign_recap'
EXTENSION = 'tgc_extension_campaign_recap'
DECISIONS = 'decisions/TGC_Campaign_Milestones.txt'
EVENTS = {
    ORIGINAL: ('events/TGC_Campaign_Milestones.txt', '990401'),
    EXTENSION: ('events/TGC_Extension_Milestone.txt', '990402'),
}
AUTOMATIC_IDS = {ORIGINAL: '990403', EXTENSION: '990404'}
PENDING = 'tgc_campaign_recap_pending'
RECOVER = 'tgc_campaign_recap_recover'

# any_country may exclude the current country. Check that country separately.
LOCAL_PENDING = ('has_country_flag', '=', PENDING)
OTHER_PENDING = ('any_country', '=', [LOCAL_PENDING])
NO_RECAP_PENDING = [('NOT', '=', [LOCAL_PENDING]), ('NOT', '=', [OTHER_PENDING])]


def read_campaign_date(file, field):
    text = re.sub(r'--\[(=*)\[.*?\]\1\]', '\n', read_text(file), flags=re.DOTALL)
    text = re.sub(r'--[^\n]*', '', text)
    assignments = re.findall(rf'^[ \t]*{field}[ \t]*=[ \t]*([^\n]*)', text, flags=re.MULTILINE)
    if len(assignments) != 1:
        raise ScriptError(f'{file}: unique quoted campaign {field} required')
    match = re.fullmatch(r"""(['"])([0-9]+\.[0-9]+\.[0-9]+)\1[ \t]*[,;]?[ \t]*""", assignments[0])
    if match is None:
        raise ScriptError(f'{file}: invalid campaign {field}')
    try:
        return date(*(int(v) for v in match[2].split('.')))
    except ValueError as exc:
        raise ScriptError(f'{file}: invalid campaign {field}') from exc


def campaign_decisions(inventory):
    return recap_decisions(parse_file(inventory.require(DECISIONS)).definitions)


def recap_decisions(definitions):
    root = unique_definitions(definitions)
    if set(root) != {'political_decisions'}:
        raise ScriptError(f'{DECISIONS}: expected a single political_decisions container')
    return unique_definitions(root['political_decisions'].children)


def milestone_date(decision):
    potential = member(decision, 'potential', required=True)
    try:
        return date(int(scalar(potential, 'year', required=True)), 1, 1)
    except ValueError as exc:
        raise ScriptError(f'{potential.start}: invalid campaign milestone year') from exc


def temporal_contract(inventory):
    defines = inventory.selected.get('common/defines.lua')
    decisions = campaign_decisions(inventory) if DECISIONS in inventory.selected else {}
    original = milestone_date(decisions[ORIGINAL]) if ORIGINAL in decisions else None
    extension = milestone_date(decisions[EXTENSION]) if EXTENSION in decisions else None
    return {
        'start_date': read_campaign_date(defines.file, 'start_date') if defines else None,
        'original_milestone': original,
        'extension_milestone': extension,
        'development_horizon': extension,
        'nominal_end_date': read_campaign_date(defines.file, 'end_date') if defines else None,
    }


def _shape(nodes):
    return [(n.key, n.operator, _shape(n.children) if n.is_group else n.value) for n in nodes]


def validate_recap_decisions(decisions, *, timeline, alice=False):
    """Constrain the full carrier before any intentional drift is excluded."""
    milestones = (ORIGINAL, EXTENSION) if timeline else (ORIGINAL,)
    expected = {RECOVER, *milestones} if alice else set(milestones)
    if set(decisions) != expected:
        raise ScriptError(f'{DECISIONS}: unexpected or missing recap decisions')

    def check(key, alert, potential, allow, effect):
        decision = decisions[key]
        fields = [('picture', '=', 'cogs_red'), ('alert', '=', alert), ('potential', '=', potential),
                  ('allow', '=', allow), ('effect', '=', effect), ('ai_will_do', '=', [('factor', '=', '0')])]
        if _shape(decision.children) != fields:
            raise ScriptError(f'{decision.start}: recap has unexpected gates, alert, or effects')

    for key in milestones:
        year = milestone_date(decisions[key]).year
        potential = [('ai', '=', 'no'), ('year', '=', str(year))]
        if key == ORIGINAL and timeline:
            cutoff = str(milestone_date(decisions[EXTENSION]).year)
            potential.append(('NOT', '=', [('year', '=', cutoff)]))
        if not alice:
            check(key, 'no', potential, [('year', '=', str(year))], [('country_event', '=', EVENTS[key][1])])
            continue
        effect = [('set_global_flag', '=', key + '_acknowledged'),
                  ('set_country_flag', '=', PENDING), ('country_event', '=', EVENTS[key][1])]
        check(key, 'no', potential, NO_RECAP_PENDING, effect)

    if not alice:
        return

    # A switched-away country may retain the lock. Other humans keep control
    # of their own pending windows, including in an already recognized MP game.
    abandoned = [('ai', '=', 'yes'), LOCAL_PENDING]
    pending = ('OR', '=', [LOCAL_PENDING, ('any_country', '=', abandoned)])
    clear = ('clr_country_flag', '=', PENDING)
    check(RECOVER, 'no', [('ai', '=', 'no'), pending], [pending],
          [clear, ('any_country', '=', [('limit', '=', abandoned), clear])])


def _validate_recap_events(event_file, key, year, alice):
    definitions = parse_file(event_file).definitions
    manual = EVENTS[key][1]
    automatic = AUTOMATIC_IDS[key]
    ids = [manual, automatic] if alice else [manual]
    if (any(event.key != 'country_event' for event in definitions)
            or [scalar(event, 'id', required=True) for event in definitions] != ids):
        raise ScriptError(f'{event_file}: unexpected recap event IDs')

    options = [
        [('name', '=', option), ('clr_country_flag', '=', PENDING)]
        for option in ('tgc_campaign_continue', 'alice_offer_end_game')
    ]
    if not alice:
        options = [option[:1] for option in options]
    other_human = ('any_country', '=', [('ai', '=', 'no'), ('NOT', '=', [('tag', '=', 'THIS')])])
    ack = key + '_acknowledged'
    gates = [
        ('ai', '=', 'no'), ('year', '=', str(year)),
        ('NOT', '=', [('year', '=', str(year + 1))]),
        ('OR', '=', [
            ('AND', '=', [('has_global_flag', '=', 'project_alice'),
                          ('has_global_flag', '=', 'alice_single_player')]),
            ('AND', '=', [('NOT', '=', [('has_global_flag', '=', 'project_alice')]),
                          ('NOT', '=', [('has_global_flag', '=', 'multi_player_game')]),
                          ('NOT', '=', [other_human])]),
        ]),
        ('NOT', '=', [('has_global_flag', '=', ack)]),
        *NO_RECAP_PENDING,
    ]
    for event, event_id in zip(definitions, ids):
        header = [('id', '=', event_id), ('title', '=', key + '_title'),
                  ('desc', '=', key + '_text'), ('picture', '=', 'end_game')]
        if event_id == automatic:
            header += [('fire_only_once', '=', 'yes'), ('trigger', '=', gates),
                       ('immediate', '=', [('set_global_flag', '=', ack), ('set_country_flag', '=', PENDING)])]
        else:
            header.append(('is_triggered_only', '=', 'yes'))
        if (_shape([n for n in event.children if n.key != 'option']) != header
                or [_shape(n.children) for n in event.children if n.key == 'option'] != options):
            raise ScriptError(f'{event.start}: recap has unexpected gates, effects or default option')


def validate_campaign(inventory, *, timeline, alice=False):
    """Validate the narrow allowlist for these deliberately informational events."""
    dates = temporal_contract(inventory)
    original = dates['original_milestone']
    extension = dates['extension_milestone']
    start = dates['start_date']
    end = dates['nominal_end_date']
    if start != date(1836, 1, 1) or end != date(9999, 1, 1):
        raise ScriptError('effective campaign must set start_date to 1836-01-01 and end_date to 9999-01-01')
    if original != date(1936, 1, 1):
        raise ScriptError('original campaign recap must start in 1936')
    if timeline and (extension is None or not original < extension < end):
        raise ScriptError('extension milestone must follow the original milestone and precede the nominal end')
    if not timeline and extension is not None:
        raise ScriptError('extension milestone must be absent from Core')

    decisions = campaign_decisions(inventory)
    validate_recap_decisions(decisions, timeline=timeline, alice=alice)
    expected = (ORIGINAL, EXTENSION) if timeline else (ORIGINAL,)
    for key in expected:
        _validate_recap_events(inventory.require(EVENTS[key][0]), key, milestone_date(decisions[key]).year, alice)
    if not timeline and EVENTS[EXTENSION][0] in inventory.selected:
        raise ScriptError('extension recap event must be absent from Core')

    # Check all effective script sources for legacy calls or collisions without
    # parsing unrelated effects outside the scope of this validator.
    event_ids = {'55', *AUTOMATIC_IDS.values(), *(event_id for _, event_id in EVENTS.values())}
    for rel, source in inventory.selected.items():
        if not rel.startswith(('events/', 'decisions/', 'common/')) or not rel.endswith('.txt'):
            continue
        text = read_text(source.file, encoding='latin-1')
        text = re.sub(r'"[^"\n]*"|#[^\n]*', '', text)
        if re.search(r'\boption_end_game\s*=|\bcountry_event\s*=\s*(?:\{\s*id\s*=\s*)?55\b', text):
            raise ScriptError(f'{source.file}: legacy campaign conclusion reference')
        # A recap's own event block has the same opening tokens as a grouped
        # call. The exact event contents above already exclude nested calls.
        allowed = {
            matching_id for key, (path, event_id) in EVENTS.items() if key in expected and path == rel
            for matching_id in (event_id, AUTOMATIC_IDS[key])
        }
        called = set(re.findall(r'\bcountry_event\s*=\s*(?:\{\s*id\s*=\s*)?(\d+)\b', text)) & event_ids
        if called - allowed and rel != DECISIONS:
            raise ScriptError(f'{source.file}: campaign recaps must open through their decisions')
        if rel.startswith('events/'):
            found = set(re.findall(r'\bid\s*=\s*(\d+)\b', text)) & event_ids
            if found - allowed:
                raise ScriptError(f'{source.file}: legacy or colliding campaign event ID {sorted(found - allowed)}')
    return dates
