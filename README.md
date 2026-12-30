# Uran Glass Analyzer

**English** · [Česky](README.cs.md)

Can a pocket gamma spectrometer tell whether a piece of uranium glass was made before or after the war? This project measures uranium glass with a [Radiacode RC-102](https://radiacode.com/docs/en/devices/technical-specification) and looks for two clues: leftover radium and the share of uranium-235.

> **Status: 30 December 2026.** The first blind test succeeded: one glass was correctly judged post-war. One success out of two possible answers can still be luck, so the method is **promising but not proven**.

![Infographic: how uranium glass is measured and what radium and U-235 say about its age](figures/infographic.en.png)

## What we already see

![Spectrum of uranium glass and background with Th-234 and U-235 lines](figures/spectrum.en.png)

Uranium shows clearly after a few minutes. In this glass the radium lines are missing.

![Spectra of uranium glass and radium paint](figures/fingerprint.en.png)

## First blind test

The verdict was given before the owner revealed the age: **post-war, depleted uranium, 80–85 % confident** (a judgement, not a calculated probability). The owner confirmed post-war glass; the exact year and maker are not recorded, and depleted uranium itself has not been confirmed independently.

| Clue | Measured (28 min glass, 34 min background) | Expected for natural uranium |
|---|---|---|
| 186 keV (U-235) | 0.21 ± 0.08 cps; 0.07 to 0.51 depending on the fitted base | about 1.2 cps or more (estimate) |
| 352 keV (radium) | 0.01 ± 0.04 cps | not applicable: visible if radium was left behind |
| 609 keV (radium) | 0.03 ± 0.02 cps | same |

The estimate combines IAEA line intensities with NIST absorption data for 1 cm of CsI and is not calibrated on a glass of known age. The program itself therefore still answers “undecided”.

## Why radium is a clue

![Calculated return of Th-234 and Ra-226 after uranium is purified](figures/ingrowth.en.png)

Refining separates uranium from radium. Radium grows back so slowly that after a century only about 0.002 % is there. A clear radium signal therefore means the uranium was not fully purified, which was common before the war. New glass made from old raw material can show a little too.

## Why U-235 is a clue

![U-235 to Pa-234m peak ratios by period of manufacture](figures/study.en.png)

A [Japanese study of 27 glasses](https://doi.org/10.3327/taesj2002.4.1) found depleted uranium in many post-war pieces. A Radiacode cannot separate the lines used there, so this project uses 186 keV against 93 keV and compares glasses **with each other**.

## How long to measure

![Detection limit against measuring time](figures/timing.en.png)

## Try it

You need [uv](https://docs.astral.sh/uv/).

```sh
uv run --with numpy python uga.py analyze data/glass-b
uv run --with numpy python uga.py compare data/glass-b data/other-glass
uv run --with numpy python tests/test_uga.py
uv run --with numpy --with matplotlib python tools/make_figures.py
```

`compare` needs a second glass you measured yourself. Steps for measuring: [docs/METHOD.md](docs/METHOD.md).

| Path | Contents |
|---|---|
| `uga.py` | analyzer (English and Czech output) |
| `data/` | real readings: glass, background, radium reference |
| `figures/` | charts and infographic in both languages |
| `tools/` | chart generator and Bluetooth reader |

## Next

- Measure a glass from before World War I in the same way; a method that has only seen post-war glass proves little
- Use the 63/93 keV ratio, both lines from Th-234, to check the effect of glass thickness; repeat through 1 mm of copper to check the 93 keV line
- Set decision limits only after more glasses of known age
- Then possibly a standalone app

## Sources

- S. Suzuki, A. Nagayama, N. Oi: *Measurement of Gamma-Ray Spectrum from Uranium Glass*, 2005, [doi.org/10.3327/taesj2002.4.1](https://doi.org/10.3327/taesj2002.4.1)
- Half-lives and gamma lines: [IAEA LiveChart](https://nds.iaea.org/relnsd/vcharthtml/VChartHTML.html)
- Device protocol: [cdump/radiacode](https://github.com/cdump/radiacode) (MIT)

## License

[MIT](LICENSE), code, data and figures.

Hobby project, not affiliated with Radiacode. It does not assess safety and is not an appraisal.
