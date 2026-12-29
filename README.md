# Uran Glass Analyzer

**English** · [Česky](README.cs.md)

Can a pocket gamma spectrometer tell whether a piece of uranium glass was made before or after the war? This project measures uranium glass with a [Radiacode RC-102](https://radiacode.com/docs/en/devices/technical-specification) and looks for two clues: leftover radium and the share of uranium-235.

> **Status: first version, 29 December 2026.** The analyzer works and is tested on simulated spectra. Only one glass has been measured so far, for 7 minutes, and its age is not recorded. Telling glasses apart by age with this detector is **not proven yet**.

![Infographic: how uranium glass is measured and what radium and U-235 say about its age](figures/infographic.en.png)

## What we already see

![Spectrum of uranium glass and background with Th-234 and U-235 lines](figures/spectrum.en.png)

Uranium shows clearly after a few minutes. The radium lines of this glass stay below the detection limit (1.7 and 2.8 sigma), so its age is undecided.

![Spectra of uranium glass and radium paint](figures/fingerprint.en.png)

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
uv run --with numpy python uga.py analyze data/glass-a
uv run --with numpy python uga.py compare data/glass-a data/other-glass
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

- Measure one glass from before World War I and one post-war glass, 2 hours each, with equally long background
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
