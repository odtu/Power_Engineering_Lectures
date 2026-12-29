## 2. Review
Each phase has one diode, all cathodes are joined, and the load returns to the neutral. Only the diode on the highest phase voltage conducts. It lifts the common cathode to that voltage and reverse biases all the others. With $m$ phases each diode conducts for $2\pi/m$.

This rule stays the same in the controlled rectifier, with one change: a thyristor also waits for its gate pulse.

## 3. Review
With three phases the output follows the upper envelope of the phase voltages. The current moves to the next diode where two phase voltages cross, 30° after the zero crossing of the incoming phase. Each diode conducts for 120°, and the output has three pulses per period.

Remember these crossing points. They are the natural commutation points, and the firing angle of a thyristor is measured from them.

## 4. Review
Average one pulse of 120°, from 30° to 150° of the phase voltage:
$$V_{dc}=\frac{3}{2\pi}\int_{\pi/6}^{5\pi/6}\sqrt{2}V_{ph}\sin\theta\,d\theta=\frac{3\sqrt{6}}{2\pi}V_{ph}=1.17V_{ph}$$
With $V_{ll}=\sqrt{3}V_{ph}$ this is $0.675V_{ll}$. A 400 V system gives 270 V. Watch which rms voltage a problem gives: mixing phase and line voltage is the most common error in this chapter.

## 5. Half-bridge Thyristor Rectifier
Power thyristors for this kind of circuit come in modules. The silicon sits on an insulated metal base, so several modules can be screwed onto one common heat sink. Large screw terminals carry the main current, and small tabs connect gate and cathode for the control. A typical module holds two thyristors in series, which is one leg of a bridge.

## 6. Half-bridge Thyristor Rectifier
The circuit is the three-phase half-wave rectifier with thyristors $S_1$, $S_2$ and $S_3$. Each one connects its phase to the load, and the current returns through the neutral.

A thyristor is forward biased from the point where its phase voltage exceeds that of the phase that conducts. Fire it at the angle $\alpha$ after this point. The previous thyristor continues to conduct until then, and is turned off by the higher voltage of the new phase.

The line currents flow in one direction only, so they contain a dc component, which can saturate a supply transformer. This is why the full bridge is preferred.

## 7. Half-bridge Thyristor Rectifier
Delay the integration limits by $\alpha$:
$$V_{dc}=\frac{3}{2\pi}\int_{\pi/6+\alpha}^{5\pi/6+\alpha}\sqrt{2}V_{ph}\sin\theta\,d\theta=\frac{3\sqrt{6}}{2\pi}V_{ph}\cos\alpha$$
The formula assumes continuous load current. With a resistor the current becomes discontinuous for $\alpha>30°$, because the phase voltage reaches zero before the next thyristor is fired. The integral then ends at $\pi$.

## 8. Full-bridge Thyristor Rectifier
The bridge combines two half-wave groups. $T_1$, $T_3$ and $T_5$ connect the positive terminal P to a phase, $T_4$, $T_6$ and $T_2$ connect the negative terminal N. One thyristor of each group conducts at any time, and the two are never in the same leg, except during faults.

The numbers give the firing order: $T_1$, $T_2$, $T_3$, $T_4$, $T_5$, $T_6$, one every 60°. The conducting pairs are 1-2, 2-3, 3-4, 4-5, 5-6 and 6-1. The neutral carries no current and does not need to be connected.

## 9. Full-bridge Thyristor Rectifier
This is the same circuit, drawn as two half-wave rectifiers. The upper group makes $v_{Pn}$ from the phase voltages, the lower group makes $v_{Nn}$. The output is their difference:
$$v_d=v_{Pn}-v_{Nn}$$
Each group is a three-pulse rectifier. The two sets of pulses are shifted by 60°, so $v_d$ has six pulses per period.

At start-up no thyristor conducts, so two of them must be fired together. Real controllers give each thyristor a second pulse 60° after the first, or one long pulse.

## 10. Diode Rectifier (or alpha=0)
Compare the three plots. The top one shows the three phase voltages. The half-wave rectifier in the middle follows their upper envelope, with three pulses per period. The full bridge at the bottom gives the difference between the upper and the lower envelope, with six pulses. The ripple is smaller and its frequency is twice as high: 300 Hz in a 50 Hz grid. A filter for the bridge can therefore be much smaller.

## 11. Diode rectifier, live
Step $\omega t$ and find the pair that conducts: the upper diode of the highest phase and the lower diode of the lowest phase. The output is always the largest line-to-line voltage of the moment. Each diode conducts for 120°, and a new pair forms every 60°.

Then raise $L_s$ and see how the phase currents lose their vertical edges. The same effect returns later in this lecture for thyristors.

## 12. Full-bridge Thyristor Rectifier
The output of the bridge is always one of six line-to-line voltages: $v_{ab}$, $v_{ac}$, $v_{bc}$, $v_{ba}$, $v_{ca}$, $v_{cb}$. At $\alpha=0$ it is the largest of them, and each serves for 60° around its peak.

The first letter names the phase at the upper terminal, the second the phase at the lower terminal. From $v_{ab}$ to $v_{ac}$ only the lower thyristor changes, from $v_{ac}$ to $v_{bc}$ only the upper one. The average is $\frac{3\sqrt{2}}{\pi}V_{LL}=1.35V_{LL}$, 540 V for a 400 V grid.

## 13. Full-bridge Thyristor Rectifier
The two bars at the top show the conducting valves of the upper and the lower group. Each valve conducts for 120°, and the groups change over alternately, every 60°.

Below them are the potentials of the two dc terminals against the neutral. They follow the upper and the lower envelope of the phase voltages. The distance between the two curves is the dc voltage in the bottom plot. It has six pulses and a ripple of only 13 % of the peak.

## 14. Full-bridge Thyristor Rectifier
All six line-to-line voltages, 60° apart, with an amplitude of $\sqrt{2}V_{LL}$. The output always lies on one of these curves.

At $\alpha=0$ the output runs along the top. A delay $\alpha$ means: stay on the present curve for the angle $\alpha$ after the crossing with the next one, then jump up to it. Try to draw the output for 30° before you look at the next slide.

## 15. Full-bridge Thyristor Rectifier
The origin $\omega t=0$ is the crossing of $v_{an}$ and $v_{cn}$, the natural commutation point of $T_1$. Without delay $v_d$ would change here from $v_{cb}$ to $v_{ab}$. With the delay, $T_5$ and $T_6$ continue, and $v_d$ stays on the falling $v_{cb}$ until $T_1$ is fired at $\alpha$. Then it jumps to $v_{ab}$.

The area $A_\alpha$ between the two curves is the volt-second loss for each pulse of 60°. The dashed line is the average $V_{d\alpha}$.

## 16. Output Voltage vs. Firing Angle
At $\alpha=0$ the output follows the envelope of the line-to-line voltages. The shaded area $A$ covers one interval of 60°, and its mean height is $V_d$:
$$V_d=\frac{A}{\pi/3}=1.35V_{LL}$$
This is the diode rectifier and the highest possible voltage: 540 V with 400 V line-to-line. The next slides show the same picture for larger angles. Watch how the shaded strip moves to the right along the curve.

## 17. Output Voltage vs. Firing Angle
At $\alpha=30°$ the interval of 60° starts at the peak of the line-to-line voltage and lies completely on its falling side. The output jumps up at every firing and then slides down. The average is $\cos 30°=0.87$ of the maximum, 468 V in the 400 V example. The instantaneous voltage is still positive everywhere.

## 18. Output Voltage vs. Firing Angle
At $\alpha=60°$ each piece of the output ends exactly at zero. The average is half of the maximum, 270 V.

This is a border for resistive loads. Up to 60° the output is always positive and the current is continuous, also with a pure resistor. Beyond it, a resistor gives a discontinuous current. An inductive load keeps the current flowing, and $v_d$ becomes negative for a part of the time.

## 19. Output Voltage vs. Firing Angle
At $\alpha=90°$ the positive and the negative parts of each piece are equal, so the average is zero. The converter still conducts the full current. It takes energy from the grid and returns it within every 60°, so it draws only reactive power.

This is the border between rectifier and inverter. An inductive load without a source cannot go beyond it in steady state.

## 20. Output Voltage vs. Firing Angle
At $\alpha=120°$ the output is negative at every instant and just touches zero. The average is $\cos 120°=-0.5$ of the maximum, −270 V. The current still flows in the positive direction, so the power goes from the dc side to the grid. This works only if a source on the dc side drives the current.

## 21. Output Voltage vs. Firing Angle
At $\alpha=150°$ the average is −468 V, the mirror image of the case $\alpha=30°$. Compare the waveforms: rectifier operation at $\alpha$ and inverter operation at $180°-\alpha$ have the same shape, turned upside down. Practical inverters work near this angle, because a larger one leaves too little time for the commutation.

## 22. Output Voltage vs. Firing Angle
At $\alpha=180°$ the output would follow the lower envelope and give the full negative voltage, −540 V. This is a theoretical limit. The incoming thyristor has no forward voltage left at this point, so the current cannot commutate, and the outgoing one has no time to recover. A real converter needs $\alpha+u+\gamma=180°$ with a safe extinction angle $\gamma$.

## 23. Firing angle, live
The red path shows the two conducting thyristors and the phases that carry the current. Set $\alpha=0$ first and see that the curves $v_P$ and $v_N$ follow the envelopes. Increase $\alpha$ slowly:

- The steps in $v_d$ grow, and the average falls with $\cos\alpha$.
- The block of $i_a$ moves to the right by the same angle, so the current lags more.
- After 90° the average is negative and the bridge is an inverter.

Now add line inductance. Three thyristors conduct during the overlap, and notches appear in $v_P$ and $v_N$. Then set $\alpha=170°$: the commutation can no longer finish, and the page reports a failure.

## 24. Full-bridge Thyristor Rectifier
There are two ways to the result. Subtract the lost area from the diode case:
$$V_{d\alpha}=1.35V_{LL}-\frac{A_\alpha}{\pi/3},\qquad A_\alpha=\int_0^\alpha\sqrt{2}V_{LL}\sin\theta\,d\theta=\sqrt{2}V_{LL}(1-\cos\alpha)$$
The integrand is the difference $v_{ab}-v_{cb}=v_{ac}$, which is zero at $\omega t=0$. Or integrate $v_{ab}$ directly over its interval of 60°. Both give
$$V_{d\alpha}=\frac{3\sqrt{2}}{\pi}V_{LL}\cos\alpha=1.35V_{LL}\cos\alpha$$
The formula holds for continuous current and $L_s=0$.

## 25. Full-bridge Thyristor Rectifier
The upper plot shows the potentials of P and N. The current of phase a follows from the conducting thyristors:

- $T_1$ on for 120°: $i_a=+I_d$.
- Neither $T_1$ nor $T_4$ on for 60°: $i_a=0$.
- $T_4$ on for 120°: $i_a=-I_d$.
- Again 60° without current.

$T_1$ is fired at $\alpha$, so the whole current block starts at $\alpha$ and moves with it. Its shape does not change as long as $I_d$ is constant.

## 26. Current Waveform: No triple harmonics
The dashed curve is the fundamental $i_{a1}$. Without delay it is in phase with $v_{an}$, so with delay it lags by exactly $\phi_1=\alpha$.

The spectrum contains only the orders $h=6k\pm1$: 5, 7, 11, 13, 17, 19 and so on, with $I_{sh}/I_{s1}=1/h$. Even orders vanish because of the half-wave symmetry. Multiples of three vanish because they would be equal in all three phases, and without a neutral wire their sum must be zero.

The two links plot the first terms of both series. The single-phase square wave contains the third harmonic, the largest of all. The three-phase current does not, so its distortion is lower.

## 27. Current Waveform
Each small plot shows phase voltage, phase current and their phasors for one firing angle. The angle $\alpha$ starts at 30° of the phase voltage, the natural commutation point.

The length of the phasor $\mathbf{I}_{a1}$ never changes. It only turns clockwise by $\phi=\alpha$:

- Up to 90° it has a component along $\mathbf{V}_{an}$: active power flows to the dc side.
- At 90° the current is purely reactive.
- Beyond 90° the component is negative: active power flows to the grid.

In all cases the current lags, so the converter always draws reactive power, $Q_1=\sqrt{3}V_{LL}I_{s1}\sin\alpha$. The displacement factor is $\cos\alpha$.

## 28. Full-bridge Thyristor Rectifier
The values follow from the block shape with 120° conduction.

- Total rms: the current is $\pm I_d$ during two thirds of the period, so $I_s=\sqrt{2/3}\,I_d=0.816I_d$.
- Fundamental rms, from the Fourier series: $I_{s1}=\frac{\sqrt{6}}{\pi}I_d=0.78I_d$.
- $THD=\frac{\sqrt{I_s^2-I_{s1}^2}}{I_{s1}}=31.08\,\%$, against 48.4 % for the single-phase bridge.
- $PF=\frac{I_{s1}}{I_s}\cos\alpha=0.955\cos\alpha$.

None of the ratios except the last depends on $\alpha$.

## 29. Effect of Ls (Commutation)
Each phase now has an inductance $L_s$, from the grid, the transformer or a line reactor. The current of a phase can no longer jump between 0 and $I_d$. When $T_1$ is fired, $T_5$ still carries current. For a short time both conduct and connect phases a and c through the two inductances. The dc current moves from c to a in this time.

Only one group commutates at a time. The other group, here $T_6$, conducts without change. So three thyristors are on during the overlap, and the dc voltage does not fall to zero as in the single-phase bridge.

## 30. Effect of Ls (Commutation)
Derive the voltage during the overlap on the board. $T_1$ and $T_5$ both conduct, and the sum $i_a+i_c=I_d$ is constant, so $\frac{di_a}{dt}=-\frac{di_c}{dt}$. Then
$$v_{Pn}=v_{an}-L_s\frac{di_a}{dt}=v_{cn}-L_s\frac{di_c}{dt}$$
Add the two expressions, and the inductor terms cancel:
$$v_{Pn}=\frac{v_{an}+v_{cn}}{2}$$
The terminal lies half-way between the two phase voltages. Subtract them, and the driving voltage appears: $v_{an}-v_{cn}=2L_s\frac{di_a}{dt}$. The line-to-line voltage pushes the current from one phase to the other.

## 31. Commutation: alpha =0, L_s =0
This is the ideal case, for comparison with the next three slides. The blocks of the valve currents have vertical edges, and exactly two valves conduct at any time. The terminal voltages follow the envelopes of the phase voltages without a gap. The dc voltage in the bottom plot has six smooth pulses.

## 32. Commutation: alpha =0, L_s > 0
Now the valve currents have sloping edges, and neighbouring blocks overlap by $u=20°$. In this interval the terminal voltage lies half-way between the two phase voltages. A notch appears at every commutation, although $\alpha=0$.

The loss is small here, because the two phase voltages are almost equal near their crossing. The average falls to $\frac{1+\cos20°}{2}=0.97$ of the ideal value.

## 33. Commutation: alpha =20, L_s > 0
Both effects add. First the delay: the old valve stays on for 20° after the crossing. Then the overlap: for another 20° the voltage is the average of two phases. Only after 40° does the terminal reach the new phase voltage.

The voltage therefore jumps twice at each commutation, and the notch is deeper. The average is $\frac{\cos\alpha+\cos(\alpha+u)}{2}=0.85$ of the ideal diode value.

## 34. Commutation: alpha =40, L_s > 0
The driving line-to-line voltage is now much larger at the firing instant, so the current commutates faster. To keep the same $u=20°$ as before, the product $L_sI_d$ must be larger: about 1.5 times the value at $\alpha=20°$ and 4.4 times that at $\alpha=0$.

With fixed $L_s$ and $I_d$ the overlap is longest at $\alpha=0$ and shortest near 90°. After 90° it grows again. The average is $\frac{\cos40°+\cos60°}{2}=0.63$ of the ideal diode value.

## 35. Effect of Ls (Commutation)
The upper curve is $v_{Pn}$, the lower one $v_{Nn}$, and the numbers name the conducting thyristors. Take the commutation from 5 to 1. Up to $\alpha$ the terminal P follows $v_{cn}$. During $u$ it follows the average of $v_{an}$ and $v_{cn}$. After $\alpha+u$ it follows $v_{an}$.

The shaded area $A_u$ lies between $v_{an}$ and the actual curve. It is the voltage across $L_s$ of phase a.

The bottom plot shows the currents. $i_5$ falls from $I_d$ to zero, $i_1$ rises from zero to $I_d$, and their sum is $I_d$ at every instant.

## 36. Effect of Ls (Commutation)
The area is the voltage-time integral of $L_s$ in phase a while its current rises from 0 to $I_d$:
$$A_u=\int_\alpha^{\alpha+u}\omega L_s\frac{di_a}{d(\omega t)}\,d(\omega t)=\omega L_sI_d$$
In the single-phase bridge the current changes by $2I_d$, which explains the factor 2 there. Six commutations take place in each period, so divide by $\pi/3$ to get the drop $\frac{3\omega L_s}{\pi}I_d$.

The overlap follows from the same integral with the driving voltage $\sqrt{2}V_{LL}\sin\omega t$:
$$\cos(\alpha+u)=\cos\alpha-\frac{2\omega L_sI_d}{\sqrt{2}V_{LL}}$$

## 37. Effect of Ls (Commutation)
The converter looks like a dc source with an internal resistance: $\frac{2\omega L_s}{\pi}$ for one phase and $\frac{3\omega L_s}{\pi}$ for three phases. The resistance has no loss. The current $I_a$ is the armature current of the motor, the same quantity as $I_d$ before.

A numerical example: $V_{LL}=400$ V, 50 Hz, $L_s=1$ mH, $I_a=50$ A, $\alpha=30°$.

- Without $L_s$: $1.35\cdot400\cdot\cos30°=467.8$ V.
- Drop: $3\cdot314\cdot0.001\cdot50/\pi=15.0$ V, so $V_d=452.8$ V.
- $\cos(\alpha+u)=0.866-0.056=0.810$, so $u=5.9°$.

The overlap also makes notches in the line voltage at the converter terminals, which can disturb other loads on the same supply.

## 38. Inverter Mode of Operation
Each line belongs to one firing angle: $V_d=1.35V_{LL}\cos\alpha-\frac{3\omega L_s}{\pi}I_d$. The lines are parallel and fall gently, because the drop depends on the current only. The dashed parts near $I_d=0$ mark the region where the current is discontinuous and the formula no longer applies.

Above the axis the converter is a rectifier, below it an inverter. $\alpha_3=90°$ starts at the origin. A dc machine can work in both quadrants: with its emf positive it is a motor, with the emf reversed relative to the converter it is a generator, and its energy returns to the grid. The current, and with it the torque, keeps its sign.

In the inverter keep $\gamma=180°-(\alpha+u)$ above the recovery time of the thyristors.

## 39. How can you obtain four-quadrant operation?
One converter gives $I_d$ in one direction only. To reverse the torque without reversing the field or changing the connections, add a second converter in antiparallel.

- conv$_1$ supplies positive armature current: forward motoring with $\alpha_1<90°$, and with $\alpha_1>90°$ braking in the reverse direction.
- conv$_2$ supplies negative current: reverse motoring and forward braking.

Example: the motor runs forward and must stop quickly. Block conv$_1$, wait until its current is zero, and then start conv$_2$ as an inverter. The current reverses, the machine brakes, and its kinetic energy flows into the grid.

## 40. How can you obtain four-quadrant operation?
In detail this needs twelve thyristors. The positive converter drives the current downwards through the armature, the negative converter upwards. The inductor smooths the current.

The two converters must never short the supply through each other. There are two methods:

- **Without circulating current:** only one converter receives gate pulses. After its current has reached zero, a short pause follows before the other one starts. This is simple and the most common method.
- **With circulating current:** both work at the same time with $\alpha_1+\alpha_2=180°$, so their average voltages are equal. The instantaneous voltages differ, so reactors must limit the current between them. The reversal is faster, but the cost and the losses are higher.
