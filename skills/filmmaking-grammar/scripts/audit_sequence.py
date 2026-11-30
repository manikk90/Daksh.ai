#!/usr/bin/env python3
"""Audit declared sequence data and annotated observations, never media bytes.

Expectations must come from the approved source, not the candidate being checked.
PASS means supplied-data consistency only; it never certifies visual/audio quality.
"""
import argparse
import json
import math
from pathlib import Path


def strings(value, field):
    if not isinstance(value, list) or any(not isinstance(x, str) or not x.strip() for x in value):
        raise ValueError(f'{field}: list of nonempty strings required')
    if len(value) != len(set(value)):
        raise ValueError(f'{field}: duplicate values')
    return value


def state(value, field):
    if not isinstance(value, dict) or any(not isinstance(k, str) or not k for k in value):
        raise ValueError(f'{field}: flat state object required')
    for v in value.values():
        if not isinstance(v, (str, int, float, bool, type(None))) or (isinstance(v, float) and not math.isfinite(v)):
            raise ValueError(f'{field}: finite scalar or null values required')
    return value


def positive(value, field, allow_zero=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f'{field}: finite positive number required')
    return value


def audit(data):
    if not isinstance(data, dict) or type(data.get('schema_version')) is not int or data.get('schema_version') != 1:
        raise ValueError('schema_version 1 required')
    for key in ('sequence_id', 'source_version'):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f'{key} required')
    required = set(strings(data.get('required_beats'), 'required_beats'))
    locks = state(data.get('locks', {}), 'locks')
    if any(v is None for v in locks.values()):
        raise ValueError('locks must contain known values')
    rules = data.get('perception_rules', {})
    if not isinstance(rules, dict):
        raise ValueError('perception_rules object required')
    for actor, rule in rules.items():
        if not isinstance(actor, str) or not isinstance(rule, dict) or rule.get('vision', 'normal') not in ('normal', 'none', 'unknown'):
            raise ValueError('invalid perception rule')
        strings(rule.get('hidden_entities', []), 'hidden_entities')
    shots = data.get('shots')
    if not isinstance(shots, list) or not shots:
        raise ValueError('nonempty shots list required')
    expected_count = data.get('expected_shot_count')
    if expected_count is not None and (type(expected_count) is not int or expected_count < 1):
        raise ValueError('expected_shot_count must be a positive integer')
    findings, warnings, seen, covered = [], [], set(), set()
    previous = None
    def issue(sid, kind, detail):
        findings.append({'shot_id': sid, 'issue': kind, 'detail': detail})
    if expected_count is not None and len(shots) != expected_count:
        issue(None, 'shot_count', {'expected': expected_count, 'actual': len(shots)})
    for shot in shots:
        if not isinstance(shot, dict):
            raise ValueError('each shot must be an object')
        sid = shot.get('shot_id')
        if not isinstance(sid, str) or not sid.strip() or sid in seen:
            raise ValueError('unique nonempty shot_id required')
        seen.add(sid)
        covered.update(strings(shot.get('beats'), f'{sid}.beats'))
        visible = set(strings(shot.get('visible_entities'), f'{sid}.visible_entities'))
        allowed = set(strings(shot.get('allowed_visible'), f'{sid}.allowed_visible'))
        needed = set(strings(shot.get('required_visible'), f'{sid}.required_visible'))
        audio_only = set(strings(shot.get('audio_only_entities', []), f'{sid}.audio_only_entities'))
        if not needed <= allowed:
            raise ValueError(f'{sid}: required_visible must be allowed')
        for x in sorted(visible - allowed): issue(sid, 'unexpected_visible_entity', x)
        for x in sorted(needed - visible): issue(sid, 'missing_visible_entity', x)
        for x in sorted(visible & audio_only): issue(sid, 'audio_only_marked_visible', x)
        entry = state(shot.get('entry_state'), f'{sid}.entry_state')
        exit_state = state(shot.get('exit_state'), f'{sid}.exit_state')
        for label, values in [('entry', entry), ('exit', exit_state)]:
            for key, expected in locks.items():
                if values.get(key) != expected: issue(sid, 'locked_state_mismatch', {'phase': label, 'key': key, 'expected': expected, 'declared': values.get(key)})
        declarations = {}
        for field in ('cut_changes', 'actions'):
            changes = shot.get(field, [])
            if not isinstance(changes, list): raise ValueError(f'{sid}.{field}: list required')
            index = {}
            for change in changes:
                if not isinstance(change, dict) or not isinstance(change.get('key'), str) or not change['key'] or not isinstance(change.get('source_ref'), str) or not change['source_ref'].strip() or 'from' not in change or 'to' not in change:
                    raise ValueError(f'{sid}.{field}: key/from/to/source_ref required')
                if change['key'] in index: raise ValueError(f'{sid}.{field}: duplicate key')
                state({'from': change['from'], 'to': change['to']}, f'{sid}.{field}')
                index[change['key']] = change
            declarations[field] = index
        if previous is not None:
            for key in previous.keys() - entry.keys():
                issue(sid, 'missing_carried_state', key)
            for key in previous.keys() & entry.keys():
                if previous[key] is not None and entry[key] is not None and previous[key] != entry[key]:
                    c = declarations['cut_changes'].get(key)
                    if not c or c['from'] != previous[key] or c['to'] != entry[key]:
                        issue(sid, 'unbridged_cut_state', key)
        for key in entry.keys() - exit_state.keys():
            issue(sid, 'missing_exit_state', key)
        for key in entry.keys() & exit_state.keys():
            if entry[key] is not None and exit_state[key] is not None and entry[key] != exit_state[key]:
                c = declarations['actions'].get(key)
                if not c or c['from'] != entry[key] or c['to'] != exit_state[key]:
                    issue(sid, 'undeclared_action_change', key)
        for field, before, after in [('actions', entry, exit_state), ('cut_changes', previous or {}, entry)]:
            for key, c in declarations[field].items():
                if key not in before or key not in after or c['from'] != before[key] or c['to'] != after[key]:
                    issue(sid, 'transition_declaration_mismatch', {'field': field, 'key': key})
        duration = positive(shot.get('duration_s'), f'{sid}.duration_s')
        minimum = shot.get('minimum_required_s')
        if minimum is not None and duration < positive(minimum, f'{sid}.minimum_required_s', allow_zero=True):
            issue(sid, 'insufficient_declared_duration', {'duration_s': duration, 'minimum_required_s': minimum})
        basis = shot.get('timing_basis')
        if basis not in ('estimate', 'measured'): raise ValueError(f'{sid}: estimate/measured timing_basis required')
        if basis == 'measured' and not isinstance(shot.get('timing_evidence_ref'), str):
            raise ValueError(f'{sid}: measurement evidence required')
        if basis == 'measured' and not shot.get('timing_evidence_ref', '').strip():
            raise ValueError(f'{sid}: nonempty measurement evidence required')
        if basis == 'estimate': warnings.append({'shot_id': sid, 'issue': 'timing_unmeasured'})
        reactions = shot.get('reactions', [])
        if not isinstance(reactions, list): raise ValueError(f'{sid}: reactions list required')
        for reaction in reactions:
            if not isinstance(reaction, dict) or not all(isinstance(reaction.get(k), str) and reaction[k].strip() for k in ('actor', 'stimulus', 'modality', 'source_ref')):
                raise ValueError(f'{sid}: reaction actor/stimulus/modality/source_ref required')
            if reaction['modality'] not in ('visual', 'sound', 'touch', 'internal'):
                raise ValueError(f'{sid}: invalid reaction modality')
            rule = rules.get(reaction['actor'], {})
            if reaction['modality'] == 'visual' and (rule.get('vision') == 'none' or reaction['stimulus'] in rule.get('hidden_entities', [])):
                issue(sid, 'perception_violation', reaction)
        observations = shot.get('observations', [])
        if not isinstance(observations, list): raise ValueError(f'{sid}: observations list required')
        for obs in observations:
            if not isinstance(obs, dict) or not all(isinstance(obs.get(k), str) and obs[k].strip() for k in ('artifact_id', 'artifact_version', 'source_version', 'evidence_ref', 'state_at')):
                raise ValueError(f'{sid}: observation identity/version/evidence/state_at required')
            if obs['state_at'] not in ('entry', 'exit'): raise ValueError(f'{sid}: observation state_at must be entry/exit')
            artifact = shot.get('artifact')
            if not isinstance(artifact, dict) or artifact.get('artifact_id') != obs['artifact_id'] or artifact.get('artifact_version') != obs['artifact_version'] or obs['source_version'] != data['source_version']:
                issue(sid, 'stale_observation', obs['evidence_ref'])
            observed = state(obs.get('state'), f'{sid}.observation.state')
            expected = entry if obs['state_at'] == 'entry' else exit_state
            for key, value in observed.items():
                if value is None or key not in expected or expected[key] is None:
                    warnings.append({'shot_id': sid, 'issue': 'observation_unresolved', 'key': key})
                elif value != expected[key]: issue(sid, 'observed_state_mismatch', {'key': key, 'expected': expected[key], 'observed': value, 'evidence_ref': obs['evidence_ref']})
        previous = exit_state
    for beat in sorted(required - covered): issue(None, 'uncovered_required_beat', beat)
    return {'contract_check': 'FAIL' if findings else 'PASS', 'shots_checked': len(shots), 'findings': findings, 'warnings': warnings,
            'media_certification': 'NOT_ASSESSED', 'limit': 'Supplied-data consistency only; no image/video/audio bytes inspected and no owner approval inferred.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('contract', type=Path)
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.contract.read_text()))
    except (OSError, ValueError, TypeError) as exc:
        print(json.dumps({'contract_check': 'INVALID', 'error': str(exc)}))
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return int(result['contract_check'] != 'PASS')


if __name__ == '__main__':
    raise SystemExit(main())
