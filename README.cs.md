# Uran Glass Analyzer

[English](README.md) · **Česky**

Pozná kapesní gama spektrometr, jestli uranové sklo vzniklo před válkou, nebo po ní? Projekt měří uranové sklo měřičem [Radiacode RC-102](https://radiacode.com/docs/en/devices/technical-specification) a hledá dvě stopy: zbytek radia a podíl uranu 235.

> **Stav: 30. prosince 2026.** První test naslepo vyšel: jedno sklo bylo správně určené jako poválečné. Jeden úspěch ze dvou možných odpovědí může být i náhoda, takže metoda je **nadějná, ale neověřená**.

![Infografika: jak se uranové sklo měří a co radium a U-235 říkají o jeho stáří](figures/infographic.cs.png)

## Co už vidíme

![Spektrum uranového skla a pozadí s čarami Th-234 a U-235](figures/spectrum.cs.png)

Uran je zřetelný po pár minutách. Čáry radia u tohoto skla chybějí.

![Spektra uranového skla a radiové barvy](figures/fingerprint.cs.png)

## První test naslepo

Verdikt padl dřív, než majitel stáří prozradil: **poválečné, ochuzený uran, jistota 80–85 %** (úsudek, ne vypočtená pravděpodobnost). Majitel potvrdil poválečné sklo; přesný rok ani výrobce zapsané nejsou a samotný ochuzený uran nezávisle ověřený není.

| Stopa | Naměřeno (28 min sklo, 34 min pozadí) | Čekalo by se u přírodního uranu |
|---|---|---|
| 186 keV (U-235) | 0,21 ± 0,08 cps; podle volby podkladu 0,07 až 0,51 | asi 1,2 cps a víc (odhad) |
| 352 keV (radium) | 0,01 ± 0,04 cps | netýká se: je vidět, když radium v uranu zbylo |
| 609 keV (radium) | 0,03 ± 0,02 cps | totéž |

Odhad spojuje intenzity čar z IAEA s pohlcováním v 1 cm CsI podle NIST a není ověřený na skle známého stáří. Program sám proto zatím odpovídá „nejde rozhodnout“.

## Proč je radium stopa

![Vypočtený návrat Th-234 a Ra-226 po vyčištění uranu](figures/ingrowth.cs.png)

Při výrobě se uran od radia odděluje. Radium dorůstá tak pomalu, že po sto letech ho je zpátky jen asi 0,002 %. Zřetelné radium tedy znamená, že uran nebyl úplně vyčištěný, což bylo běžné před válkou. Trochu ho ale může mít i nové sklo ze staré suroviny.

## Proč je U-235 stopa

![Poměry píků U-235 a Pa-234m podle doby výroby](figures/study.cs.png)

[Japonská studie 27 skel](https://doi.org/10.3327/taesj2002.4.1) našla v mnoha poválečných kusech ochuzený uran. Radiacode tamní čáry neoddělí, proto se tu používá 186 keV proti 93 keV a skla se porovnávají **mezi sebou**.

## Jak dlouho měřit

![Mez zjistitelnosti podle doby měření](figures/timing.cs.png)

## Vyzkoušejte

Potřebujete [uv](https://docs.astral.sh/uv/).

```sh
uv run --with numpy python uga.py analyze data/glass-b --lang cs
uv run --with numpy python uga.py compare data/glass-b data/jine-sklo --lang cs
uv run --with numpy python tests/test_uga.py
uv run --with numpy --with matplotlib python tools/make_figures.py
```

Pro `compare` je potřeba druhé sklo, které si sami změříte. Postup měření: [docs/METHOD.cs.md](docs/METHOD.cs.md).

| Cesta | Obsah |
|---|---|
| `uga.py` | analyzátor (výstup anglicky i česky) |
| `data/` | skutečné odečty: sklo, pozadí, radiová reference |
| `figures/` | grafy a infografika v obou jazycích |
| `tools/` | generátor grafů a čtečka přes Bluetooth |

## Co dál

- Stejně změřit sklo z doby před 1. světovou válkou; metoda vyzkoušená jen na poválečném skle toho moc nedokazuje
- Poměrem 63/93 keV (obě čáry má Th-234) ověřit vliv tloušťky skla; měřením přes 1 mm mědi ověřit čáru 93 keV
- Meze pro rozhodování nastavit až podle více skel známého stáří
- Potom případně samostatná aplikace

## Zdroje

- S. Suzuki, A. Nagayama, N. Oi: *Measurement of Gamma-Ray Spectrum from Uranium Glass*, 2005, [doi.org/10.3327/taesj2002.4.1](https://doi.org/10.3327/taesj2002.4.1)
- Poločasy a čáry gama: [IAEA LiveChart](https://nds.iaea.org/relnsd/vcharthtml/VChartHTML.html)
- Protokol měřiče: [cdump/radiacode](https://github.com/cdump/radiacode) (MIT)

## Licence

[MIT](LICENSE), kód, data i grafy.

Hobby projekt, nesouvisí s firmou Radiacode. Neposuzuje bezpečnost a není znaleckým posudkem.
