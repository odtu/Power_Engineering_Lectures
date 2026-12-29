## 2. Review
Force in a system with one coil, in both forms. For a known flux use the reluctance, for a known current the inductance. Remember the sign: the reluctance falls while the inductance rises, so both formulas point in the same direction.

Everything in this lecture extends the second form to two coils.

## 3. Review
For rotation the derivative is taken with respect to the angle and the result is a torque. Its sign refers to the positive direction of $\theta$.

These two formulas describe reluctance torque only. It needs an inductance that depends on the angle, and it does not care about the direction of the current.

## 4. What is the torque in the following systems?
The next three slides show machines with one coil on the stator (1) and one on the rotor (2). For each machine answer two questions: does $L_{11}$ change when the rotor turns, and does $L_{22}$ change?

The rule: the self-inductance of a coil changes only if the *other* member has poles. A stator coil notices the shape of the rotor. A rotor coil notices the shape of the stator.

## 5. What is the torque?
Both surfaces are round, so the air gap is the same everywhere and for every angle. Neither coil sees a change of reluctance: $L_{11}$ and $L_{22}$ are constant.

a) Only coil 1: $T = \tfrac12 i_1^2\, dL_{11}/d\theta = 0$. b) Only coil 2: $T = 0$ as well.

With one coil this machine produces no torque. It needs both currents.

## 6. What is the torque?
The stator has two poles, the rotor is a round cylinder.

a) Only coil 1: turning a round iron cylinder changes nothing for the stator flux. $L_{11}$ is constant and $T = 0$.

b) Only coil 2: the coil turns with the rotor. When its axis points to the stator poles, the gap in its flux path is small and $L_{22}$ is large. At 90° it is small. So $T = \tfrac12 i_2^2\, dL_{22}/d\theta$, and the rotor turns until the axis of coil 2 lies along the stator poles.

## 7. What is the torque?
Now the stator is round and the rotor has poles.

a) Only coil 1: its flux meets a different gap for each rotor angle, so $L_{11}$ changes, and $T = \tfrac12 i_1^2\, dL_{11}/d\theta$ pulls the rotor poles towards the axis of coil 1.

b) Only coil 2: coil and poles turn together. The rotor always sees the same round stator, $L_{22}$ is constant and $T = 0$.

The result is the opposite of the previous slide. The coil on the salient member feels no reluctance torque from its own shape.

## 8. Which Coil Sees the Shape of the Other Side?
The live figure collects the answers of the last three slides. The three machines turn at the same speed. Only one coil carries current. The green arrows are the flux density in the air gap: long where the iron is near, faint where the gap is large. Below each machine are its two inductances and the torque.

**Current in coil 1, the stator coil.** In the first two machines the green picture does not change when the rotor turns. $L_{11}$ is constant and there is no torque. Only in the third machine the salient rotor turns through the field. The flux finds iron or air, $L_{11}$ changes, and the rotor is pulled into line.

**Current in coil 2, the rotor coil.** Now the field turns with the rotor. In the second machine it passes the stator poles, then the space between them. $L_{22}$ changes and there is a torque. In the third machine the rotor poles turn together with the field, so the coil always sees the same picture. $L_{22}$ is constant.

A coil moves together with its own iron. The poles on its own side always look the same to it. Only the shape of the opposite side changes in front of it.

- Salient stator: torque with coil 2 only, $T = \tfrac12 i_2^2\,dL_{22}/d\theta$.
- Salient rotor: torque with coil 1 only, $T = \tfrac12 i_1^2\,dL_{11}/d\theta$.

If both sides were salient, both inductances would depend on $\theta$. The switched reluctance motor of the last lecture is built this way, with coils on the stator only.

The mutual inductance $M$ is not in the figure. It depends on $\theta$ in all three machines, and it needs both currents to give torque. This is the topic of the next slides.

The curves are calculated from the drawn shape: a pole covers $100^\circ$, and the flux between the poles is 12 % of the flux under a pole.

## 9. Multiply-Excited Systems
With both coils excited there are two magnets, one fixed and one that can turn. In addition to the reluctance torques, the two fields try to line up. This alignment torque depends on both currents: reverse one of them and it changes sign, reverse both and it stays.

The dots mark the terminals where a current produces flux in the same sense when the coils are aligned. The angle $\theta$ is measured from the stator axis to the rotor axis. Look at the terminals of coil 2: the drawn direction of $i_2$ enters the dot at the bottom, so for the usual sign convention count $v_2$ positive at that terminal.

## 10. Multiply-Excited Systems
The model is the same lossless box as before, now with two electrical terminals. Each brings in energy $i\,d\lambda$, and mechanical energy leaves through $T\,d\theta$:

$$dW_{mag} = i_1 d\lambda_1 + i_2 d\lambda_2 - T\,d\theta$$

The state is described by three variables, $\lambda_1$, $\lambda_2$ and $\theta$. The torque follows as before, by comparing with the partial derivatives of $W_{mag}$. With currents as variables, use the co-energy.

## 11. Mutual Inductance
Coil 1 makes flux, and part of it passes through coil 2. The linkage of coil 2 is $\lambda_2 = L_{22} i_2 + M i_1$. Its terminal voltage is the resistive drop plus $d\lambda_2/dt$, which gives the equation on the slide.

This form holds for a fixed position. If the coils move, $L_{22}$ and $M$ change with time and two more terms appear, for example $i_1\,\frac{dM}{d\theta}\,\omega$. That term is the voltage of a generator.

The sign of $M$ depends on the winding sense: it is positive when both currents enter the dots.

## 12. Try it: Coupled Coils
Set $i_1$ and $i_2$ and watch the three parts of the stored energy. The term $M i_1 i_2$ is positive when both currents enter the dots and negative when one of them is reversed.

Raise the coupling $k$. With $k = 1$ all flux is common and $M = \sqrt{L_1 L_2}$. Series aiding gives $L_1 + L_2 + 2M$, series opposing $L_1 + L_2 - 2M$. The difference of these two measurements is $4M$, which is a simple way to measure $M$.

## 13. What is the stored energy in coil1?
The first line is a trap. $\tfrac12 L i^2$ was derived for a coil that is alone. Here the flux linkage of coil 1 is $\lambda_1 = L_{11} i_1 + M i_2$, so the current of coil 2 also changes the energy that enters through the terminals of coil 1.

The correct statement is $dW_{mag1} = i_1\,d\lambda_1 = i_1(L_{11}\,di_1 + M\,di_2)$ for a fixed rotor. It cannot be integrated without knowing how $i_2$ changes, so "the energy of coil 1" alone is not a useful quantity. Only the total is.

## 14. Total stored energy (coil1+coil2)?
Add both inputs and bring the currents up one after the other, with the rotor fixed.

1. Raise $i_1$ with $i_2 = 0$: the energy is $\tfrac12 L_{11} i_1^2$.
2. Raise $i_2$ with $i_1$ constant: coil 2 receives $\tfrac12 L_{22} i_2^2$, and coil 1 receives $i_1 M\,di_2$, in total $M i_1 i_2$.

The sum is the formula on the slide. The order does not matter, because the field stores energy and forgets how it was built up. Note that the mutual term has no factor $\tfrac12$.

The figure shows this process with $L_{11} = 2$ H, $L_{22} = 1$ H and $M = 0.8$ H. The current $i_1$ rises to 4 A in the first second, $i_2$ to 3 A in the second one. The areas under the power curves are the energies. In the second interval coil 1 has a constant current and still takes 9.6 W, because the growing $i_2$ induces a voltage $M\,di_2/dt$ in it. The sum is $16 + 4.5 + 9.6 = 30.1$ J.

## 15. Stored Energy in Matrix Form
The matrix form says the same in a compact way. Multiply it out: the two off-diagonal elements give $\tfrac12 M i_1 i_2$ each, together $M i_1 i_2$.

The advantage appears with more coils. A three-phase machine with a rotor winding has four coils and a $4 \times 4$ matrix, and the formula stays the same. The matrix is symmetrical, because $M_{12} = M_{21}$.

The example behind the link moves a tiny device inside the eye with the fields of several coils outside. Several currents together control force and direction.

## 16. Torque in Multiply Excited Systems
Take the derivative of the co-energy at constant currents. In a linear system it equals the stored energy, so

$$T = \tfrac12 i_1^2 \frac{dL_{11}}{d\theta} + \tfrac12 i_2^2 \frac{dL_{22}}{d\theta} + i_1 i_2 \frac{dM}{d\theta}$$

The first two terms are reluctance torque: they need saliency and do not depend on the sign of the currents. The third is the alignment torque between two magnets: it needs both currents and changes sign with either of them.

Most electrical machines use the third term. Reluctance machines use only the first.

## 17. Cylindrical Rotor, Cylindrical Stator
$L_{11}$ and $L_{22}$ are constant, so only the mutual term remains. $M$ is largest when the coils are aligned and zero at 90°, in the ideal case $M = M_0\cos\theta$. Then

$$T = -M_0\, i_1 i_2 \sin\theta$$

With positive currents the torque pulls back to $\theta = 0$. It is largest at $90^\circ$, where the coils have no mutual inductance but its rate of change is highest. This is the model of a synchronous machine with a round rotor.

## 18. The Same Term Makes the Voltage
The derivative $dM/d\theta$ appears in the torque and in the voltage. This connects the two sides of an electrical machine.

- **Click 1:** the current $i_1$ is constant, so the flux linkage changes only because the rotor turns.
- **Click 2:** with $M = M_0\cos\theta$ the voltage is $v_2 = -\omega M_0 i_1 \sin\omega t$.
- **Click 3:** let coil 2 carry a constant current as well. The product $v_2 i_2$ is the power that the motional voltage takes from the source of coil 2, and it equals the mechanical power $T\omega$. If the sign is reversed, the machine is a generator.
- **Click 4:** $\omega = 2\pi \cdot 3000/60 = 314$ rad/s, so the peak is $314 \cdot 0.1 \cdot 10 = 314$ V.

**The live figure:** coil 2 turns in the constant field of coil 1. The strong green lines are the ones that pass through coil 2. The short blue line on the upper curve is its slope, and the slope is the voltage.

- Coil across the field: all lines pass through it, but their number does not change for a moment. The voltage is zero.
- Coil along the field: no line passes through it, but the number changes fastest. The voltage is largest.

Reduce the speed: the flux linkage keeps its height, the voltage and the frequency fall. Reduce $i_1$: both curves become lower.

With both currents constant, coil 1 also gets a motional voltage, and it takes the same power again. That second half goes into the field while $M i_1 i_2$ grows, and it comes back later in the turn. Over a full turn with two dc currents the average is zero. A machine needs an alternating current or a commutator to give a constant torque. DC machines are the next lecture.

## 19. Cylindrical Rotor, Salient Stator
The stator has poles, so $L_{22}$ depends on the angle and adds a reluctance term from coil 2. $L_{11}$ is constant, because the rotor is round.

With $L_{22} = L_a + L_b\cos 2\theta$ and $M = M_0\cos\theta$:

$$T = -L_b\, i_2^2 \sin 2\theta - M_0\, i_1 i_2 \sin\theta$$

The reluctance term repeats twice per turn, the mutual term once. A dc machine has this shape: poles on the stator and a round rotor.

## 20. Salient Rotor, Cylindrical Stator
Now the rotor has the poles. $L_{11}$ changes with the angle and $L_{22}$ is constant, so the reluctance term comes from the stator current.

Hydroelectric generators have this shape. Their rotor with field winding and salient poles turns inside a round stator. Even if the field current is lost, the reluctance term still gives some torque. EE362 returns to this under salient pole synchronous machines.

## 21. Salient Rotor: Both Torques Together
A worked example for the formula on the previous slide.

- **Click 1:** $\tfrac12 \cdot 4^2 \cdot (-2 \cdot 0.5\sin 2\theta) = -8\sin 2\theta$ N·m. This part repeats every 180° and does not depend on the direction of $i_1$.
- **Click 2:** $4 \cdot 3 \cdot (-1.2\sin\theta) = -14.4\sin\theta$ N·m. This part repeats every 360°.
- **Click 4:** set the derivative to zero, $-16\cos 2\theta - 14.4\cos\theta = 0$. The solution is $\theta = \pm 58.8^\circ$ with 19.4 N·m.

Saliency makes the maximum higher and moves it closer to alignment. The rotor also becomes stiffer: near $\theta = 0$ both parts pull back, and the slope of the torque is larger. The strong stable position is $\theta = 0$. At $180^\circ$ the reluctance torque pulls towards alignment and the mutual torque pushes away. Here the slope $2 \cdot 8 = 16$ is slightly larger than 14.4, so there is a second, very weak stable position at 180°.

The same curve returns in EE362 as the power-angle curve of a salient pole synchronous generator. Check that the data are possible: $M^2 = 1.44\ \mathrm{H}^2$ is smaller than $L_{11}L_{22} = 2.5\ \mathrm{H}^2$ at $\theta = 0$.

## 22. Combination with Mechanical Systems
The electrical side gives force or torque. To know how the device really moves, we need Newton's law as well. The table lists the pairs.

Every formula for linear motion becomes one for rotation if you replace each quantity by its partner. Note the units: angles in rad, speeds in rad/s, inertia in kg·m².

## 23. Dynamic Equations: Ideal Spring
The mass moves up and down forever, because the ideal spring only stores energy and gives it back. Watch the exchange: at the turning points the speed is zero and all energy is in the spring. In the middle the speed is highest and all energy is kinetic.

The frequency is $\omega_0 = \sqrt{k/m}$. A stiffer spring makes it faster, a heavier mass slower.

## 24. Dynamic Equations: Ideal Spring
The spring force grows with the distance from the rest position $x_0$ and acts back towards it. The stored energy is $\tfrac12 k(x - x_0)^2$. Nothing is lost, as in an ideal reactive element.

Which element? It depends on the analogy. If force corresponds to voltage and speed to current, then the mass is the inductor and the spring is a capacitor with $C = 1/k$. If force corresponds to current and speed to voltage, the spring is the inductor, as on this slide, and the mass is the capacitor. Both are valid, but do not mix them in one problem.

## 25. Dynamic Equations: Damping
A damper gives a force that is proportional to the speed and always against the motion. It turns mechanical energy into heat with the power $B v^2$, like $R i^2$ in a resistor.

The animation shows the result: each swing is smaller than the one before. With $\zeta = B/(2\sqrt{km})$:

- $\zeta < 1$: underdamped, it oscillates and overshoots
- $\zeta = 1$: critically damped, the fastest motion without overshoot
- $\zeta > 1$: overdamped, slow

A car's shock absorber is a damper of this kind.

## 26. Dynamic Equations: Inertia
Newton's law links force and acceleration. The mass stores kinetic energy $\tfrac12 m v^2$, as an inductor stores $\tfrac12 L i^2$. Neither the speed of a mass nor the current of an inductor can jump, because that would need infinite force or voltage.

The second derivative is written $\dfrac{d^2x}{dt^2}$; the $d^2t$ on the slide is a typing error.

## 27. Dynamic Equations: Mechanical Side
The magnetic force has four opponents: inertia, friction, spring and the external load. The equation holds at each moment.

Together with the electrical side we have a complete model: $v = Ri + d\lambda/dt$ for the coil, $f_{mech} = \tfrac12 i^2\,dL/dx$ for the conversion, and this equation for the motion. The three are coupled, because $L$ depends on $x$ and the force depends on $i^2$. They are nonlinear and are usually solved by simulation.

At steady state speed and acceleration are zero, and the magnetic force balances only the spring and the load.

In the figure the magnetic force pulls the mass to the right. The spring, the damper and the external force act to the left. Both spring and damper have one end on the mass, so they share the position $x$, and their forces add. This is why all terms stand on one side of the equation.

## 28. Mass, Spring and Damper, live
A force of 10 N is applied at $t = 0$ and the mass moves to the new rest position $x = F/k$. The grey curve is the full answer, the red one shows the time so far.

- Reduce $B$ to zero: the mass swings between 0 and twice the final value forever.
- Raise $B$ until $\zeta = 1$ (with $k = 16$ N/m and $m = 1$ kg this is 8 Ns/m): the overshoot disappears.

At the end the work of the force is $F^2/k$. Half is stored in the spring and the other half is lost in the damper, whatever the value of $B$ (as long as it is not zero). The same happens when a capacitor is charged through a resistor.

## 29. Complete Model: a Relay Closes
Everything from the last three lectures in one example, a 24 V relay. The three equations have no solution in closed form, so they are solved step by step. The figure shows the first 10 ms in slow motion.

- **Click 1:** the electrical side, with the motional voltage.
- **Click 2:** the conversion.
- **Click 3:** the mechanical side. The spring includes a preload that holds the armature open.
- **Click 4:** the result.

**Follow the current.** First it rises as in a fixed inductor (grey curve). When the magnetic force exceeds the 4 N of the spring, the armature starts to move. The gap closes, the inductance grows, and the motional voltage opposes the supply. In the bar below the picture it is the orange part. The current falls. When the armature hits the stop, the orange part disappears and the current rises again, now more slowly, because the inductance is five times larger.

Choose "Stuck open": the dip is gone. Reduce the supply to 15 V: the force stays below 4 N and the relay does not close.

The force in the closed position is 25 times larger than in the open position with the same current, 181 N instead of 7.2 N. Relay drivers use this: they reduce the current after closing to save power.

Data: $R = 20\ \Omega$, $N = 1000$, pole area 1 cm², moving mass 15 g, spring 500 N/m, damping 0.5 Ns/m, gap 2 mm plus 0.5 mm that always remains. The gap is counted positive when open, so the closing direction has the opposite sign to the $x$ of the previous slides. The iron is linear and the impact has no bounce. A real contact bounces a few times.

## 30. Try it: Multiply-Excited Torque
Choose the three machines of this lecture one after the other and check which terms of the torque remain. Then set $i_2 = 0$ and see which machine still gives torque: only the one with the salient rotor.

Drag the rotor to any angle and press "Release". The rotor swings towards a stable point of the torque curve, a zero crossing where the torque pulls back from both sides. The lower curve then shows the motion.

Under "More" there are a load torque and the damping. With a load torque the rotor stops a little beside the stable point. Raise the damping and compare with the mass and spring.

## 31. Bose's Active Suspension System
An ordinary car uses a passive spring and damper at each wheel. In this system a linear electromagnetic motor sits at each wheel and can push and pull within milliseconds. It lifts the wheel over a bump and holds the body level in a curve.

The motor can also work as a generator: when the road pushes the wheel up, part of the energy returns to the supply. The equation is the same as before, with a force that the controller can choose freely.

## 32. Bose Ride
The same idea in the seat of a truck. A sensor measures the motion of the cabin floor, and an actuator moves the seat in the opposite direction, so the driver stays almost at rest. A passive seat with a spring filters only fast vibrations and amplifies those near its own frequency $\sqrt{k/m}$; an active seat also removes the slow ones.

The photo shows driver seats with a suspension, not the Bose seat itself. The videos show the Bose seat and the comments of drivers.

## 33. How do satellites align themselves?
A satellite must point its antenna to the earth and its solar panels to the sun. In space there is no ground and no air to push against. How can it turn?

There are three answers on the next slides: throw something away, turn something inside, or push against the magnetic field of the earth.

## 34. How do satellites align themselves?
A thruster pushes gas out, and the reaction pushes the satellite. Two thrusters in opposite directions on opposite sides give a pure torque.

Thrusters are strong and work anywhere, but they use propellant. When it is gone, the satellite can no longer be controlled. So they are used for changing the orbit and only partly for pointing.

## 35. How do satellites align themselves?
A reaction wheel is a motor with a heavy wheel inside the satellite. When the motor accelerates the wheel in one direction, the satellite turns in the other, because the total angular momentum stays constant: $J_w\,\Delta\omega_w = -J_s\,\Delta\omega_s$.

It needs only electrical power and points very precisely. Three wheels cover three axes, and a fourth is often added as a spare. If an external torque acts for a long time in the same direction, the wheel reaches its highest speed and must be slowed down with thrusters or magnetic torquers.

## 36. How do satellites align themselves?
The earth is a large magnet, and a coil with current feels a torque in its field, exactly like the rotor coil in this lecture:

$$\vec T = \vec m \times \vec B, \qquad m = N I A$$

Example: $m = 0.5\ \mathrm{A\,m^2}$ in 40 µT gives at most 20 µN·m. That is very little, but there is almost no friction in space and there is plenty of time.

The device in the photo is a rod with a copper winding. An iron core inside such a rod increases the magnetic moment.

## 37. Torquer
This board for a small satellite carries two rods at a right angle. A third coil is needed for the third axis; it can be a flat air coil in the plane of the board.

The controller measures the field with a magnetometer and then chooses the three currents. One limit remains: the torque is always perpendicular to $\vec B$, so at any moment no torque is possible around the direction of the field itself. As the satellite moves along its orbit, this direction changes, and over time all axes can be controlled.

## 38. Torquer
In a small satellite like this one the torquer coils can be placed along the walls. A large area $A$ gives a large magnetic moment with little copper and little power.

A torquer uses no propellant and has no moving part, so it is reliable. Because it needs the field of the earth, it works in low orbits and becomes weak far away, where the field is small. It is often combined with reaction wheels.
