#!/usr/bin/env python3
"""Local preparation/resume and technical QA. Never submits or publishes media."""
import argparse
from bisect import bisect_left
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    result = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            result.update(block)
    return result.hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text())


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False) as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
        temporary = stream.name
    os.replace(temporary, path)


def execute(args):
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f'{args[0]} failed ({result.returncode}): {result.stderr[-1800:]}')
    return result.stdout


def probe(path):
    return json.loads(execute(['ffprobe', '-v', 'error', '-show_streams',
                               '-show_format', '-of', 'json', str(path)]))


def video_stream(metadata):
    streams = [s for s in metadata['streams'] if s.get('codec_type') == 'video'
               and not s.get('disposition', {}).get('attached_pic')]
    require(bool(streams), 'No non-cover video stream found')
    return streams[0]


def frame_timing(path, stream):
    frames = json.loads(execute([
        'ffprobe', '-v', 'error', '-select_streams', str(stream['index']),
        '-show_frames', '-show_entries',
        'frame=best_effort_timestamp,duration,pkt_duration', '-of', 'json', str(path)
    ]))['frames']
    require(bool(frames), 'Source contains no decoded video frames')
    require(all('best_effort_timestamp' in f for f in frames), 'Decoded frame has no PTS')
    pts = [int(f['best_effort_timestamp']) for f in frames]
    require(all(a < b for a, b in zip(pts, pts[1:])), 'Video PTS are not strictly increasing')
    tick = Fraction(stream['time_base'])
    deltas = sorted(b - a for a, b in zip(pts, pts[1:]))
    fallback = deltas[len(deltas) // 2] if deltas else max(1, round(1 / tick / 24))
    last_duration = int(frames[-1].get('duration', frames[-1].get('pkt_duration', fallback)))
    if last_duration <= 0:
        last_duration = fallback
    return {
        'time_base': str(tick), 'frame_count': len(pts),
        'presentation_timestamps_ticks': pts,
        'source_origin_ticks': pts[0], 'last_frame_duration_ticks': last_duration,
        'presentation_timestamps_seconds': [str(float(p * tick)) for p in pts],
        'relative_presentation_timestamps_seconds': [str(float((p - pts[0]) * tick)) for p in pts],
        'video_end_relative_seconds': float((pts[-1] - pts[0] + last_duration) * tick),
    }


def package_file(package, relative):
    path = (package / relative).resolve()
    require(path.is_relative_to(package.resolve()), f'Artifact leaves package: {relative}')
    return path


def validate_ranges(shots, count, reviewed=False):
    require(bool(shots), 'Shot map is empty')
    cursor = 0
    ids = set()
    for shot in shots:
        sid = shot['shot_id']
        require(sid not in ids, f'Duplicate shot ID: {sid}')
        ids.add(sid)
        start, end = shot['start_frame'], shot['end_frame_exclusive']
        require(isinstance(start, int) and isinstance(end, int), f'{sid}: non-integer range')
        require(start == cursor and start < end <= count, f'{sid}: gap, overlap or invalid range')
        if reviewed:
            visibility = shot.get('target_visibility')
            treatment = shot.get('treatment')
            require(shot.get('reviewed') is True, f'{sid}: visual classification is unreviewed')
            require(visibility in ('visible', 'partial', 'occluded', 'absent'), f'{sid}: unknown visibility')
            require(treatment in ('replace', 'composite', 'preserve'), f'{sid}: unknown treatment')
            require(visibility == 'absent' or treatment != 'preserve',
                    f'{sid}: visible/partial target is silently preserved')
        cursor = end
    require(cursor == count, 'Shot map does not cover the entire source')


def candidate_cuts(path, timing, threshold, log_path):
    result = subprocess.run([
        'ffmpeg', '-hide_banner', '-i', str(path), '-map', '0:v:0',
        '-vf', f"select='gt(scene,{threshold})',showinfo", '-an', '-f', 'null', '-'
    ], capture_output=True, text=True)
    log_path.write_text(result.stderr)
    require(result.returncode == 0, f'Scene detection failed; see {log_path}')
    times = [float(x) for x in timing['presentation_timestamps_seconds']]
    origin = times[0]
    # FFmpeg normally rebases a container's start_time before filtering.
    metadata = probe(path)
    input_start = float(metadata['format'].get('start_time', origin))
    found = set()
    for value in re.findall(r'\bpts_time:([+\-0-9.eE]+)', result.stderr):
        timestamp = float(value) + input_start
        index = bisect_left(times, timestamp)
        choices = [i for i in (index - 1, index) if 0 < i < len(times)]
        if choices:
            found.add(min(choices, key=lambda i: abs(times[i] - timestamp)))
    return sorted(found)


def input_identity(value):
    parsed = urlsplit(value)
    return value if parsed.scheme in ('http', 'https') else str(Path(value).expanduser().resolve())


def copy_character_lock(package, replacement, requested=None):
    skill = Path(__file__).resolve().parents[1]
    if requested:
        lock_path = requested.expanduser().resolve()
        base = lock_path.parent
    else:
        return None
    lock = read_json(lock_path)
    references = lock.get('reference_priority', [])
    require(bool(references), 'Character lock contains no reference_priority entries')
    copied = []
    for index, entry in enumerate(references, 1):
        source = (base / entry['file']).resolve()
        require(source.is_file(), f'Character reference is missing: {source}')
        actual_hash = digest(source)
        if entry.get('sha256'):
            require(actual_hash == entry['sha256'], f'Character reference checksum mismatch: {source}')
        destination = package / 'assets/characters/source' / f'{index:02d}-{source.name}'
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            require(digest(destination) == actual_hash, f'Existing character asset differs: {destination}')
        else:
            shutil.copy2(source, destination)
        copied.append({**entry, 'source_reference': str(source),
                       'file': str(destination.relative_to(package)), 'sha256': actual_hash})
    write_json(package / 'character-lock.json', {**lock, 'reference_priority': copied,
               'source_lock': str(lock_path), 'new_job_spending_authorized': False,
               'new_job_upload_authorized': False})
    return 'character-lock.json'


def prepare(args):
    package = args.package.expanduser().resolve()
    source_input = input_identity(args.source)
    record_path = package / 'job-record.json'
    if record_path.exists():
        existing = read_json(record_path)
        require(existing.get('workflow') == 'replace-character/v1',
                'Existing/legacy job: read its record and use status; prepare will not overwrite it')
        require(existing['source_input'] == source_input, 'Existing job belongs to another source')
        require(existing.get('target') == args.target and existing.get('replacement') == args.replacement,
                'Existing job has another target/replacement; resume or create a new package')
        return status(args)
    require(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg and ffprobe are required')
    for folder in ('assets/source', 'production', 'review', 'qa', 'final'):
        (package / folder).mkdir(parents=True, exist_ok=True)
    character_lock = copy_character_lock(package, args.replacement, getattr(args, 'character_lock', None))
    source_dir = package / 'assets/source'
    parsed = urlsplit(args.source)
    if parsed.scheme in ('http', 'https'):
        require(shutil.which('yt-dlp'), 'yt-dlp unavailable; use a verified local source file')
        require(not list(source_dir.glob('source.*')), 'Existing source artifacts: inspect before downloading again')
        execute(['yt-dlp', '--no-playlist', '--write-info-json', '--merge-output-format', 'mp4',
                 '-f', 'bv*+ba/b', '-o', str(source_dir / 'source.%(ext)s'), '--', args.source])
        files = [p for p in source_dir.glob('source.*')
                 if p.suffix.lower() in ('.mp4', '.mov', '.mkv', '.webm', '.m4v', '.avi')]
        require(len(files) == 1, 'Cannot identify one downloaded source; inspect assets/source')
        source = files[0]
    else:
        original = Path(source_input)
        require(original.is_file(), f'Missing local source: {original}')
        source = source_dir / ('source' + original.suffix.lower())
        if source.exists():
            require(digest(source) == digest(original), 'Existing source copy differs; refusing overwrite')
        else:
            shutil.copy2(original, source)
    metadata = probe(source)
    video = video_stream(metadata)
    timing = frame_timing(source, video)
    timing['probe'] = metadata
    cuts = [] if args.no_scene_detect else candidate_cuts(
        source, timing, args.scene_threshold, package / 'qa/scene-detection.log')
    points = [0] + cuts + [timing['frame_count']]
    shots = []
    times = timing['relative_presentation_timestamps_seconds']
    for index, (start, end) in enumerate(zip(points, points[1:]), 1):
        shots.append({
            'shot_id': f'S{index:03d}', 'start_frame': start, 'end_frame_exclusive': end,
            'start_seconds': float(times[start]),
            'end_seconds_exclusive': float(times[end]) if end < len(times) else timing['video_end_relative_seconds'],
            'reviewed': False, 'target_visibility': 'unreviewed', 'treatment': 'unreviewed',
            'notes': '', 'segments': [],
        })
    validate_ranges(shots, timing['frame_count'])
    record = {
        'workflow': 'replace-character/v1', 'status': 'SOURCE_PREPARED_REVIEW_REQUIRED',
        'source_input': source_input, 'target': args.target, 'replacement': args.replacement,
        'character_lock': character_lock,
        'source': {'path': str(source.relative_to(package)), 'sha256': digest(source),
                   'frame_count': timing['frame_count'], 'timing': 'assets/source/timing.json'},
        'approval': {'paid_generation': None, 'upload': None, 'public_release': False},
        'operations': [], 'selected_takes': [], 'qa': {},
        'next_action': 'Visually review candidate cuts and classify every target appearance; lock references before spending.',
    }
    write_json(package / 'assets/source/timing.json', timing)
    write_json(package / 'scene-map.json', {'source_frame_count': timing['frame_count'],
        'cuts_status': 'machine candidates; visual review required', 'shots': shots})
    write_json(record_path, record)
    return {'status': record['status'], 'package': str(package), 'frames': timing['frame_count'],
            'candidate_shots': len(shots), 'source_sha256': record['source']['sha256'],
            'paid_calls': 0, 'next_action': record['next_action']}


def status(args):
    package = args.package.expanduser().resolve()
    record = read_json(package / 'job-record.json')
    mapping = read_json(package / 'scene-map.json') if (package / 'scene-map.json').exists() else {}
    operations = record.get('operations', [])
    legacy = record.get('workflow') != 'replace-character/v1'
    return {
        'package': str(package), 'status': record.get('status', 'UNKNOWN'),
        'legacy_record': legacy,
        'unreviewed_shots': None if legacy else [s['shot_id'] for s in mapping.get('shots', []) if s.get('reviewed') is not True],
        'unresolved_operations': [o for o in operations if o.get('state') in ('SUBMITTING', 'RUNNING', 'UNKNOWN')],
        'approval': 'Read native record and revision-specific approvals; not normalized here.' if legacy else record.get('approval', {}),
        'next_action': record.get('next_action', record.get('remaining')),
        'boundary': 'Read-only snapshot; no provider call, retry or upload performed.',
    }


def load_package(package):
    package = package.expanduser().resolve()
    record = read_json(package / 'job-record.json')
    require(record.get('workflow') == 'replace-character/v1', 'Legacy job: use its native validators')
    source = package_file(package, record['source']['path'])
    require(digest(source) == record['source']['sha256'], 'Source bytes changed since preparation')
    timing = read_json(package_file(package, record['source']['timing']))
    mapping = read_json(package / 'scene-map.json')
    validate_ranges(mapping['shots'], timing['frame_count'])
    return package, record, source, timing, mapping


def validate_plan(args):
    package, record, source, timing, mapping = load_package(args.package)
    require(record.get('target') not in (None, '', 'unresolved'), 'Target person has not been identified')
    validate_ranges(mapping['shots'], timing['frame_count'], reviewed=True)
    return {'status': 'PLAN_COVERAGE_PASS', 'shots': len(mapping['shots']),
            'frames': timing['frame_count'], 'boundary': 'Classification is recorded; visual accuracy and spending are not certified.'}


def display_geometry(stream):
    rotation = float(stream.get('tags', {}).get('rotate', 0))
    for side in stream.get('side_data_list', []):
        if 'rotation' in side:
            rotation = float(side['rotation'])
    width, height = stream['width'], stream['height']
    if round(rotation) % 180 == 90:
        width, height = height, width
    return [width, height]


def audio_packets(path, metadata):
    indexes = [s['index'] for s in metadata['streams'] if s.get('codec_type') == 'audio']
    groups = [[] for _ in indexes]
    packets = json.loads(execute([
        'ffprobe', '-v', 'error', '-select_streams', 'a', '-show_packets',
        '-show_data_hash', 'sha256', '-show_entries',
        'packet=stream_index,pts_time,dts_time,duration_time,data_hash,size', '-of', 'json', str(path)
    ])).get('packets', [])
    for packet in packets:
        groups[indexes.index(packet['stream_index'])].append(packet)
    return groups


def compare_audio(source, master, source_meta, master_meta, source_origin, master_origin):
    expected = audio_packets(source, source_meta)
    actual = audio_packets(master, master_meta)
    require(len(expected) == len(actual), 'Audio stream count changed')
    rates = [int(s.get('sample_rate', 48000)) for s in source_meta['streams'] if s.get('codec_type') == 'audio']
    for track, (left, right) in enumerate(zip(expected, actual)):
        require(len(left) == len(right), f'Audio track {track}: packetization/count changed')
        tolerance = Fraction(1, rates[track]) + Fraction(1, 1000000)
        for index, (a, b) in enumerate(zip(left, right)):
            require(a.get('data_hash') and a.get('data_hash') == b.get('data_hash') and a['size'] == b['size'],
                    f'Audio track {track} packet {index}: payload changed')
            for key in ('pts_time', 'dts_time', 'duration_time'):
                require((key in a) == (key in b), f'Audio track {track}: missing timestamp')
                if key not in a:
                    continue
                av, bv = Fraction(a[key]), Fraction(b[key])
                if key != 'duration_time':
                    av -= source_origin
                    bv -= master_origin
                require(abs(av - bv) <= tolerance, f'Audio track {track} packet {index}: {key} changed')
    return len(expected)


def verify_media(args):
    package, record, source, timing, mapping = load_package(args.package)
    master = args.master.expanduser().resolve()
    require(master != source, 'Master cannot be the pristine source itself')
    source_meta = timing['probe']
    source_video = video_stream(source_meta)
    master_meta = probe(master)
    master_video = video_stream(master_meta)
    actual = frame_timing(master, master_video)
    require(actual['frame_count'] == timing['frame_count'], 'Decoded frame count changed')
    require(display_geometry(source_video) == display_geometry(master_video), 'Displayed dimensions changed')
    source_tick, master_tick = Fraction(timing['time_base']), Fraction(actual['time_base'])
    source_origin = timing['source_origin_ticks'] * source_tick
    master_origin = actual['source_origin_ticks'] * master_tick
    errors = [abs((a - actual['source_origin_ticks']) * master_tick -
                  (b - timing['source_origin_ticks']) * source_tick)
              for a, b in zip(actual['presentation_timestamps_ticks'], timing['presentation_timestamps_ticks'])]
    error = max(errors)
    require(error <= max(source_tick, master_tick), f'Native PTS changed by {float(error):.9f} seconds')
    colors = {}
    for key in ('color_space', 'color_transfer', 'color_primaries', 'color_range'):
        expected = source_video.get(key)
        colors[key] = {'source': expected, 'master': master_video.get(key)}
        if expected and expected not in ('unknown', 'unspecified', 'reserved'):
            require(master_video.get(key) == expected, f'{key} changed; validate an intentional color transform separately')
    tracks = compare_audio(source, master, source_meta, master_meta, source_origin, master_origin)
    execute(['ffmpeg', '-v', 'error', '-xerror', '-i', str(master),
             '-map', '0:v:0', '-map', '0:a?', '-f', 'null', '-'])
    tail_delta = actual['video_end_relative_seconds'] - timing['video_end_relative_seconds']
    require(abs(tail_delta) <= 0.001 + float(max(source_tick, master_tick)),
            f'Last picture sample duration changed by {tail_delta:.6f}s')
    report = {
        'status': 'TECHNICAL_PASS', 'master': str(master), 'sha256': digest(master),
        'source_sha256': record['source']['sha256'], 'decoded_frames': actual['frame_count'],
        'display_dimensions': display_geometry(master_video), 'max_pts_error_seconds': float(error),
        'last_picture_end_delta_seconds': tail_delta, 'copied_audio_tracks': tracks,
        'audio_packet_payload_and_relative_timing_unchanged': True, 'color': colors, 'full_decode': 'PASS',
        'unreviewed_shots': [s['shot_id'] for s in mapping['shots'] if s.get('reviewed') is not True],
        'visual_identity_seams_captions': 'Requires actual visual review; not certified by this script',
        'human_playback_acceptance': 'Not certified by this script',
    }
    proof = package / 'qa' / (master.stem + '-technical.json')
    write_json(proof, report)
    record.setdefault('qa', {})['latest_technical'] = {'report': str(proof.relative_to(package)),
        'master_sha256': report['sha256'], 'status': report['status']}
    write_json(package / 'job-record.json', record)
    return report


def verify(args):
    try:
        return verify_media(args)
    except (OSError, ValueError, RuntimeError, KeyError) as error:
        # Invalidate the latest result after a failed check; old success is not current QA.
        package = args.package.expanduser().resolve()
        master = args.master.expanduser().resolve()
        record_path = package / 'job-record.json'
        if record_path.exists():
            record = read_json(record_path)
            if record.get('workflow') == 'replace-character/v1':
                proof = package / 'qa' / (master.stem + '-technical.json')
                report = {'status': 'FAIL', 'master': str(master),
                          'sha256': digest(master) if master.is_file() else None,
                          'reason': str(error)}
                write_json(proof, report)
                record.setdefault('qa', {})['latest_technical'] = {
                    'report': str(proof.relative_to(package)), 'master_sha256': report['sha256'], 'status': 'FAIL'}
                write_json(record_path, record)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('prepare', 'status', 'validate-plan', 'verify'):
        command = commands.add_parser(name)
        command.add_argument('--package', type=Path, required=True)
        command.set_defaults(handler={'prepare': prepare, 'status': status,
                                      'validate-plan': validate_plan, 'verify': verify}[name])
        if name == 'prepare':
            command.add_argument('--source', required=True)
            command.add_argument('--target', default='unresolved')
            command.add_argument('--replacement', default='custom character')
            command.add_argument('--character-lock', type=Path,
                                 help='Custom lock; reference files are relative to its folder or absolute')
            command.add_argument('--scene-threshold', type=float, default=0.35)
            command.add_argument('--no-scene-detect', action='store_true')
        if name == 'verify':
            command.add_argument('--master', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'prepare':
            require(0 < args.scene_threshold < 1, 'Scene threshold must be between zero and one')
        print(json.dumps(args.handler(args), indent=2))
    except (OSError, ValueError, RuntimeError, KeyError, json.JSONDecodeError) as error:
        print(json.dumps({'status': 'ERROR', 'message': str(error)}), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
