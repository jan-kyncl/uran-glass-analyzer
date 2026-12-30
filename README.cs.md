# Uran Glass Analyzer

[English](README.md) · **Česky**

Pozná kapesní gama spektrometr, jestli uranové sklo vzniklo před válkou, nebo po ní? Projekt měří uranové sklo měřičem [Radiacode RC-102](https://radiacode.com/docs/en/devices/technical-specification) a hledá dvě stopy: zbytek radia a podíl uranu 235.

> **Stav: 30. prosince 2026.** Tři testy naslepo, tři správné odpovědi: jedno sklo poválečné a dvě stará. Tři skla jsou na důkaz pořád málo, berte metodu jako **nadějnou, ale neověřenou**.

![Infografika: jak se uranové sklo měří a co radium a U-235 říkají o jeho stáří](figures/infographic.cs.png)

## Co už vidíme

![Spektrum uranového skla a pozadí s čarami Th-234 a U-235](figures/spectrum.cs.png)

Uran je zřetelný po pár minutách. Čáry radia u tohoto skla chybějí.

![Spektra uranového skla a radiové barvy](figures/fingerprint.cs.png)

## Testy naslepo

Každý verdikt padl dřív, než majitel stáří prozradil.

| | Sklo B | Sklo C | Sklo D |
|---|---|---|---|
| Verdikt | poválečné, ochuzený uran (jistota 80–85 %) | předválečné, přírodní uran (jistota 65–70 %) | předválečné, přírodní uran (70 %), nejspíš české draselné (55–60 %) |
| Odpověď majitele | **poválečné** | **19. století** | **česká lékárenská váza, přelom 19. a 20. století**, slabě žlutozelená |
| 186 keV (U-235) | 0,21 ± 0,08 cps | 1,88 ± 0,10 cps | 0,25 ± 0,05 cps |
| 352 keV (radium) | 0,01 ± 0,04 cps | −0,01 ± 0,05 cps | −0,04 ± 0,03 cps |
| 1461 keV (draslík) | 0,000 ± 0,005 cps | −0,001 ± 0,005 cps | 0,012 ± 0,004 cps |
| Doba měření | 28 min | 32 min | 91 min |

![Podíl U-235 a draslík ve třech sklech](figures/results.cs.png)

![Spektra skla B a skla C přepočtená na stejný uran 238](figures/compare.cs.png)

- **Rozhodl U-235.** Na stejné množství uranu 238 má sklo B jen 0,23 ± 0,10 signálu U-235 proti sklu C. Ochuzený uran proti přírodnímu by dal 0,28. Sklo D má 0,96 ± 0,21, tedy jako přírodní uran.
- **Draslík je jen náznak.** Sklo D má na 1461 keV přebytek asi 3 sigma a majitel český původ potvrdil. Důkaz to není: pozadí bylo mnohem kratší než měření skla, mírně zvýšené jsou i pulzy nad 1700 keV, kam draslík nepřispívá, a draslík přidává i člověk poblíž měřiče.
- **Radium nepomohlo.** Neukazuje ho ani jedno staré sklo, takže chybějící radium neznamená poválečné sklo.
- **Omezení testu.** Jistoty jsou úsudek. U skel C a D bylo známo, že majitel předválečný kus má, takže úplně naslepo byl určen jen druh uranu a draslík. Sklo D má asi šestinu uranu proti sklu C a jeho podíl U-235 se podle volby podkladu pohybuje od 0,3 do 0,9. Ochuzený uran nezávisle ověřený není a čáry posouvá i různá tloušťka skla.

`uga.py analyze` u všech tří zatím odpovídá „nejde rozhodnout“; použijte `compare` se sklem známého stáří.

## Proč je radium stopa

![Vypočtený návrat Th-234 a Ra-226 po vyčištění uranu](figures/ingrowth.cs.png)

Při výrobě se uran od radia odděluje. Radium dorůstá tak pomalu, že po sto letech ho je zpátky jen asi 0,002 %. Zřetelné radium tedy znamená, že uran nebyl úplně vyčištěný, což bylo běžné před válkou. Trochu ho ale může mít i nové sklo ze staré suroviny.

**Chybějící radium ale mnoho neříká.** Neukazuje ho ani jedno ze zdejších starých skel. Marie Curie v [Nobelově přednášce z roku 1911](https://www.nobelprize.org/prizes/chemistry/1911/marie-curie/lecture/) popisuje, že při výrobě uranových solí z jáchymovského smolince zůstávalo radium ve zbytku. Uran s malým množstvím radia tedy existoval dávno před válkou, přinejmenším odtud. Odkud je uran v těchto sklech, známé není.

## Proč je U-235 stopa

![Poměry píků U-235 a Pa-234m podle doby výroby](figures/study.cs.png)

[Japonská studie 27 skel](https://doi.org/10.3327/taesj2002.4.1) našla v mnoha poválečných kusech ochuzený uran. Radiacode tamní čáry neoddělí, proto se tu používá 186 keV proti 93 keV a skla se porovnávají **mezi sebou**.

## Jak dlouho měřit

![Mez zjistitelnosti podle doby měření](figures/timing.cs.png)

## Vyzkoušejte

Potřebujete [uv](https://docs.astral.sh/uv/).

```sh
uv run --with numpy python uga.py analyze data/glass-b --lang cs
uv run --with numpy python uga.py compare data/glass-c data/glass-b --lang cs
uv run --with numpy python tests/test_uga.py
uv run --with numpy --with matplotlib python tools/make_figures.py
```

Pro vlastní sklo nahraďte `data/glass-b`; sklo C slouží na stejném měřiči jako vzor přírodního uranu. Postup měření: [docs/METHOD.cs.md](docs/METHOD.cs.md).

| Cesta | Obsah |
|---|---|
| `uga.py` | analyzátor (výstup anglicky i česky) |
| `data/` | skutečné odečty: sklo, pozadí, radiová reference |
| `figures/` | grafy a infografika v obou jazycích |
| `tools/` | generátor grafů a čtečka přes Bluetooth |

## Co dál

- [ ] Upevnit měřič a skla na jedno označené místo, stejné pro všechna měření
- [ ] Měřit s měděnou páskou: zapsat tloušťku a počet vrstev, stejně pro každé sklo i pro pozadí
- [ ] Pozadí měřit stejně dlouho jako sklo, u slabých skel aspoň 90 minut a bez lidí poblíž; pak znovu ověřit draslík
- [ ] Za těchto podmínek přeměřit skla B, C a D
- [ ] Změřit další skla známého stáří, hlavně poválečná z přírodního uranu a stará, ve kterých zbylo radium
- [ ] Poměrem 63/93 keV (obě čáry má Th-234) ověřit vliv tloušťky skla; měřením přes 1 mm mědi ověřit čáru 93 keV
- [ ] Meze pro rozhodování nastavit až podle více skel známého stáří
- [ ] Potom případně samostatná aplikace

## Zdroje

- S. Suzuki, A. Nagayama, N. Oi: *Measurement of Gamma-Ray Spectrum from Uranium Glass*, 2005, [doi.org/10.3327/taesj2002.4.1](https://doi.org/10.3327/taesj2002.4.1)
- Poločasy a čáry gama: [IAEA LiveChart](https://nds.iaea.org/relnsd/vcharthtml/VChartHTML.html)
- Protokol měřiče: [cdump/radiacode](https://github.com/cdump/radiacode) (MIT)

## Licence

[MIT](LICENSE), kód, data i grafy.

Hobby projekt, nesouvisí s firmou Radiacode. Neposuzuje bezpečnost a není znaleckým posudkem.
