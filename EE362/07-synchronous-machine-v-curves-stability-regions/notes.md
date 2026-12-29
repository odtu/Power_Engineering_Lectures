## 2. Synchronous Machines Power
Both formulas give the same active power per three phases. The first uses quantities that you can measure at the terminals. The second uses the internal voltage $E_f$ and the load angle.

They are linked by the geometry of the phasor diagram, $E_f\sin\delta = X_sI_a\cos\theta$. All voltages are phase values. With line-to-line values in the second formula, leave out the factor 3.

## 3. What about Q (Reactive power)?
The reactive power uses the other projection of the phasor triangle. Along the direction of $V_t$:

$$E_f\cos\delta = V_t + X_sI_a\sin\theta$$

Solve for $I_a\sin\theta$ and insert it into $Q = 3V_tI_a\sin\theta$. The sign follows from the bracket $E_f\cos\delta - V_t$:

- positive: the machine is over-excited and supplies $Q$
- negative: the machine is under-excited and absorbs $Q$
- zero: unity power factor

Note that $E_f > V_t$ is not enough for a positive $Q$. The projection $E_f\cos\delta$ has to be larger than $V_t$.

## 4. What about Q (Reactive power)?
Take $\vec{V}_t = V_t$ as the reference and $\vec{E}_f = E_f(\cos\delta + j\sin\delta)$. The current out of the generator is

$$\vec{I}_a = \frac{\vec{E}_f - \vec{V}_t}{jX_s} = \frac{E_f\sin\delta}{X_s} - j\,\frac{E_f\cos\delta - V_t}{X_s}$$

The complex power is $S = 3\vec{V}_t\vec{I}_a^*$. The conjugate changes the sign of the imaginary part:

$$S = \underbrace{\frac{3V_tE_f\sin\delta}{X_s}}_{P} + j\underbrace{\frac{3V_t(E_f\cos\delta - V_t)}{X_s}}_{Q}$$

Forgetting the conjugate is the usual mistake. It turns the sign of $Q$ around.

## 5. Direction of P, Q?
$P$ follows the angle and $Q$ follows the magnitude. Over-excited means that $E_f\cos\delta$ is larger than $V_t$.

**Click 2:** the convention decides the words. A generator counts the current outwards. If this current lags, the generator supplies $Q$. A motor counts the current inwards. If this current lags, the motor absorbs $Q$, like any inductor. So the same word, lagging, belongs to opposite directions of $Q$. Think in terms of who supplies $Q$, and the confusion disappears.

## 6. Power-Reactive Power Directions
Here is the drawing for the generator. $E_f$ leads $V_t$, so $P$ flows from the machine to the grid.

- **Over-excited:** $E_f$ is long, its projection on $V_t$ goes past the tip of $V_t$. The current lags, and $Q$ also flows to the grid. This is the normal state of a power plant generator.
- **Under-excited:** $E_f$ is short, its projection ends before the tip of $V_t$. The current leads, and $Q$ flows from the grid into the machine.

Check with numbers, $V_t = X_s = 1$ and $\delta = 30°$: $E_f = 1.5$ gives $Q = +0.30$, and $E_f = 1$ gives $Q = -0.13$ per unit.

## 7. Power-Reactive Power Directions
Now the motor. $E_f$ lags $V_t$, so $P$ flows from the grid into the machine. Use $\vec{E}_f = \vec{V}_t - jX_s\vec{I}_a$ with the current counted inwards.

- **Over-excited:** the motor current leads. The motor supplies $Q$ to the grid while it consumes $P$. It acts like a load with a capacitor in parallel.
- **Under-excited:** the motor current lags and the motor absorbs $Q$, like an induction motor.

This is a special ability of the synchronous motor. It can drive a load and improve the power factor of the factory at the same time.

## 8. Direction of P, Q Summary
The table combines the two independent choices.

- **Rows:** the sign of $\delta$. $E_A$ leads for a generator and lags for a motor. The black $P$ arrow turns around.
- **Columns:** the excitation. $E_A\cos\delta > V_\phi$ supplies $Q$, and $E_A\cos\delta < V_\phi$ consumes it. The green $Q$ arrow turns around.

Read each phasor diagram from the tip of $V_\phi$. The short side of the triangle is $jX_sI_A$. It runs from $V_\phi$ to $E_A$ in the generator and from $E_A$ to $V_\phi$ in the motor, and it is always perpendicular to the current. All four combinations are possible in one machine, by changing the shaft torque and the field current.

## 9. Standalone Operation
Draw $V_t$ against the load current for a constant field current. All curves start at $V_t = E_f$.

- Lagging load: the voltage falls steeply from the beginning.
- Unity power factor: it starts flat and then falls.
- Leading load: it rises first and falls later at high current.

$$V_t = \sqrt{E_f^2 - (X_sI_a\cos\theta)^2} - X_sI_a\sin\theta$$

At a short circuit $V_t = 0$ and all curves meet at $I_a = E_f/X_s$.

## 10. Standalone Operation
The generator alone feeds the load, so nothing else holds the voltage and the frequency. The mechanical power must follow the active load to keep $f$, and the field current must follow the current and the power factor to keep $V_t$.

The AVR looks after the voltage only. The frequency is controlled by the speed governor of the prime mover. A complete generating set has both.

## 11. Synchronous Generator Connected to Infinite Bus
On an infinite bus the frequency does not depend on $P$ and the voltage does not depend on $Q$. Both lines are horizontal for supplied and for consumed power.

The controls keep their hardware but change their meaning:

- governor or valve: sets $P$, and through it the angle $\delta$
- field current: sets $Q$, and through it the power factor

## 12. Synchronous Generator Connected to Infinite Bus
$\vec{V}_t$ is fixed in size and angle by the grid. If you choose $P$ and $I_f$, everything else follows: $E_f$ from the field current, $\delta$ from $P = 3V_tE_f\sin\delta/X_s$, and $\vec{I}_a$ from this voltage equation.

Use the plus sign with the current out of the machine for a generator, and the minus sign with the current into the machine for a motor.

## 13. Synchronous Generator Connected to Infinite Bus
The two modes correspond to the two controls of the operator.

- **Constant excitation, variable load:** you turn the steam valve. $\vec{E}_f$ has a constant length and moves on a circle.
- **Constant power, variable excitation:** you turn the field rheostat. The tip of $\vec{E}_f$ moves on a line parallel to $\vec{V}_t$.

The first mode was the subject of the previous lecture. The second one leads to the V-curves.

## 14. Constant Power, Variable Excitation
$P$ and $V_t$ are constant, so $E_f\sin\delta$ and $I_a\cos\theta$ are constant. With $\vec{V}_t$ drawn horizontally, $E_f\sin\delta$ is the height of the tip of $\vec{E}_f$. The tip can only move left and right.

The shortest possible $E_f$ is the one that stands vertically, with $\delta = 90°$. With less field current the machine cannot transfer the power any more and loses synchronism. The minimum is $E_{f,min} = X_sP/(3V_t)$.

## 15. For a generator connected to infinite bus
Follow the three cases from left to right as the field current grows.

1. $E_{a1}$ is short: under-excited. $I_{a1}$ leads and is longer than necessary.
2. $E_{a2}$ is exactly above the tip of $V_\phi$. $jX_sI_{a2}$ is vertical, so $I_{a2}$ is in phase with $V_\phi$. This is the smallest current for the given power.
3. $E_{a3}$ is long: over-excited. $I_{a3}$ lags and is longer again.

The projection $I_a\cos\theta$ is the same in all cases. If you plot $I_a$ against $I_f$, the current first falls and then rises. The curve looks like a V.

## 16. V-Curves: Generating Mode
Each curve belongs to one constant power, from zero at the bottom to rated power at the top. The dashed line through the lowest points is unity power factor. The line on the left is the stability limit, where $\delta = 90°$.

- **Right of the dashed line:** over-excited. A generator then delivers lagging current and supplies reactive power to the grid.
- **Left of it:** under-excited, the generator absorbs reactive power.

The lowest curve touches the axis: with no power and the right excitation the current is zero. For higher power the minimum moves to the right, because $E_f = \sqrt{V_t^2 + (X_sI_a)^2}$ is needed for unity power factor.

## 17. V-Curves: Motoring Mode
The motor diagram is the mirror image. $\vec{E}_A$ lies below $\vec{V}_\phi$ and slides on the lower dashed line. The distance between the lines is proportional to the power.

- $E_{A1}$ is the shortest: under-excited, $I_{A1}$ lags and points down.
- $E_{A2}$ is directly below the tip of $V_\phi$, and $I_{A2}$ is in phase: unity power factor.
- $E_{A3}$ and $E_{A4}$ are over-excited, and the current leads and points up.

The current phasors end on one vertical line, because their active part is constant. The purple lines are $jX_sI_A$, each perpendicular to its current.

## 18. V-Curves: Motoring Mode
The shape of the V-curves is the same for motors and generators. Only the names of the two sides are exchanged, because the motor counts its current inwards. An over-excited motor takes leading current, an over-excited generator delivers lagging current. In both cases the machine supplies reactive power.

The no-load curve is a real V down to zero current. With load the curve lies higher and becomes rounder. On the right side the curves bend, because the iron saturates: more field current brings less and less extra voltage.

## 19. V-Curves, live
The field current sweeps up and down at constant power. Compare the phasors on the left with the red point on the right.

- The current is shortest when $\vec{E}_f$ ends exactly above or below the tip of $\vec{V}_t$. At this moment the point passes the green unity line.
- Raise the power: the curve moves up, and its left end at $\delta = 90°$ moves to the right. A loaded machine needs a minimum field current.
- Switch between motor and generator. The V-curve stays, but the words leading and lagging change sides and the phasor diagram flips.

Saturation is not included, so $E_f = I_f$ in per unit.

## 20. Some Useful Animations
These links repeat the topics of the lecture: operation on an infinite bus, V-curves, the capability curve and the rotating MMF. Use them to test yourself. Before you move a control, predict what happens to $\delta$, to the size of the current and to the power factor.

## 21. Synchronous Condenser
Take a synchronous motor and connect no mechanical load. It draws only the small active power that covers its losses, so $\delta \approx 0$ and the machine lives on the lowest V-curve.

$$Q \approx \frac{3V_t(E_f - V_t)}{X_s}$$

Over-excited, it supplies reactive power like a capacitor. Under-excited, it absorbs reactive power like an inductor. The change is continuous, by turning the field current.

Compared with switched capacitors it has more to offer. Its $Q$ does not collapse with the square of the voltage, it feeds current into a short circuit, and the rotating mass supports the frequency of the grid. The price is a higher cost, losses and maintenance.

## 22. Synchronous Condenser
Yes, there are differences to a motor. The machine drives nothing, so no shaft end comes out of the housing. The housing can be fully closed, and large units can be filled with hydrogen for better cooling and less windage loss.

The field winding is designed for a high excitation, because supplying $Q$ is the main task. Such a machine also needs a way to reach synchronous speed, for example a starting motor or a frequency converter.

## 23. Largest Synchronous Condenser
A rating of 100 MVAr means that the machine can supply 100 million volt-amperes of reactive power without delivering active power. The people beside the machine show its size.

Synchronous condensers became rare when power electronics (SVC and STATCOM) took over. They come back because wind and solar plants are connected through converters. When large thermal generators shut down, the grid loses inertia and short-circuit strength, and a synchronous condenser brings both back without burning fuel. The links describe this return.

## 24. Losses in Synchronous Machines
The power flows from left to right. The mechanical input $\tau_{app}\omega_m$ first covers stray, friction and windage, and core losses. What remains is $P_{conv}$, the power that is converted into electrical form: $P_{conv} = T_{em}\omega_m$. The copper loss is subtracted on the electrical side.

The bracket marks what the equivalent circuit contains: the converted power, the copper loss and the output. The circuit knows nothing about friction or core loss, so you have to add them separately in an efficiency calculation.

In $P_{out} = \sqrt{3}V_LI_L\cos\theta$ the voltage is line to line. For a motor the arrow runs in the other direction.

## 25. Operating Limits of Synchronous Machines
Think about each part of the machine before you go on. The stator winding gets hot from its current. The rotor winding gets hot from the field current. The turbine has a maximum power. And the angle cannot exceed the stability limit.

The rating plate gives an apparent power in MVA and not in MW, because the stator heating depends on the current and not on the power factor.

## 26. Operating Limits of Synchronous Machines
- **Stator heating:** the copper loss $3I_a^2R_a$ limits the current. At fixed voltage this is a limit on $S = 3V_tI_a$.
- **Rotor heating:** the field loss $I_f^2R_f$ limits $E_f$ and so the reactive power that the machine can supply.
- **Mechanical input:** the prime mover cannot give more than its rated power.
- **Stability:** with $\delta$ near $90°$ a small disturbance is enough to lose synchronism.

**Click 3:** operators keep a margin, for example an angle of 30 to 45 degrees at most, because faults and load steps make the rotor swing beyond its steady angle.

## 27. Operating Limits of Synchronous Machines
The diagram shows all limits in the plane of reactive power (horizontal) and active power (vertical). It is the phasor diagram, scaled by $3V_t/X_s$.

- **Stator limit:** a circle around $O$, since $S = \sqrt{P^2 + Q^2}$ is constant.
- **Rotor limit:** a circle around $A$. The distance $AP$ is proportional to $E_f$. $A$ lies at $Q = -3V_t^2/X_s$.
- **Prime-mover limit:** a horizontal line.
- **Practical stability limit:** a curve that keeps a margin to the vertical line through $A$, where $\delta = 90°$.

The hatching marks the forbidden side, and the shaded area is allowed. At the operating point $P$ you read $\delta$ at $A$ and the power factor angle $\varphi$ at $O$. The corner where the stator and rotor circles meet corresponds to the rated power factor.

## 28. Real Data
This capability chart of a manufacturer has the same axes in per unit: reactive power to the right (export, lagging) and to the left (import, leading), active power upwards. The rays are lines of constant power factor.

- **Green:** normal range, between unity and about 0.8 lagging.
- **Yellow:** unusual but not damaging.
- **Red:** damage or loss of synchronism is possible.

On the right the rotor limit cuts the circle, on the left the stability limit. The horizontal dashed line at 0.8 marks the engine limit, because the engine of a generating set is chosen for the rated kW and not for the kVA. Operators must avoid leading loads, for example a lightly loaded set with many capacitors connected.

## 29. Example
The slide does not give $X_s$, so a value is needed for numbers. Here we assume $X_s = 1$ per unit, which is $22^2/500 = 0.968\ \Omega$. The phase voltage is $22/\sqrt{3} = 12.70$ kV.

**a)** $I_a = 300\text{ MW}/(\sqrt{3}\cdot 22\text{ kV}\cdot 0.8) = 9841$ A at $-36.87°$.

$$\vec{E} = 12702 + j0.968\cdot 9841\angle{-36.87°} = 19.93\angle 22.5°\ \text{kV per phase}$$

This is 34.5 kV line to line.

**b)** $P = 3\cdot 12.70\cdot 19.93\cdot\sin 22.5°/0.968 = 300$ MW, as expected.

**c)** At unity power factor $I_a = 7873$ A and $\vec{E} = 12702 + j7621 = 14.81\angle 31.0°$ kV.

The field current is reduced by about a quarter, the current falls by 20 %, and the load angle grows from $22.5°$ to $31°$. The margin to instability has become smaller. The product $E\sin\delta = 7.62$ kV is the same in both cases.
