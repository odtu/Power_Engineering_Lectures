"""EE462/01 and 02: introduction, mechanical systems"""
from kit import *
from matplotlib.patches import Ellipse

def area(w, h): return canvas(w, h, (0, w), (0, h))
def tx(ax, x, y, s, **k): ax.text(x, y, s, **{**dict(ha='center', va='center'), **k})
def boxes(ax, x, y, w, h, s, **k): box(ax, x - w / 2, y - h / 2, w, h, s, **{**dict(fontsize=19), **k})
def pie(ax, data, r=2.2, start=90, c=(0, 0), size=18, far=1.13):
    a = start
    for name, v, col, *off in data:
        b = a - 3.6 * v; m = np.radians((a + b) / 2); ax.add_patch(matplotlib.patches.Wedge(c, r, b, a, fc=col, ec='white', lw=2.5)); x, y = np.cos(m), np.sin(m)
        ax.text(c[0] + far * r * x + (off[0] if off else 0), c[1] + far * r * y + (off[1] if len(off) > 1 else 0), name, ha='left' if x > .12 else 'right' if x < -.12 else 'center', va='center', fontsize=size, linespacing=1.05); a = b

@fig('EE462/turkey_consumption')
def consumption():
    f, ax = plt.subplots(figsize=(11.5, 6.8)); ax.spines[['top', 'right', 'left']].set_visible(False); ax.grid(axis='y', color=SOFT, lw=1.2); ax.set_axisbelow(True); ax.tick_params(length=0)
    yrs = ['2020', '2025', '2030', '2035']; tot = [306.1, 380.2, 455.3, 510.5]
    S = [('Sanayi (industry)', [120.0, 156.2, 181.1, 208.0], '#1f4e9c', 'w'), ('Mesken (residential)', [60.7, 69.2, 83.1, 85.6], '#e08a2e', 'w'), ('Hizmetler (services)', [80.6, 98.4, 114.5, 111.5], '#8a8f98', 'w'), ('Ulaştırma (transport)', [None, None, None, 24.5], '#f2cf5b', INK),
         ('Santral iç tüketim (power plants)', [14.0, 18.4, 20.4, 19.7], '#7fa3dc', INK), ('Diğer (other)', [29.4, 35.9, 40.0, 40.9], '#6aa56d', 'w'), ('Temiz yakıt üretimi (clean fuels)', [0, 0, 7.6, 20.3], '#7b3fa0', 'w')]
    tr = [tot[k] - sum(v[k] or 0 for _, v, _, _ in S) for k in range(3)] + [24.5]; S[3] = (S[3][0], tr, *S[3][2:]); b = np.zeros(4)      # transport 2020 to 2030 has no label in the source: total minus the rest
    for n, v, c, tc in S:
        ax.bar(yrs, v, .62, bottom=b, color=c, label=n, ec='white', lw=.8)
        for k in range(4):
            if 7 < v[k] < 8: ax.text(k + .34, b[k] + v[k] / 2, f'{v[k]:.1f}', ha='left', va='center', color=c, fontsize=16)
            elif v[k] > 8 and not (n.startswith('Ula') and k < 3): ax.text(k, b[k] + v[k] / 2, f'{v[k]:.1f}', ha='center', va='center', color=tc, fontsize=16 if v[k] > 12 else 13)
        b += v
    for k in range(4): ax.text(k, tot[k] + 8, f'{tot[k]:.1f}', ha='center', va='bottom', fontsize=19, fontweight='bold')
    ax.set_ylabel('TWh'); ax.set_ylim(0, 570); ax.set_xlim(-.45, 3.45); h, l = ax.get_legend_handles_labels(); ax.legend(h[::-1], l[::-1], loc='center left', bbox_to_anchor=(1.0, .5), frameon=False, fontsize=16, labelspacing=.7); return f

@fig('EE462/turkey_consumption2')
def end_use():
    f, ax = canvas(10.5, 6.2, (-5.2, 5.3), (-3.1, 3.1)); g = lambda k: ['#9fb3cf', '#b9c6d8', '#cdd5df', '#dfe3e8', '#c3c7cc'][k]
    pie(ax, [('Asenkron motorlar\n(induction motors) 36%', 36, RED), ('Diğer 3%\n(other)', 3, g(4), .1, -.05), ('Elektronik aletler\n(electronics) 8%', 8, g(3), 0, -.15), ('Isıtma\n(heating) 15%', 15, g(1), 0, -.1), ('Ev gereçleri\n(home appliances)\n15%', 15, g(2)), ('Aydınlatma\n(lighting) 19%', 19, g(0)), ('Diğer elektrik motorları\n(other electric motors) 4%', 4, ORANGE, 0, .12)], r=2.35)
    return f

@fig('EE462/A05_motor_share')
def motor_share():
    f, ax = canvas(10.5, 5.9, (-5.2, 5.3), (-3.7, 2.65)); pie(ax, [('Light 19%', 19, '#f2cf5b'), ('Electronics 10%', 10, '#9fb3cf'), ('Electrolysis 3%', 3, '#b9c6d8'), ('Heat 19%', 19, '#e9a56a'), ('Standby 3%', 3, '#c9c9c9', -.15, -.05), ('Motors 46%', 46, RED)], r=2.2, size=21)
    ax.text(0, -3.35, 'World electricity demand by end use, 2006. Source: A+B International, 2009, in: IEA,\nEnergy-Efficiency Policy Opportunities for Electric Motor-Driven Systems, 2011', ha='center', va='center', fontsize=13, color=GREY); return f

@fig('EE462/electric_drives')
def drives1():
    f, ax = area(12.6, 5.3); y = 2.5; X = [(1.1, 1.9, 'Controller', '1'), (4.55, 1.9, 'Converter', '2'), (7.9, 1.9, 'Electrical\nmotor', '3'), (11.3, 2.2, 'Mechanical\nsystem (load)', '4')]
    for x, w, s, n in X: boxes(ax, x, y, w, 1.15, s); tx(ax, x - w / 2 + .15, y - .92, n, color=RED, fontsize=26, fontweight='bold')
    for a, b in ((2.05, 3.6), (5.5, 6.95), (8.85, 10.2)): wire(ax, (a, y), (b, y), head=True)
    wire(ax, (11.3, 3.08), (11.3, 4.75), (.65, 4.75), (.65, 3.08), color=GREY, head=True); wire(ax, (7.9, 3.08), (7.9, 3.95), (1.55, 3.95), (1.55, 3.08), color=GREY, head=True)
    tx(ax, 6, 4.98, 'Position or speed feedback', va='bottom', fontsize=19); tx(ax, 4.75, 4.08, 'Current or voltage feedback', va='bottom', fontsize=19); wire(ax, (4.55, .75), (4.55, 1.92), head=True)
    tx(ax, 4.55, .38, 'Main power supply (utility)', fontsize=19); tx(ax, 2.4, .38, '5', color=RED, fontsize=26, fontweight='bold'); return f

@fig('EE462/electric_drive2')
def drives2():
    f, ax = area(12.6, 6.6); y = 4.9; P = dict(color=RED, lw=2.8); ax.add_patch(Rectangle((2.1, 1.35), 7.9, 4.55, fill=False, ec=INK, lw=2.2, ls=(0, (6, 4)))); tx(ax, 6.05, 6.2, 'Electric drive', fontsize=22, fontweight='bold')
    ax.add_patch(Circle((1.0, y), .42, fc='white', ec=INK, lw=2.2)); t = np.linspace(-1, 1, 60); ax.plot(1 + .26 * t, y + .16 * np.sin(np.pi * t), color=INK, lw=2); tx(ax, 1.0, 4.0, 'Electric source\n(utility)', fontsize=17)
    boxes(ax, 4.7, y, 1.6, 1.05, 'Power\nconverter'); boxes(ax, 7.75, y, 1.5, 1.05, 'Electric\nmotor'); boxes(ax, 11.6, y, 1.6, 1.05, 'Load'); boxes(ax, 4.7, 2.65, 1.6, 1.0, 'Controller')
    for a, b in ((1.42, 3.9), (5.5, 7.0), (8.5, 10.8)): wire(ax, (a, y), (b, y), head=True, **P)
    for x, y1, s in ((3.3, 2.65, 1), (6.25, 2.85, -1), (9.1, 2.35, -1)):
        ax.plot(x, y, 'o', color=INK, ms=7, zorder=5); wire(ax, (x, y), (x, y1), (3.9 if s > 0 else 5.5, y1), head=True)
    wire(ax, (4.7, 3.15), (4.7, 4.37), head=True); wire(ax, (4.7, .75), (4.7, 2.15), head=True); tx(ax, 4.7, .38, 'Reference input (speed or position)', fontsize=17)
    w = dict(fontsize=15.5, linespacing=1.0, bbox=dict(fc='white', ec='none', pad=1)); tx(ax, 2.72, 3.6, 'voltage\nor\ncurrent\nfeedback', **w); tx(ax, 4.78, 3.76, 'switching\nsignals', ha='left', **w); tx(ax, 6.85, 3.72, 'voltage\nor\ncurrent\nfeedback', **w); tx(ax, 8.5, 3.6, 'speed\nor\nposition\nfeedback', **w)
    for q, c, s in ((.95, RED, 'Power lines'), (.45, INK, 'Signal lines')): ax.plot([8.9, 9.8], [q, q], color=c, lw=3); tx(ax, 10.0, q, s, ha='left', color=c, fontsize=18)
    return f

@fig('EE462/multi_disciplinary')
def multi():
    f, ax = area(10.2, 6.9); c = (5.1, 3.45); boxes(ax, *c, 2.7, 1.8, 'Electric\ndrives', fontsize=26, color=RED)
    for x, y, s in ((5.1, 6.35, 'Electromechanical\ntheory'), (8.75, 4.95, 'Power\nelectronics'), (8.75, 2.35, 'Control\ntheory'), (7.2, .55, 'Real-time\nDSP control'), (2.95, .55, 'Mechanical\nsystem modelling'), (1.45, 2.35, 'Sensors'), (1.45, 4.95, 'Power\nsystem')):
        w, h = 2.75, 1.0; d = np.array(c) - (x, y); out = min((w / 2) / max(abs(d[0]), 1e-9), (h / 2) / max(abs(d[1]), 1e-9)); inn = min(1.35 / max(abs(d[0]), 1e-9), .9 / max(abs(d[1]), 1e-9)); p = np.array([x, y])
        boxes(ax, x, y, w, h, s, fill=SOFT, fontsize=18); wire(ax, p + d * out, p + d * (1 - inn), head=True)
    return f

def table(ax, x, y, rows, rh, size=17, head=1, align=None, fc='#e9edf5'):
    """x = column edges, y = top; rows of texts; the first `head` rows are headings"""
    for k, r in enumerate(rows):
        h = rh[k] if hasattr(rh, '__len__') else rh
        if k < head: ax.add_patch(Rectangle((x[0], y - h), x[-1] - x[0], h, fc=fc, ec='none'))
        for j, s in enumerate(r):
            left = align and align[j] == 'l'; ax.text(x[j] + .15 if left else (x[j] + x[j + 1]) / 2, y - h / 2, s, ha='left' if left else 'center', va='center', fontsize=size, fontweight='bold' if k < head or (j == 0 and left) else 'normal', linespacing=1.1)
        y -= h; ax.plot([x[0], x[-1]], [y, y], color=INK if k == head - 1 else LIGHT, lw=1.8 if k == head - 1 else 1.1)
    return y

@fig('EE462/magnetic_loading')
def magnetic_loading():
    f, ax = area(11, 4.35); ax.plot([0, 11], [4.3, 4.3], color=INK, lw=1.8)
    y = table(ax, [0, 2.6, 7, 11], 4.3, [('Position', 'Typical flux density range\n(Ref. [3] Say)', 'Maximum flux density\n(Ref. [2] Lipo)'), ('Air gap $B_g$', '0.65 \u2013 0.82 T (average)', ''), ('Stator yoke', '1.1 \u2013 1.45 T (peak)', '1.7 T'), ('Stator teeth', '1.4 \u2013 1.7 T', '2.1 T'), ('Rotor yoke', '1.2 T', '1.7 T'), ('Rotor teeth', '1.5 \u2013 1.8 T', '2.2 T')], [1.0] + [.65] * 5, 19, align='lcc')
    ax.plot([0, 11], [y, y], color=INK, lw=1.8); return f

def machine_head(ax, X, y, first, size=16):
    """heading of the two machine tables: X = 7 column centres (first: name of the induction machine column)"""
    ax.add_patch(Rectangle((0, y - 2.1), 13, 2.1, fc='#e9edf5', ec='none')); ax.plot([0, 13], [y, y], [0, 13], [y - 2.1] * 2, color=INK, lw=1.8); k = dict(ha='center', va='center', fontsize=size, linespacing=1.05, fontweight='bold')
    ax.text(X[1], y - 1.05, first, **k); ax.text(X[2], y - 1.05, 'Salient-pole\nsynchronous\nmachines\nor PMSMs', **k); ax.text((X[3] + X[5]) / 2, y - .32, 'Nonsalient-pole synchronous machines', **k); ax.plot([X[3] - .75, X[5] + .85], [y - .62] * 2, color=INK, lw=1.2)
    ax.text((X[3] + X[4]) / 2, y - .95, 'Indirect cooling', **k); ax.plot([X[3] - .7, X[4] + .75], [y - 1.25] * 2, color=INK, lw=1.2); ax.text(X[3], y - 1.62, 'Air', **k); ax.text(X[4], y - 1.62, 'Hydrogen', **k); ax.text(X[5], y - 1.45, 'Direct water\ncooling', **k); ax.text(X[6], y - 1.05, 'DC\nmachines', **k)
COLS = (.1, 2.95, 4.85, 6.75, 8.4, 10.2, 12.05)
def cells(ax, y, name, vals, size=17, dy=0):
    if name: ax.text(COLS[0], y, name, ha='left', va='center', fontsize=size)
    for x, v in zip(COLS[1:], vals):
        if v: ax.text(x, y + dy, v, ha='center', va='center', fontsize=size, linespacing=1.05)

@fig('EE462/A05_electric_loading')
def electric_loading():
    f, ax = area(13, 6.6); machine_head(ax, COLS, 6.55, 'Asynchronous\nmachines'); g = dict(size=14)
    cells(ax, 4.1, '$A$ (kA/m)', ('30\u201365', '35\u201365', '30\u201380', '90\u2013110', '150\u2013200', '25\u201365')); ax.plot([0, 13], [3.78] * 2, color=LIGHT, lw=1.2)
    for y, a, b in ((3.1, ('Stator winding', 'Armature winding', '', 'Armature winding', '', 'Armature winding'), ('3\u20138', '4\u20136.5', '3\u20135', '4\u20136', '7\u201310', '4\u20139')),
                    (1.95, ('Copper rotor winding', 'Field winding,\nmulti-layer', '', '', '', 'Pole winding'), ('3\u20138', '2\u20133.5', '', '', '', '2\u20135.5')),
                    (.75, ('Aluminium\nrotor winding', 'Field winding,\nsingle-layer', '', 'Field winding', '', 'Compensating\nwinding'), ('3\u20136.5', '2\u20134', '3\u20135', '3\u20135', '6\u201312', '3\u20134'))):
        for x, s in zip(COLS[1:], a): ax.text(x, y + .3, s, ha='center', va='center', fontsize=13.5, color='#555', linespacing=1)
        cells(ax, y - .18, '$J$ (A/mm$^2$)', b); ax.plot([0, 13], [y - .5] * 2, color=INK if y < 1 else LIGHT, lw=1.8 if y < 1 else 1.2)
    ax.text(0.1, .03, 'With direct water cooling, field windings reach 13\u201318 A/mm$^2$. Copper windings are generally assumed.', fontsize=14, color='#555', va='center'); return f

@fig('EE462/A05_tangential_stress')
def tangential():
    f, ax = area(13, 6.35); machine_head(ax, COLS, 6.3, 'Totally\nenclosed\nasynchronous\nmachines')
    cells(ax, 3.85, '$A$ (kA/m, rms)', ('30\u201365', '35\u201365', '30\u201380', '90\u2013110', '150\u2013200', '25\u201365')); cells(ax, 3.2, r'Air gap $\hat{B}_{\delta 1}$ (T)', ('0.7\u20130.9', '0.85\u20131.05', '0.8\u20131.05', '0.8\u20131.05', '0.8\u20131.05', '0.6\u20131.1')); ax.plot([0, 13], [2.85] * 2, color=LIGHT, lw=1.2)
    ax.text(.1, 2.5, r'Tangential stress $\sigma_{Ftan}$ (Pa)', va='center', fontsize=17)
    for y, n, v in ((1.95, 'minimum', '12 000|21 000|17 000|51 000|85 000|12 000'), (1.45, 'average', '21 500|33 500|36 000|65 500|114 500|29 000'), (.95, 'maximum', '33 000|48 000|59 500|81 500|148 500|47 500')): cells(ax, y, '   ' + n, v.split('|'))
    cells(ax, .35, '   for', (r'$\cos\varphi=0.8$',) + (r'$\cos\varphi=1$',) * 4 + (r'$\alpha_{DC}=2/3$',), size=16); ax.plot([0, 13], [.05] * 2, color=INK, lw=1.8); return f

# ---------- mechanical systems ----------
def cyl(ax, x0, x1, y, r, fc=STEEL, end=STEEL_TOP, z=2, q=.35):
    """horizontal cylinder with its left end face visible"""
    ax.add_patch(Ellipse((x1, y), 2 * r * q, 2 * r, fc=fc, ec=INK, lw=1.8, zorder=z)); ax.add_patch(Rectangle((x0, y - r), x1 - x0, 2 * r, fc=fc, ec='none', zorder=z + .1)); ax.plot([x0, x1], [y + r] * 2, [x0, x1], [y - r] * 2, color=INK, lw=1.8, zorder=z + .2); ax.add_patch(Ellipse((x0, y), 2 * r * q, 2 * r, fc=end, ec=INK, lw=1.8, zorder=z + .3))
def turn(ax, x, y, r, up=True, color=RED, q=.35, z=6, span=52):
    """arrow around a horizontal cylinder of radius r, on its visible side"""
    t = np.radians(np.linspace(-span, span, 40) if up else np.linspace(span, -span, 40)); X, Y = x + q * r * np.cos(t), y + r * np.sin(t); ax.plot(X[:-6], Y[:-6], color=color, lw=2.6, zorder=z); ax.annotate('', (X[-1], Y[-1]), (X[-9], Y[-9]), arrowprops=dict(arrowstyle='-|>', color=color, lw=2.6, mutation_scale=19, shrinkA=0, shrinkB=0), zorder=z)
@fig('EE462/load_inertia')
def load_inertia():
    f, ax = area(13, 4.1); y = 2.25; k = dict(zorder=9, fontsize=22); cyl(ax, 8.4, 12.5, y, 1.2, z=1.5); cyl(ax, 5.3, 8.4, y, .32, z=3); ax.add_patch(Ellipse((8.4, y), .22, .64, fc=STEEL_SIDE, ec=INK, lw=1.4, zorder=3.4)); cyl(ax, 1.2, 5.3, y, 1.2, z=4); cyl(ax, .2, 1.2, y, .32, z=5)
    tx(ax, 2.9, y, 'Motor', **k); tx(ax, 11.2, y, 'Load', **k); turn(ax, 4.6, y, 1.2); tx(ax, 4.45, y, '$T_{em}$', color=RED, **k); turn(ax, 9.0, y, 1.2, up=False, z=8); tx(ax, 9.9, y + .05, '$T_L$', color=RED, **k)
    for x, s, dy, c in ((5.95, r'$\omega_m$', 1.02, BLUE), (6.7, '$T_{shaft}$', -1.0, RED), (7.45, r'$\omega_L$', 1.02, BLUE)): turn(ax, x, y, .62, color=c, span=62); tx(ax, x + .1, y + dy, s, color=c, **k)
    tx(ax, 3.2, .62, '$J_m$', **k); tx(ax, 10.6, .62, '$J_L$', **k); return f

@fig('EE462/load_inertia_equivalent')
def shaft_circuit():
    d = circuit(fontsize=23); h = 4.4; L = lambda *p: [d.add(elm.Line().at(a).to(b)) for a, b in zip(p[:-1], p[1:])]
    d += source_i((0, 0), (0, h), '$T_{em}$', loc='top', color=RED); L((0, h), (5.6, h)); d += elm.Inductor(loops=4).endpoints((5.6, h), (8.8, h)).scale(1.5).label(r'$\dfrac{1}{K}$', ofst=.25); L((8.8, h), (17.2, h)); L((0, 0), (17.2, 0))
    d += elm.Capacitor().endpoints((2.6, h), (2.6, 0)).scale(1.5).label('$J_m$', loc='bottom', ofst=.25); d += elm.Capacitor().endpoints((9.8, h), (9.8, 0)).scale(1.5).label(r'$J_\ell$', loc='bottom', ofst=.25); d += elm.Resistor().endpoints((13.2, h), (13.2, 0)).label(r'$\dfrac{1}{B}$', loc='bottom', ofst=.25)
    d += source_i((17.2, h), (17.2, 0), r'$T_\ell$', loc='bottom', color=RED); [d.add(elm.Dot().at(q)) for q in ((2.6, h), (9.8, h), (13.2, h), (2.6, 0), (9.8, 0), (13.2, 0))]; d += elm.Ground().at((7.2, 0)).theta(0)
    d += elm.Arrow().at((3.8, h + .45)).to((5.3, h + .45)).color(RED).label('$T_{sh}$', color=RED); d += elm.Label().at((2.6, h + .65)).label(r'$\omega_m$', color=BLUE, halign='center', valign='center'); d += elm.Label().at((9.8, h + .65)).label(r'$\omega_\ell$', color=BLUE, halign='center', valign='center'); return d

def cross_axes(ax, x, y, xl, yl, xo=(0, -8), yo=(-10, 0)):
    a = dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=17, shrinkA=0, shrinkB=0); ax.annotate('', (x[1], 0), (x[0], 0), arrowprops=a); ax.annotate('', (0, y[1]), (0, y[0]), arrowprops=a); ax.set_xlim(x[0], x[1] * 1.02); ax.set_ylim(y[0], y[1] * 1.02)
    ax.annotate(xl, (x[1], 0), xo, textcoords='offset points', ha='right', va='top'); ax.annotate(yl, (0, y[1]), yo, textcoords='offset points', ha='right', va='top')
def bare(w, h): f, ax = plt.subplots(figsize=(w, h)); ax.axis('off'); return f, ax
@fig('EE462/friction')
def friction():
    f, ax = bare(8.6, 7.8); w = np.linspace(1e-6, 3, 500); B, Tc, Ts = 1, .42, .95; T = B * w + Tc + Ts * np.exp(-(w / .38) ** 1.4); cross_axes(ax, (-3.3, 3.6), (-3.6, 3.9), r'$\omega$', '$T_F$')
    for s in (1, -1): ax.plot(s * w, s * T, color=RED, lw=3)
    ax.plot([-3, 3], [-3, 3], color=BLUE, lw=2.2, ls=(0, (6, 4))); T0 = Tc + Ts; b = dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=13, shrinkA=0, shrinkB=0)
    for s in (1, -1): ax.annotate('', (-s * .22, s * T0), (-s * .22, 0), arrowprops=b); ax.plot([0, -s * .3], [s * T0] * 2, color=INK, lw=1.1); ax.text(-s * .38, s * T0 / 2, 'stiction', ha='right' if s > 0 else 'left', va='center', fontsize=20); x = s * 2.35; ax.annotate('', (x, x + s * Tc), (x, x + s * (Tc + .75)), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.annotate('', (x, x), (x, x - s * .5), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=15, shrinkA=0, shrinkB=0)); 
    ax.text(2.2, 3.62, 'Coulomb friction', ha='center', va='bottom', fontsize=20); ax.text(-2.1, -3.6, 'Coulomb friction', ha='center', va='top', fontsize=20); ax.annotate('$T_B=B\\omega$\nviscous friction', (1.05, 1.05), (1.75, .75), color=BLUE, fontsize=20, va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1))
    ax.text(2.0, -2.75, '$T_F=T_S+T_C+T_B$', ha='center', va='center', fontsize=24, bbox=dict(fc='white', ec=RED, lw=1.8, pad=8)); return f
def friction_axes(kind):
    f, ax = bare(8.4, 5.2); x = np.linspace(1e-6, 1, 50); y = {'c': 0 * x + .62, 'v': .8 * x, 'cv': .42 + .42 * x}[kind]; ax.plot(np.r_[-x[::-1], x], np.r_[-y[::-1], y], color=RED, lw=3.4); cross_axes(ax, (-1.2, 1.35), (-1.1, 1.15), 'Sliding velocity', 'Friction force', yo=(-12, 0)); return f
@fig('EE462/A05_coulomb')
def coulomb(): return friction_axes('c')
@fig('EE462/A05_viscous')
def viscous(): return friction_axes('v')
@fig('EE462/A05_coulomb_viscous')
def coulomb_viscous(): return friction_axes('cv')

@fig('EE462/crane')
def crane():
    f, ax = canvas(9.4, 8.4, (-5.2, 5.2), (-4.65, 4.65)); a = dict(arrowstyle='-|>', color=INK, lw=2.2, mutation_scale=20, shrinkA=0, shrinkB=0); ax.annotate('', (3.0, 0), (-4.4, 0), arrowprops=a); ax.annotate('', (0, 4.2), (0, -4.3), arrowprops=a); tx(ax, 3.1, 0, 'Torque, $T$ (+)', ha='left', fontsize=20); tx(ax, 0, 4.42, r'Speed, $\omega$ (+)', fontsize=20)
    def arcarrow(c, r, ccw, col, s):
        t = np.radians(np.linspace(25, 115, 40) if ccw else np.linspace(115, 25, 40)); X, Y = c[0] + r * np.cos(t), c[1] + r * np.sin(t); ax.plot(X[:-4], Y[:-4], color=col, lw=2.4); ax.annotate('', (X[-1], Y[-1]), (X[-7], Y[-7]), arrowprops=dict(arrowstyle='-|>', color=col, lw=2.4, mutation_scale=17, shrinkA=0, shrinkB=0))
        q = np.radians(134 if ccw else 6); tx(ax, c[0] + (r + .08) * np.cos(q), c[1] + (r + .08) * np.sin(q), s, color=col, fontsize=22)
    for (x, y), n, name, tq, sp in (((1.3, 2.15), 1, 'Hoisting\n(motoring)', 1, 1), ((-3.3, 2.15), 2, 'Braking', 0, 1), ((-3.3, -1.75), 3, 'Power\nlowering\n(motoring)', 0, 0), ((1.3, -1.75), 4, 'Braking\n(overhauling)', 1, 0)):
        ax.add_patch(Circle((x, y), .5, fc=STEEL, ec=INK, lw=2.2)); ax.plot(x, y, 'o', color=INK, ms=5); ax.plot([x + .5] * 2, [y, y - 1.15], color=INK, lw=2); ax.add_patch(Rectangle((x + .1, y - 1.7), .8, .55, fc=SOFT, ec=INK, lw=2)); arcarrow((x, y), .72, sp, BLUE, r'$\omega$'); arcarrow((x, y), 1.12, tq, RED, '$T$')
        d = x + 1.2; ax.annotate('', (d, y - 1.05 if sp else y - 1.8), (d, y - 1.8 if sp else y - 1.05), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=2, mutation_scale=16, shrinkA=0, shrinkB=0)); tx(ax, x + 1.55, y - .3, name, ha='left', fontsize=19)
        tx(ax, (2.6, -2.6, -2.6, 2.6)[n - 1], (3.8, 3.8, -4.15, -4.15)[n - 1], 'Quadrant %d' % n, color=RED, fontsize=21, fontweight='bold')
    return f

# ---------- small axonometric drawings ----------
AZ, EL = np.radians(-58), np.radians(24); N = np.array([np.cos(EL) * np.cos(AZ), np.cos(EL) * np.sin(AZ), np.sin(EL)]); E1 = np.array([-np.sin(AZ), np.cos(AZ), 0]); E2 = np.cross(N, E1)
def pr(p, o): p = np.atleast_2d(p); return np.c_[p @ E1, p @ E2] + o
def ring(c, ax3, r, t=np.linspace(0, 2 * np.pi, 120)):
    ax3 = np.array(ax3, float); u = np.cross(ax3, [0, 0, 1] if abs(ax3[2]) < .9 else [1, 0, 0]); u /= np.linalg.norm(u); v = np.cross(ax3, u); return np.array(c) + r * (np.outer(np.cos(t), u) + np.outer(np.sin(t), v))
def hull(p):
    from scipy.spatial import ConvexHull
    return p[ConvexHull(p).vertices]
def body(ax, pts, fc, z): ax.add_patch(Polygon(hull(pts), fc=fc, ec=INK, lw=1.7, zorder=z, joinstyle='round'))
def rod(ax, o, a, b, r, inner=0, fc=STEEL, z=3):
    a, b = np.array(a, float), np.array(b, float); n = (b - a) / np.linalg.norm(b - a); 
    if n @ N < 0: a, b, n = b, a, -n                      # b is the end that faces the viewer
    body(ax, np.r_[pr(ring(a, n, r), o), pr(ring(b, n, r), o)], fc, z); ax.add_patch(Polygon(pr(ring(b, n, r), o), fc=STEEL_TOP, ec=INK, lw=1.7, zorder=z + .1))
    if inner:
        q = pr(ring(b, n, inner), o); p = Polygon(q, fc=STEEL_SIDE, ec=INK, lw=1.5, zorder=z + .2); ax.add_patch(p); far = Polygon(pr(ring(a, n, inner), o), fc='white', ec=INK, lw=1.2, zorder=z + .3); ax.add_patch(far); far.set_clip_path(p)
def spin(ax, o, c, n, r, z=5):
    """rotation arrow around the axis n at c"""
    q = pr(ring(c, n, r, np.radians(np.linspace(20, 310, 90))), o); ax.plot(q[:-5, 0], q[:-5, 1], color=RED, lw=2.2, zorder=z); ax.annotate('', q[-1], q[-9], arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.2, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=z)
def axis3(ax, o, a, b, z=1): q = pr([a, b], o); ax.plot(q[:, 0], q[:, 1], color=GREY, lw=1.5, ls=(0, (7, 3, 1, 3)), zorder=z)
def mark(ax, o, a, b, s, off, z=7): q = pr([a, b], o); ax.annotate('', q[1], q[0], arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=z); m = q.mean(0); tx(ax, m[0] + off[0], m[1] + off[1], s, fontsize=17, zorder=z)
@fig('EE462/A05_inertia_shapes')
def inertia_shapes():
    f, ax = canvas(13.4, 8.3, (0, 13.4), (-.3, 8.3)); X = (1.75, 5.0, 8.25, 11.65); Y = (6.7, 2.45); y = np.array([0, 1, 0]); u = np.array([1, 0, 0.]); zz = np.array([0, 0, 1.])
    def cap(k, j, s, eq): tx(ax, X[k], Y[j] - 1.42, s, fontsize=17, va='top', linespacing=1); tx(ax, X[k], Y[j] - 2.38, eq, fontsize=22, va='center', color=BLUE)
    for j, name, eq in ((0, 'Thin rod\nabout its centre', r'$J=\frac{1}{12}ML^2$'), (1, 'Thin rod\nabout its end', r'$J=\frac{1}{3}ML^2$')):       # rods along y
        o = (X[0], Y[j] - .1); a, b = -1.25 * y, 1.25 * y; c = 0 * y if j == 0 else b; axis3(ax, o, c - .75 * zz, c + 1.15 * zz); rod(ax, o, a, b, .1); spin(ax, o, c + .8 * zz, zz, .3); mark(ax, o, a - .42 * zz, b - .42 * zz, '$L$', (.12, -.2)); cap(0, j, name, eq)
    for j, name, eq, inn in ((0, 'Thin ring or\nhollow cylinder', r'$J=MR^2$', .74), (1, 'Disk or\nsolid cylinder', r'$J=\frac{1}{2}MR^2$', 0)):
        o = (X[1], Y[j]); h = .45 if j == 0 else .75; axis3(ax, o, -1.9 * y, 1.7 * y); rod(ax, o, -h * y, h * y, .88, inn); q = pr([-h * y, -h * y], o)[0]; axis3(ax, o, -1.9 * y, -h * y, z=4); spin(ax, o, -1.5 * y, y, .28); e = ring(-h * y, y, .88, np.radians([60])); mark(ax, o, -h * y, e[0], '$R$', (.2, .08)); cap(1, j, name, eq)
    for j, name, eq in ((0, 'Solid sphere\nabout a diameter', r'$J=\frac{2}{5}MR^2$'), (1, 'Hollow spherical shell\nabout a diameter', r'$J=\frac{2}{3}MR^2$')):
        c = np.array([X[2], Y[j] - .1]); r = .85; ax.plot([c[0]] * 2, [c[1] - 1.15, c[1] + 1.45], color=GREY, lw=1.5, ls=(0, (7, 3, 1, 3)), zorder=1); spin(ax, c, 1.12 / np.cos(EL) * zz, zz, .3)
        for k in range(14): s = 1 - k / 14; ax.add_patch(Circle(c + np.array([-.25, .28]) * r * (1 - s), r * s, fc=matplotlib.colors.to_rgb('#c3c9d2') if k == 0 else np.array(matplotlib.colors.to_rgb('#c3c9d2')) * s + np.array(matplotlib.colors.to_rgb('#f6f7f9')) * (1 - s), ec='none', zorder=3))
        ax.add_patch(Circle(c, r, fill=False, ec=INK, lw=1.7, zorder=4))
        if j: ax.add_patch(Circle(c, r * .9, fill=False, ec=INK, lw=1.2, ls=(0, (4, 3)), zorder=4))
        ax.plot(*c, 'o', color=INK, ms=4, zorder=6); ax.annotate('', c + r * np.array([.8, .6]), c, arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=6); tx(ax, c[0] + .22, c[1] + .4, '$R$', fontsize=17, zorder=6); cap(2, j, name, eq)
    for j, name, eq in ((0, 'Flat plate about the\nperpendicular axis', r'$J=\frac{1}{12}M(a^2+b^2)$'), (1, 'Flat plate about its\ncentral axis', r'$J=\frac{1}{12}Ma^2$')):
        o = (X[3], Y[j] - .05); A, Bb, t = .62, 1.2, .07; P = lambda i, k, l: np.array([i * A, k * Bb, l * t]); V = [P(i, k, l) for i in (1, -1) for k in (1, -1) for l in (1, -1)]                        # a along x, b along y
        if j == 0: axis3(ax, o, -.75 * zz, 0 * zz, 1); 
        else: axis3(ax, o, -1.9 * y, 1.75 * y, 1)
        body(ax, pr(V, o), STEEL_SIDE, 3); ax.add_patch(Polygon(pr([P(1, 1, 1), P(1, -1, 1), P(-1, -1, 1), P(-1, 1, 1)], o), fc=STEEL_TOP, ec=INK, lw=1.7, zorder=3.1))
        if j == 0: axis3(ax, o, t * zz, 1.2 * zz, 4); spin(ax, o, .85 * zz, zz, .3)
        else: spin(ax, o, -1.55 * y, y, .28)
        mark(ax, o, P(1, -1, 0) + .28 * u - .1 * zz, P(1, 1, 0) + .28 * u - .1 * zz, '$b$', (.12, -.2)); mark(ax, o, P(-1, 1, 0) + .3 * y, P(1, 1, 0) + .3 * y, '$a$', (.1, .2)) ; cap(3, j, name, eq)
    ax.plot([.2, 13.2], [3.92, 3.92], color=LIGHT, lw=1.3); return f

@fig('EE462/A05_analogy')
def analogy():
    f, ax = area(12, 6.2); g = 5.7; ax.plot([.6, 4.6], [g, g], color=INK, lw=2.6); [ax.plot([x, x + .25], [g, g + .22], color=INK, lw=1.4) for x in np.arange(.7, 4.5, .3)]
    x = 1.6; wire(ax, (x, g), (x, 4.45)); wire(ax, (x - .35, 4.45), (x + .35, 4.45)); ax.plot([x - .45, x - .45, x + .45, x + .45], [4.75, 4.05, 4.05, 4.75], color=INK, lw=2.2); wire(ax, (x, 4.05), (x, 3.3)); tx(ax, 2.35, 4.4, '$B$', fontsize=22)
    x = 3.6; t = np.linspace(0, 1, 300); wire(ax, (x, g), (x, 5.25)); wire(ax, (x, 3.75), (x, 3.3)); s = np.r_[0, np.tile([1, -1], 5), 0]; ax.plot(x + .25 * s, np.linspace(5.25, 3.75, len(s)), color=INK, lw=2.2); tx(ax, 4.2, 4.5, '$K$', fontsize=22)
    ax.add_patch(Rectangle((1.0, 2.45), 3.2, .85, fc=STEEL, ec=INK, lw=2)); tx(ax, 2.6, 2.87, '$M$', fontsize=22); wire(ax, (2.6, 2.45), (2.6, 1.6), color=RED, head=True); tx(ax, 2.95, 1.85, '$F$', color=RED, fontsize=22); wire(ax, (4.5, 2.6), (5.1, 2.6)); wire(ax, (4.8, 2.6), (4.8, 1.8), head=True); tx(ax, 5.1, 2.05, '$x$', fontsize=22)
    a, b, y0, y1 = 6.9, 11.2, 2.2, 5.1; wire(ax, (a, y1), (7.6, y1)); s = np.r_[0, np.tile([1, -1], 3), 0]; ax.plot(np.linspace(7.6, 8.4, len(s)), y1 + .17 * s, color=INK, lw=2.2); wire(ax, (8.4, y1), (9.1, y1)); q = np.linspace(0, 1, 200); ax.plot(9.1 + 1.0 * q, y1 + .2 * np.abs(np.sin(4 * np.pi * q)), color=INK, lw=2.2); wire(ax, (10.1, y1), (b, y1), (b, 3.75)); wire(ax, (b, 3.58), (b, y0), (a, y0)); [ax.plot([b - .32, b + .32], [v, v], color=INK, lw=2.8) for v in (3.75, 3.58)]
    tx(ax, 8, y1 + .5, '$R$', fontsize=22); tx(ax, 9.6, y1 + .5, '$L$', fontsize=22); tx(ax, b - .6, 3.67, '$C$', fontsize=22); [ax.plot(a, v, 'o', mfc='white', mec=INK, mew=1.8, ms=8) for v in (y0, y1)]; tx(ax, a - .05, 4.65, '+', color=BLUE); tx(ax, a - .05, 2.65, '\u2212', color=BLUE); tx(ax, a - .05, 3.65, '$V$', color=BLUE, fontsize=22); wire(ax, (6.75, y1 + .3), (7.5, y1 + .3), color=RED, head=True); tx(ax, 7.1, y1 + .58, '$i$', color=RED, fontsize=22)
    tx(ax, 2.7, 1.2, 'Mechanical system', fontsize=20); tx(ax, 9.0, 1.2, 'Electrical system', fontsize=20); tx(ax, 2.8, .45, r'$F=M\dfrac{d^2x}{dt^2}+B\dfrac{dx}{dt}+Kx$', fontsize=20); tx(ax, 9.0, .45, r'$V=Ri+L\dfrac{di}{dt}+\dfrac{1}{C}\int\;\, i\,dt$', fontsize=20); return f

@fig('EE462/A05_drag_shapes')
def drag_shapes():
    f, ax = area(11.4, 6.5); k = dict(fc=STEEL, ec=INK, lw=2.2); t = np.linspace(0, 1, 100)
    def head(x): tx(ax, x + 2.4, 6.2, 'Shape', fontsize=21, fontweight='bold'); tx(ax, x + 4.2, 6.2, '$C_D$', fontsize=23)
    foil = lambda c, s=1, w=1.5, h=.26: np.r_[np.c_[c[0] - w / 2 + w * t, c[1] + h * 2.6 * (np.sqrt(t) * (1 - t))], np.c_[c[0] + w / 2 - w * t, c[1] - (h * 2.6 * (np.sqrt(1 - t) * t) if s else 0 * t)]]
    L = [('Sphere', '0.47'), ('Half-sphere', '0.42'), ('Cone', '0.50'), ('Cube', '1.05'), ('Angled cube', '0.80')]; R = [('Long\ncylinder', '0.82'), ('Short\ncylinder', '1.15'), ('Streamlined\nbody', '0.04'), ('Streamlined\nhalf-body', '0.09')]
    for x0, rows in ((0, L), (5.9, R)):
        head(x0)
        for j, (n, c) in enumerate(rows):
            y = 5.25 - 1.15 * j; tx(ax, x0 + 1.55, y, n, ha='right', fontsize=19, linespacing=1); tx(ax, x0 + 4.2, y, c, fontsize=21); p = (x0 + 2.55, y); s = .38
            if n == 'Sphere': ax.add_patch(Circle(p, .42, **k))
            elif n == 'Half-sphere': a = np.radians(np.linspace(90, 270, 60)); ax.add_patch(Polygon(np.c_[p[0] + .2 + .44 * np.cos(a), y + .44 * np.sin(a)], **k))
            elif n == 'Cone': ax.add_patch(Polygon([(p[0] - .4, y), (p[0] + .32, y + .44), (p[0] + .32, y - .44)], **k))
            elif n in ('Cube', 'Short\ncylinder'): ax.add_patch(Rectangle((p[0] - s, y - s), 2 * s, 2 * s, **k))
            elif n == 'Angled cube': ax.add_patch(Polygon([(p[0] - .5, y), (p[0], y + .5), (p[0] + .5, y), (p[0], y - .5)], **k))
            elif n == 'Long\ncylinder': ax.add_patch(Rectangle((p[0] - .75, y - .3), 1.5, .6, **k))
            else:
                hb = 'half' in n; q = (p[0], y - (.2 if hb else 0)); ax.add_patch(Polygon(foil(q, 0 if hb else 1), **k))
                if hb: ax.plot([q[0] - .8, q[0] + 1], [q[1]] * 2, color=INK, lw=2.4); [ax.plot([v, v - .13], [q[1], q[1] - .16], color=INK, lw=1.3) for v in np.arange(q[0] - .65, q[0] + 1, .16)]
            if not x0: ax.annotate('', (x0 + 2.02, y), (x0 + 1.67, y), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.6, mutation_scale=12, shrinkA=0, shrinkB=0))
    tx(ax, 8.6, .55, 'Flow from the left', color=BLUE, fontsize=17); ax.annotate('', (7.1, .55), (6.3, .55), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2, mutation_scale=16)); return f
