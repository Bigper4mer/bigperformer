"""Draw an illustrative route as animated SVG, or freeze one position for review."""
import argparse
import html
import json
import math
from pathlib import Path


def draw(trip, progress=None):
    stops = trip["stops"]
    seconds = float(trip["seconds"])
    if len(stops) < 2 or not 0 < seconds <= 3600:
        raise ValueError("Supply at least two stops and a positive duration up to one hour.")
    points = []
    for stop in stops:
        x, lat = float(stop["lon"]), float(stop["lat"])
        if not (-180 <= x <= 180 and -85 <= lat <= 85):
            raise ValueError("Outside supported longitude or latitude range")
        if points:
            x += 360 * round((points[-1][0] - x) / 360)
        y = -math.degrees(math.asinh(math.tan(math.radians(lat))))
        points.append((x, y))
    xs, ys = zip(*points)
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    if not max(w, h):
        raise ValueError("Choose distinct stops")
    scale = 1 / max(w / 460, h / 780)
    xy = [(470 + (x - min(xs) - w / 2) * scale,
           805 + (y - min(ys) - h / 2) * scale) for x, y in points]
    route = "M" + " L".join(f"{x:.3f},{y:.3f}" for x, y in xy)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">',
             f'<path d="{route}" fill="none" stroke="#486075" stroke-width="12"/>']
    if progress is not None and not 0 <= progress <= 1:
        raise ValueError("Progress must be between zero and one")
    offset = 1 if progress is None else 1 - progress
    parts.append(f'<path d="{route}" pathLength="1" fill="none" stroke="#26dbc2" stroke-width="12" stroke-dasharray="1 1" stroke-dashoffset="{offset}">')
    if progress is None:
        parts.append(f'<animate attributeName="stroke-dashoffset" from="1" to="0" dur="{seconds}s" fill="freeze"/>')
    parts.append('</path>')
    for (x, y), stop in zip(xy, stops):
        label = str(stop["label"]).strip()
        if not 1 <= len(label) <= 3 or not label.isalnum():
            raise ValueError("Use a one to three character alphanumeric label")
        parts.append(f'<circle cx="{x}" cy="{y}" r="16" fill="#fff"/>')
        parts.append(f'<text x="{x}" y="{y-34}" font-family="sans-serif" font-size="40" fill="white" stroke="#132433" stroke-width="8" paint-order="stroke" text-anchor="middle">{html.escape(label)}</text>')
    return "\n".join(parts + ['</svg>'])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trip", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--progress", type=float)
    args = parser.parse_args()
    data = draw(json.loads(args.trip.read_text(encoding="utf-8")), args.progress)
    with args.output.open("x", encoding="utf-8") as target:
        target.write(data)
