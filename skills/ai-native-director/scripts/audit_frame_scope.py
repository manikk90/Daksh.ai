#!/usr/bin/env python3
"""Compare source and candidate phase declarations. Does not inspect media."""
import argparse
import json
from pathlib import Path

from audit_prompt_contract import TAG, tags_in


def token(x):
    return isinstance(x, str) and TAG.fullmatch(x) and tags_in(x) == {x}


def index(rows, role):
    if not isinstance(rows, list) or not rows:
        raise ValueError(f'{role}: nonempty phase list required')
    out = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError(f'{role}: phase object required')
        key = row.get('id')
        if not isinstance(key, str) or not key.strip() or key in out:
            raise ValueError(f'{role}: unique phase id required')
        extent = row.get('visible' if role == 'source' else 'depiction')
        if not isinstance(extent, dict) or not all(token(k) and isinstance(v, str) and v.strip() for k, v in extent.items()):
            raise ValueError(f'{key}: tagged extent map required')
        lines = row.get('dialogue')
        if not isinstance(lines, list) or not all(isinstance(p, list) and len(p) == 2 and token(p[0]) and isinstance(p[1], str) and p[1].strip() for p in lines):
            raise ValueError(f'{key}: ordered speaker/line pairs required')
        if role == 'candidate':
            refs, picture = row.get('visual_refs'), row.get('picture')
            if not isinstance(refs, list) or not all(token(r) for r in refs) or len(set(refs)) != len(refs):
                raise ValueError(f'{key}: unique exact visual refs required')
            if not isinstance(picture, str) or not picture.strip():
                raise ValueError(f'{key}: picture prose required')
        out[key] = row
    return out


def audit(source, candidate):
    src, got = index(source, 'source'), index(candidate, 'candidate')
    findings = []
    def record(key, issue, detail):
        findings.append({'id': key, 'issue': issue, 'detail': detail})
    if list(src) != list(got):
        record(None, 'phase_sequence', {'expected': list(src), 'actual': list(got)})
    for key, expected in src.items():
        if key not in got:
            continue
        row = got[key]
        allowed = expected['visible']
        literal = tags_in(row['picture'])
        for issue, delta in (
            ('missing_picture_tag', allowed.keys() - literal),
            ('unexpected_picture_tag', literal - allowed.keys()),
            ('unexpected_visual_ref', set(row['visual_refs']) - allowed.keys()),
        ):
            for tag in sorted(delta):
                record(key, issue, tag)
        for tag in sorted(allowed.keys() | row['depiction'].keys()):
            before, after = allowed.get(tag), row['depiction'].get(tag)
            if before != after:
                record(key, 'depiction_extent', {'tag': tag, 'expected': before, 'actual': after})
        if expected['dialogue'] != row['dialogue']:
            record(key, 'speaker_line_or_order', {'expected': expected['dialogue'], 'actual': row['dialogue']})
    return {'declared_frame_scope': 'FAIL' if findings else 'PASS', 'findings': findings,
            'media_certification': 'NOT_ASSESSED'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.source.read_text()), json.loads(args.candidate.read_text()))
    except (ValueError, OSError) as exc:
        print(json.dumps({'declared_frame_scope': 'INVALID', 'error': str(exc)}))
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return int(result['declared_frame_scope'] == 'FAIL')


if __name__ == '__main__':
    raise SystemExit(main())
