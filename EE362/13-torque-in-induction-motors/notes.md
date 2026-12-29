## 2. Mechanical Power
Power is force times speed. For rotation, force becomes torque and speed becomes angular speed. The speed must be in rad/s: $\omega = 2\pi n/60$.

Example: 30 kW at 1455 rpm. $\omega = 152.4$ rad/s and $T = 30000/152.4 = 197$ Nm.

The same power can come from a high torque at low speed or a low torque at high speed. The size of a motor depends mainly on its torque, because torque needs flux and current. That is why a fast motor with a gearbox can be smaller than a slow one with the same power.

**The figure** shows why both forms are the same. The rope has the speed $v = \omega r$ and pulls with $F$, so $Fv = F\omega r = (Fr)\,\omega = T\omega$. Example: a load of 500 kg is lifted with 1 m/s, which needs 4.9 kW. With a drum of 0.2 m radius this is 981 Nm at 5 rad/s (48 rpm).

## 3. Mechanical Power
Loads that need a high torque from standstill: cranes and lifts, conveyors with material on them, crushers and mills, compressors, trains and cars.

Fans and centrifugal pumps are the opposite. Their torque grows with the square of the speed, so they need little at the start.

A combustion engine gives no torque at standstill and needs a clutch. An electric motor gives its full torque at zero speed, which makes electric cars quick in the first metres.

## 4. Start-up Torque
The line to look at is **Torque / at: 250 Nm at 0 rpm**. The motor delivers its maximum torque from standstill.

Check the table: 125 kW at the corner speed of the next slide, 4775 rpm or 500 rad/s, is exactly 250 Nm. The rated (continuous) output of 75 kW is lower than the maximum of 125 kW. The peak is possible only for a short time, until the motor becomes too hot.

This motor is a hybrid synchronous machine with magnets and reluctance torque, not an induction motor. It serves as an example of the importance of starting torque.

## 5. Importance of Start-up Torque: BMW i3 vs WV Golf GTI
Two regions are visible.

- **Up to 4775 rpm:** the torque is constant at 250 Nm (red, left scale). The current limit of the inverter decides. The power (blue, right scale) grows with the speed up to 125 kW.
- **Above 4775 rpm:** the voltage limit is reached. The field has to be weakened, and the torque falls. The power also falls slowly, to about 84 kW at 11400 rpm.

A combustion engine reaches its maximum torque only at higher speed and has to change gears. In a short race the car with the torque at zero speed wins the start, even when the other one has more power.

## 6. Torque-Power Relation
Start with the mechanical power from the previous lecture and divide by the speed of the rotor.

**Click 2** asks for the right $\omega$. The mechanical power appears at the shaft, so its speed is the rotor speed $\omega_r = (1-s)\omega_s$, not the speed of the field. Using $\omega_s$ with $P_{mech}$ is a common mistake.

## 7. Torque-Power Relation
Write the mechanical power as torque times rotor speed on one side and with the circuit on the other. The factor $(1-s)$ appears on both sides and cancels.

$$T\omega_s = 3I_2'^2\frac{r'_2}{s} = P_{ag}$$

So the torque is proportional to the air-gap power, and the constant is the synchronous speed. This is very convenient, because $\omega_s$ does not change with the load.

## 8. Generated Torque
Both expressions give the same torque:

$$T = \frac{P_{ag}}{\omega_s} = \frac{(1-s)P_{ag}}{(1-s)\omega_s} = \frac{P_{mech}}{\omega_r}$$

The pairs belong together: gap power with synchronous speed, mechanical power with rotor speed. At standstill the second form is $0/0$ and useless, while the first still works. A locked motor develops torque although it does no mechanical work.

$\omega_s$ is the mechanical synchronous speed. For four poles and 50 Hz it is 157.1 rad/s.

**The figure** compares the air gap with a slipping clutch. Both halves carry the same torque, because action equals reaction. The left half turns with $\omega_s$ and gives $T\omega_s$. The right half turns with $\omega_r$ and receives $T\omega_r$. The difference $T(\omega_s - \omega_r) = sT\omega_s$ is the heat of the slip, and in the motor it appears in the rotor bars.

## 9. Generated Torque
In the torque formula everything is known except the current.

- $\omega_s$ follows from the frequency and the number of poles.
- $s$ follows from the measured speed.
- $r'_2$ comes from the locked-rotor test.
- $I'_2$ cannot be measured in a cage motor. We have to calculate it from the terminal voltage with the equivalent circuit.

## 10. How can we calculate I'_2?
The input current $I_s$ divides between the excitation branch and the rotor, so $I'_2$ is not simply $V_1$ over a series impedance.

- **Click 1:** move the parallel branch to the terminals. Then $I'_2 = V_1/|R_1 + R'_2/s + j(X_1 + X'_2)|$. The error is a few percent, because the voltage drop of the excitation current in $R_1$ and $X_1$ is ignored.
- **Click 2:** replace everything to the left of $X'_2$ by its Thevenin equivalent. This is exact for the given circuit and has the same simple form afterwards.

## 11. Thevenin Equivalent Circuit
Cut the circuit at the excitation branch and look back towards the supply.

- **$V_{th}$** is the open-circuit voltage: a voltage divider of the stator impedance and the parallel branch.
- **$Z_{th} = R_{th} + jX_{th}$** is the impedance with the source replaced by a short circuit: the stator impedance in parallel with the excitation branch.

For the motor of the previous exercises ($R_1 = 0.483$, $X_1 = 1.36$, $R_c = 1033$, $X_m = 31.5\ \Omega$) the values are $V_{th} = 398$ V instead of 415 V, $R_{th} = 0.446\ \Omega$ and $X_{th} = 1.31\ \Omega$. As $X_m$ is much larger than $X_1$, both changes are only a few percent.

## 12. Thevenin Equivalent: step by step
The formulas on the previous slide come from two simple experiments with the part of the circuit on the left of $X'_2$.

**Click 1:** remove the rotor. No current flows to the right, so $R_1 + jX_1$ and the parallel branch form a voltage divider. $R_c$ is about 30 times larger than $X_m$ and may be dropped, and $R_1$ is small compared with $X_1 + X_m$. What remains is a ratio of reactances.

**Click 2:** replace the source by a short circuit and look into the terminals. The two impedances are in parallel:

$$Z_{th} = \frac{jX_m(R_1 + jX_1)}{R_1 + j(X_1 + X_m)} \approx \frac{X_m}{X_1 + X_m}\left(\frac{X_m}{X_1 + X_m}R_1 + jX_1\right)$$

So the resistance is reduced by the square of the ratio and the reactance by the ratio itself.

**Click 3:** the ratio is $31.54/32.90 = 0.959$. The approximations give 397.9 V, 0.444 Ω and 1.303 Ω. The exact calculation with $R_c$ gives 397.6 V, 0.445 Ω and 1.308 Ω. The factors are so close to 1 because $X_m$ is large. In small motors $X_m$ is relatively smaller, and the Thevenin circuit matters more.

## 13. Torque from the Thevenin Circuit
The current that we could not measure is now a simple division.

The loop contains $R_{th}$ and $r'_2/s$ in series, and the two reactances. The magnitude of the current is the voltage over the magnitude of the impedance.

**Click 1:** all active power that crosses the air gap ends in $r'_2/s$. Divide it by the synchronous speed. Insert the current and you get the torque equation of the next slide.

**Click 2:** the motor of the exercise, with four poles assumed, so $\omega_s = 157.1$ rad/s. $R_{th} + r'_2/s = 0.445 + 11.92 = 12.37\ \Omega$ and $X_{th} + X'_2 = 1.308 + 1.359 = 2.67\ \Omega$. At this slip the resistance dominates, so the current is almost in phase with the voltage.

This is the electromagnetic torque. Friction and windage (1.15 kW, about 8 Nm) have to be subtracted to get the torque at the shaft.

## 14. Torque
The Thevenin circuit is a single loop, so the current is

$$I'_2 = \frac{V_{th}}{\sqrt{(R_{th} + r'_2/s)^2 + (X_{th} + X'_2)^2}}$$

Put its square into $T = 3I_2'^2(r'_2/s)/\omega_s$ and you have the torque as a function of the slip only.

Two facts to keep: the torque is proportional to the square of the voltage, so 10 % less voltage means 19 % less torque. And $V_{th}$ is a phase voltage, hence the factor 3.

## 15. Torque
This is the quick version with the parallel branch at the terminals. The form of the equation is the same, only $V_1$, $R_1$ and $X_1$ take the place of the Thevenin values.

The result is slightly too high. For the example motor $V_1^2/V_{th}^2 = (415/398)^2 = 1.09$, so the torque at small slip comes out about 8 % too large. For a first estimate this is acceptable. State which circuit you use when you solve a problem.

**The figure** compares both circuits for the example motor. The simple circuit gives 507 Nm at the peak instead of 479 Nm, and 229 Nm at standstill instead of 220 Nm. The shape and the slip of the peak are almost the same.

## 16. Torque Characteristics
Look at the two ends of the slip range before you draw.

- $s \to 0$: $r'_2/s$ dominates the denominator, and $T \approx 3V_{th}^2s/(r'_2\omega_s)$. A straight line that starts at zero.
- $s$ near 1: the reactances dominate, and $T \approx 3V_{th}^2r'_2/(s\,\omega_s(X_{th} + X'_2)^2)$. A hyperbola.

Between a rising line and a falling hyperbola there must be a maximum. Then turn the picture around: $s = 1$ is standstill on the left, and $s = 0$ is synchronous speed on the right.

## 17. Typical Torque Curve of an Induction Motor
Read the curve from left to right, as the motor starts.

- **Starting torque** at zero speed. It must be larger than the load torque, or the motor will not move.
- **Breakdown torque** $T_{max}$: the largest torque, typically 2 to 3 times the full-load torque.
- **Normal operation region:** the steep part between no-load and full load. The speed changes by only a few percent.
- **Synchronous speed** $n_s$: zero torque. The no-load speed is slightly lower because of friction.

The steep part is stable. If the load increases, the speed falls a little and the torque rises to a new balance. If the load exceeds $T_{max}$, the motor stalls, and the large current will overheat it.

## 18. Torque characteristics
**Small slip:** the rotor frequency is very low, so the leakage reactance hardly matters. The current is proportional to $s$ and in phase with the voltage, so torque is proportional to slip.

**Large slip:** the reactance dominates and the current is almost constant and lags strongly. The torque follows $r'_2/s$ and falls with growing slip.

**Click 4:** the rated point is on the straight part. This allows a quick estimate: at half load the slip is about half of the rated slip.

**The figure** draws the two approximations for the example motor, with $X = X_{th} + X'_2$. The green line is the limit for $s \to 0$ and fits up to about half of the maximum torque. The orange hyperbola is the limit of a large reactance. At standstill it gives 253 Nm instead of 220 Nm, because it neglects the resistances.

## 19. Start-up Torque
Set $s = 1$, because the rotor does not turn yet:

$$T_{start} = \frac{3V_{th}^2}{\omega_s}\,\frac{r'_2}{(R_{th} + r'_2)^2 + (X_{th} + X'_2)^2}$$

As long as $r'_2$ is smaller than the leakage reactance, a larger rotor resistance gives more starting torque and less starting current at the same time. This is the reason for external resistors in wound rotor motors.

For the example motor with four poles assumed, $T_{start} \approx 220$ Nm and $T_{max} \approx 479$ Nm, compared with a rated torque of about 200 Nm.

**Click 2:** the starting torque follows the square of the voltage, like the whole curve. A direct start draws a large current, and this current lowers the voltage at the end of a long cable. With 10 % voltage drop the example motor starts with 178 Nm, with 30 % drop only with 108 Nm. A load of 150 Nm would then keep it at standstill with a very large current. So check the starting torque with the voltage at the motor and not with the voltage of the transformer.

## 20. Round #2
A second race with the same lesson. The electric car has its full torque from the first moment, and its electronics control the torque within milliseconds, so the tyres stay at the limit of their grip. The racing car has a higher top speed and wins on a longer distance.

Tesla used induction motors in these Model S cars. The high starting torque does not come from a direct connection to a fixed frequency. The inverter starts with a very low frequency, so the motor always works on the steep part of its curve, with a small slip and a high torque per ampere.

## 21. Maximum Torque Point
The figure uses other names for the same points: stall torque for the starting torque and breakover or pull-out torque for the maximum.

To find the maximum you could set the derivative $dT/ds$ to zero. It is quicker to notice that the slip appears only as $r'_2/s$. Call it $R$ and ask for which $R$ the torque is largest. The next two slides answer this with a theorem from circuit theory.

## 22. Maximum Torque Point
The torque is $P_{ag}/\omega_s$ and $\omega_s$ is constant. So the torque is largest exactly when the power in the resistor $r'_2/s$ is largest.

The question becomes a circuit problem: a source $V_{th}$ with the impedance $R_{th} + j(X_{th} + X'_2)$ feeds a variable resistor. Which resistance receives the most power?

Do not confuse this point with the maximum of the mechanical power or of the efficiency. They occur at a smaller slip.

## 23. Maximum Torque Point
If the load is a pure resistor, it receives the most power when its value equals the magnitude of the source impedance:

$$\frac{r'_2}{s} = \sqrt{R_{th}^2 + (X_{th} + X'_2)^2}$$

$X'_2$ counts as part of the source, because it is fixed and we vary only the resistor. The famous rule of the conjugate impedance does not apply here, since we cannot choose a reactance.

To prove it, write $P = V^2R/((R_{th} + R)^2 + X^2)$ and set $dP/dR = 0$. You get $R^2 = R_{th}^2 + X^2$.

## 24. Maximum Torque: derivation
This slide proves the theorem of the previous one and gives $T_{max}$ at the same time.

The slip and the rotor resistance appear only as $R = r'_2/s$. So the air-gap power is a function of one variable. The figure shows it for the example motor.

**Click 1:** the quotient rule gives $(R_{th} + R)^2 + X^2 - 2R(R_{th} + R) = 0$. Multiply out: $R_{th}^2 + X^2 - R^2 = 0$.

**Click 2:** the denominator at the maximum is $2R(R_{th} + R)$, and $R$ cancels. This is a shorter way than inserting the root into the full equation.

**Click 3:** $R = \sqrt{0.445^2 + 2.667^2} = 2.70\ \Omega$. The power is 75.3 kW and the torque $75300/157.1 = 479$ Nm. The slip is $0.596/2.70 = 0.22$.

**Read the figure from left to right as the motor starts.** At standstill $R$ is only $0.6\ \Omega$, far to the left of the maximum. As the speed rises, $R$ grows, passes the maximum and reaches $13.9\ \Omega$ at the rated point. For very small and very large $R$ the power goes to zero: in the first case there is no voltage across $R$, in the second no current through it.

## 25. Slip for maximum torque
Solve the condition for the slip. Then insert it into the torque equation to get the maximum:

$$T_{max} = \frac{3}{2}\,\frac{V_{th}^2}{\omega_s}\,\frac{1}{R_{th} + \sqrt{R_{th}^2 + (X_{th} + X'_2)^2}}$$

- $s_{maxT}$ is proportional to $r'_2$. $T_{max}$ does not contain $r'_2$ at all.
- So the rotor resistance shifts the peak along the speed axis without changing its height. With enough resistance the peak lies at standstill.
- Small leakage reactances give a high breakdown torque.

For the example motor $s_{maxT} = 0.596/\sqrt{0.446^2 + 2.667^2} = 0.22$.

**The figure** shows the example motor with one, two and 4.5 times its rotor resistance. The peak stays at 479 Nm and moves from 1169 rpm to 839 rpm and to standstill. The factor 4.5 is $1/0.22$. The price is visible on the right: near synchronous speed the curve becomes flatter, so the same load runs with more slip.

## 26. In Practice: a Warm Rotor Slips More
The equivalent circuit has constant parameters, but the resistances of a real motor change with temperature. Copper and aluminium gain about 0.4 % per degree. A rotor that is 100 °C warmer has 40 % more resistance.

**Click 2:** in the torque equation $r'_2$ and $s$ appear only as $r'_2/s$. The same torque means the same ratio, so the slip grows in proportion to the resistance. The current and the stator copper loss stay the same.

**Click 3:** the rotor heat is $sP_{ag} = sT\omega_s$ and grows with the slip. More heat makes the rotor warmer still. With enough cooling this settles, but an overloaded motor can run away thermally.

The maximum torque does not change, and the starting torque rises from 220 to 288 Nm. So measure the speed of a motor when it is warm if you want to estimate its load from the slip. The figure neglects that the stator resistance also grows.

## 27. Torque-Speed Curve, live
The motor starts from rest again and again. The orange arrow is the difference between motor torque and load torque. It accelerates the rotor, and it is zero at the operating point.

- **Rotor resistance:** the peak moves to the left at constant height. The starting torque grows, but the final slip becomes larger, which means more rotor loss. The grey curve is the original motor.
- **Voltage:** at 70 % the whole curve shrinks to 49 %.
- **Load torque:** raise it above the starting torque and the motor does not move. Raise it while the motor runs: it holds until $T_{max}$ and then stalls.
- **Supply off:** the load brakes the rotor to standstill.
