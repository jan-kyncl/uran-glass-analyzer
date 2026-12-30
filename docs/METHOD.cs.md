# Metodika měření

[English](METHOD.md) · **Česky**

## Než začnete

1. Ostatní zářiče dejte několik metrů daleko. Hodiny a přístroje s radiovou barvou neotvírejte, barva se drolí.
2. Měřič nechte na jednom místě, vždy stejnou stranou ke sklu. Vyfoťte to.
3. Zapište: název, známé stáří a původ, hmotnost, tloušťku v měřeném místě, teplotu.

## Měření

| Krok | Doba |
|---|---|
| Pozadí bez skla | 2 h |
| Sklo známého stáří | 2 h |
| Zkoumané sklo | 2 h |
| Obě skla znovu přes stejný měděný plech 1 mm | 2 × 30 min |

Měřič spektrum jen načítá, proto je každé měření rozdílem dvou odečtů. Mezi nimi spektrum nenulujte.

```sh
uv run --with bleak python tools/read_radiacode.py data/moje-sklo start
uv run --with bleak python tools/read_radiacode.py data/moje-sklo end
```

Jiný měřič potřebuje vlastní opravu energie: `--fix SKLON POSUN`; `--fix 1 0` znamená věřit měřiči. Výchozí hodnota patří jedinému zdejšímu měřiči, který ukazuje asi o 6 % méně.

## Vyhodnocení

1. Odečte se pozadí přepočtené na čas.
2. Na hladký podklad se proloží gaussovské čáry. Čára platí za nalezenou od 3 sigma.
3. Radium: musí být nalezené obě čáry, 352 keV (Pb-214) i 609 keV (Bi-214).
4. U-235: čára 186 keV bez podílu radia, odhadnutého z 352 keV a radiové reference.
5. Porovnají se dvě skla: poměr 186/93 a síla 186 keV na jednotku spojitého pásma 385–1100 keV (Pa-234m), které tloušťka skla ovlivňuje méně. Rozdíl program hlásí až nad 3 sigma.

## Známá omezení

- Tlusté sklo pohlcuje 93 keV víc než 186 keV a posune poměr i při stejném uranu. Porovnávejte podobné tloušťky a zkontrolujte poměr 63/93 keV: obě čáry má Th-234, takže jiný poměr znamená jiné pohlcování, ne jiný uran.
- Plech tloušťku skla **neprozradí**: danou čáru zeslabí u každého skla stejným násobkem. Ověřuje se jím čára 93 keV. Za 1 mm mědi má zbýt asi 62 % čáry 93 keV a 86 % čáry 186 keV (výpočet z [tabulek NIST](https://physics.nist.gov/PhysRefData/XrayMassCoef/ElemTab/z29.html), kolmý paprsek). Když 93 keV klesne jinak, je špatně odhadnutý podklad. Hliník je na to slabý: 1 mm propustí 95 %.
- Podklad pod čárou 93 keV je zakřivený; uvedená chyba je jen statistická.
- Radiová reference trvá jen 54 sekund a zhoršuje chybu U-235. Je potřeba ji změřit déle.
- Draslík 40 (1461 keV) může naznačit draselné sklo, typické pro Čechy, ale jen orientačně.
- Výsledkem nikdy není rok.
