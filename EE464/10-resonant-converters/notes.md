## 2. Advantages of High Switching Frequency?
A filter must remove the ripple at the switching frequency. The higher this frequency, the less energy the inductor and capacitor store in each cycle, so they can be smaller for the same ripple. With the same filter, the ripple itself falls. A transformer behaves the same way: the peak flux is proportional to $V/(NfA_c)$, so at higher $f$ a smaller core area $A_c$ carries the same voltage.

The price is loss. A switch dissipates a fixed energy each time it turns on and off, so the switching loss is $P_{sw}=(E_{on}+E_{off})f_s$. Core and winding losses also grow with frequency. Resonant converters attack the first term: they reduce $E_{on}$ and $E_{off}$ so that $f_s$ can rise.

The last click brings the figure. It shows both sides for one converter: a buck converter from 400 V to 200 V with 20 A and a ripple of 4 A.

- Upper plot: $L=\frac{V_dD(1-D)}{f_s\,\Delta I}$. At 100 kHz this gives 250 µH. Ten times the frequency needs only 25 µH.
- Lower plot: the switching loss of the example in EE463, $\frac12V_dI(t_{on}+t_{off})f_s$ with 50 ns for each transition. At 100 kHz it is 40 W, at 1 MHz it would be 400 W.

## 3. Switching Loss
At turn-on the collector current rises, and even overshoots, while $V_{CE}$ is still high. At turn-off $V_{CE}$ rises to its full value, with an overshoot, before the current has fallen. The power is the product of the two curves. The shaded areas under the power curve are the energies $E_{on}$ and $E_{off}$.

During conduction the current is large but $V_{CE}$ is only a volt or two, so the power is low and constant.

- Conduction loss depends on the current and the duty cycle, not on $f_s$.
- Switching loss is $(E_{on}+E_{off})f_s$. Double the frequency and it doubles.

## 4. Hard Switching vs. Soft Switching
Hard switching: voltage and current overlap during the transition. Both are large at the same instant, and the triangle under the two curves shows the loss.

Soft switching: the circuit keeps one of the two quantities near zero until the other has finished changing. Here the current rises only after the voltage has fallen, so the overlap and the loss almost disappear. The slower change also reduces $di/dt$, $dv/dt$ and electromagnetic interference.

## 5. Hard Switching vs. Soft Switching
The axes are the voltage across the switch and the current through it. The switch rests at two points: on at $(0, I_{on})$ and off at $(V_{off}, 0)$. Every transition is a path between them. The power at any instant is the product of the two coordinates, so a path far from both axes means a high loss.

- Hard switching goes round the outside. It passes close to full voltage and full current together, and with overshoots it can leave the safe operating area (SOA), which can destroy the device.
- Soft switching stays close to the axes. One of the two quantities is always small.

A snubber also pushes the path towards the axes, but it usually burns the energy in a resistor. A resonant circuit returns it.

## 6. Hard Switching vs. Soft Switching: Losses
The numbers continue the example of EE463: 400 V, 20 A, 50 ns for each transition, $C_{oss}=200$ pF. Two effects are added that the triangle leaves out.

**Hard switching.** $\frac12C_{oss}V_d^2$ is the energy stored in the switch itself while it blocks. At turn-on it burns inside the channel. $Q_{rr}V_d$ is the loss by the recovery charge of the diode, here 100 nC. Click 1 adds the three parts.

**Click 2, soft switching.** At turn-on the voltage is already zero, so the turn-on part, the $C_{oss}$ energy and the diode recovery disappear. At turn-off the current of the switch falls linearly in $t_f$, and the rest of $I$ charges the capacitor $C$. The voltage then rises as $v=\frac{I\,t^2}{2Ct_f}$. Integrate $v\cdot I(1-t/t_f)$ from 0 to $t_f$, and the result is $\frac{I^2t_f^2}{24C}$. This holds while $v$ stays below $V_d$, and here it reaches 250 V.

The capacitor is only allowed together with zero-voltage turn-on. In a hard-switched circuit its energy, $\frac12\cdot2\,\text{nF}\cdot(400\,\text{V})^2=160$ µJ, would be lost in the switch at every turn-on.

**Click 3.** Assume that the heat sink can remove 60 W per switch. Conduction takes 10 W of it (50 mΩ, $D=0.5$). For the soft-switched circuit 25 % more is assumed, because resonant currents have a higher rms value. Hard switching reaches the limit at 110 kHz, soft switching at 2.3 MHz. In practice the losses in the cores, windings and gate drivers set the limit earlier, often at a few hundred kilohertz.

## 7. Resonant Converters
An LC circuit makes voltages and currents swing through zero. The converter switches at those instants.

- **Zero-voltage switching (ZVS):** the voltage across the switch is zero when it changes state. This suits MOSFETs, because the energy $\frac{1}{2}C_{oss}V^2$ in their output capacitance is not lost at turn-on.
- **Zero-current switching (ZCS):** the current in the switch is zero when it changes state. This suits IGBTs, which have a tail current at turn-off, and thyristors, which can only turn off at zero current.

The figure shows voltage, current and gate signal of the switch.

- Left, ZVS: the resonant circuit brings $v$ down to zero before the gate signal comes. The diode of the switch conducts for a short time and holds the voltage at zero. This is the moment to turn on.
- Right, ZCS: the resonant circuit brings $i$ down to zero. While the current is negative it flows in the diode. The gate can be switched off in this time. The voltage rises only afterwards.

In both cases the product $v\cdot i$ is zero during the transition.

## 8. Resonant Converters
The three groups differ in where the resonant circuit (purple) sits.

- **Click 2, resonant switch converters:** a normal dc-dc converter, here a buck, with a small $L_r$ and $C_r$ around the switch. The current makes one resonant pulse and returns to zero, and the switch opens there. They shape only the switching interval.
- **Click 3, load resonant converters:** the LC tank lies in the path of the power, between a bridge and the load. The bridge applies a square wave, but the current is nearly a sine wave. The frequency controls the power.
- **Click 4, resonant dc-link converters:** the input voltage of an inverter oscillates between zero and about $2V_s$. All inverter switches change their state at the zeros, marked in green.

The lecture treats the first group in detail and then the second. The third comes at the end.

## 9. Review: RLC Resonant Circuits
In a series circuit all elements carry the same current. The impedance is
$$Z=R+j\left(\omega L-\frac{1}{\omega C}\right)$$
The inductor voltage leads the current by 90° and the capacitor voltage lags it by 90°, so these two voltages oppose each other. Two quantities describe the circuit: the resonant frequency $\omega_0=1/\sqrt{LC}$ and the characteristic impedance $Z_0=\sqrt{L/C}$. Both return in every formula of this lecture.

## 10. Review: RLC Resonant Circuits
At $\omega_0=1/\sqrt{LC}$ the reactances are equal and cancel. The impedance falls to its minimum, $Z=R$, so the current $I=V/R$ is at its maximum and in phase with the voltage.

- Below $\omega_0$ the capacitor dominates and the current leads the voltage.
- Above $\omega_0$ the inductor dominates and the current lags the voltage.

This decides later whether a converter switches at zero current or at zero voltage. A common mistake is to think that the voltages on $L$ and $C$ are also zero at resonance. Only their sum is zero. Each one can be $Q=\omega_0L/R$ times the source voltage.

## 11. Review: RLC Resonant Circuits: Impedance and Q
Both axes of the upper plot are logarithmic. The reactance of the inductor rises with frequency, that of the capacitor falls. They cross at the resonant frequency. Their value at the crossing is the characteristic impedance $Z_0$. The black curve is the magnitude of the total impedance. At resonance only $R$ remains.

- Click 1: insert $\omega_0=1/\sqrt{LC}$ into $\omega_0L$ to obtain $\sqrt{L/C}$.
- Click 2: at resonance the current is $V/R$. The voltage on the capacitor is this current times $Z_0$, which is $\frac{Z_0}{R}V=QV$.
- Click 3: with a source of only 10 V the capacitor sees 63 V. Resonant components must be chosen for these voltages, not for the voltage of the source.

The lower plot shows the phase. Below $f_0$ the circuit behaves as a capacitor, above $f_0$ as an inductor. The change is sharper for a high $Q$. An inverter that feeds this circuit gets zero-voltage switching only on the inductive side.

## 12. Review: RLC Resonant Circuits
The figure shows a series RLC circuit with a source of 10 V. Move the frequency through the resonance.

- **Below $f_0$:** the capacitor has the larger voltage. The current leads the source.
- **At $f_0$:** $V_L$ and $V_C$ have the same size and opposite direction. They cancel, and the source sees only $R$. The current has its largest value $V/R$, in phase with the voltage.
- **Above $f_0$:** the inductor has the larger voltage. The current lags.

Increase $Q$ at resonance: the source still gives 10 V, but there are 60 V across $L$ and across $C$ for $Q=6$. A resonant converter needs components for this voltage.

The first two links are simulations of the same circuit. The third link is a video about signal transmission and reflection.

## 13. Resonant Switch Converter: Zero Current Switching
This is a buck converter with two small additions: $L_r$ in series with the switch and $C_r$ across the freewheeling diode. The output filter $L_o$, $C_o$ is the usual one.

$L_o$ is much larger than $L_r$, so its current hardly changes during one switching period. Replace the output filter and the load by a constant current source $I_o$. What remains is a source $V_s$, the switch, $L_r$, $C_r$, the diode and $I_o$. The next slides solve this small circuit interval by interval.

$L_r$ limits how fast the switch current can rise, which gives a soft turn-on. The resonance with $C_r$ brings the current back to zero, which gives a soft turn-off.

## 14. Operating Mode: t < 0
The switch is open and carries no current. The load current $I_o$ must flow somewhere, so it freewheels through the diode: $i_d=I_o$. The conducting diode holds the capacitor voltage at $v_C=0$. The full source voltage $V_s$ lies across the open switch.

## 15. Operating Mode: 0 < t < t_1
The switch closes at $t=0$. Its current is $i_L$, and the inductor forces it to start from zero, so the turn-on is at zero current.

KCL gives $i_d=I_o-i_L$. While $i_L<I_o$ the diode still conducts and keeps $v_C=0$. The whole source voltage is then across $L_r$, so $i_L$ rises along a straight line. The interval ends at $t_1$, when $i_L=I_o$ and the diode current reaches zero.

## 16. Operating Mode: t_1 < t < t_2
At $t_1$ the inductor carries the whole load current and the diode turns off. It no longer clamps $v_C$. The surplus current $i_C=i_L-I_o$ now charges $C_r$, and $L_r$ and $C_r$ form a resonant circuit driven by $V_s$.

The current $i_L$ keeps rising while $v_C<V_s$, because $v_L=V_s-v_C$ is still positive. It peaks when $v_C=V_s$ and then falls.

## 17. Operating Mode: t_1 < t < t_2
Without resistance this circuit would oscillate for ever: $v_C$ between 0 and $2V_s$, and $i_L$ around $I_o$ with the amplitude $V_s/Z_0$. If $V_s/Z_0>I_o$, the current passes through zero on its way down. That zero crossing is the chance to open the switch without loss. If the switch stayed closed and could conduct both ways, $i_L$ would become negative and return energy to the source.

## 18. Operating Mode: t_2 < t < t_3
At $t_2$ the current $i_L$ reaches zero. Open the switch here: there is no current to interrupt, so there is no turn-off loss and no voltage spike from $L_r$. This is zero-current switching.

A thyristor does this by itself. It conducts in one direction only and turns off when its current reaches zero, so the exact instant of the command does not matter. A transistor with a series diode behaves in the same way.

The figure is calculated for $I_oZ_0/V_s=0.6$. The dashed curve continues the oscillation for a switch that stays closed and conducts in both directions. The purple part is the time window for a switch with an antiparallel diode: the current flows back to the source, and the transistor can be turned off at any moment inside it.

## 19. Operating Mode: t_2 < t < t_3
The switch branch is open. The load current can only come from the capacitor, so $i_C=-I_o$. A constant current means that $v_C$ falls along a straight line until it reaches zero at $t_3$.

The switch loss is small but not exactly zero. The voltage across the switch jumps from 0 to $V_s-v_C$ at $t_2$, and its own output capacitance must be charged and discharged in every cycle.

## 20. Initial Mode: t_3 < t < T
At $t_3$ the capacitor voltage reaches zero. The diode becomes forward biased, takes over $I_o$ and stops $v_C$ from going negative. The circuit is back in its first state and waits for the next turn-on at $T$. The switch current is zero, so the next turn-on is again soft.

Four intervals make one period: linear charging, resonance, linear discharge, freewheeling.

## 21. Analysis of the Operating Modes
Read the curves together, interval by interval.

- 0 to $t_1$: $i_L$ rises linearly to $I_o$, and $v_C$ stays at zero.
- $t_1$ to $t_2$: resonance. The peak of $i_L$ is $I_o+V_s/Z_0$. The peak of $v_C$ is $2V_s$, a quarter of a resonant period later, when $i_L$ has fallen back to $I_o$.
- $t_2$ to $t_3$: $i_L=0$, and $v_C$ falls linearly.
- $t_3$ to $T$: both are zero and the diode carries $I_o$.

The switch may open anywhere between $t_2$ and $t_3$, as long as it blocks negative current. If it is still on after $t_3$, a new cycle starts at once.

## 22. Zero current switching, live
Follow the red path to see which elements carry current in each interval. The lower left plot is the path of the switch in the plane of $v_{sw}$ and $i_{sw}$. It runs only along the two axes, so the product is always zero. The dashed rectangle is the hard-switched path.

Try two things:

- Move $I_oZ_0/V_s$ above 1. The ringing is then smaller than the load current, $i_L$ never returns to zero, and soft switching is lost.
- Change $f_s$. The pulse keeps its shape, and only the freewheeling time changes. The output voltage is the average of $v_C$, the shaded area divided by the period.

## 23. Operating Mode: 0 < t < t_1
The diode holds $v_C=0$, so the inductor sees the constant voltage $V_s$. From $V_s=L_r\,di_L/dt$ and $i_L(0)=0$ follows $i_L=V_st/L_r$. Set $i_L=I_o$ to obtain $t_1=I_oL_r/V_s$.

In normalised form, $\omega_0t_1=I_oZ_0/V_s$. This ratio, call it $x$, describes the whole operating point. A heavier load makes this interval longer.

The figure marks the interval in the complete cycle. The following slides use the same figure and mark the next intervals. It is calculated for $x=0.6$.

## 24. Operating Mode: t_1 < t < t_2
Kirchhoff's voltage law round the loop $V_s$, $L_r$, $C_r$ gives $V_s=L_r\,di_L/dt+v_C$, which is the equation shown. The second equation is Kirchhoff's current law: $C_r\,dv_C/dt=i_L-I_o$.

The initial conditions are $i_L(t_1)=I_o$ and $v_C(t_1)=0$. Both follow from continuity: an inductor current and a capacitor voltage cannot jump.

## 25. LC Circuit: Solution
The two equations of the slide before have two unknowns, $i_L$ and $v_C$. Differentiate the first one: $V_s$ is constant, so $L_r\frac{d^2i_L}{dt^2}=-\frac{dv_C}{dt}$. The second one replaces $\frac{dv_C}{dt}$ by $\frac{i_L-I_o}{C_r}$.

- Click 1: the general solution is the constant $I_o$ plus an oscillation with two free constants. It is the value around which the current swings.
- Click 2: the inductor current cannot jump. At $t_1$ it is exactly $I_o$, so the cosine term is zero.
- Click 3: the capacitor voltage cannot jump either. It is zero at $t_1$, so the full source voltage lies across $L_r$. The slope of the sine term, $\omega_0B$, must be $V_s/L_r$.
- Click 4: with $\omega_0L_r=Z_0$ the amplitude is $V_s/Z_0$. The peak current of the switch is $I_o+V_s/Z_0$.

The same three steps solve every resonant interval of this lecture: write the oscillation around its final value, then use the initial current and the initial voltage. Only the numbers change. The circuit is assumed to be lossless.

## 26. Operating Mode: t_1 < t < t_2
This is the result of the slide before. $Z_0$ sets the amplitude and $\omega_0$ the speed of the oscillation.

Set $i_L=0$ to find $t_2$. The inverse sine must be taken on its second branch, because the current first goes through its peak:
$$\omega_0(t_2-t_1)=\pi+\sin^{-1}\frac{I_oZ_0}{V_s}$$
The figure shows both solutions. A calculator returns a negative angle for $\sin^{-1}(-I_oZ_0/V_s)$, the grey point, which lies before $t_1$. The red point is the instant at which the current really reaches zero. A solution exists only if $I_oZ_0\le V_s$. This is the condition for zero-current switching, and it limits the load current.

## 27. Operating Mode: t_1 < t < t_2
Insert $i_L(t)$ into $v_C=V_s-L_r\,di_L/dt$. The derivative of the sine gives $V_s\cos\omega_0(t-t_1)$, so $v_C=V_s[1-\cos\omega_0(t-t_1)]$.

The cosine reaches $-1$ after half a resonant period, and then $v_C=2V_s$. The freewheeling diode must block this voltage, twice the value in an ordinary buck converter. The switch must also carry the higher peak current $I_o+V_s/Z_0$. Resonant converters save switching loss but need devices with higher ratings.

In the figure compare the two curves. The voltage is highest at the instant at which $i_L$ crosses $I_o$ on its way down, because then $i_C=0$. When $i_L$ reaches zero at $t_2$, the voltage is already a little lower than $2V_s$.

## 28. State Plane: the Cycle in One Picture
The picture has no time axis. Each point is one state of the resonant circuit, and the state moves clockwise. The current is multiplied by $Z_0$, so both axes are in volts and an oscillation becomes a circle.

The cycle for $Z_0I_o=0.6V_s$, in red:

- 0 to $t_1$: up along the vertical axis. The diode holds $v_C=0$ while $i_L$ rises.
- $t_1$ to $t_2$: an arc around the point $(V_s,\,Z_0I_o)$. This is the state at which the circuit would rest.
- $t_2$ to $t_3$: back along the horizontal axis. The switch is open and $I_o$ discharges $C_r$.

**Clicks 1 and 2.** Move the constants to the left side, square both equations and add them. $\cos^2+\sin^2=1$ removes the time.

**Click 3.** The centre lies at the height $Z_0I_o$ and the radius is $V_s$. If the centre is higher than the radius, the circle does not touch the horizontal axis. The orange circle is drawn for $Z_0I_o=1.25V_s$. The current never reaches zero and the switch cannot open softly. The condition needs no calculation of times.

**Click 4.** The limit is $I_o=V_s/Z_0=1.2$ A. The peak values can also be read directly: $2V_s$ for the voltage and $Z_0I_o+V_s$ for the current. The angle of the arc, divided by $\omega_0$, is the time $t_2-t_1$.

## 29. Operating Mode: t_2 < t < t_3
The switch is open and the constant current $I_o$ discharges $C_r$, so $dv_C/dt=-I_o/C_r$. The voltage falls linearly from its value at $t_2$:
$$v_C(t)=v_C(t_2)-\frac{I_o}{C_r}(t-t_2)$$
Set it to zero to obtain $t_3-t_2=C_rv_C(t_2)/I_o$.

A light load discharges the capacitor slowly. This interval then becomes very long, and it limits the highest switching frequency. With no load at all, $v_C$ would never return to zero.

## 30. Operating Mode: t_3 < t < T
The first three intervals have lengths fixed by $L_r$, $C_r$, $V_s$ and $I_o$. The controller cannot change them. Only the freewheeling time $T-t_3$ is free, and therefore the period $T$.

This is frequency control: a pulse of constant shape, repeated more or less often. The upper limit is $f_s<1/t_3$, because the capacitor must be empty before the next pulse starts. An ordinary buck converter does the opposite: it keeps $T$ constant and changes the on-time.

The figure shows $v_C$ at two frequencies. The pulse is the same in both rows. At the low frequency the converter waits longer between the pulses, and the average voltage, the green line, is lower. $V_o$ is the average of $v_C$, because $L_o$ has no average voltage.

## 31. Derivation of the Output Voltage
In steady state the lossless $L_r$ and $C_r$ return all the energy that they store. The source therefore delivers in one period exactly what the load receives:
$$V_s\int_0^{T}i_L\,dt=V_oI_oT$$

The integral has three parts:

- 0 to $t_1$: a triangle of area $I_ot_1/2$.
- $t_1$ to $t_2$: the load takes $I_o(t_2-t_1)$.
- In the same interval $C_r$ is charged to $v_C(t_2)$. This charge later feeds the load from $t_2$ to $t_3$, so it equals $I_o(t_3-t_2)$.

Divide by $I_oT$ to obtain the formula. The bracket is smaller than $t_3$, and $t_3<T$, so $V_o<V_s$: the circuit is a buck converter. The output rises with $f_s$.

The figure shows these parts. The blue area goes directly to the load. The purple area above $I_o$ charges $C_r$. In the hatched corner before $t_2$ the current is already smaller than $I_o$, and $C_r$ gives a part of the charge back. The net charge equals the dashed rectangle between $t_2$ and $t_3$. Move it there, and the total area is $I_o\left[\frac{t_1}{2}+(t_3-t_1)\right]$.

## 32. Analysis of the Operating Modes
The curves give $V_o/V_s$ against $f_s/f_0$ for different loads $r=R_L/Z_0$. A large $r$ is a light load.

Follow a horizontal line to keep $V_o$ constant. To hold $V_o/V_s=0.6$, the light load $r=10$ needs a much lower frequency than $r=1$. The reason is the discharge interval $C_rv_C(t_2)/I_o$: at light load each pulse delivers more volt-seconds. This is the weak point of the circuit. The frequency must follow the load, so the output filter has to be designed for the lowest frequency.

The curve $r=0.5$ stops at $V_o/V_s=0.5$. There $I_oZ_0=V_s$ and zero-current switching ends.

## 33. Example ( Hart 9-1)
Solve the example of the book on the board. The slide gives a problem of this type and reveals the results one by one. The last click shows the waveforms, calculated with the same numbers.

- $\omega_0=1/\sqrt{L_rC_r}=10^6$ rad/s, and $Z_0=\sqrt{L_r/C_r}=10$ Ω.
- Check: $I_oZ_0=10$ V is less than 12 V, so zero-current switching works.
- $t_1=I_oL_r/V_s=0.833$ µs.
- $t_2-t_1=(\pi+\sin^{-1}0.833)/\omega_0=4.13$ µs.
- $v_C(t_2)=12\,(1-\cos 4.13)=18.6$ V, so $t_3-t_2=1.86$ µs and $t_3=6.82$ µs. This is less than $T=10$ µs.
- $V_o=12\cdot 10^5\,(0.417+4.13+1.86)\cdot 10^{-6}=7.69$ V.

The peak inductor current is $1+12/10=2.2$ A and the peak capacitor voltage is 24 V. For $V_o=6$ V at the same current, reduce the frequency to 78 kHz. The highest possible frequency is $1/t_3=147$ kHz. The angle of the inverse sine is in radians.

## 34. Resonant Switch Converter: Zero Voltage Switching
Now $C_r$ sits across the switch, together with the antiparallel diode $D_s$. The voltage across the switch is $v_C$, and a capacitor voltage cannot jump. When the switch opens, its voltage therefore rises slowly while its current is already zero: a soft turn-off.

The resonance then brings $v_C$ back to zero. $D_s$ conducts and holds it there while the switch closes: a soft turn-on. In a real MOSFET, $D_s$ is the body diode, and the output capacitance is a part of $C_r$. Parasitic elements become useful. The output filter is again replaced by $I_o$.

## 35. Operating Mode: t < 0
The switch is closed and carries the full load current, $i_L=I_o$. The current is constant, so $v_L=0$, and the switch shorts $C_r$, so $v_C=0$. The voltage at the diode is $v_x=V_s$. The diode $D_1$ is reverse biased and off. Power flows directly from the source to the load.

## 36. Operating Mode: 0 < t < t_1
The switch opens at $t=0$. $I_o$ cannot stop, because $L_r$ and $L_o$ carry it, so it moves into $C_r$. A constant current charges a capacitor linearly:
$$v_C=\frac{I_o}{C_r}t$$
The switch voltage starts from zero, so the turn-off is soft. A larger $C_r$ makes it softer.

At the same time $v_x=V_s-v_C$ falls. At $t_1=V_sC_r/I_o$ it reaches zero and $D_1$ starts to conduct.

## 37. Resonant Switch Converter: Zero Voltage Switching
Look at the first interval, from 0 to $t_1$. The voltage $v_C$ rises in a straight line from 0 to $V_s$. The current $i_L$ is still $I_o$. The voltage $v_x$ falls in a straight line from $V_s$ to 0. The bar at the bottom shows that the switch has just opened.

## 38. Operating Mode: t_1 < t < t_2
At $t_1$ the diode $D_1$ turns on and holds $v_x=0$. It separates the load from the resonant circuit: $D_1$ carries $I_o-i_L$, and $V_s$, $C_r$ and $L_r$ form a closed loop. It starts with $v_C=V_s$ and $i_L=I_o$, so
$$v_C=V_s+I_oZ_0\sin\omega_0(t-t_1),\qquad i_L=I_o\cos\omega_0(t-t_1)$$

The peak voltage on the switch is $V_s+I_oZ_0$. The capacitor then discharges and $i_L$ becomes negative. At $t_2$ the voltage $v_C$ reaches zero. It would go negative, but $D_s$ turns on and takes over the negative $i_L$.

## 39. Resonant Switch Converter: Zero Voltage Switching
In the second interval $v_C$ is a sine half-wave on top of $V_s$. Its amplitude is $I_oZ_0$. It returns to zero only if $I_oZ_0\ge V_s$. This is the condition for zero-voltage switching. A light load therefore loses it, the opposite of the zero-current circuit, which loses it at heavy load.

The current $i_L$ is a cosine that swings from $+I_o$ to $-I_o$. At $t_2$ it is negative and flows back to the source through $D_s$.

## 40. Operating Mode: t_2 < t < t_3
$D_s$ conducts, so $v_C=0$. $D_1$ still conducts, so $v_x=0$. The full source voltage is across $L_r$, and $i_L$ rises linearly with the slope $V_s/L_r$, from its negative value through zero up to $I_o$.

Close the switch while $D_s$ conducts. Its voltage is then zero and the turn-on costs nothing. The time window ends when $i_L$ becomes positive. If the switch is still open at that moment, $D_s$ turns off, $C_r$ charges again and the chance is lost.

At $t_3$ the current reaches $I_o$, $D_1$ turns off at zero current, and $v_x$ jumps to $V_s$.

## 41. Initial Mode: t_3 < t < T
The switch carries $I_o$ and the source feeds the load directly, exactly as before $t=0$. The converter stays here until the controller opens the switch at $T$. The length of this interval is the control variable.

## 42. Resonant Switch Converter: Zero Voltage Switching
Compare the two circuits.

- Zero-current: the switch current is a pulse with a fixed on-time, and the diode sees $2V_s$.
- Zero-voltage: the switch voltage is a pulse with a fixed off-time, and the switch sees $V_s+I_oZ_0$, which is at least $2V_s$.

They are duals: voltage and current, on-time and off-time exchange their roles. The output voltage is the average of the third curve, $v_x$, because $L_o$ has no average voltage in steady state. $v_x$ equals $V_s$ only from $t_3$ to $T$, and a small triangle follows after $T$.

## 43. Zero Voltage Switching: Equations
The method is the same as for the zero-current circuit.

- 0 to $t_1$: the constant load current charges $C_r$. The interval ends when $v_C=V_s$ and $D_1$ turns on.
- Click 1: $V_s$, $L_r$ and $C_r$ now form a closed loop. The current oscillates around zero and the voltage around $V_s$. The initial values are $i_L=I_o$ and $v_C=V_s$.
- Click 2: $D_s$ holds $v_C=0$. The full $V_s$ lies across $L_r$, and the current rises linearly to $I_o$ at $t_3$.
- Click 3: read the condition from the state plane. The arc has its centre at $V_s$ on the horizontal axis and the radius $Z_0I_o$. It reaches the vertical axis only if the radius is at least $V_s$. The orange circle, with $Z_0I_o=0.7V_s$, does not.
- Click 4: $Z_0=\sqrt{L_r/C_r}=4.61$ Ω. The minimum current is $20/4.61=4.34$ A. At 5 A the peak is $20+23.1=43.1$ V.

Compare the two state planes. The zero-current circuit has a radius fixed by the voltage and loses soft switching at heavy load. The zero-voltage circuit has a radius fixed by the load and loses it at light load. The voltage stress of this circuit grows with the load current. This is its main drawback.

## 44. Zero voltage switching, live
Watch the capacitor branch, the diode $D_s$ and the switch take over the current from each other. The switch closes shortly after $D_s$ starts to conduct. Its trajectory in the lower left plot follows the axes.

- Move $I_oZ_0/V_s$ below 1. The voltage $v_C$ no longer returns to zero and soft switching is lost.
- Move it up to 3. Soft switching is safe, but the peak voltage grows to $4V_s$.
- Raise $f_s$. The shaded area under $v_x$ shrinks and $V_o$ falls. This is the opposite of the zero-current circuit.

## 45. Resonant Switch Converter: Zero Voltage Switching
How large is the output voltage? The figure shows the right part of the circuit and the voltage $v_x$ across the diode $D_1$, which the output filter sees.

Two ways lead to the answer: the energy balance used for the zero-current circuit, or the average of $v_x$. Here the average is quicker, because $v_x$ consists of straight lines only. In steady state the average voltage across $L_o$ is zero, so $V_o$ is the average of $v_x$: the blue area of one period divided by $T$. The next slide calculates it.

## 46. Resonant Switch Converter: Zero Voltage Switching
Write $v_x$ for each interval and integrate over one period.

- 0 to $t_1$: a triangle that falls from $V_s$ to 0, with the area $V_st_1/2$.
- $t_1$ to $t_3$: $D_1$ conducts, so the area is 0.
- $t_3$ to $T$: a rectangle with the area $V_s(T-t_3)$.

Add the areas and divide by $T$.

In the figure the interval from 0 to $t_3$ is fixed by the circuit and the load. Only the time from $t_3$ to $T$ is free.

## 47. Resonant Switch Converter: Zero Voltage Switching
The average is $V_o=\frac{V_s}{T}\left[\frac{t_1}{2}+T-t_3\right]$. With $f_s=1/T$ it becomes $V_o=V_s\left[1-f_s\left(t_3-\frac{t_1}{2}\right)\right]$. The times $t_1$ and $t_3$ are fixed by the circuit and the load, so $V_o$ falls when $f_s$ rises.

A numerical example: $V_s=20$ V, $L_r=1$ µH, $C_r=0.047$ µF, $I_o=5$ A, $f_s=100$ kHz.

- $Z_0=4.61$ Ω and $\omega_0=4.61\cdot10^6$ rad/s. $I_oZ_0=23.1$ V is above 20 V, so the condition holds.
- $t_1=0.188$ µs, $t_2-t_1=0.909$ µs, $i_L(t_2)=-2.49$ A, $t_3-t_2=0.374$ µs, so $t_3=1.47$ µs.
- $V_o=20\,[1-0.1\,(1.47-0.094)]=17.2$ V.
- The peak switch voltage is $20+23.1=43.1$ V.

The figure compares two frequencies. The off-time is the same in both rows. At the low frequency the switch stays closed for longer between two off-times, and the average is high. This is constant off-time control, the dual of the constant on-time of the zero-current circuit.

## 48. Resonant Switch Converter: Zero Voltage Switching
All curves start at 1: at a very low frequency the switch is almost always closed. They fall with $f_s$ because each cycle removes a fixed part of the voltage. The parameter is again $r=R_L/Z_0$, and now a small $r$, a heavy load, allows the wide range.

Each curve ends where $V_o/V_s=r$. At that point $I_oZ_0=V_s$, and for a smaller current zero-voltage switching is impossible. For $r=0.5$ the range is only 0.5 to 1. This is why the simple circuit suits a narrow range of loads.

## 49. Series Resonant Inverter
We now move from a resonant switch to a resonant load. A full bridge applies a square wave $\pm V_{dc}$ to a series circuit of $L$, $C$ and the load resistance. The two diagonal switch pairs conduct in turn for half a period each. The antiparallel diodes carry the current whenever it does not have the sign of the voltage.

$L$ and $C$ act as a band-pass filter. If the switching frequency is near $\omega_0$, the current is almost a pure sine wave, even though the voltage is square.

## 50. Series Resonant Inverter
The bridge applies a square wave to the tank and the load. Its fundamental has the amplitude $4V_{dc}/\pi$; the odd harmonics are $1/3, 1/5, \dots$ of it. Near resonance the tank passes the fundamental and blocks the rest, so the current is nearly a sine wave. The phasor analysis of the next slide is then accurate.

The switching frequency sets the power. At $f_s=f_0$ the load gets the most. Move away from $f_0$ and the voltage $V_o$ falls, faster for a high $Q$.

The frequency also decides the type of switching:

- $f_s>f_0$: the load is inductive and the current lags. After each switching it still flows in the old direction, through the diodes (purple). The switches then turn on at zero voltage.
- $f_s<f_0$: the load is capacitive and the current leads. It has already moved to the diodes when the switches open, so they turn off at zero current. But the other pair must turn on against conducting diodes, with recovery losses.

This is why most of these inverters work above resonance.

## 51. Series Resonant Inverter
Keep only the fundamental and use phasors. The resistor forms a voltage divider with the two reactances:
$$\frac{V_o}{V_i}=\frac{R}{\sqrt{R^2+\left(\omega L-\frac{1}{\omega C}\right)^2}}$$
With $Q=\omega_0L/R$ this becomes
$$\frac{V_o}{V_i}=\frac{1}{\sqrt{1+Q^2\left(\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}\right)^2}}$$
The divider can never give more than 1, so the series resonant inverter cannot raise the voltage.

## 52. Series Resonant Inverter: Transfer Function
The figure is calculated for the numbers on the slide. The red current contains all harmonics of the square wave. The dashed black curve is the current of the fundamental alone. The two are almost equal: the third harmonic of the current is only 5 % of the fundamental. This is why the phasor circuit is good enough. The method is called fundamental harmonic approximation.

- Click 1: the output voltage is the part of $V_i$ that lies across $R$.
- Click 2: write $\omega L=QR\frac{\omega}{\omega_0}$ and $\frac{1}{\omega C}=QR\frac{\omega_0}{\omega}$, then $R$ cancels.
- Click 3: at 60 kHz, $\frac{\omega}{\omega_0}=1.19$ and the bracket is 0.353. At resonance the output would be 90 V rms and 811 W. A change of the frequency by 19 % reduces the power by more than half.

The frequency is above resonance, so the current lags the voltage, by 48° here. At the instant at which the voltage becomes positive the current is still negative and flows in the diodes. The switches turn on at zero voltage. The approximation becomes poor for a low $Q$ and far away from resonance.

## 53. Series Resonant Inverter
At $\omega_s=\omega_0$ the reactances cancel and the full input voltage reaches the load for every $Q$. Away from resonance the output falls, and it falls faster for a high $Q$. At twice the resonant frequency the ratio is 0.55 for $Q=1$, 0.32 for $Q=2$, 0.22 for $Q=3$ and 0.07 for $Q=10$.

- A high $Q$, a heavy load, gives good control with a small change of frequency and a clean sine wave. The voltage on $C$ is then about $Q$ times the input.
- A low $Q$, a light load, makes the curve flat. The output can hardly be reduced any more. No-load operation cannot be controlled by frequency.

## 54. Series Resonant Converter
Rectify the resonant current and filter it, and the inverter becomes a dc-dc converter. A half bridge is used here: two capacitors split $V_d$, so point A moves between $+V_d/2$ and $-V_d/2$ relative to B.

The load is in series with the tank through the diode bridge, so the bridge delivers $|i_L|$, and $C_f$ smooths it. Three properties follow:

- The output capacitor alone is enough. No output inductor is needed.
- The converter behaves like a current source and survives an output short circuit when it operates away from resonance.
- A transformer between tank and rectifier can add isolation and another voltage ratio.

## 55. Variations of the Resonant Converters
The LLC converter uses three resonant elements: $C_r$, $L_r$ and the magnetising inductance $L_m$ of the transformer. $L_r$ can be the leakage inductance, so one transformer supplies both inductors.

- Near $f_r=1/(2\pi\sqrt{L_rC_r})$ the gain hardly depends on the load.
- Below $f_r$, $L_m$ joins the resonance and the converter can step up. The series converter cannot do this.
- The magnetising current gives the MOSFETs zero-voltage turn-on, even at no load.
- At and below $f_r$ the output diodes turn off at zero current.

It is a common choice for isolated power supplies where the voltage range is narrow.

## 56. LLC Converter: Gain
The fundamental approximation works here as well. The half bridge gives a square wave of $\pm V_{in}/2$. The rectifier and the load behave as a resistor $R_{ac}$: its voltage is a square wave of $\pm nV_o$, and its current is a sine wave. The ratio of the fundamentals gives $\frac{8}{\pi^2}$, and the transformer adds $n^2$.

**Click 1.** The tank is a voltage divider: $L_r$ and $C_r$ in series, then $L_m$ in parallel with $R_{ac}$. The first bracket contains the effect of $L_m$. If $L_m$ is very large the bracket is 1, and the formula becomes that of the series resonant converter.

**Click 2.** At $f_r$ the series elements cancel. All curves pass through this point, so the converter can hold its voltage from no load to full load at almost the same frequency. The nominal point is placed here.

**Click 3.** Below $f_r$ the inductance $L_m$ takes part in the resonance and raises the voltage. The gain has a peak, and it is lower for a heavy load.

**Click 4.** $n=\frac{V_{in}/2}{V_o}=\frac{200}{12}=16.7$. The curves are drawn for $L_n=5$. For $Q=0.4$ the gain of 1.11 needs $f_s=0.79f_r$. At an input of 420 V the gain must be 0.95, at $1.14f_r$.

The shaded area is the region where the input of the tank is capacitive. The current leads there and the switches lose zero-voltage switching. The control must never cross this border. This is why the lowest frequency is limited, and why an overload is critical: a higher $Q$ moves the border to higher frequencies. The approximation is accurate near $f_r$ and gives only an estimate far below it.

## 57. LLC Converter: Dead Time and C_oss
Zero-voltage switching does not come by itself. After $S_1$ opens, both switches are off for the dead time $t_d$. The voltage of point A must fall from $V_{dc}$ to zero in this time. Only the current of the inductor can do it. It charges the capacitance of $S_1$ and discharges that of $S_2$, so it must move the charge $2C_{oss}V_{dc}$.

- **Click 1:** at $f_r$ the voltage across $L_m$ is a square wave of $\pm\frac{V_{dc}}{2}$. The current rises for a quarter period from zero to its peak: $I_m=\frac{V_{dc}}{2}\cdot\frac{T}{4L_m}$. Insert it into the condition to find the largest $L_m$.
- **Click 2:** $2\cdot200\,\text{pF}\cdot400\,\text{V}/150\,\text{ns}=1.07$ A.

The curves are solved from the circuit with $L_m=344$ µH. This inductance gives 1.45 A at 100 kHz, and the voltage reaches zero after 110 ns. The diode of $S_2$ then conducts, and the gate signal comes at zero voltage. With only 0.5 A, 201 V are left at the end of the dead time. $S_2$ discharges both capacitances through its channel. The loss is $\frac12\cdot400\,\text{pF}\cdot(201\,\text{V})^2=8$ µJ in every transition, and the steep edge causes interference.

$I_m$ does not depend on the load, so the condition also holds at no load. The price is a circulating current with its conduction loss, so $L_m$ should not be smaller than necessary. In a real MOSFET $C_{oss}$ depends strongly on the voltage. Use the charge $Q_{oss}$ from the data sheet instead of $C_{oss}V_{dc}$. The inductor also needs enough energy: $\frac12L_mI_m^2$ is 363 µJ here, far more than the $C_{oss}V_{dc}^2=32$ µJ of the capacitances.

## 58. Resonant Converter (Wireless Power Transfer)
Two coils face each other across an air gap and form a transformer with weak coupling. A large part of the flux does not link the second coil, so the leakage reactance is high and would block the power. A resonant capacitor on each side cancels this reactance.

Qi is the common standard for charging phones. The links lead to the standard and to a charger with several coils, which selects the coil under the device so that the position matters less.

## 59. Resonant Converter (Wireless Power Transfer)
The same principle charges an electric car. A pad on the ground holds the transmitter coil and a second coil sits under the car. No plug is needed, which also removes wear and wet contacts.

The air gap is several centimetres and the alignment changes with every parking manoeuvre. Coupling and resonance therefore change, and the converter must adapt its frequency or voltage. The designers must also limit the stray field and detect metal objects on the pad.

## 60. Resonant Converter (Wireless Power Transfer)
Read the circuit from left to right: a dc source, a MOSFET full bridge, the series capacitor $C_p$, the coupled coils with mutual inductance $M$, the series capacitor $C_s$, a diode bridge and the output filter. One capacitor in series on each side is called series-series compensation.

Both sides are tuned to the same frequency:
$$\omega_0=\frac{1}{\sqrt{L_pC_p}}=\frac{1}{\sqrt{L_sC_s}}$$
At this frequency the self-reactances cancel, and only the voltages induced through $M$ remain. The secondary current is then set by the primary voltage, $I_s=V_p/(\omega_0M)$, so the output acts like a current source. No wire crosses the gap, so the output voltage and current are sent back to the controller by radio.

## 61. Various Configurations
The four circuits share the same resonant tank and receiver and differ in the inverter (coloured).

- **(a)** Class D half bridge: two switches, output $\pm V_{DC}/2$ around the average.
- **(b)** Class D full bridge: four switches, twice the voltage and up to four times the power.
- **(c)** Class DE: a half bridge with capacitors across the switches, for zero-voltage switching.
- **(d)** Class EF$_n$: one switch only, with an extra resonant branch $L_2$, $C_2$ that lowers the peak switch voltage. It is used at very high frequencies.

$L_P$ and $L_S$ are the two coils with the mutual inductance $M$. The linked paper reviews the options for wireless power transfer.

## 62. Dunning-Kruger Effect
A light ending for the course. People who know very little of a subject often overestimate their skill, because they cannot yet see what they are missing. With experience comes doubt, and confidence returns later on firmer ground.

## 63. Dunning-Kruger Effect
The same curve with the thoughts of the learner along it. The low point in the middle is not failure. It is the moment when you see how large the subject is.

## 64. Dunning-Kruger Effect
Popular drawings of this curve use invented labels and scales. The original study measured something more modest: the weakest group overestimated its results the most. Use the picture as a reminder to check your own work, by simulation, measurement and review, before you trust it.

## 65. Education in EEE
The link opens a playlist in Turkish. Its title means "What did ODTÜ Electrical add to you?"

## 66. The End
The main part of the lecture ends here. The slides that follow are extra material on the alternative zero-current circuit, the series resonant converter in detail, and other topologies.

## 67. Extras
The extra slides follow the book of Mohan. They answer one question: what happens in the series resonant converter below, just under and above the resonant frequency?

## 68. Alternative ZCS Converter
Here $C_r$ is in parallel with the switch and $L_r$ together, instead of across the freewheeling diode. The operation is almost the same.

While the diode freewheels, $C_r$ is charged to $V_d$. After turn-on, $i_L$ rises linearly to $I_o$. The diode turns off, and $L_r$ and $C_r$ resonate round the closed switch. The current is again $I_o+(V_d/Z_0)\sin\omega_0(t-t_1)$, and it returns to zero if $V_d/Z_0>I_o$. For the ac part, the positions of $C_r$ are equivalent, because the constant source $V_d$ is a short circuit for changes. Here $C_r$ also needs a lower voltage rating: it swings between $+V_d$ and $-V_d$ instead of 0 and $2V_d$.

## 69. Series Resonant Converter
Name the four devices of the half bridge: $T_+$ with $D_+$, and $T_-$ with $D_-$. If either $T_+$ or $D_+$ conducts, $v_{AB}=+V_d/2$. If $T_-$ or $D_-$ conducts, $v_{AB}=-V_d/2$.

The sign of $i_L$ decides which device of the pair carries the current. Positive $i_L$ flows through $T_+$ or $D_-$, negative $i_L$ through $T_-$ or $D_+$. The output bridge follows the sign of the current too: $v_{B'B}=+V_o$ for $i_L>0$ and $-V_o$ for $i_L<0$. In a diode, the current always works against the voltage of the source, so energy returns to the input.

## 70. Series Resonant Converter
Both sides are ideal voltage sources in every interval, so the circuit reduces to $L_r$ and $C_r$ between two constant sources. The voltage that drives the tank is $v_{AB}-v_{B'B}$, and there are four cases:

- $T_+$: $\frac{V_d}{2}-V_o$
- $D_+$: $\frac{V_d}{2}+V_o$
- $T_-$: $-\frac{V_d}{2}+V_o$
- $D_-$: $-\frac{V_d}{2}-V_o$

In each case $v_c$ and $i_L$ are parts of a sine wave of frequency $\omega_0$ around this voltage. The diodes drive the current to zero faster than the transistors build it up, because their voltage is larger.

## 71. Series Resonant Converter
The switching frequency is above resonance, so the current lags $v_{AB}$. The order is $T_+$, $D_-$, $T_-$, $D_+$.

$T_+$ carries the rising current. At $\omega_0t_1$ it is forced to turn off, long before the current is zero. The current cannot stop, so it moves to the diode $D_-$ of the other switch. While $D_-$ conducts, the voltage across $T_-$ is zero, and $T_-$ receives its gate signal. At $\omega_0t_2$ the current reverses and $T_-$ takes over smoothly.

The small circuits show the sources and the direction of $i_L$ in each interval.

## 72. Series Resonant Converter
- The current is almost sinusoidal, because the tank blocks the harmonics of the square wave.
- Turn-on: the antiparallel diode conducts first, so the transistor turns on at zero voltage and zero current. The diodes turn off naturally at a zero crossing with a low $di/dt$, so slow diodes are good enough.
- Turn-off: the transistor interrupts a current close to the peak. A small capacitor directly across each switch solves this. It slows the voltage rise, and because the turn-on is at zero voltage, its energy is not lost.

This is the preferred mode for MOSFETs and high frequencies. A higher $f_s$ reduces the power.

The figure shows the upper switch alone, calculated for $f_s=1.25f_0$. $v_{T+}$ is zero while $T_+$ or $D_+$ conducts. The green circle marks the turn-on: the diode conducts before, so the voltage is already zero and the current starts from zero. The orange circle marks the turn-off, close to the peak of the current.

## 73. Series Resonant Converter
Below resonance the current leads $v_{AB}$. The order is $T_+$, $D_+$, $T_-$, $D_-$.

At $\omega_0t_0$ the transistor $T_+$ turns on while $D_-$ still carries a positive current. It takes this current over at once, so it starts at a finite current with the full voltage $V_d$ across it. At $\omega_0t_1$ the current passes through zero and $T_+$ turns off by itself. $D_+$ carries the negative half until $T_-$ is turned on at $\omega_0t_2$.

## 74. Series Resonant Converter
- $T_+$ conducts for less than 180° of the resonant cycle, because it starts at a finite current.
- Turn-on loss: the transistor takes over the current of the opposite diode at full voltage and also carries the reverse recovery current of that diode. Fast diodes are necessary.
- Turn-off is free: the current reverses through the antiparallel diode, which also puts a small reverse voltage on the switch. A thyristor can recover in this time, so thyristors work here at high power and moderate frequency.

In this mode a higher $f_s$ increases the power.

The figure is calculated for $f_s=0.8f_0$. The roles are exchanged. $T_+$ conducts first and $D_+$ after it. The turn-on, the orange circle, takes place at full voltage with a current step. The turn-off, the green circle, is a natural zero crossing.

## 75. Series Resonant Converter
Below half the resonant frequency there is time for a complete resonant cycle. $T_+$ conducts exactly 180° and $D_+$ the next 180°. Then the current is zero, and nothing conducts until $T_-$ starts the next half period.

Follow the capacitor voltage. It starts at $-2V_o$ and rises by $2\left(\frac{V_d}{2}-V_o+2V_o\right)$ to $V_d$ at $\omega_0t_1$. Then it falls back to $+2V_o$ at $\omega_0t_2$. It rests there, because $2V_o$ is smaller than $\frac{V_d}{2}+V_o$ as long as $V_o<V_d/2$, so no diode can conduct. The start of the next half period is therefore the mirror image of the first one.

## 76. Series Resonant Converter
- The switches turn on at zero current, because $L_r$ limits the rise. The voltage across them is finite, so only their own capacitance causes loss.
- They turn off at zero current and zero voltage.
- Both transitions are soft, but the peak current is $\left(\frac{V_d}{2}+V_o\right)/Z_0$, large compared with the average, so the conduction loss is high.

The average output current is
$$I_o=\frac{2V_d}{\pi Z_0}\,\frac{f_s}{f_0}$$
$V_o$ does not appear in it. The converter is a current source that $f_s$ controls linearly, which gives protection against short circuits without extra effort.

The figure is calculated for $f_s=0.43f_0$. Both circles are green: the current is zero at turn-on and at turn-off. In the grey intervals no device conducts. The voltage of the switch is then not fixed by the circuit, so no line is drawn.

## 77. Series resonant converter, live
Move $f_s/f_0$ through the three regions and watch the row of conducting devices.

- 1.25: each transistor is preceded by its own diode, so it turns on at zero voltage.
- 0.8: each transistor is followed by its own diode, so it turns off at zero current.
- 0.42: pauses appear between the half periods.

The lower left plot shows $i_L$ against $v_C$. Each interval is a part of a circle, stretched by the scales. The current is highest close to $f_0$. With $f_s$ exactly at resonance and no losses, the current would have no limit, so the page skips this point.

## 78. Variations of the Resonant Converters
In the parallel resonant converter the rectifier takes its input from the voltage across $C_r$, not from the current of the tank. An output inductor $L_o$ is therefore necessary, because a voltage source cannot feed a capacitor directly.

- The output can be higher than the input, because the voltage on $C_r$ can exceed the source at resonance.
- It can be controlled at no load, which the series converter cannot do.
- The disadvantage: the resonant current hardly falls at light load, so the efficiency is poor there.

## 79. Variations of the Resonant Converters
$L_r$ and $C_r$ stand between the dc source and the inverter, and $I_o$ represents the inverter with its load. $R$ is the loss resistance.

**Click 1** shows one cycle after the other:

1. $S$ is closed, $v_C=0$. The full source voltage lies across $L_r$, and $i_L$ rises above $I_o$.
2. $S$ opens. The extra current charges $C_r$. $v_C$ swings up to about $2V_s$ and back.
3. $v_C$ reaches zero. The diode takes the current, and $S$ closes without loss. In this green interval the inverter can change its switches, also without loss.

The extra current is stored energy that covers the loss. Reduce it to zero, or increase $R$: $v_C$ does not reach zero any more, and closing $S$ short-circuits a charged capacitor. More extra current is safe, but the peak voltage rises above $2V_s$. Every switch of the inverter must hold this peak. This is the disadvantage of the circuit.

## 80. Variations of the Resonant Converters
The three-phase inverter supplies the switch itself. To short the link, it closes both switches of a leg while $v_d$ is zero. All six switches change state only at these zeros, so they have zero-voltage switching with one small resonant circuit for the whole inverter.

There are two costs. The link voltage peaks at about twice $V_d'$ or more, so the devices need a higher voltage rating unless a clamp circuit is added. The switching instants are tied to the zeros of the link, so ordinary pulse-width modulation is impossible: the output consists of whole link pulses.
