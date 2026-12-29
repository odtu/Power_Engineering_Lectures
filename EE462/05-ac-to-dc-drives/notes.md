## 2. Review
**Click 1.** One thyristor in series with a resistive load. The thyristor blocks until it gets a gate pulse at the angle $\alpha$, and it turns off when the current reaches zero at $\pi$.

**Click 2.** The average output voltage is

$$V_o=\frac{1}{2\pi}\int_\alpha^\pi\sqrt2V_s\sin\omega t\,d(\omega t)=\frac{\sqrt2V_s}{2\pi}(1+\cos\alpha)$$

For 230 V and $\alpha=60°$ this is 77.6 V. The angle changes the voltage from $0.45V_s$ to zero.

The circuit is a bad choice for a drive: one pulse per period gives a large ripple, and the supply current has a dc component, which saturates transformers.

## 3. 1-Ph AC Input DC Motor Drives
**Click 1.** Four thyristors in a bridge. $T_1$ and $T_2$ conduct together in one half cycle, $T_3$ and $T_4$ in the other. The dc current $I_d$ always leaves at the top. The bridge connects the source to the load directly or crossed.

The constant current source stands for a motor with a large inductance. This simplification keeps the current constant during the whole period, so there is always one pair that conducts.

A thyristor turns on with a gate pulse, but only if its voltage is positive. It turns off when the other pair takes over its current.

## 4. Single Phase Full-wave Rectifier
Upper part, the output voltage. Before $\alpha$ the pair 3, 4 still conducts, although the source voltage has already changed its sign. The current is constant and has no other path, so $v_d=-v_s$ is negative. At $\alpha$ the pair 1, 2 is fired and $v_d$ jumps to $+v_s$.

The hatched area $A_\alpha$ is the voltage-time area that is lost compared with a diode bridge.

Lower part: the source current is a square wave with amplitude $I_d$. It changes its sign at $\alpha$ and at $\pi+\alpha$, so it lags the voltage by $\alpha$. The numbers at the bottom name the conducting pair.

## 5. Single Phase Full-wave Rectifier
Average the voltage over one interval of length $\pi$, from $\alpha$ to $\pi+\alpha$:

$$\int_\alpha^{\pi+\alpha}\sin x\,dx=\cos\alpha-\cos(\pi+\alpha)=2\cos\alpha$$

**Click 1.** This gives $V_d=\dfrac{2\sqrt2}{\pi}V_s\cos\alpha$.

**Click 2.** The factor is 0.9. For 230 V and $\alpha=0$: 207 V. For $\alpha=60°$: 103.5 V.

The formula is valid only for continuous current. With a resistive load the negative parts are missing, and the result is $0.45V_s(1+\cos\alpha)$.

The figure shows the interval of the integral. The blue area is positive, the red area negative. Their difference divided by $\pi$ is the average, the dashed line. If $\alpha$ grows, the red area grows and the blue one becomes smaller. At 90° both are equal.

## 6. Single Phase Full-wave Rectifier
The curve is a cosine.

- **Below 90°:** $V_d>0$ and $I_d>0$. Power flows from the ac side to the dc side: rectifier.
- **At 90°:** the average is zero.
- **Above 90°:** $V_d<0$, but the current keeps its direction because of the thyristors. The power is negative and flows to the ac side: inverter.

Inverter operation needs a dc source that drives the current against $V_d$, for example a motor with reversed back emf. A passive load cannot do it.

In practice the angle stays below about 160°. The thyristors need the rest of the half cycle to turn off.

## 7. Firing Angle, live
Move the angle and watch three things.

- The conducting pair and the red current path change at $\alpha$ and $\pi+\alpha$. The direction through $I_d$ never changes.
- The violet area below the axis grows with $\alpha$. At 90° both areas are equal and $V_d=0$. Above 90° the average is negative.
- The supply current is always a square wave of the same height. It only moves to the right. At 90° it is a quarter period behind the voltage: the converter takes only reactive power from the grid.

The active power is $V_dI_d$, so a drive at low speed has a poor displacement factor $\cos\alpha$.

## 8. Single Phase Full-wave Rectifier
A square wave of height $I_d$ contains only odd harmonics, and their amplitude falls as $1/h$:

$$I_{s1}=\frac{2\sqrt2}{\pi}I_d=0.9\,I_d,\qquad I_{sh}=\frac{I_{s1}}{h},\quad h=3,5,7,\ldots$$

The third harmonic is 33 % and the total distortion (THD) is 48 %.

The fundamental lags by $\phi_1=\alpha$. The power factor has two parts, distortion and displacement:

$$PF=\frac{I_{s1}}{I_s}\cos\phi_1=0.9\cos\alpha$$

The angle moves the whole wave but does not change its shape, so the harmonic amplitudes do not depend on $\alpha$.

## 9. Single Phase Full-wave Rectifier
Every real supply has an inductance $L_s$, from the transformer and the lines. The current through it cannot jump from $-I_d$ to $+I_d$.

After the pair 1, 2 is fired, the pair 3, 4 still carries a part of the current. All four thyristors conduct, the bridge shorts the source through $L_s$, and $v_d=0$. The source voltage appears across $L_s$ and changes its current. The time until the current has moved completely is the commutation interval $u$.

## 10. Single Phase Full-wave Rectifier
During $u$ the source voltage lies across $L_s$:

$$\int_\alpha^{\alpha+u}\sqrt2V_s\sin\omega t\,d(\omega t)=\omega L_s\cdot2I_d$$

The left side is the area $A_u$. This gives the commutation angle:

$$\cos(\alpha+u)=\cos\alpha-\frac{2\omega L_sI_d}{\sqrt2V_s}$$

The output loses this area twice per period, so the average voltage falls by $\dfrac{2\omega L_sI_d}{\pi}$.

The upper plot shows the current with slopes instead of steps. Its fundamental lags by about $\alpha+u/2$. The edges are softer, so the high harmonics are smaller.

## 11. Commutation: How Long Does It Take?
The figure enlarges the first 80 degrees of the period.

**Click 1.** After the firing of $T_1$ and $T_2$ the old pair still conducts. The bridge is a short circuit, and the whole source voltage lies across $L_s$. It raises the source current from $-I_d$ to $+I_d$. The sum of the currents in both pairs stays $I_d$ all the time.

**Click 2.** Integrate both sides over the interval $u$. The left side is the green area $A_u$, the right side the change of the current by $2I_d$. The equation gives $u$.

**Click 3.** The area is missing in the output voltage, once in each half period of length $\pi$. The loss of voltage does not depend on $\alpha$, only the time does.

**Click 4.** Check: $\cos30°-2\cdot0.628\cdot50/325=0.673$, so $\alpha+u=47.7°$. The voltage falls by 11 %. This is a large value for a weak supply. With a strong grid $u$ is a few degrees.

The load current is assumed constant during $u$, and the resistance of the supply is neglected.

## 12. Commutation of a Bridge, live
This page shows the commutation of a diode bridge. It is the case $\alpha=0$ of our circuit, and the mechanism is the same.

- During the overlap all four diodes conduct (purple). The output voltage is zero, and the whole source voltage turns the current of $L_s$ around. The purple area is missing in $v_d$.
- Set $L_s=0$. The current is an ideal square wave and $u=0$.
- Increase $L_s$ or $I_d$. The overlap becomes longer, the purple area grows, and the average voltage falls.
- Open *More* and choose *Harmonics*. More inductance gives a smoother current and a lower THD.

With 5 mH and 20 A: $u=36.2°$ and 20 V are lost.

With thyristors and $\alpha$ near 90°, $u$ is smaller for the same current, because the commutating voltage $v_s$ is higher at this instant.

## 13. Application as a DC Motor Drive
The constant current source is now replaced by a real motor: inductance $L_d$, a small resistance $r_d$ and the back emf $E_d$.

The current is no longer constant. It rises when $v_d>E_d$ and falls when $v_d<E_d$. In steady state the average voltage of $L_d$ is zero, therefore

$$V_d=E_d+r_dI_d\approx E_d$$

The firing angle sets $V_d$ and by this the speed. The load torque sets the current.

## 14. Application as a DC Motor Drive
**Click 1.** Try the plot yourself: first $v_s$, then the firing angle, then $v_d$, then the current from $L_d\,di_d/dt=v_d-E_d$.

- Before $\alpha$: the old pair conducts and $v_d$ is negative. The current falls.
- During $u$: $v_d=0$.
- After $\alpha+u$: $v_d$ follows the source voltage, slightly reduced by the voltage of $L_s$. The current rises as long as $v_d>E_d$. Its maximum is at the crossing of $v_d$ and $E_d$.

The current has its minimum just after the commutation. It stays above zero, so the conduction is continuous.

## 15. Application as a DC Motor Drive
The formula has two terms. The first is the ideal voltage. The second is the loss from the commutation, $\dfrac{2}{\pi}\omega L_sI_d$.

The current is not constant, so which value belongs in the formula? The commutation takes place where the current has its minimum, therefore $I_{d(min)}$.

Example: 230 V, $\alpha=45°$, $L_s=1$ mH, $I_{d(min)}=20$ A, 50 Hz. $V_d\approx0.9\cdot230\cdot0.707-\dfrac2\pi\cdot0.314\cdot20=146.4-4.0=142.4$ V.

The second term acts like a resistance, so the speed falls a little with the load. But it makes no loss.

The figure shows the drive as a circuit for average values. The purple resistance represents the commutation. It reduces the voltage like a real resistor but is not hot: the energy goes back and forth in $L_s$ and is not lost. Only $r_d$ produces heat.

## 16. Application as a DC Motor Drive
At light load the average current is small and the current reaches zero before the next firing.

- During the gap no thyristor conducts. The motor terminals show $v_d=E_d$, not zero.
- At $\alpha$ the next pair is fired. This works only if $v_s>E_d$ at this instant, otherwise the thyristor stays off.
- There is no commutation interval, because the other pair has already turned off.

The average voltage is now higher than $0.9V_s\cos\alpha$, so the speed at light load rises. The simple formula is not valid. A larger $L_d$ moves the limit to smaller currents.

## 17. Light Load: the Speed Rises
The previous slide shows the waveforms of the discontinuous mode. This one shows what the motor does.

**Click 1.** The formula follows from $L_d\,di_d/dt=v_d-E_d$ with $E_d=\frac{2\sqrt2}{\pi}V_s\cos\alpha$, integrated from $\alpha$ with zero initial current and averaged over half a period. The current limit is proportional to $\sin\alpha$, so it is highest near 90°, at low speed.

**Click 2.** To the right of the boundary the curves are horizontal: the speed is set by the firing angle alone.

**Click 3.** To the left the back emf rises steeply towards the peak value of the source voltage, 325 V. An unloaded motor with $\alpha=60°$ would run at three times the expected speed. A speed controller prevents this, but it must move the firing angle very far for a small change of the load.

A three-phase bridge has six pulses with a much smaller voltage ripple. With the same inductance and a 400 V supply its boundary lies at only a quarter of these currents. The curves are calculated without resistance and without commutation.

## 18. 3-Phase Thyristor Rectifiers
Six thyristors in three legs. The upper group $T_1,T_3,T_5$ connects one phase to the point $P$, the lower group $T_4,T_6,T_2$ connects one phase to $N$. At every moment one thyristor of each group conducts.

The numbers give the firing order. Every 60° the next one fires: 1, 2, 3, 4, 5, 6. Each thyristor conducts for 120°.

The thyristors that conduct together have neighbouring numbers, for example 6 and 1, then 1 and 2. When a pair starts from zero current, both need a gate pulse at the same time. Therefore the drive sends either one long pulse or two short ones 60° apart.

## 19. 3-Phase Thyristor Rectifiers
The same circuit in another drawing. It shows the two groups clearly.

- **Upper group, common cathode:** with diodes, the phase with the highest voltage would conduct.
- **Lower group, common anode:** with diodes, the phase with the lowest voltage would conduct.

So the bridge consists of two half-wave rectifiers in series, one for the positive and one for the negative side. The output is $v_d=v_{Pn}-v_{Nn}$. The neutral point carries no current.

## 20. 3-Phase Thyristor Rectifiers
With $\alpha=0$ the thyristors behave like diodes. The axes are prepared: the angle starts at the crossing of $v_{cn}$ and $v_{an}$. A way to draw the waveforms:

1. Mark the highest of the three phase voltages at each instant. This is $v_{Pn}$.
2. Mark the lowest one. This is $v_{Nn}$.
3. The distance between both is $v_d$. Draw it in the second plot. It has six pulses per period and touches $\sqrt2V_{l-l}$ at every peak.
4. Phase $a$ carries $+I_d$ while it is the highest, 120° long, $-I_d$ while it is the lowest, and zero in between. Draw it in the third plot.

The angle $\alpha$ is counted from the crossing of two phase voltages, the natural firing point, and not from the zero crossing of a phase. This is the most common mistake. The next slide shows the solution.

## 21. 3-Phase Thyristor Rectifiers
**(a)** $\alpha=0$: the thick lines are the envelopes, their distance is $v_d$.

**(b)** Firing is delayed by $\alpha$. The old phase stays connected after the natural point, although another phase is already higher. The hatched area $A_\alpha$ is the loss for one interval of 60°.

**(c)** The current of phase $a$. The blocks are still 120° long. They only move by $\alpha$.

**(d)** The output voltage consists of pieces of the line voltages: $v_{ab}$, $v_{ac}$, $v_{bc}$, $v_{ba}$, $v_{ca}$, $v_{cb}$, each for 60°.

The loss of average voltage is $A_\alpha$ divided by $\pi/3$.

## 22. 3-Phase Thyristor Rectifiers
The output is always one of the line voltages, namely the largest one. In the interval of 60° around its peak, $v_d=\sqrt2V_{ll}\cos x$ with $x$ from $-30°$ to $+30°$.

So $v_d$ moves only between $\sqrt2V_{ll}$ and $\sqrt2V_{ll}\cos30°=1.22V_{ll}$. The ripple is small and has six times the line frequency, 300 Hz at 50 Hz. This is much better than the single-phase bridge, whose voltage falls to zero.

The next slide calculates the average.

## 23. 3-Phase Thyristor Rectifiers
Average over one interval of 60°:

$$V_{do}=\frac{1}{\pi/3}\int_{-\pi/6}^{\pi/6}\sqrt2V_{ll}\cos x\,dx=\frac{3\sqrt2}{\pi}V_{ll}=1.35V_{ll}$$

For 400 V this is 540 V.

**Click 1.** With the delay the interval shifts to $-\pi/6+\alpha\ldots\pi/6+\alpha$, and the integral gives the factor $\cos\alpha$. For $\alpha=60°$: 270 V.

$V_{ll}$ is the rms line-to-line voltage. The formula is valid for continuous current and without source inductance.

## 24. Average Voltage: Derivation
**Click 1.** Each thyristor pair conducts for 60°, and one line voltage appears at the output. Without delay the window lies symmetrically around the peak. The average over the window is the area divided by $\pi/3$. $\sin(\pi/6)-\sin(-\pi/6)=1$, so only the factor $3\sqrt2/\pi=1.35$ remains.

**Click 2.** The firing delay moves the window to the right on the same cosine. The difference of the two sines is $2\cos\alpha\sin(\pi/6)=\cos\alpha$.

**Click 3.** The lower plot is drawn for this case. The window moves down the slope, the ripple grows, and the average falls. From $\alpha=60°$ the end of the window reaches the zero line.

The derivation assumes that the pair conducts for the whole interval, that is continuous current, and no commutation interval.

## 25. Output Voltage vs. Firing Angle
$\alpha=0$: the thyristors work like diodes. The output is the envelope of the six line voltages and $V_d=1.35V_{ll}$, the maximum.

The shaded area $A$ is one interval of 60°. Its area divided by $\pi/3$ is the average, the dashed line. The next slides show how this area changes with the angle.

## 26. Output Voltage vs. Firing Angle
$\alpha=30°$: each piece starts 30° later, exactly at the peak of the line voltage, and falls from there. $V_d=1.35\cos30°\,V_{ll}=1.17V_{ll}$.

The steps at the firing instants are now visible. The ripple is larger than at $\alpha=0$. The instantaneous voltage is still positive everywhere.

## 27. Output Voltage vs. Firing Angle
$\alpha=60°$: the voltage just touches zero at the end of each interval. $V_d=1.35\cos60°\,V_{ll}=0.675V_{ll}$, half of the maximum.

This is a limit. With a resistive load the current is continuous up to 60°. Above it the voltage would become negative, and a resistive load would interrupt the current.

## 28. Output Voltage vs. Firing Angle
$\alpha=90°$: each interval has a positive and a negative part of equal area. The average is **zero**, but the ripple is at its maximum.

A motor drive uses this angle at standstill. The inductance must carry the current through the negative parts. The converter takes full current from the grid, but only reactive power.

## 29. Output Voltage vs. Firing Angle
$\alpha=120°$: the voltage is negative during the whole interval. $V_d=-0.675V_{ll}$.

The current still flows in the same direction, so the power $V_dI_d$ is negative and flows from the dc side to the grid. This is inverter operation. It needs a source on the dc side: a motor with a negative back emf.

## 30. Output Voltage vs. Firing Angle
$\alpha=150°$: $V_d=-1.17V_{ll}$. The waveform is the one of $\alpha=30°$, mirrored and reversed in time.

This is close to the practical limit. The rest of the 180° is needed for the commutation angle $u$ and for the turn-off time of the thyristor. Typical limits are 150° to 165°.

## 31. Output Voltage vs. Firing Angle
$\alpha=180°$: the theoretical limit, $V_d=-1.35V_{ll}$.

It cannot be reached. The commutation needs a positive voltage from the outgoing to the incoming phase, and this voltage is zero at 180° and has the wrong sign after it. The old thyristor would keep the current, and the dc voltage would become positive while the motor still drives the current. This fault is the commutation failure (shoot-through) and leads to a very large current.

## 32. Inverter Mode: How Close to 180°?
The blue curve is the voltage that drives the current from the old thyristor to the new one. It is positive only until 180°.

**Click 1.** Firing at $\alpha$ starts the commutation, which takes the angle $u$ (green). From then on the voltage lies in reverse direction across the old thyristor (orange). During this angle $\gamma$, the extinction angle, the stored charge must disappear. $t_q$ is the turn-off time in the data sheet. If the voltage changes its sign too early, the old thyristor conducts again.

**Click 2.** The angle $u$ follows from $\cos(\alpha+u)=\cos\alpha-2\omega L_sI_d/(\sqrt2V_{l-l})$.

**Click 3.** With $\alpha=150°$ the commutation is just possible up to $I_d=(1-\cos30°)\sqrt2V_{l-l}/(2\omega L_s)=241$ A. A short circuit in the neighbourhood lowers the grid voltage and has the same effect. If the commutation fails, the grid voltage and the back emf act in the same direction and drive a very large dc current. Only fuses or a fast breaker can interrupt it. The control therefore limits $\alpha$ to about 150°, and lowers the limit when the current is high.

## 33. Three-Phase Firing Angle, live
Go slowly from 0° to 175° and watch $V_d$, the dashed green line.

- Every 60° one thyristor hands over to the next. Follow the order 1, 2, 3, 4, 5, 6.
- Look for the angle at which the voltage first becomes negative for a moment: 60°.
- At 90° the areas cancel.
- The current of phase $a$ keeps its shape and moves to the right by $\alpha$.

Switch to the single-phase supply for comparison. It has two pulses per period instead of six, so it needs a larger inductance for the same current ripple.

## 34. Input Current Waveform
The phase current has blocks of 120° with gaps of 60° between them. This gap removes the third harmonic and all its multiples. The remaining orders are $h=6k\pm1$: 5, 7, 11, 13, and so on, with the amplitude $1/h$.

$$I_{a1}=\frac{\sqrt6}{\pi}I_d=0.78I_d,\qquad THD=31\,\%$$

The single-phase bridge has 48 % and a strong third harmonic, which adds up in the neutral conductor.

The fundamental lags by $\phi_1=\alpha$. The power factor is $0.955\cos\alpha$.

## 35. Slow Motor, Poor Power Factor
All curves are for constant torque, that is constant $I_d$.

**Click 1.** The fundamental of the phase current is $0.78\,I_d$ at every speed, and its angle is $\alpha$. The apparent power of the fundamental is always $V_{do}I_d$. At high speed most of it is active power, at low speed most of it is reactive power. The speed is proportional to $V_d$ and therefore to $\cos\alpha$. The factor 0.955 is the distortion factor of the 120° blocks.

**Click 2.** $\cos\alpha=0.25$, so $\sin\alpha=0.97$. The grid carries the full current of 78 A per phase, although the motor delivers only a quarter of its power.

**Click 3.** A diode rectifier always conducts at $\alpha=0$. The chopper reduces the voltage and takes less dc current from the link: $P=V_{do}I_{link}$. The dashed line assumes a smooth link current.

Large rolling mills and mine hoists with thyristor drives therefore needed switched capacitors and filters at their busbar. Today the same drives often use transistor converters. The voltage drop $r_dI_d$ and the commutation are neglected.

## 36. Effect of Supply Reactance
**Click 1.** The source inductance loses voltage in each commutation. The current moves by $2I_a$ twice per period in the single-phase bridge:

$$\Delta V_d=\frac{2\omega L_s}{\pi}I_a$$

**Click 2.** In the three-phase bridge the current moves by $I_a$ six times per period. Two phases share the short circuit, so the lost area is $\omega L_sI_a$, and dividing by $\pi/3$ gives $\dfrac{3\omega L_s}{\pi}I_a$.

**Click 3.** Example: 400 V, $\alpha=30°$, $L_s=0.5$ mH, 100 A, 50 Hz: $V_d=467.8-15.0\approx453$ V.

The term looks like a resistor but makes no heat. It also distorts the grid voltage: the notches disturb other loads at the same connection.

The figure shows the upper group while the current moves from phase $c$ to phase $a$. During $u$ both phases are connected to the terminal $P$. The voltage $v_a-v_c$ divides equally over the two inductances, so the terminal lies exactly in the middle between both phase voltages. The green area is the voltage lost at the output, $\omega L_sI_a$ for each commutation. The angle $u$ is drawn larger than usual, 20°.

## 37. Commutation Notches in the Grid Voltage
The output voltage is not the only one that suffers. The commutation also cuts pieces out of the ac voltage, and these are called notches.

**Click 1.** During $u$ the line voltage between the two commutating phases is zero at the thyristors. The voltage-time area that is missing there moves the current by $I_d$ in both phases, so it is $2L_sI_d$.

**Click 2.** At the point of common coupling (PCC), where other loads are connected, the voltage is not zero. The grid inductance and the reactor in front of the bridge form a divider. The larger the reactor, the smaller the notch. A reactor of about 2 to 4 % is therefore standard in front of thyristor drives.

**Click 3.** In the figure the two deep notches per period belong to the commutations between $a$ and $b$. The four small ones belong to the commutations with phase $c$, which move only one of the two potentials.

Why it matters: a clock or a controller that counts the zero crossings of the voltage can make mistakes, the steep edges excite resonances in cables and capacitors, and the drive disturbs its own firing control. Near $\alpha=90°$ the notches are deepest. The price of the reactor is a larger $u$ and a larger voltage drop.

## 38. Applications as DC Motor Drives
The three-phase bridge with a dc motor as load. $L_s$ is the inductance of the supply, $r_d$, $L_d$ and $E_d$ belong to the motor.

$$V_d=1.35V_{ll}\cos\alpha-\frac{3\omega L_s}{\pi}I_d=E_d+r_dI_d$$

This one equation contains the whole steady state of the drive. The firing angle controls the voltage and by this the speed. The current follows from the torque.

With six pulses per period the inductance of the motor is often enough, and no extra coil is needed.

## 39. Applications as DC Motor Drives
The upper curve is the output voltage, the dashed line the back emf. At each firing there is a step in the middle: during the commutation the voltage is the mean value of the outgoing and the incoming line voltage.

The lower curves are the voltage and the current of phase $a$. The current has the 120° blocks, but the edges have slopes from $L_s$, and the top follows the ripple of $i_d$. The dip in the middle is the instant when the lower thyristor of another phase takes over.

The conduction is continuous: $i_d$ never reaches zero.

## 40. Applications as DC Motor Drives
At light load the current falls to zero six times per period. In the gaps no thyristor conducts, and the output shows $E_d$.

- The average voltage is higher than the formula gives, so the speed rises at light load.
- The gain of the converter becomes smaller. A current controller tuned for continuous operation reacts slowly here. Good drives detect this mode and change the controller.
- There is no commutation interval, since the current starts from zero.

The gaps are short because the pulses come every 60°. The discontinuous range is therefore much smaller than in the single-phase bridge.

## 41. Applications as DC Motor Drives
**Click 1.** The curve shows the dc current for a step of the firing angle from 0° to 45°. The smooth line $\hat i_d$ is the average model, the other line the real current with its ripple.

The average falls from about 550 A to 390 A, because $550\cdot\cos45°=389$.

- **Pros:** simple and robust, very high power, low conduction loss, natural commutation, power can return to the grid.
- **Cons:** poor power factor at low speed, current harmonics at the grid, ripple with 300 Hz, and a slow response. After a firing the converter cannot react until the next one, up to 3.3 ms later.

The ripple is larger at 45° than at 0°, as the voltage curves before have shown.

## 42. Thyristor Bridge or Diode Bridge with Chopper?
This picture answers the question "Pros and cons?" of the previous slide. The same hoist motor hangs on both converters. The torque is constant, so the average motor current is always 50 A. The slider sets the speed, negative values lower the load.

**Voltage and ripple.** Both converters give the same average voltage, the green line. The thyristor bridge makes it from pieces of the line voltage, six per period. The chopper makes it from short pulses, here with 2 kHz. With the same inductance of 10 mH the ripple at 40 % speed is about three times smaller.

**Reaction time.** The purple mark is the time between two corrections. The thyristor bridge can change its voltage only at the next firing, up to 3.3 ms later. The chopper can do it in the next pulse, after 0.5 ms or less.

**Line current.** At low speed the thyristor bridge needs a firing angle near 90°. Its line current keeps the full height and moves away from the phase voltage: $PF\approx0.955\cos\alpha$. The current of the diode bridge stays in phase and becomes smaller with the power. The line current is drawn as a block, because a large choke in the dc link is assumed.

**Lowering the load.** Move the slider below zero. The load drives the motor.

- The thyristor bridge works with $\alpha>90°$. The voltage becomes negative, the current keeps its direction, and the power returns to the mains.
- The diodes cannot carry current back. The dc voltage rises until the brake chopper switches on, here at 700 V, and the resistor turns the energy into heat.

Thyristors exist for several kilovolts and kiloamperes and survive high surge currents. This is why the largest dc drives are still built with them. Servo drives need the fast reaction and use the chopper.

## 43. Applications as DC Motor Drives
The thyristors allow the current in only one direction, so $I_d\ge0$. The voltage can have both signs, through $\alpha$. This gives **two quadrants**, I and IV.

- Quadrant I: $V_d>0$, $I_d>0$, $\alpha<90°$. Forward motoring.
- Quadrant IV: $V_d<0$, $I_d>0$, $\alpha>90°$. The motor turns backwards and brakes.

Forward braking (quadrant II) needs a negative current and is not possible with one bridge and a constant field.

## 44. Applications as DC Motor Drives
**Forward motoring:** speed and torque are positive. The bridge is a rectifier.

**Reverse braking:** the back emf is negative, because the motor turns backwards. The current and the torque are still positive, so the torque acts against the rotation. The bridge is an inverter and returns energy to the grid.

A hoist is the best example. Lifting is quadrant I. When the load goes down, it turns the motor backwards, and the torque still points upwards: quadrant IV. A hoist therefore needs only one bridge.

The figure shows both modes in the plane of voltage and current. The thyristors block negative current, so the left half is not reachable. In the lower right quadrant the voltage is negative and the current positive: the power flows from the motor to the grid.

## 45. Applications as DC Motor Drives
**Click 1.** Contactors reverse the armature connection.

- $M_1$ and $M_2$ closed: the left terminal of the motor is connected to $+$. Forward.
- $R_1$ and $R_2$ closed: the terminals are exchanged. Reverse.

To brake, first bring the current to zero with the firing angle, open $M_1M_2$, close $R_1R_2$ and set $\alpha>90°$. The bridge now sees a reversed back emf and works as an inverter.

The contactors must switch without current, and the changeover takes some tenths of a second without torque. This is acceptable for rare reversals. Reversing the field is another cheap way, but the field time constant makes it slow.

## 46. Applications as DC Motor Drives
Two complete bridges in antiparallel. $conv_1$ carries the positive motor current, $conv_2$ the negative one. Each bridge covers two quadrants, together they cover all four.

- **Without circulating current:** only one bridge gets firing pulses. After the current has reached zero there is a pause of a few milliseconds, then the other bridge starts. This is the usual solution.
- **With circulating current:** both bridges work with $\alpha_1+\alpha_2=180°$, so their average voltages are equal. The reversal has no pause, but reactors must limit the current between the bridges.

Both bridges must never conduct without control at the same time, because this would short the supply. The drive reverses its torque in milliseconds and has no moving contacts.

## 47. Circulating Current
**Click 1.** The second bridge is connected in the opposite direction, so its voltage counts negative. With $\alpha_1+\alpha_2=180°$ no dc voltage drives a current around the two bridges. If the sum were smaller than 180°, a dc current limited only by small resistances would flow.

**Click 2.** The two output voltages have different shapes, although their averages are equal ($v'_{d2}$ is the voltage of the second bridge, counted in the direction of the first). The difference is an ac voltage with 300 Hz. In the figure it is almost a sawtooth between $+490$ V and $-490$ V.

**Click 3.** The thyristors let the circulating current flow in only one direction, so it consists of positive arches that just touch zero. With 5 mH they have a peak of 84 A.

The advantage: both bridges always carry current, there is no discontinuous mode, and the motor current can pass through zero without a pause. The price: reactors, extra losses and a worse power factor. Most drives therefore work without circulating current and accept a pause of some milliseconds. With other angles the peak changes; the largest value, 97 A, occurs at 90°, when the motor stands still.
