## 2. Thyristor Rectifiers
A diode rectifier gives a fixed output voltage. Replace the diodes by thyristors and the start of conduction can be delayed, so the average output voltage becomes adjustable.

The applications have three things in common: high power, a dc side that needs a variable voltage, and an ac grid that turns the thyristors off without extra circuits. Thyristors block several kilovolts, carry thousands of amperes and have a low on-state voltage. This is why classic HVDC links, large dc drives, traction substations and welding or heating supplies use them.

## 3. Thyristor Rectifiers
The box stands for any thyristor converter with one or three phases on the ac side. The current $I_d$ can flow in one direction only, because thyristors do not conduct backwards. The voltage $V_d$ can have either sign, because the control decides which part of the ac voltage reaches the output.

These two facts define the behaviour of all circuits in this lecture.

## 4. Thyristor Rectifiers
The converter works in two quadrants. $I_d$ is always positive.

- $V_d>0$ (quadrant 1): power flows from ac to dc. This is rectification.
- $V_d<0$ (quadrant 4): power flows from dc to ac. This is inversion.

The horizontal borders come from the circuit and the ac voltage: the average output cannot exceed that of a diode rectifier. The vertical border is the current rating of the thyristors. To reverse the current as well, connect a second converter in antiparallel.

## 5. Simple Circuits
A thyristor needs two conditions to turn on: a positive anode-cathode voltage and a gate pulse. After that the gate has no influence. The device turns off when its current falls to zero.

In the positive half cycle the thyristor blocks until the gate pulse arrives at $\omega t=\alpha$. Then $v_d=v_s$ and $i=v_s/R$. With a resistor the current has the shape of the voltage, so it reaches zero at $\pi$ and the thyristor turns off. It blocks during the negative half cycle.

## 6. Simple Circuits
The thick line is $v_d$. It is zero up to $\alpha$, follows $v_s$ from $\alpha$ to $\pi$ and is zero again in the negative half cycle. The current is $v_d/R$. The gate pulse at $\alpha$ is short, because the thyristor latches.

The average is
$$V_d=\frac{1}{2\pi}\int_\alpha^{\pi}\sqrt{2}V_s\sin\omega t\,d(\omega t)=\frac{\sqrt{2}V_s}{2\pi}(1+\cos\alpha)$$
It falls from $0.45V_s$ at $\alpha=0$ to zero at $\alpha=180°$.

## 7. Simple Circuits
An inductor in series changes two things. The current cannot jump at $\alpha$, so it rises from zero. It also cannot stop at $\pi$, because the inductor still holds energy. The thyristor conducts until the current is zero, and while it conducts, $v_d=v_s$, also when $v_s$ is negative. Expect a piece of negative voltage at the output.

## 8. Simple Circuits
The vertical distance between $v_d$ and $v_R$ is the inductor voltage $v_L$. While $v_d>v_R$ the current rises, and it peaks at $\theta_1$, where the curves cross and $v_L=0$. After $\theta_1$ the inductor voltage is negative and the current falls. It reaches zero at $\theta_2>\pi$.

In steady state the average inductor voltage is zero, because the current returns to the same value. Therefore area $A_1$ equals area $A_2$, which gives a graphical way to find $\theta_2$.

The negative part between $\pi$ and $\theta_2$ lowers the average voltage. The current is
$$i=\frac{\sqrt{2}V_s}{Z}\left[\sin(\omega t-\varphi)-\sin(\alpha-\varphi)\,e^{-(\omega t-\alpha)/\tan\varphi}\right],\qquad \tan\varphi=\frac{\omega L}{R}$$

## 9. Simple Circuits
The load is now a voltage $E_d$, such as a battery or the back emf of a dc motor, with an inductor in series. The thyristor is forward biased only when $v_s>E_d$. A gate pulse before this moment has no effect, unless it lasts long enough.

While the thyristor is off, no current flows, the inductor has no voltage, and the output terminals show $v_d=E_d$, not zero. This is the usual mistake in the sketch.

## 10. Load with DC Source
- $\theta_1$: $v_s$ exceeds $E_d$ and the thyristor becomes forward biased.
- $\theta_2$: the gate pulse arrives. $v_d$ jumps to $v_s$ and the current starts.
- $\theta_3$: $v_s$ falls to $E_d$, so $v_L=0$ and the current is at its peak.
- $\theta_4$: the current reaches zero, because area $A_2$ equals area $A_1$. The thyristor turns off and $v_d$ returns to $E_d$.

The lower curve is $v_{thy}=v_s-v_d$. It is $v_s-E_d$ while the device is off and zero while it conducts. The largest reverse voltage is $\sqrt{2}V_s+E_d$, higher than the peak of the supply. Choose the voltage rating accordingly.

## 11. Thyristor with RL load
The diode $D$ is across the load. As soon as $v_s$ becomes negative, $D$ turns on and holds $V_o$ at zero. It takes over the load current, the thyristor current falls to zero, and the supply voltage reverse biases the thyristor.

What changes:

- The negative part of $V_o$ disappears, so the average voltage and current rise.
- The load current continues in the loop $L$, $R$, $D$ and is smoother.
- The thyristor turns off at $\pi$ for any inductance.
- The output can no longer be negative, so the circuit cannot return energy to the supply.

## 12. Thyristor with freewheeling diode
From $\alpha$ to $\pi$ the thyristor conducts, $V_o=V_s$, and the voltage across the thyristor is zero. From $\pi$ the diode conducts and $V_o=0$. The thyristor then blocks the negative supply voltage.

In the lower plot, area A is the volt-second gain of the inductor, up to the peak of the current at $\theta_p$. Area B is its loss. The two are equal. After $\pi$ there is no source in the loop, so the current decays with the natural response $e^{-(\omega t-\pi)/\tan\varphi}$. If the time constant $L/R$ is large, the current does not reach zero before the next firing and conduction becomes continuous.

The average voltage is $\frac{\sqrt{2}V_s}{2\pi}(1+\cos\alpha)$, the same as for a pure resistor.

## 13. Single Phase Thyristor Rectifier
The full bridge uses both half cycles. The thyristors work in diagonal pairs. One pair connects the source to the load directly, the other pair with reversed polarity.

$L_s$ is the inductance of the grid and the transformer. $L_d$ smooths the dc current. We first set $L_s=0$ and take $L_d$ so large that $i_d$ is constant, and later remove both simplifications.

## 14. Single Phase Thyristor Rectifier
In the ideal circuit the load is a constant current source $I_d$. A current source needs a path at all times, so exactly one pair always conducts.

- $T_1$ and $T_2$ on: $v_d=v_s$ and $i_s=+I_d$.
- $T_3$ and $T_4$ on: $v_d=-v_s$ and $i_s=-I_d$.

The pair that conducts keeps conducting until the other pair is fired, even if $v_s$ changes its sign. With this rule you can draw the output for any firing angle.

## 15. It is identical to diode rectifier with alpha=0
The firing angle $\alpha$ is measured from the instant at which a diode in the same place would start to conduct. In the single-phase bridge this is the zero crossing of $v_s$. With $\alpha=0$ each pair is fired at this instant, so the bridge behaves as a diode bridge: $v_d=|v_s|$, and $i_s$ is a square wave in phase with $v_s$.

The average is $V_{do}=\frac{2\sqrt{2}}{\pi}V_s=0.9V_s$. For 230 V this is 207 V, the highest voltage the bridge can give.

## 16. What about with a large firing angle?
Between 0 and $\alpha$ the voltage $v_s$ is already positive, but $T_1$ and $T_2$ have no gate pulse. $T_3$ and $T_4$ still conduct $I_d$, so $v_d=-v_s$ is negative. At $\alpha$ the pulse arrives. $T_1$ and $T_2$ turn on, and the source voltage reverse biases $T_3$ and $T_4$ and turns them off. This is line commutation: the grid switches the thyristors off.

The area $A_\alpha$ between the curves for $\alpha=0$ and for the actual $\alpha$ is the voltage lost through the delay. The line current keeps its square shape and moves by the same angle $\alpha$.

## 17. Firing angle, live
Move $\alpha$ with a constant current and watch the average $V_d$, the dashed green line. It passes through zero at 90° and becomes negative beyond it.

Then select the R-L load. A negative average is now impossible, because the load has no source.

- With a small $\omega L/R$ the current becomes discontinuous and nothing conducts for a while.
- Increase $\omega L/R$ until $\tan^{-1}(\omega L/R)$ exceeds $\alpha$, and the current becomes continuous.
- Add the freewheeling diode: the negative parts of $v_d$ disappear, and $i_s$ is zero while the diode carries the load current.

## 18. How can you calculate the average voltage?
Integrate one pulse, from $\alpha$ to $\alpha+\pi$, and divide by its length:
$$V_{d\alpha}=\frac{1}{\pi}\int_\alpha^{\alpha+\pi}\sqrt{2}V_s\sin\omega t\,d(\omega t)=\frac{2\sqrt{2}}{\pi}V_s\cos\alpha=0.9V_s\cos\alpha$$
$V_s$ is the rms value of the source voltage.

- $\alpha=0$ gives the diode rectifier.
- $\alpha<90°$ gives a positive average.
- $\alpha>90°$ gives a negative average.

The formula holds only for continuous current, and without $L_s$. At $V_s=230$ V and $\alpha=45°$ the result is 146 V.

## 19. Operating Modes
The curve is $V_d/V_{do}=\cos\alpha$. From 0° to 90° the bridge is a rectifier. From 90° to 180° the average voltage is negative while the current keeps its direction, so the power reverses and the bridge is an inverter.

The curve is not linear: near 90° a small change of $\alpha$ changes the voltage a lot, near 0° hardly at all. Controllers often apply $\cos^{-1}$ to the reference to compensate for this. In practice 180° is not allowed, because the thyristors need some time to recover. The last slides explain this limit.

## 20. Power Flow
The dc current is constant, so it can leave the integral. The average of $p=v_dI_d$ is $V_dI_d$, which gives $P=0.9V_sI_d\cos\alpha$.

The bridge has no losses and stores no energy, so this is also the active power on the ac side. There $P=V_sI_{s1}\cos\phi_1$ with $I_{s1}=0.9I_d$ and $\phi_1=\alpha$, the same result. For $\alpha>90°$ the power is negative and flows into the grid.

## 21. Line Current
The current $i_s$ is a square wave of amplitude $I_d$, delayed by $\alpha$. Its harmonics do not depend on $\alpha$.

- The rms value is $I_s=I_d$ and the fundamental is $I_{s1}=\frac{2\sqrt{2}}{\pi}I_d=0.9I_d$.
- Only odd harmonics exist, with $I_{sh}=I_{s1}/h$: 33 %, 20 %, 14 % and so on.
- $THD=\sqrt{I_s^2-I_{s1}^2}/I_{s1}=48.4\,\%$.
- The fundamental lags $v_s$ by $\alpha$, so $DPF=\cos\alpha$.
- $PF=\frac{I_{s1}}{I_s}DPF=0.9\cos\alpha$.

At $\alpha=45°$ the power factor is only 0.64.

## 22. Real Power, Apparent Power
With a constant $I_d$ the current $I_s$ does not change with $\alpha$. The apparent power $S=V_sI_s$ and its fundamental part $S_1=V_sI_{s1}=0.9S$ are therefore horizontal lines.

- $P=S_1\cos\alpha$ falls and becomes negative after 90°.
- $Q_1=S_1\sin\alpha$ is always positive: the converter draws lagging reactive power as a rectifier and also as an inverter.

The reactive power has its maximum at 90°, where the active power is zero. Low voltage at full current is the worst case for the grid. The link opens a simulation of the circuit in which you can change the angle.

## 23. Single Phase Rectifier with Resistive Load
Replace the current source by a resistor. The load has no stored energy, so the current follows the voltage and falls to zero at every zero crossing of $v_s$. The conducting pair turns off there. Until the next pair is fired, no thyristor conducts and $v_o=0$. A negative output is impossible with this load.

## 24. Single Phase Rectifier with Resistive Load
From 0 to $\alpha$ the output is zero, and the dashed curve shows the part that is cut off. From $\alpha$ to $\pi$ the output equals $|v_s|$. The same pulse repeats after half a cycle, so the average over $\pi$ is enough. Integrate from $\alpha$ to $\pi$, not to $\alpha+\pi$ as before.

## 25. Single Phase Rectifier with Resistive Load
$$V_{d\alpha}=\frac{1}{\pi}\int_\alpha^\pi\sqrt{2}V_s\sin\omega t\,d(\omega t)=\frac{\sqrt{2}V_s}{\pi}(1+\cos\alpha)$$
The control range is 0 to 180°. Compare the two loads at $V_s=230$ V and $\alpha=60°$: the resistor receives 155 V, but with a constant current the average is 104 V. The difference is the negative part of the voltage that an inductive load adds.

## 26. Single Phase Rectifier with R-L Load (Continuous Current)
A real load, such as a field winding, has resistance and inductance. Whether the current is continuous depends on the load angle $\varphi=\tan^{-1}(\omega L/R)$ and on the firing angle:

- $\alpha<\varphi$: the current is still flowing when the next pair is fired, so it is continuous.
- $\alpha>\varphi$: it reaches zero before the next firing, so it is discontinuous.

## 27. Single Phase Rectifier with R-L Load (Continuous Current)
The output voltage has the same shape as with a constant current source: $v_o$ stays on the old half-wave into its negative part until the next pair is fired. The average is $0.9V_s\cos\alpha$.

The current has a ripple but never reaches zero. It falls until each firing instant and rises after it, with twice the supply frequency. The inductor has no average voltage, so the average current is
$$I_o=\frac{0.9V_s\cos\alpha}{R}$$

## 28. Single Phase Rectifier with R-L Load (Discontinuous Current)
The current starts from zero at $\alpha$ and returns to zero at the extinction angle $\beta$, which is later than $\pi$ but earlier than $\pi+\alpha$. Between $\beta$ and $\pi+\alpha$ nothing conducts and $v_o=0$.

$\beta$ follows from the condition $i(\beta)=0$:
$$\sin(\beta-\varphi)=\sin(\alpha-\varphi)\,e^{-(\beta-\alpha)/\tan\varphi}$$
Solve it numerically. The average voltage is then
$$V_o=\frac{\sqrt{2}V_s}{\pi}(\cos\alpha-\cos\beta)$$
With $\beta=\pi$ this is the result for the resistor, and with $\beta=\pi+\alpha$ the one for continuous current.

## 29. Single Phase Rectifier with Freewheeling Diode
**Waveforms.** From $\alpha$ to $\pi$ one pair conducts and $E_o=|E_s|$. At $\pi$ the voltage would become negative, so $D_1$ turns on, $E_o=0$, and the load current freewheels until the next firing. The voltage is that of a resistive load: $E_o=\frac{\sqrt{2}E_s}{\pi}(1+\cos\alpha)$. The line current is zero while $D_1$ conducts.

**Advantages.** A higher average voltage at the same $\alpha$, less ripple in voltage and current, and a better power factor, because the line current pulse is shorter and is delayed by $\alpha/2$ only.

**Disadvantages.** One more device, and the output voltage cannot be negative. The circuit cannot work as an inverter and cannot brake a motor by returning energy.

## 30. How can you make this circuit cheaper?
With the freewheeling diode the output is never negative, so full control of all four devices is not needed. In each path the current passes two devices in series, and one of them is enough to delay the start. Replace two of the four thyristors by diodes. Diodes cost less and need no gate driver. The next two slides show the two ways to do it.

## 31. Full Bridge Half Controlled Rectifier
The left leg has thyristors, the right leg diodes. At the end of the positive half cycle the supply voltage reverses. The load current then moves from $Q_1$ to $D_1$, while $D_2$ still conducts, so it flows through $D_1$ and $D_2$ in series and $V_d=0$.

- Click 1: $D_1$ and $D_2$ form the freewheeling path, so no extra diode is needed.
- Click 2: two diodes in series clamp the output, so $V_d$ cannot be negative and inversion is impossible.

Each thyristor conducts for $\pi-\alpha$ and each diode for $\pi+\alpha$. The average is again $\frac{\sqrt{2}V_s}{\pi}(1+\cos\alpha)$.

## 32. Full Bridge Half Controlled Rectifier
Here both thyristors are at the top. They share one cathode potential, so a single gate supply can drive both. This is the advantage of this version.

Without $D_3$ the current freewheels through the thyristor that is on and the diode below it in the same leg. The circuit still works, but there is a risk. If the gate pulses stop, or come too close to 180°, one thyristor never turns off. It then conducts a full half-wave in every cycle and freewheels in the other half, and the output is out of control. This is called half-waving. $D_3$ takes over the current at each zero crossing and prevents it.

## 33. Commutation
The real source has an inductance $L_s$, from the grid and the transformer. It does not allow the line current to jump from $-I_d$ to $+I_d$. The change takes a time, and during this time all four thyristors conduct.

$T_1$ and $T_2$ are fired at $\alpha$, but $T_3$ and $T_4$ still carry current. All four together short the output, so $v_d=0$, and the whole source voltage is across $L_s$ and drives the change of current.

## 34. Commutation
In the upper plot the edges of $i_s$ are no longer vertical. The change takes the angle $u$, from $\alpha$ to $\alpha+u$. The fundamental is therefore delayed a little more, $\phi_1\approx\alpha+u/2$.

In the lower plot $v_d$ is zero during $u$, where it would have been $v_s$ without the inductance. The shaded area $A_u$ is the voltage-time area that $L_s$ takes. It is missing at the output, so the average voltage falls. Commutation costs average voltage but no power, because an inductor has no loss.

## 35. Commutation, live
This page uses a diode bridge, which is the case $\alpha=0$. Raise $L_s$ or $I_d$: the overlap $u$ and the area $A_u$ grow, and $V_d$ falls. Step $\omega t$ through the overlap and see that all four diodes conduct and $v_d=0$.

At 5 mH and 20 A the page shows $u=36.2°$ and a loss of 20 V. With a firing angle the same current needs a smaller $u$, because the driving voltage $v_s$ is larger away from its zero crossing. The lost area does not change. Note also that the harmonics fall as the edges become slower.

## 36. Commutation
During the overlap $\sqrt{2}V_s\sin\omega t=\omega L_s\,\frac{di_s}{d(\omega t)}$. Integrate from $\alpha$ to $\alpha+u$, while $i_s$ goes from $-I_d$ to $+I_d$:
$$\sqrt{2}V_s\left[\cos\alpha-\cos(\alpha+u)\right]=\omega L_s\cdot 2I_d$$
The left side is the area $A_u$. The factor 2 comes from the full change of $2I_d$.

Solve for $\cos(\alpha+u)$ to find $u$. For a given $\alpha$ the overlap grows with $L_s$ and $I_d$. $A_u$ itself does not depend on $\alpha$.

## 37. Commutation
The area $A_u$ is lost once in every half cycle, so divide it by $\pi$. The drop $\frac{2\omega L_s}{\pi}I_d$ is proportional to the current. The converter behaves like a voltage source $0.9V_s\cos\alpha$ with an internal resistance $2\omega L_s/\pi$. This resistance is only an equivalent. It dissipates nothing.

A numerical example: $V_s=230$ V, 50 Hz, $L_s=2$ mH, $I_d=20$ A, $\alpha=45°$.

- Without $L_s$: 146.4 V.
- Drop: $2\cdot 314\cdot 0.002\cdot 20/\pi=8.0$ V, so $V_d=138.4$ V.
- $\cos(\alpha+u)=0.707-0.077=0.630$, so $u=6.0°$.

## 38. Example
Example 6.1 of Mohan's book applies the commutation formulas. When you solve a problem of this type, follow these steps:

1. Find $I_d$. If the load is given as a power, use $P=V_dI_d$ together with the formula for $V_d$. This gives a quadratic equation in $I_d$.
2. Take the solution with the smaller current. The other one belongs to an unrealistic, very large voltage drop.
3. Calculate $u$ from $\cos(\alpha+u)$ and check that it is reasonable.

## 39. Practical Thyristor Converter
A dc motor is a source $E_d$, proportional to the speed, in series with the armature inductance and a small resistance. We now drop the assumption of a constant current. $L_d$ is finite, so $i_d$ has a ripple, and at light load it can reach zero.

With $r_d\approx0$ the average output voltage must equal $E_d$ in steady state, because the inductor has no average voltage. The firing angle therefore controls the speed, and the torque decides the current.

## 40. Practical Thyristor Converter
The current $i_d$ rises while $v_d>E_d$ and falls while $v_d<E_d$. It never reaches zero, so one pair always conducts. During $u$ the output is zero, as before. After the overlap $v_d$ is a little below $v_s$, because $L_s$ and $L_d$ share the voltage $v_s-E_d$.

The overlap must reverse the current that flows at the moment of firing. This is close to the minimum of the ripple, so the formula uses $I_{d,min}$ instead of the average current. With a large $L_d$ the ripple is small and $I_{d,min}\approx I_d$.

## 41. Practical Thyristor Converter
In the average the inductor drops out, and the loop is $V_d=E_d+r_dI_d$. This gives the current.

Because $r_d$ is small, the current is the small difference of two large voltages. An example: $E_d=135$ V, $r_d=0.2$ Ω. With $V_d=139$ V the current is 20 A, and with $V_d=141$ V it is already 30 A. A change of 1.4 % in the voltage changes the current by 50 %. Such drives therefore need a fast current controller that sets $\alpha$.

## 42. Practical Thyristor Converter
The ripple of $i_d$ depends on the voltages and on $L_d$, but hardly on the load. If the average current falls, the whole curve moves down, until its lowest point touches zero. A thyristor cannot carry a negative current, so below this limit the current stays at zero for a part of each half cycle. The formulas for continuous conduction are then no longer valid. A larger $L_d$ moves the limit to a smaller current.

## 43. Practical Thyristor Converter
The current reaches zero before the next pair is fired. During this gap no thyristor conducts, and the output shows the motor voltage, $v_d=E_d$, not zero. In continuous conduction $v_d$ would have followed the source further into its negative part. This part is missing, so the average voltage is higher than $0.9V_s\cos\alpha$.

There is also no overlap, because no current has to be reversed at the firing. The step up from $E_d$ to the new source voltage takes place at once.

## 44. Practical Thyristor Converter
Each curve belongs to one firing angle. On the right the current is continuous: straight lines with a small slope, the commutation drop. On the left the current is discontinuous: the voltage climbs steeply as the current falls.

At zero load current all curves tend to the peak of the supply, about 340 V here, which means $V_s=240$ V. Only the peak of $v_s$ can push a current pulse into such a high $E_d$. For angles above 90° the limit is the value of $v_s$ at the firing instant.

For a motor this means that the speed rises strongly at no load when $\alpha$ is fixed. The converter also reacts differently in the two regions, and the controller must allow for this.

## 45. Inverter Mode
For $90°<\alpha<180°$ the average $V_d$ is negative. $I_d$ keeps its direction, so $P=V_dI_d<0$: energy flows from the dc side to the grid.

This needs a source on the dc side that drives the current against the negative output voltage. A resistor or an inductor cannot do it for longer than a moment. Examples are a motor that brakes, with its emf reversed relative to the converter, a battery, or the receiving end of an HVDC link. The grid is also necessary: it provides the voltage that turns the thyristors off, so the converter cannot supply an isolated network.

## 46. Inverter Mode
The waveform is the same as in the rectifier, only later. $T_1$ and $T_2$ are fired at $\alpha_{1,2}$, shortly before the positive half-wave of $v_s$ ends. During the overlap $v_d=0$ and $i_s$ rises from $-I_d$ to $+I_d$. Then $v_d=v_s$: positive for a short time and negative for most of the interval, so the average is negative.

$i_s$ is positive mostly while $v_s$ is negative. The two are almost in opposition, which confirms that the power flows into the grid.

The brackets 1, 2 and 3, 4 overlap by $u$, because all four thyristors conduct during that angle.

## 47. Inverter Mode
Follow the voltage of thyristor 3. It is positive and high while the device blocks before its firing, and zero while it conducts. After the commutation it becomes negative, but only until $v_s$ crosses zero. This short time is the extinction angle $\gamma=180°-(\alpha+u)$.

In this time the thyristor must recover its ability to block: $\gamma/\omega>t_q$. If the time is too short, it conducts again when the voltage becomes positive. Then $v_d$ follows the positive half-wave in series with the dc source, and the current rises without limit. This is a commutation failure.

An example: $V_s=230$ V, 50 Hz, $L_s=2$ mH, $I_d=20$ A, $\alpha=135°$. Then $\alpha+u=141.7°$, $\gamma=38.3°$ and the available time is 2.1 ms. A higher current makes $u$ larger and $\gamma$ smaller, so limit $\alpha$ with the largest current in mind.
