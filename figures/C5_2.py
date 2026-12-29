"""EE362 lectures 4 to 8: synchronous machines."""
from kit import *
MINUS = '\u2212'
C = lambda a: np.cos(np.radians(a))
S = lambda a: np.sin(np.radians(a))
def cond(ax, p, r, d, col, z=6):
    ax.add_patch(Circle(p, r, fc='white', ec=col, lw=1.8, zorder=z)); q = .62 * r
    if d > 0: ax.add_patch(Circle(p, .36 * r, fc=col, ec='none', zorder=z + .1))
    elif d < 0: [ax.plot([p[0] - q, p[0] + q], [p[1] - k * q, p[1] + k * q], color=col, lw=1.8, zorder=z + .1) for k in (1, -1)]
def curl(ax, c, r, a0, a1, color, lw=3, ms=22):
    t = np.linspace(a0, a1, 40); x, y = c[0] + r * C(t), c[1] + r * S(t); ax.plot(x[:-3], y[:-3], color=color, lw=lw, zorder=8); ax.annotate('', (x[-1], y[-1]), (x[-5], y[-5]), arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0), zorder=8)
def tip(ax, a, b, col, lw=4, z=9, ms=22): ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=col, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0), zorder=z)
def rotor(ax, c, ang, R=1.5, field=True, names=True, poles=2):
    """salient rotor of a machine; ang = direction of the first N pole in degrees, anticlockwise from the x axis. The field current is out on the anticlockwise side of an N pole."""
    c = np.array(c, float)
    for j in range(poles):
        a = ang + j * 360 / poles; u, v = np.array([C(a), S(a)]), np.array([-S(a), C(a)]); h = (42, 26, 17)[poles // 2 - 1]; w = (.3, .22, .15)[poles // 2 - 1] * R; t = np.linspace(-h, h, 24); at = lambda x, y: c + x * u + y * v; x1 = R * C(h) - .06 * R
        ax.add_patch(Polygon([at(0, -w), at(x1 - .08 * R, -w), at(x1, R * S(-h)), *[at(R * C(q), R * S(q)) for q in t], at(x1, R * S(h)), at(x1 - .08 * R, w), at(0, w)], fc=STEEL_SIDE, ec=INK, lw=1.6, joinstyle='round', zorder=2))
        if field:
            for s in (-1, 1): cond(ax, at((.36, .55, .6)[poles // 2 - 1] * R, s * (w + .11 * R)), .085 * R, s * (1 if j % 2 == 0 else -1), INK, 3.5)
        if names: q = at(.83 * R, 0); ax.text(*q, 'NS'[j % 2], color=(RED, BLUE)[j % 2], ha='center', va='center', fontsize=(20, 18, 15)[poles // 2 - 1], fontweight='bold', zorder=4)
    ax.add_patch(Circle(c, (.294, .34, .4)[poles // 2 - 1] * R, fc=STEEL_SIDE, ec='none', zorder=2.5)); ax.add_patch(Circle(c, .09 * R, fc='white', ec=INK, lw=1.4, zorder=3))
def stator(ax, c, ri=1.6, ro=2.2): ax.add_patch(Circle(c, ro, fc=STEEL, ec=INK, lw=1.8, zorder=1)); ax.add_patch(Circle(c, ri, fc='white', ec=INK, lw=1.6, zorder=1.1))
def sheet(ax, axis_out, r, k=.17, col=RED, n=18):
    """conductors around the stator; the current out of the page is largest at the angle axis_out"""
    for j in range(n): a = j * 360 / n; v = C(a - axis_out); cond(ax, (r * C(a), r * S(a)), k * (.45 + .55 * abs(v)), np.sign(v) if abs(v) > .12 else 0, col)
def chart(f, r): a = f.add_axes(r); a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, lw=1.2); a.set_axisbelow(True); return a

# ---- 04/45 cause and effect, four pictures: rotor field, voltage, current, sum
A0, LAG = 60, 30
def panel(draw, title, col):
    f, ax = canvas(4.4, 4.4, (-2.4, 2.4), (-2.3, 2.85)); stator(ax, (0, 0)); rotor(ax, (0, 0), A0, 1.5, names=False); draw(ax); ax.text(0, 2.6, title, ha='center', va='center', fontsize=20, color=col, fontweight='bold'); return f
def fieldvec(ax, a, L, col, name, off, start=(0, 0)): e = (start[0] + L * C(a), start[1] + L * S(a)); tip(ax, start, e, col); ax.text(e[0] + off[0], e[1] + off[1], name, color=col, ha='center', va='center', fontsize=23, zorder=11); return e
F_, AR = 1.2, .8                                          # lengths of the flux arrows; the flux of the stator current stands 90 + LAG degrees behind the rotor
@fig('EE362/C5_chain_field')
def chain_field(): return panel(lambda ax: (fieldvec(ax, A0, F_, GREEN, r'$\Phi_f$', (-.36, .06)), curl(ax, (0, 0), 1.0, 170, 215, INK, 2.4, 18), ax.text(-1.2, .1, r'$\omega$', fontsize=20, ha='center', va='center', zorder=9)), r'$I_{field}$ creates $\Phi_f$', GREEN)
@fig('EE362/C5_chain_emf')
def chain_emf(): return panel(lambda ax: (sheet(ax, A0, 1.9, col=BLUE), fieldvec(ax, A0, F_, GREEN, r'$\Phi_f$', (-.36, .06))), r'$\Phi_f$ turns: $e_a, e_b, e_c$', BLUE)
@fig('EE362/C5_chain_current')
def chain_current(): return panel(lambda ax: (sheet(ax, A0 - LAG, 1.9), fieldvec(ax, A0 - LAG - 90, AR, RED, r'$\Phi_{ar}$', (-.72, .12))), r'$I_a, I_b, I_c$ create $\Phi_{ar}$', RED)
@fig('EE362/C5_chain_sum')
def chain_sum():
    def d(ax): sheet(ax, A0 - LAG, 1.9); e = fieldvec(ax, A0, F_, GREEN, r'$\Phi_f$', (-.36, .06)); g = fieldvec(ax, A0 - LAG - 90, AR, RED, r'$\Phi_{ar}$', (.17, .5), e); tip(ax, (0, 0), g, PURPLE); ax.text(.35, -.24, r'$\Phi_R$', color=PURPLE, fontsize=23, ha='center', va='center', zorder=11); print('delta', A0 - np.degrees(np.arctan2(g[1], g[0])), 'R', np.hypot(*g) / F_)
    return panel(d, r'$\Phi_R=\Phi_f+\Phi_{ar}$', PURPLE)

# ---- 04/41 one turn of rotors with 2, 4 and 6 poles
@fig('EE362/C5_pole_pairs')
def pole_pairs():
    f = plt.figure(figsize=(9, 8)); th = 60; x = np.linspace(0, 360, 800)
    for k, p in enumerate((2, 4, 6)):
        y = .70 - .31 * k; a = f.add_axes([0, y - .03, .3, .3]); a.set_xlim(-1.75, 1.75); a.set_ylim(-1.75, 1.75); a.set_aspect('equal'); a.axis('off'); rotor(a, (0, 0), 90 + th, 1.35, field=False, poles=p); a.plot([0, 0], [0, 1.72], color=GREY, lw=1.4, ls=(0, (5, 4)), zorder=5); curl(a, (0, 0), 1.55, 91, 148, INK, 2.2, 18); cond(a, (0, 1.62), .13, 1, RED)
        b = f.add_axes([.37, y, .6, .235]); pp = p / 2; b.spines[['top', 'right', 'bottom']].set_visible(False); b.axhline(0, color=INK, lw=1.3); b.axvspan(0, th, color=PURPLE, alpha=.14, lw=0); b.plot(x, C(pp * x), color=RED); b.plot(th, C(pp * th), 'o', color=PURPLE, ms=11); b.set_xlim(0, 360); b.set_ylim(-1.15, 1.6); b.set_yticks([]); b.set_ylabel('$e_a$', color=RED, fontsize=21, rotation=0, labelpad=16)
        b.set_xticks(range(0, 361, 60)); b.tick_params(length=0); b.set_xticklabels([f'{q}°' for q in range(0, 361, 60)] if k == 2 else [])
        for q in range(60, 361, 60): b.axvline(q, color=SOFT, lw=1.2, zorder=0)
        b.text(356, 1.4, f'{p} poles: {int(pp)} period{"s" if pp > 1 else ""} per turn', ha='right', va='center', fontsize=18, fontweight='bold'); b.text(4, 1.4, rf'$\theta_{{elec}}$ = {int(pp * th)}°', color=PURPLE, fontsize=19, va='center')
    b.set_xlabel(r'one turn of the rotor, $\theta_{mech}$'); return f

# ---- 05/12 a load is switched on and nothing is controlled
@fig('EE362/C5_uncontrolled')
def uncontrolled():
    """small diesel set, inertia constant 0.5 s, load step 0.6 pu: df/dt = -0.6*50/(2*0.5) = -30 Hz/s; voltage: dip to 0.9, then to 0.65 with 0.12 s"""
    t = np.linspace(-.05, .25, 6000); fr = np.where(t < 0, 50, 50 - 30 * t); V = np.where(t < 0, 1, .65 + .25 * np.exp(-np.maximum(t, 0) / .12)); ph = 2 * np.pi * np.cumsum(fr) * (t[1] - t[0]); ph -= np.interp(0, t, ph); v = V * np.sin(ph); print('end: f', fr[-1], 'V', V[-1])
    f, ax = plt.subplots(figsize=(15, 5.4)); ax.axis('off'); ms = 1e3 * t; ax.plot(ms, np.sin(2 * np.pi * 50 * t), color=LIGHT, lw=2); ax.plot(ms, v, color=BLUE, lw=3); g = t >= 0; ax.plot(ms[g], V[g], color=RED, lw=2, ls=(0, (6, 4))); ax.plot(ms[~g], V[~g], color=GREY, lw=1.6, ls=(0, (6, 4))); ax.plot([0, 0], [-1.3, 1.5], color=INK, lw=1.6, ls=(0, (4, 4)))
    ax.text(3, 1.42, 'load switched on', fontsize=20, va='center'); ax.text(-49, 1.42, '1 pu, 50 Hz', fontsize=20, va='center'); ax.text(250, 1.2, 'the amplitude falls: $V_t$', color=RED, fontsize=21, va='center', ha='right')
    z = np.where((v[:-1] < 0) & (v[1:] >= 0))[0]; z = [ms[i] for i in z]; b = [q for q in z if q >= -21][0]; e = z[-2], z[-1]; print('periods', np.diff(z))
    for (p, q), c in (((b, b + 20), INK), (e, PURPLE)):
        for u in (p, q): ax.plot([u, u], [-1.42, 0], color=c, lw=1.2)
        dim(ax, p, q, -1.36, f'{q - p:.0f} ms', c, above=False)
    ax.text((e[0] + b + 20) / 2 + 5, -1.52, 'the period becomes longer: $f$ falls', color=PURPLE, fontsize=21, ha='center', va='center'); wire(ax, (-50, 0), (256, 0), lw=1.4, head=True); ax.text(255, -.2, '$t$', fontsize=20); ax.text(120, -1.24, 'grey: what the consumers expect', color=GREY, fontsize=18, ha='center', va='center'); ax.set_xlim(-52, 260); ax.set_ylim(-1.75, 1.55); return f

# ---- 05/13 resistive load in steps
@fig('EE362/C5_resistive_load')
def resistive_load():
    d = circuit(2.6, 20); d += (s := elm.SourceSin().up().length(4).label('$E_f$\nconstant', loc='top', color=BLUE)); d += (l := elm.Inductor(loops=4).right().at(s.end).length(3).label('$jX_s$', loc='top')); d += (w := elm.Line().right().length(1.7)); d += current(w, '$I_a$'); x, y = w.end; d += elm.Line().at((x, y)).to((x + 6.6, y)); d += elm.Line().at(s.start).to((x + 6.6, s.start[1]))
    pm(d, (x - .1, y - .45), (x - .1, s.start[1] + .45), '$V_t$')
    for k in range(4):
        q = x + .9 + 1.9 * k; on = k < 2; c = INK if on else GREY; d += elm.Line().at((q, y)).to((q, y - .75)).color(c); d += elm.Dot(open=True, radius=.09).at((q, y - .75)).color(c); d += elm.Dot(open=True, radius=.09).at((q, y - 1.55)).color(c); d += elm.Line().at((q, y - 1.55)).to((q, y - .8) if on else (q - .5, y - .9)).color(c); d += elm.Resistor().at((q, y - 1.55)).to((q, s.start[1])).color(ORANGE if on else GREY)
        for v in (y, s.start[1]): d += elm.Dot().at((q, v)).color(c)
    d += elm.Label().at((x + 3.8, y + .75)).label('close more switches: more load', halign='center', valign='center', fontsize=20); return d

# ---- 06/29, 06/30 turbine and generator on one shaft; 07/28 the four limits
def turboset(ax, x=0, y=0):
    R = lambda a, b, c, d, **k: ax.add_patch(Rectangle((x + a, y + b), c - a, d - b, **{**dict(fc=STEEL, ec=INK, lw=1.8), **k}))
    R(-.4, -.14, 9.6, .14, fc=STEEL_SIDE); ax.add_patch(Polygon([(x + a, y + b) for a, b in ((0, .85), (3, 1.75), (3, -1.75), (0, -.85))], fc='#f4f5f7', ec=INK, lw=2.4))
    for k in range(6): a = .25 + .45 * k; h = .65 + .16 * k; R(a, -h, a + .26, h, fc=STEEL_SIDE, lw=1.3); [ax.plot([x + a + .02, x + a + .24], [y + q, y + q - .07], color=INK, lw=1.1) for q in np.arange(-h + .16, h, .2)]
    R(0, -.14, 3, .14, fc=STEEL_SIDE, lw=1.3); R(4.7, -2.15, 9.1, 2.15, fc=STEEL_TOP, lw=2.4)
    for m in (-1, 1):
        lo, hi = sorted((m * .8, m * 1.85)); R(5.4, lo, 8.4, hi, lw=1.6); [ax.plot([x + u] * 2, [y + lo, y + hi], color='#aeb5c0', lw=1) for u in np.arange(5.55, 8.4, .17)]
        for e, d in ((5.4, -1), (8.4, 1)): ax.add_patch(Polygon([(x + e, y + m * .92), (x + e + d * .42, y + m * 1.08), (x + e + d * .42, y + m * 1.55), (x + e, y + m * 1.35)], fc=ORANGE, ec='#5b3204', lw=1.6))
        lo, hi = sorted((m * .92, m * 1.35)); R(5.4, lo, 8.4, hi, fc='#f0c68d', ec='#5b3204', lw=1.3)
    R(5.3, -.66, 8.5, .66, fc=STEEL_SIDE); [ax.plot([x + 5.45, x + 8.35], [y + q] * 2, color='#c26a00', lw=4) for q in (-.5, -.27, 0, .27, .5)]
def shaft_fig(p, w, tm, te):
    f, ax = canvas(9.4, 5.6, (-.8, 10.4), (-3.2, 3.45)); turboset(ax); ax.text(1.5, -2.15, 'Turbine', ha='center', va='center', fontsize=20); ax.text(7.6, -2.55, 'Generator', ha='center', va='center', fontsize=20)
    for x0, c, s in ((3.45, ORANGE, 1), (4.35, PURPLE, -1)):                          # arrows around the shaft, seen from the side: they pass in front of it
        t_ = np.linspace(-150, 150, 60); xx, yy = x0 + .2 * C(t_ if s > 0 else -t_), .62 * S(t_ if s > 0 else -t_); ax.plot(xx[:-4], yy[:-4], color=c, lw=4, zorder=9); ax.annotate('', (xx[-1], yy[-1]), (xx[-6], yy[-6]), arrowprops=dict(arrowstyle='-|>', color=c, lw=4, mutation_scale=22, shrinkA=0, shrinkB=0), zorder=9)
    ax.annotate(tm, (3.45, .7), (3.6, 2.75), color=ORANGE, ha='center', va='center', fontsize=21, arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.3)); ax.annotate(te, (4.35, -.7), (4.0, -2.75), color=PURPLE, ha='center', va='center', fontsize=21, arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.3))
    ax.text(.9, 2.75, w, ha='center', va='center', fontsize=21); tip(ax, (6.9, 2.2), (6.9, 3.1), ORANGE, 9, ms=34); ax.text(7.35, 2.75, p, color=ORANGE, ha='left', va='center', fontsize=22); return f
@fig('EE362/C5_shaft')
def shaft(): return shaft_fig('$P$', r'speed $\omega_s$', '$T$ of the turbine', '$T$ of the generator')
@fig('EE362/C5_shaft_numbers')
def shaft_numbers(): print('P', 3 * 11 / 3 ** .5 * 9 * .5 / 1.5, 'T', 3 * 11 / 3 ** .5 * 9 * .5 / 1.5 / (50 * np.pi) * 1e3); return shaft_fig('57 MW', '1500 rpm\n157 rad/s', '364 kNm', '364 kNm')
@fig('EE362/C5_limit_places')
def limit_places():
    f, ax = canvas(9.4, 5.6, (-.8, 10.4), (-3.2, 3.45)); turboset(ax)
    for n, p, q, c in (('1', (6.2, 1.2), (6.2, 2.85), RED), ('2', (6.9, -.27), (6.9, -2.75), '#c26a00'), ('3', (1.6, .9), (1.6, 2.85), GREEN), ('4', (4.0, 0), (4.0, -2.75), PURPLE)): ax.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=2.2, zorder=12); ax.plot(*p, 'o', color=c, ms=9, zorder=12); ax.add_patch(Circle(q, .38, fc=c, ec='none', zorder=13)); ax.text(*q, n, color='white', fontsize=22, fontweight='bold', ha='center', va='center', zorder=14)
    return f

# ---- 07/5 P follows the angle, Q the magnitude
@fig('EE362/C5_pq_direction')
def pq_direction():
    f = plt.figure(figsize=(9, 8)); x = np.linspace(0, 540, 700)
    for k, (E, d, c, n, ti) in enumerate(((1, 40, ORANGE, 'P', '$E_f$ leads $V_t$: $P$ flows'), (1.5, 0, PURPLE, 'Q', '$E_f$ is larger than $V_t$: $Q$ flows'))):
        y0 = .52 - .5 * k; I = (E * np.exp(1j * np.radians(d)) - 1) / 1j; Sg = I.conjugate(); print(n, 'I', abs(I), np.degrees(np.angle(I)), 'P', Sg.real, 'Q', Sg.imag); f.text(.0, y0 + .455, ti, fontsize=21, fontweight='bold', color=c, va='center')
        a = f.add_axes([0, y0 + .02, .4, .4]); a.set_xlim(0, 4.6); a.set_ylim(0, 4.6); a.axis('off'); a.set_aspect('equal'); w = lambda *p: a.plot(*zip(*p), color=INK, lw=2.2)
        w((.7, 1.1), (.7, .3), (3.9, .3), (3.9, 1.1)); w((.7, 2.3), (.7, 3.1), (1.6, 3.1)); w((3.0, 3.1), (3.9, 3.1), (3.9, 2.3)); q = np.linspace(0, 1, 200); a.plot(1.6 + 1.4 * q, 3.1 + .24 * abs(np.sin(4 * np.pi * q)), color=INK, lw=2.2); a.text(2.3, 3.62, '$jX_s$', ha='center', va='center', fontsize=20)
        for xx, nm in ((.7, '$E_f$'), (3.9, '$V_t$')): a.add_patch(Circle((xx, 1.7), .6, fc='white', ec=INK, lw=2.2)); u = np.linspace(-.35, .35, 50); a.plot(xx + u, 1.7 + .2 * np.sin(u / .35 * np.pi), color=INK, lw=2); a.text(xx, 3.62, nm, ha='center', va='center', fontsize=22, color=BLUE)
        a.annotate('', (3.15, 1.7), (1.5, 1.7), arrowprops=dict(arrowstyle='simple,head_width=1.5,head_length=1.1,tail_width=.7', fc=c, ec='none')); a.text(2.25, 2.35, f'${n}$', color=c, ha='center', va='center', fontsize=26)
        b = f.add_axes([.44, y0 + .03, .55, .37]); b.axis('off'); b.plot(x, C(x - 90), color=BLUE, lw=2.4, ls=(0, (7, 4))); b.plot(x, E * C(x - 90 + d), color=BLUE, lw=3); b.plot(x, abs(I) * C(x - 90 + np.degrees(np.angle(I))), color=RED, lw=3); wire(b, (0, 0), (565, 0), lw=1.4, head=True); b.set_xlim(0, 640); b.set_ylim(-1.65, 1.85)
        if k == 0: b.plot([90 - d, 90 - d], [0, 1.32], color=GREY, lw=1.2); b.plot([90, 90], [0, 1.32], color=GREY, lw=1.2); dim(b, 90 - d, 90, 1.25, r'$\delta$', INK)
        else: b.annotate('', (90, 1.5), (90, 1.0), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=12, shrinkA=0, shrinkB=0))
        for nm, px, py, cc in ((('$e_f$', 18, 1.22, BLUE), ('$v_t$', 135, 1.05, BLUE), ('$i_a$', 268, .52, RED)) if k == 0 else (('$e_f$', 140, 1.35, BLUE), ('$v_t$', 90, .68, BLUE), ('$i_a$', 215, .62, RED))): b.text(px, py, nm, color=cc, fontsize=22, ha='center', va='center')
    return f

# ---- 08/31 the same total, cut in two ways; 08/32 the two terms and their rotors
E0, XD, XQ = 1.505, 1., .6
@fig('EE362/C5_salient_split')
def salient_split():
    d = np.linspace(0, 120, 500); id_, iq = (E0 - C(d)) / XD, S(d) / XQ; A, B = id_ * S(d), iq * C(d); F, R = E0 * S(d) / XD, .5 * (1 / XQ - 1 / XD) * S(2 * d); assert np.allclose(A + B, F + R); x = 19.885                                        # from tan(delta) = Xq I cos / (V + Xq I sin) with I = 0.8 pu, 25 degrees lagging
    f, axs = plt.subplots(2, 1, figsize=(8, 8.4), sharex=True, gridspec_kw=dict(hspace=.3)); g = lambda y: float(np.interp(x, d, y))
    for ax, u, v, cu, cv, nu, nv, ti in ((axs[0], B, A, RED, ORANGE, r'$V_tI_q\cos\delta$', r'$V_tI_d\sin\delta$', 'Before: two currents'), (axs[1], F, R, BLUE, PURPLE, 'field, $\\sin\\delta$', 'reluctance, $\\sin 2\\delta$', 'After: two physical causes')):
        ax.spines[['top', 'right']].set_visible(False); ax.axhline(0, color=INK, lw=1.2); ax.plot(d, u, color=cu, lw=2.4); ax.plot(d, v, color=cv, lw=2.4); ax.plot(d, u + v, color=INK, lw=3.4); ax.set_xlim(0, 120); ax.set_ylim(-.95, 1.8); ax.set_yticks([0, .5, 1, 1.5]); ax.set_ylabel('$P$ (pu)'); ax.set_title(ti, loc='left', fontsize=19, fontweight='bold')
        ax.bar(x, g(u), 5, color=cu, alpha=.85, zorder=3); ax.bar(x, g(v), 5, bottom=g(u), color=cv, alpha=.85, zorder=3); print(ti, g(u), g(v), g(u + v)); ax.set_title(f'at 19.9°: {g(u):.3f} + {g(v):.3f} = {g(u + v):.3f}', loc='right', fontsize=18, color=GREY); ax.text(33, 1.42, 'total', fontsize=19, ha='right')
    axs[0].text(119, .7, r'$V_tI_d\sin\delta$', color=ORANGE, fontsize=20, ha='right', va='center'); axs[0].text(84, -.42, r'$V_tI_q\cos\delta$', color=RED, fontsize=20, ha='right', va='center')
    axs[1].text(95, .82, r'field: $\dfrac{V_tE_f}{X_d}\sin\delta$', color=BLUE, fontsize=19, ha='right', va='center'); axs[1].text(84, -.5, r'reluctance: $\dfrac{V_t^2}{2}\left(\dfrac{1}{X_q}-\dfrac{1}{X_d}\right)\sin 2\delta$', color=PURPLE, fontsize=18, ha='right', va='center')
    axs[1].set_xticks([0, x, 45, 90, 120]); axs[1].set_xticklabels(['0', '19.9°', '45°', '90°', '120°']); axs[1].set_xlabel(r'load angle $\delta$'); return f
@fig('EE362/C5_salient_terms')
def salient_terms():
    f = plt.figure(figsize=(9, 7.6)); x = np.linspace(0, 180, 400); dl = 40
    for k, (y, col, ti, cv, fld, t) in enumerate(((.52, BLUE, r'field current on:  $\sin\delta$', 1.3 * S(x), True, 1.3 * S(dl)), (.02, ORANGE, r'field current zero:  $\sin 2\delta$', S(2 * x) / 3, False, S(2 * dl) / 3))):
        a = f.add_axes([0, y, .42, .44]); a.set_xlim(-2.6, 2.6); a.set_ylim(-2.5, 2.75); a.set_aspect('equal'); a.axis('off'); stator(a, (0, 0), 1.6, 2.1); rotor(a, (0, 0), 90 + dl, 1.5, field=fld, names=fld)
        if not fld:
            for s in (-1, 1): u, v = np.array([C(90 + dl), S(90 + dl)]), np.array([-S(90 + dl), C(90 + dl)]); [a.add_patch(Circle(q * .36 * 1.5 * u + s * .41 * 1.5 * v, .13, fc='white', ec=GREY, lw=1.6, zorder=5)) for q in (1, -1)]
        tip(a, (0, 0), (0, 1.52), GREEN, 4.5); a.text(.56, 1.16, r'$\Phi_R$', color=GREEN, fontsize=21, ha='center', va='center', zorder=9); a.plot([1.55 * C(90 + dl), 2.5 * C(90 + dl)], [1.55 * S(90 + dl), 2.5 * S(90 + dl)], color=INK, lw=1.4, ls=(0, (5, 4)), zorder=6); a.plot([0, 0], [1.6, 2.55], color=INK, lw=1.4, ls=(0, (5, 4)), zorder=6); curl(a, (0, 0), 2.32, 91, 90 + dl - 1, INK, 1.8, 16); a.text(2.62 * C(90 + dl / 2), 2.62 * S(90 + dl / 2), r'$\delta$', fontsize=22, ha='center', va='center')
        curl(a, (0, 0), 2.35, 40, 40 - (70 if fld else 32), PURPLE, 4); a.text(2.25, 1.85, '$T$', color=PURPLE, fontsize=22, ha='center', va='center')
        b = f.add_axes([.53, y + .08, .45, .32]); b.spines[['top', 'right', 'bottom']].set_visible(False); b.axhline(0, color=INK, lw=1.3); b.plot(x, cv, color=col, lw=3.4); b.plot(dl, t, 'o', color=col, ms=11); b.set_xlim(0, 180); b.set_ylim(-.5, 1.5); b.set_yticks([0, .5, 1]); b.set_xticks([0, 45, 90, 135, 180]); b.set_xticklabels(['0', '45°', '90°', '135°', '180°']); b.tick_params(axis='x', length=0); b.grid(color=SOFT, lw=1.2); b.set_ylabel('$P$ (pu)', labelpad=10); b.set_title(ti, loc='left', fontsize=20, fontweight='bold', color=col)
    return f
