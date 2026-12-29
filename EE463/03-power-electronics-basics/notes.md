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
The clicks list the four properties.

1. No voltage drop when on: the conduction loss $v\,i$ is zero.
2. Zero switching time: voltage and current never overlap, so there is no switching loss.
3. No leakage current when off: the blocking loss is zero.
4. Unlimited voltage and current.

A good gate or control terminal also needs no power. With this ideal switch we can study the topology first, and add the losses later.

## 13. What happens if you turn off a inductive load?
The two cases mirror each other.

**Turning off an inductive load.** $v = L\,di/dt$. If the current falls from 10 A to zero in 100 ns in an inductor of 1 mH, the voltage is $10^{-3} \cdot 10/10^{-7} = 100$ kV. The switch breaks down or an arc forms. The remedy is a freewheeling diode, which gives the current another path.

**Turning on with a capacitive load.** $i = C\,dv/dt$. A discharged capacitor looks like a short circuit, and a very large current flows through the switch. The remedy is a series inductor, a precharge resistor, or soft switching.

## 14. Practical Switch
A real switch departs from each ideal property.

- **Conduction loss:** a diode or IGBT drops about 1 to 2 V, a MOSFET drops $R_{DS(on)}\,I$. A small leakage current flows in the off state.
- **Switching time and loss:** during the transition the device has high voltage and high current together. The energy per transition is roughly $\tfrac12 V I t_{sw}$, so the loss grows in proportion to the switching frequency.
- **Limited ratings:** exceeding the voltage rating destroys the device within microseconds, exceeding the current rating overheats it.
- **Limited dv/dt and di/dt:** a fast voltage change can turn a device on by itself through its capacitances.

## 15. General Rules in Power Electronics
These rules decide which switch combinations are allowed in every converter of this course.

- A short circuit across a voltage source gives an unlimited current.
- An open circuit in series with a current source gives an unlimited voltage.
- The current of an inductor cannot jump. Treat it as a current source: there must always be a closed path for it.
- The voltage of a capacitor cannot jump. Treat it as a voltage source: never close a switch across a charged one.

When you see a new circuit, check each switch state against these four rules before you calculate anything.

## 16. Inductors in Steady-State Operation
From $v_L = L\,di_L/dt$, the current change over one period is

$$i_L(T) - i_L(0) = \frac{1}{L}\int_0^T v_L\,dt$$

In steady state the current repeats, so the left side is zero and the integral must be zero. The positive and the negative volt-second areas are equal.

The plot shows both cases. Before 30 ms the voltage is symmetrical, ±10 V, and the average current is constant. After 30 ms a small positive offset appears, too small to notice in the voltage. The average current climbs steadily. In a real core this leads to saturation. This rule gives the voltage ratio of every DC/DC converter.

## 17. Volt-Seconds Balance, live
The inductor sits between a switch node (100 V or 0) and a constant 50 V. So $v_L$ is $+50$ V or $-50$ V.

At $D = 0.5$ the two areas are 250 Vµs each and the current repeats. Now set $D = 0.55$: the areas become 275 and 225 Vµs. The difference of 50 Vµs divided by $L = 100$ µH gives a rise of 0.5 A in every period. At $D = 0.45$ the current falls by the same amount.

Only one duty ratio gives steady state here: $D V_g = V$. This is the buck converter equation, found without solving a differential equation.

## 18. Capacitors in Steady-State Operation
This is the same rule with voltage and current exchanged. From $i_C = C\,dv_C/dt$,

$$v_C(T) - v_C(0) = \frac1C\int_0^T i_C\,dt = 0$$

The average capacitor current is zero in steady state: the charge that enters in one part of the period leaves in the other part.

A practical result: in a rectifier with a filter capacitor, the average rectifier current equals the average load current, however pulsed the rectifier current looks.

## 19. Performance Parameters for Waveforms
No real output is a perfect DC or a perfect sine. To say that one waveform is better than another, we need a number. The next slides give two examples where the eye is not enough, and then define the numbers: RMS, distortion factor, power factor and THD.

## 20. For example, can you tell which one of the DC supply voltage is better?
The average is 5 and the ripple is one sine with a peak of 0.5. The ripple has an RMS value of $0.5/\sqrt2 = 0.354$, which is 7.1 % of the DC value. The peak-to-peak ripple is 1. Keep these numbers for the next slide.

## 21. For example, can you tell which one of the DC supply voltage is better?
The average is again 5, and the peak-to-peak ripple is again almost 1. But the ripple now has two parts of 0.25 each, so its RMS value is

$$\sqrt{\frac{0.25^2}{2} + \frac{0.25^2}{2}} = 0.25$$

or 5 % of the DC value. By RMS ripple this supply is better. Half of its ripple is also at ten times the frequency, where a small filter removes it easily.

The answer depends on the load. A sensitive radio circuit may suffer more from the high-frequency part. You must state which measure you use.

## 22. Or can you tell which "more sinusoidal"?
Adding a third harmonic in this phase makes the top flatter: the peak falls from 1 to about 0.92. Inverters use this effect to get more output from the same DC voltage.

The waveform starts to look like a square wave, whose third harmonic has the same sign.

## 23. Or can you tell which "more sinusoidal"?
With the opposite sign the wave becomes pointed, with a peak of 1.3. It looks quite different from the previous one.

Yet the two are equally distorted. Both have a fundamental of 1 and a third harmonic of 0.3, so both have the RMS value $\sqrt{(1+0.09)/2} = 0.738$ and a THD of 30 %. RMS and THD depend only on the size of the harmonics, not on their phase. The eye judges the shape; the numbers judge the content.

## 24. RMS
Read the name from right to left: square the current, take its mean over a period, take the root.

The physical meaning is heat. A resistor takes the instantaneous power $i^2R$, so the average power is $R\,I_{RMS}^2$. The RMS value is the DC current that would heat the resistor equally. In a resistor of 1 Ω, the average power equals $I_{RMS}^2$ in watts.

For a sine the result is peak$/\sqrt2$. This factor holds only for a sine. A square wave of ±1 has an RMS value of 1.

## 25. Peak and RMS, live
The rotating arrow and the sine show the same voltage. The lower curve is $v^2$, which is proportional to the heating power. Its average is $V_{rms}^2$.

Try 230 V: the peak is $230\sqrt2 = 325$ V. This is the value that charges the capacitor of a rectifier and that the diodes must block, so you will use 325 V often in the next lectures. Power calculations use 230 V.

## 26. RMS (Root Mean Square)
Square the sum of the harmonics and average it. The squares give $I_1^2$, $I_2^2$ and so on. Every mixed product, such as $i_1 i_3$, averages to zero over a period, because sines of different frequencies are orthogonal. Only the squares remain:

$$I_{RMS} = \sqrt{I_{1}^2 + I_{2}^2 + I_{3}^2 + \dots}$$

with all values as RMS. A DC component enters the sum in the same way, as $I_0^2$.

The usual mistake is to add RMS values directly. A fundamental of 10 A with a third harmonic of 3 A gives 10.44 A, not 13 A.

## 27. Distortion Factor
The distortion factor tells which part of the RMS current is useful fundamental. A pure sine has $DF = 1$.

**Quick question.** A square wave of height $I_d$ has the RMS value $I_d$. Its fundamental has the peak $4I_d/\pi$, so

$$DF = \frac{4}{\pi\sqrt2} = \frac{2\sqrt2}{\pi} = 0.90$$

This is the line current of a single-phase rectifier with a smooth load current. Remember the value 0.9.

## 28. Displacement Power Factor
DPF looks only at the fundamental waves of voltage and current. In the figure the current $i_1$ crosses zero later than $v$ by the angle $\phi$, so it lags and $DPF = \cos\phi$.

This is the $\cos\phi$ you know from linear AC circuits. When the current is distorted, find its fundamental first, then measure $\phi$ between the fundamentals. The zero crossing of the distorted current itself can be misleading.

## 29. (True) Power Factor
This definition always holds, for any waveform. $P$ is the average of $v \cdot i$, and $S = V_{RMS} I_{RMS}$.

If the voltage is a pure sine, only the fundamental current carries average power: $P = V I_1\cos\phi$. Then

$$PF = \frac{V I_1 \cos\phi}{V I_s} = \frac{I_1}{I_s}\cos\phi = DF \cdot DPF$$

A low power factor means that the cables and the transformer carry more current than the power requires. A capacitor can correct a poor DPF, but it cannot correct a poor DF. For that you need a filter or an active rectifier.

## 30. (True) Power Factor
Use $PF = DF \cdot DPF$ from the previous slide.

For a sine there are no harmonics, so $DF = 1$ and the two power factors are the same. For a distorted current $DF$ is below 1, so the true power factor is always smaller than the displacement power factor.

Example: $DPF = 0.95$ and $DF = 0.7$ give $PF = 0.67$. An instrument that shows only $\cos\phi$ would report 0.95 and hide the problem.

## 31. For this waveform
The current flows in short pulses near the peaks of the voltage. This is the typical input current of a rectifier with a capacitor.

Each pulse sits almost at the centre of the half cycle, so the fundamental of the current is in phase with the voltage: $DPF \approx 1$. But the pulses contain strong harmonics, so $DF$ and the true power factor are well below 1. The load looks resistive to a $\cos\phi$ meter, and still the wires carry a much larger RMS current than the power needs.

## 32. Power Factor of a Distorted Current, live
The two sliders separate the two causes of a poor power factor.

- Set the harmonic to zero and increase the lag: DF stays 1, PF follows $\cos\phi$, and parts of the power curve become negative. Energy swings back to the source.
- Set the lag to zero and increase the harmonic: DPF stays 1, but DF falls. The average power $P$ does not change at all, while $S$ grows.

With a 30° lag and a 60 % third harmonic, $PF = 0.866 \cdot 0.857 = 0.74$.

## 33. THD
THD compares everything that you do not want with the part that you want. A sine has a THD of zero. THD can be larger than 100 %, which happens when the harmonics together exceed the fundamental.

Be careful with the last line. In a resistor the power is proportional to the square of the current, so the ratio of harmonic power to fundamental power is $THD^2$. A THD of 30 % means that the harmonics carry 9 % of the power of the fundamental.

## 34. THD (Total Harmonic Distortion)
The limits on this slide refer to the *voltage* distortion at the point where the customer connects to the grid. IEEE 519 raised the limit for low voltage (up to 1 kV) from 5 % to 8 % in its 2014 edition.

**Why?** Most small loads today contain a rectifier: chargers, computers, LED lamps. Low-voltage networks with more than 5 % became common, while modern equipment tolerates a flat-topped voltage well. The value 8 % also agrees with the compatibility level of the IEC standards. At higher voltage levels the limits stay stricter, because the distortion there reaches many more customers.

## 35. THD (Total Harmonic Distortion)
Click 1: the harmonics satisfy $I_s^2 = I_1^2 + \sum I_h^2$. So you do not need to calculate every harmonic. The total RMS value and the fundamental are enough.

Click 2: divide that equation by $I_1^2$. This gives $(I_s/I_1)^2 = 1 + THD^2$, and since $DF = I_1/I_s$,

$$DF = \frac{1}{\sqrt{1+THD^2}}$$

A THD of 100 % gives $DF = 0.71$. A THD of 20 % gives 0.98: moderate distortion has little effect on the power factor, but it can still break a harmonic limit.

## 36. Quick Question: Derive the THD of a square waveform
The RMS value of the square wave is $I_s = I_d$. The fundamental, dashed in the figure, has the peak $4I_d/\pi$, so $I_{s1} = \dfrac{4}{\pi\sqrt2}I_d = 0.900\,I_d$. Then

$$THD = \frac{\sqrt{I_s^2 - I_{s1}^2}}{I_{s1}} = \sqrt{\frac{\pi^2}{8}-1} = 0.483$$

The result is 48.3 %. It does not depend on $I_d$ or on the frequency.

You can check it with the series: the harmonics are $1/3, 1/5, 1/7, \dots$ of the fundamental, and the root of $1/9 + 1/25 + 1/49 + \dots$ gives the same value.
