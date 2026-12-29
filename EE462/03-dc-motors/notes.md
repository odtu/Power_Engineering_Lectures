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
- Change to the torque plot. It has the same shape, because voltage and torque come from the same product of flux and conductors.

## 5. Ways to increase torque in a DC Motor?
All four follow from $T = r\cdot F = r\cdot BIl$ per conductor.

- **Click 1:** more flux density. Stronger magnets or a smaller air gap. Saturation of the iron limits it to about 1 T in the air gap.
- **Click 2:** more current. The copper loss grows with $I^2$, so cooling is the limit. A short overload is possible.
- **Click 3:** a longer machine. The force grows in proportion to $l$.
- **Click 4:** a larger radius. The lever arm grows, and there is more space for conductors on the circumference. For the same current per length of circumference the torque grows with $r^2l$.

The torque therefore depends on the rotor volume. For high power from a small motor, raise the speed.

## 6. DC Machine Parts
The section shows a small motor with permanent magnets.

- **Stator:** the outer case carries the magnets and closes the magnetic circuit. The magnet holders keep them in place.
- **Rotor (armature):** a stack of laminated iron with the winding in its slots. The iron is laminated because it sees an alternating flux as it turns.
- **Commutator and brushes:** they carry the current from the fixed terminals to the rotating winding. Springs press the brushes on the commutator. Brushes wear and need replacement.
- **Capacitor ("condensor"):** it reduces the radio interference from the sparks at the brushes.

In larger motors a field winding replaces the magnets.

## 7. Model of DC Motors
A quotation of the statistician George Box: "All models are wrong but some are useful."

The equivalent circuit on the next slide ignores the brush voltage drop, the armature reaction, the iron loss and the change of resistance with temperature. It is still good enough to calculate speed, torque and current within a few percent.

An engineer should know what a model leaves out, and when this matters.

## 8. Simplest Equivalent Circuit of a DC Machine
The armature is a resistance $R_a$ in series with a voltage source. The source $E_b$ is the voltage induced by the rotation. It is called back emf, because in a motor it acts against the supply voltage.

$$V = E_b + I R_a$$

**Click 1.** With constant flux, as with permanent magnets, $E_b$ is proportional to the speed. The current follows from the difference of two voltages: $I=(V-E_b)/R_a$. $R_a$ is small, so a small change of speed gives a large change of current.

In a transient the armature inductance $L_a$ must be added in series.

## 9. Induced Voltage in Armature
**Click 1.** The voltage of a conductor that moves through a field is $Blv$. The sum over all conductors between the brushes is proportional to the flux per pole and to the speed.

**Click 2.** $K_a$ depends only on the construction: with $p$ poles, $Z$ conductors and $a$ parallel paths, $K_a=\dfrac{pZ}{2\pi a}$.

- $\omega_m$ must be in rad/s: $\omega_m = 2\pi n/60$. The usual mistake is to insert rpm.
- $\Phi_{pp}$ is the flux per pole in Wb. In a machine with a field winding it follows the field current until the iron saturates.

## 10. DC Machines
The direction of the armature current decides the mode.

- **Click 1, motor:** $V_t>E_a$. The current flows into the machine, and the torque drives the shaft.
- **Click 2, generator:** $V_t<E_a$. The current flows out, and the torque brakes the shaft.
- **Click 3:** the same machine, the same connections. If a load pulls the shaft faster than the no-load speed, or if we lower the terminal voltage, the motor becomes a generator at once.

This is the basis for regenerative braking in the next lecture.

## 11. Electromechanical Power
Multiply the voltage equation $V_a = E_a + I_aR_a$ by $I_a$:

$$V_aI_a = E_aI_a + I_a^2R_a$$

**Click 1.** The left side is the armature input power. The part $I_a^2R_a$ becomes heat. The rest, $E_aI_a$, is converted to mechanical power. On the slide the loss term is written without the square; it must be $I_a^2R_a$ to be a power.

The field circuit on the right takes the power $V_fI_f$. All of it becomes heat, because a constant field needs energy only once, when it is built up.

## 12. Electromechanical Power
$E_aI_a$ is the power at the border between the electrical and the mechanical side.

- $E_a$ and $I_a$ in opposition, as in the figure: the source $E_a$ absorbs power, and the machine is a motor.
- $I_a$ reversed: $E_a$ delivers power, and the machine is a generator.

Not all of this power reaches the shaft of a motor. Friction, windage and iron loss are still subtracted. In a generator they are added to the required shaft power.

## 13. Torque Relations
The converted power is the same seen from both sides.

**Click 1.** Electrical side: $E_aI_a$. Mechanical side: $T\omega$.

**Click 2.** Insert $E_a=K_a\omega\Phi_{pp}$.

**Click 3.** The speed cancels: $T=K_a\Phi_{pp}I_a$.

The same constant $K_a\Phi_{pp}$ appears in both equations. In SI units the voltage constant in V·s/rad and the torque constant in N·m/A have the same value. Data sheets give the voltage constant often in V per 1000 rpm, so convert it first.

## 14. Torque Proportional to Current
With constant flux the torque depends only on the armature current. The speed does not matter.

Two conclusions for drives:

- **To control the torque, control the current.** This is the inner loop of every dc drive.
- **The load decides the current.** In steady state $T=T_{load}$, so $I_a=T_{load}/(K_a\Phi_{pp})$. A higher supply voltage gives a higher speed and not a higher steady current.

The torque changes as fast as the current, within milliseconds. This made the dc motor the standard for controlled drives for a long time.

## 15. What happens to DC motor at start-up?
**Click 1 and 2.** At standstill there is no back emf.

**Click 3.** Only $R_a$ limits the current. Example: $V_t=220$ V and $R_a=0.1\ \Omega$ give $I_a = 2200$ A. If the rated current is 100 A, this is 22 times as much.

The torque is very high at this moment, but the commutator, the brushes and the shaft would be damaged. In practice the current must be limited with a series resistor or, better, with a lower voltage: 20 V are enough for 200 A in the example. A chopper with current control does this automatically.

## 16. Speed Control of DC Motors
Solve the voltage equation for the speed:

$$\omega_m=\frac{V_t-I_aR_a}{K_a\Phi_{pp}}=\frac{V_t}{K_a\Phi_{pp}}-\frac{R_a}{(K_a\Phi_{pp})^2}T$$

- **Click 1:** $V_t$ moves the no-load speed in proportion.
- **Click 2:** a smaller $I_f$ reduces the flux and raises the speed.
- **Click 3:** drives use the voltage up to the rated speed, and the field above it.

A series resistor in the armature is the third term in the formula. It works, but it wastes energy.

## 17. Armature Voltage Control
The no-load speed is proportional to the voltage, so the speed can be set from standstill to the rated value. The flux stays at its full value, so the motor can give its rated torque at each speed.

It is commonly used because power electronics makes a variable dc voltage cheaply: a chopper from a dc source, a thyristor rectifier from an ac source.

The upper limit is the rated voltage. The insulation and the commutator do not allow much more.

## 18. Armature Voltage Control
**Separate excitation (left):** the lines are parallel. The slope $R_a/(K_a\Phi)^2$ does not depend on the voltage. The speed drops only a little from no load to full load.

**Series excitation (right):** the armature current is also the field current. Without saturation $T\propto I^2$, so

$$\omega\approx\frac{V}{\sqrt{K\,T}}-\frac{R}{K}$$

The speed falls strongly with the torque, and the torque at low speed is high. This suits traction and cranes. At no load the speed grows without limit, so a series motor must never run without load.

A lower voltage moves the curves down in both cases.

## 19. Field Current Control
**Click 1.** The field current is small, a few percent of the armature current, so a small resistor or converter is enough.

**Click 2 and 3.** Less flux gives less back emf at the same speed. The armature current rises, the motor accelerates, and a new balance appears at a higher speed.

**Click 4.** The range is narrow. Downwards the iron saturates, so the flux cannot rise much above its rated value. Upwards commutation, centrifugal force and the falling torque set the limit.

Never open the field circuit of a running motor. The flux falls to the small residual value and the speed or the current rises to a dangerous value.

## 20. Field Current Control
With $\phi_r>\phi_1>\phi_2$ the speed rises when the flux falls.

**Separate excitation:** the no-load speed is $V/(K\phi)$. The slope is $R_a/(K\phi)^2$, so the lines for a weaker field are steeper. Compare this with voltage control, where the slope stays the same.

**Series excitation:** a resistor parallel to the field winding takes a part of the current. The flux is smaller for the same armature current, and the curve moves up.

For the same torque a weaker field needs more current, because $T=K\phi I_a$. The rated current is therefore reached at a smaller torque.

## 21. Voltage and Field Control, live
Change the armature voltage first, then the field.

- Voltage: the line moves parallel to itself.
- Field: the line moves up **and** becomes steeper.
- Raise the load torque: the speed falls a little and the current rises. The bars show the power balance between input, copper loss and mechanical output.
- Drive the shaft, or lower the voltage while the motor turns: the current becomes negative and the motor generates.
- Use "Start from rest" without the current limit to see the starting current, then switch the limit on.

## 22. Field Current Control
**Click 1.** $L_f$ is much larger. The field winding has many turns of thin wire around iron poles, and $L\propto N^2$. Here $L_f=20$ H and $L_a=5$ mH.

**Click 2.** The time constants are

$$\tau_a=\frac{L_a}{R_a}=\frac{0.005}{0.1}=50\ \text{ms}, \qquad \tau_f=\frac{L_f}{R_f}=\frac{20}{20}=1\ \text{s}$$

The field current is twenty times slower. After a step of the field voltage it needs about 3 to 4 seconds to settle.

So the field converter is small and cheap, but the control is slow. Fast torque control always uses the armature current, with a constant field.

## 23. Armature-Field Current Control
**Armature voltage control:** flux and permitted current are constant, so the maximum torque $K_a\Phi I_{rated}$ is constant too. The power rises with the speed.

**Click 1. Field control:** the voltage is at its limit. $E_a$ and $I_a$ stay constant, so the power $E_aI_a$ is constant. The permitted torque falls as $1/\omega$.

These names describe the capability of the motor, not the load. In the constant torque region the motor **can** give rated torque at each speed. How much it gives depends on the load.

## 24. Armature-Field Current Control
The upper diagram is the permitted continuous torque, the lower one the permitted power. Both have the speed as their axis.

- Below the base speed: the torque is limited by the current at full flux. The power grows in proportion to the speed.
- Above the base speed: the power is limited by voltage and current. The torque falls as a hyperbola.

At the base speed both limits meet. It is the speed with rated voltage, rated flux and rated current, usually the nameplate speed. An operating point must lie under the curve for continuous operation.

## 25. Armature-Field Current Control
The same diagram with both curves in one plot. The maximum speed in the field range depends on the construction.

- A standard motor allows only about 15 % above the base speed.
- **Click 1.** A motor designed for field weakening reaches about 1.7 times the base speed. The figure is drawn for this case: at $1.7\,\omega_{base}$ the permitted torque is $1/1.7=59\,\%$.

The limits are the centrifugal force on the winding and commutator, and the commutation: with a weak field the armature reaction distorts the flux more, and the brushes spark.

## 26. Overloading Capability
The rated values apply to continuous operation, where the temperature is constant. For a short time the motor may deliver more, because its mass absorbs the heat.

Read the table: a motor without compensation winding gives 1.6 times the rated torque for 15 s or 1.8 times for 5 s. With a compensation winding the values are 1.8 and 2.0.

The current rises more than the torque, for example 1.85 against 1.6. The reason is saturation by the armature reaction. A compensation winding in the pole faces cancels it, so the torque per ampere stays higher.

Use the overload for acceleration, and choose the motor by the rms torque of the duty cycle.

## 27. Permanent Magnet DC Motors
Permanent magnets replace the field winding.

- **Advantages:** no field current and no field loss, a smaller and lighter motor, a simple two-wire connection, and a linear speed-torque line, because the flux is constant.
- **Disadvantages:** the flux cannot be changed, so there is no field weakening. The speed is controlled only with the voltage. High temperature or a very large armature current can demagnetize the magnets.

The equations of this lecture remain valid with $K_a\Phi=K=\text{constant}$: $E=K\omega$ and $T=KI$. These motors are common at low power: toys, tools, fans and window lifts in cars.
