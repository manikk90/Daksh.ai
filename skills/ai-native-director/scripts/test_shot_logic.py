"""Regression fixtures; all identifiers, assets, source readings and timings are synthetic."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from audit_shot_logic import audit


def fixture():
    source = {
        'version': 'sample-master-3',
        'views': {'@hall.front': [['entry', 'altar']], '@hall.reverse': [['altar', 'entry']]},
        'shots': [{'id': '@s1p1s1', 'mode': 'video', 'span': [0, 5],
                   'camera': {'from': 'altar', 'toward': 'entry', 'anchor_any': ['door frame']},
                   'visible': ['@keeper'], 'required_bindings': ['@hall.reverse', '@keeper'],
                   'excluded_picture_phrases': ['altar behind him'],
                   'moves': [{'owner': '@keeper', 'steps': [['seated', 'sitting'], ['turns his head'],
                                                           ['toward the knock'], ['stops at the jamb']]}],
                   'turns': [{'speaker': '@caller-voice', 'parts': [{'words': 'मैं आ गया।', 'cues': ['[relieved]']}],
                              'bounds': [1, 4], 'min_s': 1.7, 'basis': 'recording', 'evidence': 'synthetic take A',
                              'direction_any': {'origin': ['outside the entrance'], 'addressee': ['to the keeper']}}]}]}
    move = '@keeper, seated, turns his head toward the knock and stops at the jamb'
    cue = '1–3s: a relieved call to the keeper comes from outside the entrance'
    candidate = [{'id': '@s1p1s1', 'master_version': 'sample-master-3',
                  'prompt': f'[0–5s] @s1p1s1 [MCU]: @hall.reverse; door frame behind him. {move}. {cue}. He listens.\n\nDIALOGUE: @caller-voice: "[relieved] मैं आ गया।"',
                  'move_texts': [move], 'voice_texts': [cue], 'visual_refs': ['@hall.reverse', '@keeper']}]
    return source, candidate


class ShotLogic(unittest.TestCase):
    def setUp(self):
        self.s, self.g = fixture()
        self.sh, self.row = self.s['shots'][0], self.g[0]

    def check(self, status, fragment=None):
        result = audit(self.s, self.g)
        self.assertEqual(result['prompt_check'], status, result)
        self.assertEqual(result['media'], 'NOT_ASSESSED')
        if fragment:
            self.assertTrue(any(fragment in r['reason'] for r in result['issues'] + result['pending']), result)

    def replace(self, old, new):
        self.assertIn(old, self.row['prompt'])
        self.row['prompt'] = self.row['prompt'].replace(old, new)

    def test_valid_offscreen_turn_and_seated_move(self):
        self.check('PASS')

    def test_neighboring_registered_view(self):
        self.replace('@hall.reverse', '@hall.front')
        self.check('FAIL', 'unexpected picture tag @hall.front')

    def test_valid_tag_with_reverse_landmark_in_prose(self):
        self.replace('door frame behind him', 'door frame; altar behind him')
        self.check('FAIL', 'source contradicts')

    def test_missing_or_duplicate_view_needs_resolution(self):
        self.sh['camera'] = {'from': 'west alcove', 'toward': 'entry'}
        self.sh.pop('required_bindings')
        self.replace('@hall.reverse;', '')
        self.row['visual_refs'].remove('@hall.reverse')
        self.check('PENDING', 'no unique')
        self.sh['camera']['from'] = 'altar'
        self.s['views']['@hall.archive-lookalike'] = [['altar', 'entry']]
        self.check('PENDING', 'no unique')

    def test_explicit_current_view_disambiguates_two_matches(self):
        self.s['views']['@hall.reverse-tight'] = [['altar', 'entry']]
        self.sh['camera']['view'] = '@hall.reverse'
        self.check('PASS')

    def test_stale_master_evidence(self):
        self.row['master_version'] = 'older-master'
        self.check('PENDING', 'stale master')

    def test_unregistered_hall_suffix(self):
        self.replace('@hall.reverse', '@hall.super-close')
        self.check('FAIL', 'unexpected picture tag')

    def test_offscreen_speaker_not_in_picture_or_ref(self):
        self.replace('He listens.', '@caller-voice is framed behind him.')
        self.check('FAIL', 'unexpected picture tag @caller-voice')
        self.s, self.g = fixture()
        self.g[0]['visual_refs'].append('@caller-voice')
        self.check('FAIL', 'unexpected declared visual binding')

    def test_audio_alias_can_appear_in_its_own_direction(self):
        old = self.row['voice_texts'][0]
        new = old + ' from @caller-voice'
        self.replace(old, new)
        self.row['voice_texts'][0] = new
        self.check('PASS')

    def test_missing_actual_ref_declaration(self):
        self.row['visual_refs'].remove('@keeper')
        self.check('FAIL', 'missing required visual binding')
        del self.row['visual_refs']
        self.check('PENDING', 'bindings not supplied')

    def test_handling_vague_or_camera_only_move(self):
        old = self.row['move_texts'][0]
        new = '@keeper moves naturally as the camera pans to the door'
        self.row['move_texts'][0] = new
        self.replace(old, new)
        self.check('FAIL', 'missing or reordered action')

    def test_motion_annotation_cannot_replace_missing_actual_words(self):
        self.replace('turns his head', 'stands up')
        self.check('FAIL', 'not grounded')

    def test_motion_checkpoint_order(self):
        old = self.row['move_texts'][0]
        new = '@keeper, seated, stops at the jamb and turns his head toward the knock'
        self.replace(old, new)
        self.row['move_texts'][0] = new
        self.check('FAIL', 'reordered action')

    def test_active_voice_cue_required(self):
        self.replace('[relieved] ', '')
        self.check('FAIL', 'cue position')

    def test_wrong_actor_speaks(self):
        self.replace('DIALOGUE: @caller-voice', 'DIALOGUE: @keeper')
        self.check('FAIL', 'attribution')

    def test_exact_words_not_just_substring(self):
        self.replace('मैं आ गया।', 'सुनो। मैं आ गया।')
        self.check('FAIL', 'verbatim')

    def test_repetition_and_midline_emotion_change(self):
        self.sh['turns'][0]['parts'].append({'words': 'मैं आ गया।', 'cues': ['[softly]']})
        self.replace('मैं आ गया।"', 'मैं आ गया। [softly] मैं आ गया।"')
        self.check('PASS')
        self.replace('[relieved] मैं आ गया। [softly]', '[softly] मैं आ गया। [relieved]')
        self.check('FAIL', 'cue position')

    def test_plain_route_never_speaks_stage_direction(self):
        self.sh['turns'][0]['inline'] = False
        self.check('FAIL', 'verbatim')
        self.replace('[relieved] ', '')
        self.check('PASS')

    def test_exact_line_is_last_and_separated(self):
        self.row['prompt'] += '\nLens: 50mm.'
        self.check('FAIL', 'extra content')
        self.row['prompt'] = self.row['prompt'].split('\nLens:')[0].replace('\n\nDIALOGUE:', '\nDIALOGUE:')
        self.check('FAIL', 'separated block')

    def test_window_from_printed_text(self):
        self.replace('1–3s:', '0–3s:')
        self.check('FAIL', 'not uniquely present')
        self.row['voice_texts'][0] = self.row['voice_texts'][0].replace('1–3s:', '0–3s:')
        self.check('FAIL', 'outside allowed speaking window')

    def test_wrong_voice_origin_or_addressee_with_right_words(self):
        old = self.row['voice_texts'][0]
        new = old.replace('to the keeper', 'to the crowd').replace('outside the entrance', 'behind the altar')
        self.replace(old, new)
        self.row['voice_texts'][0] = new
        self.check('FAIL', 'missing speech direction for origin')
        self.check('FAIL', 'missing speech direction for addressee')

    def test_numeric_slot_alone_is_not_a_speaking_cue(self):
        self.sh['turns'][0].pop('direction_any')
        self.row['voice_texts'][0] = '1–3s'
        self.check('FAIL', 'time alone')

    def test_actual_shortfall_after_silent_handoff(self):
        self.sh['turns'][0].update(bounds=[2, 5], min_s=8.2)
        self.replace('1–3s:', '2–5s:')
        self.row['voice_texts'][0] = self.row['voice_texts'][0].replace('1–3s:', '2–5s:')
        self.check('FAIL', '5.20s speech shortfall')

    def test_different_speakers_need_authorized_overlap(self):
        self.sh['turns'].append({'speaker': '@second-voice', 'parts': [{'words': 'हाँ।', 'cues': ['[warmly]']}]})
        new = '2–4s: another voice answers from the corridor'
        self.replace('He listens.', new + '. He listens.')
        self.row['voice_texts'].append(new)
        self.row['prompt'] += '\n@second-voice: "[warmly] हाँ।"'
        self.check('FAIL', 'overlapping')
        self.sh['turns'][1]['allow_overlap'] = True
        self.check('PASS')

    def test_timing_cannot_claim_measured_from_word_count(self):
        del self.sh['turns'][0]['evidence']
        with self.assertRaises(ValueError):
            audit(self.s, self.g)

    def test_shot_assignment_preserves_script_parts_across_cut(self):
        part = {'part_id': 'L4a', 'speaker': '@caller-voice', 'words': 'मैं आ गया।'}
        self.s['speech_order'] = [part, {'part_id': 'L4b', 'speaker': '@caller-voice', 'words': 'दरवाज़ा खोलो।'}]
        self.sh['turns'][0]['part_id'] = 'L4a'
        second = copy.deepcopy(self.sh)
        second.update(id='@s1p1s2')
        second['turns'][0].update(part_id='L4b', parts=[{'cues': ['[softly]'], 'words': 'दरवाज़ा खोलो।'}])
        other = copy.deepcopy(self.row)
        other.update(id=second['id'], prompt=self.row['prompt'].replace(self.sh['id'], second['id']).replace(
            '[relieved] मैं आ गया।','[softly] दरवाज़ा खोलो।'))
        self.s['shots'].append(second)
        self.g.append(other)
        self.check('PASS')
        # An internally consistent second prompt repeats the first instead of the actual second part.
        second['turns'][0] = copy.deepcopy(self.sh['turns'][0])
        other['prompt'] = self.row['prompt'].replace(self.sh['id'], second['id'])
        self.check('FAIL', 'dialogue assignment')

    def test_silent_cutaway_does_not_lose_required_script_part(self):
        self.s['speech_order'] = [{'part_id': 'L4a', 'speaker': '@caller-voice', 'words': 'मैं आ गया।'}]
        self.sh['turns'] = []
        self.row['prompt'] = self.row['prompt'].split('\n\nDIALOGUE:')[0]
        self.row['voice_texts'] = []
        self.check('FAIL', 'dialogue assignment')

    def test_estimate_is_not_verified_timing(self):
        self.sh['turns'][0]['basis'] = 'estimate'
        result = audit(self.s, self.g)
        self.assertEqual(result['notes'][0]['reason'], 'turn 1: intended timing only')
        self.check('PASS')

    def test_isolated_still_has_one_held_instant_no_spoken_text(self):
        self.sh.update(mode='still', camera=None, turns=[], required_bindings=[], moves=[])
        self.row.update(prompt='@s1p1s1 [ECU]: @keeper holds his breath.', move_texts=[], voice_texts=[], visual_refs=[])
        self.check('PASS')
        self.row['prompt'] += '\n\nDIALOGUE: @keeper: "[warmly] हाँ।"'
        self.check('FAIL', 'unrequested dialogue')

    def test_missing_sheet_cell_and_duplicate_id(self):
        extra = copy.deepcopy(self.sh)
        extra['id'] = '@s1p1s2'
        self.s['shots'].append(extra)
        self.check('FAIL', 'missing, extra or out-of-order shots')
        self.g.append(self.row.copy())
        with self.assertRaises(ValueError):
            audit(self.s, self.g)

    def test_cli_rejects_invalid_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            p, q = Path(tmp)/'brief.json', Path(tmp)/'candidate.json'
            p.write_text(json.dumps(self.s)); q.write_text(json.dumps(self.g))
            cmd = [sys.executable, str(Path(__file__).with_name('audit_shot_logic.py')), str(p), str(q)]
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            q.write_text('{')
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 2)


if __name__ == '__main__':
    unittest.main()
