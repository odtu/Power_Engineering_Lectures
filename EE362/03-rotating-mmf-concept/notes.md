## 2. Induction in a Coil
Faraday's law $e = d\lambda/dt$ covers all three cases. Only the reason for the change of flux linkage differs.

- Click 2: coil and field stand still, the current changes. This is the transformer.
- Click 3: a conductor moves through a constant field, $e = (\vec v\times\vec B)\cdot\vec l$. Example: the bar on two rails.
- Click 4: a coil turns in a field, or a magnet turns inside a coil. The angle between $\vec B$ and the area changes, $\lambda = NBA\cos\omega t$, and the voltage is $NBA\,\omega\sin\omega t$. This is the generator.

The figure shows the three cases with their formulas.

- Transformer: nothing moves, $\Phi(t)$ comes from an alternating current.
- Bar on rails: the area of the loop grows by $l\,v\,dt$, so $d\Phi = Bl\,v\,dt$ and $e = Blv$. With the field into the page and the bar moving to the right, the voltage drives current upwards in the bar.
- Generator: the area vector $A$ of the coil turns away from the field. Upper conductor: it moves to the left and down, so $\vec v\times\vec B$ points out of the page (dot). The voltage is zero when the coil faces the field ($\omega t = 0$, largest flux) and largest when the flux is zero.

The sign of $e$ depends on the reference direction. The formulas use the generator direction.

## 3. Example in an Electric Machine
Click 1: a synchronous machine with a two-pole rotor. The rotor winding carries dc: out of the page on the left, into the page on the right. By the right-hand rule its field points up, so the north pole is at the top.

The stator has three coils in six slots, displaced by $120^\circ$. The rotor turns anticlockwise. Seen from the field, the conductor at the top moves to the right, so $\vec v\times\vec B$ points out of the page: the dot. Phase a is under the pole centre and has its maximum. The other two phases have half the value and the opposite sign, and their marks show this.

## 4. WHY 3 PHASE? (but not 2 or 5?)
Three sine waves of equal amplitude are displaced by $120^\circ$, so their sum is zero at every instant. The three currents need no return wire if the load is balanced.

- One phase gives pulsating power and no rotating field.
- Two phases at $90^\circ$ give constant power and a rotating field, but their sum is not zero, so the return wire carries $\sqrt2$ times the phase current.
- Five phases also work, but they need more wires, terminals and switches for little gain.

Three is the smallest number that offers all advantages.

## 5. WHY 3 PHASE? (but not 2 or 5?)
While watching, look for three points: how the power of three phases adds to a constant, how much conductor material is saved compared with single phase, and how the currents create a rotating field. The next slides treat each of them.

## 6. WHY 3-PHASE?
- More power per wire: six wires in three single-phase circuits carry the same power as three wires in a balanced three-phase system, because the return currents cancel.
- Click 1: each phase power pulsates at twice the supply frequency, but the pulsations are displaced and their sum is constant: $p = 3V_{ph}I_{ph}\cos\varphi$. A three-phase motor therefore has a smooth torque.
- Click 2: three displaced windings with three displaced currents create a field that rotates. This is the subject of the course.

The upper drawing compares the same three loads. In the single-phase circuits every current needs its own return wire. In the three-phase circuit the three currents meet in the star point and their sum is zero, so the return wires can be left out. With the same current, voltage and wire size, half of the conductor is enough and the wire loss is also half.

The lower graph is calculated for $\cos\varphi = 0.9$. Each phase power is $V_{ph}I_{ph}[\cos\varphi + \cos(2\omega t - \varphi - \dots)]$. The pulsating parts of the three phases are displaced by $240^\circ$ and cancel. The sum is $3\cdot0.9 = 2.7$ times $V_{ph}I_{ph}$ at every instant.

## 7. Try it: Three-Phase Power
Look at the lower graph. The three phase powers pulsate between zero (or slightly below) and their maximum, but the total is a straight line equal to the average power.

Unbalance one phase with its load slider: the total begins to pulsate at twice the supply frequency and the neutral conductor carries current. Change the power factor: with balanced load the total stays constant, only its value changes. Exchange the sequence from abc to acb. For a motor, this reverses the direction of rotation.

## 8. Rotating Magnetic Field !!
A magnetic field of constant size whose direction turns in space, although no part of the winding moves. The current in each coil only changes with time.

The two videos show simple motors built on this idea. A conducting can or disc in a rotating field has currents induced in it and is dragged along. This is an induction motor.

## 9. Single Phase AC: A time varying signal
A rotating vector of length 1 has the vertical component $\sin\omega t$. Drawn against time it gives the sine wave. This is the idea of a phasor.

Note the horizontal axis: it is time, at one fixed place. In the following slides the horizontal axis is position around the air gap at one fixed moment. Most confusion about rotating fields comes from mixing these two pictures.

## 10. MMF created by a single coil
One coil with direct current: out of the page at the top, into the page at the bottom. The flux crosses the rotor from left to right, so the axis $\theta = 0$ of the coil points to the right.

Apply Ampère's law to a flux line: it encloses $Ni$ and crosses the gap twice, so each gap gets $Ni/2$. The MMF is therefore a rectangular wave: $+Ni/2$ on the right half, $-Ni/2$ on the left half. It changes only where it passes a conductor.

Its fundamental is $\frac4\pi\frac{Ni}2\cos\theta = F_m\cos\theta$. Real windings are distributed over several slots so that the MMF comes close to this cosine. From here on only the fundamental counts.

## 11. MMF created by a single coil: Derivation
The iron is ideal ($\mu\to\infty$), so $H$ exists only in the two air gaps. A closed flux line encloses the current $Ni$ and crosses the gap twice. By symmetry each gap takes half.

- Click 1: the MMF is $+Ni/2$ over one half of the circumference and $-Ni/2$ over the other half. The Fourier series of this rectangle contains only odd harmonics, and harmonic $n$ has the amplitude $1/n$ of the fundamental.
- Click 2: the fundamental is $4/\pi = 1.27$ times higher than the rectangle.
- Click 3: $100\cdot10/2 = 500$ A, times 1.273 is 637 A. The flux density of the fundamental is $4\pi10^{-7}\cdot637/0.001 = 0.80$ T. This is a normal value for a machine, and it shows why the air gap must be small.

The dashed curve is the sum of the first three terms. It already resembles the rectangle.

The lecture continues with the fundamental only. The harmonics are real, however: they produce extra losses, noise and torque ripple. Three phases, a distributed winding and shortened coils reduce them. This follows in the next lecture.

## 12. What happens if the coil is excited with AC?
With alternating current the shape in space stays $\cos\theta$, but its height follows the current: $F = F_m\cos\theta\sin\omega t$.

- Click 1: the first factor depends only on place, the second only on time.
- Click 2: the zeros stay at $\theta = \pm90^\circ$ and the maxima at $0^\circ$ and $180^\circ$. The field only grows, shrinks and reverses. It does not travel.

A single phase therefore cannot start a rotor in a definite direction.

## 13. Standing Wave = Two Rotating Waves, live
A pulsating wave is the sum of two travelling waves of half the height:

$$F_m\cos\theta\sin\omega t = \tfrac12F_m\sin(\omega t-\theta) + \tfrac12F_m\sin(\omega t+\theta)$$

The first one moves towards larger $\theta$ (anticlockwise), the second one the other way, both with the speed $\omega$. In the machine drawing the two short vectors turn in opposite directions, and their sum always lies on the coil axis.

In a three-phase winding the backward waves of the three coils cancel and the forward waves add. In a single-phase motor both remain, so the motor has no starting torque and can run in either direction once it is started.

## 14. What happens if the coil is excited with AC?
The quotation is attributed to Nikola Tesla. It fits the subject: the alternating field of one coil is a vibration in space and time, with the frequency of the supply. The answer to the question in the title is the standing wave of the previous slides.

## 15. Three Phase AC
Tesla built and patented polyphase motors and generators in the 1880s. Ferraris showed a rotating field with two coils in the same period, and Dolivo-Dobrovolsky developed the three-phase system with the cage motor. Wenström worked on a three-phase system in Sweden.

Several people reached the same result because the need was clear: a motor for alternating current without a commutator.

## 16. 3 Phase Voltage Phasors
Three vectors of equal length and $120^\circ$ apart turn together with the angular speed $\omega$. Their vertical components are the three voltages. U1 reaches its maximum first, U2 follows after $120^\circ$, U3 after $240^\circ$.

The horizontal axis is time. The vectors represent time phase only. They are not fields in the machine. The next slides show space vectors, which look similar but have a direction in the real air gap.

## 17. Three Phase AC Magneto-motive Force (MMF)
Now the horizontal axis is the position around the air gap, and each frame is one instant.

Follow one coloured curve: it stays in its place and only changes its height. That is the standing wave of one phase, with its axis at $0^\circ$, $120^\circ$ or $240^\circ$. Then follow the black curve, the sum: its height is constant at 1.5 times the largest phase value, and it moves along the axis. Three standing waves have formed one travelling wave.

## 18. Three Phase AC: Rotating MMF
The same fact drawn with vectors. Each coloured vector lies on the axis of its phase and only changes its length and sign. The black vector is their sum. Its tip moves on a circle of radius 1.5.

When the current of phase a is at its maximum, the resultant points along axis a. When b is at its maximum, it points along axis b. The field axis moves from a to b to c, in the order of the currents.

## 19. Three Phase AC: Rotating MMF
Both views side by side: the vectors at the left and the distribution around the gap at the right. The direction of the black vector is the position of the maximum of the black curve, and its length is the height of that curve.

A space vector is therefore a short notation for a sine wave around the air gap. Adding sine waves of the same wavelength is the same as adding vectors.

## 20. Rotating MMF, live
The dots and crosses give the instantaneous current directions. Check one instant with the right-hand rule: when $i_a$ is at its positive maximum, the upper conductor a carries current out, and the resultant points to the right along axis a.

Change the phase order to a c b, which means exchanging two supply wires. The field turns in the opposite direction. This is how a three-phase motor is reversed.

The length of the sum is always $\tfrac32F_{max}$, and it completes one turn per period in a two-pole machine.

## 21. Let's derive it
Click 1: two conditions create the rotating field. The coils are displaced by $120^\circ$ in space, and their currents are displaced by $120^\circ$ in time.

If one condition is missing, the result fails: three coils with the same current give a sum of zero, because the axes are symmetrical. Here the currents are written with cosine, so $t=0$ is the moment when phase A is at its maximum and the field points along axis A.

The figure shows both displacements. Above: the axis of coil A is $\theta = 0$, and the axes of B and C follow at $120^\circ$ and $240^\circ$ in anticlockwise direction. Dot and cross mark the positive current direction of each coil. The axis is the direction of the flux for positive current. Below: the currents reach their maxima in the same order A, B, C, one third of a period apart.

## 22. F_A (t) = F_m cos (theta) cos (omega t )
Each phase has a cosine in space and a cosine in time. The first factor gives the place of the coil, the second one its current. The title of the slide is the equation of phase A.

- Click 1: the total MMF is the sum of the three at each point of the air gap.
- Click 2: the result is one wave with the height $\tfrac32F_m$ that travels. The next slide derives it.

The figure shows the three phases (red A, orange B, blue C) and their sum (black) at three instants. Follow one colour from graph to graph: its zeros stay in place and only its height changes. The black curve keeps its height of $1.5F_m$, and its maximum lies at $\theta = \omega t$: at $0^\circ$, $40^\circ$ and $80^\circ$.

## 23. Let's derive it: Trigonometry
Each standing wave is split into a wave that moves forward, $\cos(\theta-\omega t)$, and one that moves backward, $\cos(\theta+\omega t)$. Both have half the height.

- Click 1: phase A has no shift.
- Click 2: in phase B the same shift $2\pi/3$ appears in space and in time. In the difference $x-y$ it disappears. In the sum $x+y$ it doubles to $4\pi/3$. For phase C it doubles to $8\pi/3$, which is the same as $2\pi/3$.
- Click 3: draw the terms as vectors. The three forward parts point in the same direction and add to $3\cdot\tfrac12F_m$. The three backward parts are $120^\circ$ apart. Placed head to tail they form a closed triangle.
- Click 4: only the forward wave remains.

If two supply wires are exchanged, the shift in time changes its sign. Then it disappears in the sum $x+y$, and the backward waves remain: the field turns in the other direction.

Assumptions: only the fundamental of each phase, equal currents, no saturation.

## 24. Rotation MMF
The maximum of $\cos(\theta-\omega t)$ lies at $\theta = \omega t$. The wave has constant height and travels with the angular speed $\omega$ in a two-pole machine. With $p$ poles the mechanical speed is $\omega/(p/2)$.

Click 1: with $N$ symmetrical phases, displaced by $2\pi/N$ in space and time, $N$ forward waves of height $F_m/2$ add up. The result is $\tfrac N2F_m$. This holds for $N\ge3$. Two phases displaced by $90^\circ$ also give a rotating field, with height $F_m$.

The figure adds the phase vectors head to tail at the instant $\omega t = 35^\circ$. The black resultant points to $35^\circ$ in all three cases, and its tip moves on a circle. The radius grows with the number of phases. In the two-phase machine the axes are $90^\circ$ apart, not $180^\circ$, because two coils on the same axis cannot create a rotating field.

## 25. Rotating MMF in Practice: Unbalanced Currents
The figure shows the path of the tip of the resultant vector during one period, in units of $F_m$. The twelve arrows are equally spaced in time.

- Balanced: a circle with the radius 1.5. Constant size and constant speed.
- The MMF of phase A is 40 % too small: an ellipse. The forward wave is the average of the three phases times $\tfrac32$: $(0.6+1+1)/2 = 1.3$. The backward wave has the size $(1-0.6)/2 = 0.2$. Its sign is negative on axis A, so the axes of the ellipse are $1.3-0.2 = 1.1$ along A and $1.3+0.2 = 1.5$ across it.
- Phase A open, for example a blown fuse, with star connection and no neutral: $i_c = -i_b$, so B and C act as one single coil. The path is a line. Forward and backward wave are both 0.87. The motor cannot start from this state. A running motor continues with much larger current and overheats if no protection switches it off.

Click 1: the backward field passes the rotor of a running machine with almost twice the synchronous speed. It induces large currents of nearly double frequency in the rotor. This is why generators have a limit for unbalanced load, and why motors have a phase failure relay. In induction motors, a voltage unbalance of only 1 % causes roughly 6 to 10 % current unbalance.

## 26. Fundamental Idea of all AC Machines
Click 1: the donkey follows the carrot, and the carrot moves with the donkey. The rotating MMF is the carrot and the rotor is the donkey: the rotor tries to align with the field, but the field keeps moving.

In a synchronous machine the rotor follows at exactly the same speed with a constant angle. In an induction machine it stays a little slower. Torque exists only while the rotor is not aligned.

## 27. Rotating MMF
The rotating MMF is the result to remember: three displaced coils and three displaced currents give $\tfrac32F_m\cos(\theta-\omega t)$, a field of constant size and constant speed.

The photo shows Thomas Edison. He supported direct current. Alternating current won because transformers can change its voltage and because the rotating field makes a simple motor possible.

## 28. Nikola Tesla vs Thomas Edison. Epic Rap Battles of History
Tesla worked for Edison for a short time and later promoted alternating current against Edison's direct current system. The quotation compares two ways of work: trying everything, and calculating first. A little theory, such as the derivation of the rotating MMF, saves many experiments.
