#!/usr/bin/env python3
"""Uran Glass Analyzer - gamma lines of uranium glass from Radiacode spectra.

  uv run --with numpy python uga.py analyze data/glass-a [--lang cs] [--json]
  uv run --with numpy python uga.py compare data/glass-a data/glass-b

A measurement is a pair of readings NAME-start.bin / NAME-end.bin: the device only
accumulates its spectrum, so a sample is always the difference of two readings.
"""
import argparse, json, pathlib, struct, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
# Energy correction of ONE particular RC-102 (from the 32 and 661.7 keV lines of Cs-137).
# Another device needs its own: --fix SLOPE OFFSET (--fix 1 0 = trust the device).
FIX = (1.06295, -0.314)
RES = 0.098                         # FWHM/E at 661.7 keV, measured on the same device
LINES = {                           # name: (fit window keV, lines fitted together, background order)
    'Th-234 63':  ((48, 135), (63.3, 93.0), 2),
    'Th-234 93':  ((48, 135), (63.3, 93.0), 2),
    'U-235 186':  ((150, 440), (186.0, 242.0, 295.2, 351.9), 3),
    'Pb-214 352': ((150, 440), (186.0, 242.0, 295.2, 351.9), 3),
    'Bi-214 609': ((500, 730), (609.3,), 2),
    'K-40 1461':  ((1250, 1700), (1460.8,), 1),
}
SIGMA = 3.0                         # a line counts as detected from here


def load(path):
    """One saved reply (RD_VIRT_STRING, SPECTRUM) -> seconds, calibration, 1024 counts."""
    b = pathlib.Path(path).read_bytes()[16:]
    t, a0, a1, a2 = struct.unpack('<Ifff', b[:16])
    p, last, out = 16, 0, []
    while p + 2 <= len(b) and len(out) < 1024:
        u, = struct.unpack_from('<H', b, p); p += 2
        for _ in range(u >> 4):
            k = u & 15
            if k == 0: v = 0
            elif k == 1: v = b[p]; p += 1
            elif k == 2: v = last + struct.unpack_from('<b', b, p)[0]; p += 1
            elif k == 3: v = last + struct.unpack_from('<h', b, p)[0]; p += 2
            elif k == 4: v = last + int.from_bytes(b[p:p + 3], 'little', signed=True); p += 3
            else: v = last + struct.unpack_from('<i', b, p)[0]; p += 4
            last = v; out.append(v)
    if len(out) != 1024: raise ValueError(f'{path}: {len(out)} channels instead of 1024')
    return t, (a0, a1, a2), np.array(out, float)


def measurement(name, fix=FIX):
    """NAME-start.bin, NAME-end.bin -> (energy, counts, seconds). The overflow channel is dropped."""
    t0, _, c0 = load(f'{name}-start.bin'); t1, cal, c1 = load(f'{name}-end.bin')
    if t1 <= t0 or (c1 < c0).any(): raise ValueError(f'{name}: spectrum was reset between the two readings')
    k = np.arange(1023)
    return fix[0] * (cal[0] + cal[1] * k + cal[2] * k * k) + fix[1], (c1 - c0)[:1023], float(t1 - t0)


def lines(e, counts, t, bg=None):
    """Net rate (cps) and 1-sigma error of every line; bg = (counts, seconds) is subtracted."""
    rate, var = counts / t, smooth(counts) / t ** 2
    if bg: rate = rate - bg[0] / bg[1]; var = var + smooth(bg[0]) / bg[1] ** 2
    width, out = np.gradient(e), {}
    for name, ((lo, hi), centres, order) in LINES.items():
        z = (e > lo) & (e < hi); x = e[z]; u = 2 * (x - lo) / (hi - lo) - 1
        cols = []
        for c in centres:
            s = RES * np.sqrt(661.7 * c) / 2.355
            cols.append(np.exp(-(x - c) ** 2 / 2 / s ** 2) / (s * np.sqrt(2 * np.pi)) * width[z])
        X = np.array(cols + [u ** n for n in range(order + 1)]).T
        w = 1 / var[z]; cov = np.linalg.inv(X.T @ (X * w[:, None])); p = cov @ (X.T @ (w * rate[z]))
        i = int(np.argmin([abs(c - float(name.split()[1])) for c in centres]))
        out[name] = (float(p[i]), float(cov[i, i] ** .5))
    return out


def share(first, second, bg, radium):
    """U-235 share of the second glass relative to the first. U-238 is taken from 385-1100 keV, the continuum
    of Pa-234m: glass hardly absorbs it and it does not depend on U-235. Valid only without radium."""
    v = []
    for e, c, t in (first, second):
        z = (e >= 385) & (e < 1100); n, b = c[z].sum(), bg[0][z].sum()
        v.append(ratio(report(lines(e, c, t, bg), radium)['u235'], (n / t - b / bg[1], (n / t ** 2 + b / bg[1] ** 2) ** .5)))
    return ratio(v[1], v[0]) if all(v) else None


def smooth(c, n=9):
    """Expected counts for the weights; raw counts would bias a least-squares fit low."""
    return np.maximum(np.convolve(np.pad(c, n // 2, 'edge'), np.ones(n) / n, 'valid'), 0.3)


def ratio(a, b):
    if b[0] <= 0: return None
    r = a[0] / b[0]; return r, ((a[1] / b[0]) ** 2 + (r * b[1] / b[0]) ** 2) ** .5


def report(l, radium):
    """Lines -> radium-corrected U-235, its ratio to Th-234, and a cautious verdict."""
    k = ratio(radium['U-235 186'], radium['Pb-214 352'])          # Ra-226 also emits at 186 keV
    ra, u = l['Pb-214 352'], l['U-235 186']
    u235 = (u[0] - k[0] * ra[0], (u[1] ** 2 + (k[0] * ra[1]) ** 2 + (k[1] * ra[0]) ** 2) ** .5)
    seen = lambda v: v[0] > SIGMA * v[1]
    both = seen(ra) and seen(l['Bi-214 609'])
    return {'lines': l, 'u235': u235, 'ratio': ratio(u235, l['Th-234 93']) if seen(l['Th-234 93']) else None,
            'absorption': ratio(l['Th-234 63'], l['Th-234 93']) if seen(l['Th-234 93']) else None,
            'uranium': seen(l['Th-234 93']), 'potassium': seen(l['K-40 1461']), 'verdict': 'radium' if both else 'open'}


T = {
    'en': dict(line='line', rate='net rate (cps)', yes='detected', no='not detected', u='U-235 at 186 keV without radium',
               r='U-235 / Th-234 (186/93)', ab='Th-234 63/93 (glass absorption)', radium='Radium found: old, incompletely purified uranium is likely (usually pre-war glass).',
               open='No significant radium. That alone does not prove post-war glass: measure longer and compare with a glass of known age.',
               nou='No uranium line found.', cmp='difference of 186/93 ratios', same='not distinguishable', diff='different',
               share='U-235 share, second glass / first', hint='fully depleted / natural uranium would give about 0.28'),
    'cs': dict(line='čára', rate='čistá četnost (cps)', yes='nalezena', no='nenalezena', u='U-235 na 186 keV bez radia',
               r='U-235 / Th-234 (186/93)', ab='Th-234 63/93 (pohlcování ve skle)', radium='Radium nalezeno: nejspíš starší, neúplně čištěný uran (obvykle předválečné sklo).',
               open='Žádné průkazné radium. To samo poválečné sklo nedokazuje: měřte déle a porovnejte se sklem známého stáří.',
               nou='Čára uranu nenalezena.', cmp='rozdíl poměrů 186/93', same='nerozlišitelné', diff='rozdílné',
               share='podíl U-235, druhé sklo / první', hint='zcela ochuzený / přírodní uran by dal asi 0,28'),
}


def show(name, t, r, w):
    print(f'\n{name}  ({t:.0f} s)\n{w["line"]:<14}{w["rate"]:>22}')
    for n, v in r['lines'].items(): print(f'{n:<14}{v[0]:>12.3f} ± {v[1]:.3f}   {w["yes"] if v[0] > SIGMA * v[1] else w["no"]}')
    print(f'{w["u"]}: {r["u235"][0]:.3f} ± {r["u235"][1]:.3f} cps')
    if r['ratio']: print(f'{w["r"]}: {r["ratio"][0]:.3f} ± {r["ratio"][1]:.3f}')
    if r['absorption']: print(f'{w["ab"]}: {r["absorption"][0]:.3f} ± {r["absorption"][1]:.3f}')
    print('→ ' + (w[r['verdict']] if r['uranium'] else w['nou']))


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('command', choices=['analyze', 'compare']); a.add_argument('names', nargs='+')
    a.add_argument('--background', default=HERE / 'data/background'); a.add_argument('--radium', default=HERE / 'data/radium')
    a.add_argument('--fix', nargs=2, type=float, default=FIX, metavar=('SLOPE', 'OFFSET'))
    a.add_argument('--lang', choices=T, default='en'); a.add_argument('--json', action='store_true')
    a = a.parse_args(); w = T[a.lang]
    if a.command == 'compare' and len(set(a.names)) != 2: sys.exit('compare needs two different measurements')
    _, bc, bt = measurement(a.background, a.fix)
    fit = lambda n: (lambda e, c, t: (t, lines(e, c, t, (bc, bt))))(*measurement(n, a.fix))
    rad = fit(a.radium)[1]; res = {}
    for n in a.names: t, l = fit(n); res[n] = (t, report(l, rad))
    if a.json: print(json.dumps({n: dict(seconds=t, **r) for n, (t, r) in res.items()}, indent=1)); return
    for n, (t, r) in res.items(): show(n, t, r, w)
    if a.command == 'compare':
        x, y = [r['ratio'] for _, r in res.values()]
        if x and y:
            d, s = x[0] - y[0], (x[1] ** 2 + y[1] ** 2) ** .5
            print(f'\n{w["cmp"]}: {d:.3f} ± {s:.3f} ({abs(d) / s:.1f} σ) → {w["diff"] if abs(d) > SIGMA * s else w["same"]}')
        if all(r['verdict'] == 'open' and r['uranium'] for _, r in res.values()):
            q = share(*(measurement(n, a.fix) for n in a.names), (bc, bt), rad)
            if q: print(f'{w["share"]}: {q[0]:.2f} ± {q[1]:.2f}  ({w["hint"]})')


if __name__ == '__main__': main()
