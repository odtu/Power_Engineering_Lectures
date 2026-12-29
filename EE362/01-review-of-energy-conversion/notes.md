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
The magnetic field is the link between the two sides. The figure shows a real device: a core with a winding, an air gap and an iron plate that can move.

- **Electrical terminal:** the variables are $i$ and $\lambda$, with $e = d\lambda/dt$.
- **Mechanical terminal:** the rod of the plate. The variables are the force $f_{fld}$ and the position $x$. Here $x$ is counted towards the core, in the direction of the force.

Energy is conserved in the lossless field inside the dashed frame:

$$i\,d\lambda = dW_{fld} + f_{fld}\,dx$$

The three terms stand below the part of the device where they belong. Losses exist in a real machine, but they can be moved out of the frame: winding resistance to the electrical terminals, friction to the mechanical terminal. What remains is conservative, and this allows the force to be found from the stored energy alone.

## 7. Review: Magnetic Energy
The curve gives the flux linkage $\lambda$ for each current $i$ at a fixed position. At point A, the area between the curve and the $\lambda$ axis (O, A, B) is the stored energy. The area below the curve (O, A, C) is the coenergy.

A small strip explains the names: a horizontal strip has the area $i\,d\lambda$, which is the energy delivered by the source. A vertical strip has the area $\lambda\,di$, which has no direct physical meaning but is convenient, because current is easier to control than flux.

Up to A the curve is straight and the two areas are equal triangles. Beyond A the core saturates and coenergy becomes larger than energy.

## 8. Review: Magnetic Energy
The source delivers the power $p = i\,e = i\,d\lambda/dt$. If nothing moves, all of it goes into the field, so $W = \int i\,d\lambda$ from 0 to the final flux linkage.

- Click 1: the same energy can be found from the field quantities.
- Click 2: this is the reason. Ampere's law gives $i = Hl/N$, and the flux linkage is $\lambda = NBA$, so $d\lambda = NA\,dB$. The product is $i\,d\lambda = lA\,H\,dB$, and $lA$ is the volume.
- Click 3: in a linear material $H = B/\mu$, and $\int H\,dB = B^2/(2\mu)$ per cubic metre.

The orange area between the curve and the $B$ axis is the energy per volume at 1.5 T. In air it is $1.5^2/(2\cdot4\pi10^{-7}) = 895$ kJ/m³. In the steel it is only 228 J/m³, about 4000 times less. Note the two scales of $H$: A/m on the left, MA/m on the right.

In most devices nearly all energy therefore sits in the air gap, although the gap is small. The steel curve is a model of a common electrical steel, $H = 100B + 20B^9$ in A/m.

## 9. Magnetic Energy
In a linear system $\lambda = Li$, so the curve is a straight line through the origin. It cuts the rectangle $\lambda_0 I_0$ into two equal triangles.

- Clicks 1 and 2: energy (blue) and coenergy (orange) are equal, and their sum is the rectangle $\lambda i$.
- Click 3: each one is therefore $\tfrac12\lambda i$. Inserting $\lambda = Li$ gives $\tfrac12 Li^2$ or $\lambda^2/(2L)$.

The three forms have the same value but not the same variables. Use $\lambda^2/(2L)$ when the flux linkage is held constant and $\tfrac12Li^2$ when the current is. Mixing them up gives a wrong sign in the force. Example: 50 mH with 4 A holds $\tfrac12\cdot0.05\cdot16 = 0.4$ J.

## 10. Force from the Stored Energy
A stone lifted by the height $h$ stores $W = mgh$. Its derivative with respect to height is $mg$, which is the size of the weight. The force points towards lower energy, so $F = -dW/dh$.

The same rule works for any lossless store: a spring with $W = \tfrac12kx^2$ has the force $-kx$. For a magnetic field the variable is the position of the moving part.

## 11. Force from Stored Energy
Energy conservation states $dW_{mag} = i\,d\lambda - f\,dx$. Keep $\lambda$ constant during a small movement. Then $d\lambda = 0$, the source delivers nothing, and the mechanical work comes entirely from the field: $f = -\partial W_{mag}/\partial x$.

The figure shows this movement. The part moves from $x$ to $x+dx$, the gap becomes shorter and the inductance grows, so the line becomes steeper. The operating point moves left at constant $\lambda$, and the current falls. The stored energy is the area between the line and the $\lambda$ axis. It has lost the green triangle, which is the work $f\,dx$.

The minus sign means that the force acts in the direction in which the stored energy falls. The condition $\lambda = \text{constant}$ is part of the formula. $W_{mag}$ must be written in terms of $\lambda$ and $x$ before differentiating, not in terms of $i$.

## 12. Force from Stored Energy
Click 1: put $W = \lambda^2/(2L(x))$ into the formula. Only $L$ depends on $x$, and $\frac{d}{dx}\frac1L = -\frac{1}{L^2}\frac{dL}{dx}$. The two minus signs cancel.

Click 2: replace $\lambda$ by $Li$. The $L^2$ cancels and $F = \tfrac12 i^2\,dL/dx$ remains. The force always acts in the direction of increasing inductance, whatever the sign of the current.

Click 3, the figure: the same small movement at constant current. The point moves straight up, and the green triangle is again the work, $\tfrac12\,i\,d\lambda = \tfrac12i^2dL$. The source delivers the whole strip between the dashed lines, $i\,d\lambda = i^2dL$. The other half increases the stored energy $\tfrac12Li^2$.

The movement does not need to happen at constant flux or constant current. The force at one instant depends only on the present state. For a very small $dx$ both triangles become equal, so both ways give the same force.

## 13. Force of a Relay: How Large?
The relay is the one from the slide "What would happen in the device below?": a coil on a C-core and a loose bar, so the flux crosses two gaps of length $g$.

- Click 1: with ideal iron only the gaps have reluctance, $\mathcal R = 2g/(\mu_0A)$.
- Click 2: differentiate with respect to the gap. $L$ falls with $g$, so the force acts to close the gap.
- Click 3: with $B = \mu_0Ni/(2g)$ the same result becomes $B^2/(2\mu_0)$ times the area, once for each gap. This is the magnetic pressure. It is also the energy density of the air, because a closing gap gives back the energy of the air that disappears.
- Click 4: $B = \mu_0\cdot500/(2\cdot0.001) = 0.314$ T and $f = 0.314^2\cdot4\cdot10^{-4}/\mu_0 = 31$ N.
- Click 5: at 0.1 mm the formula asks for 3.1 T. Steel cannot carry this. The red curve solves $H_{Fe}l + 2gB/\mu_0 = Ni$ with the steel curve shown earlier and $l = 0.2$ m. $B$ becomes 1.56 T and the force 780 N.

The scale of the force is logarithmic. Two practical consequences: a relay pulls weakly when it is open and strongly when it is closed, so it needs less current to hold than to close. And the steel limits the magnetic pressure to about 1 MPa, the value at 1.6 T. Fringing around the gaps is neglected. It matters at large gaps.

## 14. Try it: Plunger Force
Move the plunger with the slider and watch the line $\lambda = L(x)\,i$ turn. The green area between the two lines is the mechanical work of the movement.

With constant current, the source delivers $i\,\Delta\lambda$. Half of it becomes mechanical work, the other half increases the stored energy. With constant flux linkage, the source delivers nothing and the work is taken from the field. For a very small movement, both areas become equal, so the force is the same.

Also try half the current: the force falls to one quarter.

## 15. Summary
The three statements describe the same tendency. The figure shows a relay that closes: the gap goes from 2 mm to 1 mm and 0.2 mm, and the flux is held at 0.2 mWb.

- Click 1: with constant flux, the system moves to reduce the stored magnetic energy. The green bar falls from 166 mJ to 23 mJ. The difference becomes mechanical work.
- Click 2: this is the direction in which inductance grows, here from 30 mH to 218 mH.
- Click 3: since $L = N^2/\mathcal R$, it is also the direction in which reluctance falls. With constant flux $W = \tfrac12\mathcal R\Phi^2$, so the green and the orange bars have the same shape.

The coil of the example has 500 turns, the core area is 4 cm², and the iron has a small reluctance of its own. The condition in the first line matters. If the current is constant instead, the stored energy $\tfrac12Li^2$ rises when the parts approach each other, because the source supplies energy. The force has the same direction in both cases.

## 16. Some Applications
A loudspeaker coil sits in the radial field of a permanent magnet and is glued to the cone. The audio current flows around the coil, perpendicular to the field, so the force $F = BIl$ acts along the axis.

The force follows the sign of the current: positive current pushes the cone out, negative current pulls it in. The cone moves the air and creates sound with the frequency of the current. The elastic suspension brings the cone back to its rest position.

## 17. Some Applications
A solenoid is the wrong model for a speaker for one reason: its force is proportional to $i^2$ and always attracts. A 100 Hz current would give a 200 Hz movement.

The permanent magnet solves this. Force becomes proportional to the current itself, $F = Bli$, so the movement copies the signal. The coil also induces a voltage $e = Blv$ when it moves, which means a speaker can work as a microphone.

For good sound, $Bl$ must stay constant over the whole stroke. This is the reason for the careful shape of the magnet and pole pieces.

## 18. Who is this guy?
The next slide gives the answer: Amar Bose, an electrical engineer whose company made loudspeakers and headphones. The speaker he worked with is a direct application of the force on a current in a magnetic field.

## 19. Amar Bose
Bose taught electrical engineering at MIT and founded the company that carries his name. He gave the majority of the company's shares to MIT, without voting rights, so that the university receives dividends.

The headphones use the same principle twice. Small voice coils produce the music, and in noise cancelling a microphone measures the outside noise and the voice coil produces the opposite pressure wave.

## 20. Magnetism in Medicine
Malaria parasites live in red blood cells and digest haemoglobin. They leave crystals called haemozoin, which contain iron and react to a magnetic field more strongly than healthy blood. This difference makes magnetic diagnosis and separation possible.

## 21. Malaria vs Permeability
Haemozoin crystals are small rods. Without a field they point in random directions. A field exerts a torque on each rod and lines them up, because a rod aligned with the field gives a path of lower reluctance and lower energy. A rotor aligns with a stator field for the same reason.

Aligned rods absorb polarised light differently from randomly oriented rods. By switching or turning the field and measuring the transmitted light, one can detect small amounts of crystals and therefore the disease.

## 22. Malaria Treatment
Because infected cells contain haemozoin, a strong field gradient pulls them more than healthy cells. The linked article describes work in which blood passes a magnetic device that holds back infected cells and returns the rest to the patient.

A uniform field would only turn the crystals. To pull them, the field must change with position: the force on a small body is proportional to the gradient of $B^2$.

## 23. Summary
The same three statements as before, now after the examples. The relay bar, the crystal rods and the infected cells all move or turn towards the position with higher inductance or lower reluctance.

Remember the condition: "reduce $W_{magnetic}$" holds for constant flux. For constant current, use coenergy, which the system maximises.

## 24. Mechanical Power & Energy
- Clicks 1 to 4: power is force times velocity, or torque times angular speed. $\omega$ must be in rad/s, not rpm: $\omega = 2\pi n/60$.
- Clicks 5 and 6: energy is the integral of power. $W = Fx$ and $W = T\theta$ hold only if force or torque is constant during the movement. Otherwise write $W = \int F\,dx$ and $W = \int T\,d\theta$.

Example: 10 Nm at 1500 rpm is $10 \cdot 157.1 = 1571$ W.

The hoist shows that both forms describe the same power. The load needs $F = mg = 981$ N and moves with 1 m/s: 981 W. At the shaft, $T = Fr = 196.2$ Nm and $\omega = v/r = 5$ rad/s: again 981 W. The radius changes torque against speed, never the power. Losses in rope and bearings are neglected.

## 25. Linear Acceleration
Newton's law has the same form for rotation. The net torque accelerates the inertia: $T = J\,d\omega/dt$. The unit of torque is Nm, not watt as written beside the formula.

The inertia is $J = \int r^2\,dm$, so mass far from the axis counts most. For a solid cylinder $J = \tfrac12 m r^2$.

Click 4: in a drive, $T$ is the difference between motor torque and load torque. The figure is calculated for $J = 0.1$ kgm², a motor torque of 20 Nm and a load of 5 Nm. The acceleration is $15/0.1 = 150$ rad/s², so 150 rad/s are reached after 1 s. Then the motor torque falls to the load torque and the speed stays constant.

The power has its peak of $20\cdot150 = 3$ kW at the end of the run-up and is 750 W afterwards. The orange area is the kinetic energy stored in the rotor, $\tfrac12J\omega^2 = 1125$ J.

## 26. Can you guess the torque expression in this circuit?
The inductance depends only on the rotor angle $\theta$. It is largest when the bar is aligned with the poles ($\theta = 0$ or $180^\circ$) and smallest when it stands across ($\pm90^\circ$). A good model is

$$L(\theta) = L_0 + L_2\cos 2\theta, \qquad T = \tfrac12 i^2 \frac{dL}{d\theta} = -i^2 L_2 \sin 2\theta$$

The factor 2 appears because the bar looks the same after half a turn. With $\theta$ positive the torque is negative: it turns the bar back to the stator axis. The largest torque occurs at $45^\circ$.

## 27. Rotational Sytems
Replace the linear variables by the rotational ones: $f \to T$ and $x \to \theta$. The derivation is identical, because mechanical work is now $T\,d\theta$ instead of $f\,dx$.

- **Click 1, upper figure:** the plate moves by $x$. The inductance falls when the gap opens. The slope $dL/dx$ is negative, so the force closes the gap.
- **Clicks 2 and 3, lower figure:** the iron bar turns by $\theta$. The inductance is largest when the bar stands between the poles, at $\theta = 0$. At $\theta = 40°$ the slope is negative, so the torque turns the bar back.

$\theta$ must be in radians. Then the unit is J/rad, which equals Nm. The flux is held constant during the derivative, so $W_{mag}$ must be written with $\Phi$ (or $\lambda$) and $\theta$.

## 28. Rotational Sytems
Click 1: with $W = \tfrac12\mathcal R\Phi^2$ and constant $\Phi$, the torque is $-\tfrac12\Phi^2\,d\mathcal R/d\theta$. With coenergy $W' = \tfrac12Li^2$ and constant $i$, it is $+\tfrac12 i^2\,dL/d\theta$.

Both give the same number. Since $L = N^2/\mathcal R$ and $Ni = \mathcal R\Phi$, one can be turned into the other. Use the first form when the reluctance is known, the second when the inductance is known. Note the signs: torque acts towards falling reluctance and towards rising inductance.

The curves use the machine of the slide "Can you guess the torque expression in this circuit?" with $L = 60 + 20\cos2\theta$ mH and 5 A. Torque is the slope of the upper curve: $T = -i^2L_2\sin2\theta$, with a maximum of $25\cdot0.02 = 0.5$ Nm at $45^\circ$ from alignment.

At $0^\circ$ and $180^\circ$ the torque is zero and pushes the rotor back after a small movement: stable. At $\pm90^\circ$ it is also zero, but any small movement grows: unstable.

## 29. Try it: Reluctance Motor
Change $\theta$ and compare the two curves: torque is the slope of $L(\theta)$ times $\tfrac12i^2$. It is zero at the maximum and at the minimum of $L$, but only the maximum is stable.

With direct current the rotor swings and stops at the aligned position. With "Pulsed", the current flows only while the inductance rises, so all torque pulses have the same sign and the rotor keeps turning. The round rotor (button *Rotor shape*) has constant inductance and gives no torque.

## 30. How can we achieve a constant rotation?
With constant current in one coil, the rotor stops at the aligned position, where the average torque over a turn is zero. Continuous rotation needs current that is switched according to the rotor position.

A reluctance motor has several stator phases. Each phase is switched on while the rotor teeth approach it and switched off before they align. Then the next phase takes over. The rotor needs neither windings nor magnets. With 6 stator and 4 rotor poles, one full cycle of the three phases moves the rotor by $360^\circ/4 = 90^\circ$.

## 31. Single Phase Reluctance Motor
The coils are switched on one after the other, and the rotor turns to face the coil that is on. This is a stepper motor: each switching moves the rotor by one step, $90^\circ$ here, and it holds its position while the current flows.

The rotor in this animation has a north and a south pole, so it is a permanent magnet stepper. A pure reluctance rotor would work in the same way without magnetic polarity. In micro-stepping two neighbouring coils carry different currents at the same time, so the rotor can stop between them.

## 32. Reluctance Motors
The rotor is a stack of toothed steel sheets without winding or magnets. The coils sit only on the stator teeth. This makes the machine cheap, robust and suitable for high speed and high temperature.

The price is torque ripple and noise, because the torque comes in pulses and the radial attraction bends the stator. It also needs a power converter and information about the rotor position. It cannot run directly from the mains.

## 33. Who is this guy?
The next slide gives the name: James Dyson, whose company builds vacuum cleaners with small motors of very high speed. High speed matters because power is torque times speed: a fast motor needs little torque for the same power and becomes small and light.

## 34. James Dyson
A vacuum cleaner needs a fan at very high speed. A brushed motor is limited by wear and sparking at the commutator. Electronic switching removes the brushes, so the speed can be much higher and the fan and motor much smaller.

The linked videos show the motor, its principle and its manufacture. Watch how the electronics switch the stator current according to the rotor position.

## 35. Dyson uses Reluctance Motors
In an electronically switched motor of this type, the stator has very few coils and the rotor has no winding, so it withstands large centrifugal forces. The current reverses or switches at the right rotor angle to keep the torque positive.

A pure reluctance rotor contains only steel. Many compact high-speed motors use a permanent magnet rotor instead, and then the torque comes mainly from the magnet. Check which type is meant before you apply $T=\tfrac12i^2\,dL/d\theta$.

## 36. How small satellites align themselves?
Click 1: a magnetorquer is a coil that acts as a controllable magnet. Its magnetic moment $m = NIA$ tries to align with the magnetic field of the earth, like a compass needle: $\vec T = \vec m \times \vec B$.

Three coils at right angles allow a moment in any direction. The torque is always perpendicular to $\vec B$, so at one instant the satellite cannot be turned about the field line itself. The earth's field in low orbit is only some tens of microtesla and the torque is small, but there is no friction to overcome and no fuel is used.

## 37. Summary
Every force in this lecture follows from one idea: the system moves towards larger inductance and smaller reluctance. At constant flux the stored energy falls. At constant current the coenergy rises.

For rotating systems the formulas stay the same with $\theta$ instead of $x$: $T = \tfrac12i^2\,dL/d\theta$. The next lecture adds a second winding, which brings a further term with the mutual inductance.
