## 2. Full Operating Range of Induction Machines
This is the starting point of the lecture: one curve for one voltage, one frequency and one rotor resistance. Speed control means that we move or change this curve.

Read the slip scale below the speed scale. Motoring lies between slip 1 and 0, generating below 0, braking above 1. Near synchronous speed the curve is almost a straight, steep line. A real motor works there, and we use this line for the calculations later in the lecture.

## 3. Operation Modes of Induction Motors
The slip alone decides the mode: motoring for $0<s<1$, generating for $s<0$, braking for $s>1$.

For speed control this is important. When a drive lowers its frequency quickly, the synchronous speed falls below the rotor speed. The slip becomes negative and the motor turns into a generator until the rotor has slowed down.

The figure shows the machine cut along its shaft. The power through the air gap (blue) is set to 100 %. The rotor always takes the part $s$ as heat (orange), and the shaft gets the part $1-s$ (green). In braking with $s=2$ grid and inertia both deliver 100 % and the rotor takes 200 %.

## 4. Motoring
Electrical power enters at the stator, crosses the air gap and leaves at the shaft. The rotor copper loss is a fixed part of the air-gap power:

$$P_r = sP_{ag}, \qquad P_{mech}=(1-s)P_{ag}$$

Keep this in mind for all methods of speed control. A method that lowers the speed by a larger slip wastes power in the rotor. At half speed ($s=0.5$) half of the air-gap power is lost. A method that lowers the synchronous speed keeps the slip small and stays efficient.

## 5. Generating
Above synchronous speed the torque opposes the rotation and the power flows from the shaft to the stator. The losses keep their direction.

A machine at the grid needs an external drive to reach this mode, for example a wind turbine or a descending load. A machine at an inverter only needs a lower stator frequency. The energy of the rotating masses then flows back into the dc link. This is regenerative braking.

## 6. Braking (Plugging)
Two interchanged leads reverse the field. In the left part of the figure the field (green) turns clockwise and the rotor (blue) still anticlockwise, so the slip becomes about 2. In the right part the rotor receives power from both sides, $P_{ag}$ from the grid and $P_m$ from the inertia of the load, and turns all of it into heat.

Plugging stops a motor fast, but it is hard on the motor: the current is even higher than at start. It is not a method for frequent braking. A drive brakes better by lowering the frequency step by step.

## 7. Machine Dynamics
The torque balance is the bridge between the motor curve and the motion:

$$T_{elec}-T_{load}=J\frac{d\omega}{dt}$$

Example: with $J=0.5$ kg·m² and 10 N·m of extra torque the acceleration is 20 rad/s². The motor needs $157/20 \approx 7.9$ s to reach 1500 rpm. To change the speed we must first create a torque difference. Every method of speed control does this by changing the motor curve.

## 8. Machine Dynamics
The speed settles where the motor curve and the load curve cross. Points B and C are stable, point A is not: after a small rise in speed at A the motor torque exceeds the load torque, and the speed moves away.

If we want another speed, we have two choices. We can change the load curve, for example with a valve in front of a pump, or the motor curve. The first choice wastes energy. The rest of the lecture is about the second.

## 9. Speed Control Problems
Three situations need speed control:

- **Click 1:** the load is constant and the user wants another speed, for example on a conveyor belt.
- **Click 2:** the load changes but the speed must stay constant, for example on a machine tool.
- **Click 3:** both change, as in an electric vehicle.

**Click 4.** The grid gives one fixed motor curve, so each load torque belongs to exactly one speed. To choose the speed we must modify the curve. The torque equation shows what we can change: the voltage $V$, the rotor resistance $r_2'$ and the frequency $f$. The number of poles is a fourth possibility, but only in large steps.

In the figure the grey curve belongs to the grid, and the blue point is the present operating point. The red point is the one we want. In the first case it moves horizontally, in the second vertically, in the third in both directions. None of the red points lies on the grey curve on its stable side. The dashed curve is the one that a drive has to create, here with another frequency.

## 10. Closed Loop Control of an Electrical Machine
Three control loops lie one inside the other. Each circle compares a command with a measured value, and the controller works on the difference.

- The **current loop** (red) is the innermost and fastest. It controls the torque and protects motor and converter from overcurrent.
- The **speed loop** (blue) around it gives the current command.
- The **position loop** (green) outside gives the speed command. A drive without position control ends at the speed loop.

The right side is the power part: source, converter, motor and load. The current is measured in the lines to the motor, speed and position at the shaft.

An outer loop must be several times slower than the loop inside it. Then it can treat the inner loop as ideal.

## 11. Speed Control Methods
The torque is proportional to $V^2$ at every slip. With $V/\sqrt2$ the whole curve shrinks to 50 %, with $V/2$ to 25 %. The synchronous speed and the slip of the peak do not move.

The three dots on the load curve show the result: the speed changes only a little. With less voltage the motor soon has too little torque and stalls. The slip and the rotor loss also rise.

This method is used for small fans, where the load torque falls quickly with the speed, and for soft starting. It is no solution for real speed control.

## 12. Speed Control Methods
More resistance in the rotor circuit moves the peak to a lower speed. The height of the peak stays the same. The crossing with the load curve moves to the left, and the speed falls.

The price is the loss. The rotor circuit turns $sP_{ag}$ into heat. At 70 % speed that is 30 % of the air-gap power. Most of the heat appears in the external rheostat, so the motor survives it, but the energy is lost.

A second problem is the weak speed hold: with a large resistance the curve is flat, so a small change of the load gives a large change of speed. The method works only with slip rings.

## 13. Why Slip Control Wastes Power
Both methods seen so far, lower voltage and more rotor resistance, leave the synchronous speed at its value. The torque needs the air-gap power $P_{ag}=T\omega_s$, whatever the rotor speed is. Only the part $1-s$ reaches the shaft.

**Click 1.** With constant torque the loss grows in proportion to the slip. At half speed the rotor circuit burns as much power as the shaft delivers. With voltage control this heat stays inside the motor.

**Click 2 and 3.** For a fan the torque falls with the square of the speed, so the loss has a maximum. Set the derivative of $x^2-x^3$ to zero: $x=2/3$. In the figure the loss is divided by the rated shaft power at 97.2 % speed, so the maximum is 16 %. This is six times the rotor loss of rated operation, while the fan on the shaft moves less air for cooling. This is why voltage control is used only for small fans.

The green curve is the rotor loss with constant $V/f$. The slip speed follows the torque, and the loss at low speed is almost zero.

## 14. Speed Control Methods
The synchronous speed is $n_s = 120f/p$. A new frequency moves the whole curve along the speed axis. The rotor speed $f_m$ cannot jump, so the operating point first moves vertically.

- **(A) Higher frequency.** The slip frequency $f_r$ grows to $f_r^*$ and the torque jumps above $T_L$. The motor accelerates along the new curve until the torque is $T_L$ again, now at a higher speed.
- **(B) Lower frequency.** The new synchronous speed is below the rotor speed. The slip becomes negative, the torque too, and the motor brakes itself down to the new speed. It works as a generator during this time.

In both final states the slip frequency is as small as before, so the rotor loss stays small. This is why frequency control is the best method.

## 15. Linear Approximation of Torque
This is the full torque equation. It comes from the Thevenin equivalent of the stator: $V_{th}$ and $R_{th}+jX_{th}$ replace the supply, the stator branch and the magnetizing branch. The rotor current is

$$I_2' = \frac{V_{th}}{\sqrt{(R_{th}+r_2'/s)^2+(X_{th}+X_2')^2}}, \qquad T_e = \frac{3 I_2'^2\, r_2'/s}{\omega_s}$$

Use the synchronous speed $\omega_s$ here, not the rotor speed, because $3I_2'^2r_2'/s$ is the air-gap power and not the mechanical power. This is a common mistake.

In steady state the slip is below about 5 %. Then most terms of the equation can be dropped, as the next slide shows.

The figure shows this circuit. The three elements in the upper wire limit the current. The resistance $r_2'/s$ takes the whole air-gap power and is the only element that depends on the speed.

## 16. Linear Approximation of Torque
Take typical per-unit values: $r_2'=0.03$, the resistances and reactances 0.03 to 0.1. At $s=0.03$ the term $r_2'/s$ is 1. It is ten times larger than the others, so the denominator is simply $(r_2'/s)^2$:

**Click 1.**

$$T_e \approx \frac{3V_{th}^2}{(r_2'/s)^2}\cdot\frac{r_2'}{s\,\omega_s} = \frac{3V_{th}^2\,s}{r_2'\,\omega_s}$$

The rotor is almost purely resistive at small slip, so the current is in phase with the air-gap voltage and proportional to the slip.

What remains in the circuit is one source and one resistance. The current is $V_{th}/(r_2'/s)$ and the air-gap power $3V_{th}^2/(r_2'/s)$. Divide it by $\omega_s$ to get the torque on the slide.

## 17. Linear Approximation of Torque
For a fixed supply everything except the slip is constant, so $T_e\approx ks$. The curve near synchronous speed is a straight line.

This gives quick answers. If a motor has 3 % slip at rated torque, it has 1.5 % at half torque. At 1.5 times the torque the slip is about 4.5 %.

Do not use the line for the starting torque or near the peak. There the leakage reactance limits the current, and the formula gives values that are far too large.

The figure compares the line with the exact curve of a 15 kW motor ($R_1=0.3\ \Omega$, $r_2'=0.25\ \Omega$, $X_1+X_2'=1.6\ \Omega$, $X_m=25\ \Omega$). The line gives 3 % too much torque at $s=0.01$, 10 % at $s=0.03$ and more than twice the real torque at $s=0.15$.

## 18. Variable Stator Voltage Frequency
The applied voltage is almost equal to the induced voltage $E = 4.44 f_s N_s\Phi$. With constant $V$ the product $f_s\Phi$ is constant.

**Click 1.** At half the frequency the flux would have to double. The iron is already near the knee of its magnetization curve at rated flux, so it saturates. The magnetizing current becomes many times larger, and iron loss and copper loss overheat the motor.

The rule is simple: when you lower the frequency, lower the voltage too.

In the figure the frequency falls only from 50 to 40 Hz at constant voltage. The flux has to rise by 25 %. Because of the knee of the magnetization curve the peak of the magnetizing current becomes 3.4 times larger, and its rms value 2.8 times. The current is no longer sinusoidal: it has high peaks where the flux is at its maximum. At 25 Hz the current would be far outside the diagram.

The curve is a typical one for a machine, $i_m=0.65\,\Phi+0.35\,\Phi^9$ in per unit. The exact shape depends on the steel and the air gap.

## 19. Variable Stator Voltage Frequency
Here the voltage is constant and the frequency goes from 20 to 70 Hz. Above the rated frequency the flux $\Phi\propto V/f$ falls, and the maximum torque falls with its square:

$$T_{max}\propto\left(\frac{V}{f}\right)^2$$

Check it with the peaks: about 75 N·m at 60 Hz and 57 N·m at 70 Hz. The ratio 0.76 is close to $(60/70)^2=0.73$. The stator resistance causes the small difference.

The very high curves at 20 and 30 Hz exist only on paper. The real motor would saturate, as the previous slide explained.

## 20. How can we keep Phi constant?
The flux is the integral of the voltage. During one positive half wave the flux goes from its negative peak to its positive peak, so the area of the half wave gives the flux:

$$2 N_s\hat\Phi = \int_0^{T/2} v\,dt \quad\Rightarrow\quad \Phi \propto \frac{V}{f}$$

This is the same as $E = 4.44f_sN_s\Phi$ with $E\approx V$.

**The page starts with the problem:** 25 Hz and still 400 V. The half wave lasts twice as long as at 50 Hz, its area is twice as large, and the flux would be 200 %. The core saturates.

- Lower the **voltage** by hand. At 200 V the area is as large as at 400 V and 50 Hz, and the flux is rated.
- In the right plot the point must lie on the green line of 8 V per Hz. Above the line there is too much flux, below it the field is weak and the torque small.
- Choose **with f** and move the frequency: the voltage follows, and the height of the flux curve does not change. Above 50 Hz the voltage stays at 400 V, so the flux falls.

The page draws the flux that the voltage asks for. In a saturated machine the magnetizing current becomes very large before this flux is reached. At low frequency the voltage drop on the stator resistance also matters. Drives add a small extra voltage there, called voltage boost.

## 21. Constant V/f Operation (or Constant Flux)
With constant flux the torque depends only on the slip speed. The curve keeps its shape and its height and slides along the speed axis. Compare it with the constant-voltage curves two slides before.

With the load torque $T_L$ the five operating points lie on a horizontal line. The distance $\omega_{sl}$ to the synchronous speed is the same for each frequency. The rotor loss $T\omega_{sl}$ is therefore the same too, and the drive is efficient at low speed.

Watch the difference between slip and slip speed. If the slip speed is 60 rpm, the slip is 4 % at 1500 rpm and 10 % at 600 rpm.

## 22. Constant Flux: Torque Depends on Slip Speed
This is the reason for the parallel curves on the previous slide.

**Click 1.** Replace the slip by the slip speed $\omega_{sl}=\omega_s-\omega_m$. The voltage and the synchronous speed then appear only as the ratio $V/\omega_s$, and this ratio is proportional to the flux. If it is constant, the torque does not know which frequency is applied.

**Click 2.** The leakage reactance is proportional to the frequency, so the maximum torque contains the same ratio. Height and shape of the curve stay the same. Here $V$ is the phase voltage, $\omega_s$ the mechanical synchronous speed.

**Click 3.** In the figure the three curves of 50, 30 and 15 Hz lie on top of each other. They are calculated with the full equation. The dashed line is the linear formula. A drive uses this curve in the other direction: to get a torque, it sets the slip speed.

The stator resistance is neglected here. The slide after the animation shows where this fails.

## 23. Constant V/f Operation, live
Change the frequency and watch the rotor follow. The arrow shows the difference between motor torque and load torque.

- Go from 50 to 60 Hz: the torque jumps up, the motor accelerates and settles with the load torque again.
- Go from 50 to 25 Hz: the torque becomes negative. The motor regenerates until it reaches the new speed.
- Choose "V constant" and a low frequency. The flux bar turns red: a real core would saturate.
- Go to 80 Hz. The voltage is at its limit, so the flux and the maximum torque fall. With a load torque of 60 N·m the motor stalls.

## 24. Low Frequency: Voltage Boost
The derivation before used $E\approx V$. This fails at low frequency.

**Click 1.** The voltage falls with the frequency, the resistive drop does not. At 5 Hz a third of the voltage is lost before it can produce flux.

**Click 2.** The upper plot shows the result. The numbers at the curves are the frequencies in Hz. The red curve for 5 Hz stays below the rated torque, so a loaded conveyor or crane would not start.

**Click 3.** With 8 V of extra voltage at standstill, reduced linearly to zero at 50 Hz, the 5 Hz curve reaches 132 N·m.

Too much boost is dangerous. At no load the drop on $R_1$ is small, and the full 30 V instead of 23 V act on the flux at 5 Hz: about 30 % too much, and the core saturates. A motor with a fixed boost gets hot at low speed without any load. Better drives measure the current and add $R_1I$ only when it is there (IR compensation). $R_1$ also changes by up to 40 % between a cold and a hot motor.

## 25. Constant V/f Operation (or Constant Flux)
The upper part is the power circuit: rectifier, dc link, PWM inverter, motor. The lower part is the control. Follow the signals:

1. The speed command $n^*$ is compared with the measured speed $n$. A PI controller works on the error.
2. Its output is the slip frequency $f_r^*$. The limiter keeps it below the value of maximum torque, so the motor cannot pull out and the current stays limited.
3. The measured speed, converted to a frequency $f_m$, is added: $f_s^* = f_m + f_r^*$.
4. The V/f block gives the voltage $V_s^*$ for this frequency.

The inverter receives $V_s^*$ and $f_s^*$. The small pictures show the result: at 20 Hz the pulses give a low sine, at 60 Hz a high one.

## 26. Constant V/f Operation (or Constant Flux)
The power circuit has three parts.

- **Input converter:** six diodes rectify the grid voltage. For 400 V line-to-line the dc voltage is about $1.35\cdot400 = 540$ V. Power can flow only from the grid to the dc link.
- **DC bus:** $L$ and $C$ smooth the voltage. The capacitor also supplies the current pulses of the inverter.
- **Output inverter:** six IGBTs with parallel diodes. Each motor terminal is connected to the positive or the negative rail. PWM gives the desired voltage and frequency.

In braking the current flows back through the inverter diodes and charges the capacitor. Because the diode rectifier blocks this energy, a braking resistor or an active rectifier is needed.

## 27. Constant V/f Operation (or Constant Flux)
With constant flux the motor gives the same torque at each speed up to $\omega_{base}$. The drive raises the frequency together with the speed, so the operating point slides along the horizontal line.

The horizontal line in the figure is the rated torque, for continuous operation. For a short acceleration the drive can choose the slip speed of the peak and use the **maximum torque** all the way. The current is then several times the rated value, so time and temperature limit this mode.

Compare this with a motor at the grid, which gives its maximum torque at only one speed during the run-up. The base speed is where the inverter reaches its full voltage.

## 28. Constant V/f Operation (or Constant Flux)
The table compares an electric car with a combustion car. The electric car is quicker from standstill, because an electric motor with an inverter gives its full torque at zero speed and needs no gear change.

A quick check: 60 mph is 26.8 m/s. In 1.9 s the mean acceleration is 14.1 m/s², about 1.4 g. In 2.4 s it is 11.2 m/s².

At high speed the picture changes. There the power decides and not the torque, which is why the top speeds in the table are so close to each other.

## 29. Constant V/f Operation (or Constant Flux)
Another comparison, now between electric cars. Look at the acceleration time and the power together: they do not follow each other exactly. Tyre grip, vehicle mass, gear ratio and the power of the battery also limit the acceleration.

The curve behind all of them is the one of this lecture: constant torque up to the base speed and constant power above it. The videos show the first region.

## 30. Flux Weakening Range
Above $\omega_{base}$ the voltage is at its limit. The frequency still rises, so the flux falls: field weakening.

- **Constant torque region:** full flux. The voltage rises with the speed.
- **Constant power region:** the drive raises the slip speed, so the current stays at its rated value. The torque falls as $1/\omega$ and the power stays constant.
- **Breakdown torque region:** the maximum torque falls faster, as $1/\omega^2$. At $\omega_{BT}$ it meets the constant-power curve. Beyond this speed the motor follows its breakdown torque and the power falls too.

A motor with twice as much breakdown torque as rated torque reaches about twice the base speed with constant power.

## 31. Flux Weakening Range
The figure shows all quantities on one speed axis.

| Quantity | Below $\omega_{base}$ | Above $\omega_{base}$ |
|---|---|---|
| Voltage | rises with speed | constant, at the limit |
| Flux | constant | falls as $1/\omega$ |
| Current | constant | constant |
| Torque | constant | falls as $1/\omega$ |
| Power | rises with speed | constant |
| Slip frequency | constant | rises |

The limits have physical reasons: insulation and inverter limit the voltage, saturation limits the flux, cooling limits the current, and the mechanical strength of the rotor limits the speed. The voltage does not start at zero because of the drop on the stator resistance.

## 32. Flux Weakening: Where Does Constant Power End?
**Click 1.** The maximum torque is proportional to $(V/f)^2$. With constant voltage it falls with the square of the speed.

**Click 2.** For constant power the torque has to fall only with the first power of the speed.

**Click 3.** The steeper curve reaches the other one at the speed $\omega_{BT}$. The overload capability of the motor at base speed decides how far its constant power range goes. Because $T_{max}\approx3V^2/(2\omega_sX)$, a motor for a wide speed range needs a **small leakage reactance**. This contradicts the wish for a small starting current, but a motor at an inverter never starts directly.

**Click 4.** The simple formula gives 2.6. The curves are calculated with the stator resistance, which loses importance at high frequency, so they meet at 2.9.

A drive keeps a margin of 20 to 30 % to the pull-out torque. Its usable range is therefore a little shorter than the calculated one. Beyond $\omega_{BT}$ the motor can still run, but with less power.

## 33. Rotor Resistance Control
The figure shows a wound-rotor machine that is driven by a wind turbine above synchronous speed, so it works as a generator. The rotor winding is connected through slip rings and brushes to three resistors. The widths of the arrows follow the power. Losses in the machine itself are left out.

The torque is the same on the field and on the shaft. The field turns with $n_s$, the shaft with $n$. The stator therefore gets the part $n_s/n$ of the shaft power, and the rest leaves through the slip rings:

$$\frac{P_{stator}}{P_{shaft}} = \frac{1}{1-s}, \qquad \frac{P_{rotor}}{P_{shaft}} = \frac{-s}{1-s}$$

At $n = 1.43\,n_s$ the slip is $-0.43$. Then 70 % of the shaft power goes from the stator to the grid and 30 % becomes heat in the resistors.

Lower the speed: at 110 % only 9 % is lost. The larger the slip, the more energy is wasted. This is the same reason why resistance control of a motor is inefficient.

## 34. Slip Energy Recovery
The resistors are replaced by a converter. The first half changes the rotor voltage of slip frequency to dc, the second half changes the dc to 50 Hz. The 30 % is no longer heat but electric energy for the grid.

Use the buttons to compare both circuits at the same speed. The power that leaves the rotor is the same. Only its destination changes.

The converter carries only the slip power. At 143 % speed this is 30 % of the shaft power, at 110 % only 9 %. The converter is therefore smaller and cheaper than one for the full power. The older form of this idea for motors is the static Scherbius or Kramer drive.

## 35. Doubly-fed Induction Generators(DFIG)
In a doubly-fed induction generator both windings are connected to the grid: the stator directly, the rotor through slip rings and two converters with a common dc link.

The rotor-side converter feeds a current with slip frequency, $f_r = sf_s$. The sum of rotor speed and rotor field speed is always the synchronous speed, so the stator gives 50 Hz at every wind speed:

- Below synchronous speed the rotor takes power from the grid.
- Above synchronous speed stator and rotor both deliver power.

The control system also sets the reactive power. The gearbox is needed because the blades turn at 10 to 20 rpm and the generator at about 1500 rpm.

## 36. DFIG: How Much Power Goes through the Converter?
**Click 1.** The torque at the shaft is the same as the torque of the field. The field turns with $\omega_s$ and the shaft with $\omega_m$, so the two powers differ by the factor $1-s$.

**Click 2.** The difference passes through the slip rings and the converter. Above synchronous speed the slip is negative and the rotor power is positive.

**Click 3.** At 1.3 times synchronous speed: $P_s=2/1.3=1.54$ MW. The rest is rotor power.

The curves assume that the turbine follows its best operating point, where the power grows with $n^3$. Below $n_s$ the wind is weak, so the power taken by the rotor is small, 0.13 MW at $0.7\,n_s$.

The price for the small converter: the stator is connected directly to the grid. During a short circuit in the grid large currents are induced in the rotor, and the converter needs a protection circuit (crowbar). New large turbines often use a converter for the full power for this reason.

## 37. Doubly-fed Induction Generators
The person on the nacelle shows the size of the machine. The rotor hub, gearbox, generator, brake and yaw drive all sit at the top of the tower.

The doubly-fed generator became popular in wind turbines because it gives variable speed with a small converter. Variable speed lets the turbine follow the best ratio of blade tip speed to wind speed and catch more energy.

## 38. Doubly-fed Induction Generators
The cut-away shows the drive train. The main shaft comes from the hub and turns slowly with a high torque. The gearbox raises the speed. The generator at the back runs fast, so it can be small.

Torque sets the size of an electrical machine. A ratio of 1:100 in the gearbox makes the torque of the generator a hundred times smaller. A turbine without a gearbox needs a very large generator with many poles.

## 39. Doubly-fed Induction Generators
Assembly of a nacelle in the factory. Compare the size of the workers with the parts of the drive train.

Weight at the top of the tower is expensive, because tower and foundation must carry it. This is one reason for a compact, fast generator with a gearbox. The brushes and slip rings of the doubly-fed machine need regular service, which is a disadvantage at sea.

## 40. Doubly-fed Induction Generators
The nacelle of a 6 MW offshore turbine before its installation. At this size the slip power of $\pm30\,\%$ means a converter of about 2 MW instead of 6 MW.

The link leads to more pictures of large offshore turbines.

## 41. Doubly-fed Induction Generators
An offshore wind farm. The wind at sea is stronger and steadier than on land, so a turbine delivers more energy per year. Foundations, cables and service are more expensive.

The many turbines are connected to a collector platform, and from there the power goes to land.

## 42. Doubly-fed Induction Generators
The yellow structure is a foundation for an offshore turbine, photographed on land. Its legs stand on piles in the seabed. The people in front give the scale.

For offshore turbines the foundation is an important part of the total cost. This is a reason to build few large turbines instead of many small ones.

## 43. Solved problems
Turn each observation into an equation before you calculate.

- **i)** No-load speed 745 rpm is just below the synchronous speed. With 50 Hz the possible values are 3000, 1500, 1000, 750. So $n_s=750$ rpm and the machine has **8 poles**.
- **ii)** The motor starts only when the load is 236 N·m or less. So the starting torque is 236 N·m.
- **iii)** The motor stalls when the load pushes it below 600 rpm. So the maximum torque is at 600 rpm:

$$s_{maxT}=\frac{750-600}{750}=0.2$$

The stator resistance is neglected, so only $r_2'$ and the total leakage reactance $X$ are unknown.

## 44. CH2 - Q4
**Click 1.** With $R_1=0$ the peak lies at $s_{maxT}=r_2'/X = 0.2$, so $r_2'=0.2X$.

Phase voltage $V=380/\sqrt3=219.4$ V, synchronous speed $\omega_s=750\cdot2\pi/60=78.54$ rad/s. The starting torque ($s=1$) is

$$T_{st}=\frac{3V^2}{\omega_s}\cdot\frac{r_2'}{r_2'^2+X^2}=\frac{3\cdot219.4^2}{78.54}\cdot\frac{0.2}{1.04\,X}=236\ \text{N·m}$$

This gives $X\approx1.50\ \Omega$ and $r_2'\approx0.30\ \Omega$.

Check with the shape of the curve: $T_{max}=\dfrac{3V^2}{2\omega_sX}\approx614$ N·m, which is 2.6 times the starting torque. The formula $T/T_{max}=2/(s/s_m+s_m/s)$ gives 0.385 at $s=1$, the same ratio.

## 45. CH2 - Q4
The slip at 712.5 rpm is $s=(750-712.5)/750=0.05$, so $r_2'/s=5.99\ \Omega$.

$$P_{ag}=\frac{3V^2\,(r_2'/s)}{(r_2'/s)^2+X^2}=\frac{3\cdot219.4^2\cdot5.99}{5.99^2+1.50^2}\approx22.7\ \text{kW}$$

- Rotor copper loss: $sP_{ag}=0.05\cdot22.7\approx1.13$ kW
- Internal mechanical power: $(1-s)P_{ag}\approx21.5$ kW
- Net output: $21.5-1.518\approx20.0$ kW

The rotational loss is subtracted after the conversion to mechanical power, not from the air-gap power.

## 46. CH2 - Q4
Stator resistance and core loss are neglected, so the input power equals the air-gap power:

$$\eta=\frac{P_{out}}{P_{in}}=\frac{20.03}{22.68}\approx88.3\,\%$$

Check: the losses are $1.13+1.52=2.65$ kW, and $22.68-2.65=20.03$ kW.

The rotor alone limits the efficiency to $1-s=95\,\%$. The remaining difference comes from the rotational loss. A real motor also has stator copper loss and core loss, so its efficiency is lower.

## 47. Solutions
The link gives the worked solution of the problem. Try each part first and compare the intermediate results: 8 poles, $s_{maxT}=0.2$, $r_2'\approx0.30\ \Omega$, $X\approx1.50\ \Omega$, output 20 kW, efficiency 88 %.

## 48. 2016-MT2
A tower crane lifts, holds and lowers loads, so the motor must work in several quadrants.

**Click 1 and 2.** Constant speed means zero acceleration, so $T_{elec}=T_{load}$. The torque is the weight of the load times the radius of the drum, divided by the gear ratio. It does not depend on the speed.

**Lifting:** torque and speed have the same direction, the machine is a motor with $0<s<1$. The power goes from the grid to the potential energy of the load. When the load goes down at constant speed the torque keeps its direction, but the speed changes sign, and the machine brakes.

Without the parallel branch and the mechanical losses, the shaft power is $(1-s)P_{ag}$.

## 49. 2016-MT2
Use the linear torque equation, because the slip is small and no leakage reactance is given.

$V=400/\sqrt3=230.9$ V and $n_s=120\cdot50/6=1000$ rpm, so $\omega_s=104.7$ rad/s.

$$T=\frac{3V^2s}{r_2'\omega_s}\ \Rightarrow\ s=\frac{91\cdot0.5\cdot104.7}{3\cdot230.9^2}=0.0298$$

$$n=(1-0.0298)\cdot1000\approx970\ \text{rpm}$$

The slip speed is about 30 rpm. A slip of 3 % is well inside the linear range, so the approximation is justified. The mechanical power is $91\cdot101.6\approx9.2$ kW.

## 50. 2016-MT2
With constant $V/f$ the voltage rises to $400\cdot60/50=480$ V line-to-line, and $n_s=1200$ rpm, $\omega_s=125.7$ rad/s.

$$s=\frac{91\cdot0.5\cdot125.7}{480^2}=0.0248, \qquad n=(1-0.0248)\cdot1200\approx1170\ \text{rpm}$$

There is a faster way. At constant flux the torque depends only on the slip speed. The torque is still 91 N·m, so the slip speed is still 29.8 rpm, and $1200-29.8=1170.2$ rpm.

The usual mistake is to keep the slip at 0.0298. The slip speed stays constant, not the slip.

## 51. 2016-MT2
Draw two curves of the same shape. The first ends at 1000 rpm, the second at 1200 rpm. The load is a horizontal line at 91 N·m. A is at 970 rpm on the first curve, B at 1170 rpm on the second.

The path from A to B:

1. The frequency jumps to 60 Hz. The speed stays at 970 rpm because of the inertia.
2. The slip is now $(1200-970)/1200=0.19$. The torque jumps vertically to the new curve, far above 91 N·m.
3. The difference accelerates the load. The operating point moves along the 60 Hz curve towards 1200 rpm.
4. At 1170 rpm the torque has fallen to 91 N·m. The acceleration is zero: point B.

The peak value of the torque depends on the leakage reactance, which is not given. The linear formula would give about 700 N·m, but it is not valid at this slip.

## 52. 2016-MT2
All three sketches start with a constant value (point A) and end with a constant value (point B).

- **Speed:** no jump. It rises from 970 to 1170 rpm, steeply while the torque difference is large, and approaches the end value smoothly.
- **Torque:** jumps up at the switching instant, stays high, then falls back to **91 N·m**. The load is the same, so start and end values are equal.
- **Mechanical power** $P=T\omega$: jumps with the torque, falls again and ends higher than before: $91\cdot101.6=9.2$ kW at A and $91\cdot122.5=11.2$ kW at B.

If the initial slip lies beyond the peak of the new curve, the torque first rises to its maximum before it falls.

## 53. 2016-MT2: Solution of e) and f)
Left the two torque curves, right the three time functions of part f).

1. The frequency jumps at $t=0$. The speed is still 970 rpm. The operating point moves vertically from A to the 60 Hz curve, to about 380 N·m.
2. The torque is much larger than 91 N·m and accelerates the load. The point follows the 60 Hz curve (green path).
3. At 1170 rpm motor and load torque are equal again: point B.

The speed is continuous, torque and power jump. The torque ends at the value at which it started. The power ends higher, 11.2 kW instead of 9.2 kW, because the speed is higher. In between the motor delivers almost 40 kW, 2.4 times its rated power. A real drive would not let the frequency jump. It raises it with a ramp, so that motor and inverter stay within their current limits.

With another leakage reactance or inertia the height of the jump and the time scale change, but not the end points. The electrical transients are neglected.

## 54. 2016-MT2
Lifting at constant speed means that the motor power equals the rise of potential energy per second, $P=mgv$:

$$v=\frac{P}{mg}=\frac{16000}{1000\cdot9.81}\approx1.63\ \text{m/s}$$

Losses in gears and ropes are neglected. With an efficiency of 80 % the speed would be 1.3 m/s.

The result does not depend on gear ratio or drum radius. They only decide how the motor speed is converted to this rope speed.

## 55. 2016-MT2
The link gives the solution of the exam question. Compare your results: 970 rpm at 50 Hz, 1170 rpm at 60 Hz, and 1.63 m/s for the load.
