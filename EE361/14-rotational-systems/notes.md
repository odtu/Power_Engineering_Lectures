## 2. Example
This slide is empty; the example is solved on the board. A good warm-up is the junkyard magnet of the last lecture: find $L(g)$, differentiate, and get $f = -\mu_0 N^2 I^2 A/(4g^2)$. Then replace $NI$ by the flux density, $B = \mu_0 N I/(2g)$. The result is $f = -2 \cdot \dfrac{B^2}{2\mu_0} A$, one term for each pole. The next slide explains this pressure.

## 3. Magnetic Stress (or Pressure)
Move an iron surface of area $A$ by $dx$ at constant flux. The gap volume shrinks by $A\,dx$, and the energy stored in it, $\frac{B^2}{2\mu_0} A\,dx$, is released as mechanical work. So the force per area is $B^2/2\mu_0$.

"Independent of area" means that the pressure depends only on the flux density. The force does depend on the area.

The formula needs $B$ perpendicular to the surface and iron with $\mu \gg \mu_0$. For two poles add both forces. A common mistake is to use $H$ of the iron; $H$ and $B$ here are the values in the air gap.

**Click 2** adds the derivation, and the figure shows it. The green slice is the volume $A\,dx$. The iron has no field energy, because $\mu \rightarrow \infty$. At constant flux $B$ stays the same in the rest of the gap, and the source delivers nothing. Therefore the energy of the slice must appear as work.

## 4. Example: Magnetic Pressure
With exact numbers: $1/(8\pi \cdot 10^{-7}) = 398$ kPa, and on $0.01\ \mathrm{m}^2$ this is 3.98 kN, the weight of 406 kg. At 1.6 T the pressure is $1.6^2 = 2.56$ times higher, 1.02 MPa.

Because iron saturates near 2 T, magnetic pressure cannot grow much beyond this. A hydraulic cylinder works at 20 MPa and more. This is why hydraulic machines are smaller for the same force, and why the size of an electric motor is given by its torque.

The curve is $B^2/2\mu_0$. The grey zone marks where ordinary electrical steel is saturated. It sets the practical limit of 1 to 1.5 MPa.

## 5. Magnets
A bare magnet has a long return path through air. A steel backplate gives the flux on the back side an easy path, so more flux comes out at the front. The magnet holds better, and less field leaks to the back. The photo shows a magnet of a hard disk drive on such a plate.

Magnets attract when opposite poles face each other, because the flux can pass from one to the other and the reluctance falls when they come closer. With equal poles the fluxes are pressed sideways; the energy falls when the distance grows, so they repel.

## 6. Mechanical Power & Energy
Each linear quantity has a rotational partner: $x \leftrightarrow \theta$, $v \leftrightarrow \omega$, $F \leftrightarrow T$, and the mass $m$ becomes the inertia $J$. The product force times speed becomes torque times angular speed.

**The figure** has one example of each. A force of 100 N that pulls a body at 2 m/s gives 200 W. A torque of 10 N·m on a shaft that turns at 157 rad/s gives 1571 W.

Use radians per second: $\omega = 2\pi n/60$ with $n$ in rpm. The 157 rad/s of the figure are 1500 rpm.

The forms $W = Fx$ and $W = T\theta$ hold only for constant force and torque. Otherwise the integral must be used, and in reluctance machines the torque depends strongly on the angle.

## 7. Linear Acceleration
Torque accelerates inertia as force accelerates mass. $J = \int r^2\,dm$ counts mass far from the axis more: a solid cylinder has $J = \tfrac12 m r^2$, so doubling the radius at constant length multiplies $J$ by 16.

In the equation $T$ is the net torque, motor torque minus load torque and friction. Example: 5 N·m on $0.01\ \mathrm{kg\,m^2}$ gives 500 rad/s², so the machine reaches 157 rad/s in about 0.3 s.

The figure shows this run-up. The motor gives 6 N·m and the load takes 1 N·m, so 5 N·m are left for the inertia. The speed rises in a straight line, 500 rad/s², and reaches 157 rad/s after 0.31 s. Then the motor torque is reduced to the load torque, and the speed stays constant. A motor at constant speed needs torque only for the load and the friction.

## 8. What would happen in this circuit?
The coil drives flux through the stator, across two air gaps and through the rotor. The rotor is only a piece of iron, without winding and without magnet. In the drawn position the flux has to take a longer path through air.

The rotor turns anticlockwise, back towards $\theta = 0$, where its axis lies along the stator axis and the gap is smallest. It swings around this position and stops there when friction has taken the energy. Reversing the current changes nothing.

## 9. Can you guess the torque expression?
The inductance is highest when the rotor is aligned ($\theta = 0^\circ$, $180^\circ$) and lowest at $90^\circ$. The simplest function with this period is $L(\theta) = L_0 + L_2\cos 2\theta$. Then

$$T = \frac{i^2}{2}\frac{dL}{d\theta} = -L_2\, i^2 \sin 2\theta$$

For small positive $\theta$ the torque is negative, so it pulls back to alignment. It is zero at $0^\circ$ (stable) and at $90^\circ$ (unstable), and largest at $45^\circ$. The factor 2 appears because the rotor looks the same after half a turn.

## 10. Rotational Systems
The two forms from the last lecture, as a reminder, next to the plunger they were used for. The plunger moves along $x$, and the force acts in the direction of $x$.

With the flux held constant, use the stored energy and a minus sign. With the MMF held constant, use the co-energy and no minus sign. Both give the same force.

The constant quantity is part of the calculation, not of the machine: it tells you which variable to keep when you differentiate.

## 11. Rotational Systems
Now the moving part turns. Its position is the angle $\theta$ between the stator axis and the rotor axis.

Mechanical work is $T\,d\theta$ instead of $f\,dx$, and nothing else in the energy balance changes. So the derivative with respect to $\theta$ gives the torque directly in N·m, provided that $\theta$ is in radians.

There is no need to find the forces on the rotor surface and multiply by the radius. The energy method includes this already.

## 12. Rotational Systems
For linear systems insert $W = \tfrac12 \mathcal R\,\Phi^2$ or $W' = \tfrac12 L i^2$. The second form is the one you will use most.

**The figure** shows that both give the same torque. The small pictures above show the rotor at five angles, with the poles above and below it. In line with the poles ($\theta = 0$) the reluctance is smallest and the inductance is largest.

The example has 100 turns and 5 A. At $\theta = 30^\circ$ the inductance is 0.4 H, so $\Phi = Li/N = 20$ mWb.

- **Upper curve:** the reluctance rises by $21.7 \cdot 10^3$ 1/H per radian. $T = -\tfrac12 \cdot 0.02^2 \cdot 21700 = -4.3$ N·m.
- **Lower curve:** the inductance falls by 0.35 H per radian. $T = \tfrac12 \cdot 5^2 \cdot (-0.35) = -4.3$ N·m.

The minus sign means against $\theta$: the rotor turns back to the aligned position.

In general: $L = N^2/\mathcal R$, so $\dfrac{dL}{d\theta} = -\dfrac{N^2}{\mathcal R^2}\dfrac{d\mathcal R}{d\theta}$, and with $\Phi = Ni/\mathcal R$ the second form turns into the first.

No torque without a change of inductance: a round iron rotor in a round stator gives $dL/d\theta = 0$ and no reluctance torque.

## 13. Reluctance Torque: From L(θ) to T(θ)
Read the two plots together. The torque is the slope of the inductance curve, multiplied by $\tfrac12 i^2$.

- $L_0$ is the average inductance. It gives no torque, because its derivative is zero. $L_2$ is half the difference between the aligned and the unaligned inductance. Only this difference makes torque.
- **Click 1:** the derivative of $\cos 2\theta$ is $-2\sin 2\theta$, and the 2 cancels the factor $\tfrac12$.
- **Stable and unstable points:** at 0° and 180° (green dots) the torque pushes back from both sides. At 90° (red circles) it pushes away on both sides. A rotor at rest exactly at 90° does not move, but the smallest disturbance turns it.
- **Click 2:** the green and the red areas are equal. A constant current gives no continuous rotation.
- **Click 3:** $T_{max} = L_2 i^2 = 0.2 \cdot 25 = 5$ N·m. The curves are drawn with $L_0 = 0.3$ H.

The real inductance also contains higher harmonics, because poles have edges. The period and the zero crossings stay the same. The core is assumed to be linear.

## 14. How can we achieve a constant rotation?
With constant current the rotor locks at the aligned position. To keep it turning, the attracting position must move ahead. A variable reluctance motor has several phases and more than one pair of poles, and an electronic switch feeds the phase whose poles lie just ahead of the rotor poles.

In the animation the green windings are the ones that carry current. Watch the sequence of the stator phases and the direction in which the rotor turns. The next slide lets you control the switching.

The magnetorquer behind the link uses another torque: a coil turned by the earth's field.

## 15. Switched Reluctance Motor, live
The machine has 6 stator and 4 rotor poles. Each phase conducts for 30° while the rotor poles approach it, so its inductance rises and the torque is positive. Then the next phase takes over.

- The rotor turns anticlockwise, but the energized poles step clockwise, A, C, B. Each step moves the rotor by only 30°.
- Choose "Only one fed": the average torque is zero.
- Move the switch-off angle to negative values. The current then flows after alignment, where $L$ falls, and part of the torque brakes the rotor.

The controller must know the rotor position, so this motor needs a sensor or an estimator.

## 16. In Practice: the Current Needs Time
The animation on the previous slide lets the current follow the switch. This slide shows one phase of a real 6/4 machine, computed with its voltage equation.

- **Click 1:** the last term is the motional voltage. It exists because $\lambda = L(\theta)\,i$ and $\theta$ changes with time.
- **Click 2, grey curves:** the switch turns off at −2°, where the inductance reaches its maximum. The converter applies the negative supply voltage, but the current needs until 25° to reach zero. During this time $dL/d\theta < 0$, and the red area is negative torque.
- **Click 3, blue curves:** the switch turns off at −10°. Some positive torque is lost, but the tail almost disappears. The average torque of the phase rises from 0.90 to 1.31 N·m.

Data: 300 V supply, $R = 1\ \Omega$, $L$ between 10 and 80 mH, 1500 rpm, switch on at −30°. $L$ changes linearly and does not depend on the current. In a real machine saturation is strong, and the best angles are found by simulation or by measurement. At higher speed the same time is a larger angle, so both switching angles must be advanced.

## 17. Stepper Motor (PM Rotor)
The coils are switched on one after the other, and the magnet turns until its poles face the energized coil. With four coils each step is 90°. Count the steps and you know the position without a sensor, as long as the load torque is not too high.

Feeding two neighbouring coils with different currents places the rotor between them. This is micro-stepping. Real stepper motors have many small teeth and reach steps of 1.8°.

The torque of the magnet depends on the direction of the current; that of a toothed iron rotor does not.

## 18. Reluctance Motors
The photo shows the parts of a switched reluctance motor. The stator has thick poles with one simple coil on each. The rotor is a stack of steel sheets with teeth, without winding, magnets or cage.

This makes it cheap, robust and suitable for high temperature and high speed. The price is torque ripple, acoustic noise and the need for a power electronic converter that knows the rotor position.

## 19. Reluctance Motors
The end of this machine is cut open. The rotor sheets have curved slots, called flux barriers. Flux passes easily along the steel bridges between them and badly across them, so the rotor has an axis with high and an axis with low inductance.

This is a synchronous reluctance motor. The stator is that of an ordinary three-phase machine, with a rotating field, and the rotor follows it at the same speed. There is no current in the rotor and therefore almost no rotor loss, which gives a high efficiency class and cooler bearings.

## 20. Who is this guy?
This is James Dyson, the inventor of the bagless vacuum cleaner, with one of his motors. The next slides show the motors that his company develops.

## 21. James Dyson
In a vacuum cleaner the fan must move a lot of air with a small motor. Power is torque times speed, and torque decides the size of a motor. If the speed is ten times higher, the same power needs about one tenth of the torque and a much smaller machine.

The videos show motors built for very high speed. At such speeds brushes would wear out quickly, so the current is switched by electronics.

## 22. Dyson uses Switched Reluctance Motors
The exploded view shows a motor with electronic switching: housing, impeller, stator with coils, and a compact rotor on a thin shaft. A solid steel rotor without windings fits high speed, because nothing on it can come loose.

The switched reluctance principle needs only one or two phases for a fan, since the starting torque is low and the direction is always the same. Not every "digital motor" is of this type: many high speed appliance motors use a permanent magnet rotor. The switching by rotor position is the same idea in both.

## 23. Reluctance Motor Example
Take $L(\theta) = L_0 + L_2\cos 2\theta$, so $T = -L_2\,i^2\sin 2\theta$.

- **Constant current:** over one turn the positive and negative parts cancel. The average torque is zero.
- **Sinusoidal current** $i = \sqrt2\,I\cos\omega t$ with $\theta = \omega_m t - \delta$: here $i^2 = I^2(1 + \cos 2\omega t)$. The product of $\cos 2\omega t$ and $\sin(2\omega_m t - 2\delta)$ has an average on a turning rotor only if $\omega_m = \omega$, forward or backward. Then

$$T_{avg} = \tfrac12 L_2 I^2 \sin 2\delta$$

The motor runs only at synchronous speed, does not start by itself, and gives its highest torque at $\delta = 45^\circ$. The links give torque graphs and solutions.

## 24. Reluctance Motor: Average Torque with AC
This is the solution of the second case of the example.

- **Click 1:** at $t = 0$ the current has its peak and the rotor is still $\delta$ before alignment. $\omega_m$ is the mechanical speed in rad/s.
- **Click 2:** the factor 1 gives a plain sine, whose average is zero as long as the rotor turns. The other term is a product: $\cos a \sin b = \tfrac12[\sin(a+b) + \sin(b-a)]$. The difference frequency is $2(\omega_m - \omega)$. Only when it is zero does a constant remain, $\tfrac12\sin(-2\delta)$.
- **Click 3:** the two minus signs cancel. A positive $\delta$ gives motor operation: the current peaks before the poles are aligned.
- **Click 4:** $\tfrac12 \cdot 0.2 \cdot 25 = 2.5$ N·m.

The figure shows both cases, computed over five periods. At synchronous speed almost the whole torque is positive. At 60 % of synchronous speed the positive and negative parts cancel. So this motor cannot start by itself. When the load rises, $\delta$ grows, and beyond 45° the motor falls out of step. Rotation in the other direction with $\omega_m = -\omega$ is also possible.

## 25. Try it: Reluctance Motor
Begin with direct current and turn the rotor by hand: the torque changes sign four times per turn. Then choose "AC sine". With the speed ratio $\omega_m/\omega = 1$ the average torque is not zero, and it changes with the angle $\delta$. At any other speed the turning rotor gives no average torque.

With "Pulsed" the current flows only during rising inductance, and the machine works at any speed. This is the step from a synchronous reluctance machine to a switched one.

"Rotor shape" opens three other rotors. The round rotor gives no torque in any mode.

## 26. Summary
The rotor moves to the position with the largest inductance and the smallest reluctance. At constant flux this lowers the stored energy, at constant current it raises the co-energy.

For calculations: find $L(\theta)$, differentiate, multiply by $\tfrac12 i^2$. For continuous rotation: change the current with the position of the rotor, so that it flows while $dL/d\theta > 0$. The next lecture adds a second winding on the rotor.
