## 2. Model of DC Motors
Before we use the circuit of the DC motor, remember what it is: a model. It leaves out the commutation ripple, the brush voltage, the iron losses and the change of resistance with temperature. It is still good enough to predict speed, current and efficiency.

Use the simplest model that answers your question, and add detail only when the result disagrees with the measurement.

## 3. Simplest Equivalent Circuit of a DC Machine
The armature winding is seen from the brushes as a source $E_a$ behind a resistance $R_a$:

$$V_a = E_a + I_aR_a$$

Click 1 adds the condition: with constant flux, as with permanent magnets, $E_a$ depends only on speed. In steady state the inductance has no voltage, so it is not drawn. The current arrow points into the plus terminal, which is the motor convention.

## 4. Induced Voltage in Armature
The induced voltage is proportional to the speed and to the flux per pole. $K_a$ contains the numbers of conductors, poles and parallel paths and never changes for a given machine.

- $\omega_m$ must be in rad/s: 1500 rpm is 157.1 rad/s.
- $\Phi_{pp}$ is the flux of one pole, not the flux density.

Example: a machine with $K_a\Phi = 1.4$ V·s/rad at 1500 rpm has $E_a = 1.4\cdot157.1 = 220$ V.

## 5. DC Machines
Every DC machine can do both. The direction of the power depends on the operating point: if the terminal voltage is above $E_a$, current flows in and the machine is a motor. If you drive the shaft until $E_a$ is above the terminal voltage, the current reverses and the machine is a generator.

The direction of rotation stays the same in this change. Only the current and the torque reverse.

## 6. Equivalent Circuit of a DC Motor
With a field winding there are two circuits. The field circuit sets the flux: $I_f = V_f/R_f$. The armature circuit carries the power.

The two circuits are drawn side by side without a connection, because they are coupled only by the flux. In the ideal machine a change of $I_a$ does not disturb the field, since the two magnetic axes are perpendicular. This independent control of flux and torque is the great advantage of the DC machine.

## 7. Equivalent Circuit of a DC Motor
Solve the armature circuit for the current: $I_a = (V_a - E_a)/R_a$.

- $V_a > E_a$: current flows into the machine, motor.
- $V_a < E_a$: current flows out, generator.

At $V_a = E_a$ there is no current and no torque. The machine turns at its ideal no-load speed $\omega_0 = V_a/(K_a\Phi)$. Below this speed it motors, above it generates.

## 8. Electromechanical Power
The armature takes $V_aI_a$ and loses heat in its resistance. The rest is converted to mechanical power:

$$P = V_aI_a - I_a^2R_a = E_aI_a$$

The loss is $I_a^2R_a$, with the current **squared**; $I_aR_a$ on the slide is a voltage, not a power. Check the units and you find such slips at once.

The power at the shaft is a little smaller than $E_aI_a$, because friction and core losses are still to be subtracted.

## 9. Torque Relations
The converted power is $T\omega$ on the mechanical side and $E_aI_a$ on the electrical side. Replace $E_a$ by $K_a\omega\Phi_{pp}$, cancel $\omega$, and you have the torque: $T = K_a\Phi_{pp}I_a$.

The constant is the same as in the voltage equation. Example: with $K_a\Phi = 1.4$ V·s/rad, a load of 100 N·m needs $100/1.4 = 71.4$ A.

## 10. Torque is Proportional to Current
At constant flux the torque follows the armature current and nothing else. In steady state the load sets the torque, so **the load sets the current**. The supply voltage sets the speed.

This is why torque control of a DC motor is so simple: control the armature current. AC drives use complicated transformations to get the same behaviour.

## 11. What happens to DC motor at start-up?
Click through the chain: speed zero, so $E_a$ zero, so the whole voltage is across $R_a$, so the current is largest, so the torque is largest.

With $V_t = 200$ V and $R_a = 0.24\ \Omega$ the starting current would be 833 A, although the rated current may be 55 A. Large motors must not be connected directly. Reduce the voltage at start with a converter, or add a resistor, and raise the voltage as $E_a$ grows. Keep the full field during the start, because it gives more torque per ampere.

## 12. DC motor start-up, live
Press "Start from rest" and watch the current: it jumps to its maximum at zero speed and decays as the speed and $E_a$ grow. Then switch the current limit on. The start takes longer, but the current stays within a safe value and the torque is constant during the acceleration.

In the torque-speed view, the point where the line meets the torque axis is the starting torque, $K_a\Phi V_a/R_a$. Raise $R_a$ and see it shrink while the no-load speed stays.

## 13. Maximum Torque at Startup
The torque is largest at standstill, which is what a drag race needs. A combustion engine must be brought up to speed first and slips its clutch at the start.

The car in the videos is an old small car converted to electric drive. Its strength at the start comes from the DC motors and from a battery that can deliver a very large current for some seconds.

## 14. You need to wait until EE362, but
Electric cars of today use three-phase motors and an inverter instead of a commutator and brushes. No brushes means no wear, higher speed and a sealed motor. The two basic relations, voltage proportional to speed and torque proportional to current, hold for them as well.

## 15. Tesla vs Bugatti Veyron
The electric car has its torque from zero speed and needs no gear change; the sports car has more power at high speed. So the result depends on the distance: at the start torque and grip decide, later the power does, because $P = Fv$ limits the force at high speed.

The other links show the inside of a car motor and how it is made. Look for the stator winding, the rotor and the cooling.

## 16. Summary
- Voltage goes with speed: $E_a = K_a\omega_m\Phi_{pp}$.
- Torque goes with armature current: $T = K_a\Phi_{pp}I_a$.
- The circuit connects them: $V_a = E_a + I_aR_a$.

Combine all three and you get the speed-torque line of the next lecture:

$$\omega_m = \frac{V_a}{K_a\Phi} - \frac{R_a}{(K_a\Phi)^2}\,T$$
