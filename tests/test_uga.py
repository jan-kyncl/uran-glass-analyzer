#!/usr/bin/env python3
"""uv run --with numpy python tests/test_uga.py - simulated spectra with a known answer."""
import pathlib, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import uga
D = uga.HERE / 'data'; rng = np.random.default_rng(1); bad = 0

def check(ok, text):
    global bad; bad += not ok; print('ok  ' if ok else 'FAIL', text)

e, bc, bt = uga.measurement(D / 'background'); w = np.gradient(e); flat = uga.smooth(bc, 31) / bt
def peak(c, a): s = uga.RES * np.sqrt(661.7 * c) / 2.355; return a * np.exp(-(e - c) ** 2 / 2 / s ** 2) / (s * 2.5066) * w
def glass(rows): return flat + 0.02 * np.exp(-e / 120) * w + sum(peak(c, a) for c, a in rows)
def runs(rows, t, n=150):
    r = glass(rows); return [uga.lines(e, rng.poisson(r * t).astype(float), t, (rng.poisson(flat * t).astype(float), t)) for _ in range(n)]

check(all(len(uga.load(p)[2]) == 1024 for p in D.glob('*.bin')), 'all data files decode to 1024 channels')
U = [(63.3, 1.5), (93, 3.7), (186, 0.6)]; RA = [(186, 0.4), (242, 0.3), (295.2, 0.6), (351.9, 1.0), (609.3, 0.6)]
truth = {'Th-234 63': 1.5, 'Th-234 93': 3.7, 'U-235 186': 1.0, 'Pb-214 352': 1.0, 'Bi-214 609': 0.6, 'K-40 1461': 0.2}
R = runs(U + RA + [(1460.8, 0.2)], 3600)
for n, v in truth.items():
    x = np.array([r[n][0] for r in R]); s = np.mean([r[n][1] for r in R])
    check(abs(x.mean() - v) < max(0.05 * v, 0.4 * s), f'{n}: {x.mean():.3f} cps, true {v}')
    check(0.75 < x.std() / s < 1.3, f'{n}: scatter / stated error = {x.std() / s:.2f}')
rad = uga.lines(e, glass(RA) * 1e5, 1e5, (flat * 1e5, 1e5))
u = np.array([uga.report(r, rad)['u235'][0] for r in R]); check(abs(u.mean() - 0.6) < 0.06, f'U-235 after radium correction {u.mean():.3f}, true 0.6')
v = lambda rr: np.mean([uga.report(r, rad)['verdict'] == 'radium' for r in rr])
check(v(R) > 0.95, 'glass with radium recognised'); f = v(runs(U, 3600)); check(f < 0.02, f'glass without radium: false alarms {f:.1%}')
g = uga.report(uga.lines(*uga.measurement(D / 'glass-a'), (bc, bt)), uga.lines(*uga.measurement(D / 'radium'), (bc, bt)))
check(g['uranium'], 'measured glass A: uranium found'); 
m = lambda n: uga.measurement(D / n); q = uga.share(m('glass-c'), m('glass-b'), (bc, bt), uga.lines(*m('radium'), (bc, bt)))
check(0.1 < q[0] < 0.4, f'U-235 share of post-war glass B against 19th-century glass C: {q[0]:.2f} ± {q[1]:.2f}')
q = uga.share(m('glass-c'), m('glass-d'), (bc, bt), uga.lines(*m('radium'), (bc, bt))); check(0.6 < q[0] < 1.4, f'U-235 share of old glass D against old glass C: {q[0]:.2f} ± {q[1]:.2f}')
print('FAILED' if bad else 'ALL OK'); sys.exit(bad > 0)
