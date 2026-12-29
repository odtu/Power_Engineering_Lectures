## 2. DC/AC Converters
An inverter converts DC into AC. The photo shows a string inverter of a solar installation: the panels give DC, the house and the grid need 50 Hz AC.

In a rectifier the grid voltage decides when the devices conduct. In an inverter there is no AC voltage to help, at least not in a motor drive. The switches must be turned on and off by a controller, and the AC waveform is built out of pieces of the DC voltage.

## 3. Block Diagram
This is the structure of most motor drives. The figure shows the circuit and, below each part, its waveform.

- **Diode rectifier:** at any moment the phase with the highest voltage feeds the upper rail and the phase with the lowest voltage takes the current back. Phase $a$ is connected only part of the time, so its current consists of two humps per half cycle.
- **DC link:** the capacitor keeps $V_d$ stiff. From a 400 V grid $V_d$ is about 540 V.
- **Inverter:** six switches make the line voltage $v_{AB}$ from pulses of the height $V_d$. The black curve is the fundamental. Its frequency and amplitude are free, and the speed of the motor follows the frequency.

Power can flow only from the grid to the motor, because diodes do not conduct backwards. If the motor brakes, its energy charges the capacitor and $V_d$ rises. Such drives need a braking resistor across the DC link, or they must brake slowly.

## 4. Block Diagram
Replace the diode rectifier by a second bridge with six switches and power can flow both ways. The machine-side converter controls the motor. The grid-side converter controls the DC voltage and the grid current. It needs an inductor in each phase, because it switches the pulses of its legs against the sine voltage of the grid.

**Click 1** shows the circuit and the waveforms. The grid current is a sine wave. While the motor drives the load, $i_a$ is in phase with $v_a$. While it brakes, $i_a$ is reversed and the energy goes back to the grid.

- **Back-to-back converter** and **active front end** are names of this arrangement and of its grid side.
- Cranes, lifts, trains and wind turbines use it.

The price is six more controlled switches, a filter on the grid side and higher switching losses.

## 5. Single Leg Inverter
One leg has two switches in series across $V_d$, each with an anti-parallel diode. The output is the midpoint $A$.

- $T_{A+}$ on: $A$ is connected to the positive rail, $v_{AN}=V_d$ and $v_{Ao}=+V_d/2$.
- $T_{A-}$ on: $v_{AN}=0$ and $v_{Ao}=-V_d/2$.

The voltage depends only on which switch is on, not on the direction of $i_o$. If $i_o$ is positive while $T_{A+}$ is on, the switch carries it; if $i_o$ is negative, $D_{A+}$ does. Both switches must never be on together, because that short-circuits the DC link. Two legs make a full bridge and three legs make a three-phase inverter.

## 6. PWM Generation
The upper figure is the voltage of one inverter leg. It has only two values, $+V_d/2$ and $-V_d/2$. The switching frequency is fixed, but the width of the pulses changes.

The lower figure takes the average over each switching period. Between the two dashed lines the leg is at $+V_d/2$ most of the time, so the average there is high. The averages follow the wanted sine wave step by step. With more pulses the steps become finer.

**Click 1:** in sinusoidal PWM the widths come from the comparison of a sine wave with a triangle. Other methods (six-step, hysteresis, third harmonic injection, space vector PWM) come in later lectures. They differ in harmonics, in the use of the DC voltage and in the number of switchings.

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

**Figure.** The blue sine is the same in both rows. Above, 9 carrier periods fit into one period of the output, below 21. The distance between two peaks of the triangle is $1/f_s$, the length of the whole sine wave is $1/f_1$. Each carrier period will give one pulse, so with $m_f=21$ the output has more than twice as many pulses to form the same sine wave.

## 12. What is m_f for this case?
Count the peaks of the triangle within one period of the sine wave: there are 15, so $m_f=15$. For a 50 Hz output the switching frequency would be $15\cdot 50=750$ Hz.

You can also count the pulses of $v_{Ao}$. In the linear region each carrier period gives exactly one pulse.

## 13. m_f selection
A high $m_f$ moves the harmonics far away from the fundamental, so a small filter or the motor inductance removes them. The example: $m_f=2000/50=40$.

- **Click 2.** Every switching costs energy. In converters of megawatts the devices are slow and lossy, so $f_s$ stays at some hundred hertz and $m_f$ is small.
- **Click 3.** Currents at $f_s$ and its multiples make the machine and the inductors vibrate. Frequencies between about 1 and 10 kHz are the most annoying ones, so either stay below or go above the audible range (about 20 kHz). The link lets you hear these tones.
- **Click 4.** With a large $m_f$ the carrier need not be synchronised to the sine, because the subharmonics are then very small.

**Figure.** Both axes are logarithmic and everything is relative to the example of 2 kHz. The current ripple is proportional to $1/f_s$, because the reactance of the load grows with the frequency. The switching loss is proportional to $f_s$, because every switching costs the same energy. At 10 kHz the ripple is five times smaller and the switching loss five times larger. The orange band marks the frequencies that disturb most. The names at the bottom give the usual range of each kind of converter; they are typical, not limits.

## 14. Synchronous PWM
In synchronous PWM $m_f$ is an integer. Every output period contains the same pulses, so the waveform repeats exactly with $f_1$ and only multiples of $f_1$ exist in the spectrum.

If $m_f$ is not an integer, the pulse pattern shifts slowly from period to period. The waveform then repeats with a lower frequency than $f_1$, and components below $f_1$ appear: subharmonics. They are small, but the impedance of an inductive load is low at low frequency, so they can cause large currents in motors.

## 15. m_f selection
For $m_f<21$ the sidebands of the carrier lie close to the fundamental, and subharmonics of asynchronous PWM are no longer negligible. So the carrier must be locked to the sine, and $f_s$ has to change together with $f_1$ in a variable speed drive.

$m_f$ should also be odd: the waveform then has half-wave symmetry and no even harmonics. A few slides later this is shown in detail. In three-phase inverters a multiple of 3 is best, for example 9, 15 or 21.

**Figure.** The load current over five output periods and the spectrum of the leg voltage, calculated for $m_a=1.1$ and a load with $R=0.2\,\omega L$. With $m_f=5$ every period is the same and the spectrum has only odd whole orders. With $m_f=4.6$ each period looks different, and lines appear at orders such as 2.6 and 6.6.

The red bar is a subharmonic at $0.6f_1$. It has 5 % of $V_d/2$. The reactance of the load is lower there than at $f_1$, so in the current it reaches 8 % of the fundamental. The size depends strongly on $m_f$ and $m_a$: for $m_a=0.8$ and $m_f=8.6$ it is below 0.01 %. This is why asynchronous PWM is acceptable for large $m_f$, but not for small $m_f$ near or above $m_a=1$.

## 16. Some Definitions
The amplitude modulation ratio compares the peaks of the two waves:

$$m_a=\frac{\hat V_{control}}{\hat V_{tri}}$$

The triangle amplitude normally stays constant, so $m_a$ is the command for the output voltage. For $m_a\le 1$ every carrier period has a crossing and one pulse: this is the linear region. For $m_a>1$ the sine leaves the triangle near its peaks, pulses disappear there, and the output no longer follows the command proportionally.

**Figure.** Three references with the same carrier ($m_f=15$), and the output below each one. For $m_a=0.4$ all pulses have nearly the same width, so the output is small. For $m_a=1$ the width changes over the full range: at the peaks the pulses become very narrow. For $m_a=1.5$ the pulses near the peaks are gone and the switch stays on.

## 17. Linear Region
Over one switching period the average of $v_{Ao}$ is

$$V_{Ao}=\frac{v_{control}}{\hat V_{tri}}\,\frac{V_d}{2}\qquad (|v_{control}|\le\hat V_{tri})$$

Insert $v_{control}=\hat V_{control}\sin\omega_1 t$ and the peak of the fundamental is $\hat V_{Ao1}=m_a V_d/2$. With $V_d=400$ V and $m_a=0.8$ it is 160 V.

**Last click.** The harmonics follow Bessel functions of $m_a$, not straight lines. The component at $m_f$ even grows when $m_a$ becomes smaller. The reason is simple: the rms value of $v_{Ao}$ is always $V_d/2$, so what the fundamental loses goes into the harmonics.

**Figure.** Only the blue line is straight. The red curve is the component at $m_f$: at $m_a=0$ the output is a square wave at the carrier frequency, so it starts at $4/\pi=1.27$. The orange group at $2m_f\pm1$ rises first and falls again. The curves are the formula behind the table two slides later; you can read the same numbers here.

## 18. Linear Region: Average over One Carrier Period
This is the proof of the formula on the slide before. Look at one carrier period, so short that the sine hardly moves. The switch is on while the triangle is below $v_{control}$.

The whole triangle has the height $2\hat V_{tri}$ and the base $T_s$. The red part has the same angles and the height $v_{control}+\hat V_{tri}$. In similar triangles the bases have the same ratio as the heights: this gives $T_{on}/T_s$.

**Click 1.** The average is the area of the pulse divided by $T_s$: $+V_d/2$ for the time $T_{on}$, $-V_d/2$ for the rest.

**Click 2.** Insert the first line. The constants cancel and a straight line through zero remains. Test it: $v_{control}=\hat V_{tri}$ gives $+V_d/2$, $v_{control}=0$ gives 0. The figure is drawn for $v_{control}=0.5\,\hat V_{tri}$, so the switch is on for 75 % of the time and the average is half of $V_d/2$.

**Click 3.** The average follows the sine from period to period, so it is a sine wave with the peak $m_aV_d/2$. The straight sides of the triangle are the reason that no distortion appears. The assumption is a large $m_f$, but for sine-triangle PWM the fundamental follows this formula closely even for $m_f$ around 9.

## 19. PWM Harmonics
The spectrum of $v_{Ao}$ for $m_a=0.8$ and $m_f=15$. The first bar is the wanted voltage with the height $m_a=0.8$. There is nothing until the neighbourhood of $m_f$. Then come groups around $m_f$, $2m_f$, $3m_f$: these are the sidebands.

The order of the harmonics is $h=j\,m_f\pm k$. For odd $j$ only even $k$ exist ($m_f$, $m_f\pm 2$, …), for even $j$ only odd $k$ ($2m_f\pm 1$, …). With $f_1=50$ Hz the largest one lies at $15\cdot 50=750$ Hz. It is as large as the fundamental, but the load inductance has 15 times the reactance there.

## 20. PWM Harmonics
The table gives the amplitudes relative to $V_d/2$ for any large $m_f$. Choose the column of $m_a$ and read the row of the harmonic.

**Example:** $V_d=300$ V, $m_a=0.8$, $m_f=39$, $f_1=50$ Hz.

- Fundamental: $0.8\cdot 150=120$ V peak
- $h=39$ (1950 Hz): $0.818\cdot 150=122.7$ V
- $h=37$ and $41$: $0.220\cdot 150=33$ V
- $h=77$ and $79$: $0.314\cdot 150=47.1$ V

The numbers are $\frac{4}{j\pi}\left|J_k\!\left(j\frac{\pi}{2}m_a\right)\right|$ with the Bessel function $J_k$. They do not depend on $m_f$ as long as $m_f\ge 9$ or so. The title links to a plot of the sum of these components: it looks like the PWM waveform again.

## 21. PWM Harmonics
With an odd integer $m_f$, and the carrier passing through zero together with the sine, the PWM waveform has two symmetries.

- **Odd symmetry**, $f(-t)=-f(t)$: only sine terms exist, so all harmonics are in phase or in antiphase with the fundamental.
- **Half-wave symmetry**, $f(t)=-f(t+T/2)$: the negative half is the mirror image of the positive half. All even harmonics cancel.

Test it with $m_f=15$: half a period contains 7.5 carrier periods, so the carrier has the opposite sign half a period later, just like the sine. With an even $m_f$ the carrier would have the same sign, and the symmetry would be lost.

**Figure.** The second half of the output is turned upside down and laid over the first half ($m_a=0.8$). For $m_f=9$ the two are identical: this is half-wave symmetry. For $m_f=8$ they differ in the red areas. The spectrum then contains even harmonics: 0.82 at $h=8$ and 0.22 at $h=6$ and 10. The same groups exist for $m_f=9$, but they lie at the odd orders 7, 9 and 11. In both cases the wave is odd, $f(-t)=-f(t)$, because sine and carrier start together at zero.

## 22. Sine-triangle PWM, live
Move $m_a$ from 0.1 to 1 and watch the blue bar grow in proportion while the bar at $m_f$ shrinks. The information line gives the exact fundamental and the total harmonic distortion of the voltage.

- Change $m_f$: the groups of bars move, their heights stay the same.
- Raise $m_a$ above 1: pulses vanish around the peak and bars at 3, 5 and 7 appear. For $m_f=15$ the output becomes a pure square wave at $m_a=3.24$.
- Switch to the unipolar bridge: the group at $m_f$ disappears. This is explained later in the lecture.

## 23. Over-modulation in SPWM
When $m_a>1$ the sine is above the triangle for several carrier periods. The upper switch then stays on all this time, and the output stays at its maximum. The controller asks for more voltage, but a duty ratio cannot exceed 1.

Near the zero crossings the sine is still inside the triangle, so the pulses remain there. The average waveform is a sine with cut peaks.

## 24. Over-modulation in SPWM
For $m_a=2.5$ and $m_f=15$ the fundamental is $1.234\cdot V_d/2$, more than the 1.0 of the linear region. The gain has a price: the third harmonic is 0.32, the fifth 0.13, and so on.

These low orders are a problem, because a filter cannot remove 150 Hz without affecting 50 Hz. In the linear region the lowest harmonics were near $m_f$. Overmodulation is therefore used only when voltage is more important than quality, for example in motor drives at high speed.

## 25. Over-modulation in SPWM
If the control voltage is raised further, all the pulses disappear and only one switching per half period is left. The output is a square wave of $\pm V_d/2$.

This is the worst case for harmonics, but it gives the largest possible fundamental and the smallest number of switchings: each switch turns on and off once per output period. The amplitude can no longer be controlled by the inverter, only by $V_d$.

## 26. Over-modulation in SPWM
A square wave contains all odd harmonics, and each one falls with $1/h$. Relative to $V_d/2$: fundamental 1.273, third 0.424, fifth 0.255, seventh 0.182.

The third harmonic is exactly one third of the fundamental. There are no even harmonics, because the negative half mirrors the positive one.

## 27. Over-modulation in SPWM
The Fourier series of a square wave with the amplitude $V_d/2$ gives

$$\hat V_{Ao1}=\frac{2}{\pi}\int_0^{\pi}\frac{V_d}{2}\sin\theta\,d\theta=\frac{4}{\pi}\,\frac{V_d}{2}=1.273\,\frac{V_d}{2}$$

It may look strange that the fundamental is higher than the wave itself. The harmonics subtract from it at the peak: $1.273-0.424+0.255-\dots=1$.

Every harmonic is $\hat V_{Aoh}=\hat V_{Ao1}/h$ for odd $h$. The square wave gives 27 % more fundamental than SPWM at $m_a=1$.

**Figure.** The red fundamental rises above the square wave. At its peak the third harmonic (orange) is negative and pulls the sum down, the fifth (purple) pushes it up again, and with all harmonics the sum is flat. For the order $h$ the integral is $\int_0^{\pi}\sin h\theta\,d\theta=2/h$ for odd $h$ and zero for even $h$. This is the origin of the factor $1/h$.

## 28. Over-modulation Index Variation
The curve shows the fundamental against the command $m_a$.

- **Linear**, $m_a\le 1$: the output is proportional to the command.
- **Overmodulation**: the curve flattens, more command gives little more voltage. It has small corners because pulses disappear one after the other.
- **Square wave**: constant at $4/\pi=1.273$.

The border 3.24 belongs to $m_f=15$. The first positive peak of the carrier lies at $\omega_1t=270°/15=18°$. The last pulse is lost when the sine exceeds the carrier there: $m_a\sin 18°=1$, so $m_a=3.24$. For a larger $m_f$ this border is higher.

## 29. Single-Phase Half-Bridge Inverter
The half bridge is one leg plus a DC link with two capacitors. The load is connected between $A$ and the midpoint $o$, so it sees $\pm V_d/2$.

The load current returns to the point between the capacitors. A DC component would charge one capacitor and discharge the other until the midpoint drifted away from $V_d/2$. In steady state this corrects itself: no DC current can flow through capacitors. The AC current still moves the midpoint a little, so the capacitors must be large enough for the lowest output frequency.

## 30. Single-Phase Full-Bridge Inverter
Two legs share the DC link and the load is connected between $A$ and $B$: $v_o=v_{Ao}-v_{Bo}$. With one leg high and the other low, the whole DC voltage is across the load.

For the same $V_d$ the full bridge gives twice the voltage of the half bridge. For the same power the current is then half, which matters at high power. The midpoint $o$ is not needed any more; it stays in the drawing as a reference for the calculation.

## 31. Bipolar PWM
In bipolar PWM the bridge works with diagonal pairs. $T_{A+}$ and $T_{B-}$ switch together, $T_{A-}$ and $T_{B+}$ are their complement.

- First pair on: $v_o=+V_d$
- Second pair on: $v_o=-V_d$

There is no zero state, so the voltage jumps by $2V_d$ at each switching. One comparator is enough for the whole bridge. The same scheme was used in the full-bridge DC-DC converter; now the control voltage is a sine instead of a constant.

**Figure.** The two states for a positive load current. The grey switches are open, the red line is the path of the current. In the upper state the current leaves the source at the plus pole. In the lower state it enters the plus pole: the current flows through the diodes of $T_{A-}$ and $T_{B+}$, and the load gives energy back. The current keeps its direction, because the load is inductive.

## 32. Bi-polar Voltage Switching
This is one carrier period with a constant $v_{control}$, as in the DC-DC converter. While $v_{control}>v_{tri}$, $T_{A+}$ and $T_{B-}$ are on and $v_{AN}=V_d$, $v_{BN}=0$. Otherwise the legs exchange their roles.

$t_1$ is the time from the zero crossing of the triangle to the crossing with $v_{control}$. The straight side of the triangle rises from 0 to $\hat V_{tri}$ in $T_s/4$, so

$$t_1=\frac{v_{control}}{\hat V_{tri}}\,\frac{T_s}{4}$$

The first pair is on for $2t_1+T_s/2$, so its duty ratio is $D=\frac{1}{2}\left(1+\frac{v_{control}}{\hat V_{tri}}\right)$.

## 33. Bi-polar Voltage Switching
Subtract the two leg voltages: $v_o=v_{AN}-v_{BN}$ switches between $+V_d$ and $-V_d$. Its average is

$$V_o=(2D-1)V_d=\frac{v_{control}}{\hat V_{tri}}V_d$$

The average is proportional to the control voltage and can be positive or negative. For an inverter we let $v_{control}$ follow a sine wave that is slow compared with $f_s$. Then this result holds in each switching period and the average becomes a sine wave.

## 34. Bi-polar PWM
Bipolar PWM with a sine wave. It looks the same as the waveform of one leg, only the levels are $\pm V_d$ instead of $\pm V_d/2$. The dashed curve $v_{o1}$ is the fundamental.

Look at the positive half period: even at the peak of the sine there are short pulses of $-V_d$. For a short time in each period, energy flows from the load back to the source. This is the origin of the large ripple of the bipolar method.

## 35. Bi-polar PWM
All results of the single leg hold with $V_d$ in place of $V_d/2$, because $v_o=2v_{Ao}$.

- Linear region: $\hat V_{o1}=m_aV_d$ for $m_a\le 1$
- Overmodulation: between $V_d$ and $\frac{4}{\pi}V_d=1.273V_d$

**Example:** with $V_d=350$ V the largest linear output is 350 V peak, or 247 V rms. That is enough for a 230 V supply, with a small reserve.

**Figure.** Three fundamentals from the same $V_d$: the half bridge at $m_a=1$, the full bridge at $m_a=1$, and the square wave of the full bridge. The red area is what overmodulation can add, 27 %, at the price of low-order harmonics.

**Click 3.** In practice 325 V is not enough. The grid may be 10 % high, which needs 358 V, and the switches and the filter lose some volts. Single-phase inverters therefore use a DC link of about 380 to 400 V.

## 36. Bi-polar PWM
The shape of $v_o$ is the same as that of $v_{Ao}$, so the relative spectrum is the same: groups around $m_f$, $2m_f$, $3m_f$. For the bridge read the vertical axis as $\hat V_{oh}/V_d$; the axis of the figure is written for a single leg.

Two legs did not improve the harmonics here, because both legs carry the same information. Leg $B$ is only the inverse of leg $A$. The unipolar method uses the second leg better.

## 37. Unipolar PWM
Now each leg has its own comparison. Leg $A$ uses $v_{control}$, leg $B$ uses $-v_{control}$, both with the same triangle. The bridge has four states:

- $T_{A+},T_{B-}$ on: $v_o=V_d$
- $T_{A-},T_{B+}$ on: $v_o=-V_d$
- $T_{A+},T_{B+}$ on, or $T_{A-},T_{B-}$ on: $v_o=0$

In a zero state the load is short-circuited through one rail. The current circulates through one switch and one diode, and the source delivers nothing.

**Figure.** The four states for a positive load current. The upper two are the same as in bipolar PWM. In the lower two the current does not pass the source. With both upper switches on it flows through the transistor $T_{A+}$ and the diode of $T_{B+}$, with both lower switches on through the diode of $T_{A-}$ and the transistor $T_{B-}$. The modulator uses both zero states in turn, so the switches share the losses.

## 38. Uni-polar Voltage Switching
With a constant $v_{control}$: leg $A$ is high while $v_{control}>v_{tri}$, leg $B$ is high while $-v_{control}>v_{tri}$. The pulses of the legs have different widths, but both are centred on the lower peak of the triangle.

Leg $A$ has the duty ratio $D_A=\frac{1}{2}\left(1+\frac{v_{control}}{\hat V_{tri}}\right)$ and leg $B$ has $D_B=1-D_A$.

## 39. Uni-polar Voltage Switching
The difference $v_{AN}-v_{BN}$ has two pulses in each carrier period, although each switch turns on only once. The output frequency is $2f_s$ without extra switching loss.

The output changes between 0 and $V_d$, not between $+V_d$ and $-V_d$. The average is the same as in the bipolar case, $V_o=(2D_A-1)V_d$. Half the voltage step and twice the frequency give a much smaller current ripple.

## 40. Uni-polar PWM Sine Output
The sine version needs two control waves, $v_{control}$ (red) and $-v_{control}$ (blue), against one triangle.

- $v_{control}>v_{tri}$: $T_{A+}$ is on and $v_{AN}=V_d$.
- $-v_{control}>v_{tri}$: $T_{B+}$ is on and $v_{BN}=V_d$.

In the first half period leg $A$ has wide pulses and leg $B$ narrow ones; in the second half they change places. Both legs contain the same carrier component with the same phase, which will cancel in the difference.

## 41. Uni-polar PWM Sine Output
In the positive half period $v_o$ switches between 0 and $+V_d$, in the negative half between 0 and $-V_d$. This explains the name unipolar: within a half period there is only one polarity.

The waveform is already closer to a sine wave than the bipolar one. Count the pulses: with $m_f=12$ there are about 12 in each half period, twice as many as the carrier frequency would suggest.

## 42. Uni-polar PWM Harmonics
The groups around $m_f$ and $3m_f$ are gone. The first harmonics are $2m_f\pm 1$ and $2m_f\pm 3$, with the same heights as in the table of the single leg.

Why: the carrier components of $v_{AN}$ and $v_{BN}$ at $m_f$ are equal in amplitude and phase, so they cancel in $v_{AN}-v_{BN}$. The same happens to all sidebands of odd multiples of $m_f$. The fundamentals are in antiphase, so they add.

A filter designed for the double frequency can be much smaller.

## 43. Harmonics Comparison
The same full bridge, the same load and the same $m_a$, switched in two ways. Both sides are calculated from the exact switching angles with $m_f=15$. All values are peak values relative to $V_{dc}$. The sideband values given here hold for every large $m_f$.

Start with $m_a=0.8$:

- **Bipolar:** 0.82 at $m_f$ and 0.22 at $m_f\pm 2$.
- **Unipolar:** nothing at $m_f$, because this harmonic is the same in both legs and cancels in the difference $v_{AN}-v_{BN}$. The first group is 0.31 at $2m_f\pm 1$ and 0.14 at $2m_f\pm 3$.

The fundamental is the same in both. The red curve is the current of an R-L load. The unipolar harmonics are smaller, and at twice the frequency the impedance of the inductance is twice as large. So the distortion of the current falls from 13 % to 3 %.

Move $m_a$ to 0.1: the bipolar harmonic at $m_f$ grows to 1.27, more than ten times the fundamental. The unipolar harmonics become small together with the fundamental.

## 44. Output Filter
An inverter for a house or a UPS must deliver a sine voltage, not pulses. An inductor and a capacitor form a low-pass filter. The formula is the voltage divider of $L_f$ and $C_f$ without load; the load adds some damping. Far above $f_0$ the gain is $(f_0/f)^2$.

**Click 1.** The resonance frequency $f_0$ must lie far above $f_1$, otherwise the filter changes the 50 Hz voltage, and far below the first group of harmonics. "Ripple" here means the lowest group: $f_s$ for bipolar and $2f_s$ for unipolar PWM.

**Click 2.** The grey lines are the harmonics of the bridge, the blue ones what is left at the load, both as peak values on a logarithmic scale. The dashed curve is the gain of the filter, drawn for 400 V.

- Bipolar: $0.818\cdot400=327$ V at 10 kHz. The gain is $1/99$, and 3.3 V remain.
- Unipolar: $0.314\cdot400=126$ V at about 20 kHz. The gain is about $1/390$, and 0.32 V remain in each of the two lines.

The same filter works ten times better with unipolar PWM, or for the same ripple $L_fC_f$ can be ten times smaller.

The two parts are chosen by their side effects. A large $C_f$ draws reactive current: 25 µF at 230 V and 50 Hz take 1.8 A. A small $L_f$ lets more ripple current flow through the switches. Neither no load nor a light load damps the resonance, so the controller must not excite it.

## 45. Full-bridge PWM, live
Follow the current through the bridge. Red marks a switch that carries the load current, green a diode. The bars show the harmonics.

- Switch between bipolar and unipolar with the same $m_a$ and $m_f$: the bars at $m_f$ appear and disappear.
- In unipolar mode look for the zero states: the current circulates in the upper or in the lower rail and $i_d$ is zero.
- Look at the time just after the zero crossing of the voltage. The current still flows in the old direction, so diodes conduct and energy returns to the source.
- Add dead time and see how the fundamental falls.

## 46. Inverter Connected to R-L Load
This is a circuit simulation model of a full bridge with a series R-L load. S1 and S2 get the signal Cont12, S3 and S4 get Cont34: this is bipolar PWM with $m_f=21$, $m_a=0.8$ and $f=60$ Hz.

Each switch has a series diode, so it carries current in one direction only, like a real transistor. D1 to D4 are the anti-parallel diodes for the reverse current.

At 60 Hz the load has $\omega L=7.54\ \Omega$ and $Z=12.52\ \Omega$. At the 21st harmonic $\omega L$ is $158\ \Omega$. The load is its own filter.

## 47. Inverter Connected to R-L Load
The voltage jumps between $\pm100$ V, but the current is almost a sine wave. In each pulse of $+100$ V the current rises, in each pulse of $-100$ V it falls. The drawing shows ten times the current, so the peak of the fundamental, $0.9\cdot 100/12.52=7.2$ A, appears at 72.

The current lags the voltage by $\arctan(7.54/10)=37°$, about 1.7 ms. At the start of the period the voltage average is already positive while the current is still negative: diodes conduct and energy goes back to the source.

## 48. Inverter Connected to R-L Load
The same circuit with $m_f=41$ in place of 21. The fundamental is unchanged, the ripple is about half: the harmonic distortion of the current falls from 7.5 % to 3.8 %.

The harmonic voltages have the same size as before, but they lie at twice the frequency, where the inductance has twice the reactance. The price is twice the number of switchings and so about twice the switching loss.

## 49. Inverter Connected to R-L Load
Unipolar PWM with only $m_f=10$. The distortion of the current is 4.3 %, less than bipolar with $m_f=21$ (7.5 %), although each switch turns on only half as often.

Near the zero crossing of the voltage there is a long interval with $v_o=0$. The current decays there slowly with the time constant $L/R=2$ ms, because no voltage forces it down. The current is again drawn ten times larger.

## 50. Inverter Connected to R-L Load: Current Ripple
The ripple can be calculated without a simulation. The formulas were derived for a constant output in the lecture on bridge converters, "Ripple Comparison: Current Ripple". There $x=V_o/V_d$ was constant. Here the output changes slowly, so in each carrier period we insert the present value $m=m_a\sin\omega_1t$.

**Click 1.** In bipolar PWM the ripple is largest at the zero crossings of the voltage ($m=0$) and smallest at the peaks.

**Click 2.** In unipolar PWM it is zero at the zero crossings and largest where $|m|=\frac12$.

**Click 3.** The maximum of $|m|(1-|m|)$ is $\frac14$, so unipolar PWM has a quarter of the largest ripple with the same $L$ and the same $f_s$. An inductor can be chosen from this line: $L=\frac{V_d}{8f_s\Delta i_{max}}$ for unipolar PWM.

**Click 4.** The numbers belong to the circuit of the last slides at 60 Hz with $m_f=21$. The unipolar simulation there used $m_f=10$, so $f_s=600$ Hz, and its largest ripple is $100/(8\cdot0.02\cdot600)=1.04$ A.

**Figure.** The red curve is the exact load current minus its fundamental, for $m_a=0.8$ and $m_f=21$. The purple curves are $\pm\Delta i/2$ from the formula. They fit well, although $m_f$ is not very large. The formula neglects the ripple voltage at $R$ and the change of the sine within one carrier period.

## 51. Load current with PWM, live
These are the waveforms of the same bridge, with sliders. The load here is $1\ \Omega$ and 1 mH.

- Raise $m_f$ and watch the ripple of $i_o$ shrink while the fundamental stays.
- Change from unipolar to bipolar at the same $m_f$: the ripple grows several times.
- Set $m_a$ above 1 and find the interval without switching at the peak.

At any instant check the slope: $L\,di_o/dt=v_o-R\,i_o$. The current rises only when $v_o$ is larger than $R\,i_o$.

## 52. Single-Phase Inverter: DC Link
Until now $V_d$ was an ideal source. In a real single-phase inverter it is a capacitor, and it has work to do. The product of a sine voltage and a sine current is not constant. It pulsates with twice the output frequency, here 100 Hz.

**Click 1.** The panels or the rectifier should give a constant power $P=S\cos\varphi$. The difference must go into the capacitor and come out again. The energy above the average (the orange area) is the integral of $S\cos 2\omega_1t$ over one positive half wave: $\Delta E=S/\omega_1$. It does not depend on $\cos\varphi$. The stored energy is $\frac12CV^2$, and for a small ripple its change is $CV_d\Delta V_d$.

**Click 2.** $\Delta V_d$ is the peak-to-peak ripple. The switching frequency does not appear, so faster switches do not make this capacitor smaller.

**Click 3.** $5000/(314\cdot400\cdot20)=1.99$ mF. The figure uses these values and $\cos\varphi=0.9$; the voltage moves between 390 and 410 V. Capacitors of this size are electrolytic and often the part with the shortest life.

A three-phase inverter with balanced load has a constant output power, so this 100 Hz pulsation does not exist there. The figure leaves out the switching ripple and assumes a constant input power.

## 53. Sinusoidal Generation by Voltage Shift
PWM is not the only way to control the voltage. The square wave has the lowest number of switchings, but its amplitude is fixed by $V_d$.

The idea of this section: keep one switching per half period, but add intervals with zero output between the positive and the negative blocks. The width of these intervals controls the fundamental. The method is used where switching must be slow, and in the phase-shifted full-bridge DC-DC converter.

## 54. Sinusoidal Generation by Voltage Shift
Both legs produce square waves with 50 % duty ratio. Leg $B$ is shifted against leg $A$. During the angle $\alpha$ both are high at the same time.

While they overlap, both ends of the load are at the positive rail and $v_o=0$. The same happens half a period later at the negative rail. With $\alpha=0$ the legs are exactly in antiphase and the output is a full square wave. With $\alpha=180°$ they are in phase and the output is zero.

## 55. Sinusoidal Generation by Voltage Shift
The difference $v_{AN}-v_{BN}$ has blocks of the width $180°-\alpha$. With $\beta=90°-\alpha/2$, half of the block width, the Fourier integral from the centre of the block gives

$$\hat V_{oh}=\frac{2}{\pi}\int_{-\beta}^{\beta}V_d\cos h\theta\,d\theta=\frac{4}{\pi}\frac{V_d}{h}\sin h\beta$$

For the fundamental $\hat V_{o1}=\frac{4}{\pi}V_d\cos\frac{\alpha}{2}$. The voltage is now controlled by the phase shift alone, at a constant $V_d$ and with one switching per half period.

## 56. Sinusoidal Generation by Voltage Shift: Derivation
The Fourier integral measures how much of $\cos h\theta$ is contained in the wave. We place the origin in the middle of the positive block, so the wave is even and only cosine terms exist. The negative block, half a period later, gives the same share for odd $h$. This is why the factor is $2/\pi$ and not $1/\pi$. For even $h$ the two blocks cancel.

**Click 1.** The integral of the cosine from $-\beta$ to $\beta$ is $\frac{2}{h}\sin h\beta$. Test it with $\alpha=0$: $\beta=90°$ and the result is the square wave, $\frac4\pi\frac{V_d}{h}$.

**Click 2.** For $h=1$, $\sin(90°-\alpha/2)=\cos(\alpha/2)$.

**Click 3.** Look at the lowest figure. Inside a block of 120° there is exactly one full period of $\cos3\theta$. The orange area and the two grey areas have the same size, so the sum is zero. The third harmonic of the output is gone, although every switch turns on only once per period.

**Click 4.** $\frac4\pi\cos30°=1.10$. The fundamental is 13 % smaller than with the full square wave. You will meet the same waveform again as the line voltage of the three-phase six-step inverter.

## 57. Sinusoidal Generation by Voltage Shift
The curves are $|\cos(h\alpha/2)|/h$, relative to the fundamental of the full square wave.

- The third harmonic is zero at $\alpha=60°$. The block is then $120°$ wide and contains no 3rd, 9th, 15th harmonic. The fundamental is still 87 %.
- The fifth is zero at 36°, the seventh at 25.7°.
- The distortion is 48 % at $\alpha=0$ and has its minimum of 29 % at $\alpha\approx 46°$. For large $\alpha$ the fundamental falls faster than the harmonics and the distortion grows.

One angle can remove one harmonic. With more switching angles per period, more harmonics can be removed: this is selective harmonic elimination, SHE.

## 58. Voltage cancellation, live
The circuit shows which switches are closed and where the current flows. Both legs make a square wave. Leg $B$ is shifted, so that for the angle $\alpha$ both upper or both lower switches are closed. In these purple intervals $v_o=0$ and the current circles through one rail without the source.

The bars show the harmonics of $v_o$, the grey ones belong to $\alpha=0$, the full square wave. Each harmonic is multiplied by $\cos(h\alpha/2)$. Harmonic $h$ vanishes for $\alpha=180°/h$.

- $\alpha=60°$: harmonics 3 and 9 are zero, the THD is 31 %. The fundamental is $1.10\,V_d$ instead of $1.27\,V_d$.
- $\alpha=36°$: harmonic 5 is zero.
- $\alpha=150°$: the fundamental is only $0.33\,V_d$ and the third harmonic is almost as large. This method is not suited for a low output voltage.

Watch the current at the zero crossing. For a short time the load feeds the source, and the current flows through the diodes.

## 59. Example 8.8 (Hart-Power Electronics)
The figure is the circuit of the slide "Inverter Connected to R-L Load". S1 and S2 switch together, S3 and S4 also: this is bipolar PWM.

**Voltage.** In the linear region $\hat V_1=m_aV_{dc}=0.8\cdot 100=80$ V, that is 56.6 V rms.

**Impedance at 60 Hz.**
$$Z_1=\sqrt{10^2+(2\pi\,60\cdot 0.02)^2}=\sqrt{10^2+7.54^2}=12.52\ \Omega$$

**Current.** $\hat I_1=80/12.52=6.39$ A, 4.52 A rms. It lags the voltage by $\arctan(7.54/10)=37°$:

$$i_1(t)=6.39\sin(377t-37°)\ \text{A}$$

## 60. Example 8.8 (Hart-Power Electronics)
Each harmonic is an independent source, so the powers in the resistor add: $P=\sum I_{n,rms}^2R$. From the table for $m_a=0.8$: $V_{21}=0.818\cdot 100=81.8$ V and $V_{19}=V_{23}=22$ V.

The voltage at $n=21$ is as large as the fundamental, but the impedance is $158.7\ \Omega$, so the current is only 0.52 A.

$$P\approx 204.0+0.1+1.3+0.1=205.5\ \text{W}$$

The harmonics give less than 1 % of the power. The average source current is $205.5/100=2.06$ A for ideal switches.

## 61. Example 8.8 (Hart-Power Electronics)
**Click 1.** Use the rms currents of the table:

$$THD_I=\frac{\sqrt{0.11^2+0.36^2+0.09^2}}{4.52}=0.087=8.7\ \%$$

The voltage of the same inverter has a distortion of about 146 %. The inductance of 20 mH turns it into a current with less than 9 %. With a purely resistive load the current would have the distortion of the voltage. The link plots the sum of the four current components, and you can see the ripple on the sine wave.

**Figure.** On the left the harmonics in percent of the fundamental. The voltage harmonic at $n=21$ is as large as the fundamental, the current harmonic is only 8 %. On the right the exact current of the circuit (red) and its fundamental (dashed). With all harmonics up to very high orders the distortion is 9.1 %. The three terms of the table give 8.7 %, so they contain almost everything.
