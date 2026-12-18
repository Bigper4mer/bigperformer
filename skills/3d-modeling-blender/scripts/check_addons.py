"""Run inside Blender with runpy, or as a standalone Blender -P preflight."""
import hashlib
import os
from pathlib import Path
import sys

import addon_utils
import bpy

MODULES = {key: 'bl_ext.blender_org.' + key for key in (
    'light_it_up clothdrop_reborn iocgpoly_lip_sync camera_shakify mio3_uv '
    'looptools extra_curve_objectes bool_tool add_camera_rigs animall '
    'archimesh scatter_objects turnaround_camera'
).split()}
MODULES.update(spring_bones='BSB-Blender-Spring-Bones',
               blenderkit='bl_ext.user_default.blenderkit',
               rigify='rigify', node_wrangler='node_wrangler', pose_library='pose_library')


def check_free_only(module):
    root = Path(sys.modules[module].__file__).resolve().parent
    baseline = os.environ.get('BLENDERKIT_FREE_ONLY_MANIFEST')
    if not baseline:
        raise RuntimeError('Missing verified free-only baseline. Skip BlenderKit.')
    record = Path(baseline).expanduser()
    hashes = dict(reversed(line.split()) for line in record.read_text().splitlines())
    if set(hashes) != {'client_lib.py', 'download.py', 'search.py', 'ui_panels.py'}:
        raise RuntimeError('Incomplete Blendkit free-only baseline')
    for name, expected in hashes.items():
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != expected:
            raise RuntimeError(f'Blendkit changed: {name}. Recheck free-only safeguards before use.')
    client = sys.modules[module + '.client_lib']
    blocked = [{}, {'isFree': False, 'canDownload': True}, {'isFree': True, 'userPrice': 1},
               {'isFree': True, 'variants': [{'isFree': False}]}, {'isFree': True, 'isForSale': True}]
    if any(client.free_asset(a) for a in blocked) or not client.free_asset({'isFree': True}):
        raise RuntimeError('Blendkit price checks failed')
    if bpy.context.preferences.addons[module].preferences.auto_check_update:
        raise RuntimeError('Review Blendkit updates before asset use')


def check(*keys):
    for key in keys or tuple(MODULES):
        module = MODULES[key]
        if not addon_utils.check(module)[1] or module not in sys.modules:
            raise RuntimeError(f'{key} unavailable in this Blender process')
        if key == 'blenderkit':
            check_free_only(module)
        if key == 'iocgpoly_lip_sync' and not hasattr(bpy.types.Object, 'lipsync2d_props'):
            raise RuntimeError('Lip Sync properties missing')
        if key == 'spring_bones' and not hasattr(bpy.types.Scene, 'bsb_scene_properties'):
            raise RuntimeError('Spring Bones properties missing')
        print('READY', key, '(free-only checks passed)' if key == 'blenderkit' else '')


if __name__ == '__main__':
    check(*(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []))
