## 2. Three Phase Inverters
All these cabinets are variable frequency drives of one manufacturer, from small wall units to large cabinets. Inside is the same circuit: a rectifier, a DC link and a three-phase inverter with six switches. What changes with the power is the size of the semiconductors, the capacitors and the cooling.

## 3. Three Phase Inverters
The photo shows a half-bridge IGBT module for 1200 V and 1400 A. It contains one leg of the inverter: an upper and a lower switch with their anti-parallel diodes. A three-phase inverter needs three of them.

The large terminals carry the DC link and the output of the phase, and the small ones the gate signals. The metal base plate is isolated from the circuit and is screwed to a heat sink. For small drives all six switches with their diodes are in one housing. This saves space and keeps the loop between them short.

## 4. Three Phase Voltage-Source Inverters
Three legs share one DC link. Each leg makes one output voltage, $v_{AN}$, $v_{BN}$ or $v_{CN}$, that is either $V_d$ or 0. The three references are shifted by $120°$, so the outputs form a three-phase system.

Compare with three single-phase bridges: they need 12 switches, the three-leg inverter needs 6. This works because the three load currents add to zero, so no return wire is needed.

## 5. Three Phase Voltage-Source Inverters
- **Click 1.** If both switches of a leg are on, the DC link is short-circuited. A dead time of some hundred nanoseconds to a few microseconds between turn-off and turn-on prevents this.
- **Click 2.** The point $o$ is an imaginary midpoint of the DC link. It makes the waveforms symmetric around zero: $v_{Ao}=v_{AN}-V_d/2$. The motor is not connected to it.
- **Click 3.** The switch state sets the voltage, the direction of the load current decides which device conducts. Current out of the leg flows through the upper switch or the lower diode, current into the leg through the lower switch or the upper diode.

**Figure.** Left: both switches on, the red path short-circuits the DC link. Middle: $i_A$ flows out of the leg. When $T_{A+}$ is on, it carries the current; when $T_{A+}$ turns off, the current moves to $D_{A-}$ (orange). The switch $T_{A-}$ receives its gate signal then, but it cannot carry the current in this direction if it is an IGBT. Right: $i_A$ flows into the leg, and $T_{A-}$ and $D_{A+}$ share it.

## 6. PWM Techniques
All these methods use the same circuit. They differ only in the signals for the six gates.

- **Six-step**: least switching, highest voltage, large low-order harmonics.
- **SPWM**: each leg compares its sine with a triangle.
- **Hysteresis**: the measured current itself decides the switching.
- **Space vector PWM**: the three legs are treated together as one vector.
- **Third harmonic injection**: SPWM with a modified reference, 15 % more voltage.

This lecture covers the first two, the next one the others.

**Figure.** One picture for each method. Square-wave: the leg voltage itself, one pulse per half period. Sinusoidal: the reference and the triangle. Hysteresis: the current between its two limits. Space-vector: the six voltages that the inverter can make and the wanted vector in red. Third harmonic injection: the reference with a flat top that stays inside the limits (dashed lines), although its fundamental (dashed curve) is larger.

## 7. Six-Step Inverter
The board is an electronic speed controller for a small brushless DC motor, as used in drones and models. It holds the six transistors of the inverter, a microcontroller and connectors for control signals and position sensors. The large capacitor is the DC link.

For such motors the inverter switches only according to the rotor position. This is simple and has low switching losses.

## 8. Six-Step Inverter
A brushless DC motor has a permanent magnet rotor, and its back EMF (black) is a trapezoid. The controller sends a constant current into a phase while its back EMF is flat, so that the power $e\cdot i$ and the torque are constant.

Position sensors tell the angle of the rotor. The logic selects one upper and one lower switch, and changes one of them every $60°$. The front converter or PWM adjusts the DC voltage and so the speed.

Note a difference: here each phase conducts for $120°$ per half period and is open for $60°$. In the six-step inverter of the next slides every switch is on for $180°$. Both change their state six times per period.

## 9. Six-Step Inverter
- 50 % duty ratio: in each leg the upper switch is on for half the period, the lower one for the other half. Each leg makes a square wave.
- $120°$ between the legs gives a three-phase system with the sequence A, B, C.
- Six switches change state once per period in each direction. Two of these events coincide in each leg, so there is one change every $60°$ and six different states per period.

At any time three switches are on, one in each leg.

**Figure.** The voltages of the three legs against the midpoint 0 of the DC link, with the switch that is on. The levels are $+\frac12V_{dc}$ and $-\frac12V_{dc}$. At every dashed line exactly one leg changes. Read a column from top to bottom to find the state: between 60° and 120° it is S1, S6, S2. The numbers of the switches follow the order in which they turn on; the next slides use them.

## 10. Six-Step Inverter
The number of a switch tells the order in which the switches turn on: S1, S2, S3, … at intervals of $60°$. So the upper switches are 1, 3, 5 and the lower ones 4, 6, 2. S1 and S4 belong to leg A, S3 and S6 to leg B, S5 and S2 to leg C.

The load is connected in star with an isolated neutral $N$. The capital $N$ here is the star point of the load, not the negative rail as in the figure before. Read the labels carefully.

## 11. Six-Step Inverter
Each row shows one switch; the hatched blocks are its on-times. Read the diagram vertically: in the first $60°$ S1, S5 and S6 are closed, then S1, S2 and S6, then S1, S2 and S3.

Check two rules. S1 and S4 are never closed together, nor S3 and S6, nor S5 and S2. And S3 repeats S1 with a delay of $120°$.

## 12. Six-Step Inverter
$V_{AB}$ is the difference of two square waves that are shifted by $120°$.

- 0 to $120°$: S1 and S6 are on, $v_{AB}=+V_{dc}$.
- $120°$ to $180°$: S1 and S3 are on, both terminals are at the positive rail and $v_{AB}=0$.
- $180°$ to $300°$: S4 and S3 are on, $v_{AB}=-V_{dc}$.
- $300°$ to $360°$: S4 and S6 are on, $v_{AB}=0$.

The result is a quasi-square wave with blocks of $120°$. It is the voltage cancellation of the single-phase bridge with $\alpha=60°$.

## 13. Line-to-line voltages
The three line voltages have the same shape and follow each other with $120°$. At every instant their sum is zero, as KVL demands: $v_{AB}+v_{BC}+v_{CA}=0$. In each $60°$ interval one of them is $+V_{dc}$, one is $-V_{dc}$ and one is zero.

The rms value of each is $V_{dc}\sqrt{120/180}=0.816\,V_{dc}$.

## 14. Square Wave Operation
The animation shows a brushless DC motor with square wave drive. Three Hall sensors report the rotor position in steps of $60°$. The decoder turns the three signals into the states of the switches.

Watch the stator field: it jumps by $60°$ at each switching while the rotor follows smoothly. The angle between the two changes between $60°$ and $120°$, which gives a small torque ripple.

## 15. Switching Sequence
Take one instant and find the state of all three legs. For example at $90°$: S1, S2 and S6 are closed. Terminal A is at the positive rail, B and C at the negative rail.

This is all you need for the voltages of the next two slides. The six states correspond to six directions of the voltage vector, a view that the next lecture uses.

## 16. Line-to-Line Voltages
Repeat the derivation with the switching diagram. At $90°$, A is high and B and C are low:

$$v_{AB}=V_{dc},\qquad v_{BC}=0,\qquad v_{CA}=-V_{dc}$$

Do the same for the other five intervals and you obtain the three curves. A frequent mistake is the sign of $v_{CA}$: it is $v_C-v_A$, not $v_A-v_C$.

## 17. Equivalent Phase Voltages
The star point takes the average of the three terminal voltages, because the three impedances are equal and their currents add to zero:

$$v_{Nn}=\frac{v_{An}+v_{Bn}+v_{Cn}}{3},\qquad v_{AN}=v_{An}-v_{Nn}$$

Here $n$ is the negative rail. With one terminal high, $v_{Nn}=\frac{1}{3}V_{dc}$: the high phase gets $\frac{2}{3}V_{dc}$ and the two low phases $-\frac{1}{3}V_{dc}$ each. With two terminals high, the high phases get $\frac{1}{3}V_{dc}$ and the low one $-\frac{2}{3}V_{dc}$.

You can also see it as a divider: two impedances in parallel, in series with the third one.

## 18. Equivalent Phase Voltages: Star Point
This is where the levels $\frac13V_{dc}$ and $\frac23V_{dc}$ of the staircase come from. The index $n$ is the negative rail, $N$ is the star point of the load.

The voltage across each phase of the load is $v_{An}-v_{Nn}$ and so on. With equal impedances the currents are proportional to these voltages. The currents add to zero, therefore the voltages do so as well. This holds for R-L loads at every instant, and for a motor if its three back EMFs also add to zero.

**Click 1.** Solve for the star point: it is the average of the three terminals.

**Click 2.** Subtract it from $v_{An}$. A terminal voltage is either $V_{dc}$ or 0, so the only possible results are 0, $\pm\frac13V_{dc}$ and $\pm\frac23V_{dc}$. In six-step operation the zero does not occur.

The figure shows the same result as a voltage divider. One phase in series with two parallel phases: the impedances are $Z$ and $Z/2$, so the single phase takes two thirds.

## 19. Six-step inverter, live
The dots move with the phase currents through the load and the inverter.

- A red switch conducts. A green diode conducts when the current flows against the direction of the switch.
- Set the load angle to $0°$: the current has the shape of the voltage and only switches conduct.
- Raise it to $80°$: the current becomes smooth and lags, and the diodes conduct for a large part of the period.

Pause and check KCL at $N$: the three currents add to zero. Then compare the phase voltage with the state of the three legs.

## 20. Line-to-Line Harmonics
The line voltage is a block of $120°$. From the formula of voltage cancellation with $\alpha=60°$:

$$\hat V_{n,l-l}=\frac{4}{\pi}\frac{V_{dc}}{n}\cos\left(n\frac{\pi}{6}\right)$$

- $n=3$: $\cos 90°=0$. All multiples of 3 vanish, because they are equal in all three legs and cancel in the difference.
- Even $n$: zero because of half-wave symmetry.
- What remains is $n=6k\pm1$, and there $|\cos(n\pi/6)|=\sqrt{3}/2$ always. The sign can be negative; the formula of the slide is meant as an amplitude.

**Figure.** The harmonic $n$ of leg B lags that of leg A by $n\cdot120°$. For $n=1$ the two phasors are 120° apart and their difference is $\sqrt3$ times longer. For $n=3$ the shift is $360°$, the phasors are equal and the difference is zero. For $n=5$ the shift is $600°$, which is the same as $-120°$: the factor is again $\sqrt3$, but the phase sequence is reversed. Each phasor is drawn relative to the harmonic of one leg, $\frac{4}{n\pi}\frac{V_{dc}}{2}$. Multiply by $\sqrt3$ and you have the formula of the slide, because $\frac12\sqrt3=\cos30°$.

## 21. Line-to-Line Harmonics
$$V_{1,rms}=\frac{1}{\sqrt 2}\cdot\frac{4}{\pi}\cdot\frac{\sqrt 3}{2}V_{dc}=\frac{\sqrt 6}{\pi}V_{dc}=0.78\,V_{dc}$$

This is the largest line voltage that a three-phase inverter can produce from $V_{dc}$. With $V_{dc}=540$ V it is 421 V.

The harmonics fall with $1/n$: the fifth is 20 % of the fundamental, the seventh 14 %, the eleventh 9 %.

**Figure.** The line voltage and its fundamental, with the peak $\frac4\pi\cos30°=1.10\,V_{dc}$. The rms value of the whole wave is $\sqrt{120/180}=0.816\,V_{dc}$, that of the fundamental 0.780. The small gap contains all harmonics: $\sqrt{0.816^2-0.780^2}=0.24$, and $0.24/0.78=31\ \%$ is the distortion.

## 22. Line-to-Line Harmonics
The bars show peak values. The first one is $\sqrt 2\cdot 0.78=1.10$ times $V_d$. Then come 0.22 at $h=5$, 0.16 at 7, 0.10 at 11 and 0.085 at 13.

Compare with the square wave of one leg, which also has the 3rd and the 9th harmonic. The three-phase connection removes them without a filter. The 5th and 7th remain; in a motor they cause losses and a torque ripple at six times the output frequency.

## 23. Line-to-Neutral voltages
$N$ is not connected to the inverter, so its potential is not fixed. It jumps between $\frac{1}{3}V_{dc}$ and $\frac{2}{3}V_{dc}$ above the negative rail at each switching.

The phase voltage has the levels $\pm\frac{1}{3}V_{dc}$ and $\pm\frac{2}{3}V_{dc}$ and changes every $60°$. Six steps per period give the inverter its name. The shape is already similar to a sine wave, and the difference $v_{AN}-v_{BN}$ gives the $120°$ blocks of the line voltage.

## 24. Line-to-Neutral Harmonics
**Where the formula comes from (click 1).** Take the positive half period with $\theta=0$ at its start. The levels are $\frac13V_{dc}$, $\frac23V_{dc}$, $\frac13V_{dc}$ for 60° each. Each step gives a difference of cosines:

$$\hat V_n=\frac{2}{\pi n}\frac{V_{dc}}{3}\left[\left(1-\cos\frac{n\pi}{3}\right)+2\left(\cos\frac{n\pi}{3}-\cos\frac{2n\pi}{3}\right)+\left(\cos\frac{2n\pi}{3}-\cos n\pi\right)\right]$$

For odd $n$, $\cos n\pi=-1$, and the bracket becomes $2+\cos\frac{n\pi}{3}-\cos\frac{2n\pi}{3}$, the formula of the slide.

**The simpler form.** For the allowed orders $n=6k\pm1$ the bracket is always 3. Test $n=1$: $2+\cos 60°-\cos 120°=2+0.5+0.5=3$. Test $n=5$: $2+\cos 300°-\cos 600°=2+0.5+0.5=3$. So

$$\hat V_{n,l-N}=\frac{2}{n\pi}V_{dc}$$

For $n=3$ the bracket is $2-1-1=0$. With $V_{dc}=540$ V the phase voltage has a fundamental of 344 V peak, 243 V rms.

**Figure.** The staircase and its fundamental with the peak $0.637\,V_{dc}$. The top step of $0.667\,V_{dc}$ is slightly higher than the fundamental.

## 25. Line-to-Neutral Harmonics
The same harmonics exist in the line voltage and in the phase voltage, with the ratio $\sqrt 3$: $\frac{2}{\pi}\sqrt 3=1.10$, as before. So their distortion is the same as well, although the two waveforms look quite different. The difference in shape comes only from the phase angles of the harmonics.

**Figure.** Both blue curves are sums of the orders 1, 5, 7, 11 and 13 with the same relative amplitudes. Above, all harmonics start in phase with the fundamental and the sum is the staircase of the phase voltage. Below, the 5th and the 7th are reversed, and the sum is the 120° block of the line voltage. The 11th and 13th keep their sign. The ripple on the curves disappears when more harmonics are added.

## 26. Example: (D. Hart . 8-12)
The plan of the solution:

1. Take the phase voltage harmonics of the six-step inverter.
2. Compute the impedance of one phase at each harmonic frequency.
3. Divide to obtain the current harmonics.
4. Form the distortion of the voltage and of the current.

One phase is enough because the load is balanced. The neutral is floating, but its effect is already contained in the line-to-neutral voltage.

## 27. Example: (D. Hart . 8-12)
Every harmonic has its own frequency $n\omega$, so the inductance has its own reactance $n\omega L$ for each. By superposition we solve one AC circuit per harmonic.

The resistance stays constant and the reactance grows with $n$. For high $n$ the current is about $V_n/(n\omega L)$. As $V_n$ itself falls with $1/n$, the current harmonics fall with $1/n^2$.

**Figure.** The circuit of one phase for one harmonic. The source has the frequency $nf_1$. Solve it for $n=1,5,7,\dots$ and add the currents as time functions. Rms values of different harmonics add as squares.

## 28. Example: (D. Hart . 8-12)
Insert $V_{dc}=100$ V: $\hat V_n=\frac{2}{\pi}\frac{100}{n}=\frac{63.7}{n}$ V, and $\omega L=377\cdot 0.02=7.54\ \Omega$.

- $n=1$: 63.7 V, $12.5\ \Omega$, 5.08 A
- $n=5$: 12.7 V, $39.0\ \Omega$, 0.33 A
- $n=7$: 9.09 V, $53.7\ \Omega$, 0.17 A
- $n=11$: 5.79 V, $83.5\ \Omega$, 0.07 A
- $n=13$: 4.90 V, $98.5\ \Omega$, 0.05 A

**Figure.** Above, the harmonics in percent of the fundamental. The fifth falls from 20 % in the voltage to 6.4 % in the current, because the impedance is $39.0/12.5=3.1$ times larger. Below, the exact waveforms: the current consists of pieces of exponential curves with the time constant $L/R=2$ ms, and it bends at every step of the voltage. The load is mostly resistive here ($R=10\ \Omega$, $\omega L=7.5\ \Omega$), so the current still shows the six steps.

## 29. Voltage THD=
The voltage distortion of every six-step inverter is 31 %, independent of the load and of $V_{dc}$.

A detail of the arithmetic: the four harmonics in the table alone give
$$\frac{\sqrt{12.73^2+9.09^2+5.79^2+4.90^2}}{63.6}=0.27$$

The result 0.31 is the sum over all harmonics, $\sqrt{\sum 1/n^2}$ for $n=5,7,11,13,17,\dots$. The series converges slowly, so a truncated sum gives too small a value. All values are peak values, which is fine because the ratio is the same with rms values.

## 30. Current THD=
$$THD_I=\frac{\sqrt{0.23^2+0.12^2+0.05^2+0.04^2}}{3.59}=0.074\approx 7\ \%$$

Here four terms are enough, because the current harmonics fall with $1/n^2$. The inductance reduces the distortion from 31 % to 7 %. With a larger $L/R$ it would be even smaller.

The links plot the sums of the harmonics: the voltage looks like the staircase, the current almost like a sine wave.

## 31. Three Phase Voltage-Source Inverter
We return to the inverter and change only the gate signals: many pulses per period in place of one. Each leg works as the single leg of the previous lecture, so everything known about $m_a$, $m_f$ and the sidebands holds for $v_{Ao}$, $v_{Bo}$ and $v_{Co}$. New are the line voltages, where harmonics of two legs can cancel.

## 32. Sinusoidal PWM (SPWM)
One triangle serves all three legs. The three sine references have the same amplitude and are shifted by $120°$. Each crossing of a reference with the triangle switches the leg of this phase.

Why one common carrier: the carrier components are then equal in all three legs and cancel in the line voltage. With three different carriers this advantage would be lost.

## 33. Sinusoidal PWM (SPWM)
Leg A is at $V_d$ while $v_{control,A}>v_{tri}$, otherwise at 0. The pulses of $v_{BN}$ have the same pattern $120°$ later.

These voltages are measured from the negative rail $N$, so they contain a DC part of $V_d/2$. It is the same in all legs and disappears in the line voltages. The motor never sees it.

## 34. Sinusoidal PWM (SPWM)
The difference of two legs has three levels: $+V_d$, 0 and $-V_d$. In the positive half period it switches between 0 and $V_d$, like the unipolar single-phase bridge.

The fundamental is $\hat V_{LL1}=\sqrt 3\,m_a\frac{V_d}{2}$. For $m_a=0.8$ this is $0.693\,V_d$. It leads the reference of phase A by $30°$, which you can see at the left edge: the dashed curve starts above zero.

## 35. Sinusoidal PWM (SPWM)
The large component at $m_f$ is missing, because it has the same phase in all legs. The sidebands $m_f\pm 2$ remain: they contain the phase shift of the references and do not cancel.

In the unipolar bridge the references are shifted by $180°$ and everything around $m_f$ cancels. With $120°$ the cancellation is partial, so here the first group still lies around $m_f$, with $0.19\,V_d$ at $m_f\pm2$ for $m_a=0.8$.

## 36. Sinusoidal PWM (SPWM)
A reminder of the rules for a small $m_f$ (below about 21):

- **Synchronised**: no subharmonics.
- **Odd**: no even harmonics.
- **Multiple of 3**: the pattern is then the same in all three phases, and the component at $m_f$ has the same phase in each leg. A shift of $120°$ in the output is $m_f\cdot 120°$ in the carrier, which must be a multiple of $360°$.

So 9, 15 and 21 are good choices. Above 21 the harmonics are far away and small, and these rules are less important.

## 37. Sinusoidal PWM (SPWM)
The table gives rms values of the line voltage harmonics relative to $V_d$. The first row is $\frac{\sqrt 3}{2\sqrt 2}m_a=0.612\,m_a$.

**Example:** $V_d=540$ V, $m_a=0.8$: the fundamental is $0.490\cdot 540=265$ V, the harmonics at $m_f\pm2$ are $0.135\cdot 540=73$ V and at $2m_f\pm1$ they are $0.192\cdot 540=104$ V.

Each number is the value of the single leg table times 0.612; for example $0.220\cdot 0.612=0.135$. Missing rows such as $m_f$, $3m_f$ and $2m_f\pm 3$ are multiples of 3 and cancel.

## 38. Three-phase PWM, live
The red and orange curves are the references of legs A and B. The output is the line voltage $v_{AB}$.

- Compare "One leg" with "Three-phase, line": the bar at $m_f$ vanishes, the sidebands stay.
- Raise $m_a$ above 1: the harmonics 5 and 7 appear, but the 3rd does not.
- At large $m_a$ the wave becomes the $120°$ block of the six-step inverter and the fundamental reaches $1.10\,V_d$ peak.

## 39. Voltage Levels?
In the linear region each leg gives $\hat V_{AN1}=m_a\frac{V_d}{2}$. The line voltage is $\sqrt 3$ times larger, and $\sqrt 2$ converts to rms:

$$V_{l-l,rms}=\frac{\sqrt 3}{2\sqrt 2}\,m_aV_d=0.612\,m_aV_d$$

**Example:** a rectifier on a 400 V grid gives about $V_d=540$ V. The largest line voltage is then $0.612\cdot 540=331$ V. A 400 V motor does not get its rated voltage with SPWM. The next lecture shows how to gain 15 %.

**Figure.** The fundamentals of the three legs against the midpoint $o$. The line voltage joins the tips of two phasors. The triangle has two equal sides with 120° between them, so its long side is $2\sin60°=\sqrt3$ times the short one.

Both parts of 0.612 come from here: $\frac{\sqrt3}{\sqrt2}$ from the phasors and the rms value, $\frac12$ from the leg that can reach only $\pm V_d/2$.

## 40. Voltage Levels?
In overmodulation the fundamental grows more slowly than $m_a$. The limit is square wave operation, the six-step inverter:

$$V_{l-l,rms}=\frac{\sqrt 3}{\sqrt 2}\cdot\frac{4}{\pi}\cdot\frac{V_d}{2}=0.78\,V_d$$

Note that $m_a$ does not belong in this formula any more. In square wave operation the output does not depend on $m_a$, only on $V_d$. The harmonics are $0.78V_d/h$ for $h=6n\pm1$. With 540 V the limit is 421 V, against 331 V in the linear region.

**Figure.** A drive on a 400 V grid with a diode rectifier. The motor is built for 400 V. SPWM in the linear region reaches 331 V, 17 % too little. The square wave gives 421 V, but with 31 % voltage distortion. The gap between 331 V and 400 V is the reason for the methods of the next lecture.

## 41. Voltage Levels?
The same curve as for one leg, with the line voltage on the vertical axis: 0.612 at the end of the linear region, 0.78 for the square wave, a gain of 27 %.

Many motor drives use all three regions. At low speed they work in the linear region with a good current waveform. Near the rated speed the back EMF needs more voltage, and the drive goes into overmodulation or six-step operation. The harmonics are then acceptable, because the output frequency is high.

## 42. Three-Phase Inverter: DC Link Current
The DC side of the inverter sees only pieces of the phase currents. $S_A=1$ when the upper switch or diode of leg A conducts, otherwise 0. In the zero states (all upper or all lower on) $i_d=0$, because the three currents add to zero.

**Click 1.** The power on both sides is equal: $V_dI_d=\frac32\hat V_{AN1}\hat I_o\cos\varphi$ with $\hat V_{AN1}=m_aV_d/2$. The example gives 14.4 A, the dashed line.

**Click 2.** The rectifier or the battery supplies the average, the capacitor supplies everything else. The formula is the rms value of $i_d-I_d$ for sinusoidal PWM with sinusoidal phase currents and $f_s\gg f_1$. It is written with rms values, $I_o$ is the rms phase current. Its derivation averages $i_d^2$ over a carrier period and then over 60° of the output. A simulation with a high carrier frequency gives the same values within 0.2 %.

**Click 3.** More than half of the phase current flows through the capacitor. This current heats it through its series resistance (ESR) and decides about its lifetime, so DC-link capacitors are often chosen by current and not by capacitance.

Compare with the single-phase inverter of lecture 5: there is no pulsation at twice the output frequency, because the output power of a balanced three-phase system is constant. The capacitance can therefore be much smaller. The currents of the upper graph are drawn for $m_f=21$. The formula leaves out the ripple of the rectifier.

## 43. Three-Phase Inverter: Losses
The loss of one transition was derived in EE463, "Practical Switch: Losses". Here the current is a sine wave, so we average over one output period.

**Click 1, conduction.** Model the IGBT as $v_{CE}=V_{CE0}+r\,i$. In the positive half wave $T_{A+}$ carries the current for the part $D$ of each carrier period, $D_{A-}$ for the part $1-D$. The current is $\hat I\sin\omega t$ and the voltage leads it by $\varphi$. Averages over the whole period:

$$\overline{D\,i}=\frac{1}{2\pi}\int_0^{\pi}\frac{1+m_a\sin(\theta+\varphi)}{2}\,\hat I\sin\theta\,d\theta=\hat I\left(\frac{1}{2\pi}+\frac{m_a\cos\varphi}{8}\right)$$

and in the same way $\overline{D\,i^2}=\hat I^2\left(\frac18+\frac{m_a\cos\varphi}{3\pi}\right)$. For the diode replace $D$ by $1-D$ and use its own voltage and resistance.

**Click 2, switching.** The energy per period of the carrier is nearly proportional to the current. The average of a half sine over the full period is $\hat I/\pi$, hence $f_s/\pi$. Data sheets give $E_{sw}$ at one voltage and current; scale it in proportion.

**Click 4.** Data of the example: $V_d=540$ V, 20 A rms ($\hat I=28.3$ A), $m_a=0.8$, $\cos\varphi=0.85$. IGBT: 1.0 V and 25 mΩ. Diode: 1.1 V and 20 mΩ. $E_{sw}=13$ mJ at 600 V and 50 A, which scales to 6.6 mJ. These are typical values for a 1200 V, 50 A module, not those of a certain type. The output power is $\frac32\cdot0.8\cdot270\cdot28.3\cdot0.85=7.8$ kW.

At 8 kHz the switching loss is already more than half of the total. At 20 kHz the losses would be about 340 W and need a larger heat sink. SiC MOSFETs have a much smaller $E_{sw}$, which makes high frequencies possible.

## 44. Harici Slaytlar
"Harici slaytlar" means additional slides. The rest of the lecture covers the push-pull inverter and compares how well the single-phase inverters use their switches.

## 45. Push-Pull Inverter
The figure is the push-pull DC-DC converter. Two switches on the primary side connect the two halves of the winding in turn to the source, and the transformer sees an alternating voltage.

For an inverter we stop at the secondary winding: without the rectifier diodes and the DC filter the output is AC. The control must now make a sine wave by PWM.

## 46. Push-Pull Inverter
The positive pole of the source is connected to the centre tap.

- $T_1$ on: $V_d$ is across the upper half, the undotted end is positive, and $v_o=+V_d/n$ with the dots of the figure.
- $T_2$ on: $V_d$ is across the lower half with the other direction, and $v_o=-V_d/n$.

$D_1$ and $D_2$ carry the current when the load returns energy. When $T_1$ turns off with an inductive load, the current continues through $D_2$: the magnetic coupling moves it to the other half winding.

## 47. Push-Pull Inverter
The figure shows the push-pull inverter with sinusoidal PWM. $T_1$ and $T_2$ are closed in turn.

- **$T_1$ closed:** the battery drives the upper half of the primary winding. The output is $+V_d/n$.
- **$T_2$ closed:** the battery drives the lower half, in the opposite direction. The output is $-V_d/n$.
- The other half of the winding has the same voltage by induction. It adds to the battery voltage, so the open switch must hold $2V_d$, here 24 V.
- When the load current has not yet changed its sign, it flows through the diode of the closed switch back to the battery.

The output has only two levels, like bipolar PWM of a full bridge. With $n:1$ as the ratio of one primary half to the secondary, the fundamental in the linear region is

$$\hat V_{o1}=m_a\frac{V_d}{n}\qquad(m_a\le1)$$

**Click 3:** a 12 V battery and a 230 V output (325 V peak) with $m_a=0.9$ need $n=0.9\cdot 12/325=0.033$: the secondary has 30 times the turns of one primary half. The slider sets this number $1/n$.

## 48. Push-Pull Inverter
- The current passes through one transistor. In a full bridge it passes through two in series.
- **Example in the figure:** a 12 V battery and a drop of 1 V per closed switch. In the full bridge 10 V are left for the load, 17 % is lost. In the push-pull 11 V are left for the winding, 8 % is lost. At 400 V this difference would not matter.
- Both transistors are connected to the negative rail. One gate supply serves both, without isolation or bootstrap circuit.

Typical applications are small inverters fed from a battery.

## 49. Push-Pull Inverter
When $T_1$ is on, $V_d$ is across the upper half winding. The lower half has the same number of turns and is coupled to it, so the same voltage appears there. The open transistor $T_2$ sees the sum: $V_T=2V_d$, plus the spike of the leakage inductance.

With a 400 V link the transistors would need more than 800 V, so the circuit is used at low input voltages. The two primary halves must be wound closely together: the energy in the leakage inductance between them is lost or must be handled by a snubber at every switching. A small inequality of the two on-times also drives the core towards saturation.

**Figure.** The voltage across $T_1$. While $T_2$ conducts it is $2V_d$. After the turn-off of $T_1$ the leakage inductance rings with the capacitance of the transistor, as in the switching cell of EE463. The curve is solved for a 12 V battery, 10 A, 20 nH of leakage, 10 nF and 0.15 Ω: the peak is 37 V, three times the battery voltage. The estimate is $2V_d+I\sqrt{L/C}=24+14=38$ V. The transistors of such an inverter need a rating of 55 or 60 V.

## 50. Switch Utilization in Single Phase Inverters
Switch utilization tells how much output power we get for the switch capacity we pay for:

$$\text{utilization}=\frac{V_{o1}I_{o,max}}{q\,V_TI_T}$$

$q$ is the number of switches, $V_T$ and $I_T$ are the peak voltage and the peak current of each switch, $V_{o1}$ and $I_{o,max}$ are rms values. A ratio of 0.16 means that switches of about 6 kVA in total are needed for 1 kVA of output.

It is the largest for the square wave, because this gives the highest fundamental from the same $V_d$.

## 51. Switch Utilization in Single Phase Inverters
**Voltage.** When one switch is on, the other one blocks the full DC link: $V_T=V_{d,max}$, although the output is only $\pm V_d/2$.

**Current.** Each switch carries the peak of the sinusoidal load current. With the rms value $I_{o,max}$ the peak is $\sqrt 2\,I_{o,max}$.

In practice you would add a margin for voltage spikes and overload. The comparison uses the ideal values.

**Figure.** The upper switch in square-wave operation, with a sinusoidal load current that lags by 40° (an example). In the first half period the switch is on. The current starts in the diode $D_+$ and then passes the transistor $T_+$. In the second half the switch blocks $V_{d,max}$. The rating must cover the peak of both, although they never occur at the same time.

## 52. Switch Utilization in Single Phase Inverters
The fundamental of the square wave has the rms value $V_{o1}=\frac{4}{\pi\sqrt 2}\cdot\frac{V_d}{2}$. Insert everything:

$$\frac{\dfrac{4}{\pi\sqrt 2}\dfrac{V_d}{2}\,I_o}{2\cdot V_d\cdot\sqrt 2\,I_o}=\frac{4}{8\pi}=\frac{1}{2\pi}\approx 0.16$$

$V_d$ and $I_o$ cancel, so the result depends only on the topology.

**Click 3** shows the same as areas. Each red rectangle is the rating of one switch: its height is the peak voltage $V_T$, its width the peak current $I_T$. The green rectangle is the output power $V_{o1}I_o$ in the same scale. It is 0.16 of the red area.

## 53. Switch Utilization in Full Bridge Inverter
Each switch blocks $V_d$ and carries $\sqrt 2I_o$, as in the half bridge. There are four switches and the output voltage is twice as high. Both the output and the capacity double:

$$\frac{\frac{4}{\pi\sqrt 2}V_dI_o}{4\cdot V_d\cdot\sqrt 2I_o}=\frac{1}{2\pi}\approx 0.16$$

So with the same devices the full bridge delivers twice the power, but it does not use each device better.

The areas of the last click are drawn for the same output power as on the previous slide. The voltage is twice as high, so half the current is enough. There are four switches of half the size. The red area together is the same.

## 54. Switch Utilization in Push-Pull Inverter
The switch that is open is drawn in red.

- **Voltage:** it sees $2V_{d,max}$, the battery voltage and the induced voltage of its winding half.
- **Current:** the load current is divided by the turns ratio. The peak in the primary is $\sqrt 2\,I_{o,max}/n$.
- **Output:** a square wave of $\pm V_d/n$ has the fundamental $\frac{4}{\pi\sqrt 2}\frac{V_{d,max}}{n}$ rms.

The transistors have twice the voltage rating of those in a full bridge, but there are only two of them.

## 55. Switch Utilization in Push-Pull Inverter
$$\frac{\dfrac{4}{\pi\sqrt 2}\dfrac{V_d}{n}I_o}{2\cdot 2V_d\cdot\sqrt 2\,\dfrac{I_o}{n}}=\frac{4}{8\pi}=\frac{1}{2\pi}\approx 0.16$$

The turns ratio cancels. In the figure each of the two rectangles is twice as high as in the full bridge, because each transistor holds $2V_d$. Two of them give the same red area as the four switches of the full bridge.

## 56. Switch Utilization: Comparison
The three circuits are drawn for the same dc voltage $V_d$ and the same output of 1 kVA. The red rectangles are the ratings $V_T\times I_T$ of the switches, the green one is the output $V_{o1}\times I_o$. All areas have the same scale.

- **Half bridge:** half the output voltage, so twice the current. Two switches with a high current rating.
- **Full bridge:** four switches with half of this current. It is the usual choice above some hundred watts.
- **Push-pull:** two switches with the same current as in the full bridge, for $n=1$, but twice the voltage. Only one switch is in the current path, so it suits batteries.

The red area is always 6.28 kVA. The switches are cut in a different way, but you pay for the same amount. The choice therefore depends on the voltage drop, the gate drive, the split dc link and the transformer.

## 57. Switch Utilization in Linear Region
With SPWM the fundamental is smaller than that of the square wave by the factor $m_a\big/\frac{4}{\pi}=\frac{\pi}{4}m_a$. The ratings of the switches stay the same, so

$$\frac{1}{2\pi}\cdot\frac{\pi}{4}m_a=\frac{m_a}{8}$$

At $m_a=1$ this is 0.125. For 1 kVA of output we need switches with 8 kVA in total, in theory. With the usual margins for voltage and current the real number is higher. This is the price of a good waveform.

**Figure.** The utilization grows with $m_a$, because the switch ratings are fixed and only the output voltage changes. At $m_a=0.5$ only 1/16 of the installed switch capacity is used. The dashed line is the limit of the square wave.
