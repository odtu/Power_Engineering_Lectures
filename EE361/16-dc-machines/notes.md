## 2. Review
A magnetic system with one winding pulls its moving part to the position where the inductance is largest. That is the position with the smallest reluctance, because $L = N^2/\mathcal{R}$. At constant current the torque is

$$T = \frac{1}{2} i^2 \frac{dL}{d\theta}$$

so there is torque only while the inductance changes with position. The sign of the current does not matter, because it is squared.

**The curves.** The rotor is a bar between two poles. $L$ is largest when the bar lies along the poles (0° and 180°) and smallest when it stands across them (90°). The torque below is $\frac12 i^2$ times the slope of the upper curve. A small turn away from 0° gives a torque in the other direction, which pulls the bar back. At 90° the torque is zero too, but there the slightest turn makes the bar move on to one of the aligned positions.

## 3. Review
With two windings there is a third term. The first two terms are **reluctance torque**: each needs only its own current and a self inductance that changes with angle. The last term is the **mutual torque**: it needs both currents, and it changes its sign when one of them is reversed.

A DC machine lives from the last term. The field winding carries $i_1$, the armature carries $i_2$, and their mutual inductance changes as the rotor turns. If rotor and stator are both round, $L_{11}$ and $L_{22}$ are constant and only $i_1 i_2 \, dM/d\theta$ is left.

**The curves** are for a round rotor. The blue arrow is the field axis of the rotor coil, and the stator field points to the right. $M = \hat{M}\cos\theta$, so with constant currents $T = -i_1 i_2 \hat{M}\sin\theta$: the rotor turns until the two fields are aligned, and stops there. The torque is largest when the two axes are perpendicular. The commutator keeps the armature axis at 90° to the field while the rotor turns, so a DC machine always works at the largest point of this curve.

## 4. Coupled mechanical and electrical systems
Three equations describe every electromechanical device:

- **Electrical:** the supply voltage covers the resistive drop and the induced voltage. The form $Ri + L\,di/dt$ is for a constant inductance. When the part moves, $L$ changes too, and the full expression is $V = Ri + d\lambda/dt$, with an extra term $i\,(dL/dx)(dx/dt)$, the speed voltage.
- **Coupling:** torque is the slope of the co-energy with angle, at constant current. For linear motion it is the force, the slope with $x$.
- **Mechanical:** the force works against a spring ($K$), friction ($B$) and inertia ($M$).

The acceleration is $d^2x/dt^2$.

**The live figure** is the relay of the last lecture. Each equation stands under its own part of the device, with the numbers of the moment.

- In the forward direction the current makes the force, and the force moves the armature.
- In the backward direction the motion makes a voltage. It is the orange part of the bar, and it makes the current dip.

The backward direction is easy to forget, but without it the machine would convert no energy. In a DC machine the speed voltage becomes $E_a$.

The flywheel video shows the same torque balance in space: accelerate a wheel one way and the satellite turns the other way.

## 5. Introduction to Electric Machines
The same machine works in both directions. If you feed electrical power to it, it turns a shaft. If you turn its shaft, it delivers electrical power. Nothing inside has to change: a conductor that carries current in a magnetic field feels a force, and a conductor that moves in a magnetic field has an induced voltage. Both effects are present at the same time, always.

**The live figure** shows one machine twice, with the same field, the same 200 V supply and the same direction of rotation.

| | Motor | Generator |
|---|---|---|
| Speed $\omega$ | anticlockwise | anticlockwise |
| EMF $e$ (inner ring) | the same | the same |
| Current $i$ (outer ring) | against $e$ | along $e$ |
| Torque $T$ | with the rotation | against the rotation |
| Terminals | $E < V$, current flows in | $E > V$, current flows out |
| Power | supply to shaft | shaft to supply |

Speed and field fix the direction of the EMF. The current is the only thing that changes its direction, and the torque changes with it.

With 60 N·m the current is 50 A. The motor turns at 1500 rpm with $E = 190$ V. The generator must turn a little faster, 1657 rpm, to raise $E$ to 210 V above the supply. The heat $I^2R_a = 0.2 \cdot 49.6^2 = 492$ W is lost in both cases.

Reduce the torque to zero: the two machines become the same, $E = V$ and no current.

The video connects two DC motors: turn one by hand and the other one follows.

## 6. Introduction to Electric Machines
This is the generator of a wind turbine, and the people at its foot give the scale. It has no gearbox, so it turns as slowly as the blades.

Power is torque times speed. At a few revolutions per minute the torque must be enormous, and torque grows with the rotor volume, roughly with diameter squared times length. That is why a slow machine has a very large diameter, while a fast machine of the same power is small.

## 7. Types of Electric Motors
The first branch is the supply. A **DC motor** needs a commutator to turn the supply current into alternating coil currents. An **AC motor** gets alternating currents directly. The cross-sections show how the types differ inside.

- **DC motor:** fixed poles with field coils. The rotor carries the current. Brushes and commutator are in the middle.
- **Synchronous motor:** three windings in the stator make a rotating field. The rotor is a magnet or an electromagnet and turns exactly with this field.
- **Induction motor:** the rotor has bars without any connection to the outside. It is a little slower than the field, and this slip induces the currents in the bars. Three-phase versions are common in industry. Single-phase versions are used in household machines. They have a main winding and a second winding for starting.
- **Special motors:** stepper, reluctance and similar machines. The figure shows a switched reluctance motor.

EE361 treats the DC motor; the AC machines come in EE362.

## 8. DC Machines
A loop on a round rotor sits in a uniform field that points up ($\hat{y}$). Wire 1 is at the angle $\alpha$ with its current into the page, wire 2 is opposite with its current out of the page.

Use $\vec{F} = I\,\vec{l}\times\vec{B}$. Into the page times up gives a force to the **right** on wire 1. Wire 2 gets the same force to the left. The forces cancel, the torques add:

$$T = -2 I B_0 R L \sin\alpha$$

The minus sign says the torque is clockwise for $0<\alpha<180°$. It is zero at $\alpha = 0$, and it would reverse after half a turn. To get a motor that keeps turning, the current must be reversed there. That is the job of the commutator.

## 9. Lorenz Force
The Lorentz force on a current is perpendicular to both the current and the field. With the **right hand**: thumb along the current, stretched fingers along the field, and the palm pushes in the direction of the force.

Written with the current density $\vec{J}$, the product $\vec{J}\times\vec{B}$ is a force per volume (N/m³). To get the force on a wire you still have to integrate over its volume, which is the next slide.

The usual mistake is to use the left hand with this assignment of fingers. The result is then exactly opposite. A left-hand rule exists too, but there the thumb is the force.

The video explains the magnetic force as an effect of relativity: a moving charge sees the charges in the wire at a slightly different density.

## 10. Lorenz Force in Macroscopic Scale
Integrate the force density over the conductor. If the current density is uniform and perpendicular to the field, the integral is a simple product:

$$F = J \cdot A \cdot l \cdot B = B I l$$

because $J \cdot A$ is the current. Only the length **inside the field** counts; the end connections of a coil produce no useful force.

Example: 100 A in a conductor of 0.2 m in a field of 1 T gives $F = 1\cdot100\cdot0.2 = 20$ N. One conductor gives a small force, so machines use many of them.

**The figure:** the field of the N pole points up and the current flows to the right. With the right hand, thumb to the right and fingers up, the palm pushes toward you. The force is perpendicular to both. The current flows along the whole wire, but only the part above the pole, the length $l$, feels the force.

## 11. DC Motor Animation
Follow one side of the coil. The field goes from N to S, to the right. On the left the current flows away from you, so the force points down. On the right the current comes toward you, so the force points up. The two forces make the coil turn anticlockwise.

Now watch the ring in front. It is split into two halves, and the brushes stand still. When a coil side passes from the N side to the S side, its half ring changes from one brush to the other, and the current in it reverses. So the side near N always has its current going in, and the torque never changes direction.

## 12. DC Motor Parts
- **Shaft:** takes the torque out.
- **Rotor coils (armature):** carry the main current, and the torque acts on them.
- **Commutator:** copper segments on the shaft, insulated from each other, connected to the coil ends.
- **Brushes:** stationary carbon blocks that press on the commutator and carry the current.
- **Stator or field coils:** make the magnetic field. Small motors use magnets instead.

The picture changes between coils as the rotor turns, but the brushes and the field stay in place.

## 13. DC Machine Parts
Two names say what a part does, two say where it is.

- **Armature:** the winding in which the main voltage is induced and which carries the load current. In a DC machine it is on the rotor.
- **Field:** the winding or magnet that makes the flux. In a DC machine it is on the stator.
- **Commutator and brushes:** reverse the coil current at the right position.

Why is the armature on the rotor? Its coils must see an alternating flux, and the commutator that rectifies the voltage must turn with them. In large synchronous machines it is the other way round: the field turns and the armature stands still.

**The figure** is a cut across the shaft. The field winding drives the flux from the N pole through the rotor to the S pole, and back through the two halves of the yoke. The dots and crosses are the armature currents: all conductors on the left carry current into the page, all on the right carry it out. This pattern stands still while the rotor turns through it, because each conductor changes its current when it passes the line of the brushes. The brushes are drawn on that line; in a real machine they sit where the ends of the coils on this line are connected.

## 14. DC Machine Parts
The machine is taken apart. The **frame** holds the machine and carries the flux from pole to pole, so it is made of steel and not of plastic. The **pole piece** spreads the flux over the armature, and the **field winding** sits around the pole.

The **armature** core is a stack of thin insulated steel sheets. It turns in a constant field, so every tooth sees an alternating flux, and solid steel would have large eddy currents. The poles see an almost constant flux.

## 15. Electric Commutator
The dark block is a carbon brush in its brass holder. The spiral spring presses it on the copper segments, and the braided copper wire carries the current, because the spring should not.

Carbon is soft, so the brush wears and not the commutator. It also has a contact resistance that helps to limit the current in the coil that is short-circuited during the change from one segment to the next. Brushes are the weak point of the DC machine: they wear, make dust and sparks, and limit speed and voltage.

## 16. DC Machine Working Principle
Check the picture with $\vec{F} = I\,\vec{l}\times\vec{B}$. The field goes from N (front right) to S (back left). The current runs away from the commutator in one side of the coil and back in the other side, so one force points up and the other down. Together they are a torque.

The force on each side stays vertical while the coil turns, but its lever arm changes. The torque is largest when the coil lies in the plane of the field, and zero when it stands perpendicular to it. Inertia carries the coil through this point, and the commutator reverses the current there.

## 17. Induced Voltage in a Rotating Coil
The same loop as before, but now we turn it and measure its voltage. The flux through the loop depends on its position. When both wires lie on the horizontal axis ($\alpha=0$), the loop faces the field and links the largest flux. When it stands vertical ($\alpha=90°$), no flux passes through it.

The voltage is the rate of change of the flux linkage. Notice that it is **zero** where the flux is largest, because there the flux does not change, and largest where the flux is zero.

## 18. How can you calculate maximum flux Phi_max?
Flux is flux density times the area it passes through. The loop is a rectangle: its width is the distance between the two wires, $2r$, and its length is the axial length $L$. When it faces the field, the area is $2rL$ and

$$\Phi_{max} = B\,(2 r L)$$

Do not use the surface of the cylinder ($\pi r L$ for half of it). In a uniform field only the area seen in the direction of the field counts. With curved poles and a radial field the result is different.

Ask first, then click. The figure shows the loop in the position $\alpha = 0$: every field line that hits the shaded rectangle passes through the loop.

## 19. Induced Voltage in a Rotating Coil
Start from $\Phi_{max} = 2\hat{B}rL$. With the coil turning at $\omega$, the flux through it is $\Phi_{max}\cos\omega t$, and Faraday's law gives

$$V_{coil} = -N\frac{d\Phi}{dt} = N\omega\Phi_{max}\sin\omega t$$

You get the same result from $e = Blv$: the wire speed is $v = \omega r$, there are two sides of length $L$ and $N$ turns, so the peak is $2N\hat{B}L\omega r = N\omega\Phi_{max}$.

Example: $\hat{B}=0.5$ T, $r=0.05$ m, $L=0.2$ m gives $\Phi_{max}=10$ mWb. With $N=20$ at 1500 rpm ($\omega=157$ rad/s) the peak voltage is 31.4 V.

**The curves:** the small pictures show the loop from its end. Lying flat, it links the whole flux and the voltage is zero. Standing upright, it links none, but its sides cut the field lines at full speed, so the voltage has its peak. The voltage follows the flux by 90°.

## 20. Induced Voltage Waveform
The voltage inside the coil alternates (dashed). The commutator exchanges the coil ends every half turn, exactly when the coil voltage passes through zero. The brushes therefore see $|\sin\omega t|$, a DC voltage with a large ripple.

It does the work of a full-bridge rectifier, but with moving contacts. There is one difference: a diode lets the current flow only one way, while the commutator works in both directions. That is why the same machine can be a generator and a motor.

## 21. Induced Voltage Waveform
The mean value of a rectified sine is its area over half a period divided by $\pi$:

$$E_{av} = \frac{1}{\pi}\int_0^{\pi}E_{max}\sin\theta\,d\theta = \frac{2}{\pi}E_{max} = 0.637\,E_{max}$$

With $E_{max} = N\omega\Phi_{max}$ this becomes $\frac{2}{\pi}N\omega\Phi_{max}$. The mean voltage is proportional to **speed** and to **flux**. Everything else is a property of the winding, and later it is put into one constant $K_a$. In the example of slide 19, $E_{av} = 0.637\cdot31.4 = 20$ V.

**The figure:** the average is the height of the rectangle that has the same area as the arch. The orange area above the red line fills the hatched gaps below it. The area under one arch of a sine with peak 1 is 2, its base is $\pi$, so the height is $2/\pi$.

## 22. How can you increase the torque of a DC Machine?
Think of the force on one conductor, $F = BIl$, and its lever arm $r$. With $Z$ conductors the torque is about $T = Z\,B\,I\,l\,r$. Every factor in this product is an answer: more conductors, more flux density, more current, more length, more radius. The next slide shows what limits each of them.

## 23. Ways to increase torque in a DC Motor?
- **Flux density:** iron saturates at about 1.5 to 2 T. Beyond that, more field current gives almost nothing.
- **Current:** the losses grow with $I^2R$, and the winding insulation has a temperature limit. For a short time you may exceed it, which is why motors have a higher peak torque.
- **Axial length:** torque grows in proportion to length.
- **Radius:** the lever arm grows, and so does the space for conductors. At the same current loading per metre of circumference the torque grows with $r^2$.

So the torque is roughly proportional to the rotor volume. More speed gives more power from the same machine, but not more torque.

**The four pictures** belong to the four lines. Below about 1.5 T the flux density follows the field current, above it the curve is flat. Twice the current gives twice the torque but four times the heat. Twice the length gives twice the torque.

Twice the radius gives **four** times the torque if the current per metre of circumference stays the same: there is room for twice the conductors, and each acts on twice the lever arm. The current per metre is limited by cooling, so it is the fair quantity to keep constant.

## 24. Torque in a DC Motor
**Waveform:** with a uniform field and a constant current the torque of one coil is $T_{max}|\sin\omega t|$, the same shape as the rectified voltage. It falls to zero twice per turn. This is a problem at start: a rotor that stops in this position does not start.

**How to smooth it:** use several coils at different angles, each with its own pair of commutator segments. When one coil gives no torque, another one gives its maximum. Pole shoes that follow the rotor surface help too, because then the field is radial and the torque is constant while a conductor is under the pole.

## 25. Torque in a DC Motor
Click 1 shows the answer: a rotor with many coils and a commutator with many segments. The sum of many shifted $|\sin|$ curves is almost constant. For $n$ equal coils spread evenly and connected in series, the sum has $2n$ small ripples per turn, and they get smaller as $n$ grows.

Only the few coils that pass under the brushes are being switched at any moment. All the others produce torque. That is why a real DC machine has a smooth torque and a nearly constant voltage.

## 26. Torque in a DC Motor: Ripple
Here is the answer to the last question as a calculation. $n$ equal coils are connected in series and spread evenly, so neighbouring coils are $\pi/n$ apart. The field is uniform and the current is constant.

**Why these limits?** Between two switching moments the signs of all terms are fixed, so the sum of the $n$ sines is again one sine. Its peak is $1/\sin(\pi/2n)$. The next coil is switched when the angle is $\pi/2n$ away from this peak, and there the sum is $\cos(\pi/2n)/\sin(\pi/2n)$. Check with $n=1$: maximum 1, minimum 0. With $n=2$: 1.414 and 1.

**Click 1:** every coil has the mean $2/\pi$, so $n$ coils have $n\cdot 2/\pi$.

**Click 2:** the exact ripple is $\frac{\pi}{2n}\tan\frac{\pi}{4n}$. For small angles the tangent equals its angle, and the result is $\pi^2/8n^2$. For one coil use the exact form: 157 %.

Twice the coils give a quarter of the ripple. The curves are divided by their mean to compare the shapes. The voltage at the brushes has exactly the same ripple, because it has the same form. Pole shoes make the real ripple smaller still; the slots of the rotor add another one.

## 27. Try it: DC Commutator
Start with one coil. The thin line is the voltage in the coil, the thick line is the voltage at the brushes. Look at the moment when the brushes change segments: the coil voltage passes through zero there. Drag the rotor to turn it by hand.

Then increase the number of coils and watch the ripple disappear, while the average comes close to the peak.

Under "More" you find two other views. With pole shoes the curve gets a flat top. The torque has the same shape as the voltage. That is no accident, because both come from the same $Blr$.

## 28. The Commutator in Practice: Sparking
**The live figure, left.** The brush collects the current of two parallel paths, 12.5 A from each side. Before the change the red coil belongs to the left path and carries $+I_c$. Then the brush touches both of its segments and short-circuits it. Afterwards the coil belongs to the right path and must carry $-I_c$.

The time for this is short: $T_c$ is the brush width divided by the speed of the commutator surface. A brush of 10 mm on a commutator of 100 mm diameter at 1500 rpm gives $T_c = 10\,\text{mm}/7.85\,\text{m/s} = 1.3$ ms.

**Right.** Without inductance the contact resistance alone divides the current in proportion to the two contact areas, and the current changes linearly (green). With inductance the change comes too late (red). At the end the leaving segment has almost no contact area left but still carries current. The voltage across this edge rises and it sparks. The spark burns the copper and the carbon.

**Click 1** gives a simple test. Compare the voltage $e_r$ with the drop of about 1 V at the brush contact.

- Reduce the speed to 1000 rpm: $e_r = 0.8$ V, and the coil current reaches its end value in time. No spark.
- Raise the speed: $T_c$ becomes shorter and $e_r$ grows. It grows with the current as well. This is the real limit of large and fast DC machines, not the torque.
- Switch the interpoles on. These are small poles between the main poles that carry the armature current. They induce a voltage opposite to $e_r$ in the short-circuited coil, and the current changes linearly.

Other remedies are carbon brushes with a high contact resistance and coils with few turns.

The curves solve $L_c\,di/dt + R_b\left[\frac{I_c+i}{1-t/T_c} - \frac{I_c-i}{t/T_c}\right] = 0$ with $R_b = 0.04\ \Omega$ (1 V at 25 A) and constant contact resistivity. Real brushes are not so linear, so take the shape and not the exact values.

## 29. DC Motor Equivalent Circuit Model
George Box was a statistician. His sentence is a good rule for engineers: a model leaves things out, and the question is whether they matter for your problem.

The circuit on the next slides ignores commutation ripple, brush voltage, iron losses, inductance and temperature. It still predicts speed, current and efficiency to within a few per cent. Know what the model leaves out, and you will know when it fails.

## 30. Simplest Equivalent Circuit of a DC Machine
In steady state the armature is a voltage source $E_a$ in series with the winding resistance $R_a$:

$$V_a = E_a + I_a R_a$$

$E_a$ is the sum of all induced conductor voltages between the brushes. With a permanent magnet the flux is constant, and $E_a$ depends on speed only. The arrow shows the motor convention: a positive $I_a$ flows into the plus terminal.

The inductance of the winding is missing because the current is constant. You need it for transients. $R_a$ is small, so a small change of $E_a$ changes the current a lot.

## 31. Induced Voltage in Armature
The average voltage of the simple coil was $\frac{2}{\pi}N\omega\Phi_{max}$. In a real machine the numbers of poles, conductors and parallel paths are different, but the form is the same: a constant times speed times flux.

For a winding with $Z$ conductors, $p$ poles and $a$ parallel paths, $K_a = \dfrac{Zp}{2\pi a}$.

- Use $\omega_m$ in **rad/s**: $\omega_m = 2\pi n/60$. Forgetting this is the most common mistake.
- $\Phi_{pp}$ is the flux of one pole in weber.
- Often only the product $K_a\Phi$ is given, in V·s/rad.

## 32. Induced Voltage in Armature: Derivation
The constant $K_a$ is not a measured number without meaning. It counts conductors, poles and paths.

**The figure** unrolls the air gap. Under a pole $B$ is nearly constant, between the poles it is zero. The shaded area times the length $l$ is the flux of one pole. Its average over the pole pitch $2\pi r/p$ is $B_{av}$. A conductor runs through this curve with the speed $v = \omega_m r$ and induces $e = Blv$.

**Click 1.** Insert $B_{av}$: the length $l$ and the radius $r$ cancel. Only flux, speed and number of poles are left. The shape of $B$ does not matter for the average.

**Click 2.** Between two brushes $Z/a$ conductors are in series. Each has a different voltage at this moment, but the sum of many conductors is their number times the average. Under the next pole the voltage has the opposite sign, and the winding connects these conductors in the opposite direction, so the voltages add.

**Click 3.** This is the motor of all examples that follow: 200 V, 50 A, 1500 rpm, $R_a = 0.2\ \Omega$. $K_a\Phi_{pp} = 63.7\cdot0.019 = 1.21$ V·s/rad, times 157.1 rad/s is 190 V. With $r = 0.1$ m and $l = 0.2$ m the average flux density is 0.6 T.

Check with the single coil: $N$ turns are $Z = 2N$ conductors in $a = 1$ path with $p = 2$. The formula gives $\frac{2}{\pi}N\omega\Phi$, as before.

## 33. DC Machines
Motor and generator are not two kinds of machine but two directions of power. Suppose a machine is connected to a constant voltage. When the load torque is removed and you begin to drive the shaft, the speed rises a little, $E_a$ becomes larger than $V_a$, and the current reverses. Now the machine generates.

No switch was operated. An electric car does this every time it brakes with its motor.

**The figure** shows the same machine twice, with the same field and the same direction of rotation. Compare the dots and crosses: only the armature current is reversed. With it the torque reverses (orange). In the motor it drives the rotation, in the generator it acts against it, and the shaft must be driven from outside.

## 34. Induced Voltage in Armature
The same equation again, because it is the first of the two that you need for every DC machine problem. A useful form for calculations is the ratio of two operating points, in which $K_a$ cancels:

$$\frac{E_2}{E_1} = \frac{\omega_2}{\omega_1}\cdot\frac{\Phi_2}{\Phi_1}$$

Example: a machine has 200 V at 1000 rpm. At 1500 rpm with the same field it has 300 V.

**The figure** is for the example motor with $K_a\Phi_{pp} = 1.21$ V·s/rad. At 1500 rpm it has 190 V, at half the speed 95 V. With half the flux the line is half as steep. You can measure this line on any machine: drive it, leave the armature open and read the voltmeter.

## 35. Equivalent Circuit of a DC Motor
Most larger machines have a field winding instead of magnets. The field circuit is separate: $V_f = I_f R_f$ in steady state. $L_f$ is drawn, but a constant current gives no voltage across it.

The field current sets the flux, and the flux couples the two circuits: it determines $E_a$ and the torque. The field winding needs only a small power, a few per cent of the rating, all of which becomes heat. It does not take part in the energy conversion, yet it controls it.

## 36. Equivalent Circuit of a DC Motor
Look at the sign of the current: $I_a = (V_a - E_a)/R_a$.

- $V_a > E_a$: the current flows into the plus terminal and the machine takes electrical power. **Motor.**
- $E_a > V_a$: the current flows out of it and the machine delivers power. **Generator.**

The difference between the two voltages is small. Example: $V_a = 200$ V, $R_a = 0.2\ \Omega$. With $E_a = 190$ V the motor takes 50 A. With $E_a = 210$ V, only about 10 % more speed, the generator delivers 50 A.

## 37. Losses in the Machine
Both windings heat up. The armature loss $I_a^2R_a$ changes with the load, and at rated load it is usually the largest loss. The field loss $I_f^2R_f$ is there even without load.

These are only the copper losses. There are also core losses in the armature iron, friction in bearings and brushes, windage, and the voltage drop of the brushes. They are treated together as rotational losses.

## 38. Electromechanical Power
Multiply the voltage equation by the current:

$$V_aI_a = E_aI_a + I_a^2R_a$$

The left side is the electrical input of the armature, the last term is heat. What is left, $E_aI_a$, is the power that crosses the air gap and becomes mechanical. A current that flows against an induced voltage converts electrical into mechanical power; it is the same as charging a battery, but here the energy goes to the shaft.

## 39. Electromechanical Power
$E_aI_a$ is the converted power in both modes.

- **Motor:** $I_a$ is positive, $E_aI_a$ goes from electrical to mechanical. The shaft gets $E_aI_a$ minus the rotational losses.
- **Generator:** $I_a$ is negative, and the power goes from mechanical to electrical. The shaft must supply $E_aI_a$ plus the rotational losses, and the terminals get $E_aI_a$ minus $I_a^2R_a$.

So $E_aI_a$ is always between input and output.

## 40. Torque Relations
Write the converted power twice, once mechanically and once electrically: $T\omega = E_aI_a$. Insert $E_a = K_a\omega\Phi_{pp}$ and the speed cancels:

$$T = K_a\Phi_{pp}I_a$$

The **same constant** appears in the voltage and the torque equation. In SI units $K_a\Phi$ in V·s/rad and in N·m/A is one number. So you can measure the torque constant of a motor with a voltmeter: turn it at a known speed and measure the open-circuit voltage.

## 41. Torque Proportional to Current
The torque depends on flux and armature current, and **not on speed**. If the flux is constant, the ammeter in the armature circuit is a torque meter.

Read it in the other direction too: the load decides the current. In steady state the motor torque equals the load torque, so $I_a = T_{load}/(K_a\Phi)$. A change of the supply voltage changes the speed, not the steady-state current. This surprises many students.

**Click 1** derives the torque a second time, without energy. One conductor carries $I_a/a$ and feels the force $B_{av}\,l\,I_a/a$ at the lever arm $r$. There are $Z$ of them. Insert $B_{av} = \Phi_{pp}\,p/(2\pi r l)$, and $r$ and $l$ cancel. The constant is the same $K_a = Zp/(2\pi a)$ as in the voltage. Force and voltage are two sides of the same interaction.

In the figure all forces push anticlockwise, on the left down and on the right up, because the current changes its sign together with the field. Conductors between the poles have no field and give no force.

**Click 2:** one conductor of the example motor gives only $0.6\cdot0.2\cdot12.5 = 1.5$ N. 400 of them at 0.1 m give 60.5 N·m.

## 42. What happens to DC motor at start-up?
At standstill there is no induced voltage, so only the small $R_a$ limits the current:

$$I_{start} = \frac{V_t}{R_a}$$

Example: 200 V and 0.2 Ω give 1000 A, twenty times a rated current of 50 A. The torque is twenty times the rated torque too, if the iron does not saturate. As the motor accelerates, $E_a$ grows and the current falls.

The current is dangerous for the winding, the commutator and the supply. Real drives start with a reduced voltage or, in older plants, with a series resistor that is removed in steps.

**The curves** are solved for the example motor with $J = 0.4$ kg·m² and half of the rated load torque. The inductance is neglected; with it the current needs some milliseconds to rise and its peak is a little lower. The current falls exponentially with the time constant $JR_a/(K_a\Phi)^2 = 55$ ms. After 0.2 s it is below the rated current.

## 43. What happens to DC motor at start-up? Starting Resistor
Older plants start their DC motors in this way, and the calculation is a good exercise on the equivalent circuit. $R_1, R_2, \dots$ are the **total** resistances of the armature circuit: 2.0, 1.125, 0.63, 0.36 and finally $R_a = 0.2\ \Omega$. The resistors in the figure are the differences.

**Click 1.** At a switching moment the speed cannot jump, so $V_t - E_a$ is the same before and after:

$$V_t - E_a = I_{min}R_1 = I_{max}R_2$$

Every step has the same ratio. After $n$ steps $R_1$ has become $R_a$, so the ratio is the $n$-th root of $R_1/R_a$.

**Click 2.** $I_{max}$ is twice the rated current here. $I_{min}$ must stay above the load current, otherwise the motor stops accelerating before the next step. If it is too low, use more steps.

The curves are solved with $J = 0.4$ kg·m² and half of the rated torque. The steps follow faster and faster, because a smaller resistance has a shorter time constant $JR/(K_a\Phi)^2$. The disadvantage is the heat: without load, the resistors and the armature together burn as much energy as the rotor receives. A converter starts the motor with a reduced voltage and without this loss.

## 44. Maximum Torque at Startup
An electric motor gives its maximum torque at zero speed. A combustion engine gives none there, so it needs a clutch and gears, and it reaches its best torque only at some thousand rpm. In a drag race the start decides.

The White Zombie of the videos is an old small car that was converted to electric drive with DC motors, and it beats much stronger cars over a short distance. The limits at the start are the current of the battery and controller, and the grip of the tyres.

## 45. You need to wait until EE362, but
Modern electric cars do not use DC motors with brushes. They use three-phase motors, with magnets or with an induced rotor current, fed by an inverter. The inverter does electronically what the commutator does mechanically: it sends the current to the right coil at the right time.

If you understand $E = K\omega\Phi$ and $T = K\Phi I$ here, you understand most of the behaviour of these motors too. The rotating field that they need is the subject of EE362.

## 46. Tesla vs Lamborghini LP570-4 Super Trofeo
The comparison is the same as before: full torque from standstill against an engine that must first come up to speed. Over a short distance the electric car wins; at very high speed the power decides, not the torque.

Check the 3.4 s for 0 to 100 km/h: the mean acceleration is $27.8/3.4 = 8.2$ m/s², or 0.83 g. That is close to what ordinary tyres can transfer to the road, so four driven wheels help more than extra motor torque would.

## 47. Try it: DC Motor Operating Point
Set the voltage and field, then change the load torque. The operating point is where the motor line crosses the load line.

- Raise the load: the speed falls a little and the current grows.
- Lower $V_a$: the line moves in parallel to lower speeds.
- Reduce the field: the no-load speed rises and the line becomes less steep in torque per speed.
- Open "More" and choose the driven shaft: the current becomes negative and the machine generates.

Then choose "Start from rest" and look at the current at zero speed.

## 48. Summary
Two equations and one circuit:

$$E_a = K_a\omega_m\Phi_{pp},\qquad T = K_a\Phi_{pp}I_a,\qquad V_a = E_a + I_aR_a$$

Speed goes with voltage, torque goes with current. To solve a problem, find $K_a\Phi$ from a known operating point, find the current from the torque, then $E_a$ from the circuit, and the speed from $E_a$.
