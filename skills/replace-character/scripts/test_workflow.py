"""Offline contract tests; tiny generated fixtures, no provider/network/upload."""
import argparse
import copy
import importlib.util
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('workflow', Path(__file__).with_name('workflow.py'))
w = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(w)


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg required')
class WorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='replace-character-test-')
        cls.root = Path(cls.temp.name)
        cls.source = cls.root / 'source.mp4'
        w.execute([
            'ffmpeg', '-v', 'error', '-y',
            '-f', 'lavfi', '-i', 'color=c=white:s=96x160:r=24:d=0.5',
            '-f', 'lavfi', '-i', 'color=c=black:s=96x160:r=24:d=0.5',
            '-f', 'lavfi', '-i', 'sine=frequency=440:sample_rate=48000:duration=1.08',
            '-filter_complex', "[0:v][1:v]concat=n=2:v=1:a=0,select='not(eq(n,5))'[v]",
            '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'ultrafast',
            '-fps_mode', 'vfr', '-enc_time_base', '1:16000', '-video_track_timescale', '16000',
            '-color_range', 'tv', '-colorspace', 'bt709', '-color_trc', 'bt709',
            '-color_primaries', 'bt709', '-c:a', 'aac', str(cls.source)
        ])

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def setUp(self):
        self.package = self.root / self._testMethodName

    def prepared(self, source=None):
        args = argparse.Namespace(package=self.package, source=str(source or self.source),
            target='Test person', replacement='Test replacement', no_scene_detect=False, scene_threshold=0.35)
        w.prepare(args)
        return args

    def remux(self, source=None):
        master = self.package / 'final/master.mp4'
        w.execute(['ffmpeg', '-v', 'error', '-y', '-i', str(source or self.source),
                   '-map', '0', '-c', 'copy', '-video_track_timescale', '16000', str(master)])
        return master

    def verify(self, master):
        return w.verify(argparse.Namespace(package=self.package, master=master))

    def test_variable_timestamps_and_real_cut_are_recorded(self):
        self.prepared()
        timing = w.read_json(self.package / 'assets/source/timing.json')
        self.assertEqual(timing['frame_count'], 23)
        pts = timing['presentation_timestamps_ticks']
        self.assertGreater(len(set(b - a for a, b in zip(pts, pts[1:]))), 1)
        shots = w.read_json(self.package / 'scene-map.json')['shots']
        self.assertEqual(len(shots), 2)
        self.assertEqual(shots[1]['start_frame'], 11)
        self.assertTrue(all(not s['reviewed'] for s in shots))

    def test_prepare_resume_keeps_annotations_and_does_not_authorize_spend(self):
        args = self.prepared()
        path = self.package / 'job-record.json'
        record = w.read_json(path)
        record['custom_note'] = 'Keep my accepted choices'
        w.write_json(path, record)
        before = path.read_bytes()
        w.prepare(args)
        self.assertEqual(path.read_bytes(), before)
        self.assertIsNone(w.read_json(path)['approval']['paid_generation'])

    def test_existing_package_rejects_changed_source_or_character(self):
        args = self.prepared()
        args.source = str(self.root / 'different.mp4')
        with self.assertRaisesRegex(ValueError, 'another source'):
            w.prepare(args)
        args.source = str(self.source)
        args.replacement = 'Another person'
        with self.assertRaisesRegex(ValueError, 'another target/replacement'):
            w.prepare(args)

    def test_shot_plan_must_be_reviewed_and_cover_target(self):
        args = self.prepared()
        with self.assertRaisesRegex(ValueError, 'unreviewed'):
            w.validate_plan(args)
        path = self.package / 'scene-map.json'
        mapping = w.read_json(path)
        for shot in mapping['shots']:
            shot.update(reviewed=True, target_visibility='visible', treatment='preserve')
        w.write_json(path, mapping)
        with self.assertRaisesRegex(ValueError, 'silently preserved'):
            w.validate_plan(args)
        for shot in mapping['shots']:
            shot['treatment'] = 'composite'
        w.write_json(path, mapping)
        self.assertEqual(w.validate_plan(args)['status'], 'PLAN_COVERAGE_PASS')

    def test_gap_overlap_duplicate_id_and_tail_gap_are_rejected(self):
        base = [{'shot_id': 'S001', 'start_frame': 0, 'end_frame_exclusive': 10},
                {'shot_id': 'S002', 'start_frame': 10, 'end_frame_exclusive': 23}]
        for field, value in [('start_frame', 9), ('start_frame', 11),
                             ('end_frame_exclusive', 22), ('shot_id', 'S001')]:
            with self.subTest(field=field, value=value):
                changed = copy.deepcopy(base)
                changed[1][field] = value
                with self.assertRaises(ValueError):
                    w.validate_ranges(changed, 23)

    def test_remux_retains_variable_timing_and_audio_tail(self):
        self.prepared()
        report = self.verify(self.remux())
        self.assertEqual(report['status'], 'TECHNICAL_PASS')
        self.assertEqual(report['decoded_frames'], 23)
        self.assertEqual(report['max_pts_error_seconds'], 0)
        self.assertEqual(report['copied_audio_tracks'], 1)
        self.assertTrue(report['unreviewed_shots'])
        self.assertIn('Requires actual visual review', report['visual_identity_seams_captions'])

    def test_changed_original_bytes_are_rejected(self):
        self.prepared()
        master = self.remux()
        source = self.package / 'assets/source/source.mp4'
        with source.open('ab') as stream:
            stream.write(b'changed')
        with self.assertRaisesRegex(ValueError, 'Source bytes changed'):
            self.verify(master)

    def test_retimed_same_frame_count_is_rejected(self):
        self.prepared()
        master = self.package / 'final/retimed.mp4'
        w.execute(['ffmpeg', '-v', 'error', '-y', '-i', str(self.source), '-map', '0',
                   '-vf', 'setpts=N/(24*TB)', '-c:v', 'libx264', '-preset', 'ultrafast',
                   '-fps_mode', 'passthrough', '-c:a', 'copy', str(master)])
        with self.assertRaisesRegex(ValueError, 'Native PTS changed'):
            self.verify(master)

    def test_dropped_frame_is_rejected(self):
        self.prepared()
        master = self.package / 'final/missing.mp4'
        w.execute(['ffmpeg', '-v', 'error', '-y', '-i', str(self.source), '-map', '0',
                   '-vf', "select='not(eq(n,10))'", '-c:v', 'libx264', '-preset', 'ultrafast',
                   '-fps_mode', 'passthrough', '-c:a', 'copy', str(master)])
        with self.assertRaisesRegex(ValueError, 'frame count changed'):
            self.verify(master)

    def test_changed_audio_payload_is_rejected(self):
        self.prepared()
        master = self.package / 'final/changed-audio.mp4'
        w.execute(['ffmpeg', '-v', 'error', '-y', '-i', str(self.source),
                   '-f', 'lavfi', '-i', 'sine=frequency=880:sample_rate=48000:duration=1.08',
                   '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', str(master)])
        with self.assertRaisesRegex(ValueError, 'Audio track'):
            self.verify(master)

    def test_shifted_audio_is_rejected(self):
        self.prepared()
        master = self.package / 'final/shifted-audio.mp4'
        w.execute(['ffmpeg', '-v', 'error', '-y', '-i', str(self.source),
                   '-itsoffset', '0.1', '-i', str(self.source), '-map', '0:v', '-map', '1:a',
                   '-c', 'copy', str(master)])
        with self.assertRaisesRegex(ValueError, 'Audio track'):
            self.verify(master)

    def test_common_nonzero_timestamp_origin_can_be_normalized(self):
        shifted = self.root / 'offset-source.mp4'
        w.execute(['ffmpeg', '-v', 'error', '-y', '-i', str(self.source), '-map', '0',
                   '-c', 'copy', '-output_ts_offset', '5', str(shifted)])
        self.prepared(shifted)
        self.assertEqual(self.verify(self.remux(shifted))['status'], 'TECHNICAL_PASS')
        shots = w.read_json(self.package / 'scene-map.json')['shots']
        self.assertEqual(shots[1]['start_frame'], 11)

    def test_silent_source_remains_silent(self):
        silent = self.root / 'silent-source.mp4'
        w.execute(['ffmpeg', '-v', 'error', '-y', '-i', str(self.source),
                   '-map', '0:v', '-c', 'copy', str(silent)])
        self.prepared(silent)
        self.assertEqual(self.verify(self.remux(silent))['copied_audio_tracks'], 0)

    def test_unknown_operation_status_is_reported_without_retry(self):
        args = self.prepared()
        path = self.package / 'job-record.json'
        record = w.read_json(path)
        record['operations'] = [{'operation_id': 'already-submitted', 'state': 'UNKNOWN'}]
        w.write_json(path, record)
        before = path.read_bytes()
        self.assertEqual(w.status(args)['unresolved_operations'][0]['operation_id'], 'already-submitted')
        self.assertEqual(path.read_bytes(), before)

    def test_artifact_path_cannot_escape_package(self):
        with self.assertRaisesRegex(ValueError, 'leaves package'):
            w.package_file(self.package, '../../elsewhere.mp4')

    def test_legacy_status_does_not_invent_unreviewed_shots_or_current_approval(self):
        self.package.mkdir()
        w.write_json(self.package / 'job-record.json', {'status': 'Previously delivered', 'approval': {'old_pilot': True}})
        w.write_json(self.package / 'scene-map.json', {'shots': [{'shot_id': 'S001', 'michael_visibility': 'visible'}]})
        result = w.status(argparse.Namespace(package=self.package))
        self.assertIsNone(result['unreviewed_shots'])
        self.assertIn('not normalized', result['approval'])

    def test_custom_reference_copy_is_hashed_and_never_grants_new_spending(self):
        import base64
        folder = self.root / 'custom-character'
        folder.mkdir(exist_ok=True)
        image = folder / 'identity.png'
        image.write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aX1kAAAAASUVORK5CYII='))
        lock = folder / 'character-lock.json'
        w.write_json(lock, {'style_family': 'test', 'reference_priority': [
            {'role': 'identity_and_linework', 'file': 'identity.png', 'sha256': w.digest(image)}]})
        result = w.copy_character_lock(self.package, 'Custom', lock)
        copied = w.read_json(self.package / result)
        self.assertEqual(w.digest(self.package / copied['reference_priority'][0]['file']), w.digest(image))
        self.assertFalse(copied['new_job_spending_authorized'])
        lock_data = w.read_json(lock)
        lock_data['reference_priority'][0]['sha256'] = '0' * 64
        w.write_json(lock, lock_data)
        with self.assertRaisesRegex(ValueError, 'checksum mismatch'):
            w.copy_character_lock(self.package, 'Custom', lock)

    def test_no_implicit_character(self):
        self.assertIsNone(w.copy_character_lock(self.package, 'Custom'))

    def test_failed_recheck_invalidates_older_success(self):
        self.prepared()
        master = self.remux()
        self.verify(master)
        master.write_bytes(b'not a video anymore')
        with self.assertRaises(RuntimeError):
            self.verify(master)
        record = w.read_json(self.package / 'job-record.json')
        self.assertEqual(record['qa']['latest_technical']['status'], 'FAIL')
        report = w.read_json(self.package / record['qa']['latest_technical']['report'])
        self.assertEqual(report['sha256'], w.digest(master))
        self.assertEqual(report['status'], 'FAIL')


if __name__ == '__main__':
    unittest.main()
