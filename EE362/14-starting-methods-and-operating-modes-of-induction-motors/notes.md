## 2. Induction Motors
A modern warship is a small power station. The propellers of HMS Queen Elizabeth are turned by electric motors, not directly by the engines, and these motors are induction motors.

The next two slides show one of the motors and the power system around it. They answer a common question: are induction motors only for pumps and fans? No. With a suitable drive the same principle works at 20 MW.

## 3. Induction Motors
This motor delivers 20 MW, which is about ten thousand times a household motor. Compare its size with the workers beside it.

Torque sets the size of a machine, not power. A ship propeller turns slowly, so $T = P/\omega$ is very large. At 150 rpm (a round number for illustration) 20 MW needs $20\cdot10^6/15.7 \approx 1.27$ MN·m.

A motor like this cannot be switched directly onto the ship's network: its starting current would pull the voltage of the whole ship down. Starting is the subject of this lecture.

## 4. Induction Motors
Read the diagram from right to left. Gas turbine generators (35 MW) and diesel generators (11.3 and 8.5 MW) feed the 11 kV, 60 Hz busbars. From the busbars, transformers and PWM converters feed the four propulsion motors PM1 to PM4, two on each shaft. The other feeders supply the services of the ship.

- The harmonic filters (HF) at the busbars absorb the current harmonics of the converters.
- The switches between the busbars let the crew split the system, so that one fault does not stop the ship.
- Every motor has its own converter. It starts the motor smoothly and sets the propeller speed.

## 5. Typical Torque Curve of an Induction Motor
The curve shows the torque at every speed when the motor is fed with constant voltage and frequency. Three points matter:

- **Stall or starting torque**, at zero speed. It must exceed the load torque or the motor does not start.
- **Pull-out (breakdown) torque**, the maximum. A larger load stops the motor.
- **Synchronous speed**, where the torque is zero because no voltage is induced in the rotor.

In normal operation the motor sits on the steep part near synchronous speed. The speed then changes by only a few percent between no load and full load.

## 6. What is wrong with directly connecting motor to a constant voltage supply (i.e. grid)?
Two things are wrong with switching a motor directly to the grid.

**Click 1, current.** At standstill the slip is 1, so the rotor branch $r_2'/s$ is only $r_2'$. Small winding resistances and leakage reactances limit the current, which reaches about 500 % of the full-load value in this figure. The large current causes a voltage dip for the neighbours and heats the windings with 25 times the normal copper loss.

**Click 2, torque.** The starting torque is only about 150 % although the current is 500 %, because the rotor current is almost purely reactive. For a heavy load this may be too low. For a light load it may be too high and give a mechanical shock.

The pull-up torque is the lowest point on the way up. The load curve must stay below it.

## 7. Starting Methods (Source Side)
An autotransformer lowers the motor voltage at start and raises it step by step.

The motor current falls with $V$, the torque with $V^2$. With 50 % voltage the motor current is half, but the torque is only one quarter. This is the price of every reduced-voltage method.

The autotransformer has one extra advantage. Its primary current is smaller than the motor current by the turns ratio, so the line current falls with $V^2$ too: 50 % voltage gives 25 % line current. A star-delta switch does the same with a fixed ratio.

## 8. Starting Methods (Source Side)
The motor must be designed to run in delta. For starting, the switch joins the ends $A_2$, $B_2$, $C_2$ to a star point. After the run-up it connects $A_2$ to $B_1$, $B_2$ to $C_1$ and $C_2$ to $A_1$, which is the delta.

In star each winding gets $V_{ll}/\sqrt{3}$, so the winding current falls by $\sqrt3$. In delta the line current is $\sqrt3$ times the winding current, in star it is equal to it. Together:

$$\frac{I_{line,Y}}{I_{line,\Delta}} = \frac13, \qquad \frac{T_Y}{T_\Delta} = \left(\frac{1}{\sqrt3}\right)^2 = \frac13$$

The method is cheap, but the ratio is fixed, the torque is low, and the switch-over gives a second current pulse if it happens too early.

## 9. Starting Methods (Source Side)
A soft starter has two back-to-back SCRs in each phase. The control delays the firing of the SCRs in every half cycle, so only a part of the sine wave reaches the motor. During the start the delay becomes shorter and the rms voltage rises smoothly to the full value. Then the bypass contactor closes and the SCRs carry no more current and make no more loss.

A soft starter changes only the voltage. The frequency stays 50 Hz, so the torque still falls with $V^2$ and speed control is not possible. It suits pumps and fans, whose load torque is small at low speed. A drive is needed when the load needs full torque at standstill or a variable speed.

## 10. Starting Methods (Source Side)
A drive makes its own three-phase supply. The diode rectifier turns the grid voltage into dc, the capacitor holds it constant, and six transistors switch the dc voltage to the three motor terminals. Voltage and frequency can both be chosen freely.

At start the drive applies a low frequency, for example 2 Hz. The slip speed is then small from the first moment, so the motor gives rated torque with about rated current. This is the only source-side method that reduces the current without giving up the torque.

The diode in parallel with each transistor carries the inductive motor current when the transistor turns off.

## 11. Starting Methods (Source Side)
The inverter can only connect the motor to the positive or to the negative rail. It changes between them thousands of times per second and varies the width of the pulses.

The blue sine is the average of the pulses over each carrier period. Where the pulses are mostly positive, the average is high. The motor inductance smooths the current, so the current follows the sine and not the pulses.

The control sets the amplitude of the sine with the pulse widths, and its frequency with the rate at which the widths change.

## 12. Starting Methods Comparison
The green dashed curves belong to the start with full voltage, the red ones to the reduced start.

- **Star-delta:** torque and line current are one third until the switch-over. Then both jump to the delta curve. The current peak at that moment can be almost as high as in a direct start.
- **Soft starter:** the voltage rises continuously, so there is no jump. Current and torque follow a smooth curve below the full-voltage curve.

The area between the motor torque and the load torque accelerates the inertia. If this area becomes narrow, the start takes long and the rotor gets hot. If the motor curve touches the load curve, the motor stays at that speed.

## 13. Four Ways to Start, live
The page simulates the run-up of one motor with a fan load. The left plot shows the path of the operating point, the right plots show line current and speed against time. The grey current curve is always the direct start.

Try this:

- Compare the peak currents: about 4.4 times full load for the direct start, much less with the V/f drive.
- Choose star-delta and raise the fan load to 100 %. The motor climbs slowly in star, and the switch-over comes at a low speed with a large current peak.
- Choose the soft starter and look at the torque. It is lower than with full voltage at every speed, because $T \propto V^2$.

The model leaves out the magnetizing current and the fast electrical transients.

## 14. Starting Methods (Machine Side)
The question sounds impossible, because source-side methods with a fixed frequency always lose torque with the current. The answer is hidden in the two formulas.

$s_{maxT}$ is proportional to the rotor resistance $r_2'$, but $T_{max}$ does not contain $r_2'$ at all. A larger rotor resistance therefore moves the peak of the curve towards standstill without lowering it.

At the same time the impedance at standstill grows, so the starting current falls. More torque with less current: this happens because the rotor current becomes more in phase with the air-gap voltage.

Full torque at start needs $s_{maxT}=1$, that is $r_2' = \sqrt{R_1^2+(X_1+X_2')^2}$.

## 15. Starting Methods (Machine Side)
Both curves have the same peak, but at different slip, because $s_{max}\propto R_r$.

- **Large rotor resistance:** the starting torque is high. In normal running, however, the slip is large, and the loss in the rotor is $P_{cu,2}=sP_{ag}$. The efficiency is poor.
- **Small rotor resistance:** the curve is steep near synchronous speed, slip and loss are small, but the starting torque is low.

We want the first curve at start and the second one in operation. The next slides show two ways to change the resistance during the run-up.

## 16. Starting Methods (Machine Side)
This is the classical start of a wound-rotor motor with resistor steps. Follow the blue path.

1. The motor starts at slip 1 with all resistors in the circuit and gives the nominal torque.
2. It accelerates along the first curve, and the torque falls.
3. At the vertical line one resistor step is shorted. The speed cannot jump, so the operating point moves straight up to the next curve and the torque is back at its nominal value.
4. The steps repeat until the rotor is shorted.

The torque depends on $r_2/s$ (the stator resistance is neglected). Each step must therefore reduce $r_2$ by the same factor as the slip fell in the step before. The steps form a geometric series, here with a factor of 0.4: slip 1, 0.4, 0.16, 0.064.

## 17. How to modify (r'_2)?
A wound rotor carries a three-phase winding, and its ends go to three slip rings. Carbon brushes connect the rings to external resistors at standstill.

During the start all resistors are in the circuit. Then they are reduced and finally shorted, so that the motor runs with its small winding resistance. Most of the starting heat appears in the external resistors, not in the rotor. This is a great advantage for loads with high inertia.

The disadvantages are the price of the wound rotor and the wear of brushes and rings. A squirrel cage has no terminals, so this method is not possible there.

## 18. How to modify (r'_2) for squirrel cage motors?
A cage rotor can change its own resistance, with the skin effect.

The rotor frequency is $f_r = s f_s$. At start it is 50 Hz, in operation only 1 to 2 Hz. The lower part of a deep bar is linked with more slot leakage flux than the upper part, so at 50 Hz its reactance is higher and the current is pushed towards the top of the bar. The effective cross-section becomes small and the resistance large.

At running speed the frequency is almost zero, the current spreads over the whole bar, and the resistance is low. For copper the skin depth is about 9 mm at 50 Hz and about 66 mm at 1 Hz. The bar must be deeper than the first value.

## 19. Rotor Bar Shapes
The curves show how the shape of the bar sets the torque curve. The classes are the NEMA design classes.

- **A:** a large bar near the surface. Low resistance, small slip, high peak torque, high starting current.
- **B:** a deeper bar. Similar starting torque with less starting current. This is the standard motor.
- **C:** double cage. The small upper bar has high resistance and carries the starting current. The large lower bar carries the running current. High starting torque and still a low slip.
- **D:** only a small bar of high resistance. The highest starting torque, but a large slip and low efficiency. It suits presses and hoists with short peaks.

Compare the curves at slip 1 for the start, and near slip 0 for the running loss.

## 20. Complete Torque Characteristics
**Yes, both are possible.** The slip is $s=(n_s-n)/n_s$ and nothing limits $n$ to the range from 0 to $n_s$.

- If an engine or the wind turns the rotor faster than $n_s$, then $s<0$.
- If the rotor turns against the field, $n$ is negative and $s>1$.

**Click 1.** The torque equation holds for all these values of slip. The figure is one continuous curve with three regions.

## 21. Full Operating Range of Induction Machines
The horizontal axis has two scales, speed in percent and slip. The torque is positive in the direction of the rotating field.

- **Motor region**, $0<n<n_s$: torque and speed have the same direction. The mechanical power is positive.
- **Generator region**, $n>n_s$: the torque changes its sign and acts against the rotation. The machine takes power from the shaft.
- **Braking region**, $n<0$: the torque still points in the direction of the field, but the rotor turns the other way. The torque brakes it.

The negative peak is larger than the positive one. In generator operation the voltage drop on the stator resistance has the opposite effect on the air-gap voltage.

## 22. Full Operating Range, live
Move the speed slider through all three regions. The red arrow is the stator field, the blue arrow a mark on the rotor. The right side shows where the power goes.

The three powers always have the ratio

$$P_{ag} : P_m : P_{cu,2} = 1 : (1-s) : s$$

- At 85 % speed the slip is 0.15, so 15 % of the air-gap power heats the rotor.
- Above 100 % both arrows turn round and the machine feeds the stator.
- Below 0 % the shaft and the stator both send power into the rotor. All of it becomes heat.
- At exactly 100 % the torque is zero.

## 23. Operation Modes of Induction Motors
The operating mode depends only on the slip:

| Mode | Slip | Speed |
|---|---|---|
| Motoring | $0<s<1$ | between standstill and $n_s$ |
| Generating | $s<0$ | above $n_s$ |
| Braking (plugging) | $s>1$ | against the field |

Nothing changes in the machine or its connections between motoring and generating. Only the shaft speed decides. The next three slides follow the power through the machine in each mode.

## 24. Motoring
Follow the arrows from left to right.

$$P_{in} - P_s - P_f = P_{ag}, \qquad P_{ag} - P_r = P_{mech}, \qquad P_{mech} - P_v = P_{out}$$

$P_s$ is the stator copper loss, $P_f$ the iron loss, $P_r = sP_{ag}$ the rotor copper loss and $P_v$ the mechanical loss from friction and windage. The stray-load loss is a small rest that is hard to calculate, often set to about 1 % of the output.

$P_{mech}=(1-s)P_{ag}$. A motor with 4 % slip can therefore never be more than 96 % efficient, however good the rest of it is.

## 25. Generating
The same machine with all main arrows reversed. The shaft delivers $P_{in}$, and after the losses $P_{out}$ goes to the grid. The loss arrows keep their direction, because losses always leave the machine as heat.

With $s<0$ the resistance $r_2'(1-s)/s$ in the equivalent circuit is negative: it is a source.

The induction generator still needs reactive power for its magnetizing current. It takes it from the grid or from capacitors. The word "generator" refers only to active power. A cage machine alone, without any of these, does not build up a voltage.

## 26. Braking (Plugging)
Interchanging two stator leads reverses the rotating field at once. The rotor still turns in the old direction, so the slip jumps to

$$s = \frac{-n_s - n}{-n_s} = 1 + \frac{n}{n_s} \approx 2$$

The torque now acts against the rotation and brakes the motor. The mechanical power $P_m$ from the inertia and the air-gap power $P_{ag}$ from the grid both flow into the rotor and become heat. Stopping from no load by plugging heats the rotor with about three times the kinetic energy.

The supply must be opened at zero speed, or the motor starts in the reverse direction. A crane uses the same mode when the load pulls the rotor backwards.

## 27. Machine Dynamics
This is Newton's law for rotation. The difference between the electrical torque and the load torque accelerates the total inertia of motor and load:

$$T_{elec} - T_{load} = (J_M + J_L)\frac{d\omega_m}{dt}$$

- $T_{elec}>T_{load}$: the speed rises.
- $T_{elec}=T_{load}$: the speed is constant, at any value. It does not mean standstill.
- $T_{elec}<T_{load}$: the speed falls.

The chain in the figure goes from voltage to torque, then by one integration to speed and by a second one to position. The inertia prevents a jump of the speed. The torque can change within milliseconds.

## 28. Machine Dynamics
A steady state needs $T_{motor}=T_{load}$. To test the stability, push the speed up a little and look at which torque is larger.

- **Point B:** a higher speed gives less motor torque than load torque. The motor slows down and returns to B. Stable.
- **Point A:** a higher speed gives more motor torque than the load needs. The motor accelerates away from A until it reaches B. A lower speed makes it stop. Unstable.
- **Point C:** the same test as B with a fan-type load. Stable.

The condition is $\dfrac{dT_{motor}}{d\omega} < \dfrac{dT_{load}}{d\omega}$. With constant load torque only the shaded side of the peak is usable. A fan load can also be stable at a point on the left of the peak.

## 29. Four-Quadrant Operation
The axes are speed $\omega_M$ and torque $T_M$. The blue arrow is the direction of rotation, the red arrow the direction of the torque.

- **I and III:** both have the same direction, so $P = T\omega > 0$. The machine is a motor, clockwise in I and counterclockwise in III.
- **II and IV:** they have opposite directions, so $P<0$. The machine brakes and generates.

An elevator needs all four quadrants. An electric car needs at least forward motoring and forward braking, and the same for reverse. A pump needs only quadrant I. The number of quadrants decides which converter the drive needs.
