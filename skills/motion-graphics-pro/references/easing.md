# Easing, in practice

Easing is how fast a value changes between two keyframes. It is most of what separates motion
that feels designed from motion that feels generated.

## Which curve for which move

| The move | The curve | Why |
|---|---|---|
| Something arrives | ease-out (fast, then settles) | It was already moving before the viewer saw it |
| Something leaves | ease-in (slow, then fast) | It gathers speed and is gone |
| Something moves between two resting places | ease-in-out | It starts and stops |
| A number counts up | strong ease-out | The last digits are the ones read |
| A pop — a badge, an emoji | overshoot: past the value, then back | It has weight |
| A camera push on a still | linear, or very slight ease-in-out | The eye should not notice it start |

Linear is right only for things that never rest: a slow push, a looping rotation, a scroll.

## Bezier values that work

For `keyframe.bezier`, as the four control values:

- Standard ease-out: `0.16, 1, 0.3, 1`
- Standard ease-in: `0.7, 0, 0.84, 0`
- Ease-in-out: `0.65, 0, 0.35, 1`
- Gentle overshoot: `0.34, 1.56, 0.64, 1`

Use one ease-out and one ease-in for the whole video. Mixing curves reads as inconsistency.

## Durations

At 30 frames per second:

- Small things (an icon, a word): 6–10 frames
- A title or a lower third: 10–14 frames
- A full-frame move or a transition: 14–20 frames
- A count-up: 20–30 frames

Halve the number of things moving before you lengthen a duration.

## Stagger

Elements of one graphic enter 2–4 frames apart, in the order they are read: the bar, then the
name, then the role. More than 6 frames apart and they stop reading as one graphic.
