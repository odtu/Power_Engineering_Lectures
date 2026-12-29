## 2. DC/AC Converters
An inverter converts DC into AC. The photo shows a string inverter of a solar installation: the panels give DC, the house and the grid need 50 Hz AC.

In a rectifier the grid voltage decides when the devices conduct. In an inverter there is no AC voltage to help, at least not in a motor drive. The switches must be turned on and off by a controller, and the AC waveform is built out of pieces of the DC voltage.

## 3. Block Diagram
This is the structure of most motor drives. A diode rectifier turns the 60 Hz mains into DC, a capacitor keeps the DC voltage $V_d$ stiff, and a switch-mode inverter makes a new AC voltage whose frequency and amplitude are both free. The speed of the motor follows that frequency.

Power can flow only from the grid to the motor, because diodes do not conduct backwards. If the motor brakes, its energy charges the capacitor and $V_d$ rises. Such drives need a braking resistor across the DC link, or they must brake slowly.

## 4. Block Diagram
Replace the diode rectifier by a second switch-mode converter and power can flow both ways. The machine-side converter controls the motor, the grid-side converter controls the DC voltage and the grid current.

- **Back-to-back converter** and **active front end** are names of this arrangement and of its grid side.
- Braking energy goes back to the grid. Cranes, lifts, trains and wind turbines use this.
- The grid current is close to a sine wave, with a power factor that can be chosen.

The price is six more controlled switches, a filter on the grid side and higher switching losses.

## 5. Single Leg Inverter
One leg has two switches in series across $V_d$, each with an anti-parallel diode. The output is the midpoint $A$.

- $T_{A+}$ on: $A$ is connected to the positive rail, $v_{AN}=V_d$ and $v_{Ao}=+V_d/2$.
- $T_{A-}$ on: $v_{AN}=0$ and $v_{Ao}=-V_d/2$.

The voltage depends only on which switch is on, not on the direction of $i_o$. If $i_o$ is positive while $T_{A+}$ is on, the switch carries it; if $i_o$ is negative, $D_{A+}$ does. Both switches must never be on together, because that short-circuits the DC link. Two legs make a full bridge and three legs make a three-phase inverter.

## 6. PWM Generation
PWM switches at a high frequency and changes the width of the pulses, so that the average over each switching period follows a slow sine wave. In sinusoidal PWM the widths come from comparing a sine wave with a triangle.

Other methods (six-step, hysteresis, third harmonic injection, space vector PWM) come in later lectures. They differ in harmonics, in the use of the DC voltage and in the number of switchings.

## 7. Sinusoidal PWM (SPWM)
Two signals are compared. The slow one, the sine wave, is the voltage we want: its frequency $f_1$ and its amplitude are commands. The fast one, the triangular carrier, has a fixed amplitude and the switching frequency $f_s$.

Within one carrier period the sine wave hardly changes. A high value of the sine lies above the triangle for a large part of that period, a low value for a small part. Because the sides of the triangle are straight lines, this part is exactly proportional to the value of the sine.

## 8. Sinusoidal PWM
The comparator output is high while the sine is above the triangle. Near the positive peak of the sine the pulses are wide, near the zero crossing they last half of the period, near the negative peak they are narrow.

The duty ratio follows the sine:

$$D(t)=\frac{1}{2}\left(1+\frac{v_{control}(t)}{\hat V_{tri}}\right)$$

A low-pass filter, or the inductance of a motor, removes the pulses and leaves the average, which is the sine wave.

## 9. Sinusoidal PWM
The circuit is one comparator. The sine goes to its positive input, the triangle to its negative input, and the output is the gate signal of the upper switch. A logic NOT gate with some dead time gives the signal of the lower switch.

Today a microcontroller does the same with numbers: a counter that counts up and down is the triangle, and a compare register holds the sine value. The principle has not changed.

## 10. PWM in one leg inverter
The same comparison drives one inverter leg:

- $v_{control}>v_{tri}$: $T_{A+}$ is on and $v_{Ao}=+V_d/2$.
- $v_{control}<v_{tri}$: $T_{A-}$ is on and $v_{Ao}=-V_d/2$.

The output has only these two values. The dashed curve is its fundamental component $(v_{Ao})_1$, which has the shape of $v_{control}$. The dashed vertical lines show that every crossing of the two upper curves is one switching instant below. The wave is measured from the midpoint $o$ of the DC link; seen from $N$ it is the same wave shifted up by $V_d/2$.

## 11. Some Definitions
The frequency modulation ratio tells how many switching periods fit into one period of the output:

$$m_f=\frac{f_s}{f_1}$$

The carrier frequency $f_s$ sets the switching losses, the ripple and the size of the filter. The control wave sets $f_1$, the frequency of the load. In a motor drive $f_1$ changes with the speed, so with a constant $f_s$ the ratio $m_f$ changes as well.

## 12. What is m_f for this case?
Count the peaks of the triangle within one period of the sine wave: there are 15, so $m_f=15$. For a 50 Hz output the switching frequency would be $15\cdot 50=750$ Hz.

You can also count the pulses of $v_{Ao}$. In the linear region each carrier period gives exactly one pulse.

## 13. m_f selection
A high $m_f$ moves the harmonics far away from the fundamental, so a small filter or the motor inductance removes them. The example: $m_f=2000/50=40$.

- **Click 2.** Every switching costs energy. In converters of megawatts the devices are slow and lossy, so $f_s$ stays at some hundred hertz and $m_f$ is small.
- **Click 3.** Currents at $f_s$ and its multiples make the machine and the inductors vibrate. Frequencies between about 1 and 10 kHz are the most annoying ones, so either stay below or go above the audible range (about 20 kHz). The link lets you hear these tones.
- **Click 4.** With a large $m_f$ the carrier need not be synchronised to the sine, because the subharmonics are then very small.

## 14. Synchronous PWM
In synchronous PWM $m_f$ is an integer. Every output period contains the same pulses, so the waveform repeats exactly with $f_1$ and only multiples of $f_1$ exist in the spectrum.

If $m_f$ is not an integer, the pulse pattern shifts slowly from period to period. The waveform then repeats with a lower frequency than $f_1$, and components below $f_1$ appear: subharmonics. They are small, but the impedance of an inductive load is low at low frequency, so they can cause large currents in motors.

## 15. m_f selection
For $m_f<21$ the sidebands of the carrier lie close to the fundamental, and subharmonics of asynchronous PWM are no longer negligible. So the carrier must be locked to the sine, and $f_s$ has to change together with $f_1$ in a variable speed drive.

$m_f$ should also be odd: the waveform then has half-wave symmetry and no even harmonics. A few slides later this is shown in detail. In three-phase inverters a multiple of 3 is best, for example 9, 15 or 21.

## 16. Some Definitions
The amplitude modulation ratio compares the peaks of the two waves:

$$m_a=\frac{\hat V_{control}}{\hat V_{tri}}$$

The triangle amplitude normally stays constant, so $m_a$ is the command for the output voltage. For $m_a\le 1$ every carrier period has a crossing and one pulse: this is the linear region. For $m_a>1$ the sine leaves the triangle near its peaks, pulses disappear there, and the output no longer follows the command proportionally.

## 17. Linear Region
Over one switching period the average of $v_{Ao}$ is

$$V_{Ao}=\frac{v_{control}}{\hat V_{tri}}\,\frac{V_d}{2}\qquad (|v_{control}|\le\hat V_{tri})$$

Insert $v_{control}=\hat V_{control}\sin\omega_1 t$ and the peak of the fundamental is $\hat V_{Ao1}=m_a V_d/2$. With $V_d=400$ V and $m_a=0.8$ it is 160 V.

**Last click.** The harmonics follow Bessel functions of $m_a$, not straight lines. The component at $m_f$ even grows when $m_a$ becomes smaller. The reason is simple: the rms value of $v_{Ao}$ is always $V_d/2$, so what the fundamental loses goes into the harmonics.

## 18. PWM Harmonics
The spectrum of $v_{Ao}$ for $m_a=0.8$ and $m_f=15$. The first bar is the wanted voltage with the height $m_a=0.8$. There is nothing until the neighbourhood of $m_f$. Then come groups around $m_f$, $2m_f$, $3m_f$: these are the sidebands.

The order of the harmonics is $h=j\,m_f\pm k$. For odd $j$ only even $k$ exist ($m_f$, $m_f\pm 2$, …), for even $j$ only odd $k$ ($2m_f\pm 1$, …). With $f_1=50$ Hz the largest one lies at $15\cdot 50=750$ Hz. It is as large as the fundamental, but the load inductance has 15 times the reactance there.

## 19. PWM Harmonics
The table gives the amplitudes relative to $V_d/2$ for any large $m_f$. Choose the column of $m_a$ and read the row of the harmonic.

**Example:** $V_d=300$ V, $m_a=0.8$, $m_f=39$, $f_1=50$ Hz.

- Fundamental: $0.8\cdot 150=120$ V peak
- $h=39$ (1950 Hz): $0.818\cdot 150=122.7$ V
- $h=37$ and $41$: $0.220\cdot 150=33$ V
- $h=77$ and $79$: $0.314\cdot 150=47.1$ V

The numbers are $\frac{4}{j\pi}\left|J_k\!\left(j\frac{\pi}{2}m_a\right)\right|$ with the Bessel function $J_k$. They do not depend on $m_f$ as long as $m_f\ge 9$ or so. The title links to a plot of the sum of these components: it looks like the PWM waveform again.

## 20. PWM Harmonics
With an odd integer $m_f$, and the carrier passing through zero together with the sine, the PWM waveform has two symmetries.

- **Odd symmetry**, $f(-t)=-f(t)$: only sine terms exist, so all harmonics are in phase or in antiphase with the fundamental.
- **Half-wave symmetry**, $f(t)=-f(t+T/2)$: the negative half is the mirror image of the positive half. All even harmonics cancel.

Test it with $m_f=15$: half a period contains 7.5 carrier periods, so the carrier has the opposite sign half a period later, just like the sine. With an even $m_f$ the carrier would have the same sign, and the symmetry would be lost.

## 21. Sine-triangle PWM, live
Move $m_a$ from 0.1 to 1 and watch the blue bar grow in proportion while the bar at $m_f$ shrinks. The information line gives the exact fundamental and the total harmonic distortion of the voltage.

- Change $m_f$: the groups of bars move, their heights stay the same.
- Raise $m_a$ above 1: pulses vanish around the peak and bars at 3, 5 and 7 appear. For $m_f=15$ the output becomes a pure square wave at $m_a=3.24$.
- Switch to the unipolar bridge: the group at $m_f$ disappears. This is explained later in the lecture.

## 22. Over-modulation in SPWM
When $m_a>1$ the sine is above the triangle for several carrier periods. The upper switch then stays on all this time, and the output stays at its maximum. The controller asks for more voltage, but a duty ratio cannot exceed 1.

Near the zero crossings the sine is still inside the triangle, so the pulses remain there. The average waveform is a sine with cut peaks.

## 23. Over-modulation in SPWM
For $m_a=2.5$ and $m_f=15$ the fundamental is $1.234\cdot V_d/2$, more than the 1.0 of the linear region. The gain has a price: the third harmonic is 0.32, the fifth 0.13, and so on.

These low orders are a problem, because a filter cannot remove 150 Hz without affecting 50 Hz. In the linear region the lowest harmonics were near $m_f$. Overmodulation is therefore used only when voltage is more important than quality, for example in motor drives at high speed.

## 24. Over-modulation in SPWM
If the control voltage is raised further, all the pulses disappear and only one switching per half period is left. The output is a square wave of $\pm V_d/2$.

This is the worst case for harmonics, but it gives the largest possible fundamental and the smallest number of switchings: each switch turns on and off once per output period. The amplitude can no longer be controlled by the inverter, only by $V_d$.

## 25. Over-modulation in SPWM
A square wave contains all odd harmonics, and each one falls with $1/h$. Relative to $V_d/2$: fundamental 1.273, third 0.424, fifth 0.255, seventh 0.182.

The third harmonic is exactly one third of the fundamental. There are no even harmonics, because the negative half mirrors the positive one.

## 26. Over-modulation in SPWM
The Fourier series of a square wave with the amplitude $V_d/2$ gives

$$\hat V_{Ao1}=\frac{2}{\pi}\int_0^{\pi}\frac{V_d}{2}\sin\theta\,d\theta=\frac{4}{\pi}\,\frac{V_d}{2}=1.273\,\frac{V_d}{2}$$

It may look strange that the fundamental is higher than the wave itself. The harmonics subtract from it at the peak: $1.273-0.424+0.255-\dots=1$.

Every harmonic is $\hat V_{Aoh}=\hat V_{Ao1}/h$ for odd $h$. The square wave gives 27 % more fundamental than SPWM at $m_a=1$.

## 27. Over-modulation Index Variation
The curve shows the fundamental against the command $m_a$.

- **Linear**, $m_a\le 1$: the output is proportional to the command.
- **Overmodulation**: the curve flattens, more command gives little more voltage. It has small corners because pulses disappear one after the other.
- **Square wave**: constant at $4/\pi=1.273$.

The border 3.24 belongs to $m_f=15$. The first positive peak of the carrier lies at $\omega_1t=270°/15=18°$. The last pulse is lost when the sine exceeds the carrier there: $m_a\sin 18°=1$, so $m_a=3.24$. For a larger $m_f$ this border is higher.

## 28. Single-Phase Half-Bridge Inverter
The half bridge is one leg plus a DC link with two capacitors. The load is connected between $A$ and the midpoint $o$, so it sees $\pm V_d/2$.

The load current returns to the point between the capacitors. A DC component would charge one capacitor and discharge the other until the midpoint drifted away from $V_d/2$. In steady state this corrects itself: no DC current can flow through capacitors. The AC current still moves the midpoint a little, so the capacitors must be large enough for the lowest output frequency.

## 29. Single-Phase Full-Bridge Inverter
Two legs share the DC link and the load is connected between $A$ and $B$: $v_o=v_{Ao}-v_{Bo}$. With one leg high and the other low, the whole DC voltage is across the load.

For the same $V_d$ the full bridge gives twice the voltage of the half bridge. For the same power the current is then half, which matters at high power. The midpoint $o$ is not needed any more; it stays in the drawing as a reference for the calculation.

## 30. Bipolar PWM
In bipolar PWM the bridge works with diagonal pairs. $T_{A+}$ and $T_{B-}$ switch together, $T_{A-}$ and $T_{B+}$ are their complement.

- First pair on: $v_o=+V_d$
- Second pair on: $v_o=-V_d$

There is no zero state, so the voltage jumps by $2V_d$ at each switching. One comparator is enough for the whole bridge. The same scheme was used in the full-bridge DC-DC converter; now the control voltage is a sine instead of a constant.

## 31. Bi-polar Voltage Switching
This is one carrier period with a constant $v_{control}$, as in the DC-DC converter. While $v_{control}>v_{tri}$, $T_{A+}$ and $T_{B-}$ are on and $v_{AN}=V_d$, $v_{BN}=0$. Otherwise the legs exchange their roles.

$t_1$ is the time from the zero crossing of the triangle to the crossing with $v_{control}$. The straight side of the triangle rises from 0 to $\hat V_{tri}$ in $T_s/4$, so

$$t_1=\frac{v_{control}}{\hat V_{tri}}\,\frac{T_s}{4}$$

The first pair is on for $2t_1+T_s/2$, so its duty ratio is $D=\frac{1}{2}\left(1+\frac{v_{control}}{\hat V_{tri}}\right)$.

## 32. Bi-polar Voltage Switching
Subtract the two leg voltages: $v_o=v_{AN}-v_{BN}$ switches between $+V_d$ and $-V_d$. Its average is

$$V_o=(2D-1)V_d=\frac{v_{control}}{\hat V_{tri}}V_d$$

The average is proportional to the control voltage and can be positive or negative. For an inverter we let $v_{control}$ follow a sine wave that is slow compared with $f_s$. Then this result holds in each switching period and the average becomes a sine wave.

## 33. Bi-polar PWM
Bipolar PWM with a sine wave. It looks the same as the waveform of one leg, only the levels are $\pm V_d$ instead of $\pm V_d/2$. The dashed curve $v_{o1}$ is the fundamental.

Look at the positive half period: even at the peak of the sine there are short pulses of $-V_d$. For a short time in each period, energy flows from the load back to the source. This is the origin of the large ripple of the bipolar method.

## 34. Bi-polar PWM
All results of the single leg hold with $V_d$ in place of $V_d/2$, because $v_o=2v_{Ao}$.

- Linear region: $\hat V_{o1}=m_aV_d$ for $m_a\le 1$
- Overmodulation: between $V_d$ and $\frac{4}{\pi}V_d=1.273V_d$

**Example:** with $V_d=350$ V the largest linear output is 350 V peak, or 247 V rms. That is enough for a 230 V supply, with a small reserve.

## 35. Bi-polar PWM
The shape of $v_o$ is the same as that of $v_{Ao}$, so the relative spectrum is the same: groups around $m_f$, $2m_f$, $3m_f$. For the bridge read the vertical axis as $\hat V_{oh}/V_d$; the axis of the figure is written for a single leg.

Two legs did not improve the harmonics here, because both legs carry the same information. Leg $B$ is only the inverse of leg $A$. The unipolar method uses the second leg better.

## 36. Unipolar PWM
Now each leg has its own comparison. Leg $A$ uses $v_{control}$, leg $B$ uses $-v_{control}$, both with the same triangle. The bridge has four states:

- $T_{A+},T_{B-}$ on: $v_o=V_d$
- $T_{A-},T_{B+}$ on: $v_o=-V_d$
- $T_{A+},T_{B+}$ on, or $T_{A-},T_{B-}$ on: $v_o=0$

In a zero state the load is short-circuited through one rail. The current circulates through one switch and one diode, and the source delivers nothing.

## 37. Uni-polar Voltage Switching
With a constant $v_{control}$: leg $A$ is high while $v_{control}>v_{tri}$, leg $B$ is high while $-v_{control}>v_{tri}$. The pulses of the legs have different widths, but both are centred on the lower peak of the triangle.

Leg $A$ has the duty ratio $D_A=\frac{1}{2}\left(1+\frac{v_{control}}{\hat V_{tri}}\right)$ and leg $B$ has $D_B=1-D_A$.

## 38. Uni-polar Voltage Switching
The difference $v_{AN}-v_{BN}$ has two pulses in each carrier period, although each switch turns on only once. The output frequency is $2f_s$ without extra switching loss.

The output changes between 0 and $V_d$, not between $+V_d$ and $-V_d$. The average is the same as in the bipolar case, $V_o=(2D_A-1)V_d$. Half the voltage step and twice the frequency give a much smaller current ripple.

## 39. Uni-polar PWM Sine Output
The sine version needs two control waves, $v_{control}$ (red) and $-v_{control}$ (blue), against one triangle.

- $v_{control}>v_{tri}$: $T_{A+}$ is on and $v_{AN}=V_d$.
- $-v_{control}>v_{tri}$: $T_{B+}$ is on and $v_{BN}=V_d$.

In the first half period leg $A$ has wide pulses and leg $B$ narrow ones; in the second half they change places. Both legs contain the same carrier component with the same phase, which will cancel in the difference.

## 40. Uni-polar PWM Sine Output
In the positive half period $v_o$ switches between 0 and $+V_d$, in the negative half between 0 and $-V_d$. This explains the name unipolar: within a half period there is only one polarity.

The waveform is already closer to a sine wave than the bipolar one. Count the pulses: with $m_f=12$ there are about 12 in each half period, twice as many as the carrier frequency would suggest.

## 41. Uni-polar PWM Harmonics
The groups around $m_f$ and $3m_f$ are gone. The first harmonics are $2m_f\pm 1$ and $2m_f\pm 3$, with the same heights as in the table of the single leg.

Why: the carrier components of $v_{AN}$ and $v_{BN}$ at $m_f$ are equal in amplitude and phase, so they cancel in $v_{AN}-v_{BN}$. The same happens to all sidebands of odd multiples of $m_f$. The fundamentals are in antiphase, so they add.

A filter designed for the double frequency can be much smaller.

## 42. Harmonics Comparison
The tables give peak values relative to $V_{dc}$. Compare the column $m_a=0.8$:

- Bipolar: 0.82 at $m_f$ and 0.22 at $m_f\pm 2$
- Unipolar: nothing at $m_f$, 0.31 at $2m_f\pm 1$ and 0.14 at $2m_f\pm 3$

The fundamental is the same in both. The unipolar harmonics are smaller, and at twice the frequency the impedance of an inductive load is twice as large. At low $m_a$ the difference is greater still: for $m_a=0.1$ the bipolar component at $m_f$ is 1.27, more than ten times the fundamental.

## 43. Full-bridge PWM, live
Follow the current through the bridge. Green marks a switch that carries the load current, purple a diode. The bars on the right show the harmonics.

- Switch between bipolar and unipolar with the same $m_a$ and $m_f$: the bars at $m_f$ appear and disappear.
- In unipolar mode look for the zero states: the current circulates in the upper or in the lower rail and $i_d$ is zero.
- Look at the time just after the zero crossing of the voltage. The current still flows in the old direction, so diodes conduct and energy returns to the source.
- Add dead time and see how the fundamental falls.

## 44. Inverter Connected to R-L Load
This is a circuit simulation model of a full bridge with a series R-L load. S1 and S2 get the signal Cont12, S3 and S4 get Cont34: this is bipolar PWM with $m_f=21$, $m_a=0.8$ and $f=60$ Hz.

Each switch has a series diode, so it carries current in one direction only, like a real transistor. D1 to D4 are the anti-parallel diodes for the reverse current.

At 60 Hz the load has $\omega L=7.54\ \Omega$ and $Z=12.52\ \Omega$. At the 21st harmonic $\omega L$ is $158\ \Omega$. The load is its own filter.

## 45. Inverter Connected to R-L Load
The voltage jumps between $\pm100$ V, but the current is almost a sine wave. In each pulse of $+100$ V the current rises, in each pulse of $-100$ V it falls. The drawing shows ten times the current, so the peak of the fundamental, $0.9\cdot 100/12.52=7.2$ A, appears at 72.

The current lags the voltage by $\arctan(7.54/10)=37°$, about 1.7 ms. At the start of the period the voltage average is already positive while the current is still negative: diodes conduct and energy goes back to the source.

## 46. Inverter Connected to R-L Load
The same circuit with $m_f=41$ in place of 21. The fundamental is unchanged, the ripple is about half: the harmonic distortion of the current falls from 7.5 % to 3.8 %.

The harmonic voltages have the same size as before, but they lie at twice the frequency, where the inductance has twice the reactance. The price is twice the number of switchings and so about twice the switching loss.

## 47. Inverter Connected to R-L Load
Unipolar PWM with only $m_f=10$. The distortion of the current is 4.3 %, less than bipolar with $m_f=21$ (7.5 %), although each switch turns on only half as often.

Near the zero crossing of the voltage there is a long interval with $v_o=0$. The current decays there slowly with the time constant $L/R=2$ ms, because no voltage forces it down. The current is again drawn ten times larger.

## 48. Load current with PWM, live
These are the waveforms of the same bridge, with sliders. The load here is $1\ \Omega$ and 1 mH.

- Raise $m_f$ and watch the ripple of $i_o$ shrink while the fundamental stays.
- Change from unipolar to bipolar at the same $m_f$: the ripple grows several times.
- Set $m_a$ above 1 and find the interval without switching at the peak.

At any instant check the slope: $L\,di_o/dt=v_o-R\,i_o$. The current rises only when $v_o$ is larger than $R\,i_o$.

## 49. Sinusoidal Generation by Voltage Shift
PWM is not the only way to control the voltage. The square wave has the lowest number of switchings, but its amplitude is fixed by $V_d$.

The idea of this section: keep one switching per half period, but add intervals with zero output between the positive and the negative blocks. The width of these intervals controls the fundamental. The method is used where switching must be slow, and in the phase-shifted full-bridge DC-DC converter.

## 50. Sinusoidal Generation by Voltage Shift
Both legs produce square waves with 50 % duty ratio. Leg $B$ is shifted against leg $A$. During the angle $\alpha$ both are high at the same time.

While they overlap, both ends of the load are at the positive rail and $v_o=0$. The same happens half a period later at the negative rail. With $\alpha=0$ the legs are exactly in antiphase and the output is a full square wave. With $\alpha=180°$ they are in phase and the output is zero.

## 51. Sinusoidal Generation by Voltage Shift
The difference $v_{AN}-v_{BN}$ has blocks of the width $180°-\alpha$. With $\beta=90°-\alpha/2$, half of the block width, the Fourier integral from the centre of the block gives

$$\hat V_{oh}=\frac{2}{\pi}\int_{-\beta}^{\beta}V_d\cos h\theta\,d\theta=\frac{4}{\pi}\frac{V_d}{h}\sin h\beta$$

For the fundamental $\hat V_{o1}=\frac{4}{\pi}V_d\cos\frac{\alpha}{2}$. The voltage is now controlled by the phase shift alone, at a constant $V_d$ and with one switching per half period.

## 52. Sinusoidal Generation by Voltage Shift
The curves are $|\cos(h\alpha/2)|/h$, relative to the fundamental of the full square wave.

- The third harmonic is zero at $\alpha=60°$. The block is then $120°$ wide and contains no 3rd, 9th, 15th harmonic. The fundamental is still 87 %.
- The fifth is zero at 36°, the seventh at 25.7°.
- The distortion is 48 % at $\alpha=0$ and has its minimum of 29 % at $\alpha\approx 46°$. For large $\alpha$ the fundamental falls faster than the harmonics and the distortion grows.

One angle can remove one harmonic. With more switching angles per period, more harmonics can be removed: this is selective harmonic elimination, SHE.

## 53. Voltage cancellation, live
Move $\alpha$ and compare the coloured bars with the grey ones of the full square wave.

- At $\alpha=60°$ the bars 3 and 9 vanish.
- At $\alpha=36°$ bar 5 vanishes, at $26°$ bar 7 almost does.
- Beyond about $140°$ the fundamental is small and the third harmonic is of similar size.

The line below names the two switches that are on. In the zero intervals both upper or both lower switches conduct.

## 54. Example 8.8 (Hart-Power Electronics)
**Voltage.** Bipolar PWM in the linear region: $\hat V_1=m_aV_{dc}=0.8\cdot 100=80$ V, that is 56.6 V rms.

**Impedance at 60 Hz.**
$$Z_1=\sqrt{10^2+(2\pi\,60\cdot 0.02)^2}=\sqrt{10^2+7.54^2}=12.52\ \Omega$$

**Current.** $\hat I_1=80/12.52=6.39$ A, 4.52 A rms. It lags the voltage by $\arctan(7.54/10)=37°$:

$$i_1(t)=6.39\sin(377t-37°)\ \text{A}$$

## 55. Example 8.8 (Hart-Power Electronics)
Each harmonic is an independent source, so the powers in the resistor add: $P=\sum I_{n,rms}^2R$. From the table for $m_a=0.8$: $V_{21}=0.818\cdot 100=81.8$ V and $V_{19}=V_{23}=22$ V.

The voltage at $n=21$ is as large as the fundamental, but the impedance is $158.7\ \Omega$, so the current is only 0.52 A.

$$P\approx 204.0+0.1+1.3+0.1=205.5\ \text{W}$$

The harmonics give less than 1 % of the power. The average source current is $205.5/100=2.06$ A for ideal switches.

## 56. Example 8.8 (Hart-Power Electronics)
Use the rms currents of the table:

$$THD_I=\frac{\sqrt{0.11^2+0.36^2+0.09^2}}{4.52}=0.087=8.7\ \%$$

The voltage of the same inverter has a distortion of about 146 %. The inductance of 20 mH turns it into a current with less than 9 %. With a purely resistive load the current would have the distortion of the voltage. The link plots the sum of the four current components, and you can see the ripple on the sine wave.
