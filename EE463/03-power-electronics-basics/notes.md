## 2. Let's start with a simple DC-DC Converter
The task: feed a 5 Ω load with 50 V from a 100 V source. The load takes $I = 50/5 = 10$ A and $P_{out} = 50 \cdot 10 = 500$ W.

Many circuits can do this. The question is what happens to the other 50 V, and how much power it costs. The next four slides compare the options.

## 3. Resistive Voltage Divider
A series resistor drops the remaining 50 V at 10 A, so it must be 5 Ω. It turns $50 \cdot 10 = 500$ W into heat. The source delivers 1000 W for a 500 W load: the efficiency is 50 %.

The circuit has a second fault. If the load current changes, the drop across the resistor changes too, and the output voltage does not stay at 50 V.

## 4. Series Regulator (Transistor in linear mode)
A transistor in its linear region acts as an automatic resistor. The amplifier compares the output with $V_{ref}$ and drives the base until the output is 50 V, so the regulation problem is solved.

The loss is not. The transistor carries the full load current and drops the voltage difference: $P_{loss} = (V_g - V)\,I = 500$ W. For any linear regulator

$$\eta \approx \frac{V}{V_g}$$

This is acceptable only when the power is small or the two voltages are close. Its advantage is a very clean output without switching noise.

## 5. Use an Ideal (Two Position) Switch
Replace the transistor by a switch. In position 1, $v_s$ equals $V_g$; in position 2 it is zero. The average over one period is the area divided by $T_s$:

$$V_s = \frac{1}{T_s}\,(D T_s V_g) = D V_g$$

For 50 V from 100 V you need $D = 0.5$.

An ideal switch loses nothing: when it is closed its voltage is zero, when it is open its current is zero, so the product is always zero. What remains is a problem of shape. The load wants 50 V DC, and $v_s$ is a square wave. The gap between the switch and the load is where a filter must go.

## 6. With L-C (Low-Pass) Filter
The square wave $v_s$ contains its average $DV_g$ and harmonics at the switching frequency and above. The L-C filter passes the average and blocks the harmonics: the inductor has a high impedance at high frequency and the capacitor a low one.

Choose the corner frequency far below the switching frequency:

$$f_0 = \frac{1}{2\pi\sqrt{LC}} \ll f_s$$

Ideal inductors and capacitors store energy but do not lose it. The input power is therefore almost equal to the 500 W of the load. A higher $f_s$ allows a smaller $L$ and $C$, which is the reason for fast switching.

## 7. With L-C (Low-Pass) Filter, live
Move the slider for $D$ and watch three things.

- The average of the switch voltage, and so the output, follows $D V_d$.
- The inductor current rises while the switch is on, because the inductor sees $V_d - V_o$, and falls while it is off, because the inductor sees $-V_o$.
- The source current flows only during the on time. Its average is $D I_o$, so the input power equals the output power.

The inductor current never jumps. When the switch opens, the diode takes over at the same current.

## 8. A more realistic example (Buck converter)
Position 1 of the ideal switch becomes a MOSFET and position 2 becomes a diode. When the MOSFET turns off, the inductor current must go on, and the only path is through the diode.

The lower part is the control loop. The sensor $H(s)$ measures the output and the result is subtracted from $v_{ref}$. The compensator $G_c(s)$ turns the error $v_e$ into the control voltage $v_c$. The modulator turns $v_c$ into pulses with duty ratio $d$. If the output falls, the error grows, $d$ increases and the output returns.

The source terminal of the MOSFET jumps between 0 and $V_g$. The gate driver must follow this jump, so it needs a floating supply.

## 9. Generating AC: Single-Phase Inverter
Two change-over switches form an H-bridge. With both in position 1, the load sees $+V_g$; with both in position 2, it sees $-V_g$. A constant duty ratio gives a constant average

$$V_s = (2D-1)\,V_g$$

If you change $D$ slowly along a sine, the average over each switching period follows the dashed sine. This is sinusoidal pulse width modulation. The L-C filter removes the switching frequency and keeps the slow sine, so the load receives AC from a DC source.

The pulses are widest near the positive peak and narrowest near the negative peak. The waveform has a constant height; only the width carries the information.

## 10. Common Points
All good converters use the same few components. Resistors and transistors in linear mode turn power into heat, so they are crossed out of the power path. Capacitors and magnetic components store energy and give it back. A transistor in switched mode has either no voltage or no current.

Resistors still appear in sensing, gate drive and snubber circuits, where the power is small.

## 11. Ideal Switch
Think about both states and about the moment between them. In the on state, which voltage should remain? In the off state, which current? How long should the change take, and which voltage and current must the device survive? The next slide gives the answers.

## 12. Ideal Switch
The clicks list the four properties. The plot shows them in the plane of switch voltage and current.

1. No voltage drop when on: the operating point sits on the current axis, and the conduction loss $v\,i$ is zero.
2. Zero switching time: the point jumps from one axis to the other. It never passes through the area between them, where voltage and current exist together, so there is no switching loss.
3. No leakage current when off: the point sits on the voltage axis, and the blocking loss is zero.
4. Unlimited voltage and current: the arrows have no end.

A real switch covers only a part of the axes. A diode, for example, has only the half axes for positive current and negative voltage. A good gate or control terminal also needs no power. With this ideal switch we can study the topology first, and add the losses later.

## 13. What happens if you turn off a inductive load?
The two cases mirror each other.

**Turning off an inductive load.** $v = L\,di/dt$. If the current falls from 10 A to zero in 100 ns in an inductor of 1 mH, the voltage is $10^{-3} \cdot 10/10^{-7} = 100$ kV. The switch breaks down or an arc forms. The remedy is a freewheeling diode, which gives the current another path.

**Turning on with a capacitive load.** $i = C\,dv/dt$. A discharged capacitor looks like a short circuit, and a very large current flows through the switch. The remedy is a series inductor, a precharge resistor, or soft switching.

## 14. Turning Off an Inductive Load
The switch has carried 10 A for a long time and opens at $t = 0$. The green diode is the remedy; first imagine the circuit without it.

**Click 1.** If the switch forced the current to zero in 100 ns, the inductor would answer with 100 kV. No small switch can block that.

**Click 2, left plots.** The voltage rises only until the switch breaks down, here at 650 V. The inductor then has $650 - 50 = 600$ V to drive its current down, and the current reaches zero after about $LI/600 = 17$ µs (16 µs with the resistor). During this time the switch carries current at 650 V. It absorbs 51 mJ: the stored energy plus a little from the source. One such pulse may be harmless, but 10 000 pulses per second would be 500 W.

**Right plots.** With the diode, the inductor pulls the upper node just below zero and the diode turns on. The switch sees only $V_d$, plus the diode drop of about 1 V, which is neglected here. The current dies out slowly in $R$ with the time constant $L/R = 200$ µs. The price is time: a relay with a freewheeling diode opens later.

## 15. Turning On with a Capacitive Load
This is the mirror image of the inductive case. Voltage and current change their roles, and so do $L$ and $C$.

The numbers belong to a power supply that is plugged in at the peak of a 230 V line: 325 V and an empty filter capacitor of 470 µF.

**Click 1.** With 0.5 Ω in the wires, the switch and the capacitor (its equivalent series resistance, ESR), the current starts at $325/0.5 = 650$ A and decays with $R_sC = 0.24$ ms. This inrush current can weld contacts, destroy diodes and trip the circuit breaker.

**Click 2.** With 100 Ω in series, the peak is 3.25 A and the time constant 47 ms. After about a quarter of a second a relay bypasses the resistor. Small supplies use an NTC resistor, whose resistance falls when it gets hot.

Look at the energy. The resistor turns $\tfrac12CV^2 = 25$ J into heat in both cases, whatever its value. A larger resistor only spreads this heat over a longer time. A series inductor would limit the current without this loss, and that is the idea behind every switching converter.

## 16. Practical Switch
A real switch departs from each ideal property.

- **Conduction loss:** a diode or IGBT drops about 1 to 2 V, a MOSFET drops $R_{DS(on)}\,I$. A small leakage current flows in the off state.
- **Switching time and loss:** during the transition the device has high voltage and high current together. The energy per transition is roughly $\tfrac12 V I t_{sw}$, so the loss grows in proportion to the switching frequency.
- **Limited ratings:** exceeding the voltage rating destroys the device within microseconds, exceeding the current rating overheats it.
- **Limited dv/dt and di/dt:** a fast voltage change can turn a device on by itself through its capacitances.

## 17. Practical Switch: Losses
The load is inductive, so its current $I$ stays constant during the few nanoseconds of a transition. The diode can only take over the voltage after its current has fallen to zero. The order at turn-on is therefore fixed: first the current rises while the switch still holds the full $V_d$, then the voltage falls while it already carries the full $I$.

The power is a triangle with the height $V_d I$ and the base $t_{on}$, and its area is the energy. Turn-off runs in the reverse order. Multiply by the number of transitions per second and you get $P_{sw}$.

In the example $\tfrac12 \cdot 400 \cdot 20 \cdot 100\,\text{ns} \cdot 100\,\text{kHz} = 40$ W. The converter handles up to 8 kW, so this is 0.5 %, but all of it heats one small chip. Double the frequency and it doubles. The formula leaves out diode recovery and the energy stored in $C_{oss}$, so real losses are higher.

## 18. Practical Switch: Parasitic Elements
The purple parts are not on the parts list. $L_{stray}$ is the loop from the capacitor through diode and switch, about 1 nH per millimetre of wire. $C_{oss}$ is the capacitance of the switch itself, and $L_s$ belongs to its package.

**Overshoot.** When the switch interrupts the current, the energy in $L_{stray}$ has to go somewhere. The inductor drives the drain above $V_d$ by $L\,di/dt$. A 400 V supply therefore needs a switch rated for 600 V or 650 V.

**Click 1, ringing.** Afterwards $L_{stray}$ and $C_{oss}$ exchange the remaining energy until the resistances use it up. This is a source of radio interference.

There are three remedies: a shorter loop, a larger $R_g$ (slower $di/dt$, but more switching loss), or a snubber. The waveforms are solved from this circuit with 40 nH, 200 pF and 2.2 Ω.

## 19. General Rules in Power Electronics
These rules decide which switch combinations are allowed in every converter of this course. Each click adds a rule and its picture.

1. A short circuit across a voltage source gives an unlimited current.
2. An open circuit in series with a current source gives an unlimited voltage.
3. The current of an inductor cannot jump. Its change is the area under the voltage divided by $L$. During a short switching interval this change is small, so treat the inductor as a current source: there must always be a closed path for it.
4. The voltage of a capacitor cannot jump. Treat it as a voltage source: never close a switch across a charged one.

The exceptions in brackets matter. A switch may open an inductor at the instant when its current is zero, and it may close across a capacitor when its voltage is zero. Resonant converters use exactly this.

When you see a new circuit, check each switch state against these four rules before you calculate anything.

## 20. General Rules: Two Switches
Apply the rules to the smallest useful circuit. The voltage source stands for a battery or a charged capacitor, the current source for an inductor. Two switches have four combinations. Let the class decide before each click.

1. $S_1$ on: the current flows through the source, and $v = V$.
2. $S_2$ on: the current circulates through $S_2$, and $v = 0$. The source is idle.
3. Both on: the voltage source is shorted. This fault is called shoot-through and destroys the switches in microseconds.
4. Both off: the current source has no path. The voltage goes to minus infinity, until something breaks down.

**Click 5.** So the two switches always work in opposition. With the duty ratio $D$ for $S_1$, the average is $DV$. This cell is the core of the buck converter, the boost converter and every inverter leg.

**Click 6.** No real switch is infinitely fast. If one turned on exactly when the other turns off, both would conduct for a moment. A gate driver therefore waits: 50 ns for GaN, some 100 ns for MOSFETs, a few microseconds for large IGBTs. The current source still needs a path during this wait. In a buck converter $S_2$ simply is a diode, or a MOSFET with its body diode. If the current can have both directions, each switch needs an antiparallel diode.

## 21. Inductors in Steady-State Operation
From $v_L = L\,di_L/dt$, the current change over one period is

$$i_L(T) - i_L(0) = \frac{1}{L}\int_0^T v_L\,dt$$

In steady state the current repeats, so the left side is zero and the integral must be zero. The positive and the negative volt-second areas are equal.

The plot shows both cases. Before 30 ms the voltage is symmetrical, ±10 V, and the average current is constant. After 30 ms a small positive offset appears, too small to notice in the voltage. The average current climbs steadily. In a real core this leads to saturation. This rule gives the voltage ratio of every DC/DC converter.

## 22. Volt-Seconds Balance: Derivation
**First line.** Integrate the inductor equation over one period. In steady state every period looks like the previous one, so the current ends where it started and the integral is zero.

**Click 1.** Apply it to the converter with the two-position switch. While the switch is in position 1, the inductor sees $V_g - V$ for the time $DT_s$. In position 2 it sees $-V$ for the rest. The output voltage is taken as constant, because the capacitor is large.

**Click 2.** $T_s$ and $L$ cancel. The output voltage depends only on the duty ratio, as long as the inductor current does not stop.

**Click 3.** One of the two areas also gives the ripple current: $\Delta i_L = 240\,\text{V}\mu\text{s}/100\,\mu\text{H} = 2.4$ A. The balance fixes the voltage, the inductance fixes the ripple. The curves are drawn with these numbers.

In a real converter the winding resistance and the voltage drops of the switches also take a part of the volt-seconds, so $V$ is slightly lower than $DV_g$.

## 23. Volt-Seconds Balance, live
The inductor sits between a switch node (100 V or 0) and a constant 50 V. So $v_L$ is $+50$ V or $-50$ V.

At $D = 0.5$ the two areas are 250 Vµs each and the current repeats. Now set $D = 0.55$: the areas become 275 and 225 Vµs. The difference of 50 Vµs divided by $L = 100$ µH gives a rise of 0.5 A in every period. At $D = 0.45$ the current falls by the same amount.

Only one duty ratio gives steady state here: $D V_g = V$. This is the buck converter equation, found without solving a differential equation.

## 24. Capacitors in Steady-State Operation
This is the same rule with voltage and current exchanged. The figure shows a capacitor that receives current pulses $i$ and feeds a load with a constant current $I$. So $i_C = i - I$.

**Click 2.** From $i_C = C\,dv_C/dt$, the voltage change over one period is the charge divided by $C$. In steady state it is zero.

**Click 3.** The average capacitor current is zero, so the average of $i$ equals the load current, however pulsed $i$ looks: $0.4 \cdot 25 = 10$ A. You will use this for the rectifier with a filter capacitor, where the diode current flows in short pulses.

**Click 4.** The charge $Q = (25-10)\,\text{A}\cdot 4\,\mu\text{s} = 60$ µC enters and leaves in every period. Divided by $C$ it gives the peak-to-peak ripple.

A real capacitor adds the drop across its series resistance (ESR). The current step is 25 A, so only 20 mΩ already add 0.5 V. In many converters the ESR decides the ripple, not $C$.

## 25. Performance Parameters for Waveforms
No real output is a perfect DC or a perfect sine. To say that one waveform is better than another, we need a number. The next slides give two examples where the eye is not enough, and then define the numbers: RMS, distortion factor, power factor and THD.

## 26. For example, can you tell which one of the DC supply voltage is better?
The average is 5 and the ripple is one sine with a peak of 0.5. The ripple has an RMS value of $0.5/\sqrt2 = 0.354$, which is 7.1 % of the DC value. The peak-to-peak ripple is 1. Keep these numbers for the next slide.

## 27. For example, can you tell which one of the DC supply voltage is better?
The average is again 5, and the peak-to-peak ripple is again almost 1. But the ripple now has two parts of 0.25 each, so its RMS value is

$$\sqrt{\frac{0.25^2}{2} + \frac{0.25^2}{2}} = 0.25$$

or 5 % of the DC value. By RMS ripple this supply is better. Half of its ripple is also at ten times the frequency, where a small filter removes it easily.

The answer depends on the load. A sensitive radio circuit may suffer more from the high-frequency part. You must state which measure you use.

## 28. Or can you tell which "more sinusoidal"?
Adding a third harmonic in this phase makes the top flatter: the peak falls from 1 to about 0.92. Inverters use this effect to get more output from the same DC voltage.

The waveform starts to look like a square wave, whose third harmonic has the same sign.

## 29. Or can you tell which "more sinusoidal"?
With the opposite sign the wave becomes pointed, with a peak of 1.3. It looks quite different from the previous one.

Yet the two are equally distorted. Both have a fundamental of 1 and a third harmonic of 0.3, so both have the RMS value $\sqrt{(1+0.09)/2} = 0.738$ and a THD of 30 %. RMS and THD depend only on the size of the harmonics, not on their phase. The eye judges the shape; the numbers judge the content.

## 30. RMS
Read the name from right to left: square the current, take its mean over a period, take the root.

The physical meaning is heat. A resistor takes the instantaneous power $i^2R$, so the average power is $R\,I_{RMS}^2$. The RMS value is the DC current that would heat the resistor equally. In a resistor of 1 Ω, the average power equals $I_{RMS}^2$ in watts.

For a sine the result is peak$/\sqrt2$. This factor holds only for a sine. A square wave of ±1 has an RMS value of 1.

**Click 5.** Both currents deliver the same charge, 10 A on average. But the pulsed one produces 400 W for half of the time, 200 W on average, against 100 W for the constant one. Its RMS value is $\sqrt{200} = 14.1$ A. All currents in a converter are pulsed, so wires, MOSFETs and capacitors get hotter than the average current suggests. A diode or an IGBT with a constant voltage drop is different: its loss follows the average.

## 31. Peak and RMS, live
The rotating arrow and the sine show the same voltage. The lower curve is $v^2$, which is proportional to the heating power. Its average is $V_{rms}^2$.

Try 230 V: the peak is $230\sqrt2 = 325$ V. This is the value that charges the capacitor of a rectifier and that the diodes must block, so you will use 325 V often in the next lectures. Power calculations use 230 V.

## 32. RMS of Common Waveforms
These six shapes cover nearly every current in this course. The dashed line in each plot is the RMS value.

- **Pulses:** the square of the current is $\hat I^2$ during $DT$ and zero for the rest, so the mean is $D\hat I^2$.
- **Three-phase rectifier:** the same rule. The current flows during 240° of 360°, and the sign does not matter after squaring, so $D = 2/3$.
- **Triangle:** within one ramp $i = \hat I x$ with $x$ from 0 to 1, and $\int_0^1 x^2dx = 1/3$.
- **Inductor current:** a DC part $I$ plus a triangle with the peak $\Delta i/2$. The two squares add: $I^2 + (\Delta i/2)^2/3 = I^2 + \Delta i^2/12$. With a ripple of 40 % of $I$ the RMS value is only 0.7 % higher than $I$. So the ripple hardly heats the winding by itself.

## 33. RMS (Root Mean Square)
Square the sum of the harmonics and average it. The squares give $I_1^2$, $I_2^2$ and so on. The question is what the mixed products do.

**Click 2.** The figure shows a fundamental of 10 A and a third harmonic of 3 A, both RMS. In their product (middle) the green and the red areas are equal, so the average is zero. This holds for any two sines of different frequency, because

$$2\sin\theta\sin3\theta = \cos2\theta - \cos4\theta$$

and both cosines have zero average. Sines of different frequencies are called orthogonal. Only the squares remain. A DC component enters the sum in the same way, as $I_0^2$.

**Click 3.** The usual mistake is to add RMS values directly. The average of $i^2$ is $100 + 9 = 109$ A², and its root is 10.44 A. A harmonic of 30 % raises the RMS value by only 4.4 %, and the heat by 9 %.

## 34. Distortion Factor
The distortion factor tells which part of the RMS current is useful fundamental. A pure sine has $DF = 1$.

**Quick question.** A square wave of height $I_d$ has the RMS value $I_d$. Its fundamental has the peak $4I_d/\pi$, so

$$DF = \frac{4}{\pi\sqrt2} = \frac{2\sqrt2}{\pi} = 0.90$$

This is the line current of a single-phase rectifier with a smooth load current. Remember the value 0.9.

The dashed sine in the figure is this fundamental. Its peak is 27 % higher than the square wave, but its RMS value is 10 % lower.

## 35. Displacement Power Factor
DPF looks only at the fundamental waves of voltage and current. In the figure the current $i_1$ crosses zero later than $v$ by the angle $\phi$, so it lags and $DPF = \cos\phi$.

This is the $\cos\phi$ you know from linear AC circuits. When the current is distorted, find its fundamental first, then measure $\phi$ between the fundamentals. The zero crossing of the distorted current itself can be misleading.

## 36. (True) Power Factor
This definition always holds, for any waveform. $P$ is the average of $v \cdot i$, and $S = V_{RMS} I_{RMS}$.

If the voltage is a pure sine, only the fundamental current carries average power: $P = V I_1\cos\phi$. Then

$$PF = \frac{V I_1 \cos\phi}{V I_s} = \frac{I_1}{I_s}\cos\phi = DF \cdot DPF$$

A low power factor means that the cables and the transformer carry more current than the power requires. A capacitor can correct a poor DPF, but it cannot correct a poor DF. For that you need a filter or an active rectifier.

## 37. (True) Power Factor: Derivation
The voltage is assumed to be a pure sine. This is a good approximation, because the grid is much stronger than one load. All capital letters are RMS values.

**Click 1.** Split the current into its harmonics and look at the power of each. The product $v\,i_1$ has the average $VI_1\cos\phi$. The product $v\,i_3$ is as large as the red areas are green: energy goes to the load and comes back, and the average is zero. The reason is the orthogonality of the previous slides.

**Click 2.** The apparent power uses the total RMS current, because this current heats the cables and sets the size of the transformer.

**Click 3.** The voltage cancels. The power factor is the product of two separate faults: the distortion and the displacement.

**Click 4.** $I_s = \sqrt{10^2+6^2} = 11.66$ A. At 230 V the load takes 1.99 kW, but the line must be sized for 2.68 kVA. The figure is drawn with these values, and the live slide that follows starts from the same formula.

If the voltage is distorted too, voltage and current harmonics of the same order also carry a little power. Then only $PF = P/S$ holds exactly.

## 38. (True) Power Factor
Use $PF = DF \cdot DPF$ from the previous slide.

For a sine there are no harmonics, so $DF = 1$ and the two power factors are the same. For a distorted current $DF$ is below 1, so the true power factor is always smaller than the displacement power factor.

Example: $DPF = 0.95$ and $DF = 0.7$ give $PF = 0.67$. An instrument that shows only $\cos\phi$ would report 0.95 and hide the problem.

**Click 4.** The power triangle becomes a box. The front face is the triangle you know: $P$, $Q$ and the apparent power of the fundamental, $VI_1$. The harmonics add a third direction, the distortion power

$$D = V\sqrt{I_s^2 - I_1^2}$$

Here $D$ is a power, not a duty ratio. The apparent power is the diagonal of the box, since $S^2 = V^2I_1^2 + V^2(I_s^2-I_1^2)$. A capacitor bank shortens only the edge $Q$. The edge $D$ needs a filter. The box is drawn for the example of the derivation, with a phase angle of 30° and a third harmonic of 60 %.

## 39. For this waveform
The current flows in short pulses near the peaks of the voltage. This is the typical input current of a rectifier with a capacitor.

Each pulse sits almost at the centre of the half cycle, so the fundamental of the current is in phase with the voltage: $DPF \approx 1$. But the pulses contain strong harmonics, so $DF$ and the true power factor are well below 1. The load looks resistive to a $\cos\phi$ meter, and still the wires carry a much larger RMS current than the power needs.

## 40. Power Factor of a Distorted Current, live
The two sliders separate the two causes of a poor power factor.

- Set the harmonic to zero and increase the lag: DF stays 1, PF follows $\cos\phi$, and parts of the power curve become negative. Energy swings back to the source.
- Set the lag to zero and increase the harmonic: DPF stays 1, but DF falls. The average power $P$ does not change at all, while $S$ grows.

With a 30° lag and a 60 % third harmonic, $PF = 0.866 \cdot 0.857 = 0.74$.

## 41. THD
THD compares everything that you do not want with the part that you want. A sine has a THD of zero. THD can be larger than 100 %, which happens when the harmonics together exceed the fundamental.

Be careful with the last line. In a resistor the power is proportional to the square of the current, so the ratio of harmonic power to fundamental power is $THD^2$. A THD of 30 % means that the harmonics carry 9 % of the power of the fundamental.

The example in the figure is a current that flows in short pulses of 60°, as a rectifier with a capacitor takes it. The third harmonic alone is 81 % of the fundamental and the fifth is 50 %. Together all harmonics give a THD of 97 %, so $DF = 0.72$. The missing ninth harmonic is a property of this pulse width.

## 42. THD (Total Harmonic Distortion)
The limits on this slide refer to the *voltage* distortion at the point where the customer connects to the grid. IEEE 519 raised the limit for low voltage (up to 1 kV) from 5 % to 8 % in its 2014 edition.

**Why?** Most small loads today contain a rectifier: chargers, computers, LED lamps. Low-voltage networks with more than 5 % became common, while modern equipment tolerates a flat-topped voltage well. The value 8 % also agrees with the compatibility level of the IEC standards. At higher voltage levels the limits stay stricter, because the distortion there reaches many more customers.

**Click 3** shows this in the table: the higher the voltage, the stricter the limit. The same standard also limits the harmonic *currents* of a customer. That limit is written as total demand distortion (TDD), which refers to the maximum load current instead of the momentary fundamental. A lightly loaded rectifier may therefore have a very high THD and still comply.

## 43. THD (Total Harmonic Distortion)
Click 1: the harmonics satisfy $I_s^2 = I_1^2 + \sum I_h^2$. So you do not need to calculate every harmonic. The total RMS value and the fundamental are enough.

Click 2: divide that equation by $I_1^2$. This gives $(I_s/I_1)^2 = 1 + THD^2$, and since $DF = I_1/I_s$,

$$DF = \frac{1}{\sqrt{1+THD^2}}$$

A THD of 100 % gives $DF = 0.71$. A THD of 20 % gives 0.98: moderate distortion has little effect on the power factor, but it can still break a harmonic limit.

The triangle puts both formulas in one picture. $I_s^2 = I_1^2 + \sum I_h^2$ is the theorem of Pythagoras, so the harmonics stand at a right angle to the fundamental. The cosine of the angle $\delta$ is the distortion factor and its tangent is the THD. For small angles the hypotenuse is almost as long as the base. That is why a small THD hardly changes the power factor. The triangle is drawn to scale for the square wave of the next slides: $\delta = 25.8°$.

## 44. Back to the First Question: Which One Is Better?
The lecture started its waveform part with a question to the eye. Now we have the numbers.

Each waveform (blue) is a wanted part (black) plus an unwanted part (orange). For a DC supply the wanted part is the average, 5. For an AC supply it is the fundamental, $\sin(x)$. The orange bar at the time cursor is the same in both plots.

**Two DC supplies.** The peak-to-peak values are practically equal, 1.00 and 0.99. The RMS values of the ripple are not: $0.5/\sqrt2 = 0.354$ against $\sqrt{2\cdot0.25^2/2} = 0.25$. Divided by 5 this is 7.1 % and 5.0 %. So the second one is better.

**Two AC supplies.** The third harmonic has the same size in both, $0.3/\sqrt2 = 0.212$. Divided by the fundamental, $1/\sqrt2$, the THD is 30 % for both. But the sign of the harmonic changes the peak: 0.92 on the left and 1.30 on the right.

**Click 1.** Which measure matters depends on the load. A heater follows the RMS value. Insulation and a diode that must block follow the peak. In a data sheet or a lab report, always write which measure you mean.

## 45. Quick Question: Derive the THD of a square waveform
The RMS value of the square wave is $I_s = I_d$. The fundamental, dashed in the figure, has the peak $4I_d/\pi$, so $I_{s1} = \dfrac{4}{\pi\sqrt2}I_d = 0.900\,I_d$. Then

$$THD = \frac{\sqrt{I_s^2 - I_{s1}^2}}{I_{s1}} = \sqrt{\frac{\pi^2}{8}-1} = 0.483$$

The result is 48.3 %. It does not depend on $I_d$ or on the frequency.

You can check it with the series: the harmonics are $1/3, 1/5, 1/7, \dots$ of the fundamental, and the root of $1/9 + 1/25 + 1/49 + \dots$ gives the same value.
