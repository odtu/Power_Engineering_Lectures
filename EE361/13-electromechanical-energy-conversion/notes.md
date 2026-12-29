## 2. Lorentz Force
A charge feels a force from an electric field, and a force from a magnetic field only when it moves. The magnetic part is perpendicular to both the velocity and the field.

In a machine we do not look at single charges. With charge density $\rho$ the product $\rho\vec v$ is the current density $\vec J$, so the force on each cubic metre of conductor is $\vec f = \vec J \times \vec B$. The magnetic force on a charge does no work, because it is perpendicular to the velocity. The mechanical work of a motor comes from the electrical source, through the induced voltage.

The figure shows a conductor between two poles, with the current out of the page. The field lines are computed as the sum of the uniform field and the field of the current. Below the conductor both fields point to the right and add, above it they oppose. The lines behave like stretched rubber bands and push the conductor to the side where the field is weak. The cross product gives the same direction: $\vec J$ out of the page times $\vec B$ to the right gives a force upwards.

## 3. f = J times B (N/m^3)
For a straight wire the volume integral of $\vec J \times \vec B$ gives $\vec F = I\,\vec l \times \vec B$. When wire and field are perpendicular the size is $F = B I l$.

Right hand: thumb along the current, fingers along the field, and the force comes out of the palm. This is the same as the cross product, turning $\vec l$ into $\vec B$.

Example: 1 m of wire with 100 A in 1 T feels 100 N. Reverse either the current or the field and the force reverses. Reverse both and it stays.

## 4. Lorentz Force Applications
All these videos show the same law, $\vec F = I\,\vec l \times \vec B$, at different scales. In the homopolar motor and the "simplest train" a battery drives a current through a wire near small magnets. The aircraft launcher uses a long linear motor. In a railgun the current through the two rails produces the field, and the same current in the sliding armature feels the force.

For each video find three things: where the current flows, where the field comes from, and in which direction the force points.

## 5. Determine the direction of rotation
The field points up ($+\hat y$). Wire 1 carries current into the page ($-\hat z$): $-\hat z \times \hat y = +\hat x$, so the force points to the right. Wire 2 carries current out of the page, so its force points to the left.

Wire 1 is above the axis and is pushed right, wire 2 is below and is pushed left. The rotor turns **clockwise**. Only the part of the force perpendicular to the radius makes torque:

$$T = -2\,I B_0 l R \sin\alpha$$

The minus sign means against the direction of $\hat\theta$. The torque is largest when the wires are at the top and bottom ($\alpha = 90^\circ$) and zero at $\alpha = 0$.

## 6. Direction of Rotation, live
Start with a fixed current. The rotor swings through $\alpha = 0$, comes back, and stops there. At this position the two forces still exist, but they pull in opposite directions through the shaft and make no torque.

Now choose "Reversed every half turn". The current changes direction whenever the torque would change sign, so the torque always points the same way and the rotor keeps turning. A dc machine does this with its commutator. Try a negative current as well: the direction of rotation reverses.

## 7. What would happen in the device below?
The coil magnetizes the C-shaped core. The flux wants to close through the bar on the right and must cross two air gaps. The bar is pulled towards the core.

There is no current in the bar, so $I\,\vec l \times \vec B$ is not easy to use here. The force comes from the magnetization of the iron. An energy method is much simpler, and that is what this lecture develops.

Does the direction of the current matter? No. The bar is attracted for both directions, because an unmagnetized piece of iron always moves to where the reluctance is smaller.

## 8. What would happen in the device below?
This is an electromagnetic door lock. The long body with the coil sits on the frame, the steel plate on the door. When current flows, the plate is held with a large force although nothing moves and no mechanical work is done.

The force is large because the gap is almost zero when the door is closed. Once the plate is a few millimetres away, the force has practically disappeared. If the power fails, the door opens, which is what a fire exit needs.

## 9. Basics
We want force and torque, but we get them in a detour through energy. The reason is practical: to integrate forces inside iron you must know the field everywhere, while the stored energy follows from one number, the inductance.

The plan: write the energy balance, find the stored magnetic energy, leave out the losses, and then ask how the energy changes when a part moves a little.

## 10. Losses
These losses exist in every real device, but they do not take part in the conversion itself. We move them outside the model:

- winding resistance: a resistor in series with the electrical terminals
- hysteresis and eddy currents: a resistor in parallel, or ignored
- friction: a force on the mechanical side

What remains inside is an ideal system that only stores energy and converts it without loss.

The figure shows this model: $R$ in series and $R_c$ in parallel at the electrical terminals, the damper on the mechanical side. The grey box is the lossless system of the next slide.

## 11. Lossless System
The box has an electrical port with $i$ and $e = d\lambda/dt$, and a mechanical port with $f_{fld}$ and $x$. Energy can enter or leave at both ports, and it can be stored in the magnetic field. It cannot disappear.

This is the whole principle: electrical input equals the increase of stored energy plus mechanical work. The positive direction of $f_{fld}$ is the direction of positive $x$, so a positive $f_{fld}\,dx$ is work done by the field on the outside world.

## 12. Energy Balance
Without losses, the terminal voltage equals the induced voltage, $V = d\lambda/dt$. So the electrical energy in a short time is $V i\,dt = i\,d\lambda$: only a change of flux linkage brings energy in.

$$dW_{mag} = i\,d\lambda - f_{mech}\,dx$$

**The live figure** is a relay that is switched on. The winding has a resistance, but its heat is left out of the balance, as the slide says. Follow the three numbers.

- **The armature still rests:** $dx = 0$, so all the energy taken in is stored in the field.
- **The armature moves:** the magnetic force pulls it over a distance, so a part of the energy becomes mechanical work. For a moment the field energy even falls.
- **The relay is closed:** $dx = 0$ again. No more work is done, and the field takes in energy until the current is steady.

At every moment the red bar is as long as the green and the purple bar together. After closing at 24 V the work is 22 mJ, and it stays 22 mJ.

Choose "Stuck open": the work is zero and everything goes into the field.

There is one more special case. If the flux linkage is constant ($d\lambda = 0$), no electrical energy enters, and the work comes only from the stored energy.

## 13. Energy Balance
Dividing the energy balance by $dt$ gives powers: the stored energy grows by the electrical power minus the mechanical power.

Click 1 replaces $V$ by $d\lambda/dt$. With $\lambda = L(x)\,i$ this voltage has two parts, $L\,di/dt$ and $i\,(dL/dx)\,v$. The second part is the motional voltage. It exists only when something moves, and it is the electrical sign that mechanical power is being converted.

## 14. Review: Magnetic Energy
The curve is $\lambda$ as a function of $i$ for a fixed position. The area between the curve and the $\lambda$ axis is the stored energy, because each thin strip has the area $i\,d\lambda$. The area below the curve is the co-energy.

For a straight line both triangles are equal. When the core saturates the curve bends over; the stored energy is then smaller than the co-energy.

## 15. Review: Magnetic Energy
The first formula uses terminal quantities, the second the field inside. They give the same result.

In linear material the inner integral is $B^2/2\mu$, energy per cubic metre. At the same flux density, air stores far more energy than iron, because $\mu_0$ is thousands of times smaller than $\mu$. That is why the energy of a relay or an inductor sits almost entirely in the air gap, and why the force acts there.

## 16. Magnetic Co-Energy
Co-energy has no direct physical meaning. It is a calculation tool: energy uses $\lambda$ as the variable, co-energy uses $i$. In practice we usually know the current, so co-energy is more convenient.

The rectangle $\lambda i$ is split by the curve into energy and co-energy. In a linear system the curve is a straight line and splits it in half, so both are $\tfrac12 L i^2$. With saturation they differ, and then you must be careful which one you differentiate.

In the figure the blue area is the energy and the orange area the co-energy. On the left the line splits the rectangle in half. On the right the curve bends, and in this example the energy is only half of the co-energy. More current still increases the co-energy, but almost no energy is added to the field.

## 17. Singly-Excited Electromechanical System
This figure collects all parts of the model. On the left is the electrical source with the winding resistance $R$ drawn outside. In the middle is the lossless core with $\lambda$ and $e$. On the right a massless armature turns about the lower hinge, and the external mechanical source takes the force $f_{fld}$.

"Singly excited" means one winding. $x$ measures the opening. The field always tries to close the gap, so the real force acts towards smaller $x$; the arrow only defines the positive direction. The armature has no mass here because inertia belongs to the mechanical side.

## 18. Example
With $\mu \to \infty$ only the two gaps count. The plunger has moved out by $x$, so the overlap is $d - x$ and the gap area is $l(d - x)$. The two gaps $g$ are in series:

$$\mathcal R = \frac{2g}{\mu_0\,l\,(d-x)}, \qquad L(x) = \frac{N^2}{\mathcal R} = \frac{\mu_0 N^2 l\,(d-x)}{2g}$$

The stored energy at constant current is $W = \tfrac12 L(x)\,i^2$. It falls linearly when the plunger is pulled out. The fringing field at the edges is neglected.

## 19. Example Cont
Insert the numbers with $I = 10$ A:

$$W = \frac{4\pi 10^{-7} \cdot 1000^2 \cdot 0.1\,(0.15 - x)}{4 \cdot 0.002} \cdot 10^2 = 1571\,(0.15 - x)\ \mathrm{J}$$

At $x = 0$ this is 236 J, and $L = 4.71$ H. Half way out it is 118 J.

Check the flux density: $B = \mu_0 N I/(2g) = 3.1$ T. Real iron saturates near 2 T, so 10 A is a textbook value. In a real device the core would need a large part of the MMF and the energy would be smaller.

## 20. Force from the Stored Energy
Lifting the stone takes a force over a distance, and the work goes into potential energy. Turn the argument around: if you know how the energy depends on the height, the force is the derivative, $F = dW/dh = mg$.

The same works for a magnetic field. Move the armature by a very small distance in thought, see how the energy changes, and divide by the distance.

## 21. Force from Stored Energy
Click 1 shows the reading list. The step to do yourself is the comparison of two expressions for the same change. If $W_{mag}$ is a function of $\lambda$ and $x$, mathematics says

$$dW = \frac{\partial W}{\partial \lambda} d\lambda + \frac{\partial W}{\partial x} dx$$

and the energy balance says $dW = i\,d\lambda - f\,dx$. Both must hold for any $d\lambda$ and $dx$, so $i = \partial W/\partial\lambda$ and $f = -\partial W/\partial x$ at constant $\lambda$. (The left side on the slide should read $dW_{magnetic}$.)

## 22. Force from Stored Energy: Derivation
The stored energy depends only on the state, that is on $\lambda$ and $x$, and not on the way we reached it. This is why a small change can be written in two ways.

- **Click 1:** this is the total differential from mathematics. It holds for any function of two variables.
- **Click 2:** $d\lambda$ and $dx$ can be chosen freely. Choose $d\lambda = 0$ and the factors of $dx$ must agree. Choose $dx = 0$ and the factors of $d\lambda$ must agree. The first gives the force, the second gives the current.
- **Click 3:** the figure shows $W_{mag} = \lambda^2/2L(x)$ for the plunger with $N = 1000$, $l = 10$ cm, $d = 15$ cm, $g = 2$ mm. The flux linkage is the one that 2 A produces at $x = 0$. At $x = 5$ cm the energy is 14.1 J and the slope is 141 J/m = 141 N.

The energy rises when the plunger is pulled out, so the force points inwards, towards smaller $x$. Check with the formula of the next slide: at this position the current must be 3 A to keep the flux, and $\tfrac12 \cdot 3^2 \cdot 31.4\ \mathrm{H/m} = 141$ N.

The result does not assume a linear core. Only the losses are left out.

## 23. Force from Stored Energy
The minus sign has a clear meaning. With constant $\lambda$ no electrical energy enters, so mechanical work can only come from the stored energy, which must fall.

For a linear system insert $W = \lambda^2/2L(x)$ and differentiate; then replace $\lambda$ by $Li$:

$$f = \frac{\lambda^2}{2L^2}\frac{dL}{dx} = \frac{i^2}{2}\frac{dL}{dx}$$

The typical mistake is to write $W = \tfrac12 L i^2$ and use the formula with the minus sign. That gives the wrong direction, because $i$ is not constant when $\lambda$ is.

## 24. Quick Check
The force depends on $i^2$, so its sign is decided only by $dL/dx$, and it always points towards larger inductance.

With alternating current $i^2 = I^2(1 - \cos 2\omega t)$ for an rms value $I$. The average force is the same as with direct current of the same rms value, but it pulsates at twice the line frequency, 100 Hz in a 50 Hz network. This is why ac contactors hum, and why they have a shading ring that keeps some flux when the current passes zero.

The figure shows the pulsating force for a 50 Hz current. The force falls to zero every 10 ms but never becomes negative.

## 25. Example: Previous Example
Use $L(x) = \mu_0 N^2 l (d-x)/(2g)$:

$$f = \frac{i^2}{2}\frac{dL}{dx} = -\frac{\mu_0 N^2 l\, i^2}{4g}$$

With $N = 1000$, $l = 0.1$ m, $g = 2$ mm and $i = 10$ A the force is $-1571$ N. The minus sign means against the direction of $x$: the plunger is pulled in.

The force does not depend on $x$ while the plunger is partly inside, because each millimetre of movement adds the same area. This makes such actuators useful when a constant force over a long stroke is needed.

## 26. Try it: Plunger Force
Compare the two ways of moving the plunger.

- **Constant current:** the operating point moves from one straight line to the other at the same $i$. The source delivers $i\,\Delta\lambda$. Half of it becomes mechanical work, the other half is stored.
- **Constant flux linkage:** no electrical energy enters. The work comes from the stored energy.

The green area is the work in both cases. Make $\Delta x$ small: the two areas become equal. The force at a given position does not know what the source will do next.

"More" opens the number of turns and the gap $g$.

## 27. Example: Junkyard Magnet
Two poles of area $WD$ face the plate, each with gap $g$, and the iron has $\mu \to \infty$. The gaps are in series:

$$L(g) = \frac{\mu_0 N^2 W D}{2g}, \qquad f = \frac{I^2}{2}\frac{dL}{dg} = -\frac{\mu_0 N^2 I^2 W D}{4 g^2}$$

The minus sign shows that the force acts to close the gap. It grows with $1/g^2$: half the gap gives four times the force. Without the reluctance of the iron the formula goes to infinity at $g = 0$; in reality the iron limits the flux and the force stays finite.

## 28. Try it: Junkyard Magnet
Start with the ideal core, $\mu \to \infty$, and reduce the gap: the force follows $1/g^2$. Then choose the saturating steel. At small gaps the force levels off, because more current no longer produces more flux.

Under "More" you can hold $\lambda$ constant instead of $i$. With constant flux the force does not depend on the gap at all, since $F = B^2 A/(2\mu_0)$ per pole and $B$ does not change.

## 29. Practical Magnet: Saturation
The junkyard magnet with real iron: $N = 500$, core length 0.6 m, pole area 25 cm², gap 1 mm at each pole. The steel is described by $H = 150B + 6B^{13}$ (A/m, T), which gives about 1.4 kA/m at 1.5 T and 13 kA/m at 1.8 T.

- **Up to about 4 A** the gap needs almost all the MMF, and the curves for real and ideal iron are close.
- **Above** the iron saturates. More current raises $H$ in the iron, not $B$ in the gap. The copper loss still grows with $i^2$.
- **Click 3:** at 6 A the flux density is 1.47 T instead of 1.88 T, and the force is 4.29 kN instead of 7.07 kN.
- **Click 4:** the formula with $dL/dx$ was derived for a straight $\lambda$-$i$ line. If you put the apparent inductance $L = \lambda/i$ into it at 6 A, you get 1.4 kN, one third of the true force. The derivative of the co-energy gives the correct 4.29 kN, the same as the magnetic pressure. (The pressure $B^2/2\mu_0$ per pole is explained in the next lecture.)

Designers therefore choose the pole area for about 1.5 T and do not try to get more force with more current. Leakage and fringing are neglected. For the closing direction the force has a minus sign with respect to $g$; the slide gives its size.

## 30. Virtual Work Method
Virtual work means: imagine a very small movement, without asking how it happens, and balance the energies. Holding the flux constant is the simplest choice, because then no voltage is induced and the source delivers nothing.

With $W = \tfrac12 \mathcal R(x)\,\Phi^2$ the force is $f = -\tfrac12\Phi^2\, d\mathcal R/dx$. The part moves so that the reluctance falls. This form is best when the flux is known, for example with a permanent magnet or a coil on a fixed ac voltage.

In the figure the part moves a little in the direction of the force, and the characteristic moves from the grey to the black curve. At constant flux the operating point moves to the left: less MMF is needed. The stored energy is the area between the curve and the $\Phi$ axis. It becomes smaller by the green area, and this is the mechanical work. The curves include saturation, and the statement holds for them too.

## 31. Virtual Work Method
When the current is known, use the co-energy. There is no minus sign in this case.

Why does the sign change? At constant current the stored energy rises when the gap closes, although the field does work. The source delivers $i\,d\lambda = i^2 dL$, twice the work done. Half goes to the mechanical side, half into the field. The co-energy keeps the account correct automatically.

Both methods give the same force at the same operating point.

In the figure the operating point now moves upwards, at constant MMF. The co-energy is the area below the curve, and it grows by the green area. Compare it with the figure of the previous slide. The two green areas differ only by the small triangle between the two operating points. For a very small movement this triangle is of second order, so both methods give the same force.

## 32. Constant Current: Where Does the Energy Go?
At constant current the stored energy *rises* while the magnet does work. This looks like a contradiction to "the force reduces the energy". The source explains it.

- **Click 1:** when the inductance grows, the flux linkage grows, a voltage $d\lambda/dt$ appears, and the source must deliver $i\,d\lambda$ to keep the current constant.
- **Click 2:** the energy formula $\tfrac12 Li^2$ gives the part that stays in the field.
- **Click 3:** the difference is mechanical work. In a linear system it is always exactly half, independent of the shape of the device.
- **Click 4:** the plunger of the example with 2 A. $dL/dx = 31.4$ H/m, so 5 cm give $\Delta L = 1.57$ H. The force is $\tfrac12 \cdot 2^2 \cdot 31.4 = 62.8$ N, and $62.8\ \mathrm{N} \cdot 0.05\ \mathrm{m} = 3.14$ J.

**The live figure** shows the same three energies as areas in the $\lambda$-$i$ plane. The black line belongs to the start position, the purple line to the position now.

- **Left:** the energy from the source is the rectangle with the width $i$ and the height $\Delta\lambda$.
- **Middle:** the field energy is the triangle between the line and the $\lambda$ axis. The dashed triangle is the energy before the move.
- **Right:** the work is the area between the two lines.

Change to constant flux linkage: the coil is closed on itself and has no resistance, so $\lambda$ cannot change. The source gives nothing. The field energy falls by 2.09 J, and this is the work. The current falls from 2 A to 1.33 A, and the force falls with it.

When the current is switched off, the field energy comes back to the circuit and must go somewhere, usually into a freewheeling diode or back to the supply. The loss in the winding resistance comes on top and is not in this balance. When the core saturates, the share of the work can be larger than one half.

## 33. Some Applications
A loudspeaker has a ring-shaped permanent magnet and a light coil in its air gap, fixed to the cone. The audio current flows through the coil, the magnet supplies a constant radial field, and the force on the wire is $F = B\,l\,i$.

Because $B$ is constant, the force is proportional to the current and changes sign with it. The cone therefore follows the music. A reluctance actuator could not do this: its force goes with $i^2$ and only pulls.

## 34. Speaker is just a solenoid
The voice coil is a solenoid that becomes an electromagnet with a polarity that follows the signal. It is attracted or repelled by the permanent magnet.

The graphic names the parts: the former holds the winding and must survive the heat of the copper loss, the magnet surrounds the coil. The same principle works backwards. Move the coil in the field and a voltage $B\,l\,v$ appears, which is how a dynamic microphone works.

## 35. Who is this guy?
This is Amar Bose. The next slide tells more about him and explains why he appears in a lecture on electromechanical energy conversion.

## 36. Amar Bose
Amar Bose was a professor of electrical engineering at MIT and founded the company that carries his name. His starting point was a measurement problem: loudspeakers with good technical data did not sound good to him, so he studied how people hear.

He gave the majority of the company's shares to MIT. He appears again in the next lectures with an electromagnetic car suspension, which uses the same force equations.

## 37. Magnetism in Medicine
Can a force from a magnetic field help against malaria? The parasite lives in red blood cells and digests haemoglobin. The iron in it is left over as small crystals, called hemozoin, and these are weakly magnetic. Healthy blood with oxygen is slightly diamagnetic.

So an infected sample behaves differently in a magnetic field. The next slides show how this is used.

## 38. Malaria vs Permeability
The difference in permeability is very small, but it can be measured. The crystals disturb the field around them, and a magnetic resonance measurement detects it from a drop of blood. A cheaper method uses a magnet and a laser pointer: the crystals line up in the field and change the light that passes through.

The photo is a blood smear with malaria parasites under a microscope. This is the usual test: it needs a laboratory and a trained person. The two links explain the magnetic methods.

## 39. Malaria vs Permeability
Read the tanks from left to right. Without a field ($B = 0$) the rod-shaped crystals point in all directions. With a growing field they turn until they are aligned. When the field changes direction, they follow.

Aligned crystals absorb polarized light differently from random ones, so the light intensity shows how many crystals are in the sample. The torque behind it is the same as in a reluctance machine: a long body turns to the position of lowest energy.

## 40. Malaria Treatment
The article describes research at Carnegie Mellon University on using the magnetic properties of infected cells for treatment and not only for diagnosis. The force on a small magnetic particle grows with the gradient of $B^2$, so strong and very non-uniform fields are needed.

The physics is that of the junkyard magnet, only the difference in permeability is many orders of magnitude smaller.

## 41. Coil Gun vs Rail Gun
Both accelerate a projectile without powder, but they use the two different forces of this lecture.

- **Rail gun:** the current flows through one rail, the sliding armature and the other rail. The rail currents make the field, and $I\,\vec l \times \vec B$ pushes the armature. It needs very high currents and a sliding contact, and the rails wear out quickly.
- **Coil gun:** an iron projectile is pulled into a coil because the inductance rises. No contact is needed, but the current must be switched off when the projectile reaches the middle. Otherwise the coil pulls it back.

## 42. Coil Gun vs Rail Gun
The videos show both types. Watch the scale: the small coil gun runs from capacitors on a table, the large rail gun needs a pulsed power supply that fills a building.

A rail gun can also be treated with the energy method. Its inductance grows with the position of the armature, $L = L'x$, so $F = \tfrac12 L' I^2$. The two force laws are two ways to look at the same field.

## 43. Summary
Three statements, one physical fact:

- constant flux: the stored energy falls
- constant current: the inductance rises
- in both cases: the reluctance falls

Use the form that fits what is known, $f = \tfrac12 i^2\,dL/dx$ for a known current and $f = -\tfrac12\Phi^2\,d\mathcal R/dx$ for a known flux. If your result says that iron is pushed away from a coil, look for a sign error.
