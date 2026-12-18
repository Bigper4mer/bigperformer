---
name: route-animation
description: Make an animated vertical route overlay from ordered geographic coordinates, including short dateline crossings. Use for travel sequences, map explainers and distance reveals.
---

# Route animation

Clarify the geographic claim, ordered stops, intended direction, clip duration and whether the path is approximate. Record coordinate sources and usage rights. If only the endpoints are known, label the connection schematic. Route geometry cannot prove a road taken, flight path, transit time or legal boundary.

## Draw the path

Use [trip.json](examples/trip.json) as a schema. Enter decimal degrees, with east and north positive. Labels take one to three alphanumeric characters. Put longer names in a separate legend. The sample is fictional and crosses the date line. From the skill folder, choose new output filenames in the project.

```sh
python3 scripts/route.py examples/trip.json trip.svg
python3 scripts/route.py examples/trip.json half.svg --progress 0.5
```

The standard-library renderer produces a transparent 1080 × 1920 SVG. Open the animated version over a dark background in a browser. It uses spherical Mercator with a latitude limit of 85 degrees, choosing the shorter longitudinal crossing per segment. For an intentional long crossing, insert verified intermediate points. A light line advances at a constant fraction of projected path length. This is an editorial timing choice.

## Integrate and verify

For a seekable video, use the frozen version at progress = clamp((current frame − start) / (arrival − start), 0, 1). Alternatively inline the SVG once, remove the animate element and drive the foreground path's stroke-dashoffset with 1 − progress. Hold the completed route under the payoff line. Match any licensed basemap to the same projection, scale and translation before compositing.

Check first, middle, final and each turn against the source. Reject a full-world detour across the date line, reversed order, clipped labels, or two overlapping names. For dense stops split the route into chapters. Verify the rendered file at phone size. Deliver the editable coordinates, overlay, attribution and any unconfirmed geography. Do not expose private addresses.
