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

## 7. Direct Connection: Voltage Dip
The current of a direct start is a problem for everybody on the same busbar. The transformer has a leakage reactance $X_s$. The large, almost purely reactive starting current causes a voltage drop on it.

**Click 1.** Seen from the ideal grid, $X_s$ and the standstill reactance $X_{st}$ of the motor are in series, so the dip follows from a voltage divider.

**Click 2.** Replace both reactances by apparent powers. $S_{sc}=V^2/X_s$ is the short-circuit power of the transformer, its rating divided by its per-unit reactance. $S_{st}=\sqrt3V_{ll}I_{st}$ is the starting power of the motor at full voltage. The small resistances are neglected.

**Click 3.** A dip of 7 % is visible in the lamps, and it lasts as long as the run-up. Network operators usually permit only a few percent. This is why large motors may not be started directly.

The curve is calculated from the equivalent circuit with a fan load. The voltage recovers only when the motor passes its pull-out point, because the current stays high until then. With a high inertia the dip lasts for many seconds.

## 8. Starting Methods (Source Side)
An autotransformer lowers the motor voltage at start and raises it step by step.

The motor current falls with $V$, the torque with $V^2$. With 50 % voltage the motor current is half, but the torque is only one quarter. This is the price of every reduced-voltage method.

The autotransformer has one extra advantage. Its primary current is smaller than the motor current by the turns ratio, so the line current falls with $V^2$ too: 50 % voltage gives 25 % line current. A star-delta switch does the same with a fixed ratio.

## 9. Auto-transformer: Torque and Line Current
**Click 1.** At standstill the motor is a constant impedance $Z$. With the voltage $aV$ it takes the current $aI_{st}$, where $I_{st}$ is the current of the direct start.

**Click 2.** An ideal transformer has the same apparent power on both sides, so the line current is smaller than the motor current by the factor $a$ again. The torque is proportional to the square of the motor voltage. Both fall with $a^2$: the ratio of torque to line current is as good as in the direct start.

Compare this with a series reactor or a soft starter. There the line current is the motor current. It falls only with $a$, while the torque falls with $a^2$.

**Click 3.** The numbers belong to a 15 kW, 400 V, 4-pole motor with $R_1=0.3\ \Omega$, $r_2'=0.25\ \Omega$, $X_1+X_2'=1.6\ \Omega$, $X_m=25\ \Omega$. The same motor is used on all calculated slides of this lecture. Its rated current is 26 A. A torque of 36 N·m is enough for a fan, but not for a loaded conveyor.

## 10. Starting Methods (Source Side)
The motor must be designed to run in delta. For starting, the switch joins the ends $A_2$, $B_2$, $C_2$ to a star point. After the run-up it connects $A_2$ to $B_1$, $B_2$ to $C_1$ and $C_2$ to $A_1$, which is the delta.

In star each winding gets $V_{ll}/\sqrt{3}$, so the winding current falls by $\sqrt3$. In delta the line current is $\sqrt3$ times the winding current, in star it is equal to it. Together:

$$\frac{I_{line,Y}}{I_{line,\Delta}} = \frac13, \qquad \frac{T_Y}{T_\Delta} = \left(\frac{1}{\sqrt3}\right)^2 = \frac13$$

The method is cheap, but the ratio is fixed, the torque is low, and the switch-over gives a second current pulse if it happens too early.

## 11. Star-Delta: One Third of Current and Torque
**Click 1.** In star the winding voltage is $V_{ll}/\sqrt3$, and the winding current is also the line current. In delta each winding gets the full $V_{ll}$, and the line current is the phasor difference of two winding currents, larger by $\sqrt3$. One factor $\sqrt3$ comes from the voltage, the second one from the connection. Together they make 3.

**Click 2.** The torque needs only the winding voltage: $(1/\sqrt3)^2=1/3$.

A star-delta switch therefore does the same as an autotransformer with $a=1/\sqrt3=0.58$, but without a transformer. The ratio cannot be changed.

**Click 3.** The load torque must stay below 29 N·m over the whole run-up in star, in this case 30 % of the rated torque. The motor plate must read 400 V in **delta** for a 400 V grid (400/690 V). A 230/400 V motor would burn in delta.

## 12. Star-Delta in Practice: the Switch-over
These curves come from the dynamic model of the 15 kW motor with a fan load and 50 ms between star and delta. The current is divided by the peak value of the rated current.

**Click 1.** At 48 % speed the slip is still large. In delta the motor takes the full starting current for a quarter of a second. The start in star has brought no advantage.

**Click 2.** At 97 % speed the steady current in delta is small. There is still a peak of about 5 times the rated peak, for two or three periods. When the star contactor opens, the stator current is zero, but the rotor flux decays only with the rotor time constant, here about 0.33 s. The turning flux induces a voltage in the open windings. Its frequency is a little below 50 Hz, and the change to delta also moves the winding voltage by 30°. At the moment of closing, grid and motor voltage do not agree, and only the leakage reactance limits the current.

The size of the peak depends on the phase at the moment of closing, so it is different in every start. Fuses and contactors must be chosen for it. The model assumes that all three phases are interrupted at the same instant, and it neglects saturation.

## 13. Starting Methods (Source Side)
A soft starter has two back-to-back SCRs in each phase. The control delays the firing of the SCRs in every half cycle, so only a part of the sine wave reaches the motor. During the start the delay becomes shorter and the rms voltage rises smoothly to the full value. Then the bypass contactor closes and the SCRs carry no more current and make no more loss.

A soft starter changes only the voltage. The frequency stays 50 Hz, so the torque still falls with $V^2$ and speed control is not possible. It suits pumps and fans, whose load torque is small at low speed. A drive is needed when the load needs full torque at standstill or a variable speed.

## 14. Soft Starter: Cutting the Sine Wave
The grey line is the supply voltage, the blue line the voltage at the motor, red the current.

An SCR turns off only when its current reaches zero. The motor is inductive, so the current continues after the zero crossing of the voltage, and the voltage becomes negative for a while before the SCR blocks.

**Click 1 and 2.** In sinusoidal operation the current crosses zero at the angle $\varphi$ after the voltage. If the next SCR gets its pulse just at this moment, there is no gap and the motor sees the full sine wave. Firing even earlier changes nothing. With $R_1+r_2'=0.55\ \Omega$ and $X=1.6\ \Omega$ the angle $\varphi$ is 71°.

The control starts with a large angle and moves it slowly towards $\varphi$. The current falls faster than the rms voltage, because the late part of the half wave is short. When the motor runs up, $\varphi$ becomes smaller, so the controller has to measure the current.

**Click 3.** Only the fundamental $V_1$ of the voltage makes useful torque. The waveforms are calculated for one phase with a neutral connection. In a three-wire motor the phases influence each other and the shapes are more complicated, but the principle is the same.

## 15. Starting Methods (Source Side)
A drive makes its own three-phase supply. The diode rectifier turns the grid voltage into dc, the capacitor holds it constant, and six transistors switch the dc voltage to the three motor terminals. Voltage and frequency can both be chosen freely.

At start the drive applies a low frequency, for example 2 Hz. The slip speed is then small from the first moment, so the motor gives rated torque with about rated current. This is the only source-side method that reduces the current without giving up the torque.

The diode in parallel with each transistor carries the inductive motor current when the transistor turns off.

## 16. Starting Methods (Source Side)
The inverter can only connect the motor to the positive or to the negative rail. It changes between them thousands of times per second and varies the width of the pulses.

The blue sine is the average of the pulses over each carrier period. Where the pulses are mostly positive, the average is high. The motor inductance smooths the current, so the current follows the sine and not the pulses.

The control sets the amplitude of the sine with the pulse widths, and its frequency with the rate at which the widths change.

## 17. Starting Methods Comparison
The green dashed curves belong to the start with full voltage, the red ones to the reduced start.

- **Star-delta:** torque and line current are one third until the switch-over. Then both jump to the delta curve. The current peak at that moment can be almost as high as in a direct start.
- **Soft starter:** the voltage rises continuously, so there is no jump. Current and torque follow a smooth curve below the full-voltage curve.

The area between the motor torque and the load torque accelerates the inertia. If this area becomes narrow, the start takes long and the rotor gets hot. If the motor curve touches the load curve, the motor stays at that speed.

## 18. Starting Methods in Numbers
Every column shows the same 15 kW, 400 V motor with delta windings. From top to bottom: the circuit, the torque and the line current against the speed. The large numbers belong to the speed of the slider. The width of the wires in the circuit follows the current. Grey is the direct start, dashed are the rated torque of 98 N·m and the rated current of 26 A.

At standstill:

- **Direct on line:** 139 A, but only 86 N·m.
- **Auto-transformer, 65 %:** the motor takes 90 A, the line only 59 A, because the transformer also transforms the current. The torque is $0.65^2\cdot 86 = 36$ N·m.
- **Star-delta:** each winding gets 231 V. Line current and torque are one third.
- **Soft starter, 65 %:** the same torque as with the transformer, but the line has to carry the full motor current of 90 A. The advantages are the smooth ramp and the low price.
- **Motor drive:** at 1.4 Hz the synchronous speed is 42 rpm, which is the slip speed of rated operation. The rotor sees rated conditions although it stands still. The motor gives 98 N·m with 26 A. The grid supplies only the losses, about 1.6 A.

Move the **speed** slider. Transformer and star-delta change to full voltage at 80 % speed, and the current jumps. The soft starter raises its voltage with the speed. The drive keeps rated torque up to almost full speed, and the grid current grows with the power.

Move the **starting voltage** to see that the torque falls with $V^2$. The curves are steady-state values of the equivalent circuit. The current of the soft starter is a sine wave here, without its harmonics. The power factor of the drive at the grid is taken as 0.95.

## 19. Four Ways to Start, live
The page simulates the run-up of the 15 kW motor with a fan load. The left plot shows the path of the operating point. The grey curve is the torque with full voltage, the thin blue curve the torque with the present voltage and frequency. The right plots show line current and speed against time. The grey current curve is always the direct start. All values are divided by the rated values.

Try this:

- Compare the peak currents: 5.3 times full load for the direct start, about 1.2 times with the V/f drive. For the drive the plot shows the motor current.
- Choose star-delta. The thin blue curve has one third of the height. At the switch-over it jumps to the full curve.
- Choose the V/f drive. The thin blue curve starts at the left and moves to the right with the frequency. The operating point stays on its steep part.
- Choose star-delta and raise the fan load to 100 %. The motor climbs slowly in star, and the switch-over comes at a lower speed with a large current peak.

The model uses the steady-state circuit at every moment. It leaves out the fast electrical transients.

## 20. Starting Methods (Machine Side)
The question sounds impossible, because source-side methods with a fixed frequency always lose torque with the current. The answer is hidden in the two formulas.

$s_{maxT}$ is proportional to the rotor resistance $r_2'$, but $T_{max}$ does not contain $r_2'$ at all. A larger rotor resistance therefore moves the peak of the curve towards standstill without lowering it.

At the same time the impedance at standstill grows, so the starting current falls. More torque with less current: this happens because the rotor current becomes more in phase with the air-gap voltage.

Full torque at start needs $s_{maxT}=1$, that is $r_2' = \sqrt{R_1^2+(X_1+X_2')^2}$.

## 21. Starting Methods (Machine Side)
Both curves have the same peak, but at different slip, because $s_{max}\propto R_r$.

- **Large rotor resistance:** the starting torque is high. In normal running, however, the slip is large, and the loss in the rotor is $P_{cu,2}=sP_{ag}$. The efficiency is poor.
- **Small rotor resistance:** the curve is steep near synchronous speed, slip and loss are small, but the starting torque is low.

We want the first curve at start and the second one in operation. The next slides show two ways to change the resistance during the run-up.

## 22. Starting Methods (Machine Side)
This is the classical start of a wound-rotor motor with resistor steps. Follow the blue path.

1. The motor starts at slip 1 with all resistors in the circuit and gives the nominal torque.
2. It accelerates along the first curve, and the torque falls.
3. At the vertical line one resistor step is shorted. The speed cannot jump, so the operating point moves straight up to the next curve and the torque is back at its nominal value.
4. The steps repeat until the rotor is shorted.

The torque depends on $r_2/s$ (the stator resistance is neglected). Each step must therefore reduce $r_2$ by the same factor as the slip fell in the step before. The steps form a geometric series, here with a factor of 0.4: slip 1, 0.4, 0.16, 0.064.

## 23. More Torque with Less Current?
The curves answer the question of the slide "How to increase the starting torque, but reduce the starting current".

The torque is the air-gap power divided by $\omega_s$, and at standstill the whole air-gap power is the loss in the rotor, $3I^2r_2'$. **Click 1.** The current is limited mainly by the leakage reactance $X=X_1+X_2'$. A larger resistance changes it little, but the power in the resistance grows almost in proportion to $r_2'$.

**Click 2.** With four times the natural resistance the starting torque is 2.7 times higher and the current 18 % lower.

The torque has a maximum at $r_2'=\sqrt{R_1^2+X^2}$, here about 6.4 times the natural value. There the starting torque is the pull-out torque, $s_{maxT}=1$. More resistance reduces it again.

The points are calculated with the magnetizing branch included; the simple formulas on the slide differ from them by 2 to 3 %.

## 24. How to modify (r'_2)?
A wound rotor carries a three-phase winding, and its ends go to three slip rings. Carbon brushes connect the rings to external resistors at standstill.

During the start all resistors are in the circuit. Then they are reduced and finally shorted, so that the motor runs with its small winding resistance. Most of the starting heat appears in the external resistors, not in the rotor. This is a great advantage for loads with high inertia.

The disadvantages are the price of the wound rotor and the wear of brushes and rings. A squirrel cage has no terminals, so this method is not possible there.

## 25. Heat in the Rotor during the Start
The air-gap power divides at every speed into rotor loss $sP_{ag}$ and mechanical power $(1-s)P_{ag}$. The figure shows this division for the direct start.

**Click 1.** Without a load the whole torque accelerates the inertia. Insert $T=-J\omega_s\,ds/dt$ into the integral. The time disappears and only the slip remains.

**Click 2.** The integral from $s=0$ to $s=1$ is one half. As much energy becomes heat in the rotor circuit as is stored in the rotating mass. With 50 Hz supply nobody can avoid it: a soft starter only distributes the same heat over a longer time.

**Click 3.** $\tfrac12\cdot3.5\cdot157^2=43$ kJ. Rotor bars of 4 kg copper would become about 28 °C hotter if no heat flowed away. A few starts in a row can therefore destroy a cage. This is why manufacturers limit the number of starts per hour.

With external resistors the heat divides in the ratio of the resistances, so most of it stays outside the motor. This is the real advantage of the wound rotor for heavy loads. A drive raises the frequency slowly, keeps the slip small and avoids most of the heat.

## 26. How to modify (r'_2) for squirrel cage motors?
A cage rotor can change its own resistance, with the skin effect.

The rotor frequency is $f_r = s f_s$. At start it is 50 Hz, in operation only 1 to 2 Hz. The lower part of a deep bar is linked with more slot leakage flux than the upper part, so at 50 Hz its reactance is higher and the current is pushed towards the top of the bar. The effective cross-section becomes small and the resistance large.

At running speed the frequency is almost zero, the current spreads over the whole bar, and the resistance is low. For cold copper the skin depth is about 9 mm at 50 Hz and about 66 mm at 1 Hz. The bar must be deeper than the first value.

The figure shows a copper bar 30 mm deep, with the calculated current density $J(y)$ over its height. Both bars carry the same total current. At 50 Hz the density at the top is four times the mean value and the lower half carries little. At 1.5 Hz the density is uniform.

## 27. Deep Rotor Bars: Resistance and Frequency
At start $s=1$ and the bar sees 50 Hz. In operation it sees 1 to 2 Hz.

**Click 1.** The value is calculated with $\rho=2.1\cdot10^{-8}\ \Omega$m, copper at about 80 °C.

**Click 2.** If the bar is much deeper than $\delta$, the current behaves as if it flowed uniformly in the top layer of thickness $\delta$. The resistance is higher by $h/\delta$. The curve is the exact solution for a rectangular bar in an open slot. With $\xi=h/\delta$ it is

$$\frac{R_{ac}}{R_{dc}}=\xi\,\frac{\sinh2\xi+\sin2\xi}{\cosh2\xi-\cos2\xi}$$

At $\xi=2.9$ both give 2.9. At 1.5 Hz the ratio is 1.0.

**Click 3.** Compare this with the slide "More Torque with Less Current?": three times the resistance at start gives more than twice the starting torque. Only the part of the bar inside the slot shows the effect, the end rings do not, so the change of the whole $r_2'$ is a little smaller. The leakage reactance of the bar also falls at 50 Hz, which raises the starting current again.

## 28. Rotor Bar Shapes
The curves show how the shape of the bar sets the torque curve. The classes are the NEMA design classes.

- **A:** a large bar near the surface. Low resistance, small slip, high peak torque, high starting current.
- **B:** a deeper bar. Similar starting torque with less starting current. This is the standard motor.
- **C:** double cage. The small upper bar has high resistance and carries the starting current. The large lower bar carries the running current. High starting torque and still a low slip.
- **D:** only a small bar of high resistance. The highest starting torque, but a large slip and low efficiency. It suits presses and hoists with short peaks.

Compare the curves at slip 1 for the start, and near slip 0 for the running loss.

## 29. Complete Torque Characteristics
**Yes, both are possible.** The slip is $s=(n_s-n)/n_s$ and nothing limits $n$ to the range from 0 to $n_s$.

- If an engine or the wind turns the rotor faster than $n_s$, then $s<0$.
- If the rotor turns against the field, $n$ is negative and $s>1$.

**Click 1.** The torque equation holds for all these values of slip. The figure is one continuous curve with three regions.

## 30. Full Operating Range of Induction Machines
The horizontal axis has two scales, speed in percent and slip. The torque is positive in the direction of the rotating field.

- **Motor region**, $0<n<n_s$: torque and speed have the same direction. The mechanical power is positive.
- **Generator region**, $n>n_s$: the torque changes its sign and acts against the rotation. The machine takes power from the shaft.
- **Braking region**, $n<0$: the torque still points in the direction of the field, but the rotor turns the other way. The torque brakes it.

The negative peak is larger than the positive one. In generator operation the voltage drop on the stator resistance has the opposite effect on the air-gap voltage.

## 31. Full Operating Range, live
Move the speed slider through all three regions. The left picture shows the field (green) and the rotor (blue) turning. The right picture is the machine cut along its shaft, with the stator outside and the rotor cage inside. The arrows are the powers that meet in the rotor. Their widths follow the real size, the numbers are in percent of the air-gap power.

The three powers always have the ratio

$$P_{ag} : P_m : P_{cu,2} = 1 : (1-s) : s$$

- At 85 % speed the slip is 0.15, so 15 % of the air-gap power heats the rotor.
- Above 100 % the shaft arrow and the air-gap arrow turn round and the machine feeds the grid. The heat arrow never turns round.
- Below 0 % the shaft and the grid both send power into the rotor. All of it becomes heat.
- At exactly 100 % the torque and all powers are zero.

## 32. Operation Modes of Induction Motors
The operating mode depends only on the slip:

| Mode | Slip | Speed |
|---|---|---|
| Motoring | $0<s<1$ | between standstill and $n_s$ |
| Generating | $s<0$ | above $n_s$ |
| Braking (plugging) | $s>1$ | against the field |

Nothing changes in the machine or its connections between motoring and generating. Only the shaft speed decides.

The figure shows the machine cut along its shaft. The blue arrow is the power through the air gap, set to 100 %. The green arrow is the power of the shaft, the orange arrow the heat in the rotor. The widths have the same scale. The numbers follow from $P_{cu,2}=sP_{ag}$ and $P_m=(1-s)P_{ag}$.

- $s=0.05$: 95 % goes to the shaft, 5 % heats the rotor.
- $s=-0.05$: the turbine delivers 105 %. The rotor keeps 5 % as heat, and 100 % crosses the air gap to the stator.
- $s=2$: the grid and the inertia each deliver 100 %. The rotor has to take 200 % as heat.

## 33. Motoring
Follow the arrows from left to right.

$$P_{in} - P_s - P_f = P_{ag}, \qquad P_{ag} - P_r = P_{mech}, \qquad P_{mech} - P_v = P_{out}$$

$P_s$ is the stator copper loss, $P_f$ the iron loss, $P_r = sP_{ag}$ the rotor copper loss and $P_v$ the mechanical loss from friction and windage. The stray-load loss is a small rest that is hard to calculate, often set to about 1 % of the output.

$P_{mech}=(1-s)P_{ag}$. A motor with 4 % slip can therefore never be more than 96 % efficient, however good the rest of it is.

## 34. Generating
The same machine with all main arrows reversed. The shaft delivers $P_{in}$, and after the losses $P_{out}$ goes to the grid. The loss arrows keep their direction, because losses always leave the machine as heat.

With $s<0$ the resistance $r_2'(1-s)/s$ in the equivalent circuit is negative: it is a source.

The induction generator still needs reactive power for its magnetizing current. It takes it from the grid or from capacitors. The word "generator" refers only to active power. A cage machine alone, without any of these, does not build up a voltage.

## 35. Braking (Plugging)
Interchanging two stator leads reverses the rotating field at once. The rotor still turns in the old direction, so the slip jumps to

$$s = \frac{-n_s - n}{-n_s} = 1 + \frac{n}{n_s} \approx 2$$

**The left part of the figure** shows the crossed leads R and Y. The field (green) now turns clockwise, the rotor (blue) still anticlockwise. The torque pulls the rotor in the direction of the field and brakes it.

**The right part** shows the power. The air-gap power $P_{ag}$ from the grid and the mechanical power $P_m$ from the inertia both flow into the rotor. Nothing leaves it except heat. Stopping from no load by plugging heats the rotor with about three times the kinetic energy.

The supply must be opened at zero speed, or the motor starts in the reverse direction. A crane uses the same mode when the load pulls the rotor backwards.

## 36. Plugging: Heat in the Rotor
**Click 1.** The derivation on the slide "Heat in the Rotor during the Start" is valid for any two slips. Without load torque only the limits of the integral change.

**Click 2.** During plugging the slip falls from 2 to 1, and $2^2-1^2=3$. One part is the kinetic energy of the rotor. The other two parts come from the grid, although the motor only has to stop. The stator delivers $T\omega_s$ during the whole stop, and $\int T\omega_s\,dt=J\omega_s^2$, which is two parts.

**Click 3.** If the supply is not switched off at zero speed, the motor continues in the other direction, and one more part is added. A motor that can start ten times per hour can therefore reverse only two or three times per hour.

Friction and load torque help the braking, so the real heat is a little lower.

## 37. Machine Dynamics
This is Newton's law for rotation. The difference between the electrical torque and the load torque accelerates the total inertia of motor and load:

$$T_{elec} - T_{load} = (J_M + J_L)\frac{d\omega_m}{dt}$$

- $T_{elec}>T_{load}$: the speed rises.
- $T_{elec}=T_{load}$: the speed is constant, at any value. It does not mean standstill.
- $T_{elec}<T_{load}$: the speed falls.

The chain in the figure goes from voltage to torque, then by one integration to speed and by a second one to position. The inertia prevents a jump of the speed. The torque can change within milliseconds.

## 38. Machine Dynamics
A steady state needs $T_{motor}=T_{load}$. To test the stability, push the speed up a little and look at which torque is larger.

- **Point B:** a higher speed gives less motor torque than load torque. The motor slows down and returns to B. Stable.
- **Point A:** a higher speed gives more motor torque than the load needs. The motor accelerates away from A until it reaches B. A lower speed makes it stop. Unstable.
- **Point C:** the same test as B with a fan-type load. Stable.

The condition is $\dfrac{dT_{motor}}{d\omega} < \dfrac{dT_{load}}{d\omega}$. With constant load torque only the shaded side of the peak is usable. A fan load can also be stable at a point on the left of the peak.

## 39. Which Crossing Is Stable?
This is the test of the previous slide in formulas.

**Click 1.** Write the torque balance for the crossing point and for a point beside it, and subtract. The torque curves are replaced by their tangents. The result is a first-order equation.

**Click 2.** If the bracket is negative, a deviation dies away. If it is positive, it grows. For a constant load torque the second slope is zero, so the motor curve must fall. For a fan $dT_{load}/d\omega$ is positive, and a point on the rising part can be stable too.

**Click 3.** The lower plot is calculated with the full curve and $T_{load}=1.35\,T_{rated}$. From A a deviation of 1 % is enough: the motor either runs up to B or stops. From B a deviation of 2.5 % disappears within a few tens of milliseconds.

The calculation uses the steady-state torque curve. For the fast decay at B the electrical transients have a similar speed, so the real motor may show a small oscillation.

## 40. Four-Quadrant Operation
The axes are speed $\omega_M$ and torque $T_M$. The blue arrow is the direction of rotation, the red arrow the direction of the torque.

- **I and III:** both have the same direction, so $P = T\omega > 0$. The machine is a motor, clockwise in I and counterclockwise in III.
- **II and IV:** they have opposite directions, so $P<0$. The machine brakes and generates.

An elevator needs all four quadrants. An electric car needs at least forward motoring and forward braking, and the same for reverse. A pump needs only quadrant I. The number of quadrants decides which converter the drive needs.
