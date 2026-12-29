## 2. Full Equivalent Circuit with Field Circuit
The left circuit is the DC field winding on the rotor, the right one is a stator phase. $I_F$ controls the size of $E_f$, and the shaft power controls the angle of $E_f$ with respect to $V$.

$$\vec{E}_f = \vec{V} + (R_A + jX_s)\vec{I}_A$$

This lecture first repeats the stand-alone generator, then connects the machine to other generators and finally to a very large grid. The circuit stays the same in all cases. What changes is which quantities are fixed from outside.

## 3. Lagging Power Factor (no field control)
Pale phasors show the light load, dark ones with a prime the heavier load. The tip of $E_A$ moves on a circle because $I_f$ and the speed are constant.

The lagging current makes $jX_SI_A$ lean forward, so a large part of it is subtracted directly from $E_A$. The terminal voltage falls strongly. The physical reason is that a lagging armature current weakens the rotor field. Most loads on a real network are lagging, so this is the normal case for a generator.

## 4. Unity Power Factor (no field control)
The current is in phase with the voltage, and $jX_SI_A$ is perpendicular to both. The triangle has a right angle:

$$V_\phi = \sqrt{E_A^2 - (X_SI_A)^2}$$

For small loads the voltage hardly changes, because the drop is squared and subtracted. The load angle $\delta$, however, grows almost in proportion to the current. The largest effect of active power is on the angle and not on the voltage.

## 5. Leading Power Factor (no field control)
The leading current makes $jX_SI_A$ lean backwards. To end on the same circle, $V_\phi$ has to grow. A capacitive current strengthens the air-gap field.

Compare the three cases: lagging lowers the voltage, unity lowers it slightly, leading raises it. The generator therefore needs a field current that depends on both size and power factor of the load. This is the job of the voltage regulator.

## 6. Standalone Operation of a Synchronous Generator
The live figure shows a steam turbine and a generator, cut open, with ten lamps as the load. After 2 s the load jumps from 30 % to the value of the slider. The grey curves show the whole answer, and the coloured part is what has already passed.

- **Speed loop (orange):** a pick-up on the shaft measures the speed, and the governor moves the steam valve. After the step the load takes more power than the turbine gives, so the rotor slows down. The valve opens, and the frequency returns to 50 Hz.
- **Voltage loop (blue):** the AVR measures the voltage of the line and feeds the field winding over two slip rings. $V_t$ dips after the step. The AVR raises the field voltage $V_f$, here to 134 % of the start value.
- **No governor:** the valve stays, and the speed falls in a straight line. At 47 Hz the protection opens the breaker, and the lamps go out.
- **No AVR:** the voltage falls to about 75 %, and the lamps become dim. The frequency still returns to 50 Hz.

The loops are independent to a good approximation, because active power mainly affects $\delta$ and reactive power mainly affects the voltage. The coupling is not zero. Without AVR the lamps take less power at the lower voltage, so the valve has to open less.

The governor in this model also corrects the remaining speed error, so no droop is left.

## 7. Parallel Operation Synchronous Generators
Several generators feed the same three lines. The same phases are connected together: a to a, b to b, c to c. Reasons to do this:

- The total load can be larger than one machine.
- One machine can stop for a failure or maintenance while the others carry on.
- Machines can be switched off at low load, so the running ones work near their best efficiency.

Once they are connected, all generators have the same terminal voltage and exactly the same electrical frequency.

## 8. Parallel Operation Synchronous Generators
A hydroelectric power plant has several identical units in a row, each with its own turbine below and its generator on top. All feed the same busbars. The operator decides how many units run according to the water available and the demand.

Hydro generators turn slowly, so they need many poles to reach 50 or 60 Hz. That is why they have a large diameter and salient poles. A machine with 40 poles turns at $120\cdot 50/40 = 150$ rpm.

## 9. Conditions for Closing the Switch?
Generator 1 already supplies the load. Generator 2 is running but not connected. Before the switch $S_1$ closes, there must be no voltage across any of its three contacts:

$$v_{a'}(t) - v_a(t) = 0 \text{ at every instant, and the same for } b \text{ and } c$$

If a voltage remains, closing connects two sources through nothing more than their small internal impedances. The result is a large current surge and a torque shock on the shaft that can break couplings. The next slide turns this condition into four simple checks.

## 10. Conditions for Closing the Switch?
Two sine waves are equal at all times only if amplitude, frequency and phase are equal. In a three-phase system the order of the phases must also match.

- **Voltage:** adjust with the field current.
- **Frequency:** adjust with the prime mover. The incoming machine is usually set slightly fast, so that it delivers power right after closing.
- **Phase angle:** wait until the slow drift brings the voltages together.
- **Phase sequence:** checked once at installation. A wrong sequence cannot be cured by waiting. Swap two wires.

**Click 5:** put a lamp across each contact. It lights whenever there is a voltage difference.

**The figure** breaks one condition at a time. The red area is the voltage across the open contact.

- 30 % less voltage leaves a constant small difference.
- 45 Hz against 50 Hz: the difference grows from zero to twice the voltage and falls again, five times per second. In practice the frequencies differ by 0.1 Hz or less, so the beat takes ten seconds or more.
- A phase error of $30°$ leaves a constant voltage of $2\sin 15° = 0.52$ times the amplitude.
- With the wrong sequence phase $a$ can be matched, but phases $b$ and $c$ then have $\sqrt{3}$ times the phase voltage across the contact.

## 11. Synchronizing Lamps
Each lamp sees the difference between the two voltages of its phase. If the frequencies differ slightly, the difference voltage swells and fades with $\Delta f$, and all three lamps become bright and dark together. Close the switch in the middle of the dark period.

If the lamps brighten one after the other, the phase sequence is wrong.

The lamp stays dark over a certain range of small voltages, so the moment is only approximate. Industry uses a synchroscope: its pointer shows the phase angle, and its direction of rotation shows whether the incoming machine is fast or slow. Modern plants use an automatic synchronizing relay, with a check relay that blocks a wrong closing.

## 12. Synchronizing Lamps, live
Generator 1 (dark phasors) is the reference. Generator 2 (pale) drifts relative to it by the frequency difference. The dashed lines are the lamp voltages.

Try this:

- Set the difference to 0.05 Hz. The lamps blink slowly and there is plenty of time to close.
- Set it to 0 Hz. The pointer stops, but the phase angle may be wrong for ever. A small difference is useful.
- Change the voltage ratio. The lamps no longer go fully dark.
- Choose the reversed sequence. The lamps light in turn, and at no moment are all three voltages zero.

The panel turns green when all four conditions are met. The limits used here are 5 % voltage, 0.2 Hz and about 10°.

## 13. Closing with a Phase Error
Two voltages of equal size with the angle $\alpha$ between them leave the difference $\Delta V$. It is the short side of an isosceles triangle, so $\Delta V = 2V_t\sin(\alpha/2)$.

**Click 1:** at the instant of closing, the machine does not present $X_s$. The flux in the rotor cannot change at once, and only the small subtransient reactance $X''$ limits the current. Add the reactance of the transformer and the grid.

**Click 2:** typical values are $X'' = 0.15$ to $0.25$ pu. The figure uses 0.25 pu in total. The value is the first rms current without the DC component, which can make the first peak almost twice as high. For comparison, a short circuit at the terminals of a machine with the same total reactance gives 4 pu. Closing at $180°$ is twice as bad.

An angle error also means a torque pulse on the shaft, because the grid pulls the rotor into place. For this reason a synchronizing relay blocks the breaker outside about $\pm 10°$.

## 14. Grid Synchronization
The same procedure takes place in a real hydro power station when a unit is brought to the grid. The operators open the water gates until the turbine is near rated speed, excite the field, match voltage and frequency, and watch the synchroscope. The breaker closes when the pointer reaches the twelve o'clock position.

After closing, the needle stands still. The grid now holds the machine in step, and opening the gate further no longer raises the speed. It raises the power.

## 15. Grid Synchronization
Watch for two things in a synchronization: the pointer or the lamps before closing, and the behaviour just after it. If the angle was good, almost nothing happens. If it was poor, you hear a thump: the rotor is pulled into position by a large torque and swings around the new angle before it settles.

Closing at $180°$ is the worst case for the current. The full double voltage then acts on the internal impedances of the machine and the grid.

## 16. Synchronous Generator Connected to Infinite Bus
A long bus is a joke about the word. In power engineering a bus is a common conductor to which many sources and loads are connected. An infinite bus is a grid so strong that one machine cannot change its voltage or its frequency. The next slide gives the definition.

## 17. Infinite Bus
The interconnected grid of a continent contains thousands of generators. A single machine is a drop in the sea. Whatever power it delivers, voltage and frequency at the bus stay the same.

In circuit terms the infinite bus is an ideal voltage source $V_\infty\angle 0°$ with zero impedance and infinite inertia. The transformer and the lines between the machine and the bus can be added to $X_s$ as series reactances.

With $V$ and $f$ fixed, the roles of the controls change. The valve no longer sets the speed but the active power. The field current no longer sets the voltage but the reactive power.

## 18. Synchronous Generator Connected to Infinite Bus
The left part is the rotor with its adjustable field circuit, driven at the speed $n_s$. The middle part is the star-connected stator. The switch $S$ is the synchronizing switch, and on its right are the mains.

Before closing, $V_{machine}$ has to equal $V_{bus}$ in size, frequency, phase and sequence. After closing, the two voltages are the same thing: the terminal voltage of the machine is held by the grid. The rotor is locked to the synchronous speed $n_s = 120f/p$, and only its angle can still change.

## 19. Synchronous Generator Connected to Infinite Bus
The two characteristics are horizontal lines. On the left the frequency stays constant for every active power, supplied or consumed. On the right the voltage stays constant for every reactive power.

Compare this with a single generator with a governor. Its frequency line falls with load (droop), and its voltage line falls if there is no regulator. An infinite bus is the limit of many such machines in parallel: their slopes combine to an almost flat line.

## 20. Parallel Operation: Load Sharing
Two generators feed one load and there is no infinite bus. Who supplies how much? The electrical frequency is the same for both, and each governor turns a frequency into a power. That fixes the answer.

The figure draws $P_1$ to the left and $P_2$ to the right. A horizontal line is a common frequency, and its length is the total load.

**Click 1:** both lines start from the same no-load frequency $f_0 = 51$ Hz. Then $s_1P_1 = s_2P_2$. The machine with the flatter line takes the larger part.

**Click 2:** solve each line for the power, $P_i = (f_0 - f)/s_i$, and add the two to $P_{load}$.

**Click 3:** 4 % droop means that the frequency falls by 4 % of 50 Hz, which is 2 Hz, from no load to rated power. So $s_1 = 2/500$ and $s_2 = 2/250$ Hz/MW. With the same percentage of droop, machines share the load in proportion to their ratings. When the load doubles from 300 to 600 MW, the frequency falls from 50.2 to 49.4 Hz.

With droop zero in both machines the lines are horizontal and the shares are undefined. The two governors would push the load back and forth. An infinite bus is the limit of very many machines: $1/s$ adds up and the common line becomes flat.

The reactive power is shared in the same way with a droop between voltage and $Q$.

## 21. One Governor on the Infinite Bus
This is the same droop line, now against a frequency that the machine cannot change. The operating point is where the line crosses 50 Hz.

After synchronizing, the set point is 50 Hz and the machine floats: it is connected but delivers nothing. The operator raises the set point. The machine does not turn faster. The line moves up and the crossing moves to the right, so the machine delivers more power and $\delta$ grows.

**What happens if the grid frequency falls** by 0.1 Hz? Every machine with a 4 % droop delivers 5 % more of its rated power, automatically and within seconds. This is called primary frequency control, and it is the reason why all governors in a grid have a droop.

If the breaker opens at full load, the crossing with 50 Hz is lost, and the speed rises to the no-load value of the line, 52 Hz.

## 22. Synchronous Generator Connected to Infinite Bus
The voltage equation is the same as before, but now $\vec{V}_t$ is given by the grid.

- **Plus sign:** generator, current counted out of the machine.
- **Minus sign:** motor, current counted into the machine.

The unknowns have changed. In stand-alone operation the load impedance was given and we looked for $V_t$. Here $V_t$ is known, the operator chooses the shaft power and the field current, and the current $\vec{I}_a$ adjusts itself in size and angle.

**The figure** draws both signs with the same terminal voltage and the same lagging current. The resistive drop is parallel to the current, and the reactive drop is $90°$ ahead of it. For the generator they are added and $E_f$ ends ahead of $V_t$. For the motor they are subtracted and $E_f$ ends behind $V_t$. With $V_t = 1$, $X_sI_a = 0.5$, $R_aI_a = 0.08$ and $\theta = 25°$ the results are $1.35\angle 18°$ and $0.83\angle{-30°}$.

## 23. Synchronous Generator Connected to Infinite Bus
With $R_a = 0$ the machine is a pure reactance between two voltages, and $\vec{V}_t$ is a fixed arrow on the horizontal axis. Draw $\vec{E}_f$, connect the tips, and you have $jX_s\vec{I}_a$. Turn this line $90°$ clockwise and divide it by $X_s$ to get the current.

Two experiments follow: keep the field current constant and vary the shaft power, or keep the power constant and vary the field current.

**The figure** is all that remains: two voltage sources of the same frequency and one reactance. $V_t$ is fixed. The field current sets the length of $\vec{E}_f$, and the shaft sets its angle.

## 24. Constant Excitation, Variable Load (Circle Diagram)
$I_f$ is constant, so $|E_f|$ is constant and the tip of $\vec{E}_f$ moves on a circle around the origin. Opening the steam valve moves it to a larger $\delta$.

The current also moves on a circle. Split the last equation:

$$\vec{I}_a = \frac{\vec{E}_f}{jX_s} - \frac{\vec{V}_t}{jX_s}$$

The second term is constant and gives the centre. The first has the constant length $E_f/X_s$ and gives the radius.

The power factor changes along the way. With $E_f > V_t$ the generator supplies reactive power at light load. As $\delta$ grows, $E_f\cos\delta$ becomes smaller than $V_t$ at some point, and the machine starts to absorb reactive power.

**The figure** is calculated for $V_t = X_s = 1$, $E_f = 1.3$ and $\delta = 18°$, $40°$ and $68°$. The dashed blue circle has its centre at the origin, the dashed red one at the constant term $-\vec{V}_t/jX_s$, which points straight up. At $\delta = 40°$ the tip of $E_f$ is almost exactly above $V_t$, so the current is in phase with $V_t$. Below this angle the generator current lags, above it the current leads.

## 25. Constant Power, Changing Excitation
The steam valve is not touched, so $P$ is constant. $V_t$ is constant too. The equation $P = 3V_tI_a\cos\theta$ then fixes the active part of the current, $I_a\cos\theta$.

**Click 5:** the vertical height of the tip of $E_f$ is $E_f\sin\delta$. The same height is the vertical part of $jX_sI_a$, which is $X_sI_a\cos\theta$. So the tip of $\vec{E}_f$ moves on a horizontal line and the tip of $\vec{I}_a$ on a vertical line.

More field current gives a longer $E_f$, a smaller $\delta$ and a more lagging current for a generator. The field current moves reactive power only. A common mistake is to expect more active power from more excitation.

**The figure** shows three field currents for the same power. $E_{f1}$ is under-excited and its current leads, $E_{f2}$ stands above the tip of $V_t$ at unity power factor, and $E_{f3}$ is over-excited and its current lags. The orange height is the same in all three cases. It is the power, up to the factor $3V_t/X_s$.

## 26. Infinite Bus Operation, live
$V_t$ and $X_s$ are 1 per unit. The current arrow points out of the machine, so for a motor it turns to the left.

- **Vary the shaft power:** the tip of $E_f$ runs on its circle. The point on the right moves along $P = (E_fV_t/X_s)\sin\delta$. Negative power is motor operation.
- **Vary the field current:** $E_f$ slides on the horizontal line of constant power, and the current on the vertical line. The whole sine curve on the right becomes higher or lower, while the operating point stays at the same height.

Set $P = 1$ and lower the excitation. At $E_f = 1$ the angle reaches $90°$, and below this value the machine loses synchronism.

## 27. Power of a Synchronous Machine
We look for the power in terms of the two voltages and the angle between them. The geometry gives

$$I_a\cos\theta = \frac{E_f\sin\delta}{X_s}$$

Insert this into $P = 3V_tI_a\cos\theta$. The current and the power factor angle disappear together. The factor 3 counts the phases, so $V_t$ and $E_f$ are phase values.

**The figure** shows the common height. Seen from the origin it is the side opposite to $\delta$ in the triangle with $E_f$. Seen from the tip of $V_t$ it is the side next to $\theta$ in the shaded triangle with $X_sI_a$, because $X_sI_a$ is perpendicular to the current and so makes the angle $\theta$ with the vertical.

## 28. Power of a Synchronous Machine
The result of the substitution:

$$P = \frac{3V_tE_f\sin\delta}{X_s}$$

The figure shows the step. The vertical side of the orange triangle can be written in two ways, $E_f\sin\delta$ and $X_sI_a\cos\theta$. So $I_a\cos\theta = E_f\sin\delta/X_s$, and this replaces the current in $P = 3V_tI_a\cos\theta$.

- Because $R_a$ is neglected, the same power leaves the terminals and crosses the air gap.
- If you use line-to-line values for both voltages, the factor 3 disappears: $P = V_{LL}E_{LL}\sin\delta/X_s$.
- For small angles $\sin\delta \approx \delta$ and the power is proportional to the angle, like a torsion spring between the rotor and the grid.

## 29. Power of a Synchronous Machine
The torque follows from the power and the speed. All losses are neglected here, so the electrical power equals the mechanical power $T\omega_s$.

**The figure** shows turbine and generator on one shaft. The turbine drives the shaft (orange arrow). The generator pulls against it with an equal torque (purple arrow). The two torques cancel, so the speed stays constant, and the power $T\omega_s$ leaves the generator as electrical power $P$.

$\omega_s$ is the mechanical synchronous speed in rad/s, $\omega_s = 2\pi f/(p/2)$. For a 50 Hz machine with four poles it is 157 rad/s, not 314. Using the electrical angular frequency by mistake makes the torque too small by the factor $p/2$.

## 30. Torque of a Synchronous Machine
Divide the power by the constant synchronous speed:

$$T = \frac{3V_tE_f\sin\delta}{X_s\,\omega_s}$$

The speed is fixed by the grid, so power and torque have the same shape. The torque depends on the angle and not on the speed. This is a basic difference to the induction motor, where the torque needs a speed difference.

**Example, in the figure:** the phase voltage is $11/\sqrt{3} = 6.35$ kV. With both voltages in kV and the reactance in ohms the power comes out in MW. The synchronous speed of a four-pole machine is $2\pi\cdot 50/2 = 157$ rad/s, or 1500 rpm. The turbine gives 364 kNm, the generator brakes with 364 kNm, and 57 MW go to the grid. The machine uses half of its largest torque, 728 kNm, because $\sin 30° = 0.5$.

## 31. Torque of a Synchronous Machine
In the first weeks we wrote $T = K\Phi_f\Phi_R\sin\delta$ from the picture of two magnets. Now the same law appears from the circuit. Compare the terms: $E_f$ is proportional to the field flux $\Phi_f$, $V_t$ is proportional to the resultant flux $\Phi_R$, and

$$T_{max} = \frac{3V_tE_f}{X_s\omega_s}$$

This is the pull-out torque. You can raise it with more field current or with a smaller synchronous reactance. A dip of the grid voltage lowers it in proportion.

**The figure** shows the torque in per unit for $V_t = X_s = 1$ and three excitations. For the same load torque of 0.7 the angle falls from $44°$ at $E_f = 1$ to $28°$ at 1.5 and $20°$ at 2. More field current makes the machine stiffer and leaves a larger distance to the maximum. In the grey region a larger angle gives less torque, so the machine cannot stay there.

## 32. Torque of a Synchronous Machine
Point $g$ is a generator with positive $\delta$, point $m$ a motor with negative $\delta$. $T_{max}$ is the height of the sine curve and is reached at $\pm 90°$.

Machines run far below this limit, typically at an angle of 20 to 30 degrees at rated load. The remaining distance is the reserve for sudden load changes and voltage dips. At $\delta = 30°$ the machine uses half of its pull-out torque, because $\sin 30° = 0.5$.

## 33. Generalized Power Transfer in AC Systems
The formula does not need a machine. It holds for any two AC voltages of the same frequency joined by a reactance $X$:

$$P = \frac{3V_1V_2}{X}\sin\delta$$

Here the reactance is the sum of the transformers and the line. System 1 sends power to system 2 when its voltage leads. Two consequences for transmission: a higher voltage raises the possible power with the square, and a long line with a large $X$ has a low limit. That limit comes from stability and not from the heating of the conductors.

## 34. Generalized Power Transfer in AC Systems
A high-voltage line is mostly inductive. For a line with 400 kV at both ends and a total reactance of 100 Ω, the largest power is $400^2/100 = 1600$ MW. With a safe angle of $30°$ it is 800 MW.

Engineers increase the capacity by adding parallel lines, by raising the voltage, or by placing series capacitors that cancel a part of $X$.

## 35. Generalized Power Transfer in AC Systems
A transmitter makes an alternating current in one antenna. The wave travels to the second antenna and induces a voltage there. Power goes from the source that leads to the receiver that lags.

Read this as an analogy. The formula with $\sin\delta/X$ holds for two sources linked by a reactance, for example two resonant coils that transfer power at a short distance. Far from an antenna the energy is radiated, and the received power follows other laws.

## 36. Generalized Power Transfer in AC Systems
The Pelamis wave energy converter is a chain of floating cylinders. The waves bend the joints, and hydraulic cylinders in the joints take energy from this motion.

The same phase idea applies to mechanical oscillations. Power is force times velocity, and its average depends on the phase angle between them. The controller sets the force of the hydraulics with the right phase to the wave, to extract as much power as possible. With a $90°$ shift the average is zero, like reactive power.

## 37. Power Flow
In a DC system the voltage level decides: current flows from the higher to the lower potential.

In an AC system with reactances the angle decides. Active power flows from the leading to the lagging voltage, even when the leading voltage has the smaller magnitude. The magnitudes decide mainly over the reactive power, which flows from the higher to the lower voltage.

Example with $V_t = 1$, $E_f = 0.8$, $X_s = 1$ and $\delta = 30°$: $P = 0.4$ per unit flows out of the machine although $E_f$ is smaller, and $Q = 0.8\cos 30° - 1 = -0.31$ flows into it.

**The figure** puts the two cases side by side. In the DC circuit the current needs a difference of voltages, and a part of the power is lost in $R$. The formula gives the power that arrives at source 2. In the AC circuit the reactance takes no active power, so the same $P$ leaves source 1 and arrives at source 2. It needs an angle. With $V_1 = V_2$ the DC power is zero, but the AC power is not.
