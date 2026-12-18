#!/usr/bin/env python3
"""Create a safe video package and check recorded contracts; no rendering or acceptance claims."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil
import sys

SKILL = Path(__file__).resolve().parent.parent


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def init(project, brief=None):
    project = Path(project).expanduser().resolve()
    source = Path(brief).expanduser().resolve() if brief else None
    if source and not source.is_file():
        raise ValueError('Brief must be an existing file')
    target = project / 'paper-film'
    target.mkdir(parents=True, exist_ok=False)  # Never overwrite an existing package.
    try:
        job = json.loads((SKILL / 'assets/job-template.json').read_text())
        for name in ['assets', 'audio', 'composition', 'final', 'qa', 'review']:
            (target / name).mkdir()
        if source:
            (target / 'inputs').mkdir()
            copied = target / 'inputs' / source.name
            shutil.copy2(source, copied)
            job['brief'].update(source=copied.relative_to(target).as_posix(), sha256=sha(copied))
        (target / 'production-job.json').write_text(json.dumps(job, indent=2) + '\n')
        shutil.copy2(SKILL / 'assets/motion-kernel.mjs', target / 'composition/motion-kernel.mjs')
    except Exception:
        shutil.rmtree(target)  # Only this invocation's newly created directory.
        raise
    return target


def check(package, ready=False):
    root = Path(package).expanduser().resolve()
    errors, pending = [], []
    job = json.loads((root / 'production-job.json').read_text())

    def require(ok, message):
        if not ok:
            errors.append(message)

    def local_file(value):
        if not isinstance(value, str) or not value:
            return None
        p = (root / value).resolve()
        if not p.is_relative_to(root) or not p.is_file():
            return None
        return p

    def record_file(record, label):
        p = local_file(record.get('file'))
        require(p is not None, f'{label}: missing or external file')
        digest = record.get('sha256')
        require(isinstance(digest, str) and len(digest) == 64, f'{label}: SHA-256 required')
        if p and digest:
            require(sha(p) == digest, f'{label}: hash mismatch')
        return digest

    require(job.get('schema_version') == 1, 'Unsupported schema version')
    spec = job['spec']
    for key in ['width', 'height', 'fps_num', 'fps_den', 'sample_rate']:
        require(type(spec.get(key)) is int and spec[key] > 0, f'spec.{key} must be a positive integer')
    if errors:
        return errors, pending
    fps = Fraction(spec['fps_num'], spec['fps_den'])
    versions = spec['pacing_versions']
    require(isinstance(versions, list) and bool(versions) and all(isinstance(v,str) and v for v in versions), 'Invalid pacing versions')
    require(len(versions) == len(set(versions)), 'Duplicate pacing versions')
    require(job['creative']['asset_method'] in ['auto','full-body-cuts','direct-parts','whole-body','hybrid'], 'Unknown asset method')
    require(type(job['creative']['manual_fitting']) is bool, 'manual_fitting must be optional boolean')
    brief = job['brief']
    if brief.get('source'):
        record_file({'file':brief['source'],'sha256':brief.get('sha256')}, 'brief')
    if not brief.get('idea') and not brief.get('source'):
        pending.append('Brief interpretation or source required')
    timeline = job['timeline']
    count = timeline.get('source_frames')
    if count is not None:
        require(type(count) is int and count > 0, 'Invalid source frame count')
    for word in timeline.get('words', []):
        require(0 <= word['start'] < word['end'], 'Invalid word interval')
        if count:
            require(word['end'] <= float(Fraction(count,1)/fps) + 1e-6, 'Word exceeds source duration')
    for cue in timeline.get('cues', []):
        f = cue.get('source_frame')
        require(type(f) is int and f >= 0 and (count is None or f < count), 'Cue outside source clock')
    for a,b in timeline.get('protected_action_ranges', []):
        require(type(a) is int and type(b) is int and 0 <= a < b and (count is None or b <= count), 'Invalid protected action interval')
    for version, segments in timeline.get('edits', {}).items():
        require(version in versions, f'Edit map for undeclared version {version}')
        prior, out = 0, 0
        for seg in segments:
            a,b = seg['source']; c,d = seg['output']
            require(all(type(v) is int for v in [a,b,c,d]), 'Edit boundaries must be integer frames')
            require(0 <= a < b and a >= prior and c == out and d-c == b-a, 'Non-monotone, discontinuous or stretched edit map')
            if count:
                require(b <= count, 'Edit exceeds source frame count')
            prior, out = b,d
        for word in timeline.get('words', []):
            a,b = float(fps)*word['start'],float(fps)*word['end']
            require(any(x['source'][0] <= a+1e-6 and x['source'][1] >= b-1e-6 for x in segments), f'{version}: cut inside or removed spoken word')
        # Every protected interval must be retained contiguously in the source map.
        for a,b in timeline.get('protected_action_ranges', []):
            require(any(x['source'][0] <= a and x['source'][1] >= b for x in segments), f'{version}: cut inside protected action')
    for index, asset in enumerate(job.get('assets', [])):
        record_file(asset, f'asset {index}')
    export_hashes = {}
    for export in job.get('exports', []):
        version = export['version']
        require(version in versions and version not in export_hashes, 'Unexpected or duplicate export version')
        digest = record_file(export, f'export {version}')
        export_hashes[version] = digest
        require(export.get('frames',0) > 0, 'Export frame count required')
        if export.get('frames',0) > 0:
            seconds = float(Fraction(export['frames'],1)/fps)
            require(abs(export.get('duration_seconds',-1)-seconds) <= 1/float(fps), 'Export duration/frame mismatch')
        for key in ['width','height']:
            require(export.get(key) == spec[key], f'Export {key} mismatch')
        if version in timeline.get('edits', {}) and timeline['edits'][version]:
            require(export.get('frames') == timeline['edits'][version][-1]['output'][1], 'Export/edit frame count mismatch')
    technical = ['browser','visual_self_review','decode_and_format','captions','audio_measurement']
    for name in technical + ['human_playback','human_listening','rights']:
        require(name in job['qa'], f'Missing separate QA status: {name}')
    for name, item in job['qa'].items():
        require(item.get('status') in ['pending','pass','fail','not_applicable'], f'Invalid QA status: {name}')
        if item.get('status') == 'pass':
            require(bool(item.get('evidence')), f'{name}: PASS without evidence')
            for evidence in item.get('evidence', []):
                record_file(evidence, f'{name} evidence')
            for version,digest in item.get('applies_to', {}).items():
                require(export_hashes.get(version) == digest, f'{name}: stale or unknown export hash')
        if item.get('status') in ['pending','fail']:
            pending.append(f'{name}: {item["status"]}')
        if ready and name in technical:
            require(item.get('status') in ['pass','not_applicable'], f'{name}: affected QA incomplete')
            if item.get('status') == 'not_applicable':
                require(bool(item.get('reason')), f'{name}: not_applicable needs reason')
            else:
                require(set(item.get('applies_to', {})) == set(versions), f'{name}: missing version hash coverage')
    if ready:
        require(set(export_hashes) == set(versions), 'Requested exports incomplete')
        require(bool(count), 'Source frame count missing')
    if job.get('delivery',{}).get('public_release'):
        require(job['authorization']['public_release'].get('status') == 'authorized', 'Public release authorization not recorded')
    return errors, pending


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    create = sub.add_parser('init'); create.add_argument('project'); create.add_argument('--brief')
    verify = sub.add_parser('check'); verify.add_argument('package'); verify.add_argument('--ready', action='store_true')
    args = parser.parse_args()
    try:
        if args.command == 'init':
            print(init(args.project,args.brief)); return 0
        errors,pending = check(args.package,args.ready)
        print(json.dumps({'contract':'FAIL' if errors else 'PASS','errors':errors,'pending':pending,
                          'scope':'Recorded contracts and referenced files only; no visual/listening/rights certification'},indent=2))
        return 1 if errors else 0
    except (OSError,ValueError,KeyError,TypeError,ZeroDivisionError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr); return 2


if __name__ == '__main__':
    sys.exit(main())
