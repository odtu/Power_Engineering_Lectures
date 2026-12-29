## 2. Motor Drives
A motor drive has two tasks.

**Click 1. Torque control.** In a dc machine the torque is $T=K_a\Phi I_a$. With constant flux, torque control and current control are the same thing. The current also decides the heating of motor and converter, so it must always be controlled.

**Speed control.** The speed follows from the torque balance. The speed controller cannot act on the speed directly. It asks for more or less torque, that means for more or less current.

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

## 13. Freewheeling Mode
**Click 1.** The current at the end of the on time is $I_2$. Insert $t=dT$ in the equation of the last slide. The first exponent on the slide should read $-dT/\tau_a$ with a capital $T$, as in the second one.

**Click 2.** During freewheeling the final value is $-E_a/R_a$. The time starts again from zero at the switching instant. The current moves towards this negative value but cannot pass zero, because the diode blocks.

**Click 3.** The linear form shows that the resistance and the back emf both pull the current down.

## 14. Continuous Mode of Operation
In steady state the current at the end of the period is $I_1$ again. This gives two equations for $I_1$ and $I_2$. Their difference is the ripple formula on the slide. $E_a$ has disappeared: the ripple does not depend on the speed or the load, only on $V_s$, $d$ and $T/\tau_a$.

**Click 1 and 2.** The formula is symmetrical in $d$ and $1-d$, so the maximum is at $d=0.5$.

**Click 3.** For $T\ll\tau_a$, $\tanh x\approx x$ and

$$\Delta I_{max}\approx\frac{V_s}{R_a}\cdot\frac{T}{4\tau_a}=\frac{V_s}{4L_af_s}$$

Example: 100 V, 5 mH and 5 kHz give 1 A. A higher frequency or more inductance reduces the ripple.

## 15. Discontinuous Mode
Discontinuous means that the current reaches zero before the switch closes again. It happens when the average current is smaller than half of the ripple.

- **Click 2:** a high $E_a$ makes the current fall faster.
- **Click 3:** a light load needs only a small average current.
- **Click 4:** a long period gives the current more time to fall.
- **Click 5:** a low inductance gives more ripple.

While the current is zero, the motor terminals show $E_a$ and not zero. The average voltage is then higher than $dV_s$, and the speed at light load rises above the expected value. The control loop also changes its behaviour.

## 16. DC Chopper
If the switching is fast compared with $\tau_a$, forget the ripple and use averages.

**Click 1.** The average voltage across $L_a$ is zero in steady state, so

$$dV_s = E_a + R_aI_{av}$$

Example: $V_s=100$ V, $d=0.6$, $E_a=50$ V, $R_a=1\ \Omega$ give $I_{av}=10$ A.

The torque follows from $I_{av}$, because it is linear in the current. The copper loss does not: it needs the rms current, which is a little higher than the average. The method is valid only in continuous mode.

## 17. First Quadrant Chopper
**Click 1.** The switch in series with the supply and the freewheeling diode FD across the load. Output voltage and output current are both positive. The operating point lies in quadrant I.

- Chopper on: $V_o=V_s$, power flows from the supply to the load.
- Chopper off: the current circulates through FD, $V_o=0$.

The average is $V_o=dV_s$. This is a buck converter. The motor drives in the forward direction, and braking is not possible.

## 18. Second Quadrant Chopper
Now the switch is parallel to the load and the diode $D_2$ leads back to the supply. The load must contain a source $E$, here the back emf of a turning motor. The real current is opposite to the arrow $i_o$, so it is negative.

- **Chopper on:** $E$ drives the current through $L$ and the switch. $L$ stores energy.
- **Chopper off:** the inductor keeps the current flowing. It pushes it through $D_2$ into the supply, although $E<V_s$.

This is a boost converter from the motor to the supply: $E\approx(1-d)V_s$. The machine is a generator and brakes. This is **regenerative braking** in quadrant II.

## 19. Two-Quadrant Chopper
Put both choppers in one circuit. CH1 and FD form the buck converter for motoring, CH2 and $D_2$ the boost converter for braking. The output voltage is always positive, the current can have both signs.

The change from motoring to braking needs no mechanical switch. The control only lowers the average voltage below $E$, and the current reverses.

CH1 and CH2 must never be on together, because they would short the supply. A short dead time between their signals prevents this.

## 20. Two-Quadrant Chopper
The same circuit as a half bridge with transistors. The numbers follow the bridge of the next slides.

- **Forward motoring:** $i_a>0$. $T_1$ carries it when on, $D_4$ during freewheeling.
- **Regenerative braking:** $i_a<0$. $T_4$ carries it when on, $D_1$ returns it to the supply when $T_4$ turns off.

In practice $T_1$ and $T_4$ are switched in opposition. The average is $V_o=dV_s$ for either sign of the current, and the discontinuous mode does not exist. The direction of the current, not the gate signal, decides whether transistor or diode conducts.

## 21. Alternative Two-Quadrant Chopper
Two transistors on one diagonal, two diodes on the other. The current can flow only from left to right through the armature, but the voltage can have both signs: quadrants I and IV.

- $T_1$ and $T_2$ on: $V_o=+V_s$, motoring.
- One transistor on, for example $T_1$ with $D_3$: the current circulates, $V_o=0$.
- Both off: the current flows through $D_3$ and $D_4$, $V_o=-V_s$. Energy returns to the supply.

Quadrant IV needs $E<0$, so the motor turns backwards while the torque stays positive, for example when a hoist lowers its load. This circuit cannot brake a forward-turning motor by regeneration. There is no path that shorts the supply through one leg, a safety advantage.

## 22. Four-Quadrant Chopper
Two half bridges, with the motor between their midpoints. The output voltage is the difference of the two leg voltages: $+V_s$, $0$ or $-V_s$. The four diodes allow the current in both directions at any voltage.

- $T_1$ and $T_2$ on: $V_o=+V_s$.
- $T_3$ and $T_4$ on: $V_o=-V_s$.
- Two upper or two lower devices: $V_o=0$.

All four combinations of sign for voltage and current are possible. The same bridge is also the single-phase inverter. The capacitor $C_f$ carries the current pulses and receives the energy in braking.

## 23. Four-Quadrant Chopper, live
The red path shows which devices carry the current at this moment. The green gate lines show which transistors are switched on.

- **Motoring** ($d=0.8$, $E=40$ V): $T_1T_2$, then $D_3D_4$. In the second interval energy flows back to the supply for a short time, although the average power is positive.
- **Braking** ($d=0.6$, $E=60$ V): $V_o=20$ V is below $E$. The current is negative. $D_1D_2$ conduct, although $T_1T_2$ have their gate signal.
- Make $E$ negative and choose $d<0.5$ for reverse operation.
- Set $V_o$ close to $E$: the current crosses zero, and all four pairs conduct in one period.

$V_o=(2d-1)V_s$, so $d=0.5$ gives zero average voltage.

## 24. Four-Quadrant Chopper
The vertical axis is the speed, which has the sign of $E$. The horizontal axis is the torque, which has the sign of $I_a$.

| Quadrant | Speed | Torque | Mode |
|---|---|---|---|
| I | + | + | forward motoring |
| II | + | − | forward braking |
| III | − | − | reverse motoring |
| IV | − | + | reverse braking |

A normal reversal goes through three of them: motoring in I, braking in II until the speed is zero, then motoring in III. The torque keeps its negative sign during braking and reverse acceleration, so nothing special happens at zero speed.

## 25. DC Motor Braking, live
Choose a braking method, start the braking and compare the curves.

- **Coast:** only friction stops the motor. It takes the longest time.
- **Dynamic:** a resistor across the armature turns the kinetic energy into heat. The torque falls with the speed, so the last part is slow.
- **Plugging:** the supply is reversed. The torque is high down to zero, but supply energy and kinetic energy both become heat in the resistors, and the supply must be opened at standstill.
- **Regenerative:** the converter returns a part of the energy to the battery.

The energy bar shows where the kinetic energy $\tfrac12J\omega^2$ goes. Only the last method recovers any of it.

## 26. Exercise
The slide is empty, so here is an exercise. A four-quadrant chopper has $V_s=100$ V, $R_a=2\ \Omega$ and bipolar PWM.

**a)** The motor turns forward with $E=40$ V and needs 10 A. Find $d$.
$V_o=E+R_aI_a=60$ V. From $V_o=(2d-1)V_s$: $d=0.8$. Quadrant I, power from the supply 600 W.

**b)** At $E=60$ V the motor must brake with 20 A. Find $d$.
$V_o=60-2\cdot20=20$ V, so $d=0.6$. Quadrant II. The supply receives $20\cdot20=400$ W. The motor converts $60\cdot20=1200$ W, and 800 W heat the armature.

**c)** Reverse motoring with $E=-30$ V and $-15$ A: $V_o=-60$ V, $d=0.2$, quadrant III.

Set these values in the live page and check them.

## 27. Control of Four-Quadrant Choppers
**Click 1 and 2.** A triangular carrier is compared with the control voltage.

- $v_{control}>v_{tri}$: $T_1$ and $T_2$ on, $v_o=+V_s$.
- $v_{control}<v_{tri}$: $T_3$ and $T_4$ on, $v_o=-V_s$.

The geometry of the triangle gives $V_o=V_s\,\dfrac{v_{control}}{\hat V_{tri}}$: the bridge is a linear amplifier with constant gain. In the figure $v_{control}=0.4\,\hat V_{tri}$, so $V_o=0.4\,V_s$ and $d=0.7$.

The current rises while $v_o=+V_s$ and falls while $v_o=-V_s$. Its frequency is the carrier frequency.

## 28. Control of Four-Quadrant Choppers
- **Switching frequency:** equal to the carrier frequency. Switching loss and filter can be designed for one frequency.
- **Click 1, speed of response:** fast. The controller can change the duty cycle once per period, but the current controller itself needs some periods.
- **Click 2, ripple:** given by voltage, inductance and frequency. The control does not measure or limit it.
- **Click 3, filter:** small, because the harmonics sit at known, high frequencies.

These properties make PWM the standard in industrial drives.

## 29. Full-Bridge PWM, live
The page compares two ways to switch the same bridge.

- **Bipolar:** the diagonal pairs switch together. The output jumps between $+V_d$ and $-V_d$.
- **Unipolar:** each leg has its own comparison, with $v_{control}$ and $-v_{control}$. The output jumps between $V_d$ and 0, or between 0 and $-V_d$.

Switch from bipolar to unipolar and compare the ripple. In the unipolar case the voltage steps are half as large and the output frequency is twice the switching frequency. The current ripple becomes much smaller with the same transistors.

Increase the back emf until the average current changes its sign and watch the quadrant.

## 30. Control of Four-Quadrant Choppers
The controller compares the measured current with a band around the reference.

- Current below the lower threshold: the switch turns on and the current rises.
- Current above the upper threshold: the switch turns off and the current falls.

There is no carrier and no PI controller. The current itself decides when to switch, so it stays inside the band at all times.

Look at the times. The rise is faster than the fall here. If voltage, back emf or inductance change, the slopes change, and so does the switching frequency.

## 31. Control of Four-Quadrant Choppers
- **Switching frequency:** varies. With bipolar switching and band width $\Delta I$ it is $f_s=\dfrac{V_s^2-E^2}{2V_sL_a\Delta I}$, neglecting $R_a$. It is highest at standstill and falls as the speed rises.
- **Click 1, response:** the fastest possible. After a step of the reference the full voltage is applied until the current arrives.
- **Click 2, ripple:** adjustable, equal to the chosen band.
- **Click 3, filter:** harder to design, because the harmonics are spread over a range. A narrow band means a high frequency and more switching loss.

Choose hysteresis control for a fast and simple current loop, PWM for a constant frequency.

## 32. Motor Drives
The same block diagram as at the beginning, but now you know the contents of the converter block: a chopper with PWM or hysteresis control. With hysteresis control the current controller and the modulator are one unit.

The links explain the design of the PI or PID controllers. A short summary: the proportional part reacts to the present error, the integral part removes the steady-state error, and the derivative part damps. Speed loops usually need only P and I.

## 33. Input to the Chopper
**Click 1.** The dc voltage for the chopper usually comes from the three-phase grid.

- **Rectifier:** six diodes. The dc voltage is about $1.35\,V_{ll}$, about 540 V at 400 V.
- **DC link filter:** $L_f$ and $C_f$ smooth the voltage and separate the grid from the switching pulses.
- **Braking circuit:** the diodes cannot return energy. In braking the capacitor voltage rises. The control then turns on $T_7$, and the energy becomes heat in $R_{ex}$.
- **Chopper and load:** the circuits of the previous slides.

Without $T_7$ and $R_{ex}$ the braking energy would destroy the capacitor or the transistors.

## 34. Input to the Chopper
**Click 1, advantages.** The diodes conduct at the natural instants, so the fundamental current is almost in phase with the voltage. This is the displacement factor, close to 1. The true power factor also contains the harmonics: 0.955 with an ideal smooth dc current, and lower if only a capacitor smooths the voltage. No gate signals are needed, so the circuit is cheap and robust.

**Click 2, disadvantage.** The current can flow only from the grid to the dc link, and the dc voltage cannot be negative. Regenerative braking into the grid is impossible.

This matters for elevators, cranes and trains. For pumps and fans it does not.

## 35. Input to the Chopper
**Click 1.** Add a second converter that carries the current in the other direction. The diode rectifier supplies the dc link for motoring. The thyristor converter is connected in antiparallel and returns the energy in braking.

The dc link voltage keeps its sign, and the dc current reverses. That is why the second converter has the opposite direction.

The modern alternative is one bridge with six transistors and diodes at the grid side (active front end). It works in both directions with a sinusoidal current and unity power factor, at a higher price.

## 36. Input to the Chopper
The thyristor converter works as an inverter with a firing angle between 90° and 180°. Seen from the dc link, its counter voltage has the maximum value $1.35\,V_{ll}$ at $\alpha=180°$.

Current flows into the grid only if the dc link voltage is higher than this counter voltage: $V_s>1.35\,V_{ll}|\cos\alpha|$. With $\alpha$ close to 180° the limit is about $1.35\,V_{ll}$. In normal operation the diode rectifier holds the link at just this value, so no current circulates. In braking the capacitor voltage rises, and the regeneration begins.

Exactly 180° is not allowed: the thyristors need time to commutate and to recover their blocking capability. About 150° to 165° is usual. An autotransformer then raises the ac voltage on the inverter side.

## 37. Conclusions
The slide is left open for discussion. The main points of the lecture:

- The average voltage of a chopper is $dV_s$ with one leg and $(2d-1)V_s$ with a bipolar full bridge.
- The armature inductance smooths the current. The ripple is largest at $d=0.5$ and falls with frequency and inductance.
- The devices decide the quadrants: one switch and one diode give one, a half bridge two, a full bridge four.
- Regenerative braking needs a chopper that carries negative current **and** a supply that accepts the energy.
- A dc drive has a fast current loop inside a slower speed loop.
