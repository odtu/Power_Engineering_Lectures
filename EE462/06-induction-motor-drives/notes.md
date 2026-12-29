## 2. Speed Control Problems
The speed of an induction motor is

$$n = (1-s)\,\frac{120 f}{P}$$

so there are only three handles: the slip $s$, the frequency $f$ and the number of poles $P$. A motor connected directly to the mains runs within a few percent of synchronous speed at every load, which is good for a pump at full flow and bad for everything that needs a variable speed.

This lecture starts with the methods that change the slip (stator voltage, rotor resistance, slip energy recovery) and then moves to the method that changes the frequency. Keep one fact in mind while you compare them: the rotor always receives $sP_{ag}$, so a method that runs at large slip must waste or recover a large power.

The three charts show the same motor with the same load torque, and the red dots are the operating points.

- **Voltage:** the curve only becomes lower. The dots stay close together, and at 60 % the motor is near its limit.
- **Rotor resistance:** the curve is stretched to the left. The speed falls, but the slip and the rotor loss rise.
- **Frequency:** the whole curve moves. The slip speed stays small at every speed, so this method is the efficient one.

The curves are calculated from the equivalent circuit of a 7.5 kW, 400 V, 4-pole motor. At 20 Hz the peak is a little lower because of the voltage drop on the stator resistance. A later slide returns to this point.

## 3. Voltage Control Techniques
At a given speed the torque is proportional to the square of the stator voltage, $T \propto V^2$. Lower voltage makes the whole torque-speed curve smaller, but the slip at maximum torque does not move, because $s_{Tmax}$ contains only resistances and reactances.

With a constant load torque the usable range is therefore narrow: the speed falls only until the maximum torque is reached, then the motor stalls. With a fan the load torque falls with the square of the speed, so a stable crossing exists over a wide range. The price is efficiency. At constant frequency the synchronous speed stays, and a rotor at half speed turns at least half of the air-gap power into heat.

The curves belong to a motor with high rotor resistance, which is normally used for this method. At 70 % voltage the maximum torque is 49 % of its original value. The constant torque load still finds an operating point, at 950 rpm instead of 1280 rpm. At 50 % voltage the curve lies below the red line and the motor stalls. The fan always finds a stable crossing: 1290, 1140 and 950 rpm.

The bound on the efficiency follows from the power flow. The shaft gets at most $(1-s)P_{ag}$, and the input is at least $P_{ag}$. At 950 rpm, $s = 0.37$ and the efficiency is below 63 %.

## 4. SCR Based AC Voltage Controller
Each line contains two thyristors connected back to back, one for each direction of the current. The gate triggering processor delays the firing, so each phase receives only a part of every half wave. The frequency stays at 50 Hz, only the rms value changes.

**Read the sentence on the slide with care: the chopped voltage is not sinusoidal.** It contains low order harmonics such as the 5th and 7th, which heat the motor and make the torque pulsate. This, together with the large slip loss, is the reason why the method is used for small motors with fan loads. The same circuit is common in larger sizes as a soft starter, where it works for a few seconds only.

## 5. SCR Based AC Voltage Controller
One phase with an R-L load explains the circuit. $S_1$ carries the positive half wave of $i_0$, $S_2$ the negative one. A thyristor turns on with a gate pulse and turns off by itself when its current reaches zero.

Because of $L$ the current does not end at the zero crossing of the voltage. It flows on until the energy in the inductance is used up. During that time the output is connected to the wrong polarity of the source, and this must be taken into account in the rms value.

The control range has a lower limit. If the firing angle $\alpha$ is smaller than the load angle $\varphi = \arctan(\omega L/R)$, the current of one thyristor has not ended when the other one is fired. The current is then continuous and the load sees the full sine wave.

## 6. SCR Based AC Voltage Controller
$S_1$ is fired at $\alpha$. From there to $\beta$ the load is connected to the source and $v_0 = v$. The current starts from zero, reaches its peak later than the voltage and becomes zero at $\beta > \pi$. Between $\pi$ and $\beta$ the load voltage is negative: the inductance returns energy to the source.

From $\beta$ to $\pi+\alpha$ no thyristor conducts, so $v_0 = 0$. $S_2$ then repeats the same process with the opposite sign.

The rms value follows from the shaded parts of the sine wave:

$$V_{0} = V_m\sqrt{\frac{1}{\pi}\int_{\alpha}^{\beta}\sin^2\theta\,d\theta}$$

A larger $\alpha$ gives a lower rms voltage. A usual mistake is to integrate to $\pi$, which is correct only for a purely resistive load.

## 7. Speed Control by Rotor Resistance Control
A wound rotor machine brings the three rotor phases out through slip rings and brushes. External resistors $R^*_{ext}$ add to the rotor resistance.

- The maximum torque does not depend on the rotor resistance, but the slip at which it occurs is proportional to it. The curve is stretched towards lower speed.
- With enough resistance the maximum torque is available at standstill, with a small starting current. This was the classical solution for cranes and mills.
- The rotor loss is still $sP_{ag}$. The external resistor only moves the heat out of the machine. At half speed half of the air-gap power is lost.

For constant torque, $r_2/s$ must stay constant, so doubling the total rotor resistance doubles the slip.

## 8. Speed Control by Rotor Resistance Control
Three variable resistors are clumsy. Here a diode bridge converts the slip-frequency rotor currents to a dc current $I_d$, the inductor keeps it smooth, and one switch across a single resistor $R_{ex}$ does the control.

When the switch is closed the current bypasses the resistor and the effective resistance is zero. When it is open the full $R_{ex}$ is in the path. With duty cycle $D$ the average value is $(1-D)R_{ex}$. The result is a continuously variable resistance without moving parts.

## 9. Speed Control by Rotor Resistance Control
The rotor current is the usual line current of a three-phase bridge: blocks of $\pm I_d$, each 120° wide. The rms value is

$$I_{2(rms)} = \sqrt{\frac{2}{3}}\,I_d$$

because the current is $I_d$ for two thirds of the period and zero for the rest.

- **Click 1 and 2:** the resistor carries $I_d$ only while the switch is open, so $P_{av} = I_d^2R_{ex}(1-D)$.
- **Click 3:** define an equivalent resistor per rotor phase with the same loss, $P_{av} = 3I_{2(rms)}^2R_{ex-eq}$.
- **Click 4:** insert $I_{2(rms)}^2 = \frac{2}{3}I_d^2$. Then $3\cdot\frac{2}{3} = 2$ and $R_{ex-eq} = \frac{1}{2}(1-D)R_{ex}$.

At $D=0$ the rotor sees half of $R_{ex}$ in each phase, at $D=1$ it sees nothing.

## 10. Speed Control by Rotor Resistance Control
The drive has two nested loops. The tachometer gives $n$, the speed error sets the current reference $I_d^*$, and the inner loop changes the switching of the chopper until $I_d$ follows the reference.

For the power balance, the air-gap power is $P_{ag} = T\omega_s$. The part $sP_{ag}$ enters the rotor circuit. If the losses of the rotor winding and of the diodes are neglected, this power arrives at the dc side as $V_dI_d$.

The dc voltage is that of a three-phase diode bridge fed with the slip voltage $sE_2$ per phase: $V_d = \frac{3\sqrt{2}}{\pi}\sqrt{3}\,sE_2 = \frac{3\sqrt{6}}{\pi}sE_2 \approx 2.34\,sE_2$. Here $E_2$ is the rotor phase voltage at standstill.

## 11. Speed Control by Rotor Resistance Control
Write the rotor power in both ways and set them equal. The slip appears on both sides and cancels:

$$T = \frac{3\sqrt6}{\pi}\,\frac{E_2}{\omega_s}\,I_d$$

$E_2$ and $\omega_s$ are fixed by the mains, so the torque is proportional to the dc current and independent of speed. This is the behaviour of a dc motor with constant field, and it explains why the inner loop controls $I_d$: controlling $I_d$ means controlling torque.

The speed follows from $V_d = I_dR$ on the dc side. For a given torque, more resistance needs more $V_d$, hence more slip.

## 12. Rotor Slip Energy Recovery
The resistor is replaced by a thyristor bridge that works as an inverter and sends the slip power back to the mains. The diode bridge rectifies the rotor voltage, the smoothing reactor carries the dc current, and the line-commutated bridge delivers the power at mains frequency.

This drive is known as the static Kramer drive. Two properties matter in practice. The converter handles only the slip power, so for a speed range from 70 to 100 percent it needs about 30 percent of the motor rating. And because the diode bridge lets power flow only out of the rotor, the drive works below synchronous speed. With converters that carry power in both directions the same idea becomes the doubly fed induction generator of wind turbines.

## 13. Rotor Slip Energy Recovery
Neglect the losses and the dc link must balance: $V_d = V_i$. The rotor side gives $V_d = \frac{3\sqrt6}{\pi}sE_2$. The inverter side gives $V_i = -\frac{3\sqrt6}{\pi}V_{ph}\cos\alpha$, which is positive for $\alpha > 90^\circ$. Together

$$s = -\frac{V_{ph}}{E_2}\cos\alpha$$

so the firing angle sets the slip, and with it the no-load speed. The torque is again proportional to $I_d$, as with the chopper.

The control has the same form as before: the speed error gives $I_d^*$, the current error gives the firing angle. In practice $\alpha$ is kept below about 150° to 160° so that the thyristors have time to turn off. A transformer usually matches the rotor voltage to the mains.

## 14. Speed Control via Line Frequency Control
The torque comes from three steps. The rotor current is $I_2' = V_{th}/\sqrt{(R_{th}+r_2'/s)^2+(X_{th}+X_2')^2}$. The power in $r_2'/s$ is the air-gap power, $P_{ag} = 3I_2'^2\,r_2'/s$. Divide it by the synchronous speed $\omega_s$ in rad/s and you get $T_e$.

This is the torque of the Thevenin equivalent circuit. $V_{th}$, $R_{th}$ and $X_{th}$ represent the stator and the magnetising branch, $r'_2$ and $X'_2$ the rotor.

Three quantities change with the frequency: $\omega_s$ directly, and the reactances $X_{th}$ and $X'_2$, which are proportional to $f$. The voltage is a free choice of the drive. The next slides simplify the formula for the region in which the motor really works, and the question of the right voltage then answers itself.

## 15. Linear Approximation of Torque
The torque is the power in $r'_2/s$ divided by the synchronous speed. The complete formula holds for starting, for the maximum torque and for generator operation.

In normal operation the slip is small. A 1500 rpm motor that runs at 1450 rpm has $s = 3.3\%$. In this region the curve is almost a straight line from the point of synchronous speed down to the rated point, and the complete formula is more than we need.

The chart shows the complete curve of a 7.5 kW motor. The horizontal axis is the slip, with standstill on the left. The green band is the region of normal operation: only one twentieth of the axis. The dashed line is the linear approximation of the next slides, and inside the band it can hardly be separated from the curve.

## 16. Linear Approximation of Torque
With $s = 0.03$ the resistance $r'_2/s$ is 33 times $r'_2$. The other terms $R_{th}$, $X_{th}$ and $X'_2$ are only a few times $r'_2$, so they can be dropped beside it.

- **Click 1:** the denominator becomes $(r'_2/s)^2$.
- **Click 2:** one factor $r'_2/s$ cancels:

$$T_e \approx \frac{3V_{th}^2}{(r'_2/s)^2}\,\frac{r'_2}{s\,\omega_s} = \frac{3V_{th}^2\,s}{r'_2\,\omega_s}$$

Physically, at small slip the rotor frequency is only 1 or 2 Hz. The rotor is then almost purely resistive and its current is in phase with the induced voltage.

## 17. Linear Approximation of Torque
At fixed voltage and frequency everything except $s$ is constant, so $T_e \approx ks$. Double the load torque and the slip doubles.

The line is useful for quick estimates: one known point, usually the rated one, fixes the slope. Do not use it for starting current, starting torque or maximum torque. At large slip the reactances dominate and the torque falls with increasing slip instead of rising.

The chart enlarges the last 10 % of slip. The error of the line is about 2 % at $s=1\%$, 8 % at 3 % and 15 % at 5 %. The line always lies above the curve, because it ignores $R_{th}$ and the reactances. The numbers belong to this motor; a larger motor has a smaller rated slip and a smaller error at its rated point.

## 18. Speed Control via Line Frequency Control
The stator voltage is nearly equal to the induced voltage, $V \approx E = 4.44\,f\,N\,\Phi\,k_w$, hence

$$\Phi \propto \frac{V}{f}$$

- **Click 1:** at constant $V$, half the frequency would need twice the flux. The core is already close to its knee at rated flux, so it saturates. The magnetising current becomes many times larger, and the motor overheats even without load.
- **Click 2:** the flux stays constant if the voltage falls together with the frequency. A 400 V, 50 Hz motor gets 200 V at 25 Hz.

The chart shows a core that has its knee at rated flux. At constant voltage and 36 Hz the flux would be $50/36 = 1.4$ times the rated value. The peak of the magnetising current is then about 10 times as large, and the current is a series of narrow peaks. The curve is a typical one ($i = 0.55\,\Phi + 0.45\,\Phi^9$ in per unit), so take the factor as an order of magnitude.

## 19. Speed Control via Line Frequency Controls
Constant V/f operation means that the inverter reduces voltage and frequency in the same proportion. The air-gap flux, and with it the torque per ampere, stays at the rated value at every speed up to the rated one. It is an open-loop method: it needs no speed sensor and no knowledge of the rotor position, which makes it the standard for pumps, fans and conveyors.

**Click 1:** the voltage is the derivative of the flux linkage. During one positive half wave the flux goes from $-\hat\Phi$ to $+\hat\Phi$. The area under the half wave is therefore $2N\hat\Phi$. The charts show this area. At half frequency and full voltage it is twice as large. Halve the voltage too and the original area returns.

**Click 2:** for a sine wave the area is $\hat E/(\pi f)$, and this gives $E = \frac{2\pi}{\sqrt2} f N k_w\hat\Phi = 4.44 f N k_w\hat\Phi$. Number of turns and winding factor are fixed, so only $E/f$ remains. The voltage drop of the stator is neglected here, so $V \approx E$.

**Click 3:** one number describes the drive, 8 V/Hz for a 400 V, 50 Hz motor.

## 20. Constant V/f Operation
**Click 1** multiplies the linear formula by $\omega_s/\omega_s$. **Click 2** collects the terms: $s\,\omega_s = \omega_{slip}$ is the slip speed in rad/s, and $V_{th}/\omega_s$ is the V/f ratio.

$$T_e \approx \frac{3}{r'_2}\left(\frac{V_{th}}{\omega_s}\right)^2\omega_{slip}$$

With constant V/f the bracket is constant, so the torque depends only on the slip speed and not on the frequency. A motor that needs 50 rpm of slip for rated torque at 50 Hz also needs 50 rpm at 20 Hz. The slip in percent is then larger, 2.5 times in this example. Compare slip speeds, not percentages.

## 21. Constant V/f Operation
Each stator frequency gives its own line. It starts on the speed axis at the synchronous speed and rises to the left. All lines have the same slope, shown by the same angle $\alpha$, because the slope is set by the flux and the rotor resistance.

At rated torque each line is $\omega_{slip}$ away from its synchronous speed, and this distance is the same for all three frequencies. In the formula $B_{rated}$ stands for the constant flux density. The speed control is now simple: choose $\omega_s$ equal to the wanted speed plus the slip speed of the load torque.

## 22. Example
**a)** The synchronous speed is $120\cdot60/4 = 1800$ rpm, so the rated slip speed is $1800-1746 = 54$ rpm. The rated torque is $T_r = \dfrac{7460}{1746\cdot 2\pi/60} = 40.8$ Nm. The 60 Hz line goes from (1800 rpm, 0) to (1746 rpm, 40.8 Nm). At 45 Hz with constant flux the line is parallel: from (1350 rpm, 0) to (1296 rpm, 40.8 Nm).

**b)** Take a load torque proportional to the square of the speed, $T_L = 40.8\,(n/1746)^2$. At 60 Hz the motor runs at the rated point, 1746 rpm. At 45 Hz set motor and load torque equal:

$$\frac{1350-n}{54} = \left(\frac{n}{1746}\right)^2$$

The solution is $n = 1319$ rpm. The slip speed is only 31 rpm, because the torque is $0.571\,T_r = 23.3$ Nm. The shaft power is 3.2 kW, which is 43 percent of the rated 7.46 kW, at 75 percent of the frequency. This is why variable speed saves so much energy with pumps and fans.

## 23. Example: Solution
Let the class try the example first, then go through these steps.

At constant flux the 45 Hz line is parallel to the 60 Hz line. The left side of the equation is the motor torque and the right side the load torque, both divided by the rated torque. The solution is $n = 1319$ rpm.

The load needs only 57 % of the rated torque at this speed, so the slip speed is 31 rpm and not 54 rpm. The shaft power falls to $23.3\cdot138.1 = 3.2$ kW, 43 % of the rated power at 75 % of the frequency.

## 24. Use a Variable Voltage-Frequency Source
The mains has a fixed voltage and frequency, so the drive needs two conversions. A rectifier makes dc from the mains, a capacitor keeps the dc voltage $V_d$ constant, and an inverter makes a new three-phase system from it. The frequency of the inverter is free, because its switches decide when the output changes sign.

The three small waveforms show the rule for the voltage. At full speed the motor gets full voltage and full frequency. At half speed both are halved, the volt-seconds of one half wave stay the same, and so does the flux.

## 25. Constant Flux Operation
All curves have the same height: at constant flux the maximum torque $T_{max}$ does not depend on the frequency. It is reached at the same slip speed on every curve. At low frequency the peak lies close to standstill, so the motor starts with high torque and modest current. A drive uses this by starting at a few hertz and ramping up.

**Click 1:** beyond rated speed the voltage would have to rise above the rated value to keep V/f constant. The inverter cannot deliver it and the insulation is not made for it. The voltage stays constant, V/f falls, and the flux becomes weaker.

## 26. Flux Weakening Range
Up to 60 Hz the peaks have the same height. Above it they fall. At constant voltage the flux is proportional to $1/f$ and the maximum torque to its square, $T_{max} \propto 1/f^2$. Check it on the chart: from 60 to 75 Hz the peak falls from about 530 to about 350 Nm, and $530\cdot(60/75)^2 = 339$ Nm.

The rated torque falls more slowly, as $1/f$. The current limit is set by the heating of the winding, and at constant voltage and constant current the power is constant: $T = P/\omega$. So there are two reasons for the falling torque, the power limit of the machine and the voltage limit of the inverter.

## 27. Constant Flux Operation
The upper chart shows the torque-speed curve and the lower one the current while the frequency rises with constant V/f. The peak keeps its height until the rated voltage is reached and then sinks.

Look at the current near synchronous speed: it is small in every curve and grows with the slip speed. A drive that never lets the slip speed exceed a set value also never sees a large current. This is the difference from starting on the mains, where the motor passes through the whole region of high slip with five to seven times the rated current.

## 28. Flux weakening
Two regions, separated by the rated frequency:

- **Below:** the voltage is proportional to the frequency, the flux is constant, the motor can deliver rated torque at any speed. The power rises linearly with speed.
- **Above:** the voltage has reached its limit and stays constant. The flux falls as $1/f$, the available torque also falls as $1/f$, and the power stays constant.

The same two regions appear in a separately excited dc motor: first armature voltage control, then field weakening. A train or an electric car uses both, high torque for starting and constant power at high speed.

## 29. Flux weakening: limits
Three regions limit the torque of an inverter driven motor.

- **Pull-out torque:** at maximum torque and without stator resistance, $r_2'/s = X_{th}+X_2'$. Insert this into the torque formula and the factor 2 in the denominator results. Both $\omega_s$ and the reactances are proportional to $f$, so $T_{max} \propto (V/f)^2$. Below rated frequency it is constant, above it falls with $1/f^2$.
- **Click 1:** rated current at constant voltage means constant power, so the torque falls with $1/f$.
- **Click 2:** the pull-out torque falls faster. Relative to the rated point, $T_{max}/f^2 = T_{rated}/f$ gives the frequency at which the two curves meet.
- **Click 3:** a motor with 2.5 times pull-out torque has a constant power range up to 125 Hz. Above it, more current gives no more torque.

In practice one keeps a margin of about 30 % from the pull-out torque, so the usable range ends earlier. Motors for a wide speed range are built with a small leakage reactance.

## 30. Constant V/f Operation
The flux is really proportional to $E_1/f$, and $E_1$ is the terminal voltage minus the drop on the stator resistance and leakage reactance:

$$\underline{E}_1 = \underline{V}_1 - \underline{I}_1(R_1 + jX_1)$$

- **High load:** a larger current means a larger drop.
- **Low speed:** the reactance shrinks with the frequency and its drop keeps its share of the voltage. The resistive drop $I_1R_1$ does not shrink. With 400 V and a drop of 12 V it is a 3 percent error at 50 Hz, but at 2.5 Hz the voltage is only 20 V and the same drop takes 60 percent.

The flux collapses at low speed and the torque with the square of the flux. The cure is to add voltage at low frequency.

The chart is solved from the equivalent circuit of a 7.5 kW motor at rated slip speed. With constant V/f the flux is 96 % of the no-load value at 50 Hz, 75 % at 5 Hz and 59 % at 2.5 Hz. The torque at the same slip speed goes with the square: at 2.5 Hz only 38 % of the 50 Hz value remains. Without load the current is small and the flux hardly falls. The dashed line is the goal of the voltage boost.

## 31. Constant V/f Operation with Voltage Boost
The dashed line is the simple rule V/f = constant. The solid line is the voltage that really keeps the flux constant at rated torque. The distance between them is the voltage boost, and it covers the drop $I_1R_1$. The dash-dotted line belongs to zero torque, where the motor needs less voltage.

The right boost therefore depends on the load. If the boost is fixed at the value for rated torque, an unloaded motor receives too much voltage at low speed, its core saturates and it gets hot. Better drives measure the current and adapt the boost.

## 32. V/f control, live
The blue curve belongs to the present frequency, the grey ones to 10, 20, 30 Hz and so on. The red dot is the operating point.

- Move the frequency slider with *Constant V/f*. The curve slides sideways and the slip frequency for the same load stays nearly constant.
- Set 5 Hz and 0.8 pu constant torque. The maximum torque of this motor is then only about 0.8 pu and it hardly starts. Switch to *V/f + boost*: the maximum rises to about 1.9 pu.
- Go above 50 Hz. The flux bar shrinks and the maximum torque falls with $1/f^2$.
- Choose *Constant V* and a low frequency. The flux exceeds the rated value by far. The model has no saturation; a real core would, and the current would be destructive.

## 33. 3-Phase Voltage Source Inverter (VSI)
Three half bridges stand between the rails $P$ and $N$. Each switch has an antiparallel diode, because the motor current lags the voltage and must be able to flow against the switch direction. The capacitor or battery makes $V_d$ stiff, so the inverter forces voltages on the motor and the currents follow.

It is called a two-level inverter because each output terminal knows only two potentials, $P$ or $N$. The switches are numbered in the order in which they turn on: S1 to S6, each 60° after the previous one. This is why S4 stands below S1, S6 below S3 and S2 below S5.

## 34. 3-Phase Voltage Source Inverter (VSI)
The two switches of one leg connect the same output to $P$ and to $N$. If both are closed, the dc link is short-circuited. The capacitor drives a very large current through the leg and the devices fail within microseconds. This fault is called shoot-through.

A real device needs time to turn off, so the controller waits a short dead time, typically one to a few microseconds, between turning one switch off and the other on. During the dead time the motor current flows through one of the diodes. Opening both switches is allowed: the leg then follows the direction of the current.

## 35. Dead Time
**Left:** the turn-on of each switch is delayed by $t_d$, the turn-off is not. With $i_A > 0$ the current flows through the lower diode during both dead times. The leg stays at 0 and the pulse is too short by $t_d$. With $i_A < 0$ the current flows through the upper diode and the pulse is too long by $t_d$.

**Click 1:** the error is one strip of the width $t_d$ and the height $V_d$ in every switching period. Its average is $\Delta V = t_d f_s V_d = 2\,\mu\text{s}\cdot10\,\text{kHz}\cdot540\,\text{V} = 10.8$ V. The sign depends only on the direction of the current, so over one output period the error is a square wave in phase opposition to the current.

**Right:** at 50 Hz the phase voltage has a peak of 327 V and nobody notices 11 V. At 5 Hz the peak is 33 V and a third of it is missing. The jumps at the zero crossings of the current produce 5th and 7th harmonics and a rough rotation at low speed. Drives measure the direction of the current and add $\pm\Delta V$ to the reference.

The voltage drops of the devices and the finite switching times are neglected. The current is assumed to be sinusoidal with a lag of 35°.

## 36. Square wave
Each leg is a square wave with 50 percent duty, and the three legs are shifted by 120°. S1 conducts from 30° to 210°, S4 for the rest. The line voltage $v_{AB} = v_{AN}-v_{BN}$ is then $+V_{dc}$ for 120°, zero for 60° and $-V_{dc}$ for 120°.

The small table names the conducting device of each leg. From 30° to 60° switch S1 is closed but $i_A$ is still negative, so the diode D1 carries it. From 60° on $i_A$ is positive and S1 itself conducts. Continue the table yourself: from 120° to 150° S1, S6 and S2 conduct; at 150° S3 closes while $i_B$ is still negative, so D3 takes over from S6.

The fundamental of the line voltage is $\frac{\sqrt6}{\pi}V_{dc} = 0.78\,V_{dc}$ rms, and this amplitude cannot be adjusted by the inverter.

## 37. Six-step operation, live
Follow the dots, they show the three phase currents. Red marks a leg whose switch conducts, green a leg whose diode conducts.

- With load angle 0 no diode ever conducts. With a larger angle each diode conducts at the beginning of its half period, for as long as the current needs to change its sign.
- Each phase voltage has six steps of $\pm\frac{1}{3}V_{dc}$ and $\pm\frac{2}{3}V_{dc}$. The current looks much more sinusoidal than the voltage, because the inductance suppresses high harmonics.
- At any moment three devices conduct, one in each leg.

## 38. PWM with Two-Level VSI
A sinusoidal reference is compared with a fast triangular carrier. When the reference is above the carrier the output is high, otherwise low. The comparison turns the height of the sine into the width of the pulses: wide near the peak, narrow near the zero crossing.

The motor inductance averages the pulses, so the current follows the slow sine and carries only a small ripple. Two quantities can now be set independently, which a square wave does not allow: the amplitude of the reference sets the voltage and its frequency sets the speed. Both together give V/f control with a constant dc link.

## 39. PWM with Two-Level VSI
One carrier $v_{cr}$ serves three references $v_{mA}$, $v_{mB}$, $v_{mC}$, shifted by 120°. Whenever a reference is above the carrier, the upper switch of that leg is on. Follow the dashed lines: each crossing in the top diagram gives an edge in $v_{AN}$ or $v_{BN}$.

The line voltage $v_{AB} = v_{AN}-v_{BN}$ has pulses of $+V_d$, 0 and $-V_d$. In one half period only positive or zero pulses appear. The green curve is its fundamental $v_{AB1}$. Here $m_f = 9$, an odd multiple of three. Then all three legs have the same carrier component, and it cancels in the line voltage.

## 40. PWM with Two-Level VSI
Two numbers describe sinusoidal PWM. Both can be read from the picture.

- $m_a$ compares the amplitudes of reference (blue) and carrier (grey) and sets the output voltage. In the picture it is 0.75.
- $m_f$ compares their frequencies and sets the position of the harmonics. Count the carrier periods in one period of the reference: 9. The harmonics appear around $m_f$, $2m_f$, $3m_f$ and so on.

A high $m_f$ moves the harmonics to high frequency, where the motor inductance filters them well, and it increases the switching losses in the same proportion. Example: 5 kHz switching and 50 Hz output give $m_f = 100$. For small values, below about 21, $m_f$ should be an odd multiple of 3 and the carrier synchronised with the reference.

## 41. PWM with Two-Level VSI
For $m_a \le 1$ the output is linear.

- **Click 1:** the reference $v_m$ hardly changes during one switching period, so it is drawn as a constant. The carrier is a straight line between $-\hat V_{cr}$ and $+\hat V_{cr}$. The fraction of the time in which it lies below the reference is $d$. Check: $v_m = \hat V_{cr}$ gives $d=1$, $v_m = 0$ gives $d = \frac12$. In the figure $v_m = 0.5\,\hat V_{cr}$ and $d = 0.75$.
- **Click 2:** the average of the pulses is $dV_d$. Insert $v_m = \hat V_m\sin\omega t$ and $m_a = \hat V_m/\hat V_{cr}$. The constant part $V_d/2$ is the same in all legs and cancels in the line voltage.
- **Click 3:** the phase amplitude is $m_aV_d/2$. Multiply by $\sqrt3$ for the line voltage and divide by $\sqrt2$ for the rms value. This gives the factor $\frac{\sqrt3}{2\sqrt2} = 0.612$.
- **Click 4:** a 400 V mains and a diode bridge give $V_d \approx 540$ V. The inverter then reaches only $0.612\cdot540 = 330$ V rms with $m_a = 1$. A 400 V motor does not get its full voltage. Overmodulation, third harmonic injection or space vector PWM close a part of this gap.

## 42. Typical Voltage-Current Waveforms
The settings are $m_a = 0.8$ and $m_f = 15$. The fundamental of the line voltage is $0.612\cdot0.8 = 0.49\,V_d$.

The voltage has a total harmonic distortion of 92 percent and the current only 7.7 percent. The motor acts as a low-pass filter: the reactance grows with the order $n$, so the current harmonic is $I_n \approx V_n/(n\omega L)$.

The spectrum shows groups around multiples of $m_f$. Around $m_f$ the lines are at $m_f\pm2$, that is 13 and 17. Around $2m_f$ they are at $\pm1$, that is 29 and 31, and they are the largest. No line stands at 15 itself, because the carrier is equal in all three legs. There are no low orders such as 5 and 7, and this is the main advantage over the square wave.

## 43. Overmodulation (m>1)
The reference is now twice as high as the carrier. In the middle of each half period it lies above all carrier peaks, there are no crossings, and the pulses merge into one wide block.

The fundamental grows to $0.744\,V_d$, compared with $0.612\,V_d$ at $m_a = 1$. It does not double, although the reference does. In exchange low order harmonics appear: orders 11 and 13 are now strong and the 5th is present. Low order harmonics are the hard ones, since the motor inductance filters them poorly and they produce torque pulsations.

## 44. Overmodulation (m>1)
The curve has three parts. Up to $m_a = 1$ it is the straight line $0.612\,m_a$. Then it bends, because more and more pulses are lost. At $m_a = 3.24$ (for $m_f = 15$) the last pulse disappears and the output is the square wave with $\frac{\sqrt6}{\pi}V_d = 0.78\,V_d$.

No modulation can give more than this value. From $m_a = 1$ to the square wave the gain is 27 percent. Drives use the bent region near and above rated speed, when voltage is more valuable than clean current.

## 45. PWM and its spectrum, live
The page starts with the line voltage of the three-phase inverter. Its spectrum shows amplitudes, not rms values, so divide by $\sqrt2$ to compare with the slides: $0.8\cdot0.866 = 0.69$ as amplitude is $0.49$ rms.

- Change $m_f$: the groups of harmonics move, their height does not.
- Change $m_a$ below 1: the blue line grows in proportion.
- Go above 1: the blue line grows slowly and low orders appear.
- Switch to *One leg*: a strong line stands exactly at $m_f$. It disappears in the line voltage, because it is the same in all legs.

## 46. VSI Controller
This is a complete V/f drive without a speed sensor. The reference passes a ramp first, so that the frequency never rises faster than the motor can follow.

- **Voltage boost** computes $V_s$ from the frequency and adds the resistive drop for the measured current $I_o$.
- **Slip compensation** estimates the slip speed from the current and adds it to the reference. The rotor then runs at the wanted speed, not a few percent below it.
- **Current limiter** reduces the frequency when the current is too high during acceleration. The slip falls and the current with it.
- **$V_d$ limiter** acts during braking. The motor returns energy, the capacitor voltage rises because the diode rectifier cannot return it to the mains, and the limiter slows the deceleration down.

## 47. Drive Topologies
This is the most common drive. A diode bridge feeds the dc link, the capacitor holds $V_d$ almost constant, and the PWM inverter controls both voltage and frequency.

- Good: simple, cheap rectifier, displacement power factor close to one, fast voltage control, small low order harmonics in the motor.
- Bad: the input current consists of short peaks with strong 5th and 7th harmonics. The diodes block reverse power flow, so braking needs a resistor with a chopper on the dc link or an active rectifier.

## 48. Drive Topologies
Here the inverter makes a plain square wave and can only set the frequency. The voltage is controlled by the thyristor rectifier, which changes $V_d$ through its firing angle. Two stages share the work that PWM does in one.

The inverter devices switch only once per period, so slow devices are sufficient. The price is a strong content of 5th and 7th harmonics in the motor voltage and a power factor that falls with the firing angle at low speed. The large L-C filter makes the voltage response slow. This circuit was used before fast transistors were available.

## 49. Drive Topologies
The large inductor in the dc link makes the current $i_d$ stiff, and the inverter only distributes it to the phases. The motor receives blocks of current and the voltage follows from the motor.

- A short circuit at the output is harmless, since the inductor limits the rise of the current.
- Regeneration is possible without extra devices. The current keeps its direction, the dc voltage changes its sign, and the thyristor rectifier sends the power to the mains.
- The inductor is large and heavy, the response is slow, and the drive cannot run without load current.

Compare the symbols: the voltage source inverter has a switch with an antiparallel diode, this one a thyristor with a series diode and a capacitor for turning it off.

## 50. Drive Topologies
In each half of the bridge one thyristor conducts for 120°, so the phase current is a block of 120° with 60° gaps.

A thyristor cannot be turned off by its gate. The capacitors between the phases do it: when the next thyristor is fired, the charged capacitor puts a reverse voltage across the old one, and its current stops. The series diodes keep the capacitors from discharging through the motor. The circuit is called the autosequentially commutated inverter.

The phase voltage $v_a$ is nearly sinusoidal, because it is induced by the rotating flux. The arrows are voltage spikes: at each edge of $i_a$ the leakage inductance answers the fast current change with $L\,di/dt$. The spikes point down when the current falls and up when it rises, and the devices must withstand them.

## 51. Drive Topologies: Comparison
The three drives of the last slides feed the same motor. The fundamental of the voltage (green) and of the current is the same in all three. The purple part of the dc link is the storage element: a capacitor keeps $V_d$ constant, a large inductor keeps $I_d$ constant.

**What the motor gets.**

- **PWM-VSI:** voltage pulses of full height. The current is nearly a sine wave with a small ripple.
- **Square wave VSI:** voltage blocks. The 5th and 7th harmonics deform the current.
- **Current source inverter:** current blocks, 120° long. The voltage is nearly a sine wave with a step at every commutation, $L\,di/dt$ of the leakage inductance.

**Where the amplitude is controlled.** Move the frequency to 20 Hz. With $V/f$ constant the voltage must fall. The PWM inverter makes the pulses narrower, within one switching period, and $V_d$ stays at 540 V. In the other two drives the thyristor bridge lowers $V_d$, so the response is as slow as the dc link.

**Line current.** The diode bridge has a displacement factor of about 1, but short current pulses. The thyristor bridge has about $\cos\alpha$: at low speed $\alpha$ is near 90° and the drive takes mostly reactive power.

**Braking.** Power returns when $V_dI_d$ changes its sign. In the current source inverter the current keeps its direction and $V_d$ reverses. The thyristor bridge can do this with $\alpha>90°$. In a voltage source inverter $V_d$ keeps its sign and the current would have to reverse. One diode or thyristor bridge cannot carry it. The PWM drive needs a brake resistor, the square wave drive a second bridge.

**Short circuit at the output.** The capacitor of a voltage source inverter gives a very high current, and the switches must turn off within microseconds. In the current source inverter the inductor limits the rise of the current.

## 52. Challenges of Variable Frequency Drives
The inverter gives full control of speed and torque, but the motor was once designed for a clean 50 Hz sine wave. The rest of the lecture lists what changes: mechanical dynamics, cooling at low speed, additional losses, stress on the insulation, bearing currents, torque pulsations and noise. For each effect ask two questions: which property of the inverter output causes it, and where is the best place to cure it, in the inverter, in the cable or in the motor.

The figure is a map for the following slides. It shows where each problem appears. The cause is almost always on the left side: the fast voltage steps of the inverter. The effect appears further to the right.

## 53. High Dynamic Performance
Acceleration follows from $T_e - T_L = J\,\dfrac{d\omega}{dt}$. For fast speed changes the rotor should have a small moment of inertia. For a cylinder $J \propto D^4L$, so a long and thin rotor has less inertia than a short and thick one with the same volume and about the same torque. Servo motors therefore look slender.

The warning concerns the shaft. A long and thin rotor bends more easily, and its first critical speed is lower. If the speed or a torque pulsation coincides with a natural frequency, the vibration grows and may destroy bearings or shaft. The converter can cause this too, because its torque ripple sweeps over a wide frequency range when the speed changes.

## 54. Thermal Challenges
The fan of a standard motor sits on its own shaft, as the white blades in the picture. The air flow is proportional to the speed. At half speed the flow is about half, while a motor at rated torque still carries rated current and produces the same copper loss.

The motor therefore overheats at low speed with full torque. A fan or pump load is safe, because its torque and current fall faster than the cooling. For a constant torque load the permissible continuous torque must be reduced at low speed, or the motor needs separate cooling.

## 55. Variable Speed vs. Cooling
A separate fan with its own small motor runs at constant speed, independent of the main motor. The cooling is then the same at standstill and at full speed, and the motor can deliver rated torque continuously at any speed. The price is an additional motor, more noise at low speed and more space. This arrangement is usual for cranes, extruders, winders and machine tools.

## 56. Variable Speed vs. Cooling: Permissible Torque
In steady state the heat that is removed equals the losses. With the winding at its permitted temperature, the removable heat is $c(n)$ times the rated losses.

**Click 1:** the losses are the sum of $p_0(n)$, iron and friction losses, and the copper loss, which is proportional to $T^2$ at constant flux. Solve the balance for $T$.

**Click 2:** the chart uses typical values: 35 % of the rated losses are iron and friction losses and fall with $n^{1.5}$, and the cooling is $c = 0.2 + 0.8\,n^{0.8}$, so 20 % of it remains at standstill. The motor may then carry 55 % torque at standstill, 70 % at 5 Hz and 91 % at 25 Hz. The curve of a real motor is given by its manufacturer, and many are lower at standstill.

**Click 3:** the torque of a pump falls with $n^2$ and stays below the limit everywhere. An external fan makes the full torque available down to standstill. Above rated frequency the field is weakened and the torque falls for another reason.

## 57. Variable Speed vs. Cooling
A PTC thermistor is a resistor with a positive temperature coefficient. Its resistance is low up to a certain temperature, for example 155 °C for insulation class F, and rises steeply above it. The controller detects the jump and stops the drive.

One sensor sits in the end winding of each phase, because the end winding is usually the hottest accessible place. The three are connected in series, so one hot phase is enough to trip. A normal overload relay is not sufficient with an inverter. It measures only the current and cannot know that the cooling is weak at low speed.

## 58. Variable Speed vs. Cooling
The fan of a standard motor sits on the shaft, so at low speed it moves little air, while the copper loss at full torque stays the same. The motor in the photo has a separate fan with its own supply, which cools at every speed.

The PTC thermistors protect the winding if it still becomes too hot. They are pushed between the coils of the end winding, one in each phase, and tied and impregnated together with the winding. Good thermal contact is important, since the sensor must follow the copper temperature quickly. For this reason they are ordered with the motor. Fitting them later is difficult and gives a poor contact.

## 59. Additional Losses
**Click 1:** every harmonic current $I_k$ heats the windings, and the losses add up: $P = 3\sum (R_s+R'_r)I_k^2$. For harmonics the slip is close to one, so rotor and stator currents are almost equal and the magnetising branch can be ignored. In reality the resistances are larger for high $k$. The skin effect pushes the current to the top of the rotor bars, so the simple formula with constant $R$ is a lower estimate.

**Click 2:** harmonic fluxes cause additional hysteresis and eddy current losses in the core. Eddy current loss grows with the square of the frequency, so even small high frequency fluxes count. All these losses appear without any useful torque.

The circuit holds for one harmonic of order $k$. The harmonic field turns so fast that the rotor seems to stand still, so the slip is close to one and only the leakage reactances limit the current. The chart shows the result for a leakage reactance of 0.2 per unit. The square wave has a 5th harmonic of 20 %. PWM moves the harmonics to orders around $m_f$ and $2m_f$. With $m_f = 21$ the total distortion of the current is 12 % against 23 %, and with $m_f = 99$ it is 2.5 %.

## 60. Additional Losses: Skin Effect in the Rotor
**The current:** the voltage harmonics of a square wave fall with $1/k$ and the reactance rises with $k$, so the current falls with $1/k^2$. With 0.2 per unit leakage reactance the 5th is 20 %, the 7th 10 % and the 11th 4 % of the rated current.

**Click 1:** the 5th field turns backward and the 7th forward. Seen from the rotor both have about six times the stator frequency, 300 Hz. The penetration depth is then 5.8 mm in cast aluminium at working temperature ($\sigma = 25$ MS/m). At the slip frequency of 1.5 Hz it is 82 mm, much more than the bar height.

**Click 2:** the current moves to the top of the bar. For a rectangular bar of 20 mm height the resistance at 300 Hz is 3.5 times the dc value. The factor $K_{r,k}$ corrects the formula of the previous slide.

**Click 3:** the squares of the harmonic currents add up to 5.4 % of the rated value. This would be the extra copper loss with constant resistances. With $R_s = R_r'$ and the skin effect it is 12 %. At a switching frequency of 5 kHz the factor is about 14, but the currents are then small.

The rectangular bar in a deep slot is the classical model. A real bar is tapered and its corners are round, so take the numbers as an estimate.

## 61. Derating of a general purpose motor
Harmonic losses heat the motor, so a motor made for sine supply cannot deliver its full torque from an inverter. The harmonic voltage factor HVF puts one number on the quality of the voltage. The harmonics are expressed relative to the rated voltage. High orders count less, because the leakage reactance grows with the order and limits their current. The standards give a derating curve against HVF: no reduction for a small value, then a falling permissible torque.

The chart shows the terms $V_n/n$ of a six-step inverter, relative to the fundamental. With $V_n=V_1/n$ each term is $1/n^2$, so the 5th gives 0.04 and the 7th 0.02, and the sum is HVF ≈ 0.046. The 5th alone makes most of it.

Read the derating from the linked WEG article or from the standard, and check the weighting there as well: IEC 60034-1 divides the square of each harmonic voltage by its order $n$. The sum starts at 5, because even orders and multiples of three are absent in a balanced three-wire supply.

## 62. Challenges: Life-time
**Click 1:** an IGBT switches several hundred volts in a fraction of a microsecond, for example 540 V in 0.2 µs, which is 2700 V/µs.

**Click 2:** a fast edge does not divide evenly among the turns of a coil. The first turns take most of it, and partial discharges can start in small air pockets and slowly destroy the enamel.

**Click 3:** high frequency components also cause eddy currents in the core.

**Click 4:** the cable is a transmission line. The motor impedance is much higher than that of the cable, so the wave is reflected and the motor terminals see up to $2V_d$. Full doubling occurs when the travel time along the cable exceeds half of the rise time. With 150 m/µs and 0.2 µs the critical length is about 15 m.

The figure explains click 2. During a very fast edge no current can build up in the inductances, and only the purple capacitances count. The capacitance to the core $C_g$ takes current away at every coil, so the series capacitances $C_s$ of the first coils carry most of it and receive most of the voltage:

$$v(x) = V\,\frac{\sinh\left[\alpha(1-x)\right]}{\sinh\alpha},\qquad \alpha = \sqrt{C_{g,total}/C_{s,total}}$$

With $\alpha = 4$ the first of five coils takes 55 % of the voltage. With a slow edge it takes 20 %. The end of the winding is assumed to be at the potential of the core. The value of $\alpha$ depends on the winding; 4 is chosen for the example.

## 63. Reflected Wave on the Motor Cable
A cable is a chain of small inductances and capacitances. An edge runs along it with the speed $v = 1/\sqrt{LC}$, about 150 m/µs. Between voltage and current of the wave there is a fixed ratio, the surge impedance $Z_0$, about 50 to 100 Ω.

At its terminals the motor has a much higher impedance for this fast event, about 1000 Ω for a motor of some tens of kilowatts and more for small ones. The current of the wave cannot enter, so a wave with the height $\Gamma V$ is sent back. With an open end $\Gamma = 1$, with a matched end $\Gamma = 0$.

**Click 1:** incident and reflected wave add up at the motor. With $\Gamma = 920/1080 = 0.85$ the terminals see $1.85\cdot540 = 1000$ V. In the simulation the losses of the 50 m cable reduce this to 928 V. The wave returns to the inverter, is reflected there with $\Gamma = -1$, and arrives as a negative step. The ringing has the period $4l/v$, 1.3 µs or 0.75 MHz for 50 m.

**Click 2:** the negative step needs the time $2l/v$ after the first arrival. If this is shorter than the rise time $t_r$, the edge has not reached its full height before it is pulled down. The limit $2l/v = t_r$ gives the critical length. With 5 m the peak is only 670 V.

The model assumes an ideal inverter with a linear edge of 0.2 µs, a resistive motor impedance and a small cable loss. A second pulse that arrives before the ringing has died out can drive the voltage even above $2V_d$. With SiC devices $t_r$ may be 20 ns, and the critical length is then 1.5 m.

## 64. High dv/dt filters
A dv/dt filter is a three-phase inductor, often with small capacitors and damping resistors, placed at the inverter output. It slows the voltage edges, so the reflection at the motor becomes harmless. The pulses themselves remain.

A sine wave filter goes further. Its L-C cut-off frequency lies between the output frequency and the switching frequency, so it removes the pulses and the motor gets almost a sine wave. It is larger and more expensive, it has a voltage drop, and it reduces the dynamics of the drive. It pays off with very long cables, old motors or where noise is critical.

## 65. High dv/dt filters: waveforms
All three rows show the line voltage at the motor for 540 V and about 8 kHz switching frequency.

- **No filter:** the edge takes 0.2 µs, 2700 V/µs.
- **dv/dt filter:** the pulses remain, and the edge needs a few microseconds. Here the resonance of the filter is at 100 kHz with a damping of 0.6. The slope falls to 170 V/µs, and the cable reflection disappears because the rise time is longer than the travel time.
- **Click 1, sine wave filter:** the resonance at 1.1 kHz lies between the output frequency of 50 Hz and the switching frequency. The attenuation at 8 kHz is about $(8/1.1)^2 = 50$, and only the fundamental passes.

The resonance must also stay away from the low harmonics of the inverter, and the current controller has to be slower than the filter. The curves are simulated with a second order model of each filter.

## 66. Challenges: Life-time
The sum of the three output voltages of a two-level inverter is never zero. The star point of the motor therefore jumps with every switching action. This common mode voltage reaches the rotor through the parasitic capacitances of the machine and lifts the shaft potential.

The bearing carries the rotor on a thin oil film that insulates. When the shaft voltage exceeds the strength of the film, it breaks down and the current passes through the bearing as a small spark. After many discharges the ring shows a regular pattern of grooves, called fluting, as on the raceway in the picture. The bearing becomes noisy and fails long before its normal life.

## 67. Challenges: Life-time
The regular transverse grooves are fluting. Each discharge melts a tiny crater. The rolling elements then vibrate on the uneven surface, the discharges concentrate at the same places, and the craters grow into a washboard pattern.

Mechanical wear looks different: it gives scratches or flakes, not regular lines across the raceway. A maintenance engineer who sees this pattern should look for the electrical cause. A new bearing alone would fail in the same way.

## 68. Challenges: Life-time
Under magnification single craters are visible. In each one the metal was melted by a spark and solidified again. The particles that are thrown out contaminate the grease, which also loses its lubricating ability through the discharges.

The energy of one discharge is small, $\frac{1}{2}CV^2$ with the capacitance between rotor and frame, but it is concentrated on a very small spot and repeats many times per second.

## 69. Common-Mode Voltage
This voltage drives the bearing currents. Write each leg voltage as phase voltage plus the voltage of the star point: $v_{AN} = v_{an}+v_{cm}$ and so on. The motor is balanced and has no neutral wire, so the three phase voltages add up to zero. The sum of the three equations gives $v_{cm}$.

**Click 1:** the three sine waves of the mains add up to zero at every instant. The legs of an inverter know only the two values 0 and $V_d$, and three such values cannot give a constant average with PWM.

**Click 2:** only the number of legs at the upper rail counts. **Click 3:** every switching action changes this number by one, so $v_{cm}$ jumps by $V_d/3$, six times in each carrier period.

The voltage is measured from the negative rail $N$. Against the middle of the dc link the levels are $\pm V_d/2$ and $\pm V_d/6$. The figure uses a carrier of only 9 times the output frequency, so that single pulses can be seen.

## 70. Challenges: Life-time
Follow the coloured paths from the stator winding. All of them start with a capacitive current, driven by the fast common mode voltage.

- **Red:** the current couples from the winding to the rotor and returns through the motor bearings to the frame.
- **Green:** it goes through the shaft and the coupling to the load and returns through the bearings of the load. The driven machine can suffer although it has no inverter.
- **Yellow:** it flows from the winding to the frame. If the ground connection of the motor is poor at high frequency, a part of it finds a way through shaft and load.

The capacitances are only some picofarads to nanofarads, but $i = C\,dv/dt$ is large with several kV/µs.

## 71. Bearing Current: Model
The purple capacitances are not on any drawing of the motor. $C_{wr}$ lies between the stator winding and the rotor, $C_{rf}$ between rotor and frame across the air gap, $C_b$ is the oil film of one bearing, and $C_{wf}$ lies between winding and frame. There are two bearings; the figure draws one of them, and $2C_b$ stands in the formula.

**Divider:** the rotor is not connected to anything as long as the oil film insulates. Its voltage follows from the capacitances in series.

**Click 1:** measured from the middle of the dc link, $v_{cm}$ reaches $\pm V_d/2 = \pm270$ V. With 60 pF, 1000 pF and twice 100 pF the ratio is $60/1260 = 4.8\,\%$. It is called the bearing voltage ratio, and it is usually between 2 and 10 %.

**Click 2:** the film of a warm bearing withstands roughly 5 to 30 V. When the limit is reached, the capacitances discharge through one point of the raceway. The energy is $\frac12\cdot1260\,\text{pF}\cdot(10\,\text{V})^2 = 0.06$ µJ, but this happens thousands of times per second. In the simulation the limit is 10 V, and after each spark the shaft starts again from 0 V.

The current through $C_{wf}$ is much larger and flows to the frame at every edge ($180\,\text{V}/0.2\,\mu\text{s} = 900$ V/µs). It does not pass through the bearing directly, but in large motors its magnetic field induces a second kind of bearing current that circulates through shaft and frame.

The capacitances are typical orders of magnitude for a motor of about 10 kW. The breakdown voltage changes with speed, temperature and load.

## 72. Bearing/Shaft Currents
The remedy on this slide is to give the high frequency current an easy way home, so that it does not use the bearing.

In a symmetrical cable the three phases surround the axis, and the protective conductor is either the shield itself or divided into three equal parts between the phases. The magnetic fields then cancel and no voltage is induced in the ground conductor. A cable with a single PE wire on one side is not symmetrical. The shield must be connected all around at both ends.

A bonding strap is a short, wide, flat conductor between motor frame and load frame. At high frequency the inductance matters and not the cross-section, so a flat strap is better than a long round wire.

## 73. Bearing/Shaft Currents
A common mode choke is a ring core through which all three phase conductors pass together. The three phase currents add up to zero, so their fields cancel in the core and the choke does not affect the motor current.

The common mode current flows in the same direction in all three conductors and returns outside the core. For this current the core is a large inductance. It limits the peaks and slows the edges. The choke reduces the current that flows to ground; it does not remove the voltage that causes the discharge through the oil film, so it is often combined with other measures.

## 74. Bearing/Shaft Currents
Ceramic is an insulator, so the current cannot pass through the bearing. In practice hybrid bearings with steel rings and balls of silicon nitride are common. A cheaper alternative is a steel bearing with a ceramic coating on the outer ring.

Insulating one bearing interrupts the current that circulates through shaft and frame. The shaft voltage remains, however, and it may discharge through the other bearing or through the driven machine. A brush or ring that grounds the shaft is then added.

## 75. Harmonics Effects
Both inverters deliver the same fundamental with the same carrier frequency. The two-level inverter switches the line voltage in steps of $V_d$, the three-level inverter in steps of $V_d/2$. The staircase stays closer to the sine wave.

The spectrum confirms it: the lines around $m_f$ and $2m_f$ are less than half as high, and the distortion falls from 80 to 39 percent. The current ripple, the additional losses and the torque ripple fall accordingly. The smaller steps also halve the voltage jump at the motor terminals. The price is more switches and a dc link with a middle point that must be kept balanced.

## 76. Inverter Harmonics
Every harmonic current produces its own rotating field. Orders $6k+1$ (7, 13, ...) turn forward, orders $6k-1$ (5, 11, ...) turn backward. The 7th field turns at $+7\omega_1$ and the 5th at $-5\omega_1$, and each gives its own torque-speed curve with its own synchronous speed.

At the operating point near $\omega_1$ the slip of the 7th is $(7-1)/7 = 0.86$ and that of the 5th is $(5+1)/5 = 1.2$. At such large slip the torques $T_5$ and $T_7$ are very small, so the average torque of the motor is almost unchanged. The harmonic currents $I_{\omega5}$ and $I_{\omega7}$ however stay nearly constant at every speed. They heat the winding even without load.

## 77. Inverter Harmonics
The two questions come first, the picture with the answers with the second click.

**Harmonics:** prefer wye. Overmodulation creates a third harmonic in each leg voltage. It is equal in all three phases. In a wye winding without neutral connection it has no path, because three equal currents cannot leave the star point. In a delta winding with a balanced three-wire inverter the leg components also cancel in the line voltage, but any remaining third harmonic, for example from saturation, drives a circulating current inside the delta.

**Click 1, higher speed:** prefer delta. The winding phase receives the full line voltage and not $1/\sqrt3$ of it.

**Click 2.** The right diagram shows a motor with windings for 230 V at 50 Hz, fed from a 400 V inverter. In wye the voltage of a winding stops at 230 V, and above 50 Hz the flux falls. In delta it can rise to 400 V, so the flux stays constant up to $\sqrt3\cdot50 = 87$ Hz. The motor then delivers $\sqrt3$ times the power, provided that the inverter supplies $\sqrt3$ times the current and the mechanics allow the speed.

## 78. Motor Harmonics
Two fields that rotate together produce a constant torque. This holds for the pairs $\phi_{ag1}$ with $B_{r1}$ (blue) and $\phi_{ag7}$ with $B_{r7}$ (red): marked as non-pulsating.

Two fields with different speeds produce a torque that alternates with their relative speed. The fundamental flux turns at $\omega_s$, the rotor field of the 7th at $7\omega_s$: the difference is $6\omega_s$. For the 5th, which turns backward, it is $5+1 = 6$ as well. Both harmonics therefore cause a pulsation at **six times** the fundamental frequency, with zero average.

At 50 Hz this is 300 Hz and the inertia smooths it. At 1 Hz it is 6 Hz and the speed visibly oscillates. This is why a square wave inverter runs roughly at low speed.

## 79. Torque Pulsations: derivation
The induced voltage is a sine wave, because the flux is sinusoidal. Multiply it by the current of each harmonic and add the three phases.

- **Click 1:** the product of two cosines gives a sum and a difference frequency. In the sum of the three phases one of them cancels. For the 5th, which has the opposite phase sequence, the sum remains: $5+1 = 6$. For the 7th the difference remains: $7-1 = 6$.
- **Click 2:** both have the same frequency, so their phases decide. For a square wave voltage behind an inductance they are opposed and subtract. For other waveforms the two parts may add.
- **Click 3:** $I_5 = 1/(25\cdot0.2) = 20\,\%$ and $I_7 = 1/(49\cdot0.2) = 10.2\,\%$. The difference is 9.8 % of the rated torque. The simulated torque in the figure moves between 90 and 110 %. The fundamental current is assumed to be in phase with the induced voltage.
- **Click 4:** integrate $J\,d\omega/dt = T_6\cos6\omega_1t$. Example: 4.6 Nm and $J = 0.04$ kg m². At 50 Hz the ripple is 0.06 rad/s and nobody notices it. At 1 Hz it is 3 rad/s, as large as the speed itself (3.1 rad/s for 4 poles). The motor moves in steps.

## 80. Crawling Speed
The winding sits in slots, so the air-gap field is not a pure sine in space. Space harmonics result. A harmonic of order 7 has 7 times as many poles and turns forward with $n_s/7$. The 5th turns backward with $n_s/5$.

Each adds a small induction motor curve to the main one. Below $n_s/7$ the 7th helps, above it acts as a brake, so the total torque has a dip just above $n_s/7$. If the dip is below the load torque, the motor accelerates only to the first crossing and stays there: it crawls at about one seventh of its speed with a high current.

Remedies are chorded coils, more slots per pole and phase, and skewed rotor bars. Do not mix this up with the previous slide: there the harmonics are in time and come from the inverter, here they are in space and come from the winding.

## 81. Cogging Torque
The rotor prefers positions in which its teeth face the stator teeth, because the reluctance is lowest there. The magnetic pull towards these positions is the cogging torque. If the slot numbers of stator and rotor are equal or in a simple ratio, all teeth lock at the same time and the motor may not start.

A skewed rotor bar changes its angular position along the length, usually by about one stator slot pitch. Some part of the bar is always under a tooth and another part under a slot, so the pull averages out. Skewing also reduces the space harmonics of the previous slide and the noise. The price is a slightly higher leakage reactance and a somewhat smaller main torque.

## 82. Acoustic Noise
Each time a blade passes a fixed obstacle, such as a strut or the edge of the housing, it sends a pressure pulse. With $N$ blades this happens $N$ times per revolution:

$$f = N_{blades}\,f_{rotor}$$

Example: 7 blades at 3000 rpm, which is 50 revolutions per second, give 350 Hz. At variable speed the tone moves with the speed, and somewhere it may hit a resonance of the housing. Fans often use unevenly spaced blades to spread the energy over several frequencies.

## 83. Acoustic Noise
The radial magnetic pull on the stator teeth is proportional to the square of the flux density, $B^2/2\mu_0$. A square of a sine has twice its frequency, so a motor on the mains hums at 100 Hz.

With PWM, the current ripple adds components near the switching frequency and its multiples. The harmonics of the line voltage around twice the switching frequency are the strongest, so the most dominant tone is close to $2f_{switching}$.

The ear is most sensitive between about 2 and 4 kHz. A drive that switches at 1 kHz is therefore very annoying. At 8 to 16 kHz the tone is hardly audible, but the switching losses are higher. Some drives vary the carrier frequency randomly, which turns the whistle into a softer noise.

## 84. Dunning-Kruger Effect
The curve shows confidence over knowledge: a peak at the beginning, a deep fall, and then a slow rise. It is the popular drawing of the effect, not a measured curve. The effect is named after the psychologists David Dunning and Justin Kruger. In their tests people with little skill in a subject overestimated their result strongly, because the knowledge needed to do a task is the same knowledge that is needed to judge it.

After this lecture a motor drive may look simple: rectifier, capacitor, inverter, V/f. The list of challenges shows how much is behind it.

## 85. Dunning-Kruger Effect
The popular curve shows confidence against knowledge. After the first success the confidence is high ("Mt. Stupid"). The first real problems bring it down (valley of despair), and it rises again slowly with experience. It is an illustration and not a measured result; the original study compared estimated with real test scores.

The message for an engineer: when a subject seems completely clear after a short time, look for the questions that you have not asked yet.
