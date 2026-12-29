## 2. DC-Machine Equations
The two equations for all problems of this recitation. In most of them you do not need $K_a$ and $\Phi$ separately, only the product $K_a\Phi$, which you find from one known operating point.

**The figure** does this for a motor with 200 V, 50 A and 1500 rpm: $E_a=200-50\cdot0.2=190$ V at 157 rad/s, so $K\Phi=190/157=1.21$. The torque follows with the same number: $1.21\cdot50=60$ Nm. Move the sliders and check one more point by hand.

A second useful form is the power balance $E_aI_a = T\omega_m$. Use it when power is given instead of torque.

## 3. DC Machine Types
Decide first which type you have, because it tells you the currents. The arrows of the figure show motor operation; the field winding is orange.

- Separately excited: $I_f$ is given by its own circuit, $I_t = I_a$.
- Shunt motor: $I_t = I_a + I_f$. Shunt generator: $I_a = I_t + I_f$.
- Series: $I_t = I_a = I_f$.
- Compound: draw it and apply Kirchhoff's current law.

## 4. Ex-1
Given: shunt motor, 10 kW, 200 V, $R_f = 40\ \Omega$, friction loss 250 W, load power $P_l = 3.9\cdot10^{-3}n^2$.

The field is parallel to the supply, so $I_f = 200/40 = 5$ A at once. This is the same problem as at the end of the lecture on motors and generators. Try it without looking there.

## 5. Ex-1
Shaft power of the motor equals load power in steady state:

$$n = \sqrt{\frac{10\,000}{3.9\cdot10^{-3}}} = 1601\ \text{rpm}\quad(167.7\ \text{rad/s})$$

The friction loss is inside the motor and does not appear here, because "supplying rated power from its shaft" means after friction.

## 6. Ex-1
- Table at $I_f = 5$ A: $E_a = 175$ V at 1500 rpm.
- At 1601 rpm: $E_a = 175\cdot\dfrac{1601}{1500} = 186.8$ V, because the flux is the same.
- Converted power: $10\,000 + 250 = 10\,250$ W.
- $I_a = 10\,250/186.8 = 54.9$ A.
- $R_a = (200-186.8)/54.9 = 0.24\ \Omega$.

The result for $R_a$ is a small difference of two large numbers. Keep enough digits in $E_a$.

## 7. Ex-1
$I_t = I_a + I_f = 59.9$ A and $P_{in} = 200\cdot59.9 = 11.97$ kW, so

$$\eta = \frac{10}{11.97} = 83.5\ \%$$

The losses are 1000 W in the field, 723 W in the armature and 250 W of friction. The field loss is the largest one here, which is unusual; such a motor has a rather low field resistance.

## 8. Ex-2
Two equal machines on one shaft. The first is a shunt motor, the second a separately excited generator. This is a classical test arrangement: the losses of both can be found with electrical measurements only.

Before you calculate, list what the machines share: the shaft, so the **same speed**, and later also the same field current. Equal speed and equal flux mean equal induced voltage.

## 9. Ex-2
**a)** Draw the 120 V source with two parallel branches: the motor field (120 Ω) and the motor armature (0.2 Ω in series with $E_a$). The shafts are coupled. The generator armature ($E_a$ behind 0.2 Ω) feeds the load, and its field has its own source.

**b)** Total current $6000/120 = 50$ A, field current $120/120 = 1$ A, so $I_a = 49$ A.

$$E_a = 120 - 49\cdot0.2 = 110.2\ \text{V}$$

Converted power: $110.2\cdot49 = 5400$ W. Output: $5400 - 200 = 5200$ W. Efficiency: $5200/6000 = 86.7$ %.

## 10. Ex-2
**c)** The value 110.2 V is no accident: same speed, same field current, same machine. The generator gets 5200 W, loses 200 W by rotation, and converts 5000 W. So $I_a = 5000/110.2 = 45.4$ A, $V_t = 110.2 - 45.4\cdot0.2 = 101.1$ V, and $P_{out} = 101.1\cdot45.4 = 4588$ W.

Its efficiency is $4588/5200 = 88.2$ %, or $4588/5320 = 86.2$ % if you count the 120 W of its field.

**d)** Power flow: 6000 → 5400 (field 120, armature 480) → 5200 (rotation 200) → 5000 (rotation 200) → 4588 (armature 412). Overall: $4588/6000 = 76.5$ %, and with the generator field $4588/6120 = 75.0$ %. State which definition you use.

## 11. Ex-2: Circuit and Power Flow
The solution of parts a) to d) in two pictures. Let the class draw both before you click.

**Click 1, the circuit.** The motor field and the motor armature are parallel, so the 50 A of the supply divide into 1 A and 49 A. The current flows **into** the plus terminal of the motor's $E_a$ and **out of** the plus terminal of the generator's $E_a$. The two machines have no electrical connection, only the shaft. The generator field has its own supply.

**Click 2, the power flow.** Read it from left to right and subtract one loss after the other. The 5200 W between the two rotational losses is the power in the shaft. The efficiency of the motor is $5200/6000$, that of the generator $4588/5200$, and their product is the overall efficiency of 76.5 %. The 120 W of the generator field come from another source and are not in the picture. If you count them, the overall efficiency is 75.0 %. The widths of the losses are enlarged.

## 12. 2015 Final Exam, Q4
Without friction and without load the torque is zero, so $I_a = 0$ and there is no drop in $R_a$:

$$E_a = V_t = 220\ \text{V}$$

This gives the machine constant for the rest of the problem. With $\omega = 1500\cdot2\pi/60 = 157.1$ rad/s,

$$K_a\phi = \frac{220}{157.1} = 1.40\ \text{V·s/rad}$$

## 13. 2015 Final Exam, Q4
The field is unchanged, so $K_a\phi = 1.4$. Same speed means the same $E_a = 220$ V.

- Friction is neglected, so $T_e = T_L = 100$ N·m.
- $I_a = 100/1.4 = 71.4$ A.
- $V_t = 220 + 71.4\cdot0.5 = 255.7$ V.
- $P_o = T\omega = 100\cdot157.1 = 15.7$ kW. Check: $E_aI_a = 220\cdot71.4 = 15.7$ kW.

The terminal voltage had to rise only to cover the drop $I_aR_a$.

## 14. 2015 Final Exam, Q4
Just after the step the speed has not changed, so $E_a = 220$ V still.

- $I_a = (200-220)/0.5 = -40$ A: 40 A in the reverse direction.
- Power flows from the machine to the source: $200\cdot40 = 8$ kW, plus 0.8 kW of heat in $R_a$.
- Gross mechanical power: $E_aI_a = -8.8$ kW, taken from the rotating masses.
- The machine is a **generator**, and its torque $1.4\cdot(-40) = -56$ N·m brakes. The load still brakes with 100 N·m.
- Response: both torques slow the rotor, $J\,d\omega/dt = -156$ N·m. $E_a$ falls. When it is below 200 V, the current becomes positive again, and the machine is a motor. It settles at a lower speed.

## 15. (Not in the exam)
The new steady state has the same torque, so the same current of 71.4 A. Then $E_a = 200 - 35.7 = 164.3$ V and $\omega = 117.3$ rad/s, which is **1121 rpm**.

Between the two states everything follows one exponential with $\tau = JR_a/(K_a\phi)^2$ (inductance neglected):

$$i_a(t) = 71.4 - 111.4\,e^{-t/\tau}\ \text{A}$$

- Current: jumps from 71.4 to −40 A, crosses zero at $t = 0.44\,\tau$, returns to 71.4 A.
- Torque: the same shape, 100, −56, 100 N·m.
- Speed and $E_a$: no jump, a smooth fall from 1500 to 1121 rpm and from 220 to 164 V.

## 16. Voltage step, live
These are the four curves of the last question, computed with the numbers of the exam problem.

- The shaded part is the time in which the machine generates.
- Change the inertia: the curves stretch in time, but the values at the start and at the end stay the same. Inertia decides how long, not how far.
- Add inductance: the current cannot jump any more, and its minimum is less deep.
- Choose a new voltage above 220 V: the current stays positive, and the motor only reduces its torque.

## 17. Ex
The load hangs on the drum, so the torque depends on the weight and the drum radius only, not on the speed:

$$T = mgr = 100\cdot9.81\cdot0.1 = 98.1\ \text{N·m}$$

At constant speed this is the motor torque. With $I_a = 100$ A the machine constant is $K_a\phi = 98.1/100 = 0.981$ V·s/rad, and it stays the same because the field is constant.

**The figure** shows the drive. The rope pulls at the surface of the drum, so its lever arm is the drum radius of 0.1 m. There is no gearbox, therefore motor and drum have the same speed and torque. The mass of the drum and the friction are neglected.

## 18. Ex
**a) Lifting at 5 m/s.** $\omega = v/r = 50$ rad/s, $E_a = 0.981\cdot50 = 49.05$ V, and

$$V_t = 49.05 + 100\cdot0.5 = 99.05\ \text{V}$$

**b) Lowering.** The weight still pulls downward, so the torque and the current (100 A) are the same as before. The rotation is reversed, so $E_a$ is negative. Reverse $V_t$ to −99.05 V:

$$E_a = V_t - I_aR_a = -99.05 - 50 = -149.05\ \text{V}$$

$\omega = -149.05/0.981 = -151.9$ rad/s, so the load goes down with **15.2 m/s**. $E_a$ is larger than $V_t$: the machine generates and returns $99.05\cdot100 = 9.9$ kW to the supply. Check: the weight delivers $981\cdot15.2 = 14.9$ kW, and 5 kW is lost in $R_a$.

Reversing $I_f$ instead of $V_t$ gives the same speed; then the current reverses and $E_a$ stays positive.

## 19. Ex: Both Operating Points
The answer to a) and b) in one diagram. Show it after the class has calculated both speeds.

The dashed line is the load. Its torque does not depend on the speed or on the direction, because the weight always pulls down. The red line is the motor with $+99.05$ V, the blue one with $-99.05$ V. They are parallel, because $R_a$ and the flux are the same.

**Click 1.** In the first quadrant the motor lifts. The drop $I_aR_a = 50$ V reduces the speed.

**Click 2.** In the fourth quadrant torque and speed have opposite signs, so the machine generates. Now the drop **adds** to the speed: the machine must turn faster until $E_a$ covers both the supply voltage and the drop.

**Click 3.** 15.2 m/s is about 55 km/h, which is dangerous for a load on a rope. In practice you lower the load with a smaller voltage. For 5 m/s downward $E_a = -49.05$ V, and $V_t = -49.05 + 50 = +0.95$ V: almost no voltage is needed, and the energy of the load becomes heat in $R_a$.

## 20. SOLUTIONS
Links to the solved problems. Solve first, then compare. If your number differs, find the step where it happens; usually it is one of three: the speed correction of $E_a$, the field current in a shunt machine, or rpm used in place of rad/s.
