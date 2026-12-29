## 2. Operation Principle of DC Motors
A conductor of length $l$ with current $I$ in a field $B$ feels the force

$$\vec F = I\,\vec l\times\vec B, \qquad F = BIl\sin\alpha$$

The formula on the slide uses the current density $\vec J$ and gives the force per volume. Integrate it over the conductor to get the formula above. The name is Lorentz force, after Hendrik Lorentz.

The right hand in the figure shows the directions: thumb along the current, fingers along the field, and the force comes out of the palm. The force is largest when conductor and field are perpendicular ($\alpha=90°$). All electric machines are built this way.

## 3. DC Machine Working Principle
The coil lies between a north and a south pole. The current flows away from us in one side and towards us in the other, so the two forces have opposite directions and turn the coil.

After half a turn each side is under the other pole. With an unchanged current the torque would now turn the coil back. The commutator prevents this: the split ring reverses the coil current exactly when the coil passes the neutral position. The torque keeps its direction.

The brushes stand still and the ring turns. The current in the coil is alternating, only the current at the terminals is dc.

## 4. DC Commutator, live
Rotate the coil and watch the voltage at the brushes. The thin line is the voltage of the coil, the thick line the voltage after the commutator.

- With **one coil** the commutator only rectifies the sine. The voltage falls to zero twice per turn.
- Add more coils. The ripple falls quickly, because another coil is always near its maximum. Real motors have many coils and commutator segments, so the voltage is almost pure dc.
- Change to the torque plot (button *More*). It has the same shape, because voltage and torque come from the same product of flux and conductors.

## 5. Ways to increase torque in a DC Motor?
All four follow from $T = r\cdot F = r\cdot BIl$ per conductor.

- **Click 1:** more flux density. Stronger magnets or a smaller air gap. Saturation of the iron limits it to about 1 T in the air gap.
- **Click 2:** more current. The copper loss grows with $I^2$, so cooling is the limit. A short overload is possible.
- **Click 3:** a longer machine. The force grows in proportion to $l$.
- **Click 4:** a larger radius. The lever arm grows, and there is more space for conductors on the circumference. For the same current per length of circumference the torque grows with $r^2l$.

The torque therefore depends on the rotor volume. For high power from a small motor, raise the speed.

The figure shows the four quantities at one rotor. $B$ enters the surface radially, $I$ flows along the conductors, and the force $F$ on each conductor is tangential. For one conductor $F=BIl$ and $T=F\,r$.

## 6. Torque Depends on the Rotor Volume
The previous slide lists four ways to raise the torque. This slide puts them into one formula.

**Click 1.** Think of the current as spread evenly over the circumference. One square metre of the surface then feels the tangential force $BA$. $B$ is the mean flux density at the rotor surface.

**Click 2.** Multiply by the surface and the lever arm. $2\pi r^2l$ is twice the volume $\pi r^2l$. Length and radius are contained only in the volume, so both rotors in the figure give the same torque.

**Click 3.** Saturation limits $B$, cooling limits $A$. The value of 10 kPa is typical for a small air-cooled motor. Large machines with good cooling reach several times more.

The power is $T\omega$, so a fast motor with a gearbox is smaller than a slow motor without one. The long, thin rotor has one advantage: its inertia, which is proportional to $r^4l$, is lower. Servo motors are therefore long and thin.

## 7. DC Machine Parts
The section shows a small motor with permanent magnets.

- **Stator:** the outer case carries the magnets and closes the magnetic circuit. The magnet holders keep them in place.
- **Rotor (armature):** a stack of laminated iron with the winding in its slots. The iron is laminated because it sees an alternating flux as it turns.
- **Commutator and brushes:** they carry the current from the fixed terminals to the rotating winding. Springs press the brushes on the commutator. Brushes wear and need replacement.
- **Capacitor ("condensor"):** it reduces the radio interference from the sparks at the brushes.

In larger motors a field winding replaces the magnets.

## 8. Model of DC Motors
A quotation of the statistician George Box: "All models are wrong but some are useful."

The equivalent circuit on the next slide ignores the brush voltage drop, the armature reaction, the iron loss and the change of resistance with temperature. It is still good enough to calculate speed, torque and current within a few percent.

An engineer should know what a model leaves out, and when this matters.

## 9. Simplest Equivalent Circuit of a DC Machine
The armature is a resistance $R_a$ in series with a voltage source. The source $E_b$ is the voltage induced by the rotation. It is called back emf, because in a motor it acts against the supply voltage.

$$V = E_b + I R_a$$

**Click 1.** With constant flux, as with permanent magnets, $E_b$ is proportional to the speed. The current follows from the difference of two voltages: $I=(V-E_b)/R_a$. $R_a$ is small, so a small change of speed gives a large change of current.

In a transient the armature inductance $L_a$ must be added in series.

## 10. Induced Voltage in Armature
**Click 1.** The voltage of a conductor that moves through a field is $Blv$. The sum over all conductors between the brushes is proportional to the flux per pole and to the speed.

**Click 2.** $K_a$ depends only on the construction: with $p$ poles, $Z$ conductors and $a$ parallel paths, $K_a=\dfrac{pZ}{2\pi a}$.

- $\omega_m$ must be in rad/s: $\omega_m = 2\pi n/60$. The usual mistake is to insert rpm.
- $\Phi_{pp}$ is the flux per pole in Wb. In a machine with a field winding it follows the field current until the iron saturates.

The upper plot shows the first dependence: at constant flux the voltage is proportional to the speed, here 2 V per rad/s at rated flux. The lower plot shows the second one, at constant speed. The flux follows the field current only until the iron saturates. The curve does not start at zero, because the iron keeps a small residual flux. The lower curve is a typical one for a motor of this size.

## 11. Where Does the Armature Constant Come From?
The drawing shows two poles and the armature surface, unrolled into a plane.

**Click 1.** The flux density is high under the pole shoe and zero between the poles. Only its average over the pole pitch matters, because the brushes always collect the voltages of all conductors under one pole. The blue area times the length is the flux per pole.

**Click 2.** The winding has $a$ parallel paths. Each path contains $Z/a$ conductors in series. Radius and length disappear, and only the flux remains. $p$ is the number of poles.

**Click 3.** With these numbers $E_a=2.0\cdot104.7=209$ V at 1000 rpm. The value $K_a\Phi_{pp}=2$ V·s is used in all examples of this lecture, with $R_a=0.1\ \Omega$ and a rated current of 100 A.

Under the north pole all currents point towards the reader, under the south pole away from him. The commutator keeps this pattern although the conductors move.

## 12. DC Machines
The direction of the armature current decides the mode.

- **Click 1, motor:** $V_t>E_a$. The current flows into the machine, and the torque drives the shaft.
- **Click 2, generator:** $V_t<E_a$. The current flows out, and the torque brakes the shaft.
- **Click 3:** the same machine, the same connections. If a load pulls the shaft faster than the no-load speed, or if we lower the terminal voltage, the motor becomes a generator at once.

This is the basis for regenerative braking in the next lecture.

Compare the two circuits. The terminal voltage is 220 V in both. The only difference is the speed: at $E_a=210$ V a current of $(220-210)/0.1=100$ A flows into the machine, at $E_a=230$ V the same current flows out. A change of the speed by 10 % turns full motor load into full generator load.

## 13. Electromechanical Power
Multiply the voltage equation $V_a = E_a + I_aR_a$ by $I_a$:

$$V_aI_a = E_aI_a + I_a^2R_a$$

**Click 1.** The left side is the armature input power. The part $I_a^2R_a$ becomes heat. The rest, $E_aI_a$, is converted to mechanical power. On the slide the loss term is written without the square; it must be $I_a^2R_a$ to be a power.

The field circuit on the right takes the power $V_fI_f$. All of it becomes heat, because a constant field needs energy only once, when it is built up.

## 14. Electromechanical Power
$E_aI_a$ is the power at the border between the electrical and the mechanical side.

- $E_a$ and $I_a$ in opposition, as in the figure: the source $E_a$ absorbs power, and the machine is a motor.
- $I_a$ reversed: $E_a$ delivers power, and the machine is a generator.

Not all of this power reaches the shaft of a motor. Friction, windage and iron loss are still subtracted. In a generator they are added to the required shaft power.

## 15. Torque Relations
The converted power is the same seen from both sides.

**Click 1.** Electrical side: $E_aI_a$. Mechanical side: $T\omega$.

**Click 2.** Insert $E_a=K_a\omega\Phi_{pp}$.

**Click 3.** The speed cancels: $T=K_a\Phi_{pp}I_a$.

The same constant $K_a\Phi_{pp}$ appears in both equations. In SI units the voltage constant in V·s/rad and the torque constant in N·m/A have the same value. Data sheets give the voltage constant often in V per 1000 rpm, so convert it first.

## 16. Torque Proportional to Current
With constant flux the torque depends only on the armature current. The speed does not matter.

Two conclusions for drives:

- **To control the torque, control the current.** This is the inner loop of every dc drive.
- **The load decides the current.** In steady state $T=T_{load}$, so $I_a=T_{load}/(K_a\Phi_{pp})$. A higher supply voltage gives a higher speed and not a higher steady current.

The torque changes as fast as the current, within milliseconds. This made the dc motor the standard for controlled drives for a long time.

In the figure the grey line is the ideal case. The blue curve shows a real motor without compensation winding. Above the rated current the armature reaction saturates a part of the poles, the flux falls, and the torque stays below the line: 1.85 times the current gives 1.6 times the torque, as in the table at the end of this lecture. The red curve is a series motor. Its flux grows with the same current, so the torque rises with the square of the current at first and more slowly when the iron saturates.

## 17. What happens to DC motor at start-up?
**Click 1 and 2.** At standstill there is no back emf.

**Click 3.** Only $R_a$ limits the current. Example: $V_t=220$ V and $R_a=0.1\ \Omega$ give $I_a = 2200$ A. If the rated current is 100 A, this is 22 times as much.

The torque is very high at this moment, but the commutator, the brushes and the shaft would be damaged. In practice the current must be limited with a series resistor or, better, with a lower voltage: 20 V are enough for 200 A in the example. A chopper with current control does this automatically.

The figure compares two starts of a 220 V motor with $R_a=0.1\ \Omega$, $L_a=5$ mH, $K_a\Phi_{pp}=2$ V·s, $J=5$ kg·m² and 100 N·m of load. With full voltage the current reaches 1500 A, 15 times the rated value. It does not reach 2200 A, because the inductance slows its rise and the motor is already turning after 0.1 s. With the limit of 200 A the torque is constant and the speed rises in a straight line, in about 1.7 s.

## 18. Speed Control of DC Motors
Solve the voltage equation for the speed:

$$\omega_m=\frac{V_t-I_aR_a}{K_a\Phi_{pp}}=\frac{V_t}{K_a\Phi_{pp}}-\frac{R_a}{(K_a\Phi_{pp})^2}T$$

- **Click 1:** $V_t$ moves the no-load speed in proportion.
- **Click 2:** a smaller $I_f$ reduces the flux and raises the speed.
- **Click 3:** drives use the voltage up to the rated speed, and the field above it.

A series resistor in the armature is the third term in the formula. It works, but it wastes energy.

## 19. The Speed Equation
**Click 1.** The voltage equation and the torque equation together give the speed as a function of voltage, flux and torque. This one line contains all methods of speed control.

**Click 2.** Look where each quantity appears:

- $V_t$ is only in the first term. A lower voltage moves the line down without changing its slope.
- $\Phi_{pp}$ is in both terms. A weaker field raises the no-load speed, but the line becomes steeper.
- A resistor in series with the armature is only in the second term. It changes the slope, and all its effect is loss.

**Click 3.** The speed falls by only 5 rad/s, less than 5 %, from no load to rated load. The vertical axis starts at 80 rad/s, so that the slope is visible.

In real motors the armature reaction weakens the flux at high current. This raises the first term and can make the line flat or even rising, which is an unstable operation with some loads.

## 20. Armature Voltage Control
The no-load speed is proportional to the voltage, so the speed can be set from standstill to the rated value. The flux stays at its full value, so the motor can give its rated torque at each speed.

It is commonly used because power electronics makes a variable dc voltage cheaply: a chopper from a dc source, a thyristor rectifier from an ac source.

The upper limit is the rated voltage. The insulation and the commutator do not allow much more.

The figure is calculated with $R_a=0.1\ \Omega$ and $K_a\Phi_{pp}=2$ V·s. The two lines are parallel. The distance is the drop $R_aI_a=10$ V. It is unimportant at 220 V, but at 20 V it is half of the voltage. At low speed a drive must therefore measure the speed or compensate this drop, otherwise the speed depends strongly on the load.

## 21. Armature Voltage Control
**Separate excitation (left):** the lines are parallel. The slope $R_a/(K_a\Phi)^2$ does not depend on the voltage. The speed drops only a little from no load to full load.

**Series excitation (right):** the armature current is also the field current. Without saturation $T\propto I^2$, so

$$\omega\approx\frac{V}{\sqrt{K\,T}}-\frac{R}{K}$$

The speed falls strongly with the torque, and the torque at low speed is high. This suits traction and cranes. At no load the speed grows without limit, so a series motor must never run without load.

A lower voltage moves the curves down in both cases.

## 22. Field Current Control
**Click 1.** The field current is small, a few percent of the armature current, so a small resistor or converter is enough.

**Click 2 and 3.** Less flux gives less back emf at the same speed. The armature current rises, the motor accelerates, and a new balance appears at a higher speed.

**Click 4.** The range is narrow. Downwards the iron saturates, so the flux cannot rise much above its rated value. Upwards commutation, centrifugal force and the falling torque set the limit.

Never open the field circuit of a running motor. The flux falls to the small residual value and the speed or the current rises to a dangerous value.

The figure shows the order of events after the field voltage is reduced to 80 % at $t=0.5$ s. The load torque is constant at 150 N·m. The flux falls slowly with the time constant $\tau_f=1$ s. The back emf falls with it, and the current rises from 75 A to 125 A, because the difference $V_t-E_a$ is small and very sensitive. More current gives more torque, and the motor accelerates. At the end the speed is 24 % higher. The current stays at 94 A, because less flux needs more current for the same torque. The calculation assumes that the flux is proportional to the field current.

## 23. Field Current Control
With $\phi_r>\phi_1>\phi_2$ the speed rises when the flux falls.

**Separate excitation:** the no-load speed is $V/(K\phi)$. The slope is $R_a/(K\phi)^2$, so the lines for a weaker field are steeper. Compare this with voltage control, where the slope stays the same.

**Series excitation:** a resistor parallel to the field winding takes a part of the current. The flux is smaller for the same armature current, and the curve moves up.

For the same torque a weaker field needs more current, because $T=K\phi I_a$. The rated current is therefore reached at a smaller torque.

## 24. Voltage and Field Control, live
Change the armature voltage first, then the field.

- Voltage: the line moves parallel to itself.
- Field: the line moves up **and** becomes steeper.
- Raise the load torque: the speed falls a little and the current rises. The bars show the power balance between input, copper loss and mechanical output.
- Drive the shaft (button *More*), or lower the voltage while the motor turns: the current becomes negative and the motor generates.
- Use "Start from rest" without the current limit to see the starting current, then switch the limit on.

## 25. Field Current Control
**Click 1.** $L_f$ is much larger. The field winding has many turns of thin wire around iron poles, and $L\propto N^2$. Here $L_f=20$ H and $L_a=5$ mH.

**Click 2.** The time constants are

$$\tau_a=\frac{L_a}{R_a}=\frac{0.005}{0.1}=50\ \text{ms}, \qquad \tau_f=\frac{L_f}{R_f}=\frac{20}{20}=1\ \text{s}$$

The field current is twenty times slower. After a step of the field voltage it needs about 3 to 4 seconds to settle.

So the field converter is small and cheap, but the control is slow. Fast torque control always uses the armature current, with a constant field.

## 26. Dynamic Model of the DC Motor
So far every equation was for the steady state. For the control we also need the time behaviour. $K=K_a\Phi_{pp}$ is constant, because the field is constant.

The armature inductance gives the first differential equation, the inertia the second. In the block diagram each of them is one block. The back emf returns from the speed to the input. The motor therefore contains a feedback loop, even without a controller, and this is why its speed changes so little with the load.

**Click 1.** Two time constants describe the motor. $\tau_a$ is the electrical one. $\tau_m$ is the electromechanical one: the time in which the unloaded motor would reach its final speed if the starting current $V/R_a$ stayed constant.

**Click 2.** Set $T_L=0$ and eliminate the current: $I_a=Js\,\omega_m/K$. Insert this in the voltage equation:

$$V_t=\left[\frac{Js}{K}(L_as+R_a)+K\right]\omega_m$$

Divide by $K$ and use the time constants. For $s=0$ the gain is $1/K$, as in the steady state. Friction is neglected.

## 27. Step Response: When Does the Speed Oscillate?
The voltage rises suddenly by 20 V. The final change of the speed is $20/K=10$ rad/s for each inertia.

**Click 1.** The denominator of the transfer function has the standard form of a second-order system. The damping depends only on the ratio of the two time constants.

**Click 2.** For $\zeta>1$, that is $\tau_m>4\tau_a$, the poles are real and the speed approaches its final value without overshoot.

**Click 3.** With the small inertia the energy moves between the inductance and the rotating mass, and the speed overshoots by 30 %. The current becomes negative for a short time: the motor brakes itself. With the large inertia the current settles quickly and the speed follows slowly with $\tau_m$.

The current reaches 90 to 170 A for a step of only 20 V. This is why a drive does not control the voltage directly. It has an inner loop for the current, and with it the plant for the speed controller becomes simply $K/(Js)$. The next lecture begins with this structure.

## 28. Armature-Field Current Control
**Armature voltage control:** flux and permitted current are constant, so the maximum torque $K_a\Phi I_{rated}$ is constant too. The power rises with the speed.

**Click 1. Field control:** the voltage is at its limit. $E_a$ and $I_a$ stay constant, so the power $E_aI_a$ is constant. The permitted torque falls as $1/\omega$.

These names describe the capability of the motor, not the load. In the constant torque region the motor **can** give rated torque at each speed. How much it gives depends on the load.

The figure shows the reason for both names. Below the base speed the flux and the current are at their limits, so the product $K_a\Phi_{pp}I_a$, the torque, is constant. Above it $E_a$ may not rise any more, so the flux has to fall in proportion to $1/\omega_m$, and the product $E_aI_a$, the power, is constant. The next slide shows the resulting torque and power.

## 29. Armature-Field Current Control
The upper diagram is the permitted continuous torque, the lower one the permitted power. Both have the speed as their axis.

- Below the base speed: the torque is limited by the current at full flux. The power grows in proportion to the speed.
- Above the base speed: the power is limited by voltage and current. The torque falls as a hyperbola.

At the base speed both limits meet. It is the speed with rated voltage, rated flux and rated current, usually the nameplate speed. An operating point must lie under the curve for continuous operation.

## 30. Armature-Field Current Control
The same diagram with both curves in one plot. The maximum speed in the field range depends on the construction.

- A standard motor allows only about 15 % above the base speed.
- **Click 1.** A motor designed for field weakening reaches about 1.7 times the base speed. The figure is drawn for this case: at $1.7\,\omega_{base}$ the permitted torque is $1/1.7=59\,\%$.

The limits are the centrifugal force on the winding and commutator, and the commutation: with a weak field the armature reaction distorts the flux more, and the brushes spark.

## 31. Overloading Capability
The rated values apply to continuous operation, where the temperature is constant. For a short time the motor may deliver more, because its mass absorbs the heat.

Read the table: a motor without compensation winding gives 1.6 times the rated torque for 15 s or 1.8 times for 5 s. With a compensation winding the values are 1.8 and 2.0.

The current rises more than the torque, for example 1.85 against 1.6. The reason is saturation by the armature reaction. A compensation winding in the pole faces cancels it, so the torque per ampere stays higher.

Use the overload for acceleration, and choose the motor by the rms torque of the duty cycle.

## 32. Permanent Magnet DC Motors
Two dc motors with the same armature. In the left motor a winding makes the flux, in the right motor permanent magnets. The green lines show the flux: from the N pole through the armature to the S pole and back through the yoke.

**Field loss and size.** The winding needs $V_fI_f$ all the time, here 484 W. The magnets need no current, and only two wires go to the motor. At low power the magnets are also much smaller than a winding with the same MMF, so the motor is smaller and lighter.

**Speed control.** Up to 1000 rpm there is no difference. The armature voltage sets the speed, and the torque at 100 A is 200 N·m.

Move the slider above 1000 rpm. The voltage has reached its limit of 220 V.

- With a field winding the field current is reduced. The flux falls with $1/n$, the back emf stays constant, and the motor turns faster. The torque at the same current falls with the flux, so the power stays constant. This is field weakening.
- The flux of the magnets cannot be changed. The equations remain valid with $K_a\Phi_{pp}=K=$ constant, and the motor cannot go faster at this voltage.

**Danger.** If the field circuit of a wound motor opens, the flux falls to the residual value and the speed rises. A magnet loses a part of its flux forever if it gets too hot or if a very large armature current acts against it.

## 33. Reading the Data Sheet of a PM Motor
Data sheets of small motors show these curves for constant voltage. All of them follow from three numbers: $R_a$, $K$ and $I_0$.

**Click 1.** The current is $I_a=T/K+I_0$, where $I_0$ covers friction and iron loss. The speed is $(V-R_aI_a)/K$. The line ends at the stall torque.

**Click 2.** The output power $T\omega_m$ is a parabola with its maximum in the middle. There half of the voltage lies across $R_a$, so half of the power is heat. A small motor survives this for some seconds only.

**Click 3.** The efficiency is highest at a small torque, where friction loss and copper loss are balanced, at $I=\sqrt{I_0I_{st}}=3.5$ A. This is about 0.1 N·m and 69 W. The green band is the range of continuous operation.

**Click 4.** The dashed line belongs to a hot motor: copper 80 °C hotter, with 0.39 % more resistance per degree, and ferrite magnets 50 °C hotter, with 0.2 % less flux per degree. The no-load speed rises to 8400 rpm, and the stall torque falls from 1.2 to 0.8 N·m. A motor that just reaches its load torque when cold fails when it is warm.
