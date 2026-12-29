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

## 8. Multiply-Excited Systems
With both coils excited there are two magnets, one fixed and one that can turn. In addition to the reluctance torques, the two fields try to line up. This alignment torque depends on both currents: reverse one of them and it changes sign, reverse both and it stays.

The dots mark the terminals where a current produces flux in the same sense when the coils are aligned. The angle $\theta$ is measured from the stator axis to the rotor axis. Look at the terminals of coil 2: the drawn direction of $i_2$ enters the dot at the bottom, so for the usual sign convention count $v_2$ positive at that terminal.

## 9. Multiply-Excited Systems
The model is the same lossless box as before, now with two electrical terminals. Each brings in energy $i\,d\lambda$, and mechanical energy leaves through $T\,d\theta$:

$$dW_{mag} = i_1 d\lambda_1 + i_2 d\lambda_2 - T\,d\theta$$

The state is described by three variables, $\lambda_1$, $\lambda_2$ and $\theta$. The torque follows as before, by comparing with the partial derivatives of $W_{mag}$. With currents as variables, use the co-energy.

## 10. Mutual Inductance
Coil 1 makes flux, and part of it passes through coil 2. The linkage of coil 2 is $\lambda_2 = L_{22} i_2 + M i_1$. Its terminal voltage is the resistive drop plus $d\lambda_2/dt$, which gives the equation on the slide.

This form holds for a fixed position. If the coils move, $L_{22}$ and $M$ change with time and two more terms appear, for example $i_1\,\frac{dM}{d\theta}\,\omega$. That term is the voltage of a generator.

The sign of $M$ depends on the winding sense: it is positive when both currents enter the dots.

## 11. Try it: Coupled Coils
Set $i_1$ and $i_2$ and watch the three parts of the stored energy. The term $M i_1 i_2$ is positive when both currents enter the dots and negative when one of them is reversed.

Raise the coupling $k$. With $k = 1$ all flux is common and $M = \sqrt{L_1 L_2}$. Series aiding gives $L_1 + L_2 + 2M$, series opposing $L_1 + L_2 - 2M$. The difference of these two measurements is $4M$, which is a simple way to measure $M$.

## 12. What is the stored energy in coil1?
The first line is a trap. $\tfrac12 L i^2$ was derived for a coil that is alone. Here the flux linkage of coil 1 is $\lambda_1 = L_{11} i_1 + M i_2$, so the current of coil 2 also changes the energy that enters through the terminals of coil 1.

The correct statement is $dW_{mag1} = i_1\,d\lambda_1 = i_1(L_{11}\,di_1 + M\,di_2)$ for a fixed rotor. It cannot be integrated without knowing how $i_2$ changes, so "the energy of coil 1" alone is not a useful quantity. Only the total is.

## 13. Total stored energy (coil1+coil2)?
Add both inputs and bring the currents up one after the other, with the rotor fixed.

1. Raise $i_1$ with $i_2 = 0$: the energy is $\tfrac12 L_{11} i_1^2$.
2. Raise $i_2$ with $i_1$ constant: coil 2 receives $\tfrac12 L_{22} i_2^2$, and coil 1 receives $i_1 M\,di_2$, in total $M i_1 i_2$.

The sum is the formula on the slide. The order does not matter, because the field stores energy and forgets how it was built up. Note that the mutual term has no factor $\tfrac12$.

## 14. Stored Energy in Matrix Form
The matrix form says the same in a compact way. Multiply it out: the two off-diagonal elements give $\tfrac12 M i_1 i_2$ each, together $M i_1 i_2$.

The advantage appears with more coils. A three-phase machine with a rotor winding has four coils and a $4 \times 4$ matrix, and the formula stays the same. The matrix is symmetrical, because $M_{12} = M_{21}$.

The example behind the link moves a tiny device inside the eye with the fields of several coils outside. Several currents together control force and direction.

## 15. Torque in Multiply Excited Systems
Take the derivative of the co-energy at constant currents. In a linear system it equals the stored energy, so

$$T = \tfrac12 i_1^2 \frac{dL_{11}}{d\theta} + \tfrac12 i_2^2 \frac{dL_{22}}{d\theta} + i_1 i_2 \frac{dM}{d\theta}$$

The first two terms are reluctance torque: they need saliency and do not depend on the sign of the currents. The third is the alignment torque between two magnets: it needs both currents and changes sign with either of them.

Most electrical machines use the third term. Reluctance machines use only the first.

## 16. Cylindrical Rotor, Cylindrical Stator
$L_{11}$ and $L_{22}$ are constant, so only the mutual term remains. $M$ is largest when the coils are aligned and zero at 90°, in the ideal case $M = M_0\cos\theta$. Then

$$T = -M_0\, i_1 i_2 \sin\theta$$

With positive currents the torque pulls back to $\theta = 0$. It is largest at $90^\circ$, where the coils have no mutual inductance but its rate of change is highest. This is the model of a synchronous machine with a round rotor.

## 17. Cylindrical Rotor, Salient Stator
The stator has poles, so $L_{22}$ depends on the angle and adds a reluctance term from coil 2. $L_{11}$ is constant, because the rotor is round.

With $L_{22} = L_a + L_b\cos 2\theta$ and $M = M_0\cos\theta$:

$$T = -L_b\, i_2^2 \sin 2\theta - M_0\, i_1 i_2 \sin\theta$$

The reluctance term repeats twice per turn, the mutual term once. A dc machine has this shape: poles on the stator and a round rotor.

## 18. Salient Rotor, Cylindrical Stator
Now the rotor has the poles. $L_{11}$ changes with the angle and $L_{22}$ is constant, so the reluctance term comes from the stator current.

Hydroelectric generators have this shape. Their rotor with field winding and salient poles turns inside a round stator. Even if the field current is lost, the reluctance term still gives some torque. EE362 returns to this under salient pole synchronous machines.

## 19. Combination with Mechanical Systems
The electrical side gives force or torque. To know how the device really moves, we need Newton's law as well. The table lists the pairs.

Every formula for linear motion becomes one for rotation if you replace each quantity by its partner. Note the units: angles in rad, speeds in rad/s, inertia in kg·m².

## 20. Dynamic Equations: Ideal Spring
The mass moves up and down forever, because the ideal spring only stores energy and gives it back. Watch the exchange: at the turning points the speed is zero and all energy is in the spring. In the middle the speed is highest and all energy is kinetic.

The frequency is $\omega_0 = \sqrt{k/m}$. A stiffer spring makes it faster, a heavier mass slower.

## 21. Dynamic Equations: Ideal Spring
The spring force grows with the distance from the rest position $x_0$ and acts back towards it. The stored energy is $\tfrac12 k(x - x_0)^2$. Nothing is lost, as in an ideal reactive element.

Which element? It depends on the analogy. If force corresponds to voltage and speed to current, then the mass is the inductor and the spring is a capacitor with $C = 1/k$. If force corresponds to current and speed to voltage, the spring is the inductor, as on this slide, and the mass is the capacitor. Both are valid, but do not mix them in one problem.

## 22. Dynamic Equations: Damping
A damper gives a force that is proportional to the speed and always against the motion. It turns mechanical energy into heat with the power $B v^2$, like $R i^2$ in a resistor.

The animation shows the result: each swing is smaller than the one before. With $\zeta = B/(2\sqrt{km})$:

- $\zeta < 1$: underdamped, it oscillates and overshoots
- $\zeta = 1$: critically damped, the fastest motion without overshoot
- $\zeta > 1$: overdamped, slow

A car's shock absorber is a damper of this kind.

## 23. Dynamic Equations: Inertia
Newton's law links force and acceleration. The mass stores kinetic energy $\tfrac12 m v^2$, as an inductor stores $\tfrac12 L i^2$. Neither the speed of a mass nor the current of an inductor can jump, because that would need infinite force or voltage.

The second derivative is written $\dfrac{d^2x}{dt^2}$; the $d^2t$ on the slide is a typing error.

## 24. Dynamic Equations: Mechanical Side
The magnetic force has four opponents: inertia, friction, spring and the external load. The equation holds at each moment.

Together with the electrical side we have a complete model: $v = Ri + d\lambda/dt$ for the coil, $f_{mech} = \tfrac12 i^2\,dL/dx$ for the conversion, and this equation for the motion. The three are coupled, because $L$ depends on $x$ and the force depends on $i^2$. They are nonlinear and are usually solved by simulation.

At steady state speed and acceleration are zero, and the magnetic force balances only the spring and the load.

## 25. Mass, Spring and Damper, live
A force of 10 N is applied at $t = 0$ and the mass moves to the new rest position $x = F/k$. The grey curve is the full answer, the red one shows the time so far.

- Reduce $B$ to zero: the mass swings between 0 and twice the final value forever.
- Raise $B$ until $\zeta = 1$ (with $k = 16$ N/m and $m = 1$ kg this is 8 Ns/m): the overshoot disappears.

At the end the work of the force is $F^2/k$. Half is stored in the spring and the other half is lost in the damper, whatever the value of $B$ (as long as it is not zero). The same happens when a capacitor is charged through a resistor.

## 26. Try it: Multiply-Excited Torque
Choose the three machines of this lecture one after the other and check which terms of the torque remain. Then set $i_2 = 0$ and see which machine still gives torque: only the one with the salient rotor.

Press "Release". The rotor swings towards a stable point of the torque curve, a zero crossing where the torque pulls back from both sides. With a load torque it stops a little beside it. Raise the damping and compare with the previous slide.

## 27. Bose's Active Suspension System
An ordinary car uses a passive spring and damper at each wheel. In this system a linear electromagnetic motor sits at each wheel and can push and pull within milliseconds. It lifts the wheel over a bump and holds the body level in a curve.

The motor can also work as a generator: when the road pushes the wheel up, part of the energy returns to the supply. The equation is the same as before, with a force that the controller can choose freely.

## 28. Bose Ride
The same idea in the seat of a truck. A sensor measures the motion of the cabin floor, and an actuator moves the seat in the opposite direction, so the driver stays almost at rest. A passive seat with a spring filters only fast vibrations and amplifies those near its own frequency $\sqrt{k/m}$; an active seat also removes the slow ones.

The picture is no longer online. The videos show the seat and the comments of drivers.

## 29. How do satellites align themselves?
A satellite must point its antenna to the earth and its solar panels to the sun. In space there is no ground and no air to push against. How can it turn?

There are three answers on the next slides: throw something away, turn something inside, or push against the magnetic field of the earth.

## 30. How do satellites align themselves?
A thruster pushes gas out, and the reaction pushes the satellite. Two thrusters in opposite directions on opposite sides give a pure torque.

Thrusters are strong and work anywhere, but they use propellant. When it is gone, the satellite can no longer be controlled. So they are used for changing the orbit and only partly for pointing.

## 31. How do satellites align themselves?
A reaction wheel is a motor with a heavy wheel inside the satellite. When the motor accelerates the wheel in one direction, the satellite turns in the other, because the total angular momentum stays constant: $J_w\,\Delta\omega_w = -J_s\,\Delta\omega_s$.

It needs only electrical power and points very precisely. Three wheels cover three axes, and a fourth is often added as a spare. If an external torque acts for a long time in the same direction, the wheel reaches its highest speed and must be slowed down with thrusters or magnetic torquers.

## 32. How do satellites align themselves?
The earth is a large magnet, and a coil with current feels a torque in its field, exactly like the rotor coil in this lecture:

$$\vec T = \vec m \times \vec B, \qquad m = N I A$$

Example: $m = 0.5\ \mathrm{A\,m^2}$ in 40 µT gives at most 20 µN·m. That is very little, but there is almost no friction in space and there is plenty of time.

The device in the photo is a rod with a copper winding. An iron core inside such a rod increases the magnetic moment.

## 33. Torquer
This board for a small satellite carries two rods at a right angle. A third coil is needed for the third axis; it can be a flat air coil in the plane of the board.

The controller measures the field with a magnetometer and then chooses the three currents. One limit remains: the torque is always perpendicular to $\vec B$, so at any moment no torque is possible around the direction of the field itself. As the satellite moves along its orbit, this direction changes, and over time all axes can be controlled.

## 34. Torquer
In a small satellite like this one the torquer coils can be placed along the walls. A large area $A$ gives a large magnetic moment with little copper and little power.

A torquer uses no propellant and has no moving part, so it is reliable. Because it needs the field of the earth, it works in low orbits and becomes weak far away, where the field is small. It is often combined with reaction wheels.
