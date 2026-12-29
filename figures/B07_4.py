"""Package B07, part 4: salient pole machine (EE362/08)"""
from kit import *
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def dash(ax, *p, color=GREY, lw=1.4): ax.plot(*zip(*p), color=color, lw=lw, ls=(0, (5, 4)), zorder=1)
def xy(z, s=1): return np.array([z.real * s, z.imag * s])
def span(ax, x0, x1, y, text, color, dy=-.07, fs=18): ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.5, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text((x0 + x1) / 2, y + dy, text, color=color, ha='center', va='center', fontsize=fs)
def corner(ax, c, a, b, s=.04): c, a, b = map(np.array, (c, a, b)); ax.plot(*zip(c + s * a, c + s * a + s * b, c + s * b), color=INK, lw=1.2)
# one operating point for all phasor diagrams: V = 1, Xd = 1, Xq = .6, I = .8 at 25 deg lagging, generator, Ra = 0
XD, XQ, I0, TH = 1, .6, .8, 25
IA = I0 * np.exp(-1j * np.radians(TH)); DE = np.degrees(np.angle(1 + 1j * XQ * IA)); ID, IQ = I0 * np.sin(np.radians(DE + TH)), I0 * np.cos(np.radians(DE + TH)); EF = np.cos(np.radians(DE)) + XD * ID
print('delta', DE, 'Id', ID, 'Iq', IQ, 'Ef', EF, 'P', I0 * np.cos(np.radians(TH)), EF * np.sin(np.radians(DE)) + .5 * (1 / XQ - 1 / XD) * np.sin(np.radians(2 * DE)))

def salient(ax, c, r, deg):
    """small round stator with a two-pole salient rotor turned by deg"""
    c = np.array(c); ax.add_patch(Circle(c, r, fc=STEEL, ec=INK, lw=1.3)); ax.add_patch(Circle(c, .8 * r, fc='white', ec=INK, lw=1.3)); g = np.radians(np.linspace(-38, 38, 20)); q = .72 * r * np.c_[np.cos(g), np.sin(g)]; b = np.r_[[(.5 * r, -.2 * r)], [(.5 * r, -.36 * r)], q, [(.5 * r, .36 * r)], [(.5 * r, .2 * r)]]; pts = np.r_[b, -b]; a = np.radians(deg); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); ax.add_patch(Polygon(pts @ R.T + c, fc='#b9cbe8', ec=INK, lw=1.3))
@fig('EE362/B07_l_theta')
def l_theta():
    f, (a, b) = plt.subplots(2, 1, figsize=(9, 7), gridspec_kw=dict(height_ratios=[1, 2.1], hspace=.1)); x = np.linspace(0, 360, 500); b.plot(x, .825 + .175 * np.cos(2 * np.radians(x)), color=PURPLE, lw=3); b.plot([-34, 362], [1, 1], color=GREY, lw=1.2, ls=(0, (5, 4))); b.plot([-34, 362], [.65, .65], color=GREY, lw=1.2, ls=(0, (5, 4))); b.plot(x, 0 * x + .42, color=INK, lw=2); b.text(180, .44, 'cylindrical rotor: $L_d=L_q$', ha='center', va='bottom')
    b.text(368, 1, '$L_d$', va='center', color=PURPLE, fontsize=22); b.text(368, .65, '$L_q$', va='center', color=PURPLE, fontsize=22); b.set_xlim(-34, 394); b.set_ylim(.25, 1.08); b.set_xticks(range(0, 361, 90)); b.set_yticks([]); b.spines[['top', 'right']].set_visible(False); b.set_xlabel('Angle between stator field and d axis (degrees)'); b.set_ylabel('Inductance')
    a.set_aspect('equal'); a.axis('off'); a.set_xlim(-34, 394); a.set_ylim(-46, 46)
    for d in range(0, 361, 90): salient(a, (d, 0), 30, 90 + d); a.annotate('', (d, 45), (d, -42), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.2, mutation_scale=15))
    a.text(45, 30, 'stator\nfield', color=RED, ha='center', va='center', fontsize=15); return f

def frame(w=9, h=5.6, x=(-.1, 1.8), y=(-.7, .5)): f, ax = plt.subplots(figsize=(w, h)); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(*x); ax.set_ylim(*y); return f, ax
@fig('EE362/B07_split_current')
def split_current():                 # E_f (q axis) horizontal, d axis downwards
    f, ax = frame(8.6, 6, (-.12, 1.75), (-.98, .22)); i = I0 * np.exp(-1j * np.radians(DE + TH)); v = np.exp(-1j * np.radians(DE)); dash(ax, (0, 0), (1.72, 0)); dash(ax, (0, 0), (0, -.95)); vec(ax, (0, 0), (EF, 0), color=BLUE); vec(ax, (0, 0), xy(v), color=BLUE); vec(ax, (0, 0), xy(i), color=RED, lw=3.2); vec(ax, (0, 0), (IQ, 0), color=RED, lw=3.2); vec(ax, (0, 0), (0, -ID), color=RED, lw=3.2); dash(ax, (IQ, 0), xy(i)); dash(ax, (0, -ID), xy(i)); vec(ax, (-.05, 0), (-.05, -.75), color=GREEN, lw=2.4)
    ax.text(-.1, -.42, r'$\phi_f$', color=GREEN, ha='right', va='center', fontsize=21); ax.text(.36, .06, '$I_q$', color=RED, ha='center', va='center', fontsize=21); ax.text(.055, -.42, '$I_d$', color=RED, ha='left', va='center', fontsize=21); ax.text(i.real + .03, i.imag - .05, '$I_a$', color=RED, fontsize=21, va='center'); ax.text(1.28, .07, '$E_f$', color=BLUE, ha='center', va='center', fontsize=21); ax.text(v.real + .03, v.imag - .05, '$V_t$', color=BLUE, fontsize=21, va='center'); ax.text(1.72, -.07, 'q axis', ha='right', va='center'); ax.text(.03, -.93, 'd axis', va='center'); angle(ax, (0, 0), .8, -DE, 0, r'$\delta$', rl=.88); angle(ax, (0, 0), .33, -DE - TH, -DE, r'$\theta$', rl=.41); return f

def proj(which):
    f, ax = frame(9, 5.4, (-.08, 1.68), (-.62, .36)); v = np.exp(-1j * np.radians(DE)); w = v + 1j * XD * -1j * ID; vec(ax, (0, 0), (EF, 0), color=BLUE); vec(ax, (0, 0), xy(v), color=BLUE); vec(ax, xy(v), xy(w), color=PURPLE); vec(ax, xy(w), (EF, 0), color=PURPLE); angle(ax, (0, 0), .5, -DE, 0, r'$\delta$', rl=.57); ax.text(.52, -.3, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20); m = (v + w) / 2; ax.text(m.real, m.imag - .08, '$jX_dI_d$', color=PURPLE, ha='center', va='center', fontsize=19); ax.text(EF + .03, w.imag / 2, '$jX_qI_q$', color=PURPLE, va='center', fontsize=19)
    dash(ax, xy(v), (v.real, .12 if which == 'q' else 0)); corner(ax, (v.real, 0), (-1, 0), (0, -1))
    if which == 'q': span(ax, 0, v.real, .1, r'$V_t\cos\delta$', BLUE, .08, 20); span(ax, v.real, EF, .1, '$X_dI_d$', PURPLE, .08, 20); dash(ax, (EF, 0), (EF, .13)); dash(ax, (0, 0), (0, .13)); ax.text(.72, -.055, '$E_f$', color=BLUE, ha='center', va='center', fontsize=20) if False else ax.text(EF + .03, .0, '$E_f$', color=BLUE, ha='left', va='center', fontsize=20)
    else: ax.plot([v.real] * 2, [0, v.imag], color=ORANGE, lw=4); ax.plot([EF] * 2, [0, w.imag], color=ORANGE, lw=9, alpha=.3, zorder=0); ax.text(v.real + .03, v.imag / 2, r'$V_t\sin\delta$', color=ORANGE, ha='left', va='center', fontsize=20); ax.text(.72, .065, '$E_f$', color=BLUE, ha='center', va='center', fontsize=20)
    return f
@fig('EE362/B07_proj_along')
def proj_a(): return proj('q')
@fig('EE362/B07_proj_across')
def proj_b(): return proj('d')

@fig('EE362/B07_helper')
def helper():                        # V horizontal
    f, ax = frame(9, 5.6, (-.1, 1.75), (-.5, .66)); u = np.exp(1j * np.radians(DE)); h = 1 + 1j * XQ * IA; e = EF * u; dash(ax, (0, 0), xy(1.72 * u)); vec(ax, (0, 0), (1, 0), color=BLUE); vec(ax, (0, 0), xy(.62 * IA), color=RED); vec(ax, (1, 0), xy(h), color=PURPLE); vec(ax, xy(h), xy(e), color=ORANGE, lw=3.2); ax.plot(*zip((0, 0), xy(h)), color=GREEN, lw=2.6); ax.plot(*xy(h), 'o', color=GREEN, ms=8, zorder=6); ax.plot(*xy(e), 'o', color=BLUE, ms=8, zorder=6); ax.text(*(xy(e) + (.02, -.07)), '$E_f$', color=BLUE, fontsize=20, va='center'); angle(ax, (0, 0), .5, 0, DE, r'$\delta$', rl=.57); angle(ax, (0, 0), .22, -TH, 0, r'$\theta$', rl=.29)
    ax.text(.75, -.065, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20); q = .62 * IA; ax.text(q.real + .03, q.imag - .03, '$I_a$', color=RED, fontsize=20, va='center'); m = (1 + h) / 2; ax.text(m.real + .04, m.imag - .02, '$jX_qI_a$', color=PURPLE, fontsize=19, va='center'); ax.text(.55, .37, r"$E_Q=V_t+jX_qI_a$", color=GREEN, fontsize=18, ha='center', va='center'); m = (h + e) / 2; ax.text(m.real - .04, m.imag + .08, '$(X_d-X_q)I_d$', color=ORANGE, fontsize=18, ha='right', va='center'); ax.text(*(xy(1.7 * u) + (.0, -.07)), 'q axis', va='center', ha='center'); return f

@fig('EE362/B07_p_projection')
def p_projection():                  # V horizontal, currents enlarged
    k = 1.5; f, ax = frame(9, 6, (-.1, 1.62), (-.85, .48)); u = np.exp(1j * np.radians(DE)); iq = k * IQ * u; i = k * IA; dash(ax, (0, 0), xy(1.35 * u)); vec(ax, (0, 0), (1.45, 0), color=BLUE); vec(ax, (0, 0), xy(iq), color=RED); vec(ax, xy(iq), xy(i), color=RED); vec(ax, (0, 0), xy(i), color=RED, lw=3.4); y = -.72; dash(ax, xy(iq), (iq.real, y)); dash(ax, xy(i), (i.real, y - .02)); dash(ax, (0, 0), (0, y)); span(ax, 0, iq.real, y + .06, r'$I_q\cos\delta$', RED, -.08); span(ax, iq.real, i.real, y + .06, r'$I_d\sin\delta$', RED, -.08); angle(ax, (0, 0), .42, 0, DE, r'$\delta$', rl=.49); angle(ax, (0, 0), .28, -TH, 0, r'$\theta$', rl=.35)
    ax.text(1.42, .07, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20); m = iq / 2; ax.text(m.real, m.imag + .07, '$I_q$', color=RED, ha='center', va='center', fontsize=20); m = .72 * iq + .28 * i; ax.text(m.real + .04, m.imag + .04, '$I_d$', color=RED, va='center', fontsize=20); ax.text(i.real + .04, i.imag, '$I_a$', color=RED, va='center', fontsize=20); ax.text(*(xy(1.35 * u) + (.02, .05)), 'direction of $E_f$', color=BLUE, ha='right', va='bottom', fontsize=16)
    a = DE - 90; angle(ax, xy(iq), .3, -90, a); ax.text(iq.real + .07, iq.imag - .38, r'$\delta$', ha='center', va='center'); return f

@fig('EE362/B07_slip_test')
def slip_test():                     # field open, rotor 5 % away from synchronous speed, R = 0
    w = 2 * np.pi * 50; s = .05; t = np.linspace(0, .4, 6000); lam = np.exp(1j * (w * t - np.pi / 2)); r = np.exp(1j * (1 - s) * w * t) * np.exp(-1j * np.pi / 2); q = lam / r; i = (q.real / XD + 1j * q.imag / .65) * r; env = np.abs(i); f, (a, b) = plt.subplots(2, 1, figsize=(9, 6), sharex=True, gridspec_kw=dict(hspace=.14)); a.plot(t, np.exp(1j * w * t).real, color=BLUE, lw=1.4); b.plot(t, i.real, color=RED, lw=1.4); b.plot(t, env, color=INK, lw=1.4, ls=(0, (5, 4))); b.plot(t, -env, color=INK, lw=1.4, ls=(0, (5, 4))); print('env', env.min(), env.max())
    for x in (a, b): x.spines[['top', 'right', 'bottom']].set_visible(False); x.set_yticks([0]); x.set_xticks([]); x.set_xlim(0, .4)
    a.set_ylim(-1.8, 1.8); b.set_ylim(-1.8, 2.45); a.set_ylabel('$v_a$', color=BLUE, rotation=0, labelpad=14, fontsize=20); b.set_ylabel('$i_a$', color=RED, rotation=0, labelpad=14, fontsize=20); b.annotate('smallest: $V/X_d$', (.2, 1.0), (.2, 2.15), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1)); b.annotate('largest: $V/X_q$', (.3, 1.54), (.315, 2.15), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1)); a.text(.2, 1.35, 'constant amplitude, 50 Hz', ha='center', color=BLUE); b.set_xlabel('Time'); return f

@fig('EE362/B07_p_max')
def p_max():
    E = 1.3; g = .5 * (1 / XQ - 1 / XD); f, ax = plot(8.4, 5.6, r'Load angle $\delta$ (degrees)', '$P$ (pu)'); x = np.linspace(0, 180, 800); r = np.radians(x); p = E * np.sin(r) + g * np.sin(2 * r); ax.plot(x, E * np.sin(r), color=BLUE); ax.plot(x, p, color=RED); k = p.argmax(); print('max', x[k], p[k], 'slope', E + 2 * g); s = np.radians(np.array([0, 36])); ax.plot([0, 36], (E + 2 * g) * s, color=RED, lw=1.4, ls=(0, (5, 4))); ax.plot([0, 57], E * np.radians([0, 57]), color=BLUE, lw=1.4, ls=(0, (5, 4)))
    ax.plot([x[k], x[k]], [0, p[k]], color=GREY, lw=1.1, ls=(0, (4, 4))); ax.plot([90, 90], [0, E], color=GREY, lw=1.1, ls=(0, (4, 4))); ax.plot([x[k]], [p[k]], 'o', color=RED, ms=9, zorder=5); ax.plot([90], [E], 'o', color=BLUE, ms=9, zorder=5); ax.text(x[k] + 2, p[k] + .03, '1.44 at 68°', color=RED, va='bottom'); ax.text(100, 1.31, '1.30 at 90°', color=BLUE, va='bottom'); ax.text(130, .5, 'salient', color=RED, ha='right'); ax.text(152, .72, 'round', color=BLUE); ax.set_xticks(range(0, 181, 30)); ax.set_xlim(0, 180); ax.set_ylim(0, 1.65); return f
