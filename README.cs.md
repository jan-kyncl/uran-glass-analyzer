# Uran Glass Analyzer

[English](README.md) · **Česky**

Pozná kapesní gama spektrometr, jestli uranové sklo vzniklo před válkou, nebo po ní? Projekt měří uranové sklo měřičem [Radiacode RC-102](https://radiacode.com/docs/en/devices/technical-specification) a hledá dvě stopy: zbytek radia a podíl uranu 235.

> **Stav: první verze, 29. prosince 2026.** Analyzátor funguje a je vyzkoušený na simulovaných spektrech. Zatím je změřené jediné sklo, 7 minut, a jeho stáří není zapsané. Rozlišení stáří tímto měřičem **ještě není ověřené**.

![Infografika: jak se uranové sklo měří a co radium a U-235 říkají o jeho stáří](figures/infographic.cs.png)

## Co už vidíme

![Spektrum uranového skla a pozadí s čarami Th-234 a U-235](figures/spectrum.cs.png)

Uran je zřetelný po pár minutách. Čáry radia u tohoto skla zůstaly pod mezí průkaznosti (1,7 a 2,8 sigma), takže o stáří zatím nejde rozhodnout.

![Spektra uranového skla a radiové barvy](figures/fingerprint.cs.png)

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
uv run --with numpy python uga.py analyze data/glass-a --lang cs
uv run --with numpy python uga.py compare data/glass-a data/jine-sklo --lang cs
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

- Změřit sklo z doby před 1. světovou válkou a poválečné sklo, každé 2 hodiny, a stejně dlouho pozadí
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
