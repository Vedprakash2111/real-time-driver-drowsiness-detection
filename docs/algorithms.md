# Algorithms

## Eye Aspect Ratio

For eye landmark points \(p_0\) through \(p_5\):

\[
EAR =
\frac{\lVert p_1-p_5\rVert + \lVert p_2-p_4\rVert}
     {2\lVert p_0-p_3\rVert}
\]

The implementation averages the left and right eye EAR values. The horizontal
distance is guarded against division by zero.

- Open eyes generally produce higher EAR values.
- Blinking and prolonged closure produce lower values.
- Closed threshold: `EAR < 0.21`
- Consecutive threshold: more than 4 frames

## Mouth Aspect Ratio

For mouth landmark points \(p_0\) through \(p_7\):

\[
MAR =
\frac{
\lVert p_1-p_7\rVert +
\lVert p_2-p_6\rVert +
\lVert p_3-p_5\rVert
}{
2\lVert p_0-p_4\rVert
}
\]

- Closed or normal mouths generally produce lower MAR values.
- Open mouths and yawns generally produce higher values.
- Yawning threshold: `MAR >= 0.75`
- Consecutive threshold: more than 4 frames

## Temporal Filtering

Single-frame decisions are intentionally avoided:

```text
closed_frames = closed_frames + 1 when EAR is below the threshold
               otherwise 0

if closed_frames > 4:
    state = DROWSY
```

The same pattern is used for yawn detection. This distinguishes sustained
fatigue patterns from brief eye blinks or transient mouth movements.

## Alert Policy

A drowsiness alert is emitted every two seconds while the drowsy counter remains
active. The alert is implemented with `winsound.Beep(2500, 1000)` on Windows.
