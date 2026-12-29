## 2. Induction in a Coil
Faraday's law $e = d\lambda/dt$ covers all three cases. Only the reason for the change of flux linkage differs.

- Click 2: coil and field stand still, the current changes. This is the transformer.
- Click 3: a conductor moves through a constant field, $e = (\vec v\times\vec B)\cdot\vec l$. Example: the bar on two rails.
- Click 4: a coil turns in a field, or a magnet turns inside a coil. The angle between $\vec B$ and the area changes, $\lambda = NBA\cos\omega t$, and the voltage is $NBA\,\omega\sin\omega t$. This is the generator.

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

## 11. What happens if the coil is excited with AC?
With alternating current the shape in space stays $\cos\theta$, but its height follows the current: $F = F_m\cos\theta\sin\omega t$.

- Click 1: the first factor depends only on place, the second only on time.
- Click 2: the zeros stay at $\theta = \pm90^\circ$ and the maxima at $0^\circ$ and $180^\circ$. The field only grows, shrinks and reverses. It does not travel.

A single phase therefore cannot start a rotor in a definite direction.

## 12. Standing Wave = Two Rotating Waves, live
A pulsating wave is the sum of two travelling waves of half the height:

$$F_m\cos\theta\sin\omega t = \tfrac12F_m\sin(\omega t-\theta) + \tfrac12F_m\sin(\omega t+\theta)$$

The first one moves towards larger $\theta$ (anticlockwise), the second one the other way, both with the speed $\omega$. In the machine drawing the two short vectors turn in opposite directions, and their sum always lies on the coil axis.

In a three-phase winding the backward waves of the three coils cancel and the forward waves add. In a single-phase motor both remain, so the motor has no starting torque and can run in either direction once it is started.

## 13. What happens if the coil is excited with AC?
The quotation is attributed to Nikola Tesla. It fits the subject: the alternating field of one coil is a vibration in space and time, with the frequency of the supply. The answer to the question in the title is the standing wave of the previous slides.

## 14. Three Phase AC
Tesla built and patented polyphase motors and generators in the 1880s. Ferraris showed a rotating field with two coils in the same period, and Dolivo-Dobrovolsky developed the three-phase system with the cage motor. Wenström worked on a three-phase system in Sweden.

Several people reached the same result because the need was clear: a motor for alternating current without a commutator.

## 15. 3 Phase Voltage Phasors
Three vectors of equal length and $120^\circ$ apart turn together with the angular speed $\omega$. Their vertical components are the three voltages. U1 reaches its maximum first, U2 follows after $120^\circ$, U3 after $240^\circ$.

The horizontal axis is time. The vectors represent time phase only. They are not fields in the machine. The next slides show space vectors, which look similar but have a direction in the real air gap.

## 16. Three Phase AC Magneto-motive Force (MMF)
Now the horizontal axis is the position around the air gap, and each frame is one instant.

Follow one coloured curve: it stays in its place and only changes its height. That is the standing wave of one phase, with its axis at $0^\circ$, $120^\circ$ or $240^\circ$. Then follow the black curve, the sum: its height is constant at 1.5 times the largest phase value, and it moves along the axis. Three standing waves have formed one travelling wave.

## 17. Three Phase AC: Rotating MMF
The same fact drawn with vectors. Each coloured vector lies on the axis of its phase and only changes its length and sign. The black vector is their sum. Its tip moves on a circle of radius 1.5.

When the current of phase a is at its maximum, the resultant points along axis a. When b is at its maximum, it points along axis b. The field axis moves from a to b to c, in the order of the currents.

## 18. Three Phase AC: Rotating MMF
Both views side by side: the vectors at the left and the distribution around the gap at the right. The direction of the black vector is the position of the maximum of the black curve, and its length is the height of that curve.

A space vector is therefore a short notation for a sine wave around the air gap. Adding sine waves of the same wavelength is the same as adding vectors.

## 19. Rotating MMF, live
The dots and crosses give the instantaneous current directions. Check one instant with the right-hand rule: when $i_a$ is at its positive maximum, the upper conductor a carries current out, and the resultant points to the right along axis a.

Change the phase order to a c b, which means exchanging two supply wires. The field turns in the opposite direction. This is how a three-phase motor is reversed.

The length of the sum is always $\tfrac32F_{max}$, and it completes one turn per period in a two-pole machine.

## 20. Let's derive it
Click 1: two conditions create the rotating field. The coils are displaced by $120^\circ$ in space, and their currents are displaced by $120^\circ$ in time.

If one condition is missing, the result fails: three coils with the same current give a sum of zero, because the axes are symmetrical. Here the currents are written with cosine, so $t=0$ is the moment when phase A is at its maximum and the field points along axis A.

## 21. F_A (t) = F_m cos (theta) cos (omega t )
Each phase has a cosine in space and a cosine in time. Use $\cos x\cos y = \tfrac12\cos(x-y) + \tfrac12\cos(x+y)$:

- $F_A = \tfrac{F_m}2[\cos(\theta-\omega t) + \cos(\theta+\omega t)]$
- $F_B = \tfrac{F_m}2[\cos(\theta-\omega t) + \cos(\theta+\omega t-4\pi/3)]$
- $F_C = \tfrac{F_m}2[\cos(\theta-\omega t) + \cos(\theta+\omega t-8\pi/3)]$

The first terms are equal and add to $\tfrac32F_m\cos(\theta-\omega t)$. The second terms are three cosines displaced by $120^\circ$, so their sum is zero.

In $F_B$ and $F_C$ the same shift appears in space and in time. That is why it disappears in the difference.

## 22. Rotation MMF
The maximum of $\cos(\theta-\omega t)$ lies at $\theta = \omega t$. The wave has constant height and travels with the angular speed $\omega$ in a two-pole machine. With $p$ poles the mechanical speed is $\omega/(p/2)$.

Click 1: with $N$ symmetrical phases, displaced by $2\pi/N$ in space and time, $N$ forward waves of height $F_m/2$ add up. The result is $\tfrac N2F_m$. This holds for $N\ge3$. Two phases displaced by $90^\circ$ also give a rotating field, with height $F_m$.

## 23. Fundamental Idea of all AC Machines
Click 1: the donkey follows the carrot, and the carrot moves with the donkey. The rotating MMF is the carrot and the rotor is the donkey: the rotor tries to align with the field, but the field keeps moving.

In a synchronous machine the rotor follows at exactly the same speed with a constant angle. In an induction machine it stays a little slower. Torque exists only while the rotor is not aligned.

## 24. Rotating MMF
The rotating MMF is the result to remember: three displaced coils and three displaced currents give $\tfrac32F_m\cos(\theta-\omega t)$, a field of constant size and constant speed.

Edison, whose picture belonged here, supported direct current. Alternating current won because transformers can change its voltage and because the rotating field makes a simple motor possible.

## 25. Nikola Tesla vs Thomas Edison. Epic Rap Battles of History
Tesla worked for Edison for a short time and later promoted alternating current against Edison's direct current system. The quotation compares two ways of work: trying everything, and calculating first. A little theory, such as the derivation of the rotating MMF, saves many experiments.
