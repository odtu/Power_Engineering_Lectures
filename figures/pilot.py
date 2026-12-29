from kit import *

@fig('EE462/single_phase_full_wave')
def thyr_bridge():
    d = circuit()
    for k, (x, names) in enumerate(((0, ('$T_1$', '$T_4$')), (2.6, ('$T_3$', '$T_2$')))):
        d += elm.SCR().at((x, 0)).up().length(2.8).label(names[1], loc='top', ofst=.2)
        d += elm.SCR().at((x, 2.8)).up().length(2.8).label(names[0], loc='top', ofst=.2)
    d += elm.Line().at((0, 5.6)).to((6, 5.6)); d += elm.Line().at((0, 0)).to((6, 0))
    d += source_i((6, 5.6), (6, 0), '$I_d$')
    d += elm.Dot().at((0, 3.2)); d += elm.Dot().at((2.6, 2.4))
    d += (w := elm.Line().at((-2.6, 3.2)).to((0, 3.2))); d += current(w, '$i_s$')
    d += elm.SourceSin().at((-2.6, .4)).to((-2.6, 3.2)).label('$v_s$', color=BLUE)
    d += elm.Line().at((-2.6, .4)).to((-1, .4)); d += elm.Line().at((-1, .4)).to((-1, 2.4)); d += elm.Line().at((-1, 2.4)).to((-.25, 2.4)); d += elm.Arc2(arrow=None, k=-.9).at((-.25, 2.4)).to((.25, 2.4)); d += elm.Line().at((.25, 2.4)).to((2.6, 2.4))
    pm(d, (4.6, 5), (4.6, .6), '$v_d$'); return d

@fig('EE464/park_transform', 'EE462/park_transform')
def park():
    f, ax = canvas(7, 5, (-3.2, 5.6), (-.8, 4.6)); t = np.radians(25)
    vec(ax, (0, 0), (5, 0), r'$\alpha$', off=(12, -4)); vec(ax, (0, 0), (0, 4), r'$\beta$', off=(12, 0)); vec(ax, (0, 0), (5 * np.cos(t), 5 * np.sin(t)), '$d$', RED, off=(10, 8)); vec(ax, (0, 0), (-4 * np.sin(t), 4 * np.cos(t)), '$q$', BLUE, off=(-10, 6)); angle(ax, (0, 0), 2.2, 0, 25, r'$\theta$', rl=2.6)
    return f

@fig('EE361/c_core2')
def c_core2():
    f, ax = canvas(9.5, 6, (-3.6, 11.6), (-.4, 7.4))
    solid(ax, [(0, 0), (6, 0), (6, 2.6), (4.6, 2.6), (4.6, 1.4), (1.4, 1.4), (1.4, 4.6), (4.6, 4.6), (4.6, 3.3), (6, 3.3), (6, 6), (0, 6)])
    ax.plot([.7, 5.3, 5.3], [.7, .7, 2.6], [5.3, 5.3, .7, .7], [3.3, 5.3, 5.3, .7], color=BLUE, ls=(0, (5, 4)), lw=2, zorder=2.15)
    ax.annotate('', (3.6, 5.3), (3.2, 5.3), arrowprops=dict(arrowstyle='-|>', color=BLUE, mutation_scale=18), zorder=4); ax.text(3, 5.62, r'$\Phi$', color=BLUE, ha='center', va='center', zorder=4)
    lo, hi = coil3d(ax, 0, 1.4, 1.75, 4.35, 7)
    for (x, y), s in ((lo, '\u2212'), (hi, '+')): ax.plot(x, y, 'o', mfc='white', mec=ORANGE, ms=9, mew=2, zorder=5); ax.text(x - .4, y, s, ha='center', va='center')
    ax.text(lo[0] - .4, (lo[1] + hi[1]) / 2, r'$\lambda$', ha='center', va='center'); vec(ax, (-1.35, hi[1] + .35), (-.35, hi[1] + .35), '$i$', RED, at=.5, off=(0, 13))
    ax.text(-2, 1.2, 'Winding,\n$N$ turns', ha='center', va='top')
    ax.annotate('', (4.35, 3.3), (4.35, 2.6), arrowprops=dict(arrowstyle='<->', color=INK, lw=1.3, shrinkA=0, shrinkB=0), zorder=5); ax.text(4.2, 2.95, 'Air gap\nlength $g$', ha='right', va='center', fontsize=15, zorder=5)
    note(ax, 'Mean core length $l_c$', (5.3, 4.9), (7.6, 5.6), ha='left', zorder=6); note(ax, 'Air gap: permeability $\\mu_0$,\narea $A_g$', (6.4, 3.1), (7.6, 3.5), ha='left', zorder=6); note(ax, 'Core: permeability $\\mu$,\narea $A_c$', (6.5, 1.4), (7.6, 1.3), ha='left', zorder=6)
    return f

@fig('EE464/inverter_unidirectional')
def inv_uni():
    d = circuit(); a = block(d, (0, 0), 2.4, 2.4, ''); b = block(d, (6, 0), 2.4, 2.4, '')
    d += elm.Diode().at((0, -.8)).to((0, .8)); d += elm.Label().at((0, -1.7)).label('Diode rectifier', halign='center'); d += elm.Label().at((6, -1.7)).label('Switch-mode inverter', halign='center')
    d += elm.Switch().at((6, -.8)).to((6, .8))
    for y in (.9, -.9): d += elm.Line().at((1.2, y)).to((4.8, y))
    d += elm.Capacitor().at((3, .9)).to((3, -.9)).label('$V_d$', loc='bottom', color=BLUE); arrow(d, (-3.4, 0), (-1.2, 0), label='60 Hz ac'); d += elm.Line().at((7.2, 0)).to((8.4, 0)); d += elm.Motor().at((8.4, 0)).right().length(1).label('AC motor', loc='bottom') ; return d
