## 2. Single Phase Induction Motors
Three windings, 120° apart in space, carry currents that are 120° apart in time. Each MMF only pulsates along its own axis. Their sum has a constant length of $\tfrac32F_{max}$ and rotates at synchronous speed.

The page shows the same moment in three ways. Left: the conductors with their current directions, the MMF arrow of each phase and the black sum, whose tip runs on the grey circle. Top right: the MMF along the air gap. The coloured waves go up and down at fixed places, the black sum moves along the axis. This is the travelling wave. Bottom right: the three currents.

The rotation needs two things: windings at different places **and** currents with different phases. A single-phase supply gives neither.

## 3. Single Phase Induction Motors
**Click 1.** One winding with an alternating current gives an MMF along one fixed axis. It grows, falls to zero, grows in the other direction, but it never turns.

The page shows it: the conductors at the top and the bottom change their current direction together, and the arrow only moves on the grey line. In the right plot the wave changes its height between the two grey limits. The two zeros, marked with dots, stay at 90° and 270°. Compare with three phases by the buttons.

Most homes have only a single-phase supply. The question of this lecture is how a motor can still run there.

## 4. Pulsating MMF?
The MMF of one winding is a product of two functions:

$$F(\theta,t)=F_{max}\cos(\omega t)\cos(\theta_e)$$

- **Left, purple:** $\cos(\omega t)$ is only one number at each moment, between $-1$ and $1$. It is written below the curve.
- **Middle, green:** $\cos(\theta_e)$ is the shape along the air gap. It never changes.
- **Right, red:** the product. The number multiplies the whole shape, so only the height changes. The purple arrow has the same length as in the left plot. The zero crossings and the places of the peaks do not move.

This is a standing wave, like a guitar string. For comparison, a travelling wave has position and time in one argument: $\cos(\theta_e-\omega t)$.

## 5. Pulsating MMF?
The animation shows a standing wave as the sum of two waves that move in opposite directions. When their peaks meet, the sum is large. A quarter period later the peaks of one wave lie on the valleys of the other, and the sum is zero everywhere.

The two moving waves never change their height. Only the sum pulsates.

## 6. Pulsating Wave
**Click 1.** The double revolving field theory says: a pulsating field is equal to two rotating fields of half the amplitude that turn in opposite directions. It is not an approximation but a trigonometric identity.

The links show the same effect with water and sound. In a wave tank, the incoming wave and its reflection make a standing wave. In acoustic levitation small objects stay at the quiet points of a standing sound wave.

The advantage for us: we already know what each rotating field does to a cage rotor.

## 7. Pulsating MMF?
Use $\cos a\cos b=\tfrac12\cos(a+b)+\tfrac12\cos(a-b)$ with $a=\theta_e$ and $b=\omega t$:

$$F_{max}\cos\omega t\cos\theta_e = \tfrac12F_{max}\cos(\theta_e-\omega t)+\tfrac12F_{max}\cos(\theta_e+\omega t)$$

To find the direction, follow the peak, where the argument is zero.

- $\cos(\theta_e-\omega t)$: the peak is at $\theta_e=\omega t$. It moves towards positive angles. This is the **forward** component.
- $\cos(\theta_e+\omega t)$: the peak is at $\theta_e=-\omega t$. This is the **backward** component.

The minus sign belongs to the forward wave. The two names on the slide are attached to the opposite signs, so use the peak test. It always works.

The figure shows the same equation at three instants. The red wave moves to the right, the blue wave to the left. Both keep the height $\tfrac12F_{max}$. At $\omega t=0$ they lie on top of each other and the sum is $F_{max}$. At 45° the sum is lower but still has its peak at $\theta_e=0$. At 90° the two waves cancel everywhere.

## 8. Single Phase Induction Motors
The figure shows five instants of one half period. Each arrow has half of the amplitude. The grey bar is the sum.

- **a:** both arrows point to the right. The sum is maximum.
- **b:** they are 45° above and below the axis. The vertical parts cancel, the horizontal sum is smaller.
- **c:** they are opposite. The sum is zero.
- **d, e:** the sum grows again, now to the left.

The sum always lies on the horizontal axis. Two rotating vectors make one pulsating vector.

## 9. Two Rotating Fields, live
The black arrow is the total MMF, red is the forward and blue the backward field. The right plot shows the same three quantities along the air gap.

- Leave the auxiliary current at 0. The black arrow stays on one axis, and the bars show 50 % for each field.
- Switch to "Only the sum". Now you see what the machine really has: a pulsating field.
- Raise the auxiliary current. The backward field becomes smaller and the tip of the black arrow runs along an ellipse. This is the idea behind every single-phase motor, and the slides after the next ones explain it.

## 10. Torque in a 3-phase Induction Machine
For comparison, the curve of a three-phase machine. There is only one rotating field, so there is torque at standstill, and the motor starts by itself.

Keep the shape in mind. The torque of a single-phase machine is made of two of these curves, one for each rotating field.

## 11. Torque in a Single Phase Induction Machine?
**Click 1.** The forward field gives the red curve, the normal curve of an induction machine. The backward field gives the same curve, mirrored in speed and in sign. The blue line is the sum.

- At standstill ($s=1$) both torques are equal and opposite. The sum is **zero**: the motor cannot start by itself.
- At any other speed one of them is larger. If you push the rotor in one direction, it accelerates in that direction, and it does so in both directions.
- Near synchronous speed the backward torque is small but not zero. The no-load speed is a little lower than that of a three-phase motor.

## 12. What about two-phase configuration?
Two currents with a phase difference of 90°, one a sine and one a cosine. Feed them into two windings that are 90° apart in space.

Yes, they make a rotating MMF. Put the first winding on the x axis and the second on the y axis: $F_x=F\cos\omega t$, $F_y=F\sin\omega t$. This is a point on a circle with radius $F$, which moves with the angular speed $\omega$.

## 13. What about two-phase configuration?
The page shows two windings that are 90° apart in space. Their currents are 90° apart in time: one has its peak when the other is zero. The red and the orange arrow only pulsate, but the tip of the black sum runs on a circle. In the right plot the black wave keeps its height and moves.

The proof with the wave equation:

$$F\cos\omega t\cos\theta+F\sin\omega t\sin\theta = F\cos(\theta-\omega t)$$

This is one forward wave of constant amplitude. The backward components of the two windings have opposite signs and cancel.

The amplitude is $F$, not $\tfrac32F$ as in the three-phase machine. Use the buttons to compare the circles. In general, $m$ phases give $\tfrac m2F$.

The condition is strict: equal MMF amplitudes, 90° in space and 90° in time. If one of them is missing, a part of the backward field remains.

## 14. Two-Phase Configuration, live
The page starts with the ideal case: equal currents and 90° phase shift. The backward field is zero and the arrow has a constant length.

- Reduce the **phase lead** to 30°, a typical value for a split-phase motor. The backward field returns, but the forward field is still larger. There is a starting torque.
- Set the phase lead to 0°. The field pulsates again, only along a tilted axis. A second winding alone is not enough; it needs a phase shift.
- Reduce the **auxiliary current**. The circle becomes an ellipse.

The field turns from the winding with the leading current towards the winding with the lagging current.

## 15. Ok, two-phase winding can create rotating MMF but,
The supply gives only one voltage. The trick is to connect both windings to the same voltage and to make their **currents** different in phase. The phase of a current depends on the impedance:

- A higher ratio of resistance to reactance makes the current lag less: split-phase motor.
- A series capacitor makes the current lead: capacitor motor.

The next slides show both.

## 16. Split-Phase Motors
The two windings are 90° electrical apart in the stator.

- The **main winding** has thick wire and many turns, deep in the slots. $R/X$ is low, so its current lags the voltage by a large angle.

**Click 1.** The **auxiliary winding** has thin wire and fewer turns. Its $R/X$ is high, so its current lags less.

The thin wire is no problem for a second or two, but it would burn in continuous operation. The auxiliary winding must be switched off after the start.

The section shows a two-pole stator with 24 slots. The main winding (blue, thick wire) fills 16 slots, and its axis is horizontal. The auxiliary winding (red, many thin wires) uses the 8 slots in between, and its axis is vertical. The dots and crosses mark the current direction in the main winding. The cage rotor in the middle is the same as in a three-phase motor.

## 17. Split-Phase Motors
Left the circuit: both windings are parallel to the same voltage, and a switch is in series with the start winding. Right the phasor diagram.

$I_{start}$ lags the voltage less than $I_{run}$. The angle between them is about 30°, far from the ideal 90°. The total line current $I_T$ is the phasor sum.

The starting torque is proportional to $I_{run}I_{start}\sin\phi$. With 30° the sine is 0.5, so the torque is only half of what the same currents would give with 90°.

At standstill the field is an ellipse: the forward field is stronger than the backward field.

## 18. Starting Torque of Two Windings
The black curves are the paths of the tip of the MMF vector, for equal amplitudes $F_m=F_a=1$: a line, an ellipse and a circle.

**Click 1.** Split each pulsating MMF into its forward and its backward half and add the halves as phasors. In the forward direction the time shift and the space shift of 90° support each other, in the backward direction they oppose each other. The law of cosines gives the two squares.

**Click 2.** At standstill both fields have the slip 1, so the rotor answers to both in the same way. The torque of each field is proportional to the square of its amplitude. The difference leaves only the product with $\sin\phi$.

**Click 3.** Check the numbers with the bars: $0.87^2-0.50^2=0.5$. For $\phi=90°$ and equal amplitudes the backward field is zero.

The formula also shows how to design the motor: a large torque needs large MMFs in both windings and a phase shift near 90°. To reverse the direction, exchange the ends of one winding. Then $\sin\phi$ changes its sign.

## 19. Split-Phase Motors
The red curve is the torque with both windings, the blue curve with the main winding alone.

- At standstill the main winding alone gives zero. Both windings together give about 170 % of the rated torque.
- At about 79 % of synchronous speed the switch opens. The operating point drops from the red to the blue curve.
- From there the motor runs on the main winding alone.

Follow the solid line: it is the path of the real motor. The dashed parts are not used. The switching speed is near the crossing of the two curves, so the auxiliary winding would bring no advantage above it.

## 20. Centrifugal Switch
The switch sits on the shaft. Springs hold two weights. When the speed rises, the centrifugal force $m\omega^2r$ overcomes the spring force, the weights move outwards and open the contact of the auxiliary winding at about 75 % of synchronous speed. When the motor stops, the springs close the contact again for the next start.

If the contact sticks closed, the auxiliary winding overheats. If it stays open, the motor hums and does not start. An electronic switch uses the current or a timer and has no moving parts.

## 21. Split-Phase Motors
The complete circuit of the split-phase motor. The switch is in series with the start winding.

- The starting torque is moderate, about 1.5 to 2 times the rated torque, because the phase shift is small.
- The starting current is moderate for a small motor. Do not take "low" as a rule: compared with a capacitor-start motor of the same torque, the split-phase motor draws more current.
- It is cheap and simple, so it suits loads that start easily: fans, small pumps, office machines.

## 22. Capacitor-start Type Motors
A capacitor in series with the auxiliary winding changes its impedance from inductive to capacitive. The current now **leads** the voltage, while the main current still lags. The angle between them can reach almost 90°.

The auxiliary winding no longer needs a high resistance. It can have more turns and more copper, which raises the torque further.

The start capacitor is an electrolytic type, large and cheap, but only for short operation. The centrifugal switch disconnects it.

## 23. Capacitor-start Type Motors
$\hat I_{aux}$ leads $\hat V$ and $\hat I_{main}$ lags it. In the figure they are about 90° apart: 40° ahead and 50° behind.

Two consequences:

- The starting torque is proportional to $\sin 90°=1$, twice as much per ampere as in the split-phase motor with 30°.
- The total current $\hat I$ is the sum of two phasors at a right angle, so it is smaller than the sum of the two amplitudes. It is also almost in phase with the voltage.

High torque with a small line current: this is why the capacitor motor is better at start. The capacitor value is right only for one speed, usually for standstill.

## 24. Which Capacitor Gives 90°?
**Click 1.** Both windings are connected to the same voltage, so each current has its own angle to $\hat V$.

**Click 2.** The two angles must add up to 90°. The tangents of two such angles are reciprocal, and the formula for $X_c$ follows.

**Click 3.** $X_c=3.5+9.5\cdot4.5/3.7=15.05\ \Omega$. Without the capacitor the currents of this motor are only 19° apart. With it the angle is 90°, although $\hat I_{aux}$ itself is smaller. The starting torque doubles (factor 2.06).

The upper plot shows the path of $\hat I_{aux}$ for all values of $C$. It is a circle, because the resistance is constant and only the reactance changes.

**Is 90° the best value?** The lower plot says no. The torque is proportional to $I_mI_a\sin\phi$, and with a larger capacitor $I_a$ grows faster than $\sin\phi$ falls. The maximum lies near 400 µF and is 29 % higher, but the currents and the price are higher too. A value between the two is a usual compromise.

The capacitor gets 231 V in this example. In operation the voltage at the capacitor can become higher than the supply voltage, so its rating must be chosen with a margin.

## 25. Capacitor-start Type Motors
The starting torque is now about 340 % of the rated torque, compared with about 170 % for the split-phase motor. Up to 60 % speed the torque stays between 340 and 390 %.

At about 76 % speed the switch opens and the motor changes to the main winding, the blue solid curve. From there both motor types behave in the same way.

The capacitor therefore improves only the start. The running motor still has the backward field, with its loss, its noise and the torque pulsation at 100 Hz.

## 26. Capacitor-start Type Motors
The housing on top of the motor contains the capacitor. This is how you recognize the type.

A compressor starts against the pressure in its cylinder, so it needs a high torque from standstill. A split-phase motor would stall and draw its starting current until the protection opens. A capacitor-start motor manages it.

## 27. Capacitor-start Type Motors
The same motor in a larger picture. Look for three things: the capacitor housing on top, the terminal box, and the fan cover at the end.

The video explains the pulsating field, the two rotating components and the task of the auxiliary winding.

## 28. Capacitor-start Type Motors
A vacuum pump with a single-phase motor. The pump is on the left and the motor with its cooling fins on the right. The motor plugs into a normal wall socket.

It is a typical application: small power, no three-phase supply in the room, and a load that needs torque at start.

## 29. Other Types
The capacitor and the auxiliary winding stay connected all the time. There is no switch, so nothing can wear out.

In operation the machine is a two-phase motor. The backward field is smaller, the motor is quieter, and efficiency and power factor are better.

The capacitor must be small enough for continuous operation, so the phase shift at standstill is far from ideal. The starting torque is low, often below the rated torque. This suits fans, where the load torque at standstill is almost zero.

## 30. Other Types
Two capacitors combine the advantages.

- At start both are in parallel. The large total capacitance gives a high starting torque.
- At about 75 % speed the switch disconnects $C_{start}$. The small $C_{run}$ stays and gives a nearly round field in operation.

$C_{start}$ is a large electrolytic capacitor for a few seconds, $C_{run}$ a smaller film capacitor for continuous operation. The motor starts well and runs well, but it is the most expensive of the four types.

## 31. Single-Phase Motors Compared
The four columns show the same 230 V, 0.18 kW, 4-pole motor with four different auxiliary circuits. From top to bottom: the circuit, the currents of main winding $I_m$ and auxiliary winding $I_a$, and the torque against the speed in percent of the rated torque. The values belong to the speed of the slider. The dashed curves show the torque without the switch: blue with the switch always open, red with the switch always closed.

**At standstill** the torque is proportional to $I_m I_a \sin\varphi$, where $\varphi$ is the angle between the currents.

- **Split phase:** the thin auxiliary winding has a high $R/X$. The angle is only 25°.
- **Capacitor start:** a large capacitor makes $I_a$ lead. The angle is close to 90° and the starting torque almost twice as large.
- **Permanent split capacitor:** the small capacitor allows only a small $I_a$. The start is weak.
- **Capacitor run:** both capacitors work in parallel at the start.

**Above 75 % speed** the centrifugal switch is open. The first two motors now run on the main winding alone. In the other two the small capacitor stays connected and the motor runs almost like a two-phase motor. At 95 % speed the efficiency is 87 % instead of 73 %, without friction and core loss.

**Why two capacitor values?** The impedance of the auxiliary winding depends on the speed. At standstill it is small and needs a large $C$. Near synchronous speed it is several times larger, and a much smaller $C$ gives an angle near 90°. One value cannot suit both.

The torques of real motors differ. Typical starting torques are 100 to 175 % for split phase, 200 to 400 % for capacitor start, 30 to 150 % for the permanent split capacitor and 200 to 300 % for capacitor run. A fifth type, the shaded-pole motor, has a short-circuited copper ring on a part of each pole. It is used up to some tens of watts, in small fans.

## 32. Equivalent Circuit of Single Phase Induction Motors
In a three-phase machine one rotating field links stator and rotor, so one rotor branch is enough. The single-phase machine has two rotating fields. Each has half of the MMF, and each induces its own voltage and current in the rotor.

Therefore the rotor side is split into a forward and a backward part. The same stator current flows through both, so they are **in series**. Each part has half of the magnetizing reactance and half of the rotor impedance.

Left the rotor side as we know it from the three-phase machine. Right the same elements, each divided into two halves in series, red for the forward and blue for the backward field. If both slips were equal, the two circuits would be identical. The only difference is the slip in the resistances.

## 33. Equivalent Circuit of Single Phase Induction Motors
At standstill both fields have the same speed relative to the rotor. Both slips are 1, so the two rotor circuits are identical:

$$Z_f=Z_b, \qquad \hat E_{main,f}=\hat E_{main,b}$$

Both fields give the same torque in opposite directions, so the net torque is zero. The circuit gives the same answer as the torque curve.

The factor 0.5 in front of $X_m$, $X_2$ and $R_2$ comes from the half amplitude of each field. If you add both parts at standstill, you get the normal equivalent circuit of a transformer with a shorted secondary.

## 34. Equivalent Circuit of Single Phase Induction Motors
Now the rotor turns with slip $s$ in the direction of the forward field. The two rotor resistances become $0.5R_2/s$ and $0.5R_2/(2-s)$.

Example with $s=0.05$: the factors are $1/0.05=20$ and $1/1.95=0.51$. The forward impedance is large, the backward impedance is almost a short circuit. The same current flows through both, so nearly the whole voltage appears across the forward part: the forward field becomes strong and the backward field weak.

The torque is the difference of the two air-gap powers:

$$T=\frac{P_{ag,f}-P_{ag,b}}{\omega_s}$$

where $P_{ag,f}=I^2\cdot0.5R_f$ and $P_{ag,b}=I^2\cdot0.5R_b$, with $R_f$ and $R_b$ the real parts of $Z_f$ and $Z_b$.

## 35. Equivalent Circuit of Single Phase Induction Motors
The backward field turns with $-n_s$. Its slip is

$$s_b=\frac{-n_s-n}{-n_s}=1+\frac{n}{n_s}=1+(1-s)=2-s$$

At 95 % speed the forward slip is 0.05 and the backward slip is 1.95. The rotor currents of the backward field have a frequency of $1.95\cdot50=97.5$ Hz. They give almost no useful torque but copper loss.

A slip above 1 is the plugging mode. So a single-phase motor always runs with a small brake inside. This is why it has a lower efficiency and a larger size than a three-phase motor of the same power.

The figure shows the speeds on one axis. The rotor is close to the forward field and far away from the backward field. The distance to each field is the slip speed, and it sets the frequency of the rotor currents.

## 36. Equivalent Circuit: Worked Example
The motor has about 0.18 kW. All values belong to the main winding.

**Click 1.** Each half circuit is $j0.5X_m$ in parallel with the rotor branch, $0.5R_2/s+j0.5X_2$ for the forward and $0.5R_2/(2-s)+j0.5X_2$ for the backward part.

**Click 2.** The three impedances are in series. The voltage divides: 192 V at the forward part, only 11 V at the backward part. The power factor is 0.61.

**Click 3.** $R_f$ and $R_b$ are the real parts. With $\omega_s=157$ rad/s the torque follows from the difference of the air-gap powers: $1.38-0.09=1.29$ N·m. The backward field costs 7 % of the torque.

**Click 4.** The loss is a surprise. The backward air-gap power is only 14 W, but its slip is 1.95, so the rotor loss is almost twice as large, and more than the loss of the forward field. The missing part comes from the shaft.

The mechanical power is $1.29\cdot157\cdot0.95=192$ W, friction and core loss included. The input is 263 W, so the efficiency is at best 73 %.

## 37. The Torque Pulsates at 100 Hz
In a three-phase machine the sum of the three phase powers is constant, and so is the torque. In a single phase it cannot be.

**Click 1.** The product of two sines has a constant part and a part with double frequency. For this motor the power goes from about $-170$ W to $+700$ W.

**Click 2.** In the picture of the two fields: the forward field and the rotor currents of the backward field turn relative to each other with $2\omega$. Their product gives a torque without average, but with a large amplitude.

**Click 3.** The curves belong to the example of the previous slide. The torque even becomes negative for a short time in each half period. The speed changes little, because 5 ms are too short for the inertia: with $J=0.002$ kg·m² the pulsation of the speed is about $\pm1.7$ rad/s, 1 % of the speed.

A motor with a run capacitor has a weaker backward field, so its torque pulsates less. This is why it is quieter.
