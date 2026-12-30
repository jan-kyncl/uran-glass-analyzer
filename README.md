# Uran Glass Analyzer

**English** · [Česky](README.cs.md)

Can a pocket gamma spectrometer tell whether a piece of uranium glass was made before or after the war? This project measures uranium glass with a [Radiacode RC-102](https://radiacode.com/docs/en/devices/technical-specification) and looks for two clues: leftover radium and the share of uranium-235.

> **Status: 30 December 2026.** Three blind tests, three correct answers: one post-war glass and two old ones. Three glasses are still too few for proof, so treat the method as **promising but not proven**.

![Infographic: how uranium glass is measured and what radium and U-235 say about its age](figures/infographic.en.png)

## What we already see

![Spectrum of uranium glass and background with Th-234 and U-235 lines](figures/spectrum.en.png)

Uranium shows clearly after a few minutes. In this glass the radium lines are missing.

![Spectra of uranium glass and radium paint](figures/fingerprint.en.png)

## Blind tests

Each verdict was given before the owner revealed the age.

| | Glass B | Glass C | Glass D |
|---|---|---|---|
| Verdict | post-war, depleted uranium (80–85 % confident) | pre-war, natural uranium (65–70 % confident) | pre-war, natural uranium (70 %), probably Bohemian potash glass (55–60 %) |
| Owner's answer | **post-war** | **19th century** | **Bohemian apothecary vase, turn of the 19th and 20th century**, pale yellow-green |
| 186 keV (U-235) | 0.21 ± 0.08 cps | 1.88 ± 0.10 cps | 0.25 ± 0.05 cps |
| 352 keV (radium) | 0.01 ± 0.04 cps | −0.01 ± 0.05 cps | −0.04 ± 0.03 cps |
| 1461 keV (potassium) | 0.000 ± 0.005 cps | −0.001 ± 0.005 cps | 0.012 ± 0.004 cps |
| Measuring time | 28 min | 32 min | 91 min |

![U-235 share and potassium of the three glasses](figures/results.en.png)

![Spectra of glass B and glass C scaled to the same uranium-238](figures/compare.en.png)

- **U-235 decided.** Per unit of uranium-238, glass B has 0.23 ± 0.10 of the U-235 signal of glass C. Depleted against natural uranium would give 0.28. Glass D has 0.96 ± 0.21, like natural uranium.
- **Potassium is only a hint.** Glass D shows an excess at 1461 keV of about 3 sigma, and the owner confirmed Bohemian origin. It is not proof: the background was much shorter than the glass measurement, counts are also slightly raised above 1700 keV where potassium cannot contribute, and a person near the detector adds potassium too.
- **Radium did not help.** Neither old glass shows any, so missing radium does not mean post-war glass.
- **Limits of the test.** Confidence figures are judgements. For glasses C and D it was known that the owner has a pre-war piece, so only the uranium type and potassium were judged fully blind. Glass D contains about one sixth of the uranium of glass C; its U-235 share moves between 0.3 and 0.9 with the choice of fitted base. Depleted uranium was not confirmed independently, and different glass thickness also shifts the lines.

`uga.py analyze` still answers “undecided” for all three; use `compare` with a glass of known age.

## Why radium is a clue

![Calculated return of Th-234 and Ra-226 after uranium is purified](figures/ingrowth.en.png)

Refining separates uranium from radium. Radium grows back so slowly that after a century only about 0.002 % is there. A clear radium signal therefore means the uranium was not fully purified, which was common before the war. New glass made from old raw material can show a little too.

**Missing radium says little, though.** Neither old glass measured here shows any. In her [1911 Nobel lecture](https://www.nobelprize.org/prizes/chemistry/1911/marie-curie/lecture/) Marie Curie describes that when uranium salts were made from Joachimsthal pitchblende, the radium stayed in the residue. Uranium low in radium was therefore available long before the war, at least from there. Where the uranium in these glasses came from is not known.

## Why U-235 is a clue

![U-235 to Pa-234m peak ratios by period of manufacture](figures/study.en.png)

A [Japanese study of 27 glasses](https://doi.org/10.3327/taesj2002.4.1) found depleted uranium in many post-war pieces. A Radiacode cannot separate the lines used there, so this project uses 186 keV against 93 keV and compares glasses **with each other**.

## How long to measure

![Detection limit against measuring time](figures/timing.en.png)

## Try it

You need [uv](https://docs.astral.sh/uv/).

```sh
uv run --with numpy python uga.py analyze data/glass-b
uv run --with numpy python uga.py compare data/glass-c data/glass-b
uv run --with numpy python tests/test_uga.py
uv run --with numpy --with matplotlib python tools/make_figures.py
```

For your own glass, replace `data/glass-b`; glass C serves as the natural-uranium reference on the same detector. Steps for measuring: [docs/METHOD.md](docs/METHOD.md).

| Path | Contents |
|---|---|
| `uga.py` | analyzer (English and Czech output) |
| `data/` | real readings: glass, background, radium reference |
| `figures/` | charts and infographic in both languages |
| `tools/` | chart generator and Bluetooth reader |

## Next

- [ ] Fix the detector and the glass in one marked place, the same for every measurement
- [ ] Measure with copper tape: record its thickness and number of layers, the same for every glass and for background
- [ ] Take background as long as the glass, at least 90 minutes for weak glass, with nobody near the detector; then recheck potassium
- [ ] Re-measure glasses B, C and D under these conditions
- [ ] Measure more glasses of known age, above all post-war glass made from natural uranium and old glass that still holds radium
- [ ] Use the 63/93 keV ratio, both lines from Th-234, to check the effect of glass thickness; repeat through 1 mm of copper to check the 93 keV line
- [ ] Set decision limits only after more glasses of known age
- [ ] Then possibly a standalone app

## Sources

- S. Suzuki, A. Nagayama, N. Oi: *Measurement of Gamma-Ray Spectrum from Uranium Glass*, 2005, [doi.org/10.3327/taesj2002.4.1](https://doi.org/10.3327/taesj2002.4.1)
- Half-lives and gamma lines: [IAEA LiveChart](https://nds.iaea.org/relnsd/vcharthtml/VChartHTML.html)
- Device protocol: [cdump/radiacode](https://github.com/cdump/radiacode) (MIT)

## License

[MIT](LICENSE), code, data and figures.

Hobby project, not affiliated with Radiacode. It does not assess safety and is not an appraisal.
