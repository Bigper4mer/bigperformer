#!/usr/bin/env python3
"""Local production bookkeeping, handoff and finishing. No provider API calls."""
import argparse
import datetime
from fractions import Fraction
import hashlib
import html
import json
import math
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

VERSION = '1.0.0'
PROVIDERS = ('runway', 'lovart', 'elevenlabs', 'suno')
GATES = ('script', 'storyboard', 'live_pilot', 'cartoon_pilot')


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', dir=path.parent, delete=False, encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write('\n')
        temporary = f.name
    os.replace(temporary, path)


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def load(project):
    path = Path(project).resolve() / 'casefile.json'
    return path, json.loads(path.read_text())


def finite_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def budget(data):
    result = {}
    for provider, limits in data.get('budgets', {}).items():
        spent = reserved = 0
        holds = []
        for op in data.get('operations', []):
            if op['provider'] != provider:
                continue
            actual = op.get('actual_credits')
            maximum = op.get('maximum_credits')
            quote = op.get('quoted_credits')
            if actual is not None:
                if not finite_number(actual) or actual < 0:
                    holds.append(op['id'] + ': invalid actual debit')
                    continue
                spent += actual
                if not finite_number(maximum) or actual > maximum:
                    holds.append(op['id'] + ': debit exceeds attempt limit or lacks limit')
            elif op.get('status') not in ('cancelled', 'not_submitted', 'failed_no_charge'):
                if not finite_number(quote) or quote < 0 or not finite_number(maximum) or quote > maximum:
                    holds.append(op['id'] + ': unknown/unbounded quote; reconcile before more work')
                else:
                    reserved += quote
            if op.get('warnings') and not op.get('warning_review_evidence'):
                holds.append(op['id'] + ': provider warning needs review')
        cap = limits.get('cap', 0)
        if not finite_number(cap) or cap < 0:
            raise ValueError(provider + ': cap must be a finite nonnegative number')
        if spent + reserved > cap:
            holds.append('provider cap exceeded')
        result[provider] = {'cap': cap, 'spent': spent, 'reserved': reserved,
                            'remaining': cap-spent-reserved, 'holds': holds,
                            'approval_evidence': limits.get('approval_evidence')}
    unknown = sorted({o['provider'] for o in data.get('operations', [])} - set(result))
    if unknown:
        raise ValueError('Missing budgets for: ' + ', '.join(unknown))
    return result


def validate(data, root, stage='plan'):
    errors = []
    timeline = data['timeline']
    fps = timeline['fps']
    if not isinstance(fps, int) or isinstance(fps, bool) or fps <= 0:
        return ['fps must be a positive integer']
    if timeline['frames'] != round(timeline['seconds'] * fps):
        errors.append('seconds/fps/frame total disagree')
    shots = data.get('shots', [])
    if not shots:
        errors.append('no shots planned')
    cursor = 0
    ids = set()
    for shot in shots:
        sid = shot['id']
        if sid in ids:
            errors.append(sid + ': duplicate shot ID')
        ids.add(sid)
        start, end = shot['start_frame'], shot['end_frame']
        if not isinstance(start, int) or not isinstance(end, int) or start != cursor or end <= start:
            errors.append(sid + ': timeline gap, overlap or invalid frame boundary')
        cursor = end
        if shot.get('speech_mode') not in ('on_camera', 'narration', 'offscreen', 'silent'):
            errors.append(sid + ': mark speech mode explicitly')
        if shot.get('treatment') not in ('live', 'cartoon', 'brand'):
            errors.append(sid + ': unknown visual treatment')
        request_seconds = shot.get('requested_seconds', (end-start)/fps)
        if not finite_number(request_seconds) or request_seconds <= 0 or request_seconds > timeline['max_generated_clip_seconds']:
            errors.append(sid + ': generated clip exceeds bound, including handles')
        if stage == 'generation':
            for label in ('image', 'image_sha256'):
                if not shot.get(label):
                    errors.append(sid + ': missing ' + label)
            if shot.get('image'):
                source = Path(shot['image'])
                if source.is_absolute():
                    errors.append(sid + ': use package-relative image path')
                else:
                    source = (root / source).resolve()
                    if root.resolve() not in source.parents or not source.is_file():
                        errors.append(sid + ': missing/outside-package image')
                    elif shot.get('image_sha256') != digest(source):
                        errors.append(sid + ': image changed; review/QA invalidated')
            if shot.get('speech_mode') == 'on_camera' and not shot.get('selected_audio'):
                errors.append(sid + ': selected audio required before speaking generation')
            elif shot.get('speech_mode') == 'on_camera':
                audio = (root / shot['selected_audio']).resolve()
                if root.resolve() not in audio.parents or not audio.is_file() or shot.get('selected_audio_sha256') != digest(audio):
                    errors.append(sid + ': selected audio missing, outside package or changed')
    if shots and cursor != timeline['frames']:
        errors.append('shots do not cover exact final frame count')
    if stage == 'generation':
        for name, authority in data.get('authorities', {}).items():
            reference = Path(authority.get('file', '')).expanduser()
            if not reference.is_absolute():
                reference = root/reference
            if not reference.is_file() or authority.get('sha256') != digest(reference):
                errors.append('authority changed or missing: ' + name)
        required = ('script', 'storyboard') if data.get('pilot_only') else GATES
        for gate in required:
            if not data.get('approvals', {}).get(gate):
                errors.append('missing human approval evidence: ' + gate)
        for provider, row in budget(data).items():
            if row['spent'] or row['reserved']:
                if not row['approval_evidence']:
                    errors.append(provider + ': spending approval evidence absent')
            errors.extend(provider + ': ' + x for x in row['holds'])
    return errors


def init_project(args):
    root = Path(args.project).resolve()
    if (root / 'casefile.json').exists():
        raise ValueError('Existing project preserved; use status/resume rather than init')
    if not finite_number(args.seconds) or args.seconds <= 0 or args.fps <= 0:
        raise ValueError('Positive duration and fps required')
    exact_frames = args.seconds * args.fps
    if abs(exact_frames-round(exact_frames)) > 1e-8:
        raise ValueError('Duration must land on a whole frame')
    for folder in ('assets', 'production', 'renders', 'final', 'review'):
        (root/folder).mkdir(exist_ok=True, parents=True)
    profile_path = getattr(args, 'profile', None)
    profile = json.loads(Path(profile_path).expanduser().read_text()) if profile_path else {}
    data = {'schema_version': 1, 'workflow_version': VERSION, 'title': args.title,
            'brand': {'name': args.brand or profile.get('brand', {}).get('name', 'Studio'),
                      'website': args.website if args.website is not None else profile.get('brand', {}).get('website', '')},
            'authorities': profile.get('authorities', {}),
            'style': 'casefile-cinema',
            'timeline': {'seconds': args.seconds, 'fps': args.fps, 'frames': round(exact_frames),
                         'width': 3840, 'height': 2160, 'max_generated_clip_seconds': 15},
            'approvals': {gate: None for gate in GATES}, 'pilot_only': False,
            'budgets': {name: {'cap': 0, 'approval_evidence': None} for name in PROVIDERS},
            'shots': [], 'operations': [], 'deliveries': []}
    write_json(root/'casefile.json', data)
    (root/'START-HERE.md').write_text('''# Start your Casefile Cinema episode

1. Name the audience, one useful takeaway and desired action. Add evidence for business claims.
2. Point to your own approved character, cartoon, voice, logo and brand authorities. Keep them private.
3. Write the escalating story: stakes, question, earned reversal, next choice, useful resolution.
4. Lock words and actual voice timing. Add shots with half-open frame ranges and explicit speech modes to casefile.json.
5. Build the complete image board. Get its approval before motion. Record that evidence; the CLI does not grant it.
6. Record current account capabilities, exact job quotes, caps and user approval. Caps begin at zero.
7. Test one live and one cartoon complete speaking performance. Reuse passing pilots and approved assets.
8. Generate only missing approved motion, reconcile each debit and pause uncertain jobs. No automatic paid retry.
9. Conform/upscale, add exact vector/text overlays, smooth tracks, mix original audio, align manual captions.
10. Export, inspect, review playback, deliver within authorization, then reopen the exact platform item to verify it.

Provider generation and platform upload use your signed-in tools or approved API integration. This local CLI never spends credits or publishes.
''', encoding='utf-8')
    return {'project': str(root), 'state': 'ONBOARDING_READY', 'next': str(root/'START-HERE.md')}


def make_board(root, data):
    cards = []
    for s in data['shots']:
        source = root/s.get('image', '')
        visual = '<p>Artwork pending</p>'
        if s.get('image') and source.is_file():
            visual = '<img alt="Scene artwork" src="' + html.escape(source.resolve().as_uri(), quote=True) + '">'
        cards.append('<article><h2>' + html.escape(s['id']) + ' | ' + html.escape(s.get('title', '')) + '</h2>' + visual + '<p>' + html.escape(s.get('dialogue', '')) + '</p><small>' + html.escape(s.get('speech_mode', '')) + '</small></article>')
    result = '<!doctype html><meta charset="utf-8"><title>Casefile Cinema storyboard</title><style>body{background:#132632;color:#eee;font:16px system-ui;padding:32px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px}article{background:#243d4a;padding:18px;border-radius:12px}img{width:100%;height:auto}h1{color:#e3c28d}h2{font-size:18px}</style><h1>' + html.escape(data['title']) + '</h1><p>Storyboard review, not final animation or spending approval.</p><main>' + ''.join(cards) + '</main>'
    output = root/'review/storyboard.html'
    output.write_text(result, encoding='utf-8')
    return {'storyboard': str(output), 'shots': len(cards)}


def run(command):
    return subprocess.run(command, check=True, capture_output=True, text=True)


def probe(path):
    return json.loads(run(['ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-show_format', '-of', 'json', str(path)]).stdout)


def inspect_media(path):
    p = Path(path).resolve()
    before = digest(p)
    info = probe(p)
    run(['ffmpeg', '-nostdin', '-v', 'error', '-i', str(p), '-map', '0:v:0', '-map', '0:a:0?', '-f', 'null', '-'])
    measurement = None
    if any(s['codec_type'] == 'audio' for s in info['streams']):
        log = run(['ffmpeg', '-nostdin', '-hide_banner', '-i', str(p), '-vn', '-af', 'loudnorm=I=-16:TP=-1:LRA=11:print_format=json', '-f', 'null', '-']).stderr
        match = re.search(r'\{\s*"input_i".*?\}', log, re.DOTALL)
        if match:
            measurement = json.loads(match.group())
    if digest(p) != before:
        raise ValueError('Media changed during inspection; report invalidated')
    return {'status': 'DECODE_PASS_NOT_HUMAN_ACCEPTANCE', 'file': str(p), 'sha256': before,
            'probe': info, 'audio_measurement_input_fields_only': measurement}


def export_media(args):
    _, data = load(args.project)
    root = Path(args.project).resolve()
    source = Path(args.source).resolve()
    output = Path(args.output).resolve()
    if output.exists() or output == source:
        raise ValueError('Output exists; choose a new filename. Input is never overwritten.')
    t = data['timeline']
    info = probe(source)
    video = next(s for s in info['streams'] if s['codec_type'] == 'video')
    if not any(s['codec_type'] == 'audio' for s in info['streams']):
        raise ValueError('Source must be an approved picture-and-mastered-audio file')
    if int(video.get('nb_read_frames', 0)) != t['frames'] or Fraction(video['r_frame_rate']) != t['fps']:
        raise ValueError('Source timing differs from project; conform first, do not speed up speech')
    if video.get('color_transfer') not in ('bt709',) or video.get('color_primaries') not in ('bt709',):
        raise ValueError('Conform/tone-map and verify SDR BT709 before this delivery encode; tagging is not tone mapping')
    if (video['width'], video['height']) != (t['width'], t['height']):
        raise ValueError('Conform approved picture to final geometry first; delivery export is not an AI upscaler')
    output.parent.mkdir(parents=True, exist_ok=True)
    filters = f"scale={t['width']}:{t['height']}:force_original_aspect_ratio=decrease,pad={t['width']}:{t['height']}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p"
    source_hash = digest(source)
    with tempfile.TemporaryDirectory(prefix='casefile-encode-') as temporary:
        passlog = str(Path(temporary)/'two-pass')
        base = ['ffmpeg', '-nostdin', '-hide_banner', '-v', 'error', '-i', str(source), '-map', '0:v:0', '-vf', filters,
                '-c:v', 'libx264', '-preset', args.preset, '-profile:v', 'high', '-b:v', args.bitrate,
                '-maxrate', args.maxrate, '-bufsize', '120M', '-pix_fmt', 'yuv420p',
                '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
                '-x264-params', 'colorprim=bt709:transfer=bt709:colormatrix=bt709:fullrange=off', '-passlogfile', passlog]
        run(base + ['-pass', '1', '-an', '-f', 'null', '-'])
        run(base + ['-pass', '2', '-map', '0:a:0', '-c:a', 'aac', '-b:a', '384k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', str(output)])
    if digest(source) != source_hash:
        raise ValueError('Source changed while encoding; output cannot be certified')
    report = inspect_media(output)
    out_video = next(s for s in report['probe']['streams'] if s['codec_type'] == 'video')
    audio = report['audio_measurement_input_fields_only']
    failures = []
    if (out_video['width'], out_video['height']) != (t['width'], t['height']) or int(out_video['nb_read_frames']) != t['frames'] or Fraction(out_video['r_frame_rate']) != t['fps']:
        failures.append('output geometry or timing mismatch')
    if not audio or not math.isfinite(float(audio['input_i'])) or not -17 <= float(audio['input_i']) <= -15 or float(audio['input_tp']) > -1:
        failures.append('audio outside profile; master source before repeating encode')
    report.update({'source_sha256': source_hash, 'failures': failures, 'status': 'TECHNICAL_PASS_HUMAN_REVIEW_PENDING' if not failures else 'HOLD', 'resolution_provenance': 'Final dimensions do not establish native-generation resolution; retain source manifest.'})
    write_json(root/'review'/f'{output.stem}-qa.json', report)
    if failures:
        raise ValueError('; '.join(failures))
    return report


def install_skill(args):
    source = Path(__file__).resolve().parents[1]
    if args.destination:
        base = Path(args.destination).expanduser()
    elif args.target == 'codex':
        base = Path(os.environ.get('CODEX_HOME', str(Path.home()/'.codex')))/'skills'
    elif args.target == 'agents':
        base = Path.home()/'.agents/skills'
    else:
        base = Path.cwd()/'.agents/skills'
    target = base/source.name
    if target.exists() or target.is_symlink():
        raise ValueError('Installed skill preserved; remove or archive it explicitly before replacing')
    base.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    return {'installed': str(target), 'next': 'Start a new session or refresh skills, then invoke $casefile-cinema.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version', action='version', version=VERSION)
    sub = p.add_subparsers(dest='command', required=True)
    init = sub.add_parser('onboard', aliases=['init'], help='Create a private episode package; no generation')
    init.add_argument('--project', required=True);init.add_argument('--title', default='New Casefile Cinema episode')
    init.add_argument('--brand');init.add_argument('--website');init.add_argument('--profile', help='Private JSON authority index; never uploaded by this CLI')
    init.add_argument('--seconds', type=float, default=120);init.add_argument('--fps', type=int, default=24)
    sub.add_parser('doctor', help='Inspect local runtime only, without installing dependencies')
    install = sub.add_parser('install', help='Install this skill without overwriting existing skills')
    install.add_argument('--target', choices=['codex','agents','project'], default='codex');install.add_argument('--destination')
    for name in ('status','validate','budget','board','handoff'):
        parser = sub.add_parser(name);parser.add_argument('--project', required=True)
        if name == 'validate':parser.add_argument('--stage', choices=['plan','generation'], default='plan')
        if name == 'budget':
            parser.add_argument('--provider');parser.add_argument('--quote', type=float)
    inspect = sub.add_parser('inspect', help='Decode, probe, hash and measure existing media')
    inspect.add_argument('--media', required=True);inspect.add_argument('--report')
    export = sub.add_parser('export', help='Two-pass delivery encode from an already-mastered source')
    for flag in ('project','source','output'):export.add_argument('--'+flag, required=True)
    export.add_argument('--bitrate', default='45M');export.add_argument('--maxrate', default='60M');export.add_argument('--preset', default='medium')
    args = p.parse_args()
    try:
        if args.command in ('onboard','init'):result = init_project(args)
        elif args.command == 'install':result = install_skill(args)
        elif args.command == 'doctor':result = {'python': sys.version.split()[0], 'ffmpeg': shutil.which('ffmpeg'), 'ffprobe': shutil.which('ffprobe'), 'provider_authentication': 'NOT_TESTED', 'paid_calls': 0}
        elif args.command == 'inspect':
            result = inspect_media(args.media)
            if args.report:write_json(args.report, result)
        elif args.command == 'export':result = export_media(args)
        else:
            path, data = load(args.project);root = path.parent
            if args.command == 'status':result = {'title': data['title'], 'timeline': data['timeline'], 'shots': len(data['shots']), 'approvals': data['approvals'], 'budget': budget(data), 'deliveries': data.get('deliveries', [])}
            elif args.command == 'validate':
                issues = validate(data, root, args.stage);result = {'stage': args.stage, 'status': 'HOLD' if issues else 'LOCAL_CONTRACT_PASS', 'issues': issues}
                print(json.dumps(result, indent=2));return 1 if issues else 0
            elif args.command == 'budget':
                result = budget(data)
                if args.provider:
                    row = result[args.provider]
                    if args.quote is None or not finite_number(args.quote) or args.quote < 0 or row['holds'] or not row['approval_evidence'] or args.quote > row['remaining']:
                        raise ValueError('Quote absent, held, unapproved or above remaining cap')
                    result = {'status': 'WITHIN_RECORDED_CAP_NOT_SUBMITTED', 'provider': args.provider, 'quoted_credits': args.quote, 'remaining_after_quote': row['remaining']-args.quote}
            elif args.command == 'board':result = make_board(root, data)
            elif args.command == 'handoff':
                issues = validate(data, root, 'generation')
                if issues:raise ValueError('Handoff held: ' + '; '.join(issues))
                result = {'title':data['title'], 'shots':data['shots'], 'budgets':budget(data), 'instruction':'Operator must verify current provider feature/model, quote and job status. This file is not a generation request or new permission.'}
                write_json(root/'production/generation-handoff.json', result)
        print(json.dumps(result, indent=2, ensure_ascii=False));return 0
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print('HOLD: ' + str(error), file=sys.stderr);return 1


if __name__ == '__main__':
    sys.exit(main())
