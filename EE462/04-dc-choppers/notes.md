## 2. Motor Drives
A motor drive has two tasks. Two electric cars show the difference. Both have a dc motor, 1500 kg and 72 km/h on the flat road, and there both need 30 A.

**Click 1. Torque control.** In a dc machine the torque is $T=K_a\Phi I_a$. With constant flux, torque control and current control are the same thing. The orange car has a fixed current, like an accelerator pedal that is not moved. On the hill the torque is too small, and the speed falls until the load has changed again.

**Speed control.** The speed follows from the torque balance. The speed controller cannot act on the speed directly. It asks for more or less torque, that means for more or less current. The blue car works like a cruise control: at the hill the current rises to 86 A within a second or two, and the speed stays at 72 km/h.

Set the slope to $-4$ %. The speed control now needs a negative current: the motor brakes and works as a generator. A drive with speed control must therefore be able to brake.

The current also decides the heating of motor and converter, so it is always controlled, also inside a speed control.

## 3. Motor Drives
The standard structure of a dc drive is a cascade of two loops.

- The **inner loop** (grey area) compares the current reference with the measured current. The current controller changes the converter voltage until both agree.
- The **outer loop** compares the speed reference with the signal of the tachogenerator TG. The speed controller gives the current reference.

The two loops can be separated because their speeds differ. The current settles in milliseconds, the speed in tenths of a second or more. Tune the inner loop first, then the outer one.

## 4. Motor Drives
The speed controller has a high gain, but its output is limited to $\pm I_{max}$.

- **Large speed error**, for example at start: the controller is in saturation. It asks for $I_{max}$, and the motor accelerates with constant maximum torque. The starting current is limited automatically.
- **Small speed error:** the controller works in the steep linear part and reduces the current until the torque is equal to the load torque.

If the controller has an integral part, it must stop integrating during the saturation (anti-windup). Otherwise the speed overshoots.

## 5. DC Motor Drives wrt Supply
The supply decides the type of converter.

- **Click 1, DC/DC:** a battery, a trolley wire or a dc link is available. A chopper with transistors changes the voltage. This is the topic of this lecture.
- **Click 2, AC/DC:** a single-phase supply with a thyristor bridge, for motors of a few kW.
- **Click 3, three-phase AC/DC:** a three-phase thyristor bridge, for motors from some kW to MW.

The next lecture covers the last two.

The figure shows what the motor gets from each converter. The red line is the average, which sets the speed. The difference between the curve and the average causes the current ripple. The higher its frequency, the smaller is the ripple: 1 kHz and more for the chopper, 100 Hz for the single-phase and 300 Hz for the three-phase bridge at 50 Hz. The thyristor bridges are drawn for a firing angle of 45°.

## 6. DC/DC Drives: Simplest PWM Generator
A switch connects the 12 V source to the resistor for the time $t_{on}$ and disconnects it for the rest of the period $T$. The voltage is either 12 V or 0 V, never between them. The average depends on the ratio of the times.

**Click 1.** The definitions are $D=t_{on}/T$ and $f_s=1/T$. In the figure $D$ is about two thirds, so the average is about 8 V.

An ideal switch has no loss: in the on state its voltage is zero, in the off state its current is zero. A linear regulator would burn the difference voltage times the current.

## 7. DC/DC Drives: Simplest PWM Generator
The average is the area under the pulses divided by the period:

$$V_{dc}=\frac1T\int_0^{t_{on}}V_s\,dt=\frac{t_{on}}{T}V_s=DV_s$$

$D$ lies between 0 and 1, so the output is between 0 and $V_s$. For 9 V from the 12 V source, $D=0.75$.

The motor reacts to the average, because its inductance smooths the current and its inertia smooths the speed. The switching frequency must be high enough for this.

## 8. DC/DC Drives: Simplest PWM Generator
The resistor is harmless, but a motor has inductance.

**Click 1.** The voltage of an inductor is $L\,di/dt$. If the switch opens while 10 A flow through 5 mH, and the current must fall to zero in 1 µs, the voltage is $0.005\cdot10/10^{-6}=50$ kV. The switch does not survive this.

The current needs another path when the switch is open. A diode parallel to the motor gives this path and is reverse biased while the switch is closed.

## 9. One-Quadrant DC Motor Drive
The complete step-down chopper for a motor.

- **Switch closed:** $v_a=V_s$. The supply drives the current through the motor. The diode blocks.
- **Switch open:** the armature inductance keeps the current flowing. It goes through the diode, $v_a\approx0$, and the energy in $L_a$ is used in the motor.

Voltage and current are always positive. The drive can only motor in the forward direction, the first quadrant. It cannot brake: when the back emf is higher than the average voltage, the diode and the switch block the negative current, and the motor simply coasts.

## 10. One-Quadrant DC Motor Drive
Kirchhoff's voltage law gives one equation per switch state.

**Click 1, switch on:** $V_s$ is larger than $R_ai_a+E_a$, so $di_a/dt>0$ and the current rises.

**Click 2, switch off:** the source is replaced by zero. Then $L_a\,di_a/dt=-(R_ai_a+E_a)$, and the current falls.

The back emf $E_a$ is constant during one period, because the speed changes far more slowly than the current. Both are first-order equations with the same time constant.

The figure shows the two circuits. The red path carries the current. In both states the current flows through the motor in the same direction. Only the voltage at the left end changes: the supply when the switch is on, a short circuit through the diode when it is off.

## 11. One-Quadrant DC Motor Drive
The waveforms in steady state, from top to bottom: armature voltage, armature current, switch current, diode current.

- **Interval A** (length $t_1$): the switch conducts. The current rises from $I_1$ to $I_2$.
- **Interval B** (length $t_2$): the diode conducts. The current falls from $I_2$ back to $I_1$.

At each moment $i_a=i_S+i_D$. The motor current is smooth, but the supply current $i_S$ is chopped. A capacitor at the input must provide these pulses.

Continuous mode means that $I_1>0$: the current never reaches zero. In steady state the average inductor voltage is zero, therefore $V_{a,avg}=E_a+R_aI_{a,avg}$.

## 12. One-Quadrant DC Motor Drive
**Click 1.** The armature is an R-L circuit with the time constant $\tau_a=L_a/R_a$, for example 50 ms.

**Click 2.** The solution has two parts: the initial current $I_1$ dies away, and the final value $(V_s-E_a)/R_a$ builds up. Check the limits: $t=0$ gives $I_1$, $t\to\infty$ gives the final value.

**Click 3.** For $t\ll\tau_a$ use $e^{-x}\approx1-x$. The current becomes a straight line. With a switching period of 0.1 ms and $\tau_a=50$ ms the error is negligible, so in practice we draw triangles.

The figure uses $V_s=100$ V, $E_a=50$ V, $R_a=1\ \Omega$, $L_a=5$ mH and $I_1=8$ A. The upper plot shows the whole exponential curve, which would end at 50 A. The lower plot shows only one on-time of 120 µs. The exact curve and the straight line differ by 0.012 A and cannot be distinguished.

## 13. Freewheeling Mode
**Click 1.** The current at the end of the on time is $I_2$. Insert $t=dT$ in the equation of the last slide. The first exponent on the slide should read $-dT/\tau_a$ with a capital $T$, as in the second one.

**Click 2.** During freewheeling the final value is $-E_a/R_a$. The time starts again from zero at the switching instant. The current moves towards this negative value but cannot pass zero, because the diode blocks.

**Click 3.** The linear form shows that the resistance and the back emf both pull the current down.

The figure shows a long freewheeling interval with $I_2=20$ A, $E_a=50$ V, $R_a=1\ \Omega$ and $L_a=5$ mH. The dashed curve is the formula of click 2. It is valid only down to zero, here after 1.7 ms. Then the diode blocks and the current stays at zero. If the switch closes again before this moment, the operation is continuous.

## 14. Continuous Mode of Operation
In steady state the current at the end of the period is $I_1$ again. This gives two equations for $I_1$ and $I_2$. Their difference is the ripple formula on the slide. $E_a$ has disappeared: the ripple does not depend on the speed or the load, only on $V_s$, $d$ and $T/\tau_a$.

**Click 1 and 2.** The formula is symmetrical in $d$ and $1-d$, so the maximum is at $d=0.5$.

**Click 3.** For $T\ll\tau_a$, $\tanh x\approx x$ and

$$\Delta I_{max}\approx\frac{V_s}{R_a}\cdot\frac{T}{4\tau_a}=\frac{V_s}{4L_af_s}$$

Example: 100 V, 5 mH and 5 kHz give 1 A. A higher frequency or more inductance reduces the ripple.

## 15. Current Ripple: the Short Way
The formula with the exponential functions on the previous slide is exact. This one is almost as good and shows the influence of each quantity.

**Click 1.** During the on time the inductor voltage is $V_s-E_a$, almost constant. The current rises in a straight line.

**Click 2.** In steady state the average voltage at the inductor is zero, so $E_a=dV_s$. Insert it.

**Click 3.** The parabola $d(1-d)$ has its maximum 1/4 at $d=0.5$. For small and for large $d$ the ripple disappears, because the voltage is then almost pure dc.

**Click 4.** For this example with $R_a=1\ \Omega$ the exact formula gives 0.99997 A.

What the ripple does: it adds copper loss, because $I_{rms}^2=I_{av}^2+\Delta I^2/12$, it makes a pulsating torque, and it causes iron loss and noise. A usual target is a ripple of 10 to 20 % of the rated current. Many motors reach this with their own inductance if $f_s$ is above some kHz. Above 16 kHz the noise is no longer audible.

## 16. Discontinuous Mode
Discontinuous means that the current reaches zero before the switch closes again. It happens when the average current is smaller than half of the ripple.

- **Click 2:** a high $E_a$ makes the current fall faster.
- **Click 3:** a light load needs only a small average current.
- **Click 4:** a long period gives the current more time to fall.
- **Click 5:** a low inductance gives more ripple.

While the current is zero, the motor terminals show $E_a$ and not zero. The average voltage is then higher than $dV_s$, and the speed at light load rises above the expected value. The control loop also changes its behaviour.

The figure shows such a case: $V_s=100$ V, $E_a=60$ V, $d=0.4$, 1 kHz, 5 mH, $R_a$ neglected. The current rises to 3.2 A and falls to zero after 67 % of the period. In the coloured intervals nothing conducts and the voltmeter at the motor shows $E_a$. The average voltage is 60 V, although $dV_s$ is only 40 V.

## 17. Discontinuous Mode: What Does the Speed Do?
The previous slide says *when* the current becomes discontinuous. This one calculates the effect.

At the boundary the current just touches zero, so the average is half of the ripple.

**Click 1.** The current is a triangle with a pause. The falling part lasts $L_a\hat I/E_a=dT(V_s-E_a)/E_a$. Together with the on time this gives $dT\,V_s/E_a$. The average current is the area of the triangle divided by $T$.

**Click 2.** Solve for $E_a$. Check the limits: at the boundary current the formula gives $E_a=dV_s$, and for $I_{av}\to0$ it gives $E_a=V_s$. Without load the motor runs up to the speed of the full supply voltage, whatever the duty cycle is.

**Click 3.** In the figure the horizontal lines are the continuous mode: the speed follows the duty cycle and does not depend on the load. In the coloured area the speed rises steeply when the load falls. Seen from the controller, the gain of the converter changes, so a loop tuned for continuous operation becomes slow.

The remedies are a higher frequency, more inductance, or a second switch that lets the current become negative. $R_a$ is neglected.

## 18. DC Chopper
If the switching is fast compared with $\tau_a$, forget the ripple and use averages.

**Click 1.** The average voltage across $L_a$ is zero in steady state, so

$$dV_s = E_a + R_aI_{av}$$

Example: $V_s=100$ V, $d=0.6$, $E_a=50$ V, $R_a=1\ \Omega$ give $I_{av}=10$ A.

The torque follows from $I_{av}$, because it is linear in the current. The copper loss does not: it needs the rms current, which is a little higher than the average. The method is valid only in continuous mode.

The figure shows the averaged circuit. Switch and diode are replaced by a dc source with the value $dV_s$. The inductor has no average voltage, so it disappears in steady state. The numbers are those of the example.

## 19. First Quadrant Chopper
**Click 1.** The switch in series with the supply and the freewheeling diode FD across the load. Output voltage and output current are both positive. The operating point lies in quadrant I.

- Chopper on: $V_o=V_s$, power flows from the supply to the load.
- Chopper off: the current circulates through FD, $V_o=0$.

The average is $V_o=dV_s$. This is a buck converter. The motor drives in the forward direction, and braking is not possible.

## 20. Second Quadrant Chopper
Now the switch is parallel to the load and the diode $D_2$ leads back to the supply. The load must contain a source $E$, here the back emf of a turning motor. The real current is opposite to the arrow $i_o$, so it is negative.

- **Chopper on:** $E$ drives the current through $L$ and the switch. $L$ stores energy.
- **Chopper off:** the inductor keeps the current flowing. It pushes it through $D_2$ into the supply, although $E<V_s$.

This is a boost converter from the motor to the supply: $E\approx(1-d)V_s$. The machine is a generator and brakes. This is **regenerative braking** in quadrant II.

## 21. Regenerative Braking: How Can 40 V Charge 100 V?
The motor voltage is lower than the supply voltage, and still the energy flows into the supply. The inductor makes this possible.

**Click 1.** While the chopper is on, the motor is short-circuited through $L$. Its own voltage drives a growing current, and $L$ stores energy. When the chopper opens, the current must continue. Now $E$ and the inductor voltage act together against $V_s$ through the diode $D_2$.

**Click 2.** The rise and the fall of the current are equal in steady state. The result is the equation of a boost converter, with $E$ as the input. For $E=40$ V and $V_s=100$ V the chopper is on for 60 % of the time.

In the figure the motor current is negative all the time, with an average of $-10$ A. The supply current flows only while the chopper is off, with an average of $-4$ A: $40\cdot10=100\cdot4$ W.

**Click 3.** With the armature resistance the chopper must be on for 70 % of the time, and one quarter of the power stays in the armature.

**Click 4.** At very low speed the back emf is smaller than the resistive drop. The last part of the stop needs energy from the supply or a mechanical brake.

## 22. Two-Quadrant Chopper
Put both choppers in one circuit. CH1 and FD form the buck converter for motoring, CH2 and $D_2$ the boost converter for braking. The output voltage is always positive, the current can have both signs.

The change from motoring to braking needs no mechanical switch. The control only lowers the average voltage below $E$, and the current reverses.

CH1 and CH2 must never be on together, because they would short the supply. A short dead time between their signals prevents this.

## 23. Two-Quadrant Chopper
The same circuit as a half bridge with transistors. The numbers follow the bridge of the next slides.

- **Forward motoring:** $i_a>0$. $T_1$ carries it when on, $D_4$ during freewheeling.
- **Regenerative braking:** $i_a<0$. $T_4$ carries it when on, $D_1$ returns it to the supply when $T_4$ turns off.

In practice $T_1$ and $T_4$ are switched in opposition. The average is $V_o=dV_s$ for either sign of the current, and the discontinuous mode does not exist. The direction of the current, not the gate signal, decides whether transistor or diode conducts.

## 24. Two-Quadrant Chopper: Dead Time
A transistor needs some time to turn off, so the other one may turn on only after the dead time. In the figure the dead time is drawn much longer than in reality, and the dashed line is the ideal output.

**Click 1.** During the dead time no transistor is on, but the armature current continues through a diode. A positive current comes from the lower rail through $D_4$, a negative current goes to the upper rail through $D_1$.

**Click 2.** For $i_a>0$ the positive pulse is shorter by $t_d$, for $i_a<0$ it is longer by $t_d$. The error of the average is $t_d/T$ times the supply voltage, with the sign opposite to the current. It acts like a voltage drop that does not depend on the size of the current.

**Click 3.** At low speed the error is a large part of the voltage. When the current changes its sign, the voltage jumps by twice the error. Good drives measure the sign of the current and correct the duty cycle.

## 25. Alternative Two-Quadrant Chopper
Two transistors on one diagonal, two diodes on the other. The current can flow only from left to right through the armature, but the voltage can have both signs: quadrants I and IV.

- $T_1$ and $T_2$ on: $V_o=+V_s$, motoring.
- One transistor on, for example $T_1$ with $D_3$: the current circulates, $V_o=0$.
- Both off: the current flows through $D_3$ and $D_4$, $V_o=-V_s$. Energy returns to the supply.

Quadrant IV needs $E<0$, so the motor turns backwards while the torque stays positive, for example when a hoist lowers its load. This circuit cannot brake a forward-turning motor by regeneration. There is no path that shorts the supply through one leg, a safety advantage.

## 26. Four-Quadrant Chopper
Two half bridges, with the motor between their midpoints. The output voltage is the difference of the two leg voltages: $+V_s$, $0$ or $-V_s$. The four diodes allow the current in both directions at any voltage.

- $T_1$ and $T_2$ on: $V_o=+V_s$.
- $T_3$ and $T_4$ on: $V_o=-V_s$.
- Two upper or two lower devices: $V_o=0$.

All four combinations of sign for voltage and current are possible. The same bridge is also the single-phase inverter. The capacitor $C_f$ carries the current pulses and receives the energy in braking.

## 27. Four-Quadrant Chopper, live
The red path shows which devices carry the current at this moment. The green gate lines show which transistors are switched on.

- **Motoring** ($d=0.8$, $E=40$ V): $T_1T_2$, then $D_3D_4$. In the second interval energy flows back to the supply for a short time, although the average power is positive.
- **Braking** ($d=0.6$, $E=60$ V): $V_o=20$ V is below $E$. The current is negative. $D_1D_2$ conduct, although $T_1T_2$ have their gate signal.
- Make $E$ negative and choose $d<0.5$ for reverse operation.
- Set $V_o$ close to $E$: the current crosses zero, and all four pairs conduct in one period.

$V_o=(2d-1)V_s$, so $d=0.5$ gives zero average voltage.

## 28. Four-Quadrant Chopper
The vertical axis is the speed, which has the sign of $E$. The horizontal axis is the torque, which has the sign of $I_a$.

| Quadrant | Speed | Torque | Mode |
|---|---|---|---|
| I | + | + | forward motoring |
| II | + | − | forward braking |
| III | − | − | reverse motoring |
| IV | − | + | reverse braking |

A normal reversal goes through three of them: motoring in I, braking in II until the speed is zero, then motoring in III. The torque keeps its negative sign during braking and reverse acceleration, so nothing special happens at zero speed.

## 29. DC Motor Braking, live
Choose a braking method, start the braking and compare the curves.

- **Coast:** only friction stops the motor. It takes the longest time.
- **Dynamic:** a resistor across the armature turns the kinetic energy into heat. The torque falls with the speed, so the last part is slow.
- **Plugging:** the supply is reversed. The torque is high down to zero, but supply energy and kinetic energy both become heat in the resistors, and the supply must be opened at standstill.
- **Regenerative:** the converter returns a part of the energy to the battery.

The energy bar shows where the kinetic energy $\tfrac12J\omega^2$ goes. Only the last method recovers any of it.

## 30. Exercise
Solve each part first, then click for the answer. The method is always the same: find the average output voltage from the armature circuit, then the duty cycle from $V_o=(2d-1)V_s$.

**Click 1.** $V_o=40+2\cdot10=60$ V, so $d=0.8$. The supply delivers $60\cdot10=600$ W. Of this 400 W become mechanical power and 200 W heat the armature.

**Click 2.** The current is negative: $V_o=60-2\cdot20=20$ V, so $d=0.6$. The motor converts $60\cdot20=1200$ W. The armature takes 800 W as heat, and 400 W go back to the supply. The duty cycle is above 0.5 although the motor brakes. Only the relation between $V_o$ and $E$ decides the mode.

**Click 3.** Voltage, back emf and current are negative: $V_o=-30-2\cdot15=-60$ V, so $d=0.2$. The power $V_oI_a$ is positive, 900 W: the machine is a motor.

Set these values in the live page of the four-quadrant chopper and check them.

## 31. Control of Four-Quadrant Choppers
**Click 1 and 2.** A triangular carrier is compared with the control voltage.

- $v_{control}>v_{tri}$: $T_1$ and $T_2$ on, $v_o=+V_s$.
- $v_{control}<v_{tri}$: $T_3$ and $T_4$ on, $v_o=-V_s$.

The geometry of the triangle gives $V_o=V_s\,\dfrac{v_{control}}{\hat V_{tri}}$: the bridge is a linear amplifier with constant gain. In the figure $v_{control}=0.4\,\hat V_{tri}$, so $V_o=0.4\,V_s$ and $d=0.7$.

The current rises while $v_o=+V_s$ and falls while $v_o=-V_s$. Its frequency is the carrier frequency.

## 32. Control of Four-Quadrant Choppers
- **Switching frequency:** equal to the carrier frequency. Switching loss and filter can be designed for one frequency.
- **Click 1, speed of response:** fast. The controller can change the duty cycle once per period, but the current controller itself needs some periods.
- **Click 2, ripple:** given by voltage, inductance and frequency. The control does not measure or limit it.
- **Click 3, filter:** small, because the harmonics sit at known, high frequencies.

These properties make PWM the standard in industrial drives.

The figure is calculated for a bipolar bridge with 100 V, 5 mH and $E=40$ V at 5 kHz. The ripple is 1.6 A. All its harmonics lie at 5, 10 and 15 kHz, so a filter can be designed for exactly these frequencies. "Fixed" for the ripple means that the frequency and the voltages set it. It still changes with the speed, because the duty cycle changes.

## 33. Full-Bridge PWM, live
The page compares two ways to switch the same bridge. It starts with bipolar switching, an average of 40 V and a back emf of 20 V.

- **Bipolar:** the diagonal pairs switch together. The output jumps between $+V_d$ and $-V_d$.
- **Unipolar:** each leg has its own comparison, with $v_{control}$ and $-v_{control}$. The output jumps between $V_d$ and 0, or between 0 and $-V_d$.

Switch from bipolar to unipolar and compare the ripple: 8.4 A against 2.4 A. In the unipolar case the voltage steps are half as large and the output frequency is twice the switching frequency. The current ripple becomes much smaller with the same transistors.

Increase the back emf to 60 V. The average current becomes negative while the voltage stays positive: quadrant II, the motor brakes and feeds the supply.

Press *Pause* to see which devices conduct at this moment. *More* has the switching frequency, the dead time and a sine reference.

## 34. Control of Four-Quadrant Choppers
The controller compares the measured current with a band around the reference.

- Current below the lower threshold: the switch turns on and the current rises.
- Current above the upper threshold: the switch turns off and the current falls.

There is no carrier and no PI controller. The current itself decides when to switch, so it stays inside the band at all times.

Look at the times. The rise is faster than the fall here. If voltage, back emf or inductance change, the slopes change, and so does the switching frequency.

## 35. Control of Four-Quadrant Choppers
- **Switching frequency:** varies. With bipolar switching and band width $\Delta I$ it is $f_s=\dfrac{V_s^2-E^2}{2V_sL_a\Delta I}$, neglecting $R_a$. It is highest at standstill and falls as the speed rises.
- **Click 1, response:** the fastest possible. After a step of the reference the full voltage is applied until the current arrives.
- **Click 2, ripple:** adjustable, equal to the chosen band.
- **Click 3, filter:** harder to design, because the harmonics are spread over a range. A narrow band means a high frequency and more switching loss.

Choose hysteresis control for a fast and simple current loop, PWM for a constant frequency.

The figure shows the same bridge with a band of 1 A while the motor speeds up from $E=5$ V to $E=85$ V. The ripple is always 1 A. The switching is fast at low speed and slow at high speed. In the spectrum the harmonics are spread from about 3 to 10 kHz, with a second band above. No single peak is high, but no filter can remove them all.

## 36. Hysteresis Control: Switching Frequency
**Click 1.** While $v_o=+V_s$ the inductor voltage is $V_s-E$. While $v_o=-V_s$ it is $-(V_s+E)$. In both intervals the current crosses the whole band.

**Click 2.** Add both times and take the reciprocal value.

**Click 3.** The frequency is highest at standstill, where the back emf is zero. This is also the moment of the highest starting current, so the transistors have the largest loss exactly there. The band must be chosen for this worst case.

A narrow band gives a smooth current, but halving the band doubles the frequency. Real controllers therefore limit the frequency, or they change the band with the speed so that the frequency stays constant. The delay of the current measurement also matters: during the delay the current leaves the band a little.

## 37. Motor Drives
The same block diagram as at the beginning, but now you know the contents of the converter block: a chopper with PWM or hysteresis control. With hysteresis control the current controller and the modulator are one unit.

The links explain the design of the PI or PID controllers. A short summary: the proportional part reacts to the present error, the integral part removes the steady-state error, and the derivative part damps. Speed loops usually need only P and I.

## 38. Input to the Chopper
**Click 1.** The dc voltage for the chopper usually comes from the three-phase grid.

- **Rectifier:** six diodes. The dc voltage is about $1.35\,V_{ll}$, about 540 V at 400 V.
- **DC link filter:** $L_f$ and $C_f$ smooth the voltage and separate the grid from the switching pulses.
- **Braking circuit:** the diodes cannot return energy. In braking the capacitor voltage rises. The control then turns on $T_7$, and the energy becomes heat in $R_{ex}$.
- **Chopper and load:** the circuits of the previous slides.

Without $T_7$ and $R_{ex}$ the braking energy would destroy the capacitor or the transistors.

## 39. Input to the Chopper
**Click 1, advantages.** The diodes conduct at the natural instants, so the fundamental current is almost in phase with the voltage. This is the displacement factor, close to 1. The true power factor also contains the harmonics: 0.955 with an ideal smooth dc current, and lower if only a capacitor smooths the voltage. No gate signals are needed, so the circuit is cheap and robust.

**Click 2, disadvantage.** The current can flow only from the grid to the dc link, and the dc voltage cannot be negative. Regenerative braking into the grid is impossible.

This matters for elevators, cranes and trains. For pumps and fans it does not.

The figure shows the current of one phase for a load of 15 kW at 400 V. With a large inductor the current consists of blocks of 120° and the power factor is 0.955. With only a capacitor (3 mF, 0.15 mH of grid inductance per phase) the diodes conduct only near the peaks of the line voltages. The current has two narrow pulses of 70 A in each half period. Its fundamental is still almost in phase with the voltage, but the harmonics reduce the power factor to 0.69.

## 40. No Regenerative Braking: Where Does the Energy Go?
The rectifier diodes block the way back to the grid. All energy that the chopper returns stays in the dc link.

**Click 1 and 2.** Compare the numbers. The capacitor can take only a very small part of the kinetic energy. Without another path the voltage would pass 1000 V in a few hundredths of a second, and the capacitor and the transistors would be destroyed.

**Click 3.** The braking transistor $T_7$ connects $R_{ex}$ when the voltage reaches the upper threshold, here 750 V, and disconnects it at 720 V. The resistor must be able to take the largest braking power, $T\omega=100\cdot157=15.7$ kW at the beginning. A larger resistance would not stop the voltage from rising. The figure is calculated with 30 Ω.

**Click 4.** A stop once per minute gives a mean power of only about 100 W, so the resistor can be small. An elevator or a crane that brakes for a long time needs a large one, or a converter that returns the energy to the grid.

Losses in the motor and the chopper are neglected. They help a little.

## 41. Input to the Chopper
**Click 1.** Add a second converter that carries the current in the other direction. The diode rectifier supplies the dc link for motoring. The thyristor converter is connected in antiparallel and returns the energy in braking.

The dc link voltage keeps its sign, and the dc current reverses. That is why the second converter has the opposite direction.

The modern alternative is one bridge with six transistors and diodes at the grid side (active front end). It works in both directions with a sinusoidal current and unity power factor, at a higher price.

## 42. Input to the Chopper
The thyristor converter works as an inverter with a firing angle between 90° and 180°. Seen from the dc link, its counter voltage has the maximum value $1.35\,V_{ll}$ at $\alpha=180°$.

Current flows into the grid only if the dc link voltage is higher than this counter voltage: $V_s>1.35\,V_{ll}|\cos\alpha|$. With $\alpha$ close to 180° the limit is about $1.35\,V_{ll}$. In normal operation the diode rectifier holds the link at just this value, so no current circulates. In braking the capacitor voltage rises, and the regeneration begins.

Exactly 180° is not allowed: the thyristors need time to commutate and to recover their blocking capability. About 150° to 165° is usual. An autotransformer then raises the ac voltage on the inverter side.

The figure is drawn for a 400 V grid. The black curve is the counter voltage of the converter. Above it, in the green area, current flows into the grid. The blue line is the dc link voltage in motoring, 540 V. At $\alpha=150°$ the counter voltage is only 468 V. The converter would then draw current from the diode rectifier through the link even when the motor does not brake. At 165° it is 522 V, still a little too low. An autotransformer between grid and converter raises the curve above 540 V.

## 43. Conclusions
The slide is left open for discussion. The main points of the lecture:

- The average voltage of a chopper is $dV_s$ with one leg and $(2d-1)V_s$ with a bipolar full bridge.
- The armature inductance smooths the current. The ripple is largest at $d=0.5$ and falls with frequency and inductance.
- The devices decide the quadrants: one switch and one diode give one, a half bridge two, a full bridge four.
- Regenerative braking needs a chopper that carries negative current **and** a supply that accepts the energy.
- A dc drive has a fast current loop inside a slower speed loop.
