## 2. Review: Torque in Synchronous Machines
Torque appears when two magnetic fields in the air gap are not aligned. One field is made by the DC field winding on the rotor ($\Phi_f$). The other is the resultant field in the air gap ($\Phi_R$), which is the sum of the rotor field and the armature reaction field $\Phi_{ar}$.

The torque is largest when the two fields are at right angles and zero when they point in the same direction, hence $\sin\delta$. The constant $K$ collects the geometry of the machine: rotor length, radius and pole number. In the next lecture you will see it as $3V_tE_f/(X_s\omega_s)$ in circuit terms.

$\delta$ is an electrical angle. In a machine with $p$ poles the mechanical angle between the field axes is $2\delta/p$.

**The figure** shows one instant. $\Phi_f$ points along the rotor pole. The stator currents add $\Phi_{ar}$, and the sum $\Phi_R$ is the field that the air gap really has. The whole picture turns with $\omega_s$, so $\delta$ stays constant in steady state. Here the rotor field is ahead of the resultant field, so the machine is a generator.

## 3. Torque vs Load Angle
The sign of $\delta$ tells who pulls whom.

- **Generator, $\delta > 0$:** the rotor field is ahead of the resultant field. The prime mover pushes the rotor forward and the rotor drags the air-gap field behind it.
- **Motor, $\delta < 0$:** the rotor field is behind and the air-gap field pulls the rotor.
- **$\delta = \pm\pi/2$:** the pull is at its maximum. If the load asks for more, the rotor slips out of step.
- **$\delta = 0$:** the fields are aligned and there is no torque.

The donkey follows a carrot that always stays a little ahead. When it reaches the carrot the angle is zero and nothing pulls any more. In all these cases the rotor turns at synchronous speed. Only the angle changes with load, not the speed.

**The figure** replaces the rotor by a magnet. The green arrow is the resultant field $\Phi_R$, and both turn anticlockwise. On the left the magnet is ahead, and the field holds it back: mechanical power goes in. On the right the magnet is behind and is pulled along: mechanical power comes out.

## 4. Torque vs Load Angle
The curve is $T = T_{max}\sin\delta$. The upper right half is generator operation with a typical point $g$. The lower left half is motor operation with the point $m$.

Only the rising part between $-90°$ and $+90°$ is stable. Take a generator at $g$ and let the prime mover push a little harder: $\delta$ grows, the electrical torque grows too, and a new balance is found. Beyond $90°$ a larger angle gives less torque, so the rotor accelerates further and loses synchronism.

The index RF in $\delta_{RF}$ says that the angle is measured between the resultant field (R) and the rotor field (F).

## 5. Simple Equivalent Circuit
One phase of the machine is a voltage source behind a reactance. $E_f$ is the voltage that the rotor field alone induces in the stator winding. You measure it at the terminals when no current flows.

When current flows, the stator produces its own rotating field. Its effect on the phase voltage is proportional to the current and $90°$ ahead of it, so it looks like a reactance. This armature reaction reactance plus the leakage reactance is the synchronous reactance $X_s$.

$$\vec{V} = \vec{E}_f - jX_s\vec{I}_A$$

All quantities are per phase. For a star connection divide the line voltage by $\sqrt{3}$ first.

## 6. Equivalent Circuit
The copper of the stator winding adds the series resistance $R_A$:

$$\vec{E}_f = \vec{V}_{ph} + (R_A + jX_s)\vec{I}_A$$

In large machines $R_A$ is only a few percent of $X_s$. The two drops are at right angles, so a resistance of 5 % of $X_s$ changes the size of the impedance by about 0.1 %. That is why we drop it in phasor diagrams and power formulas.

Do not drop it when you calculate copper losses, efficiency or heating. There $3I_A^2R_A$ is the whole answer.

## 7. Motoring and Generating Convention
The circuit is the same for both modes. Only the chosen positive direction of the current changes.

- **Generating:** the current flows out of the machine, so $\vec{E}_f = \vec{V} + (R_A + jX_s)\vec{I}_A$.
- **Motoring:** the current flows into the machine, so $\vec{E}_f = \vec{V} - (R_A + jX_s)\vec{I}_A$.

Choose the convention that gives a positive real power, then keep it to the end of the problem. Most sign errors in this course come from mixing the two. The words leading and lagging also depend on the convention: the same machine that delivers lagging current as a generator takes leading current when you describe it as a motor.

## 8. Most important definitions
Two angles share the same reference, the phase voltage $\vec{V}_t$.

- **Load angle $\delta$:** from $\vec{V}_t$ to $\vec{E}_f$. It is linked to active power and torque.
- **Power factor angle $\theta$:** between $\vec{V}_t$ and $\vec{I}_a$. It is linked to the split between active and reactive power.

They are different quantities. In a stand-alone generator the load impedance fixes $\theta$, and $\delta$ follows from the current and $X_s$. On a large grid the shaft power and the field current fix both.

**The figure** shows the same angles as time shifts for a lagging load. $e_f$ reaches its peak first, $v_t$ follows after $\delta$, and $i_a$ after another $\theta$. The curves are calculated for $V_t = 1$, $X_sI_a = 0.7$ and $\theta = 30°$. This gives $E_f = 1.48$ and $\delta = 24°$. At 50 Hz, $24°$ is a shift of 1.3 ms.

## 9. Load Angle and Power Factor
Draw the phasor diagram in this order:

1. $\tilde V$ on the horizontal axis as the reference.
2. $\tilde I$ at the power factor angle $\varphi$, below $\tilde V$ for a lagging load.
3. From the tip of $\tilde V$, the drop $j\tilde I X_s$, perpendicular to the current (the $j$ turns it $90°$ forward).
4. $\tilde E$ from the origin to the end of that drop. Its angle to $\tilde V$ is $\delta$.

The right-angle mark shows that the line of $j\tilde I X_s$ is perpendicular to the line of $\tilde I$. For a lagging current the drop points up and to the right, so $E$ must be larger than $V$.

## 10. Full Equivalent Circuit with Field Circuit
The machine has two separate electrical circuits. On the left the rotor field circuit carries DC. On the right is one phase of the stator. They are linked only through the flux: $I_F$ sets the flux, and flux times speed sets $E_f$.

**Click 1:** in steady state $I_F$ is constant, so the voltage across $L_F$ is zero and $I_F = V_F/R_F$. The variable resistor stands for the control of the field current. $L_F$ matters only in transients, where it makes the field respond slowly.

As long as the iron is not saturated, $E_f$ is proportional to $I_F$. This is the handle we use for voltage control.

## 11. Operation Modes: Standalone Generating
A stand-alone generator is the only source in its small system: a diesel set on a construction site, on a ship or at a hospital during a grid failure. The machine alone decides the voltage and the frequency, and the load alone decides the current and the power factor.

In a video of such a set starting up, look for the order of events. The engine reaches rated speed first, then the field is excited and the voltage builds up, and the breaker to the load closes last.

## 12. Standalone Generating
Consumers expect rated voltage and rated frequency, whatever the load does. The figure shows what happens in a small generator when a load is switched on and nobody controls anything. The grey curve is the voltage that the consumers expect.

- **Voltage:** the peak falls, first quickly and then more slowly. The current now causes a drop across the reactance of the machine, and the field current is still the old one.
- **Frequency:** the period grows from 20 ms to 23 ms. The load takes more power than the engine gives. The difference comes from the rotating masses, so the speed falls, and $f = n\,p/120$ falls with it.

Two outputs need two inputs: the field current for the voltage, and the fuel or steam valve for the frequency. The example is a small diesel set with little inertia and a load step of 60 % of the rated power.

## 13. Standalone Generation
This is a thought experiment that separates the two effects. Speed and field current stay fixed, so $|E_f|$ is fixed too. The load is a group of equal resistors. Every switch that is closed lowers the total resistance, so the current grows. It stays in phase with $V_t$.

The next slide answers the question. With a resistive load the drop $jX_sI_a$ is perpendicular to $V_t$. From the right triangle:

$$V_t = \sqrt{E_f^2 - (X_sI_a)^2}$$

The voltage falls, slowly at first and then faster.

## 14. Standalone Generation with Unity Power Factor
The pale phasors belong to the first load, the dark ones with a prime to a larger load. Because $I_f$ and the speed are constant, the tip of $E_A$ can only move on the dashed circle.

With unity power factor $jX_SI_A$ stands at right angles to $V_\phi$. A larger current makes this side of the triangle longer, so $\delta$ grows and $V_\phi$ becomes a little shorter.

An example with $E = 1$ and $X_s = 0.7$ per unit: at $I = 0.5$ the voltage is $0.94$, at $I = 1$ it is $0.71$. The drop is small as long as $X_sI$ is small compared with $E$.

## 15. Standalone Generation with Lagging Power Factor
With a lagging current the drop $jX_SI_A$ leans forward. Part of it lies along $V_\phi$ and is subtracted directly from the length of $E_A$. The voltage falls much faster than with a resistive load.

$$V_t = \sqrt{E_f^2 - (X_sI\cos\theta)^2} - X_sI\sin\theta$$

With $E = 1$, $X_s = 0.7$, $I = 0.5$ and power factor 0.8 this gives $V_t = 0.96 - 0.21 = 0.75$, compared with 0.94 at unity power factor.

There is a physical reason. A lagging current produces an armature field that opposes the rotor field. The machine is demagnetized, and more field current is needed to hold the voltage.

## 16. Leading Power Factor
With a leading current the drop $jX_SI_A$ leans backwards. It ends on the same circle, so $V_\phi$ has to become longer: the terminal voltage rises with load.

With $E = 1$, $X_s = 0.7$, $I = 0.5$ and power factor 0.8 leading, $V_t = 0.96 + 0.21 = 1.17$ per unit.

A leading (capacitive) current produces an armature field that helps the rotor field. The effect is dangerous when a generator feeds a long unloaded cable: the cable capacitance can raise the voltage above the rating even with little field current. At large currents the term under the root wins and the voltage falls again.

## 17. Terminal Voltage under Load, live
The load current moves by itself. Touch a slider to take over, press Play to let it run again.

- **Field current constant:** the tip of $E_f$ stays on its circle and the red point follows the voltage curve on the right. Change the sign of $\theta$ and compare lagging, unity and leading loads.
- **AVR holds $V_t$:** now $V_t$ keeps its length and $E_f$ moves. The curve on the right shows the excitation that is needed. A lagging load of 1 pu needs a much larger field current, a moderate leading load needs less than no load.

The reactance is 0.7 pu and the resistance is neglected.

## 18. Terminal Voltage under Load: derivation
The live figure and the three phasor diagrams follow one formula. It comes from the triangle of $\vec{E}_f = \vec{V}_t + jX_s\vec{I}_a$.

**Click 1:** the drop is perpendicular to the current, so it makes the angle $\theta$ with the vertical. Its part along $V_t$ is $X_sI_a\sin\theta$, and its part across $V_t$ is $X_sI_a\cos\theta$. The first belongs to the reactive current, the second to the active current.

**Clicks 2 and 3:** Pythagoras gives $E_f$. Solve for $V_t$ and take the positive root.

**What the formula says:** the active current acts only under the root, as a square, so it hardly changes the voltage. The reactive current is subtracted directly. For a leading current $\sin\theta$ is negative and the voltage rises.

**Check of the limits:** without current $V_t = E_f$. For a short circuit $V_t = 0$ and $X_sI_a = E_f$.

**Numbers** in per unit: the root is $\sqrt{1 - 0.28^2} = 0.96$, and the reactive part is $0.35\cdot 0.6 = 0.21$. So $0.96 \mp 0.21$ gives 0.75 and 1.17. At unity power factor $\sqrt{1 - 0.35^2} = 0.94$. $X_sI_a = 0.35$ means $X_s = 0.7$ and half of the rated current.

## 19. Voltage Regulation
Voltage regulation tells how much the terminal voltage would change between full load and no load if nobody touched the field current or the speed. At no load the terminal voltage equals $E_f$, so

$$V_{reg} = \frac{E_f - V_t}{V_t}$$

It is positive for resistive and lagging loads and can be negative for leading loads. For the exercise at the end of this lecture it is $(532 - 480)/480 = 10.9\%$.

A small value is convenient, but it needs a small $X_s$, which means a larger air gap, more field copper and higher short-circuit currents. Designers accept a poor regulation and let a controller correct it.

**The figure** is calculated for that generator, with its resistance. For each power factor the field current is first set so that full load has 480 V. Then the field current is held and the load is removed. The voltage ends at 532 V (+10.9 %) for the lagging load, 495 V (+3.2 %) for unity power factor and 451 V (−6.0 %) for the leading load. The open circuit value is read directly as $E_f$, because no current flows.

## 20. In a standalone power system, we want to keep the frequency and voltage constant.
The voltage equation is $\vec{V}_t = \vec{E}_f - jX_s\vec{I}_a$. The load decides $\vec{I}_a$ and the construction fixes $X_s$. The only quantity left to adjust is $E_f$, and it depends on speed and field current. The speed is reserved for the frequency, so the field current controls the voltage.

More lagging load needs more field current. The field circuit takes only a small share of the rated power, so a small controller can steer a large machine.

**Click 3** shows what the regulator has to do. At each load $E_f = |\vec{V}_t + (R_a + jX_s)\vec{I}_a|$ is calculated for a constant 480 V, and the field current is read from the open-circuit curve of the exercise. All curves start at 4.4 A. A lagging load needs the most, a leading load less than no load. Read the full-load values after you have solved parts c and f of the exercise. The upper curve becomes steeper, because the iron saturates.

## 21. AVR?
An automatic voltage regulator (AVR) closes the loop. It measures the terminal voltage, compares it with the setpoint and changes the field current until the error disappears.

The photo shows a unit for a small generator: a power stage on a heat sink with its electronics. In small brushless generators the AVR feeds the field of a small exciter machine on the same shaft. The exciter output is rectified on the rotor and supplies the main field, so no slip rings are needed.

The response time is set by the inductance of the field winding. A sudden load step therefore causes a short voltage dip before the regulator can recover it.

## 22. AVR: Response to a Load Step
Here the theory of the steady state is not enough. $X_s$ describes the machine after everything has settled. In the first moment the field winding keeps its flux constant, because its current cannot jump without inducing a voltage. The machine then behaves like a constant voltage $E'$ behind a much smaller reactance, the transient reactance $X'_d$.

**Click 1:** the load is a reactance of 2 pu, so it takes half of the rated current. The voltage jumps to $2/(0.25 + 2) = 0.89$ pu. No regulator can change this value. Only a machine with a smaller $X'_d$ can.

**Click 2:** with a constant field current the flux decays, and the voltage settles at $2/(2 + 2) = 0.5$ pu, the value given by $X_s$. The AVR sees the error and raises the field voltage to more than twice the no-load value. The voltage is back above 97 % after about 0.8 s.

**Model:** speed constant, no saturation, no damper windings, resistances neglected. $X_d = 2$ pu, $X'_d = 0.25$ pu, open-circuit time constant of the field 3 s, exciter 0.1 s, field voltage limited to 5 pu, PI regulator. For a round rotor $X_d = X_s$.

## 23. What does this device do?
The brass part with the two balls, driven by the engine, is a centrifugal governor. It measures the speed and adjusts the fuel or steam supply. The next slide explains the mechanism.

It is a sensor, a controller and an actuator in one mechanical part, without any electronics.

## 24. Speed Governor
The spindle turns with the engine. The balls swing outwards until the centrifugal force balances their weight. If the engine speeds up, the balls move further out and pull the sleeve up. The lever turns about its pivot, pushes the rod down and closes the throttle valve. Less steam enters and the engine slows down. If the speed drops, everything moves the other way.

This is negative feedback. It is a proportional controller: the valve opening depends on the speed error, so a heavier load settles at a slightly lower speed. This remaining difference is called droop, and it lets several generators share a load.

## 25. Speed Governor, live
The load changes in steps. The page opens a few seconds after a load increase. Watch the order of events: the frequency falls, the balls drop, the valve opens, the mechanical power rises until it equals the load. After a load decrease everything runs the other way.

- The new steady frequency is a little below 50 Hz. That is the droop of a proportional governor.
- The mechanical power overshoots before it settles, because the rotor inertia and the delay of the engine form a second-order system.
- Switch the governor to **valve fixed** and change the load. Power and load no longer match, and the speed collapses or runs away.

The droop is exaggerated here to make it visible. Real governors work with a few percent.

## 26. Watt's Steam Engine
James Watt used the flyball governor to keep his steam engines at a steady speed. Look for the spinning balls and follow the linkage from the sleeve to the steam valve.

Modern power plants use the same loop with electronic parts: a speed sensor, a digital controller and a hydraulic valve actuator. The principle has not changed.

## 27. Speed control ensures constant frequency
The frequency is tied rigidly to the speed:

$$f = \frac{p\,n}{120}$$

A four-pole machine has to turn at 1500 rpm for 50 Hz, and a two-pole machine at 3000 rpm. The rotor equation shows what the governor does:

$$J\frac{d\omega}{dt} = T_{mech} - T_{elec}$$

Any difference between the two torques changes the speed. When the electrical load rises, the first joules come from the kinetic energy of the rotor, so the speed falls. The governor raises $T_{mech}$ until the balance is restored. Active power and frequency belong together, in the same way as reactive power and voltage.

**The figure** is a simulation of a load step from 50 % to 80 % of rated power.

- **Valve fixed (red):** nothing balances the load, and the frequency falls by 3.75 Hz per second.
- **Governor with droop (blue):** the valve opens in proportion to the speed error. The frequency dips to 48.9 Hz, because the valve and the turbine need time, and settles at 49.4 Hz. The remaining error is the droop, $R\,\Delta P$ in per unit.
- **Set point corrected (green):** a second, slow loop raises the set point until the error is zero.

The model uses the inertia constant $H = 2$ s (kinetic energy at rated speed divided by rated power), one time constant of 0.4 s for valve and turbine, and a load that does not depend on the frequency. The initial slope is $\Delta P f/(2H) = 0.3\cdot 50/4$.

## 28. Full Control Scheme of a Diesel Generator
Follow the two loops separately.

- **Left, speed loop:** the speed setpoint (514 rpm) is compared with $\omega(t)$. The governor drives an electro-hydraulic actuator and the injection pump, which set the fuel and so the torque of the diesel engine.
- **Right, voltage loop:** the voltage setpoint (13.8 kV) is compared with the measured voltage. The AVR drives the excitation system and so the field current.

The coloured blocks are additions that damp oscillations of the rotor. The power system stabilizer (PSS) adds a signal from the speed to the voltage loop, and the damping controller acts on the fuel side from the measured power.

514 rpm belongs to a 60 Hz machine with 14 poles: $120\cdot 60/14 = 514.3$.

## 29. Exercise (Chapman Ex. 4.2)
The exercise uses everything from this lecture: speed and poles, the open-circuit characteristic, the phasor equation, losses and efficiency. The data and questions follow on the next slides. Work through them with a calculator before you read the solution.

## 30. Exercise (Chapman Ex. 4.2)
The curve is the open-circuit characteristic (OCC): terminal voltage without load against field current, at rated speed. It is straight at first and bends when the iron saturates.

Two remarks for the solution:

- The machine is delta connected. The phase voltage equals the line voltage, 480 V, and the phase current is the line current divided by $\sqrt{3}$.
- At no load $V_t = E_f$, so the same curve gives the field current for any internal voltage $E_A$. In a delta machine the terminal voltage on the axis is directly the phase voltage. In a star machine you would multiply $E_A$ by $\sqrt{3}$ before reading the curve.

## 31. Exercise (Chapman Ex. 4.2)
**a)** $n = 120f/p = 120\cdot 60/4 = 1800$ rpm.

**Click 1, b)** At no load $E_A = 480$ V. The curve gives $I_F \approx 4.4$ A.

**Click 2, c)** The phase current is $1200/\sqrt{3} = 692.8$ A at $-36.87°$.

$$\vec{E}_A = 480 + (0.015 + j0.1)\cdot 692.8\angle{-36.87°} = 529.9 + j49.2 = 532\angle 5.3°\ \text{V}$$

The curve gives $I_F \approx 5.6$ A for 532 V. Reading errors of $\pm 0.1$ A are normal.

The voltage must rise by 11 %, but the field current rises by about 26 %, because the iron is already saturated. In the figure the drops are drawn larger than to scale, so that you can see them.

## 32. Exercise (Chapman Ex. 4.2)
**d)** Follow the flow from right to left.

- Output: $P_{out} = \sqrt{3}\cdot 480\cdot 1200\cdot 0.8 = 798$ kW
- Copper loss: $3\cdot 692.8^2\cdot 0.015 = 21.6$ kW
- Core loss 30 kW, friction and windage 40 kW, stray loss not given (taken as zero)
- Input from the prime mover: $P_{in} = 798.1 + 21.6 + 30 + 40 = 889.7$ kW
- Efficiency: $798.1/889.7 = 89.7\%$
- Torque: $\omega_m = 2\pi\cdot 1800/60 = 188.5$ rad/s, so $\tau_{app} = 889.7\text{ kW}/188.5 = 4720$ Nm

Remember that the copper loss uses the phase current. With 1200 A you would get three times too much.

## 33. Exercise (Chapman Ex. 4.2)
**e)** The current disappears, so the drop disappears too. The field current is still 5.6 A, and the terminal voltage jumps to $E_A = 532$ V. The AVR then has to reduce the field. The prime mover also speeds up until the governor acts, which raises the voltage a little more.

**Click 1, f)** With $+36.87°$: $\vec{E}_A = 446.7 + j61.7 = 451\angle 7.9°$ V, so $I_F \approx 3.9$ A. This is less than at no load.

**Click 2:** the lagging load needs the larger field current (5.6 A against 3.9 A). Stator copper losses are equal because the current is equal, but the rotor copper loss grows with $I_F^2$: $(5.6/3.9)^2 \approx 2$. The lagging load heats the machine more, and the rotor is the part that suffers.
