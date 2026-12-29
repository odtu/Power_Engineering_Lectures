## 2. Review
These are the two force formulas for a linear system with one coil. The first holds the flux constant and uses the reluctance, the second holds the current constant and uses the inductance. They give the same force, always towards smaller $\mathcal R$ and larger $L$.

**The figure** shows a relay with the gap $x$ and its inductance for 500 turns and 4 cm². At 1.5 mm the inductance is 42 mH and the slope is $-28$ mH/mm, which is $-28$ H/m. With 1 A the force is $\tfrac12\cdot 1^2\cdot 28 = 14$ N. The minus sign means towards a smaller gap.

The heading says rotational, but $F$ and $x$ belong to linear motion. The rotational form follows on the next slide.

## 3. Review
For rotation, replace $F$ by $T$ and $x$ by $\theta$ in radians. Torque acts in the direction in which inductance rises.

**The figure** shows an iron bar between two poles. The inductance is largest at $\theta = 0$, where the gap is smallest, and it repeats after $180°$. At $\theta = 40°$ the slope is $-39$ mH/rad, so the torque turns the bar back to $\theta = 0$.

This is reluctance torque: it exists with only one excited coil and needs an inductance that changes with angle. It depends on $I^2$, so the direction of the current has no influence.

## 4. What is the torque in the following systems?
Two coils are given, one on the stator (1) and one on the rotor (2). If only one of them is excited, the formula for one coil applies: $T = \tfrac12 i^2\,dL/d\theta$ with the self inductance of the excited coil.

So the question for each machine is: does the inductance of the excited coil change when the rotor turns? Look at the path of its flux through the air gap.

## 5. What is the torque?
Neither coil alone gives torque.

- a) Coil 1 excited: the rotor is round, so the gap seen by the stator coil is the same for every $\theta$. $L_{11}$ is constant and $T = 0$.
- b) Coil 2 excited: the coil turns with the rotor, but the stator is round, so the gap is again constant. $L_{22}$ is constant and $T = 0$.

The slots of the real machine are neglected here.

## 6. What is the torque?
Only the rotor coil gives torque.

- a) Coil 1 excited: the stator poles do not move and the round rotor always fills the space between them in the same way. $L_{11}$ is constant and $T=0$.
- b) Coil 2 excited: the flux of the rotor coil finds a short gap when its axis points to the stator poles and a long gap when it points between them. $L_{22}$ changes with $\theta$, and $T = \tfrac12i_2^2\,dL_{22}/d\theta$ pulls the coil axis to the poles.

Remember the rule: the inductance of a coil varies if the *other* part is salient.

## 7. What is the torque?
Now only the stator coil gives torque.

- a) Coil 1 excited: the reluctance is small when the rotor poles face the stator axis and large when they stand across. $L_{11}$ varies and $T = \tfrac12 i_1^2\,dL_{11}/d\theta$.
- b) Coil 2 excited: the coil turns together with the salient rotor and always sees the same round stator. $L_{22}$ is constant and $T=0$.

This is the reluctance motor of the previous lecture. The torque repeats twice per turn.

## 8. Multiply-Excited Systems
With both coils excited, a new torque appears that depends on both currents, because the flux of one coil links the other.

The dots tell how the fluxes combine. $i_1$ enters the dotted end of winding 1 and drives flux up the left limb and down through the rotor. $i_2$ enters the dotted end of winding 2 and also drives flux down through the rotor at $\theta = 0$. The two fluxes add, so $M$ is positive at $\theta = 0$.

$T_f$ is drawn in the direction of positive $\theta$. If both currents are positive, the calculated torque is negative and turns the rotor back to $\theta = 0$, where the two fields are aligned.

## 9. Multiply-Excited Systems
There are now two electrical terminals and one mechanical terminal. The figure shows them on the device: coil 1 on the core, coil 2 on the rotor, and the shaft with the torque $T_{fld}$ and the angle $\theta$. The energy balance contains one electrical term for each winding:

$$i_1\,d\lambda_1 + i_2\,d\lambda_2 = dW_{fld} + T_{fld}\,d\theta$$

The state of the system is fixed by three variables, for example $\lambda_1, \lambda_2, \theta$ or $i_1, i_2, \theta$. With the currents as variables, the torque is the derivative of the coenergy at constant currents.

$T_{fld}$ is counted positive in the direction of $\theta$. Its real direction follows from the currents and the position.

## 10. Mutual Inductance
The current $I_1$ creates the field $B_1$. A part of this flux, $\Phi_{21}$, passes through coil 2. The mutual inductance is $M = N_2\Phi_{21}/I_1$, and the same value is found when the roles are exchanged.

The voltage equation of coil 2 without resistance is

$$v_2 = \frac{d\lambda_2}{dt} = L_{22}\frac{di_2}{dt} + M\frac{di_1}{dt}$$

if the inductances are constant. If coil 2 moves, $M$ depends on the position and the term $i_1\,\frac{dM}{d\theta}\,\omega$ must be added. That term is the speed voltage of a machine.

## 11. Try it: Coupled Coils
The bars show the three parts of the stored energy: $\tfrac12L_1i_1^2$, $\tfrac12L_2i_2^2$ and $Mi_1i_2$. The first two are always positive. The third one changes its sign with the direction of one current.

Reverse $i_2$ and see the fluxes oppose each other: the total energy falls. Increase the coupling factor $k$ and note $M = k\sqrt{L_1L_2}$. In series, the total inductance is $L_1 + L_2 + 2M$ when the fluxes aid and $L_1 + L_2 - 2M$ when they oppose.

## 12. What is the stored energy in coil1?
$\tfrac12L_{11}i_1^2$ is not the energy supplied through coil 1, because the flux linkage of coil 1 also contains flux of coil 2.

- Click 2: the energy supplied through terminal 1 is $i_1\,d\lambda_1$.
- Click 3: with $\lambda_1 = L_{11}i_1 + L_{12}i_2$ and fixed rotor, $d\lambda_1 = L_{11}di_1 + L_{12}di_2$.

A change of $i_2$ alone therefore makes coil 1 exchange energy, even if $i_1$ is constant. Splitting the energy between the coils is not meaningful. Only the total is.

The figure shows the two parts. The red flux is created by $i_1$. A part of it leaks across the window and does not reach coil 2. The blue flux is created by $i_2$ and also passes through coil 1. Both currents drive flux in the same direction here, so $M$ is positive.

## 13. Total stored energy (coil1+coil2)?
Add the contributions of both terminals. With $L_{12} = L_{21} = M$ and the rotor held still:

$$dW = L_{11}i_1di_1 + L_{22}i_2di_2 + M(i_1di_2 + i_2di_1)$$

The last bracket is $d(i_1i_2)$, so the integral is $\tfrac12L_{11}i_1^2 + \tfrac12L_{22}i_2^2 + Mi_1i_2$. The result does not depend on the order in which the currents are raised.

The figure follows one order, with $L_{11} = 40$ mH, $L_{22} = 30$ mH, $M = 20$ mH and no resistance.

- 0 to 10 ms: $i_1$ rises to 5 A while $i_2=0$. Coil 1 takes $\tfrac12L_{11}i_1^2 = 0.5$ J.
- 10 to 20 ms: $i_2$ rises to 4 A while $i_1$ stays constant. Coil 2 takes $\tfrac12L_{22}i_2^2 = 0.24$ J. The changing flux of coil 2 induces a voltage in coil 1, so its source also delivers power, $i_1M\,di_2/dt = 40$ W. In 10 ms this gives $Mi_1i_2 = 0.4$ J.

Together 1.14 J. Reverse $i_2$ and the mutual part becomes negative: coil 1 gives 0.4 J back and only 0.34 J remain.

## 14. Stored Energy in Matrix Form
Click 1: multiplying out the matrix product gives exactly the three terms of the previous slide. The off-diagonal element $M$ appears twice, and the factor ½ cancels this.

Click 2: with $n$ coils, $\mathbf L$ is an $n\times n$ symmetric matrix and $\mathbf I$ is the column of currents. $\mathbf I_t$ is its transpose. A three-phase machine with a field winding has a $4\times4$ matrix.

The linked videos show an application: several coils around the patient create a field whose size and direction can be chosen, and this field moves a small magnetic tool without contact.

## 15. Torque in Multiply Excited Sytems
Click 1: in a linear system energy and coenergy are equal, and the torque is the derivative of the coenergy at constant currents. Each inductance contributes its own slope. The figure shows one small machine for each term. In all three the rotor is turned clockwise out of the aligned position, and the torque turns it back.

- **Coil 1 alone:** $L_{11}$ changes because the rotor is salient. The stator field pulls the iron of the rotor into line. The rotor needs no current.
- **Coil 2 alone:** $L_{22}$ changes because the stator is salient. The rotor field looks for the short way through the stator poles.
- **Both coils:** both parts are round, so only $M$ changes. The two fields (red and blue arrow) turn towards each other. This term changes sign with either current.

Click 2 is the same in matrix form. Usual mistake: writing a factor ½ in front of the mutual term. It has none, because $M$ appears twice in the matrix.

## 16. Torque in Multiply Excited Systems: Derivation
The torque follows from the energy balance of the block diagram: electrical energy = magnetic energy + mechanical energy.

- Click 1: the currents are held constant, so only the inductances change and $d\boldsymbol\lambda = d\mathbf L\,\mathbf I$. The sources deliver $i_1d\lambda_1 + i_2d\lambda_2$.
- Click 2: the stored energy is $\tfrac12\mathbf I_t\mathbf L\mathbf I$. With constant currents it changes by half of what the sources deliver.
- Click 3: the other half remains for the motion.
- Click 4: divide by $d\theta$. Written out for two coils, this gives the three terms of the previous slide. $M$ stands twice in the matrix, so the factor ½ disappears in its term.

The stored energy rises at the same time as the machine does work, so the often used sentence "the system minimizes the stored energy" holds only at constant flux linkage. At constant current the system goes towards the largest energy (coenergy). The torque at an instant does not depend on this choice, because it depends only on the currents and the position. Losses are outside the box, and the iron is linear.

## 17. Cylindrical Rotor, Cylindrical Stator
Both self inductances are constant because both surfaces are round. Only the mutual term remains.

With sinusoidal windings $M = M_{max}\cos\theta$, so

$$T = -i_1i_2M_{max}\sin\theta$$

The torque is zero when the axes are aligned and largest at $90^\circ$. The minus sign means that the rotor is pulled back to alignment. This is the model of the cylindrical rotor synchronous machine, where $\theta$ becomes the load angle.

Click 1: the curves are calculated for $i_1 = 4$ A, $i_2 = 5$ A and $M_{max} = 100$ mH. The largest torque is $4\cdot5\cdot0.1 = 2$ Nm. $L_{11}$ and $L_{22}$ are flat lines, so their slopes contribute nothing, although they are larger than $M$. Only the slope counts.

## 18. Cylindrical Rotor, Salient Stator
Stator poles are salient, so the inductance of the rotor coil, $L_{22}$, changes with angle and adds a reluctance torque. $L_{11}$ stays constant because the stator coil sees a round rotor.

With $L_{22} = L_0 + L_2\cos2\theta$ and $M = M_{max}\cos\theta$:

$$T = -i_2^2L_2\sin2\theta - i_1i_2M_{max}\sin\theta$$

The dc machine has this shape: the field winding is on salient stator poles and the armature is on a round rotor.

Click 1: same currents and $M$ as before, with $L_{22} = 200 + 40\cos2\theta$ mH. The reluctance part has the amplitude $i_2^2L_2 = 25\cdot0.04 = 1$ Nm and two periods per turn. The sum reaches 2.6 Nm at $60^\circ$ instead of 2 Nm at $90^\circ$.

## 19. Salient Rotor, Cylindrical Stator
Here the rotor is salient, so $L_{11}$ of the stator coil varies while $L_{22}$ stays constant:

$$T = -i_1^2L_2\sin2\theta - i_1i_2M_{max}\sin\theta$$

This is the salient pole synchronous machine used in hydro power plants. The first part, the reluctance torque, exists even without rotor current. Between $0$ and $90^\circ$ both parts have the same sign and add. Between $90^\circ$ and $180^\circ$ they oppose each other.

Click 1: now $L_{11} = 250 + 40\cos2\theta$ mH and $i_1 = 4$ A, so the reluctance part is $16\cdot0.04 = 0.64$ Nm. The sum has its maximum of 2.3 Nm at $66^\circ$. In both salient cases the maximum lies before $90^\circ$ and the curve is steeper around $\theta = 0$.

## 20. Try it: Multiply-Excited Torque
Choose the rotor and stator shapes and compare the curves with the last three slides.

- Round and round: only $M$ varies, one sine wave per turn.
- Salient stator: $L_{22}$ varies. Set $i_1 = 0$ and the torque of coil 2 alone remains.
- Salient rotor: $L_{11}$ varies. Set $i_2=0$ and the torque of coil 1 alone remains.

Release the rotor: it swings around the stable position and stops there because of the damping. More damping stops the oscillation sooner.

## 21. Combination with Mechanical Systems
Each linear quantity has a rotational partner, and all equations keep their form. Position corresponds to angle, force to torque, mass to inertia.

The unit of angular velocity is rad/s. Power is $Fv$ or $T\omega$, kinetic energy is $\tfrac12mv^2$ or $\tfrac12J\omega^2$. For a wheel or drum of radius $r$, the two worlds connect through $v = \omega r$ and $T = Fr$.

## 22. Dynamic Equations: Ideal Spring
A spring produces a force proportional to its extension from the rest position $x_0$. It stores $\tfrac12k(x-x_0)^2$ and gives everything back, so an ideal spring with a mass oscillates for ever at $\omega = \sqrt{k/m}$.

The comparison with an inductor uses force as current and velocity as voltage: an inductor has $i = \frac1L\int v\,dt$, a spring has $F = k\int v\,dt$. Both store energy without loss. In this analogy, a mass corresponds to a capacitor.

## 23. Dynamic Equations: Damping
A damper produces a force proportional to velocity and turns mechanical energy into heat at the rate $Bv^2$. It plays the role of a resistance.

For a mass with spring and damper, the damping ratio $\zeta = B/(2\sqrt{km})$ decides the behaviour:

- $\zeta < 1$, underdamped: it oscillates with falling amplitude, as in the animation.
- $\zeta = 1$, critically damped: fastest return without overshoot.
- $\zeta > 1$, overdamped: slow return without oscillation.

A worn shock absorber has too small $B$, so the wheel keeps bouncing. The RLC circuit has the same equation.

## 24. Dynamic Equations: Inertia
Force is mass times acceleration, and acceleration is the first derivative of velocity or the second derivative of position. The denominator should read $dt^2$: $F = m\,d^2x/dt^2$.

The mass stores kinetic energy $\tfrac12mv^2$. Its velocity cannot jump, just as a capacitor voltage or an inductor current cannot jump. For rotation use $T = J\,d^2\theta/dt^2$.

The figure shows a mass of 2 kg with a force of 4 N during one second. The acceleration is 2 m/s², so the velocity rises to 2 m/s and stays there when the force ends. The position follows a parabola during the pulse and a straight line afterwards.

## 25. Dynamic Equations: Mechanical Side
The electromagnetic force must balance four parts at every instant: acceleration of the mass, friction, the spring, and the external load.

$$f_{mech} = M\frac{d^2x}{dt^2} + B\frac{dx}{dt} + k(x-x_0) + f_{external}$$

The magnetic force itself depends on current and position, $f = \tfrac12i^2\,dL/dx$, and the movement induces a voltage in the coil. Electrical and mechanical equations are therefore coupled and must be solved together, usually by numerical simulation.

In steady state at rest, all derivatives vanish and the magnetic force equals spring plus load.

In the figure the magnet pulls the block to the right by $f_{mech}$. Spring, damper and load pull to the left. What remains accelerates the mass $M$. Friction on the floor belongs to $B$.

## 26. Mass, Spring and Damper, live
Start with $B = 0$ in "Release": the energy moves between spring and mass and the oscillation never ends. Raise $B$ slowly. The oscillation decays faster and disappears at a damping ratio of 1. With $M = 1$ kg and $k = 9$ N/m this happens at $B = 2\sqrt{kM} = 6$ Ns/m.

A larger mass makes the movement slower, a stiffer spring makes it faster. With "Constant force" the final position is $x = f/k$. $M$ and $B$ only change how the mass gets there.

## 27. Electrical and Mechanical Side Together: a Relay Closes
The two sides are coupled. The current produces the force, and the motion changes the inductance.

- Click 1: the product rule gives two parts. $L\,di/dt$ exists in every inductor. The last term exists only while the part moves. It is the speed voltage, the same effect as the back emf of a motor.
- Click 2: the magnetic force must accelerate the mass and overcome friction, the spring and its preload $F_0$. Compared with the previous slides, the preload takes the place of the external force.
- Click 3: the equations were solved step by step for a 24 V relay with 48 Ω. The current first rises as in a normal RL circuit. At 1.8 ms the force exceeds the preload of 1.5 N and the part begins to move. The speed voltage grows and pushes the current down. At 8.1 ms the part hits the stop. The speed voltage disappears at once and the current rises again, now slowly, because $L$ is six times larger.

The dip shows from outside that the relay has really closed. Drives of valves and contactors use it to detect the end of the stroke. The force axis is cut at 24 N. In the closed position the force ends at 171 N, far above the spring force of 3.1 N, so a much smaller holding current is enough.

Data: 2000 turns, 1 cm², $L$ from 105 mH to 628 mH, stroke 2 mm, moving mass 20 g, $k = 800$ N/m, $B = 1$ Ns/m. Saturation, eddy currents and the bouncing of the part are neglected.

## 28. Bose's Active Suspension System
A normal suspension is a spring and a damper with fixed values, so it is a compromise between comfort and control. The active system places a linear electromagnetic motor at each wheel. Sensors and a controller set the force at every moment.

The motor can push and pull. It lifts the wheel over a bump and presses it into a hole while the body stays level. When it brakes the movement it works as a generator and returns part of the energy.

## 29. Bose Ride
The same idea applied to a truck seat: an electromagnetic actuator under the seat cancels the vibration of the cabin. Sensors measure the movement, and the controller drives the actuator in the opposite direction. The photo shows driver seats with a suspension, not the Bose seat itself; the videos show that one.

In the equation of motion, the control replaces the fixed $k$ and $B$ by a force that depends on the measured signals.

## 30. Summary
- The torque pulls the fields towards alignment. At constant flux linkages this reduces the stored energy. At constant currents it increases the coenergy.
- $T = \tfrac12i_1^2\frac{dL_{11}}{d\theta} + \tfrac12i_2^2\frac{dL_{22}}{d\theta} + i_1i_2\frac{dM}{d\theta}$. The parts may have the same or opposite signs, depending on angle and current directions.
- The mechanical side answers with its mass, damping and stiffness, and its movement feeds back into the electrical equations through the induced voltage.
