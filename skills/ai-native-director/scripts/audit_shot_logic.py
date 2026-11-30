#!/usr/bin/env python3
"""Check a versioned shot brief against the actual portable prompt, not media.

Usage: python audit_shot_logic.py brief.json candidates.json
See the worked input in test_shot_logic.py. Use literal excerpts for annotations.
"""
import argparse
import json
import math
import re
from pathlib import Path

from audit_prompt_contract import TAG, tags_in


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(x):
    return isinstance(x, str) and bool(x.strip())


def tag(x):
    return text(x) and TAG.fullmatch(x) and tags_in(x) == {x}


def number(x):
    return type(x) in (float, int) and math.isfinite(x)


def pair(x):
    return isinstance(x, list) and len(x) == 2 and all(number(n) for n in x) and 0 <= x[0] < x[1]


def tokens(x, label):
    require(isinstance(x, list) and all(tag(t) for t in x) and len(set(x)) == len(x), label)
    return set(x)


def indexed(rows):
    require(isinstance(rows, list), 'shot list required')
    out = {}
    for row in rows:
        require(isinstance(row, dict) and tag(row.get('id')) and row['id'] not in out,
                'unique exact shot IDs required')
        out[row['id']] = row
    return out


def choices(xs):
    return isinstance(xs, list) and bool(xs) and all(text(x) for x in xs)


TIME = re.compile(r'(?<![\d.])(\d+(?:\.\d+)?)\s*s?\s*[-–—]\s*(\d+(?:\.\d+)?)\s*s\b', re.I)
DIALOGUE = re.compile(r'(?m)^DIALOGUE:[ \t]*')
UTTERANCE = re.compile(r'(@[^\s:]+)\s*:\s*(?:"(.*)"|“(.*)”)')
TONE = re.compile(r'(?:\[[^][\n]+\])(?: \[[^][\n]+\])*')


def speech_pattern(turn):
    require(isinstance(turn, dict) and tag(turn.get('speaker')), 'exact speaker required')
    parts, inline = turn.get('parts'), turn.get('inline', True)
    require(isinstance(parts, list) and parts and type(inline) is bool, 'spoken parts and boolean inline required')
    result = []
    for idx, part in enumerate(parts):
        require(isinstance(part, dict) and text(part.get('words')), 'exact phrase required')
        cues = part.get('cues', [])
        require(isinstance(cues, list) and all(text(c) and TONE.fullmatch(c) for c in cues), 'bad cue option')
        require(not inline or idx != 0 or cues, 'portable first phrase needs a delivery cue')
        prefix = '(?:' + '|'.join(map(re.escape, cues)) + ') ' if inline and cues else ''
        result.append(prefix + re.escape(part['words']))
    return ' '.join(result)


def audit(source, candidates):
    require(isinstance(source, dict) and text(source.get('version')), 'versioned source required')
    views = source.get('views')
    require(isinstance(views, dict) and all(tag(k) and isinstance(v, list) and v and
            all(isinstance(a, list) and len(a) == 2 and all(text(x) for x in a) for a in v)
            for k, v in views.items()), 'registered view -> [station, facing] pairs required')
    src, got = indexed(source.get('shots')), indexed(candidates)
    require(bool(src), 'source shots required')
    script = source.get('speech_order')
    if script is not None:
        require(isinstance(script, list) and all(isinstance(t, dict) and text(t.get('part_id'))
                and tag(t.get('speaker')) and text(t.get('words')) for t in script)
                and len({t['part_id'] for t in script}) == len(script), 'unique script part IDs and exact words required')
    assigned = []
    issues, pending, notes = [], [], []
    def add(out, sid, reason):
        out.append({'shot': sid, 'reason': reason})
    if list(src) != list(got):
        add(issues, None, 'missing, extra or out-of-order shots')
    for sid, s in src.items():
        if sid not in got:
            continue
        g = got[sid]
        prompt = g.get('prompt')
        require(text(prompt), 'candidate prompt required')
        prompt = prompt.replace('\r\n', '\n').strip()
        marks = list(DIALOGUE.finditer(prompt))
        body = prompt[:marks[0].start()] if marks else prompt
        tail = prompt[marks[0].end():].strip() if marks else ''
        if len(marks) > 1 or (marks and not re.search(r'\n[ \t]*\n\Z', body)):
            add(issues, sid, 'dialogue must be one final, separated block')
        mode = s.get('mode')
        require(mode in ('still', 'video'), 'still/video mode required')
        span = s.get('span')
        if mode == 'video':
            require(pair(span), 'source clip span required')
        header = re.match(r'^(?:\[([^\]]+)\]\s*)?(@[^\s\[]+)\s+\[[^\]\n]+\]\s*:', body)
        if not header or header[2] != sid:
            add(issues, sid, 'wrong shot header')
        elif mode == 'video':
            header_time = TIME.fullmatch(header[1] or '')
            if not header_time or list(map(float, header_time.groups())) != span:
                add(issues, sid, 'wrong clip interval')
        required = tokens(s.get('visible'), 'exact visible non-location tags required')
        require('camera' in s and not (required & views.keys()), 'separate camera and entity roles')
        cam = s['camera']
        primary = None
        if cam is not None:
            require(isinstance(cam, dict) and all(text(cam.get(k)) for k in ('from', 'toward')),
                    'camera station and sightline required')
            options = [k for k, coords in views.items() if [cam['from'], cam['toward']] in coords]
            if cam.get('view') in options:
                primary = cam['view']
            elif len(options) == 1 and not cam.get('view'):
                primary = options[0]
            else:
                add(pending, sid, 'no unique verified primary view for this station and sightline')
            if g.get('master_version') != source['version']:
                add(pending, sid, 'missing or stale master version')
        turns = s.get('turns')
        require(isinstance(turns, list) and (mode == 'video' or not turns), 'turn list; storyboard stills are silent')
        if bool(turns) != bool(marks):
            add(issues, sid, 'missing or unrequested dialogue')
        rows = tail.splitlines() if tail else []
        if len(rows) != len(turns):
            add(issues, sid, 'wrong turn count or extra content after dialogue')
        windows = g.get('voice_texts', [])
        require(isinstance(windows, list), 'voice_texts must list verbatim direction excerpts')
        if len(windows) != len(turns):
            add(issues, sid, 'missing or extra speaking window')
        picture = body
        previous = []
        used = set()
        for i, turn in enumerate(turns):
            pattern = speech_pattern(turn)
            if script is not None:
                assigned.append({'part_id': turn.get('part_id'), 'speaker': turn['speaker'],
                                 'words': ' '.join(p['words'] for p in turn['parts'])})
            parsed = UTTERANCE.fullmatch(rows[i]) if i < len(rows) else None
            if not parsed or parsed[1] != turn['speaker']:
                add(issues, sid, f'turn {i+1}: attribution/format')
            elif not re.fullmatch(pattern, parsed[2] if parsed[2] is not None else parsed[3]):
                add(issues, sid, f'turn {i+1}: cue position or verbatim words')
            if i >= len(windows):
                continue
            excerpt = windows[i]
            if not text(excerpt) or body.count(excerpt) != 1 or excerpt in used:
                add(issues, sid, f'turn {i+1}: speaking direction not uniquely present in prompt')
                continue
            used.add(excerpt)
            # The annotation denotes an audio-only clause, not general picture prose.
            if tags_in(excerpt) - {turn['speaker']}:
                add(issues, sid, f'turn {i+1}: unexpected binding in audio-only clause')
            picture = picture.replace(excerpt, '', 1)
            times = list(TIME.finditer(excerpt))
            if len(times) != 1:
                add(issues, sid, f'turn {i+1}: one explicit speaking interval required')
                continue
            if not any(c.isalpha() for c in TIME.sub('', excerpt)):
                add(issues, sid, f'turn {i+1}: time alone does not direct the speaker')
            facts = turn.get('direction_any', {})
            require(isinstance(facts, dict) and all(text(k) and choices(v) for k, v in facts.items()),
                    'direction_any maps source constraints to wording alternatives')
            for field, alternatives in facts.items():
                if not any(x.casefold() in excerpt.casefold() for x in alternatives):
                    add(issues, sid, f'turn {i+1}: missing speech direction for {field}')
            a, b = map(float, times[0].groups())
            bounds = turn.get('bounds', span)
            require(pair(bounds) and span[0] <= bounds[0] < bounds[1] <= span[1], 'invalid source speech bounds')
            if not bounds[0] <= a < b <= bounds[1]:
                add(issues, sid, f'turn {i+1}: outside allowed speaking window')
            overlap = turn.get('allow_overlap', False)
            require(type(overlap) is bool, 'overlap must be a boolean')
            if previous and (a < previous[-1][0] or any(a < end and start < b and
                    (not overlap or owner == turn['speaker']) for start, end, owner in previous)):
                add(issues, sid, f'turn {i+1}: reordered or unauthorized overlapping speech')
            previous.append((a, b, turn['speaker']))
            basis = turn.get('basis', 'estimate')
            minimum = turn.get('min_s')
            require(basis in ('estimate', 'timed_read', 'recording'), 'invalid timing basis')
            if basis != 'estimate':
                require(text(turn.get('evidence')) and minimum is not None, 'timed speech needs duration and evidence')
            if minimum is not None:
                require(number(minimum) and minimum > 0, 'positive speech duration required')
                if minimum > b - a + 1e-6:
                    add(issues, sid, f'turn {i+1}: {minimum - (b-a):.2f}s speech shortfall ({basis})')
            if basis == 'estimate':
                add(notes, sid, f'turn {i+1}: intended timing only')
        expected = required | ({primary} if primary is not None else set())
        actual = tags_in(picture) - {sid}
        for name in sorted(expected - actual):
            add(issues, sid, f'missing picture tag {name}')
        for name in sorted(actual - expected):
            add(issues, sid, f'unexpected picture tag {name}')
        bound = tokens(s.get('required_bindings', []), 'unique required visual bindings needed')
        if primary is not None or cam is None:
            require(bound <= expected, 'required binding must be visible in this shot')
        if 'visual_refs' in g:
            refs = tokens(g['visual_refs'], 'unique declared visual bindings required')
            for name in sorted(refs - expected):
                add(issues, sid, f'unexpected declared visual binding {name}')
            for name in sorted(bound - refs):
                add(issues, sid, f'missing required visual binding {name}')
        elif bound:
            add(pending, sid, 'required visual bindings not supplied for comparison')
        excluded = s.get('excluded_picture_phrases', [])
        require(isinstance(excluded, list) and all(text(x) for x in excluded), 'excluded picture phrases must be text')
        for phrase in excluded:
            if phrase.casefold() in picture.casefold():
                add(issues, sid, f'source contradicts picture cue: {phrase}')
        anchors = cam.get('anchor_any') if cam else None
        if anchors is not None:
            require(choices(anchors), 'anchor_any must have source alternatives')
            if not any(x.casefold() in picture.casefold() for x in anchors):
                add(issues, sid, 'required visible geography cue absent')
        needs, clauses = s.get('moves'), g.get('move_texts', [])
        require(isinstance(needs, list) and isinstance(clauses, list), 'ordered movement/instant requirements needed')
        if len(needs) != len(clauses):
            add(issues, sid, 'actor direction missing or extra')
        for move, clause in zip(needs, clauses):
            require(isinstance(move, dict) and move.get('owner') in required and
                    isinstance(move.get('steps'), list) and move['steps'] and all(choices(x) for x in move['steps']),
                    'movement must name a visible owner and ordered observable alternatives')
            if not text(clause) or picture.count(clause) != 1 or move['owner'] not in tags_in(clause):
                add(issues, sid, 'actor direction not grounded in the picture prose')
                continue
            rest = clause.casefold()
            for alternatives in move['steps']:
                matches = [(p, len(x)) for x in map(str.casefold, alternatives) if (p := rest.find(x)) != -1]
                if not matches:
                    add(issues, sid, f'{move["owner"]}: missing or reordered action/instant cue {alternatives}')
                    break
                p, n = min(matches)
                rest = rest[p+n:]
    if script is not None and [(x['part_id'], x['speaker'], x['words']) for x in script] != [
            (x['part_id'], x['speaker'], x['words']) for x in assigned]:
        add(issues, None, 'dialogue assignment omits, repeats, changes or reorders an approved script part')
    return {'prompt_check': 'FAIL' if issues else ('PENDING' if pending else 'PASS'),
            'issues': issues, 'pending': pending, 'notes': notes, 'media': 'NOT_ASSESSED'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('candidates', type=Path)
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.source.read_text()), json.loads(args.candidates.read_text()))
    except (ValueError, TypeError, OSError) as err:
        print(json.dumps({'prompt_check': 'INVALID', 'error': str(err)}))
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return {'PASS': 0, 'FAIL': 1, 'PENDING': 3}[result['prompt_check']]


if __name__ == '__main__':
    raise SystemExit(main())
