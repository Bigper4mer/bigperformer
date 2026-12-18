"""Check per-frame text bounds on a 1080 by 1920 vertical master."""
import json
import sys
from pathlib import Path

data = json.loads(Path(sys.argv[1]).read_text())
frames = data['frames']
if len(frames) != data['endExclusive'] - data['start'] or not frames:
    sys.exit('Provide one bounding box for every frame in the interval.')
errors = []
for frame, box in enumerate(frames, data['start']):
    left, top, right, bottom = box
    if not (160 <= left < right <= 780 and 260 <= top < bottom <= 1280):
        errors.append(frame)
if errors:
    sys.exit(f'Check the following frames for overlap: {errors}')
print(f'{len(frames)} frames inside the test area. Verify the destination player separately.')
