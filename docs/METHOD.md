# Measuring method

**English** · [Česky](METHOD.cs.md)

## Before you start

1. Move other radioactive items several metres away. Do not open old clocks or instruments with radium paint: it crumbles.
2. Keep the detector in one place, always the same side to the glass. Take a photo.
3. Write down: name, known age and origin, weight, thickness at the measured spot, temperature.

## Measurement

| Step | Time |
|---|---|
| Background, no glass | 2 h |
| Glass of known age | 2 h |
| Examined glass | 2 h |
| Both glasses again through the same thin copper or aluminium sheet | 2 × 30 min |

The detector only accumulates its spectrum, so every measurement is a difference of two readings. Do not reset the spectrum in between.

```sh
uv run --with bleak python tools/read_radiacode.py data/my-glass start
uv run --with bleak python tools/read_radiacode.py data/my-glass end
```

Another device needs its own energy correction: `--fix SLOPE OFFSET`; `--fix 1 0` trusts the device. The default belongs to the one detector used here, which reads about 6 % low.

## Evaluation

1. Subtract background, scaled by time.
2. Fit Gaussian lines on a smooth base. A line counts as detected from 3 sigma.
3. Radium: both 352 keV (Pb-214) and 609 keV (Bi-214) must be detected.
4. U-235: the 186 keV line minus the part belonging to radium, estimated from 352 keV and the radium reference.
5. Compare the ratio 186/93 of two glasses. The program reports a difference only above 3 sigma.

## Known limits

- Thick glass absorbs 93 keV more than 186 keV and shifts the ratio even for the same uranium. That is why the sheet test and similar thickness matter.
- The base under the 93 keV line is curved; the stated error is statistical only.
- The radium reference is only 54 seconds long and currently dominates part of the U-235 error. It should be measured longer.
- Potassium-40 (1461 keV) may hint at potash glass, typical for Bohemia, but only qualitatively.
- The result is never a year.
