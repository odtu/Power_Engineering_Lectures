## 2. Synchronous Machines Power
Both formulas give the same active power of the three phases. The first uses quantities that you can measure at the terminals. The second uses the internal voltage $E_f$ and the load angle.

The figure shows the link between them. The vertical side of the orange triangle is $X_sI_a\cos\theta$, seen from the current, and $E_f\sin\delta$, seen from the voltage. All voltages are phase values. With line-to-line values in the second formula, leave out the factor 3.

## 3. What about Q (Reactive power)?
The reactive power uses the other projection of the phasor triangle. Along the direction of $V_t$:

$$E_f\cos\delta = V_t + X_sI_a\sin\theta$$

Solve for $I_a\sin\theta$ and insert it into $Q = 3V_tI_a\sin\theta$. The sign follows from the bracket $E_f\cos\delta - V_t$:

- positive: the machine is over-excited and supplies $Q$
- negative: the machine is under-excited and absorbs $Q$
- zero: unity power factor

Note that $E_f > V_t$ is not enough for a positive $Q$. The projection $E_f\cos\delta$ has to be larger than $V_t$.

**The figure** shows this projection. The orange part, from the tip of $V_t$ to the foot of the vertical line, is $X_sI_a\sin\theta$. It is the reactive power, up to the factor $3V_t/X_s$. For an under-excited machine the foot lies to the left of the tip of $V_t$ and the orange part becomes negative.

## 4. What about Q (Reactive power)?
Take $\vec{V}_t = V_t$ as the reference and $\vec{E}_f = E_f(\cos\delta + j\sin\delta)$. The current out of the generator is

$$\vec{I}_a = \frac{\vec{E}_f - \vec{V}_t}{jX_s} = \frac{E_f\sin\delta}{X_s} - j\,\frac{E_f\cos\delta - V_t}{X_s}$$

The complex power is $S = 3\vec{V}_t\vec{I}_a^*$. The conjugate changes the sign of the imaginary part:

$$S = \underbrace{\frac{3V_tE_f\sin\delta}{X_s}}_{P} + j\underbrace{\frac{3V_t(E_f\cos\delta - V_t)}{X_s}}_{Q}$$

Forgetting the conjugate is the usual mistake. It turns the sign of $Q$ around.

**The figure** draws both results for $V_t = X_s = 1$ and $E_f = 1.5$, with $S$ in units of the three-phase base power. $P$ is a sine. $Q$ is a cosine that is shifted down by the constant $3V_t^2/X_s$, the reactive power that the machine needs for its own magnetization at zero excitation.

Follow the curve from left to right. At no load the machine supplies $Q = 0.5$. With more shaft power $Q$ becomes smaller, although nobody touched the field current. It is zero where $\cos\delta = V_t/E_f$, at $48°$. Beyond this angle the machine absorbs reactive power. An operator who raises the active power therefore has to raise the field current as well.

## 5. Direction of P, Q?
$P$ follows the angle and $Q$ follows the magnitude. Over-excited means that $E_f\cos\delta$ is larger than $V_t$.

**The figure** shows two voltage sources with the reactance between them.

- **Above:** both voltages have the same size, but $e_f$ is ahead by $\delta = 40°$. The current is nearly in phase with the voltages, so active power flows from left to right.
- **Below:** both voltages have the same angle, but $e_f$ is 1.5 times as large. The current lags the voltage by exactly $90°$. No active power flows, only reactive power, from the larger voltage to the smaller one.

**Click 2:** the convention decides the words. A generator counts the current outwards. If this current lags, the generator supplies $Q$. A motor counts the current inwards. If this current lags, the motor absorbs $Q$, like any inductor. So the same word, lagging, belongs to opposite directions of $Q$. Think in terms of who supplies $Q$, and the confusion disappears.

## 6. Power-Reactive Power Directions
This is the generator. $E_f$ leads $V_t$, so $P$ flows from the machine to the grid.

- **Over-excited:** $E_f$ is long, its projection on $V_t$ goes past the tip of $V_t$. The current lags, and $Q$ also flows to the grid. This is the normal state of a power plant generator.
- **Under-excited:** $E_f$ is short, its projection ends before the tip of $V_t$. The current leads, and $Q$ flows from the grid into the machine.

Check with numbers, $V_t = X_s = 1$ and $\delta = 30°$: $E_f = 1.5$ gives $Q = +0.30$, and $E_f = 1$ gives $Q = -0.13$ per unit.

The phasors are drawn to scale for $\delta = 30°$ with $E_f = 1.5$ on the left and $E_f = 0.8$ on the right. The dashed line marks the projection of $E_f$. The left machine supplies $P = 0.75$ and $Q = 0.30$. The right one supplies $P = 0.4$ and absorbs $Q = 0.31$.

## 7. Power-Reactive Power Directions
Now the motor. $E_f$ lags $V_t$, so $P$ flows from the grid into the machine. Use $\vec{E}_f = \vec{V}_t - jX_s\vec{I}_a$ with the current counted inwards.

- **Over-excited:** the motor current leads. The motor supplies $Q$ to the grid while it consumes $P$. It acts like a load with a capacitor in parallel.
- **Under-excited:** the motor current lags and the motor absorbs $Q$, like an induction motor.

This is a special ability of the synchronous motor. It can drive a load and improve the power factor of the factory at the same time.

The phasors are to scale for $\delta = -30°$ and the same two excitations. Compare them with the generator: the $P$ arrow has turned around, the $Q$ arrows have not. The direction of $Q$ depends only on the excitation.

## 8. Direction of P, Q Summary
The live figure combines the two independent choices. The active field shows the present state, and the other three show an example for comparison.

- **Rows:** the sign of $\delta$. $E_f$ leads for a generator and lags for a motor. The orange $P$ arrow turns around. In the cross-section the rotor is ahead of the upright field or behind it.
- **Columns:** the excitation. With $E_f\cos\delta > V_t$ the machine supplies $Q$, and with $E_f\cos\delta < V_t$ it takes $Q$. The purple $Q$ arrow turns around.

The page visits all four fields by itself. Move a slider to stop it. The shaft power changes the row, and the field current changes the column.

Read each phasor diagram from the tip of $V_t$. The purple side of the triangle is $jX_sI_a$. It runs from $V_t$ to $E_f$ in the generator and from $E_f$ to $V_t$ in the motor, and it is always perpendicular to the current. All values are in per unit with $V_t = X_s = 1$ and without resistance.

## 9. Standalone Operation
Draw $V_t$ against the load current for a constant field current. All curves start at $V_t = E_f$.

- Lagging load: the voltage falls steeply from the beginning.
- Unity power factor: it starts flat and then falls.
- Leading load: it rises first and falls later at high current.

$$V_t = \sqrt{E_f^2 - (X_sI_a\cos\theta)^2} - X_sI_a\sin\theta$$

At a short circuit $V_t = 0$ and all curves meet at $I_a = E_f/X_s$.

**Click 1** shows the curves of this formula in relative units. All start at $E_f$ and end at the short-circuit current $E_f/X_s$. With a purely inductive load the curve is a straight line, because the drop is parallel to $V_t$. The leading curve rises to $1.25\,E_f$ and can carry more than the short-circuit current before it turns back. A real machine works only at the left of the figure, where $X_sI_a/E_f$ is below about 0.6, and the iron saturates above rated voltage, so the rise is smaller than drawn.

## 10. Standalone Operation
The generator alone feeds the load, so nothing else holds the voltage and the frequency. The mechanical power must follow the active load to keep $f$, and the field current must follow the current and the power factor to keep $V_t$.

The live figure shows both after a load step. Choose **no AVR**: the frequency returns, but the voltage falls to about 75 %. Choose **no governor**: the voltage is held, but the speed falls until the protection opens the breaker at 47 Hz.

So the AVR looks after the voltage only. The frequency is controlled by the speed governor of the prime mover. A complete generating set has both.

## 11. Synchronous Generator Connected to Infinite Bus
On an infinite bus the frequency does not depend on $P$ and the voltage does not depend on $Q$. Both lines are horizontal for supplied and for consumed power.

The controls keep their hardware but change their meaning:

- governor or valve: sets $P$, and through it the angle $\delta$
- field current: sets $Q$, and through it the power factor

## 12. Synchronous Generator Connected to Infinite Bus
$\vec{V}_t$ is fixed in size and angle by the grid. If you choose $P$ and $I_f$, everything else follows: $E_f$ from the field current, $\delta$ from $P = 3V_tE_f\sin\delta/X_s$, and $\vec{I}_a$ from this voltage equation.

Use the plus sign with the current out of the machine for a generator, and the minus sign with the current into the machine for a motor. In the left diagram both drops are added to $\vec V_t$, and $E_f$ comes out ahead. In the right diagram they are subtracted, and $E_f$ comes out behind. The part $R_aI_a$ is parallel to the current, and $jX_sI_a$ is perpendicular to it.

## 13. Synchronous Generator Connected to Infinite Bus
The two modes correspond to the two controls of the operator.

- **Constant excitation, variable load:** you turn the steam valve. $\vec{E}_f$ has a constant length and moves on a circle.
- **Constant power, variable excitation:** you turn the field rheostat. The tip of $\vec{E}_f$ moves on a line parallel to $\vec{V}_t$.

The first mode was the subject of the previous lecture. The second one leads to the V-curves.

**Left figure:** constant excitation, the steam valve opens. **Right figure:** constant power, the field current grows. In both figures the purple line $jX_sI_a$ joins the tips of $V_t$ and $E_f$, and the red current is perpendicular to it.

## 14. Constant Power, Variable Excitation
$P$ and $V_t$ are constant, so $E_f\sin\delta$ and $I_a\cos\theta$ are constant. With $\vec{V}_t$ drawn horizontally, $E_f\sin\delta$ is the height of the tip of $\vec{E}_f$. The tip can only move left and right.

The shortest possible $E_f$ is the one that stands vertically, with $\delta = 90°$. With less field current the machine cannot transfer the power any more and loses synchronism. The minimum is $E_{f,min} = X_sP/(3V_t)$.

**The figure** shows the limit. The four phasors carry the same power. The red one is the shortest that still reaches the line. Example in per unit: with $X_s = 1$ and $P = 0.6$ the machine needs at least $E_f = 0.6$. If the field circuit opens at this load, a round-rotor machine loses synchronism.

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

## 19. V-Curves: derivation
Every point of a V-curve is one triangle with the sides $V_t$, $E_f$ and $X_sI_a$. The angle between $V_t$ and $E_f$ is $\delta$, so the cosine rule gives the current.

**Click 1:** the power formula gives $E_f\sin\delta = X_sP/(3V_t)$, a constant $h$. Then $E_f\cos\delta = \sqrt{E_f^2 - h^2}$, and the current depends on $E_f$ only. The figure shows this function for $V_t = X_s = 1$. The number at each curve is its power in per unit.

**Click 2:** the current is $X_sI_a = \sqrt{h^2 + (E_f\cos\delta - V_t)^2}$. It is smallest when the bracket is zero. This means $Q = 0$, so $I_a = h/X_s = P/(3V_t)$.

**Click 3:** at the minimum $E_f = \sqrt{V_t^2 + (X_sI_a)^2}$. The green line joins these points. The orange line is the stability limit: $E_f = h$ and $X_sI_a = \sqrt{V_t^2 + h^2}$.

For $P = 0$ the root disappears and $X_sI_a = |E_f - V_t|$, two straight lines that form an exact V.

The formula holds for motor and generator, because the sign of $P$ is squared. Resistance and saturation are neglected. With saturation the horizontal axis is no longer proportional to the field current, and the right side of the curves bends.

## 20. V-Curves, live
The field current sweeps up and down at constant power. Compare the phasors on the left with the red point on the right.

- The current is shortest when $\vec{E}_f$ ends exactly above or below the tip of $\vec{V}_t$. At this moment the point passes the green unity line.
- Raise the power: the curve moves up, and its left end at $\delta = 90°$ moves to the right. A loaded machine needs a minimum field current.
- Switch between motor and generator. The V-curve stays, but the words leading and lagging change sides and the phasor diagram flips.

Saturation is not included, so $E_f = I_f$ in per unit.

## 21. Some Useful Animations
These links repeat the topics of the lecture: operation on an infinite bus, V-curves, the capability curve and the rotating MMF. Use them to test yourself. Before you move a control, predict what happens to $\delta$, to the size of the current and to the power factor.

## 22. Synchronous Condenser
Take a synchronous motor and connect no mechanical load. It draws only the small active power that covers its losses, so $\delta \approx 0$ and the machine lives on the lowest V-curve.

$$Q \approx \frac{3V_t(E_f - V_t)}{X_s}$$

Over-excited, it supplies reactive power like a capacitor. Under-excited, it absorbs reactive power like an inductor. The change is continuous, by turning the field current.

Compared with switched capacitors it has more to offer. Its $Q$ does not collapse with the square of the voltage, it feeds current into a short circuit, and the rotating mass supports the frequency of the grid. The price is a higher cost, losses and maintenance.

## 23. Synchronous Condenser
Yes, there are differences to a motor. The machine drives nothing, so no shaft end comes out of the housing. The housing can be fully closed, and large units can be filled with hydrogen for better cooling and less windage loss.

The field winding is designed for a high excitation, because supplying $Q$ is the main task. Such a machine also needs a way to reach synchronous speed, for example a starting motor or a frequency converter.

## 24. Largest Synchronous Condenser
A rating of 100 MVAr means that the machine can supply 100 million volt-amperes of reactive power without delivering active power. The people beside the machine show its size.

Synchronous condensers became rare when power electronics (SVC and STATCOM) took over. They come back because wind and solar plants are connected through converters. When large thermal generators shut down, the grid loses inertia and short-circuit strength, and a synchronous condenser brings both back without burning fuel. The links describe this return.

## 25. Synchronous Condenser: how large?
The machine is connected in parallel with the plant and carries no load. It supplies a part of the reactive power on the spot, so this part no longer flows through the line.

**Click 1:** the active power stays the same. Before the correction the grid supplies $P\tan\theta_1$, afterwards $P\tan\theta_2$. The condenser supplies the difference.

**Click 2:** $\cos\theta_1 = 0.7$ gives $\tan\theta_1 = 1.02$, and 0.95 gives 0.33.

**Click 3:** the apparent power falls from 14.3 to 10.5 MVA. At the same voltage the current falls in the same ratio, to 74 %. The losses in the line fall with the square, to 54 %.

**Click 4:** the formula for $Q$ with $\delta = 0$ and $V_t = 1$ gives the excitation. $E_f = 2.5$ pu is a value on the unsaturated air-gap line. It shows why the field winding of a condenser is large. Without field current the same machine absorbs only $1/1.5 = 0.67$ pu.

The losses of the condenser, about 1 to 2 % of its rating, are left out.

## 26. Losses in Synchronous Machines
The power flows from left to right. The mechanical input $\tau_{app}\omega_m$ first covers stray, friction and windage, and core losses. What remains is $P_{conv}$, the power that is converted into electrical form: $P_{conv} = T_{em}\omega_m$. The copper loss is subtracted on the electrical side.

The bracket marks what the equivalent circuit contains: the converted power, the copper loss and the output. The circuit knows nothing about friction or core loss, so you have to add them separately in an efficiency calculation.

In $P_{out} = \sqrt{3}V_LI_L\cos\theta$ the voltage is line to line. For a motor the arrow runs in the other direction.

## 27. Operating Limits of Synchronous Machines
Think about each part of the machine before you go on. The stator winding gets hot from its current. The rotor winding gets hot from the field current. The turbine has a maximum power. And the angle cannot exceed the stability limit.

The rating plate gives an apparent power in MVA and not in MW, because the stator heating depends on the current and not on the power factor.

## 28. Operating Limits of Synchronous Machines
The numbers in the figure show where each limit acts.

1. **Stator heating:** the copper loss $3I_a^2R_a$ in the stator winding limits the current. At fixed voltage this is a limit on $S = 3V_tI_a$.
2. **Rotor heating:** the field loss $I_f^2R_f$ in the rotor winding limits $E_f$ and so the reactive power that the machine can supply.
3. **Mechanical input:** the turbine cannot give more than its rated power.
4. **Stability:** the shaft pushes the rotor ahead of the field by $\delta$. With $\delta$ near $90°$ a small disturbance is enough to lose synchronism.

**Click 3:** operators keep a margin, for example an angle of 30 to 45 degrees at most, because faults and load steps make the rotor swing beyond its steady angle.

## 29. Operating Limits of Synchronous Machines
The live diagram shows all limits in the plane of reactive power $Q$ (horizontal) and active power $P$ (vertical). The green area is allowed. The bars on the left show how much of each limit is used, and the part that is overloaded glows in the machine.

- **Stator heating:** a circle around 0, since $S = \sqrt{P^2 + Q^2}$ is constant. The red arrow is proportional to $I_a$.
- **Rotor heating:** a circle around $A$. The orange arrow from $A$ is proportional to $E_f$. $A$ lies at $Q = -3V_t^2/X_s$.
- **Turbine:** a horizontal line, here at 0.9 pu.
- **Stability:** a curve that keeps a margin to the vertical line through $A$, where $\delta = 90°$. Here the margin is 10 % of the rated power.

The page moves the operating point over each limit in turn. Move a slider to stop it. With more field current the point goes to the right and reaches the rotor limit. With little field current it goes to the left, and $\delta$ grows although the power is the same. The corner where the stator and rotor circles meet is the rated point with power factor 0.8 lagging. All values are in per unit with $V_t = X_s = 1$.

## 30. Operating Limits: where do the circles come from?
The capability chart on the previous slide follows from two equations.

**Stator limit.** The current heats the stator, so $S = 3V_tI_a$ has a largest value. In the plane of $Q$ and $P$ this is a circle around the origin.

**Click 1, rotor limit.** Take the formulas for $P$ and $Q$ and move the constant term to the left. **Click 2:** square both and add them. $\sin^2\delta + \cos^2\delta = 1$ removes the angle. The result is a circle with the centre at $Q = -3V_t^2/X_s$ and the radius $3V_tE_f/X_s$.

**Click 3:** at the rated point the machine has rated current, rated power factor and its largest field current at the same time. In per unit $\vec{E}_f = 1 + j(0.8 - j0.6) = 1.6 + j0.8$, so $E_f = 1.79$ and $\delta = 26.6°$. For less active power the rotor circle is the smaller limit: a synchronous condenser made from this machine can supply 0.79 pu, not 1 pu.

On the left side of the chart the current limit would allow $Q = -1$ pu, but there $\delta$ reaches $90°$. This side is therefore cut by the stability limit, which is not drawn here. The limit of the prime mover would be a horizontal line. Resistance and saturation are neglected.

## 31. Why Stay Far Below 90°?
The sine curve suggests that the machine can carry any load up to $P_{max}$. This is true only if the load grows slowly.

The equation is Newton's law for the rotor, with $\delta_m = 2\delta/p$ as the mechanical angle. After a step the electrical power is smaller than the shaft power, the rotor accelerates and gains energy, which is the red area. At the new balance point it is still faster than the field, so it runs on. It returns only after it has given the energy back, which is the green area. This is the equal area criterion.

**Blue:** the step goes from 0.8 to 1.2 pu. The angle swings from $24°$ to $48°$ and settles at $37°$.

**Red, Click 2:** the step goes to 1.8 pu. A balance point exists at $64°$, but the green area that is available above the line is too small. The angle passes the second crossing at $116°$, where the electrical power falls below the shaft power, and the rotor runs away. Without damping the largest safe step from 0.8 pu goes to 1.68 pu.

A short circuit in the grid is worse than a step of the shaft power, because the electrical power almost disappears for the time of the fault. This is why operators keep a rated angle of about $30°$ and why protection has to clear a fault in about 0.1 s.

**Model:** $H = 4$ s, 50 Hz, a small damping term, $V_t$ and the internal voltage constant.

## 32. Real Data
This capability chart of a manufacturer has the same axes in per unit: reactive power to the right (export, lagging) and to the left (import, leading), active power upwards. The rays are lines of constant power factor.

- **Green:** normal range, between unity and about 0.8 lagging.
- **Yellow:** unusual but not damaging.
- **Red:** damage or loss of synchronism is possible.

On the right the rotor limit cuts the circle, on the left the stability limit. The horizontal dashed line at 0.8 marks the engine limit, because the engine of a generating set is chosen for the rated kW and not for the kVA. Operators must avoid leading loads, for example a lightly loaded set with many capacitors connected.

## 33. Example
The slide does not give $X_s$, so a value is needed for numbers. Here we assume $X_s = 1$ per unit, which is $22^2/500 = 0.968\ \Omega$. The phase voltage is $22/\sqrt{3} = 12.70$ kV.

**a)** $I_a = 300\text{ MW}/(\sqrt{3}\cdot 22\text{ kV}\cdot 0.8) = 9841$ A at $-36.87°$.

$$\vec{E} = 12702 + j0.968\cdot 9841\angle{-36.87°} = 19.93\angle 22.5°\ \text{kV per phase}$$

This is 34.5 kV line to line.

**b)** $P = 3\cdot 12.70\cdot 19.93\cdot\sin 22.5°/0.968 = 300$ MW, as expected.

**c)** At unity power factor $I_a = 7873$ A and $\vec{E} = 12702 + j7621 = 14.81\angle 31.0°$ kV.

The field current is reduced by about a quarter, the current falls by 20 %, and the load angle grows from $22.5°$ to $31°$. The margin to instability has become smaller. The product $E\sin\delta = 7.62$ kV is the same in both cases.
