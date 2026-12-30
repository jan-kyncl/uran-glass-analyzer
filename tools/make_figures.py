#!/usr/bin/env python3
"""uv run --with numpy --with matplotlib python tools/make_figures.py  ->  figures/*.en.png, *.cs.png"""
import pathlib, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R)); import uga
INK, SUB, GRID, GLASS, RAD, BG, SOFT = '#191919', '#666666', '#e6e6e6', '#00b894', '#f47230', '#257de0', '#f5f6f6'
plt.rcParams.update({'font.family': ['Helvetica Neue', 'Arial', 'DejaVu Sans'], 'font.size': 12, 'text.color': INK, 'axes.edgecolor': '#c4c4c4', 'axes.labelcolor': SUB,
                     'xtick.color': SUB, 'ytick.color': SUB, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': 1,
                     'axes.axisbelow': True, 'lines.linewidth': 2, 'lines.solid_capstyle': 'round', 'savefig.dpi': 170, 'legend.frameon': False})
D = R / 'data'; e, gc, gt = uga.measurement(D / 'glass-b'); _, bc, bt = uga.measurement(D / 'background'); _, rc, rt = uga.measurement(D / 'radium')
L = 0
def tr(en, cs): return (en, cs)[L]
def num(s): return s.replace('.', ',') if L else s
def head(fig, t, s, y=.97):
    fig.text(.06, y, t, size=18, weight='bold', va='top'); fig.text(.06, y - .42 / fig.get_figheight(), s, size=12, color=SUB, va='top', linespacing=1.35)
def note(fig, t): fig.text(.06, .02, t, size=9.5, color=SUB, va='bottom')
def save(fig, n): fig.savefig(R / 'figures' / f'{n}.{("en", "cs")[L]}.png', facecolor='white'); plt.close(fig)
def per(c, t, bins):                                # cps per keV in energy bins
    return np.array([c[(e >= a) & (e < b)].sum() / t / np.diff(uga_edges(a, b))[0] for a, b in zip(bins[:-1], bins[1:])])
def uga_edges(a, b): z = (e >= a) & (e < b); return np.array([0, np.gradient(e)[z].sum()])
def dec(ax, y=True):
    if L and y: ax.yaxis.set_major_formatter(lambda v, _: f'{v:g}'.replace('.', ','))

def spectrum():
    fig, ax = plt.subplots(figsize=(11, 5.8)); fig.subplots_adjust(.075, .16, .97, .77)
    b = np.concatenate([np.arange(20, 240, 6), np.arange(240, 801, 14)]); x = (b[1:] + b[:-1]) / 2
    G, B = per(gc, gt, b), per(bc, bt, b)
    ax.fill_between(x, B, G, where=G > B, color=GLASS, alpha=.12, lw=0); ax.plot(x, G, color=GLASS, label=tr('uranium glass B (post-war)', 'uranové sklo B (poválečné)')); ax.plot(x, B, color=BG, label=tr('background, no sample', 'pozadí bez vzorku'))
    top = G.max(); ax.set_ylim(0, top * 1.28); ax.set_xlim(20, 800)
    for c, n in ((63.3, 'Th-234\n63 keV'), (92.6, 'Th-234\n93 keV'), (185.7, 'U-235\n186 keV')):
        y = np.interp(c, x, G); ax.annotate(n, (c, y + top * .02), (c + (-13 if c < 70 else 13 if c < 100 else 0), max(y, top * .28) + top * .11), ha='center', size=11, arrowprops=dict(arrowstyle='-', color=SUB, lw=1))
    ax.axvspan(335, 369, color=RAD, alpha=.10, lw=0); ax.axvspan(588, 631, color=RAD, alpha=.10, lw=0)
    ax.text(352, top * .5, tr('radium would\nshow here\n352 keV', 'tady by bylo\nvidět radium\n352 keV'), ha='center', size=11); ax.text(609, top * .5, tr('and here\n609 keV', 'a tady\n609 keV'), ha='center', size=11)
    ax.set_xlabel(tr('gamma energy (keV)', 'energie záření gama (keV)')); ax.set_ylabel(tr('pulses per second per keV', 'pulzy za sekundu na keV')); ax.legend(loc='upper right'); dec(ax)
    head(fig, tr('A pocket detector does see the uranium', 'Kapesní měřič uran ve skle opravdu vidí'), tr('Uranium glass lying directly on a Radiacode RC-102', 'Uranové sklo položené přímo na měřiči Radiacode RC-102'))
    note(fig, tr(f'Measured 30 Dec 2026. Glass {gt/60:.0f} min, background {bt/60:.0f} min. Energies corrected with a Cs-137 source.', f'Měřeno 30. 12. 2026. Sklo {gt/60:.0f} min, pozadí {bt/60:.0f} min. Energie opravena podle zdroje Cs-137.')); save(fig, 'spectrum')

def fingerprint():
    fig, axs = plt.subplots(2, 1, figsize=(11, 7), sharex=True); fig.subplots_adjust(.075, .13, .97, .80, hspace=.32)
    b = np.concatenate([np.arange(20, 240, 8), np.arange(240, 721, 16)]); x = (b[1:] + b[:-1]) / 2
    for ax, c, t, col, n, ls in ((axs[0], gc, gt, GLASS, tr('Uranium glass B (post-war): mostly uranium itself', 'Uranové sklo B (poválečné): hlavně samotný uran'), ((92.6, 'Th-234'), (185.7, 'U-235'))),
                                 (axs[1], rc, rt, RAD, tr('Radium paint on an old clock: radium and its products', 'Radiová barva na starých hodinách: radium a jeho produkty'), ((186.2, 'Ra-226'), (242, 'Pb-214'), (295.2, 'Pb-214'), (351.9, 'Pb-214'), (609.3, 'Bi-214')))):
        y = per(c, t, b) - per(bc, bt, b); y = np.maximum(y, 0) / y.max() * 100; ax.fill_between(x, y, color=col, alpha=.12, lw=0); ax.plot(x, y, color=col)
        ax.set_ylim(0, 135); ax.set_yticks([0, 50, 100]); ax.set_title(n, loc='left', size=12.5, weight='bold')
        for E, m in ls: h = np.interp(E, x, y); ax.plot([E, E], [h + 3, h + 13], color=SUB, lw=1); ax.text(E, h + 15, f'{m}\n{E:.0f}', ha='center', size=10)
    axs[1].set_xlim(20, 720); axs[1].set_xlabel(tr('gamma energy (keV)', 'energie záření gama (keV)')); fig.text(.018, .47, tr('% of the highest point', '% nejvyššího bodu'), rotation=90, va='center', color=SUB)
    head(fig, tr('Two fingerprints: uranium and radium', 'Dva otisky: uran a radium'), tr('Old glass may carry both. Cleanly purified uranium shows only the upper one.', 'Staré sklo může nést oba. Dobře vyčištěný uran ukazuje jen ten horní.'))
    note(fig, tr(f'Measured 29–30 Dec 2026, background subtracted. Glass {gt/60:.0f} min, clock {rt:.0f} s, so the lower curve is noisier.', f'Měřeno 29.–30. 12. 2026, pozadí odečteno. Sklo {gt/60:.0f} min, hodiny {rt:.0f} s, proto je dolní křivka neklidnější.')); save(fig, 'fingerprint')

def compare():
    _, cc, ct = uga.measurement(D / 'glass-c'); z = (e >= 385) & (e < 1100); f = lambda c, t: c[z].sum() / t - bc[z].sum() / bt; k = f(cc, ct) / f(gc, gt)
    b = np.concatenate([np.arange(24, 240, 6), np.arange(240, 401, 14)]); x = (b[1:] + b[:-1]) / 2; B = per(bc, bt, b)
    fig, ax = plt.subplots(figsize=(11, 5.8)); fig.subplots_adjust(.075, .16, .97, .77); C, G = per(cc, ct, b) - B, (per(gc, gt, b) - B) * k
    ax.fill_between(x, G, C, where=(x > 160) & (x < 218), color=RAD, alpha=.18, lw=0)
    ax.plot(x, C, color=RAD, label=tr('glass C, 19th century', 'sklo C, 19. století')); ax.plot(x, G, color=GLASS, label=tr(f'glass B, post-war (scaled ×{k:.1f})', num(f'sklo B, poválečné (přepočteno ×{k:.1f})')))
    ax.set_xlim(24, 400); ax.set_ylim(0, C.max() * 1.12); y = np.interp(186, x, C)
    ax.annotate(tr('U-235, 186 keV:\nmuch weaker in the post-war glass', 'U-235, 186 keV:\nv poválečném skle mnohem slabší'), (186, y + .003), (200, C.max() * .5), size=12, arrowprops=dict(arrowstyle='-', color=SUB, lw=1))
    ax.legend(loc='upper right'); dec(ax); ax.set_xlabel(tr('gamma energy (keV)', 'energie záření gama (keV)')); ax.set_ylabel(tr('pulses per second per keV', 'pulzy za sekundu na keV'))
    head(fig, tr('One line tells the two glasses apart', 'Dvě skla rozliší jedna čára'), tr('Scaled to the same amount of uranium-238. The left part also differs because of glass thickness.', 'Přepočteno na stejné množství uranu 238. Levá část se liší i kvůli tloušťce skla.'))
    note(fig, tr(f'Measured 30 Dec 2026, background subtracted. Glass C {ct/60:.0f} min, glass B {gt/60:.0f} min. Ages stated by the owner.', f'Měřeno 30. 12. 2026, pozadí odečteno. Sklo C {ct/60:.0f} min, sklo B {gt/60:.0f} min. Stáří uvedl majitel.')); save(fig, 'compare')

def results():
    M = lambda n: uga.measurement(D / n); bg = (bc, bt); rad = uga.lines(e, rc, rt, bg); C = M('glass-c')
    rows = [('glass-c', RAD, tr('C  19th century', 'C  19. století')), ('glass-d', RAD, tr('D  Bohemian, about 1900', 'D  české, kolem 1900')), ('glass-b', GLASS, tr('B  post-war', 'B  poválečné'))]
    fig, (a, k) = plt.subplots(1, 2, figsize=(11, 4.9), sharey=True); fig.subplots_adjust(.215, .20, .97, .68, wspace=.12)
    for i, (n, col, lab) in enumerate(rows):
        yy = 2 - i; q = (1, 0) if n == 'glass-c' else uga.share(C, M(n), bg, rad); v = uga.lines(*M(n), bg)['K-40 1461']; v = (v[0] * 1000, v[1] * 1000)
        for ax, (m, s), t in ((a, q, tr('reference', 'vzor') if n == 'glass-c' else f'{q[0]:.2f} ± {q[1]:.2f}'), (k, v, f'{v[0] + 0:.0f} ± {v[1]:.0f}'.replace('-0 ', '0 ').replace('-', '−'))):
            ax.plot([m - s, m + s], [yy, yy], color=col, lw=3); ax.plot(m, yy, 'o', ms=11, color=col, mec='white', mew=2); ax.text(m, yy + .2, num(t), ha='center', size=11, bbox=dict(fc='white', ec='none', pad=1.5))
    for v, t in ((.28, tr('depleted 0.28', 'ochuzený 0,28')), (1, tr('natural 1', 'přírodní 1'))): a.axvline(v, color=SUB, lw=1.5, ls=(0, (4, 2.7)), zorder=1); a.text(v, 2.72, t, ha='center', size=10.5, color=SUB)
    k.axvline(0, color=SUB, lw=1.5, ls=(0, (4, 2.7)), zorder=1); a.set_xlim(0, 1.4); k.set_xlim(-10, 22); a.set_ylim(-.5, 2.65); a.set_yticks([2, 1, 0], [r[2] for r in rows], color=INK); a.tick_params(axis='y', length=0); k.tick_params(axis='y', length=0)
    a.set_xticks([0, .5, 1], [num(x) for x in ('0', '0.5', '1')]); k.set_xticks([-10, 0, 10, 20], ['−10', '0', '10', '20'])
    for ax in (a, k): ax.grid(axis='y', visible=False); ax.spines['left'].set_visible(False)
    a.set_xlabel(tr('U-235 share relative to glass C', 'podíl U-235 vůči sklu C')); k.set_xlabel(tr('potassium, 1461 keV (pulses per 1000 s)', 'draslík, 1461 keV (pulzy za 1000 s)'))
    head(fig, tr('U-235 separates old from post-war glass', 'U-235 odlišil stará skla od poválečného'), tr('Both old glasses have the U-235 of natural uranium. Potassium in the Bohemian one is only a hint.', 'Obě stará skla mají U-235 jako přírodní uran. Draslík u českého je zatím jen náznak.'))
    note(fig, tr('Measured 30 Dec 2026, error bars 1 sigma, statistical only. Ages and origin stated by the owner.', 'Měřeno 30. 12. 2026, úsečky 1 sigma, jen statistická chyba. Stáří a původ uvedl majitel.')); save(fig, 'results')

def ingrowth():
    y = 365.25; l = {k: np.log(2) / h for k, h in dict(th4=24.157 / y, th0=75584, ra=1600).items()}      # IAEA half-lives, years
    t = np.logspace(np.log10(1 / y), 6, 900); th4 = 1 - np.exp(-l['th4'] * t); th0 = -np.expm1(-l['th0'] * t)
    a, r = l['th0'], l['ra']; ra = -np.expm1(-r * t) - r / (r - a) * (np.exp(-a * t) - np.exp(-r * t)); ok = t > 3
    fig, ax = plt.subplots(figsize=(11, 5.8)); fig.subplots_adjust(.115, .16, .955, .77)
    ax.axvspan(20, 200, color='#ececec', lw=0); ax.text(63, 2.6, tr('age of the glass\n20–200 years', 'stáří skla\n20–200 let'), ha='center', va='center', size=11, color=SUB)
    ax.plot(t, th4 * 100, color=GLASS); ax.plot(t[ok], ra[ok] * 100, color=RAD); ax.set_xscale('log'); ax.set_yscale('log'); ax.set_ylim(1e-5, 400); ax.set_xlim(1 / y, 1e6)
    ax.set_xticks([1 / y, 1 / 12, 1, 10, 100, 1e3, 1e4, 1e5, 1e6], tr(['1 day', '1 month', '1 year', '10', '100', '1,000', '10,000', '100,000', '1 million'], ['1 den', '1 měsíc', '1 rok', '10', '100', '1 000', '10 000', '100 000', '1 milion'])); ax.set_yticks([1e-4, .01, 1, 100], [num(s) for s in ('0.0001', '0.01', '1', '100')]); ax.minorticks_off()
    ax.text(.5, 130, tr('Th-234 (63 and 93 keV): back within months', 'Th-234 (63 a 93 keV): do několika měsíců zpět'), size=11.5); ax.text(6e3, .12, tr('Ra-226 (352 and 609 keV):\nneeds hundreds of\nthousands of years', 'Ra-226 (352 a 609 keV):\npotřebuje statisíce let'), size=11.5, va='center')
    k = float(np.interp(100, t, ra)) * 100; ax.plot([100], [k], 'o', ms=9, color=RAD, mec='white', mew=2); ax.annotate(tr(f'after 100 years only\n{k:.3f} %', num(f'po 100 letech jen\n{k:.3f} %')), (100, k), (330, 2.2e-4), size=11, va='center', arrowprops=dict(arrowstyle='-', color=SUB, lw=1))
    ax.set_ylabel(tr('% of the uranium activity', '% aktivity uranu')); ax.set_xlabel(tr('years since the uranium was purified', 'roky od vyčištění uranu'))
    head(fig, tr('Radium in the glass is a leftover', 'Radium ve skle je pozůstatek'), tr('If we find it, it was left behind when the uranium was refined. That is the age clue.', 'Když ho najdeme, zbylo tam po výrobě uranu. A to je stopa ke stáří.'))
    note(fig, tr('Calculated from IAEA half-lives for perfectly purified uranium (U-238 with U-234).', 'Výpočet z poločasů IAEA pro dokonale vyčištěný uran (U-238 s U-234).')); save(fig, 'ingrowth')

def study():
    fig, ax = plt.subplots(figsize=(11, 5.2)); fig.subplots_adjust(.31, .19, .95, .74)
    rows = [(tr('uranium ore', 'uranová ruda'), 1.06, None, SUB), (tr('late 19th century (4 glasses)', 'konec 19. století (4 skla)'), 1.03, .05, RAD), (tr('early 20th century (4 glasses)', '1. pol. 20. století (4 skla)'), 1.02, .07, RAD), (tr('after WW2 (8 glasses)', 'po 2. sv. válce (8 skel)'), None, None, GLASS)]
    for i, (n, m, s, c) in enumerate(rows):
        yy = 3 - i
        if m: 
            if s: ax.plot([m - s, m + s], [yy, yy], color=c, lw=3)
            ax.plot(m, yy, 'o', ms=11, color=c, mec='white', mew=2); ax.text(m, yy + .24, num(f'{m:.2f}' + (f' ± {s:.2f}' if s else '')), ha='center', size=11)
        else:
            ax.plot([.32, .75], [yy, yy], color=c, lw=9, alpha=.35); ax.plot([.32, .332], [yy, yy], 'o', ms=11, color=c, mec='white', mew=2)
            ax.text(.535, yy + .24, tr('range 0.32–0.75', 'rozsah 0,32–0,75'), ha='center', size=11); ax.text(.326, yy - .42, tr('two US glasses', 'dvě americká skla'), ha='center', size=10.5, color=SUB)
    ax.set_yticks([3, 2, 1, 0], [r[0] for r in rows], color=INK); ax.tick_params(axis='y', length=0); ax.grid(axis='y', visible=False); ax.set_xlim(0, 1.2); ax.set_ylim(-.65, 3.6); ax.spines['left'].set_visible(False)
    ax.set_xticks([0, .2, .4, .6, .8, 1, 1.2], [num(f'{v:.1f}') for v in (0, .2, .4, .6, .8, 1, 1.2)]); ax.set_xlabel(tr('peak ratio U-235 (205 keV) / Pa-234m (1001 keV)', 'poměr píků U-235 (205 keV) / Pa-234m (1001 keV)'))
    head(fig, tr('After the war, depleted uranium appears', 'Po válce se objevuje ochuzený uran'), tr('Laboratory germanium detector, 14 hours per glass. Lower = less U-235.', 'Laboratorní germaniový detektor, 14 hodin na sklo. Nižší = méně U-235.'))
    note(fig, tr('Data: Suzuki, Nagayama, Oi (2005), doi.org/10.3327/taesj2002.4.1. These numbers do not transfer to a Radiacode.', 'Data: Suzuki, Nagayama, Oi (2005), doi.org/10.3327/taesj2002.4.1. Na Radiacode se tato čísla nedají převzít.')); save(fig, 'study')

def timing():
    h = np.logspace(np.log10(1 / 12), np.log10(12), 40); s0 = {k: v[1] for k, v in uga.lines(e, gc, gt, (gc * 0 + uga.smooth(bc, 31) * gt / bt, gt)).items()}
    fig, ax = plt.subplots(figsize=(11, 5.4)); fig.subplots_adjust(.085, .17, .97, .76)
    for k, c, n in (('U-235 186', GLASS, tr('186 keV (U-235)', '186 keV (U-235)')), ('Pb-214 352', RAD, tr('352 keV (radium)', '352 keV (radium)'))):
        f = lambda x: 3 * s0[k] * np.sqrt(gt / 3600 / x); ax.plot(h, f(h), color=c, label=n)
        for x in (1, 4): ax.plot(x, f(x), 'o', ms=9, color=c, mec='white', mew=2); ax.text(x, f(x) + (.025 if c == GLASS else -.016), num(f'{f(x):.2f}'), ha='center', va='bottom' if c == GLASS else 'top', size=11)
    ax.set_xscale('log'); ax.set_xticks([1 / 12, .25, .5, 1, 2, 4, 8, 12], ['5 min', '15 min', '30 min', '1 h', '2 h', '4 h', '8 h', '12 h']); ax.minorticks_off(); ax.set_ylim(0, .65); ax.legend(loc='upper right'); dec(ax)
    ax.set_ylabel(tr('weakest detectable line (cps)', 'nejslabší zjistitelná čára (cps)')); ax.set_xlabel(tr('time on the glass, and the same again for background', 'doba na skle a stejně dlouho pozadí'))
    head(fig, tr('Measuring longer helps the most', 'Nejvíc pomůže měřit déle'), tr('Four times longer halves the error. No filter or AI model replaces that.', 'Čtyřikrát delší měření zmenší chybu na polovinu. Filtr ani model AI to nenahradí.'))
    note(fig, tr('Estimate from the measured spectrum of glass B, 3-sigma limit, statistical error only.', 'Odhad z naměřeného spektra skla B, mez 3 sigma, jen statistická chyba.')); save(fig, 'timing')

def info():
    W, H = 12, 15.2; fig = plt.figure(figsize=(W, H)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
    box = lambda x, y, w, h, c=SOFT, r=.16: ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=c, ec='none'))
    tx = lambda x, y, s, z=13, **k: ax.text(x, y, s, size=z, **{'va': 'top', 'linespacing': 1.4, **k})
    ax.add_patch(plt.Rectangle((0, 12.75), W, 2.45, fc='#0b2b24', ec='none')); tx(.7, 14.7, tr('How old is this uranium glass?', 'Jak staré je tohle uranové sklo?'), 30, color='white', weight='bold')
    tx(.7, 13.85, tr('Its gamma rays carry two clues: leftover radium\nand the share of uranium-235.', 'Jeho záření gama nese dvě stopy: zbytek radia\na podíl uranu 235.'), 16, color='#c9f3e6')
    for r, a in ((.98, .10), (.80, .16), (.62, .22)): ax.add_patch(Circle((10.45, 13.95), r, fc='#4dffa6', ec='none', alpha=a))
    ax.add_patch(Polygon([(9.98, 14.5), (10.92, 14.5), (10.72, 13.75), (10.18, 13.75)], fc='#7dffbd', ec='none')); ax.add_patch(plt.Rectangle((10.41, 13.42), .08, .35, fc='#7dffbd')); ax.add_patch(FancyBboxPatch((10.13, 13.34), .64, .08, boxstyle='round,pad=0,rounding_size=.04', fc='#7dffbd', ec='none'))
    tx(.7, 12.35, tr('1  How it is measured', '1  Jak se měří'), 19, weight='bold')
    st = tr([('Background', 'Detector alone,\n2 hours'), ('Glass', 'Same spot, glass on\nthe detector, 2 hours'), ('Subtract', 'What remains comes\nfrom the glass'), ('Find lines', 'Strength and error of\neach gamma line')],
            [('Pozadí', 'Samotný měřič,\n2 hodiny'), ('Sklo', 'Stejné místo, sklo na\nměřiči, 2 hodiny'), ('Odečíst', 'Co zbude, pochází\nze skla'), ('Najít čáry', 'Síla a chyba každé\nčáry záření gama')])
    for i, (a, b) in enumerate(st):
        x = .7 + i * 2.7; box(x, 9.95, 2.5, 1.75); tx(x + .22, 11.45, a, 15, weight='bold'); tx(x + .22, 10.98, b, 11.5, color=SUB)
        if i < 3: ax.add_patch(Polygon([(x + 2.53, 10.92), (x + 2.53, 10.72), (x + 2.67, 10.82)], fc=SUB, ec='none'))
    tx(.7, 9.5, tr('2  The two clues', '2  Dvě stopy'), 19, weight='bold')
    cl = [(.7, RAD, tr('Leftover radium', 'Zbytek radia'), '352 + 609 keV', tr('Early refining left some radium in the uranium.\nIt cannot grow back within a human lifetime,\nso finding it points to old raw material.', 'Dřívější výroba nechala v uranu kousek radia.\nZa lidský život znovu nenaroste, takže když ho\nnajdeme, ukazuje na starou surovinu.')),
          (6.1, GLASS, tr('Share of U-235', 'Podíl U-235'), '186 / 93 keV', tr('Natural uranium contains 0.72 % U-235, depleted\nabout 0.2 %. Many post-war glasses used depleted\nuranium, so the 186 keV line is weaker.', 'Přírodní uran má 0,72 % U-235, ochuzený asi\n0,2 %. Mnoho poválečných skel je z ochuzeného\nuranu, proto je čára 186 keV slabší.'))]
    for x, c, a, k, b in cl: box(x, 6.75, 5.2, 2.1); ax.add_patch(plt.Rectangle((x, 6.93), .09, 1.74, fc=c)); tx(x + .32, 8.6, a, 15.5, weight='bold'); tx(x + 4.95, 8.57, k, 12.5, ha='right', color=SUB); tx(x + .32, 8.1, b, 11.8)
    tx(.7, 6.3, tr('3  Reading them together', '3  Co říkají dohromady'), 19, weight='bold')
    cx = [2.95, 7.2]; tx(cx[0] + .2, 5.75, tr('U-235 as in natural uranium', 'U-235 jako v přírodním uranu'), 12, color=SUB); tx(cx[1] + .2, 5.75, tr('clearly less U-235', 'výrazně méně U-235'), 12, color=SUB)
    ce = tr([[('Probably pre-war', 'old raw material', '#fde3d5'), ('Mixed clues', 'mixed material or a\nmeasuring error: repeat', '#ececec')], [('Undecided', 'post-war, or well-refined\nolder uranium', '#ececec'), ('Probably post-war', 'depleted uranium', '#cdf2e8')]],
            [[('Nejspíš předválečné', 'stará surovina', '#fde3d5'), ('Stopy si odporují', 'směs surovin nebo chyba\nměření: zopakovat', '#ececec')], [('Nelze rozhodnout', 'poválečné, nebo dobře\nčištěný starší uran', '#ececec'), ('Nejspíš poválečné', 'ochuzený uran', '#cdf2e8')]])
    for i, y in enumerate((4.0, 2.55)):
        tx(.7, y + .8, tr(('radium found', 'no radium'), ('radium nalezeno', 'radium chybí'))[i], 12.5, color=SUB)
        for j, (a, b, c) in enumerate(ce[i]): box(cx[j], y, 4.1, 1.33, c); tx(cx[j] + .2, y + 1.16, a, 14.5, weight='bold'); tx(cx[j] + .2, y + .72, b, 11.5, color='#444444')
    tx(.7, 2.12, tr('What it cannot do', 'Co neumí'), 14.5, weight='bold'); tx(.7, 1.72, tr('It never gives a year, only “before” or “after” the war. The rules come from a laboratory study of 27 glasses;\non a pocket detector they are still being tested. Always compare with a glass of known age.', 'Nikdy neurčí rok, jen „před“ nebo „po“ válce. Pravidla vycházejí z laboratorní studie 27 skel a na kapesním\nměřiči se teprve ověřují. Vždy porovnávejte se sklem známého stáří.'), 12)
    tx(.7, .62, tr('Sources: Suzuki et al. 2005, doi.org/10.3327/taesj2002.4.1; IAEA LiveChart', 'Zdroje: Suzuki a kol. 2005, doi.org/10.3327/taesj2002.4.1; IAEA LiveChart') + '  ·  github.com/jan-kyncl/uran-glass-analyzer', 10, color=SUB); save(fig, 'infographic')

for L in (0, 1):
    for f in (info, results, spectrum, compare, fingerprint, ingrowth, study, timing): f()
