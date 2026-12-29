## 2. Lorenz Force
A current in a magnetic field feels a force perpendicular to both. With the right hand, the thumb points along the current, the fingers along the field, and the palm pushes in the direction of the force.

$\vec F = \vec J \times \vec B$ is the force per unit volume (N/m³). For a straight wire of length $l$ carrying $I$ it becomes $\vec F = I\,\vec l \times \vec B$, so $F = BIl$ when wire and field are perpendicular.

Usual mistake: swapping the two vectors. $\vec B \times \vec J$ gives the opposite direction. The correct spelling of the name is Lorentz.

## 3. Lorenz Force Applications
All these devices use $F = BIl$ directly, without any change of inductance in the explanation.

- In a homopolar motor the current crosses the field of a magnet radially, so the force is always tangential and needs no commutator.
- In the simple electric train the battery feeds the part of the copper coil between two magnets. The field of that part pushes on the magnets.
- A railgun carries current up one rail, across the projectile and back in the other rail. The field between the rails and the current in the projectile push it outwards. The force is $\tfrac12 I^2\,dL/dx$, which is why it needs very large currents.

## 4. Determine the direction of rotation
The rotor turns clockwise. Wire 1 carries current into the page and the field points up. The force is $I\,(-\hat z)\times\hat y = +\hat x$, to the right. Wire 2 carries current out of the page, so its force points to the left.

Wire 1 is above the centre and wire 2 below it, so both forces turn the rotor clockwise. With $\alpha$ measured from the horizontal axis, each lever arm is $R\sin\alpha$:

$$T = -2 I B_0 l R \sin\alpha$$

The torque is zero at $\alpha = 0$ and $180^\circ$. At $\alpha=0$ the rotor is in stable equilibrium: the field of the coil is aligned with $B_0$. To keep turning, the current must change its direction, which is the task of a commutator.

## 5. What would happen in the device below?
The core pulls the loose bar on the right towards itself until both air gaps close.

The current drives flux through the C-core, across the upper gap, down the bar and back through the lower gap. A shorter gap means less reluctance and more inductance, so the force acts to shorten the gaps.

The direction of the current does not matter, because the force depends on $i^2$ (or $\Phi^2$). With alternating current the bar is still attracted, but the force pulsates between zero and its maximum at twice the supply frequency. This is the principle of a relay or a contactor.

## 6. Link Between Electrical and Mechanical Systems
The magnetic field is the link between the two sides. On the electrical side the variables are $i$ and $\lambda$, with $e = d\lambda/dt$. On the mechanical side they are the force $f_{fld}$ and the position $x$.

Energy is conserved in the lossless field: $dW_{elec} = dW_{fld} + dW_{mech}$, that is

$$i\,d\lambda = dW_{fld} + f_{fld}\,dx$$

Losses exist in a real machine, but they can be moved out of the box: winding resistance to the electrical terminals, friction to the mechanical terminals. What remains is conservative, and this allows the force to be found from the stored energy alone.

## 7. Review: Magnetic Energy
The curve gives the flux linkage $\lambda$ for each current $i$ at a fixed position. At point A, the area between the curve and the $\lambda$ axis (O, A, B) is the stored energy. The area below the curve (O, A, C) is the coenergy.

A small strip explains the names: a horizontal strip has the area $i\,d\lambda$, which is the energy delivered by the source. A vertical strip has the area $\lambda\,di$, which has no direct physical meaning but is convenient, because current is easier to control than flux.

Up to A the curve is straight and the two areas are equal triangles. Beyond A the core saturates and coenergy becomes larger than energy.

## 8. Review: Magnetic Energy
The source delivers the power $p = i\,e = i\,d\lambda/dt$. If nothing moves, all of it goes into the field, so $W = \int i\,d\lambda$ from 0 to the final flux linkage.

Click 1: the same energy can be found from the field quantities. With $Ni = Hl$ and $\lambda = NBA$, $i\,d\lambda$ becomes $H\,dB$ times the volume $lA$. In a linear material $\int H\,dB = B^2/(2\mu)$ per cubic metre.

At the same flux density, air stores far more energy per volume than iron because its $\mu$ is far smaller. In most devices nearly all energy sits in the air gap.

## 9. Magnetic Energy
In a linear system $\lambda = Li$, so the curve is a straight line through the origin. It cuts the rectangle $\lambda i$ into two equal triangles.

- Clicks 1 and 2: energy and coenergy are equal, and their sum is $\lambda i$.
- Click 3: each one is therefore $\tfrac12\lambda i$. Inserting $\lambda = Li$ gives $\tfrac12 Li^2$ or $\lambda^2/(2L)$.

The three forms have the same value but not the same variables. Use $\lambda^2/(2L)$ when the flux linkage is held constant and $\tfrac12Li^2$ when the current is. Mixing them up gives a wrong sign in the force.

## 10. Force from the Stored Energy
A stone lifted by the height $h$ stores $W = mgh$. Its derivative with respect to height is $mg$, which is the size of the weight. The force points towards lower energy, so $F = -dW/dh$.

The same rule works for any lossless store: a spring with $W = \tfrac12kx^2$ has the force $-kx$. For a magnetic field the variable is the position of the moving part.

## 11. Force from Stored Energy
Energy conservation states $dW_{mag} = i\,d\lambda - f\,dx$. Keep $\lambda$ constant during a small movement. Then $d\lambda = 0$, the source delivers nothing, and the mechanical work comes entirely from the field: $f = -\partial W_{mag}/\partial x$.

The minus sign means that the force acts in the direction in which the stored energy falls. The condition $\lambda = \text{constant}$ is part of the formula. $W_{mag}$ must be written in terms of $\lambda$ and $x$ before differentiating, not in terms of $i$.

## 12. Force from Stored Energy
Click 1: put $W = \lambda^2/(2L(x))$ into the formula. Only $L$ depends on $x$, and $\frac{d}{dx}\frac1L = -\frac{1}{L^2}\frac{dL}{dx}$. The two minus signs cancel.

Click 2: replace $\lambda$ by $Li$. The $L^2$ cancels and $F = \tfrac12 i^2\,dL/dx$ remains.

The force always acts in the direction of increasing inductance, whatever the sign of the current. The movement does not need to happen at constant flux or constant current: the force at one instant depends only on the present state, and both ways of calculation give the same value.

## 13. Try it: Plunger Force
Move the plunger with the slider and watch the line $\lambda = L(x)\,i$ turn. The green area between the two lines is the mechanical work of the movement.

With constant current, the source delivers $i\,\Delta\lambda$. Half of it becomes mechanical work, the other half increases the stored energy. With constant flux linkage, the source delivers nothing and the work is taken from the field. For a very small movement, both areas become equal, so the force is the same.

Also try half the current: the force falls to one quarter.

## 14. Summary
The three statements describe the same tendency.

- Click 1: with constant flux, the system moves to reduce the stored magnetic energy.
- Click 2: this is the direction in which inductance grows.
- Click 3: since $L = N^2/\mathcal R$, it is also the direction in which reluctance falls.

The condition in the first line matters. If the current is constant instead, the stored energy $\tfrac12Li^2$ rises when the parts approach each other, because the source supplies energy. The force has the same direction in both cases.

## 15. Some Applications
A loudspeaker coil sits in the radial field of a permanent magnet and is glued to the cone. The audio current flows around the coil, perpendicular to the field, so the force $F = BIl$ acts along the axis.

The force follows the sign of the current: positive current pushes the cone out, negative current pulls it in. The cone moves the air and creates sound with the frequency of the current. The elastic suspension brings the cone back to its rest position.

## 16. Some Applications
A solenoid is the wrong model for a speaker for one reason: its force is proportional to $i^2$ and always attracts. A 100 Hz current would give a 200 Hz movement.

The permanent magnet solves this. Force becomes proportional to the current itself, $F = Bli$, so the movement copies the signal. The coil also induces a voltage $e = Blv$ when it moves, which means a speaker can work as a microphone.

For good sound, $Bl$ must stay constant over the whole stroke. This is the reason for the careful shape of the magnet and pole pieces.

## 17. Who is this guy?
The next slide gives the answer: Amar Bose, an electrical engineer whose company made loudspeakers and headphones. The speaker he worked with is a direct application of the force on a current in a magnetic field.

## 18. Amar Bose
Bose taught electrical engineering at MIT and founded the company that carries his name. He gave the majority of the company's shares to MIT, without voting rights, so that the university receives dividends.

The headphones use the same principle twice. Small voice coils produce the music, and in noise cancelling a microphone measures the outside noise and the voice coil produces the opposite pressure wave.

## 19. Magnetism in Medicine
Malaria parasites live in red blood cells and digest haemoglobin. They leave crystals called haemozoin, which contain iron and react to a magnetic field more strongly than healthy blood. This difference makes magnetic diagnosis and separation possible.

## 20. Malaria vs Permeability
Haemozoin crystals are small rods. Without a field they point in random directions. A field exerts a torque on each rod and lines them up, because a rod aligned with the field gives a path of lower reluctance and lower energy. A rotor aligns with a stator field for the same reason.

Aligned rods absorb polarised light differently from randomly oriented rods. By switching or turning the field and measuring the transmitted light, one can detect small amounts of crystals and therefore the disease.

## 21. Malaria Treatment
Because infected cells contain haemozoin, a strong field gradient pulls them more than healthy cells. The linked article describes work in which blood passes a magnetic device that holds back infected cells and returns the rest to the patient.

A uniform field would only turn the crystals. To pull them, the field must change with position: the force on a small body is proportional to the gradient of $B^2$.

## 22. Summary
The same three statements as before, now after the examples. The relay bar, the crystal rods and the infected cells all move or turn towards the position with higher inductance or lower reluctance.

Remember the condition: "reduce $W_{magnetic}$" holds for constant flux. For constant current, use coenergy, which the system maximises.

## 23. Mechanical Power & Energy
- Clicks 1 to 4: power is force times velocity, or torque times angular speed. $\omega$ must be in rad/s, not rpm: $\omega = 2\pi n/60$.
- Clicks 5 and 6: energy is the integral of power. $W = Fx$ and $W = T\theta$ hold only if force or torque is constant during the movement. Otherwise write $W = \int F\,dx$ and $W = \int T\,d\theta$.

Example: 10 Nm at 1500 rpm is $10 \cdot 157.1 = 1571$ W.

## 24. Linear Acceleration
Newton's law has the same form for rotation. The net torque accelerates the inertia: $T = J\,d\omega/dt$. The unit of torque is Nm, not watt as written beside the formula.

The inertia is $J = \int r^2\,dm$, so mass far from the axis counts most. For a solid cylinder $J = \tfrac12 m r^2$.

In a drive, $T$ is the difference between motor torque and load torque: $T_e - T_L = J\,d\omega/dt$. At constant speed the two are equal.

## 25. Can you guess the torque expression in this circuit?
The inductance depends only on the rotor angle $\theta$. It is largest when the bar is aligned with the poles ($\theta = 0$ or $180^\circ$) and smallest when it stands across ($\pm90^\circ$). A good model is

$$L(\theta) = L_0 + L_2\cos 2\theta, \qquad T = \tfrac12 i^2 \frac{dL}{d\theta} = -i^2 L_2 \sin 2\theta$$

The factor 2 appears because the bar looks the same after half a turn. With $\theta$ positive the torque is negative: it turns the bar back to the stator axis. The largest torque occurs at $45^\circ$.

## 26. Rotational Sytems
Clicks 1 to 3: replace the linear variables by the rotational ones: $f \to T$ and $x \to \theta$. The derivation is identical, because mechanical work is now $T\,d\theta$ instead of $f\,dx$.

$\theta$ must be in radians. Then the unit is J/rad, which equals Nm. The flux is held constant during the derivative, so $W_{mag}$ must be written with $\Phi$ (or $\lambda$) and $\theta$.

## 27. Rotational Sytems
Click 1: with $W = \tfrac12\mathcal R\Phi^2$ and constant $\Phi$, the torque is $-\tfrac12\Phi^2\,d\mathcal R/d\theta$. With coenergy $W' = \tfrac12Li^2$ and constant $i$, it is $+\tfrac12 i^2\,dL/d\theta$.

Both give the same number. Since $L = N^2/\mathcal R$ and $Ni = \mathcal R\Phi$, one can be turned into the other. Use the first form when the reluctance is known, the second when the inductance is known. Note the signs: torque acts towards falling reluctance and towards rising inductance.

## 28. Try it: Reluctance Motor
Change $\theta$ and compare the two curves: torque is the slope of $L(\theta)$ times $\tfrac12i^2$. It is zero at the maximum and at the minimum of $L$, but only the maximum is stable.

With direct current the rotor swings and stops at the aligned position. With "Pulsed", the current flows only while the inductance rises, so all torque pulses have the same sign and the rotor keeps turning. The round rotor has constant inductance and gives no torque.

## 29. How can we achieve a constant rotation?
With constant current in one coil, the rotor stops at the aligned position, where the average torque over a turn is zero. Continuous rotation needs current that is switched according to the rotor position.

A reluctance motor has several stator phases. Each phase is switched on while the rotor teeth approach it and switched off before they align. Then the next phase takes over. The rotor needs neither windings nor magnets. With 6 stator and 4 rotor poles, one full cycle of the three phases moves the rotor by $360^\circ/4 = 90^\circ$.

## 30. Single Phase Reluctance Motor
The coils are switched on one after the other, and the rotor turns to face the coil that is on. This is a stepper motor: each switching moves the rotor by one step, $90^\circ$ here, and it holds its position while the current flows.

The rotor in this animation has a north and a south pole, so it is a permanent magnet stepper. A pure reluctance rotor would work in the same way without magnetic polarity. In micro-stepping two neighbouring coils carry different currents at the same time, so the rotor can stop between them.

## 31. Reluctance Motors
The rotor is a stack of toothed steel sheets without winding or magnets. The coils sit only on the stator teeth. This makes the machine cheap, robust and suitable for high speed and high temperature.

The price is torque ripple and noise, because the torque comes in pulses and the radial attraction bends the stator. It also needs a power converter and information about the rotor position. It cannot run directly from the mains.

## 32. Who is this guy?
The next slide gives the name: James Dyson, whose company builds vacuum cleaners with small motors of very high speed. High speed matters because power is torque times speed: a fast motor needs little torque for the same power and becomes small and light.

## 33. James Dyson
A vacuum cleaner needs a fan at very high speed. A brushed motor is limited by wear and sparking at the commutator. Electronic switching removes the brushes, so the speed can be much higher and the fan and motor much smaller.

The linked videos show the motor, its principle and its manufacture. Watch how the electronics switch the stator current according to the rotor position.

## 34. Dyson uses Reluctance Motors
In an electronically switched motor of this type, the stator has very few coils and the rotor has no winding, so it withstands large centrifugal forces. The current reverses or switches at the right rotor angle to keep the torque positive.

A pure reluctance rotor contains only steel. Many compact high-speed motors use a permanent magnet rotor instead, and then the torque comes mainly from the magnet. Check which type is meant before you apply $T=\tfrac12i^2\,dL/d\theta$.

## 35. How small satellites align themselves?
Click 1: a magnetorquer is a coil that acts as a controllable magnet. Its magnetic moment $m = NIA$ tries to align with the magnetic field of the earth, like a compass needle: $\vec T = \vec m \times \vec B$.

Three coils at right angles allow a moment in any direction. The torque is always perpendicular to $\vec B$, so at one instant the satellite cannot be turned about the field line itself. The earth's field in low orbit is only some tens of microtesla and the torque is small, but there is no friction to overcome and no fuel is used.

## 36. Summary
Every force in this lecture follows from one idea: the system moves towards larger inductance and smaller reluctance. At constant flux the stored energy falls. At constant current the coenergy rises.

For rotating systems the formulas stay the same with $\theta$ instead of $x$: $T = \tfrac12i^2\,dL/d\theta$. The next lecture adds a second winding, which brings a further term with the mutual inductance.
