## 2. Control in Power Electronics
A doubly fed induction generator (DFIG) has its stator directly at the grid and its rotor at a converter. The converter carries only the slip power, typically up to about 30 % of the rating, which makes it cheap.

Read the control from the bottom to the top. The slow turbine level compares the measured power with its reference and sets the blade angle $\theta$, the torque and the power factor. The fast generator level turns these references into switching signals. The rotor side converter controls torque and power factor, the network side converter keeps $V_{DC}$ constant and sets the reactive power. Nested loops like this work only if each inner loop is much faster than the outer one.

## 3. Detailed Control of a Wind Turbine
The same idea in full detail, here for an induction generator behind a full converter. You do not need every block now. Find the structure instead:

- The **MPPT loop** (blue) compares the speed with its optimum and delivers a torque reference.
- The **IRFOC block** (field-oriented control) turns torque and flux references into the currents $i_d$ and $i_q$. The red box shows their two loops with decoupling terms.
- The **grid loop** (right) holds the voltage of the dc bus and controls active and reactive power.

Each green box is a controller, usually PI. This lecture teaches how to choose the gains of one such box.

## 4. Control in Power Electronics
A loop of a converter that switches at several hundred kHz should react within a few microseconds. An analog amplifier does that without sampling and without calculation time. A cheap microcontroller must sample, convert, calculate and update the PWM. This delay costs phase margin.

The controller IC contains reference, error amplifier, sawtooth and gate driver, and you add a few resistors and capacitors. The LM1771 is an example with the driver on board. Digital control is common where the switching frequency is lower or where the converter needs communication and protection logic, for example in motor drives.

The figure compares the time that is available in one switching period with the time that a cheap microcontroller needs, here about 1 µs for the conversion and 2 µs for the calculation. At 20 kHz there is plenty of time. At 500 kHz the result would come too late even for the next period. The 3 µs are a typical value: a fast signal processor needs less and is used up to several hundred kHz.

## 5. Control in Power Electronics
The digital loop has the same parts as the analog one. The ADC samples the output, the core calculates the error and the control law, and the PWM timer sets the duty cycle. A multiplexer lets one ADC read several signals, and a programmable amplifier (PGA) scales small ones.

The comparator with its DAC is the fast path: it ends the pulse in hardware when the current reaches a limit. The software would be too slow to protect the transistor.

The software makes it easy to change gains and to communicate. The cost is delay, roughly one to two switching periods, which you must include in the phase margin.

## 6. Control in Power Electronics
A synchronous buck converter with an analog loop. The divider $R_{f1}$, $R_{f2}$ scales the output voltage. The error amplifier compares it with the reference, and the compensation network around the amplifier shapes gain and phase. The comparator turns the amplifier output into a pulse width with the help of the sawtooth $V_{OSC}$.

Note the parasitic elements in the power stage: DCR of the inductor, ESR and ESL of the capacitor. They change the transfer function and appear again later in this lecture. The network with $C_{f3}$ and $R_{f3}$ is a type 3 compensator.

## 7. Buck Converter Controller
Follow a disturbance around the loop. The load increases, $V_o$ falls, and so does the voltage at the inverting input. The amplifier output rises, the PWM block makes the pulses longer, and the output voltage recovers. This is negative feedback.

The three dashed parts have different tasks. The error amplifier is the only part that you design freely. The switch works in two discrete states and is nonlinear. The filter is a second-order LC circuit that can resonate. The goal is a linear model of the last two, so that you can design the first with Bode plots.

## 8. Buck Converter Controller
The same converter as a block diagram. Around the loop the signals are the error, the control voltage $v_c$, the duty cycle $d$, the average switch voltage $V_s d$, and the output $v_o$.

The product of all blocks is the **loop gain** $T(s)$. With feedback the output follows the reference with $T/(1+T)$, and disturbances are divided by $1+T$. A large $T$ is good, but if $T = -1$ at some frequency, the loop oscillates. The arrow $V_s$ shows that the input voltage is a disturbance and also a factor of the loop gain.

## 9. Control Loop Stability
Three demands on the loop gain, one for each frequency range.

- **Low frequencies:** the steady-state error is about $1/(1+T(0))$. A loop gain of 60 dB leaves 0.1 %, and an integrator brings the error to zero.
- **High frequencies:** the switching ripple must not pass through the amplifier to the PWM. The gain at $f_s$ must be small. The crossover therefore usually lies between $f_s/10$ and $f_s/5$.
- **At crossover:** the phase margin decides about stability and ringing. Below 45° the response overshoots strongly; 45° to 60° is the usual target.

The curve is the loop gain of the converter that we compensate later in this lecture. It has 66 dB at 10 Hz and rises further towards dc because of the integrator, crosses 0 dB at 20 kHz, and has −27 dB at the switching frequency of 200 kHz.

## 10. Phase Margin
To read the phase margin, find the frequency where the loop gain crosses 0 dB. Go down to the phase curve at the same frequency. The distance to −180° is the phase margin. In this example the crossover is at 43 kHz, the phase is −125°, and the margin is 55°.

The gain margin is the other distance: how far the gain is below 0 dB at the frequency where the phase reaches −180°. Here it is about 24 dB.

Why −180°? The negative feedback already contributes a sign change. Another −180° makes the feedback positive, and with a gain of 1 the oscillation keeps itself alive.

## 11. Phase Margin
Each curve shows the output voltage after a sudden load increase, for loops with different phase margins.

The first dip is almost the same for all of them. It depends on the output capacitor, the crossover frequency and the size of the load step, as the label $f(C_{out}, f_c, \Delta I_{out})$ says. The recovery depends on the phase margin.

- 10° and 25°: long ringing.
- 45°: one overshoot, then it settles quickly.
- 76°: no ringing, but a slow return.

So 45° to 60° is a good compromise. If you need a smaller dip, raise the crossover or add capacitance.

## 12. Phase Margin: How Much Overshoot?
This slide explains the curves of the previous one with numbers.

**Clicks 1 and 2:** an integrator with one more pole at $\omega_2$ is the simplest loop with a phase margin below 90°. Closing the loop gives a second-order system, and its quality factor $Q$ decides how much it rings.

**Click 3:** at the crossover the phase is $-90° - \arctan(\omega_c/\omega_2)$, so $\tan\varphi_m = \omega_2/\omega_c$. The condition $|T| = 1$ gives $\omega_0 = \omega_c/\sin\varphi_m$. Put both into $Q$ and you get the callout.

**Click 4:** at 45° the overshoot is 23 %, at 60° it is 9 %, at 15° already 66 %. At 76° $Q$ falls to 0.5 and the ringing disappears. This agrees with the 76° curve of the previous slide.

The time axis of the upper plot is scaled with the crossover frequency. A higher crossover gives the same shape in less time. A loop with a type 3 compensator has more poles and zeros, so its overshoot differs, as you will see in the live slide. The trend is the same.

## 13. Small Signal Analysis
You know the method from the transistor amplifier. The collector current depends exponentially on the base-emitter voltage, which is nonlinear. You choose an operating point, then replace the curve by its tangent. The transistor becomes the resistor $R_\pi$ and the source $\beta I_B$, valid for small signals around that point.

**Click 1:** we do the same with the converter. The operating point is the steady state with duty cycle $D$, the small signals are the variations around it. The model loses its validity when the change is large, for example during start-up.

## 14. Small Signal Analysis for the Buck Converter
The two drawings show the same system, as a circuit and as blocks. The PWM block, the filter and the amplifier are linear, or almost linear. The problem is the switch: its output is the product of two signals, $v_s$ and $d$, and a product of two variables is not linear.

The next slides therefore treat only this block. First we average over one switching period, then we linearise. After that every block has a transfer function in $s$.

## 15. Small Signal Analysis
**Clicks 1 to 4:** every quantity is split into a constant part and a small variation. The notation is used in the whole lecture: lower case for the total, capital for the dc value, tilde for the variation.

**Click 5:** $x = X + \tilde x$ with $|\tilde x| \ll X$. The dc parts give the operating point, for example $V_o = DV_s$. The tilde parts give the transfer functions. Because the system is linearised, you can treat both separately.

The figure adds the lower two curves to the upper one. The variation is drawn large here. For the theory it must be small, so that the curve of the converter can be replaced by its tangent.

## 16. Small Signal Analysis
The four variables of the buck converter are split in the same way. Which of them are inputs? The duty cycle $\tilde d$ is our control input, $\tilde v_s$ is a disturbance from the supply. The inductor current and the output voltage are the results.

All values are averages over one switching period. The switching ripple is not part of $\tilde i_L$ or $\tilde v_o$. The tilde stands for slow changes, far below the switching frequency.

The figure is a switched simulation of the converter of the later example (8 V to 5 V, 200 kHz). The duty cycle varies by ±0.04 around 0.688 with a frequency of 5 kHz. The thin lines are the real signals with their ripple, the thick lines the averages over one period. The dashed lines are $D$, $I_L$ and $V_o$. The current follows the duty cycle with a delay, and the voltage follows the current.

## 17. Small Signal Analysis
Average the voltages and currents of the switch cell over one period. The diode voltage is $V_s$ during $dT_s$ and zero otherwise, so its average is $v_x = V_s d$. The input current is $i_L$ during $dT_s$, so its average is $i_L d$.

These are exactly the equations of an ideal transformer with the ratio $1:d$. The line and the wave across the windings say that this transformer also works with dc. It exists only on paper and describes averages. Power is conserved: $V_s \cdot i_L d = V_s d \cdot i_L$.

## 18. Average Model: Where It Comes From
**Click 1:** $v_x$ is $v_s$ during $dT_s$ and zero afterwards, because the diode conducts. The dashed line has the same area as the pulses.

**Click 2:** the source carries the inductor current only during $dT_s$. The current rises along a straight line, so its mean during the pulse is the mean of the whole period, and the average of $i_s$ is $d\,\bar i_L$.

**Click 3:** integrate $L\,di_L/dt = v_x - v_o$ over one period. The change of the current per period, divided by $T_s$, is the slope of the averaged current. In steady state it is zero and $V_o = DV_s$ follows.

**Click 4:** the limits of the model. It cannot describe anything that happens within a period, so use it only up to a fraction of $f_s$. If the inductor current reaches zero, $v_x$ jumps to $v_o$ for the rest of the period, and the average is no longer $d\,v_s$. A later slide shows what changes then.

## 19. Average Model of the buck converter
Replace the switch and the diode in (a) by the transformer with ratio $1:D$ in (b). The rest of the circuit does not change. The switching has disappeared and you can calculate with ordinary circuit rules.

At dc the inductor is a short circuit and the capacitor is open, so $V_o = DV_s$ follows at once. The model holds for continuous conduction only. In discontinuous mode the average of $v_x$ also depends on the load, and the ratio is no longer $D$.

## 20. Average Model of the buck converter
The same average model for a circuit simulator. Two controlled sources replace the transformer: a current source $Di_C$ at the input and a voltage source $DV_{ap}$ at the output. The 0 V source is only an ammeter, since the simulator needs an element that measures $i_C$.

The terminals have names that fit every converter: $a$ is the active switch, $p$ the passive switch (diode), $c$ the common point where both meet the inductor.

Such a simulation is fast, because the time step does not have to resolve each switching period, and the simulator can also produce a Bode plot of it.

## 21. Average Model of the buck converter
Start-up of the same buck converter with a constant duty cycle. Above, each switching period is calculated, and the inductor current shows its ripple. Below, the averaged model gives smooth curves through the middle of the switched ones.

The averaged model shows the overshoot and the slow oscillation of the LC filter. The curves here belong to $L = 400$ µH and $C = 400$ µF, so $f_0 = 1/(2\pi\sqrt{LC}) = 398$ Hz and one oscillation takes about 2.6 ms.

What is lost is the ripple, and with it the peak current. Use the switched model to rate the components and the averaged model to design the controller.

## 22. Average Model of the buck converter
One switch cell, four converters. Choose a converter. The upper circuit is the real one with switch and diode. The lower circuit is the averaged one: the switch is replaced by a current source $d\,i_c$ and the diode by a voltage source $d\,v_{ap}$, in the same places. These two sources are the model (a). Only the connection of its terminals $a$, $p$ and $c$ changes.

- **Buck (b):** $a$ at the input, $c$ at the inductor, $p$ at ground.
- **Boost (c):** $c$ at the input inductor, $p$ at the output, $a$ at ground.
- **Buck-boost (d):** $a$ at the input, $p$ at the output, $c$ with the inductor to ground.
- **Ćuk (e):** $a$ and $p$ at the two sides of the coupling capacitor, $c$ at ground.

The voltage ratio follows from one loop. Example boost: $V_{ap} = -V_o$, so $V_{cp} = -dV_o$. The average voltage of the inductor is zero, so $V_d = V_o - dV_o$, the known result. With 12 V and $d=0.6$ this is 30 V.

A negative number means that the real direction is opposite to the arrow or to the signs of the source.

## 23. Small Signal Analysis for the Buck Converter
**Clicks 1 and 2:** put total values into $v_x = v_s d$ and write each as a dc part plus a variation. **Click 3:** multiply. The four terms are the operating point, two terms with one variation each, and a product of two variations.

**Clicks 4 and 5:** the product is neglected. If both variations are 1 %, the product is 0.01 %. The remaining expression is linear in $\tilde v_s$ and $\tilde d$:

$$\tilde v_x = D\,\tilde v_s + V_s\,\tilde d$$

Disturbances of the supply arrive with the factor $D$, control signals with the factor $V_s$. The gain of the loop is therefore proportional to the input voltage.

The figure shows the product as an area. The large rectangle is the operating point. A small change adds one strip on each side, and these are the two linear terms. The corner is the product of two small numbers. It is drawn much too large here.

## 24. Small Signal Analysis for the Buck Converter
The same steps for the input current. With $i_s = i_L d$ and the product $\tilde i_L \tilde d$ neglected:

$$\tilde i_s = D\,\tilde i_L + I_L\,\tilde d$$

This equation is needed when the source is not stiff. With an input filter, the current variation $I_L \tilde d$ changes $v_s$ and acts back on the loop. For a stiff supply the voltage equation of the previous slide is enough.

In the figure the pulse becomes higher by $\tilde i_L$ and wider by $\tilde d\,T_s$. The blue area is $\tilde i_L D$, the orange area $I_L\tilde d$. The small purple corner is the neglected product. The current ripple is left out.

## 25. Exercise Assignment
Show that the circuit contains the two equations of the previous slides.

**Voltage:** the source $\frac{V_s}{D}\tilde d$ is in series with $\tilde v_s$ on the primary side. The transformer multiplies the sum by $D$:

$$D\left(\tilde v_s + \frac{V_s}{D}\tilde d\right) = D\,\tilde v_s + V_s\,\tilde d$$

**Current:** the transformer takes $D\,\tilde i_L$ on its primary, and the parallel source adds $I_L\,\tilde d$. The sum is $\tilde i_s$.

The division by $D$ appears only because the source stands on the primary side. Add $L$, $C$ and $R$ on the right and you have the complete small-signal model.

## 26. Transfer Functions
A transfer function tells what a linear circuit does with a sine of any frequency: how much it changes the amplitude and by which angle it shifts the phase. The voltage divider of $R$ and $1/(j\omega C)$ gives

$$T(j\omega) = \frac{1/(j\omega C)}{R + 1/(j\omega C)} = \frac{1}{1 + j\omega RC}$$

The drawing shows a sine with rising frequency at the input. Slow parts pass unchanged, fast parts come out small and late. The denominator has one zero at $s = -1/RC$: this is the pole of the circuit.

## 27. RC Filter Bode Plot
The upper plot shows $20\log_{10}|T|$, the lower one the phase, both over a logarithmic frequency axis.

- Far below the cutoff $\omega_c = 1/RC$: 0 dB, no phase shift.
- At the cutoff: $1/\sqrt2$, that is −3 dB, and −45°.
- Far above: −20 dB per decade and −90°. Ten times the frequency gives one tenth of the amplitude.

The dashed lines are the asymptotes that you draw by hand. The phase begins to change one decade before the corner and ends one decade after it. In a product of blocks the decibels add and the phases add. This is why Bode plots are the tool for loop design.

## 28. Transfer Functions
Write the elements of the filter as impedances: $sL$ for the inductor and $1/sC$ for the capacitor. The circuit is a voltage divider. The lower impedance is $R \parallel 1/sC = R/(1+sRC)$, so

$$\frac{v_o}{v_x} = \frac{R/(1+sRC)}{sL + R/(1+sRC)} = \frac{1}{1 + sL/R + s^2LC}$$

The input $v_x$ is the averaged switch voltage from the previous model. The initial conditions are zero, because we calculate only variations around the operating point.

## 29. Transfer Functions
The first line is the result of the divider, divided by $LC$. Compare it with $s^2 + 2\xi\omega_0 s + \omega_0^2$: the resonance is at $\omega_0 = 1/\sqrt{LC}$ and the damping is $\xi = \frac{1}{2R}\sqrt{L/C}$. A light load, large $R$, means little damping and a high resonance peak.

With $\tilde v_x = V_s \tilde d$ the control-to-output function only gains the factor $V_s$. At dc, $s = 0$, it gives $V_s$: a duty change of 0.01 changes the output by $0.01\,V_s$, which agrees with $V_o = DV_s$.

Above resonance the gain falls with 40 dB per decade and the phase goes to −180°. This is what makes the loop difficult.

The plot uses $V_s = 8$ V, $L = 5$ µH and $C = 2$ mF without parasitic resistances, so $f_0 = 1.59$ kHz. The damping is 0.5 for 0.05 Ω, 0.125 for 0.2 Ω and 0.0125 for 2 Ω. The resonance peak at 2 Ω lies 32 dB above the dc gain, and the phase falls almost as a step.

## 30. Realistic RLC
Both resistances are small, but they matter for the dynamics.

- The **inductor resistance** adds damping and lowers the resonance peak. It also reduces the output voltage slightly under load.
- The **ESR of the capacitor** adds a zero. At high frequencies the capacitor is only a resistor, and the filter falls with 20 instead of 40 dB per decade. The zero raises the phase, which can help, but the ESR changes with temperature, age and capacitor type.

A loop that is stable with an electrolytic capacitor may oscillate when somebody replaces it by a ceramic one with almost no ESR.

In the figure the parasitic elements are purple. $r_L$ is in the path of the full load current, $r_C$ carries only the ripple current and the current of load steps. Typical values are some 10 mΩ for an electrolytic capacitor of 1 to 2 mF and only a few mΩ for a ceramic capacitor.

## 31. Let's repeat the case with non-ideal capacitor
The only change is $r_C$ in series with the capacitor. The impedance of this branch is $r_C + 1/sC = (1 + s r_C C)/sC$. It is zero at $s = -1/(r_C C)$, and this becomes a zero of the transfer function.

Look at the limits. At low frequency the capacitor dominates and nothing changes. Above $\omega_z = 1/(r_C C)$ the branch is just $r_C$, the inductor and $r_C$ form a first-order divider, and the slope is −20 dB per decade.

## 32. Let's repeat the case with non-ideal capacitor
The resistance appears in two places. In the numerator it gives the zero, in the denominator it adds the damping term $r_C/L$.

Check the units of the numerator: $s\,r_C\,C$ is dimensionless, $s\,r_C\,R$ is not. The correct numerator is $1 + s r_C C$, so read the $R$ on the slide as $C$.

**Click 1:** with $r_C \ll R$ the factor $(1 + r_C/R)$ is about 1. The result is

$$\frac{v_o(s)}{d(s)} = \frac{V_s}{LC}\,\frac{1 + s r_C C}{s^2 + s\left(\frac{1}{RC} + \frac{r_C}{L}\right) + \frac{1}{LC}}$$

The plot compares both cases for the values of the later example ($r_C = 10$ mΩ, $C = 2$ mF). The zero is at 8 kHz. At 20 kHz the phase is −110° with the ESR and −179° without it. These 69° decide between a simple and a difficult compensator.

## 33. PWM Block Transfer Function
**Click 1:** the comparator keeps the switch on while the sawtooth is below $v_c$. The sawtooth rises linearly from 0 to $V_p$ in one period, so it reaches $v_c$ after the fraction $v_c/V_p$ of the period. This fraction is the duty cycle.

**Click 2:** the relation is linear, and the transfer function is the constant $1/V_p$. With $V_p = 3$ V, a change of 0.3 V in $v_c$ changes the duty cycle by 0.1.

A smaller sawtooth gives more loop gain, but also more sensitivity to noise on $v_c$.

The two triangles below the sawtooth are similar: $v_c/V_p = dT_s/T_s$. In the third period $v_c$ is higher and the pulse is longer.

## 34. PWM Block Transfer Function
**Click 1:** $v_c$ jumps in the second period, after the comparator has already ended the pulse. The new value takes effect only in the third period. The PWM block samples $v_c$ once per period, at the crossing with the sawtooth.

The constant $1/V_p$ is therefore only true for slow signals. For fast ones the sampling acts as a delay of up to one period. A delay $T_d$ costs a phase of $360° \cdot f\,T_d$: at $f = f_s/10$ and half a period of delay this is 18°.

Keep the crossover well below the switching frequency, usually at or below $f_s/10$ to $f_s/5$.

## 35. PWM Block Transfer Function: Digital Delay
The analog PWM of the previous slide reacts within one period. A digital controller is slower for two reasons.

**Click 1:** the calculated value must not change the PWM register in the middle of a period, so it waits for the next one: one period $T_s$. Then the new duty cycle holds for a full period. A held value acts on average half a period after its start: another $T_s/2$.

**Click 2:** a pure delay shifts a sine of frequency $f$ by $360° f T_d$ and does not change its amplitude. So you do not see the delay in the gain plot, and no compensator can remove it.

**Click 3:** at one tenth of the switching frequency 54° are lost, more than a complete phase margin. A digital loop therefore needs a lower crossover, often about $f_s/20$, or a faster update. If the PWM is updated twice per period, the delay halves.

Assumptions: one sample per period at the start of the period, and a calculation that is finished within this period.

## 36. Case Study (Mohan 10-1)
A forward converter is a buck converter with a transformer, so its transfer function has the same form. This example uses a ratio of 1:1. Compare the parts:

- $V_d$: the dc gain.
- The double pole at $\omega_0$, from $L$ and $C$.
- The zero at $\omega_z = 1/(r_C C)$, from the ESR.

At $s = 0$ the fraction is $\frac{\omega_0^2}{\omega_z}\cdot\frac{\omega_z}{\omega_0^2} = 1$, so $T_p(0) = V_d$. The full derivation with state-space averaging comes at the end of the lecture.

The figure draws the three parts separately. In decibels they add up to the black curve. The red double pole bends down at $\omega_0$, the purple zero bends up at $\omega_z$. The curves use the values of the next slide.

## 37. Example (Mohan 10-1)
Put in the numbers:

$$\omega_0 = \frac{1}{\sqrt{5\,\mu\text{H}\cdot 2\,\text{mF}}} = 10^4\ \text{rad/s} \quad (1.59\ \text{kHz})$$

$$\omega_z = \frac{1}{10\,\text{m}\Omega\cdot 2\,\text{mF}} = 5\cdot10^4\ \text{rad/s} \quad (7.96\ \text{kHz})$$

$$\xi = \frac{\frac{1}{RC} + \frac{r_C + r_L}{L}}{2\omega_0} = \frac{2500 + 6000}{2\cdot10^4} = 0.425$$

The dc gain is $8$, or 18.1 dB. The parasitic resistances provide 6000 of the 8500 units of damping, more than the load. The switching frequency of 200 kHz is far above both corners, so the averaged model is valid.

**Click 1:** the figure shows the same three numbers in the s-plane. The poles lie at $-\xi\omega_0 \pm j\omega_0\sqrt{1-\xi^2} = (-4.25 \pm j\,9.05)\cdot 10^3$ rad/s. The imaginary part is the frequency of the ringing, 1.44 kHz. The real part is the speed of its decay, with a time constant of $1/4250 = 0.24$ ms. The zero lies five times further to the left.

## 38. Example (Mohan 10-1)
Read the plot from left to right.

- Low frequency: 18 dB, a factor of 8.
- Around $\omega_0 = 10^4$: a small peak of 20.4 dB. With $\xi = 0.425$ the resonance is well damped.
- Between $\omega_0$ and $\omega_z$: about −40 dB per decade.
- Above $\omega_z = 5\cdot10^4$: the ESR zero reduces the slope to −20 dB per decade.

The curve crosses 0 dB at $3.2\cdot10^4$ rad/s, or 5 kHz. With only a proportional gain the crossover moves along this curve.

## 39. Example (Mohan 10-1)
The double pole turns the phase from 0 towards −180°, most of it around $\omega_0$. The ESR zero turns it back by up to +90°, so the phase ends at −90° and not at −180°. The lowest value is −132° near $2.7\cdot10^4$ rad/s.

If you closed the loop with a gain of 1, the crossover would be at $3.2\cdot10^4$ rad/s and the phase margin about 49°. That looks good, but the dc loop gain would be only 8, which leaves an error of 11 %. The compensator must raise the low-frequency gain without spoiling the phase near crossover.

## 40. What the transfer function means, live
The duty cycle varies as a small sine around 0.625. The output voltage then varies as a sine of the same frequency around 5 V. The transfer function is the ratio of the two amplitudes and the shift between them. The dots on the Bode plot belong to the frequency of the slider.

- At $\omega = 10^3$ the output follows with a factor of 8.
- Go to $\omega = 8\cdot10^3$: the output grows, to about 10.5 times the duty amplitude.
- At $4\cdot10^4$ the output hardly moves and lags by more than 120°.
- Change to an ideal capacitor at high frequency: the lag goes towards 180°.

A network analyser measures a real converter in the same way.

## 41. At Light Load: Discontinuous Mode
All transfer functions so far assume continuous conduction. A real supply also runs with almost no load.

**Click 1:** in discontinuous mode the current rises from zero and returns to zero in every period. Its value at the end of a period says nothing about the next one. Only the capacitor voltage remains as a state, so the system is of first order.

**Click 2:** the pole depends on load and output capacitor. With $M = 0.625$, $R = 20$ Ω and $C = 2$ mF: $\omega_p = 1.375/(0.375\cdot 0.04) = 92$ rad/s. The dc gain is $G_0 = \frac{2V_o}{D}\cdot\frac{1-M}{2-M} = 8.45$ with $D = 0.32$. The duty cycle must be smaller than 0.625, because the converter would otherwise charge the output too high.

**Click 3:** with the compensator from the end of this lecture the crossover falls from 20 kHz to 0.6 kHz, and the phase margin is 43°. The gain above the resonance is much lower than at full load. A supply must be checked in both modes.

The formulas are the standard small-signal result for the buck in discontinuous mode, without $r_L$. A second pole near the switching frequency is neglected. A synchronous converter, with a transistor in place of the diode, stays in continuous mode because its current can become negative.

## 42. Flyback Converter
**Click 1:** the definition is the same, from duty cycle to output voltage. **Click 2:** the result has a new element, the factor $(1 - s/\omega_{z2})$. The minus sign makes it a zero in the **right half-plane**.

The physics: if the duty cycle increases, the switch stays on longer and the transformer stores more energy. But the diode conducts for a shorter time in the same period, so less current reaches the output at first. The voltage falls before it rises. A controller that reacts quickly sees the wrong direction and makes it worse.

Boost and buck-boost converters have the same zero. The buck has none, because its inductor always feeds the output.

The figure calculates this for a step of the duty cycle from 0.40 to 0.45, with 8 V input, $L = 100$ µH, $C = 100$ µF and $R = 5$ Ω, everything referred to one side of the transformer. The inductor current rises at once. The average diode current is $(1-d)\,i_L$. It falls from 1.07 to 0.98 A and needs 24 µs to come back. The output voltage falls by 10 mV and is above its old value only after 47 µs. In the end it rises by more than 1 V.

## 43. Flyback Converter
**Click 1:** the resonance peak at $\omega_0 = 785.6$ is almost 20 dB high, because this circuit has little damping. Then the gain falls with −40 dB per decade. The ESR zero at $10^4$ changes the slope to −20, and the right-half-plane zero at $4.44\cdot10^4$ makes it flat.

In the gain plot the right-half-plane zero looks like any other zero: it lifts the curve. That is misleading, as the phase plot shows. A flat gain at high frequency also means that switching noise is not attenuated by the power stage.

## 44. Flyback Converter
**Click 1:** a low damping makes the phase drop almost as a step, from 0 to nearly −180° at $\omega_0$. The ESR zero brings it back up to −141° at $2.1\cdot10^4$. Then the right-half-plane zero pulls it down again, and it ends at −180°.

An ordinary zero raises gain and phase. A right-half-plane zero raises the gain and **lowers** the phase. No compensator can cancel it, since that would need an unstable pole.

The only remedy is a low crossover, commonly below about one third of $\omega_{z2}$. Here $\omega_{z2}$ is 7.1 kHz, so the crossover should stay below roughly 2 kHz.

## 45. Flyback Converter: The Right-Half-Plane Zero
The circuit is the flyback with all values referred to one side of the transformer, which is the buck-boost converter.

The first line is the product rule again: the diode carries the inductor current during $1-d$. A larger $\tilde d$ has a **negative** direct effect, and it acts at once.

**Click 1:** the positive effect comes through the inductor current. Averaging gives $L\,\dot i_L = d\,V_d - (1-d)\,V_o$, and its variation at constant $v_o$ is $(V_d + V_o)\,\tilde d$. The inductor needs time to integrate it.

**Clicks 2 and 3:** at low frequency the first term is large and the sign is right. At high frequency only $-I_L$ remains: the sign is wrong. The change happens at the zero, where both terms have the same size. With the steady-state relations of the converter the voltages cancel.

**Click 4:** the numbers agree with $\omega_{z2} = 4.44\cdot 10^4$ in the Bode plots of the previous slides. A crossover at one third of the zero already costs $\arctan(1/3) = 18°$. A smaller inductance moves the zero up. In discontinuous mode it practically disappears, which is one reason why small flyback converters are designed for that mode.

## 46. A few readings for controller design
Two ways to obtain a transfer function are in these links. You can derive it, as in this lecture, or measure it in a simulation: inject a small sine into the duty cycle, sweep the frequency, and record amplitude and phase. PSIM and PLECS do this automatically with an ac sweep.

Use the sweep to check your derivation. If the two curves agree below about half the switching frequency, your model is right. The tutorials on peak current control show the second common method, where an inner loop controls the inductor current.

## 47. Controller Design
**Click 2:** the amplifier has the feedback impedance $Z_f$ and the input impedance $Z_i$. The variation of the control voltage is

$$\frac{\tilde v_c}{\tilde v_o} = -\frac{Z_f}{Z_i}$$

The minus sign is the inversion of the negative feedback. The reference at the positive input is constant, so it does not appear in the small-signal function.

By choosing resistors and capacitors for $Z_f$ and $Z_i$ you place poles and zeros where you need them. The three standard networks follow.

## 48. Types of Error Amplifier
The type number counts the poles: one, two or three. The first pole is always at the origin, an integrator that removes the steady-state error.

- **Type 1:** integrator only, no phase boost.
- **Type 2:** one zero and one more pole, up to 90° boost. Used with current-mode control, or when the ESR zero already helps.
- **Type 3:** two zeros and two more poles, up to 180° boost. Used for voltage-mode control with low-ESR capacitors.

Decide by the phase of the power stage at the chosen crossover: the more it lags, the higher the type.

The figure compares them for the same crossover $f_c$ and leaves out the inversion of the amplifier. All three fall with 20 dB per decade at low frequency because of the integrator. The shaded area is the phase boost: none for type 1, 71° for type 2 and 120° for type 3 with the distances chosen here. The price of the boost is visible in the gain: the curve is flatter around $f_c$, so there is less gain at low frequency.

## 49. Type-1 Error Amplifier
With a capacitor in the feedback the amplifier is an integrator:

$$\frac{\tilde v_c}{\tilde v_o} = -\frac{1}{sR_1C_1}$$

The gain is infinite at dc, at least for an ideal amplifier, so the steady-state error is zero. The gain is 1 at $f = 1/(2\pi R_1C_1)$. For example, 10 kΩ and 10 nF give 1.6 kHz.

$R_{bias}$ sets the dc output voltage together with $R_1$: $V_o = V_{ref}(1 + R_1/R_{bias})$. It does not appear in the transfer function, because the inverting input is a virtual ground for variations.

## 50. Type-1 Error Amplifier
The gain is a straight line with slope −1, which means −20 dB per decade. The phase is constant at −270°: −180° from the inverting connection and −90° from the integrator.

This convention **includes** the inversion. The loop then oscillates at −360° instead of −180°, and the phase margin is the distance to −360°. Other texts leave the inversion out and use −90° and −180°. Check which convention a data sheet or a simulator uses.

The integrator costs 90° and gives nothing back. It fits only when the crossover is far below the LC resonance, so the loop is slow.

## 51. Type-2 Error Amplifier (Most Common Type)
**Click 1:** at low frequency $C_1$ dominates and the circuit integrates. Then $R_2$ takes over and the gain is flat at about $R_2/R_1$. At high frequency $C_2$ shorts the network and the gain falls again. With $C_2 \ll C_1$:

$$f_z = \frac{1}{2\pi R_2 C_1}, \qquad f_p \approx \frac{1}{2\pi R_2 C_2}$$

The poles are one at the origin and one at $f_p$. The zero lies between them and gives the boost. The 90° of the slide is the limit for zero and pole infinitely far apart. A ratio of 10 between them gives 55°, a ratio of 100 gives 79°.

## 52. Type-2 Error Amplifier (Most Common Type)
**Click 1:** between the zero and the pole the gain is flat (slope 0), and there the phase rises above −270°. The boost is largest at the geometric mean $\sqrt{f_z f_p}$. Place this point at the desired crossover frequency.

$$\varphi_{boost} = \arctan\frac{f_c}{f_z} - \arctan\frac{f_c}{f_p}$$

A wider distance between zero and pole gives more boost. The price is less gain at low frequencies and more noise at high frequencies. Choose the distance just large enough for the phase margin.

## 53. Type-3 Error Amplifier
**Click 1:** the branch $R_3$, $C_3$ parallel to $R_1$ adds one more zero and one more pole. With both zeros at one frequency and both poles at another, the gain between them **rises** with slope +1 and the phase boost can approach 180°.

This is what a buck converter with ceramic capacitors needs. Its LC filter brings the phase to −180°, the integrator takes another 90°, so a margin of 45° needs a boost of 135°.

Typical choice: both zeros near the LC resonance, one pole at the ESR zero, the other at half the switching frequency.

## 54. A Few Examples
A type 2 network at a real controller. The amplifier input FB is compared with 1.26 V, so the divider gives $V_{OUT} = 1.26\,\text{V}\,(1 + R_1/R_{FB})$. For 5 V you need $R_1/R_{FB} = 2.97$.

Pay attention to the names: here the zero belongs to $R_2$ and $C_2$, and $C_1$ is the small capacitor. On the slides before it was the other way round.

The output of the amplifier is an open drain with a pull-up of 5 kΩ. The 1.3 V source shifts the level, so the duty cycle can go to zero even though the amplifier cannot reach 0 V. The TL494 data sheet shows the same functions in an older IC with two error amplifiers.

## 55. Putting all Together
**Clicks 1 and 2:** a proportional controller moves the gain curve up and leaves the phase curve as it is. The filter alone crosses 0 dB at 7 kHz, where the phase is −154°, so the margin is 26°. With ten times more gain (20 dB) the crossover moves to 16.6 kHz. The phase there is −174°, and only 6° remain.

The output now rings for a long time after each load step. In theory a second-order loop never reaches −180°. In practice the delay of the PWM and the amplifier take the last degrees, and the converter oscillates.

## 56. Putting all Together
**Clicks 1 and 2:** three curves, and the sum of the two dashed ones gives the solid one, since decibels and degrees add.

The error amplifier is of type 3. Its integrator gives high gain at low frequency. Its two zeros near 3 kHz lift the phase just where the LC filter, with its resonance at 3.2 kHz, takes it away. The loop crosses 0 dB near 15 kHz with a phase of about −115°, so the margin is about 65°.

Compare with the previous slide: the crossover is similar, but the margin is ten times larger. The gain still peaks at the resonance, which does no harm there because it is far above 0 dB.

## 57. Compensator for the Buck: Placing Poles and Zeros
The recipe for the converter of the example, with an analog type 3 amplifier. The idea is simple: cancel the corners of the power stage with corners of the amplifier, so that the loop falls with 20 dB per decade over the whole range.

**Clicks 1 to 3:** every pole and zero has its task. The integrator at the origin comes for free with the amplifier and removes the steady-state error.

**Click 4:** calculate the power stage at 20 kHz. Its gain is 0.131 (−17.6 dB) and its phase −108°. The PWM block divides by $V_p$, so the amplifier needs a gain of 15.3 at this frequency. This gives $K = 3.33\cdot 10^4\ \text{s}^{-1}$.

**Click 5:** the phase of the amplifier at 20 kHz is $-90° + 2\cdot 85.5° - 68.3° - 11.3° = +1°$, without the inversion. The loop has −107°, so the margin is 73°.

The cancellation is not perfect, because two real zeros stand against a complex pole pair. This is the bump near 1 to 2 kHz. It does no harm, since the loop gain there is 30 dB.

## 58. Compensator for the Buck: Components and Load Step
The names of the parts are those of the type 3 circuit: $R_1$ from the output, $R_3$ and $C_3$ parallel to it, $R_2$ and $C_1$ in the feedback, $C_2$ parallel to both.

**Clicks 1 to 3:** at low frequency the amplifier is an integrator with $R_1$ and $C_1 + C_2$. The zeros are $1/(R_2C_1)$ and $1/((R_1+R_3)C_3)$, the poles $1/(R_3C_3)$ and about $1/(R_2C_2)$. All values are rounded to standard parts. With them the crossover is 19.8 kHz and the margin still 73°.

**Click 4:** the upper plot. The type 1 loop with a crossover of 300 Hz has a margin of 83°, but it is far too slow to act against the LC filter. The voltage falls by 190 mV and rings with the filter's own frequency. The phase margin alone does not make a good controller. With type 3 only the step on the ESR remains, 5 A · 10 mΩ, and it decays quickly.

**Click 5:** the lower plot shows the first 200 µs. The same controller in a microcontroller loses 54° through the delay. It is still stable, but it rings. You would have to reduce the crossover or sample faster.

Tolerances matter as well. Replace the output capacitor by a ceramic one with 1 mΩ and leave the amplifier as it is: the crossover falls to 12 kHz and the margin to 25°, because the pole at 8 kHz has lost its partner.

The responses are calculated from the output impedance of the averaged model, divided by $1 + T$. The switching ripple is not shown.

## 59. Phase margin and step response, live
The compensator is of type 3 and is calculated for your choice of crossover and margin. The power stage is the one of Mohan's example.

- Crossover 12 kHz: with a margin of 20° the output overshoots by 69 % and rings. At 45° the overshoot is 37 %, at 75° it is 19 %.
- Keep the margin and raise the crossover: the same shape becomes faster.
- Switch to the load step. The first jump is the load step times the ESR, 5 A · 10 mΩ = 50 mV. No controller can prevent it.

The overshoot at a good margin comes from the zeros of the compensator. A slower rise of the reference (soft start) avoids it.

## 60. More Information
We have seen the tip. Below the surface are current-mode control with its slope compensation, discontinuous conduction, input filter interaction, digital control with sampling effects, and nonlinear control.

The basis stays the same for all of them: a model of the power stage, a loop gain, and a phase margin at the crossover.

## 61. More Information
Where to start: Erickson's book derives everything in this lecture carefully. The application notes are shorter and practical. SLVA301 of TI treats the voltage-mode buck regulator, the subject of this lecture, and AN-1162 of Infineon is about the design procedure of the compensator.

Work through one of them with the values of your own converter: choose the crossover, read gain and phase of the power stage there, calculate the boost that you need, then the resistors and capacitors. Finally check the result with a load step.

## 62. Saved for further reference
**Click 1:** the remaining slides derive the transfer functions with matrices. For the buck converter you could stop here, because the averaged switch gave the same result with less work.

State-space averaging is worth the effort because it is a recipe. It works for every converter with two switching states, with all parasitic resistances, and a computer can do the algebra.

## 63. Linearization with State-Space Averaging
**Clicks 1 to 4:** the recipe in four steps.

The state variables are the inductor current and the capacitor voltage. They describe the stored energy and cannot jump. In the figure every state is one point of the plane.

In each switch position the converter is a linear circuit with its own equation. The equation gives the velocity of the point:

- **Switch on, green:** the point moves towards the green cross, the end state if the switch stayed closed.
- **Switch off, red:** it moves towards the red cross, zero voltage and zero current.
- **Average, purple:** $d$ times the green velocity plus $1-d$ times the red one. The arrow head lies on the line between the other two, divided in the ratio of the times.

The real path zigzags along the dashed purple curve, which is the solution of the averaged equation. Increase the number of switchings per oscillation: the zigzag becomes smaller. Reduce it: the average is no longer a good description. This is why the switching frequency must be far above the resonance frequency of the filter.

Linearizing this averaged equation is the last step. It follows in the slides "Use Small signal model" and "Small Signal Model to Get AC Transfer Function".

## 64. Linearization with State-Space Averaging
**Clicks 2 and 3:** each switch position gives a set of first-order equations. For a buck converter $x$ has two elements, $x_1 = i_L$ and $x_2 = v_C$. Then $A$ is a $2\times2$ matrix, and $B$ has two rows.

To find a row, write KVL for the loop with the inductor to get $\dot x_1 = v_L/L$, and KCL for the node of the capacitor to get $\dot x_2 = i_C/C$. Express $v_L$ and $i_C$ only with states and the input $v_d$.

The figure shows both circuits of a buck converter. The parts without current are grey. The filter is the same in both, only the source is missing in the lower one.

## 65. Example
Mohan's Example 10-1 is the forward converter whose Bode plots you have seen. For an ideal buck without parasitic resistances the matrices are short, so try them first.

**Click 1:** KVL around the inductor and KCL at the capacitor, for the two circuits of the previous slide. The second equation is the same in both.

**Click 2:** divide by $L$ and by $C$ and read the coefficients. The first row belongs to $\dot x_1$, the second to $\dot x_2$, the columns to $x_1$ and $x_2$.

**Click 3:** the structure does not change with the switch, only the source is connected or not. This is special to the buck family. In a boost converter $A_1$ and $A_2$ differ.

## 66. Linearization with State-Space Averaging
**Click 2:** the switch spends the fraction $d$ of the period in the first position and $1-d$ in the second, so the matrices are averaged with these weights.

**Click 3:** the averaged equation describes the **whole period**. The remark "for switch off" on the slide does not belong there.

For the buck: $A = A_1$ and $B = dB_1$. The averaged converter behaves like the filter with the input $d\,v_d$, as we found with the transformer model. Note that $d$ is still a variable and is multiplied by $v_d$ or by $x$. The equation is averaged, but not yet linear.

In the figure the current rises with one slope and falls with the other. Seen over many periods it follows the dashed line, whose slope is the weighted average. The same holds for the capacitor voltage. This is why the averaging of the matrices is allowed, as long as the states change little within one period.

## 67. Similar calculations for the output voltage
The output voltage is not always a state variable. With an ESR the output is the capacitor voltage plus the drop on $r_C$, so it depends on both states. The row vector $C$ collects these factors, and it may differ between the two switch positions.

For the ideal buck the output is the capacitor voltage and $C_1 = C_2 = [\,0 \;\; 1\,]$.

Do not confuse this vector $C$ with the capacitance. The notation is common in control theory, and only the context tells the difference.

**Click 1:** the capacitor carries the inductor current minus the load current. Its voltage $x_2$ plus the drop on $r_C$ is the output voltage. **Click 2:** solve for $v_o$. For the example, $C_1 = C_2 = [\,9.5\ \text{m}\Omega \;\; 0.952\,]$. The first element is a resistance, because it turns the current $x_1$ into a voltage. With $r_C = 0$ the ideal case remains.

## 68. Similar calculations for the output voltage
The output is averaged with the same weights as the states. In the forward converter of the example $r_C$, $R$ and the capacitor are connected in the same way all the time, so $C_1 = C_2 = C$ and the averaging changes nothing.

In a flyback or boost converter with ESR the diode current reaches the output only during one part of the period. Then $C_1 \ne C_2$, and the difference $C_1 - C_2$ appears later in the transfer function.

## 69. Use Small signal model
**Click 1:** put $x = X + \tilde x$ and $d = D + \tilde d$ into the averaged equation, and keep the input voltage constant.

**Click 2:** the bracket is the effect of the duty cycle. A longer on-time gives more weight to the first set of matrices and less to the second, so the differences $A_1 - A_2$ and $B_1 - B_2$ appear. Products of two variations are neglected.

**Click 3:** in steady state nothing changes, so $AX + BV_d = 0$. These terms cancel, and what remains is the small-signal equation:

$$\dot{\tilde x} = A\tilde x + [(A_1-A_2)X + (B_1-B_2)V_d]\,\tilde d$$

## 70. Steady State DC Voltage Transfer Function
**Click 1:** from $AX + BV_d = 0$ follows $X = -A^{-1}BV_d$, and with $V_o = CX$ you get the result on the slide. The formula gives the operating point of any converter, with the losses in the resistances included.

The figure shows the formula calculated for three converters, for every duty cycle. For the buck-boost it shows the size of the voltage.

- **Dashed, no losses:** the known ratios $D$, $1/(1-D)$ and $D/(1-D)$.
- **Solid, with the resistance of the coil:** the ratio of the boost does not go to infinity. It has a maximum of about 3.2 near $D=0.84$ and then falls to zero, because the coil current and its voltage drop become very large.

The resistance is in the matrices $A_1$ and $A_2$. No new derivation is necessary.

## 71. Small Signal Model to Get AC Transfer Function
**Click 1:** transform the small-signal equation with $s$: $(sI - A)\,\tilde x = [\dots]\,\tilde d$. Solve for $\tilde x$ and put it into the output equation $\tilde v_o = C\tilde x + (C_1 - C_2)X\,\tilde d$:

$$T_p(s) = C[sI-A]^{-1}[(A_1-A_2)X + (B_1-B_2)V_d] + (C_1-C_2)X$$

The last term stands outside the product, so ignore the extra bracket at the end of the slide. The poles of $T_p$ are the eigenvalues of $A$. They belong to the averaged circuit and depend on the load and, for boost and flyback, also on $D$.

The figure shows the formula for a buck and a boost converter with the same parts (12 V, 50 µH, 100 µF, 6 Ω, $D=0.5$).

- **Buck:** $A_1=A_2$. Two poles, the phase ends at $-180°$.
- **Boost:** $A_1\ne A_2$, the term $(A_1-A_2)X$ stays. It brings a zero in the right half plane, at 4.8 kHz. The phase falls to $-270°$ although the gain falls more slowly. The resonance is lower because the filter is connected to the output only half of the time.

## 72. Small Signal Model: Test with the Ideal Buck
A formula with matrices is easy to use wrongly. Test it with a converter whose answer you know.

**Clicks 1 and 2:** the steady state gives the average inductor current and the output voltage of the buck converter.

**Click 3:** the terms with $A_1 - A_2$ and $C_1 - C_2$ vanish, and $B_1 - B_2 = B_1 = [\,1/L \;\; 0\,]^T$.

**Click 4:** invert the $2\times2$ matrix: exchange the diagonal elements, change the sign of the others and divide by the determinant $\Delta$.

**Click 5:** the row $C = [\,0 \;\; 1\,]$ selects the second line and $B_1$ the first column, so only the element $1/C$ remains. This is the same transfer function as from the averaged switch.

The figure tests the result against a simulation of the switching circuit (8 V, 5 µH, 2 mF, here at 50 kHz so that the ripple can be seen). The duty cycle makes a small step. The dashed line is the answer of $T_p$. It passes through the middle of the ripple of $i_L$ and lies on $v_o$. The final value rises by $V_d\,\Delta d$. A larger $R$ means less damping, and the output rings longer.

## 73. Example (Mohan 10-1)
**Click 1:** the state variables are $x_1$, the inductor current, and $x_2$, the voltage on the ideal part of the capacitor, without the drop on $r_C$.

The primary switch connects $V_d$ to the transformer. With the ratio 1:1 the secondary has the same voltage, the upper diode conducts and feeds the filter. When the switch opens, the vertical diode carries the inductor current.

The third winding that resets the core is not drawn. It has no influence on the output, as long as the core is reset in every period.

## 74. Example (Mohan 10-1)
**Click 1:** the source is connected to the filter. KVL around the outer loop and KVL around the capacitor and the load give

$$-V_d + r_Lx_1 + L\dot x_1 + R(x_1 - C\dot x_2) = 0$$
$$-x_2 - Cr_C\dot x_2 + R(x_1 - C\dot x_2) = 0$$

The current in $R$ is the inductor current minus the capacitor current. Solve the second equation for $\dot x_2$ first, then put it into the first. You obtain $A_1$ and $B_1 = [1/L \;\; 0]^T$.

## 75. Example (Mohan 10-1)
**Click 1:** the freewheeling diode shorts the input of the filter. The circuit is the same as before with $V_d = 0$. Therefore

$$A_2 = A_1, \qquad B_2 = 0, \qquad C_2 = C_1$$

This makes the example easy: all terms with $A_1 - A_2$ and $C_1 - C_2$ vanish. The duty cycle enters only through $B_1V_d$. In a flyback converter the inductor is connected to the output only when the switch is off, $A_1$ and $A_2$ differ, and the right-half-plane zero appears.

## 76. Example (Mohan 10-1)
**Click 2:** the matrices give the output with the parasitic resistances. **Clicks 3 and 4:** if they are small, $V_o/V_d = D$.

With the numbers of the example, $(R + r_C)/(R + r_C + r_L) = 0.21/0.23 = 0.913$, so 5 V from 8 V needs $D = 0.685$ instead of 0.625.

A remark on accuracy: at dc no current flows in the capacitor, so $r_C$ cannot have an influence. The exact result is $D\,R/(R + r_L)$, which gives 0.909 and $D = 0.688$. The formula on the slide comes from matrices simplified with $r_C + r_L \ll R$.

The figure uses $V_o = DV_d - r_L I_o$. With $D = 0.625$ the output falls by 20 mV per ampere and reaches 4.5 V at 25 A. The controller must raise $D$ to 0.6875 to get back to 5 V. This is the reason why the duty cycle in the simulations of this lecture is 0.688. (With a fixed resistor of 0.2 Ω instead of a fixed current the voltage is 4.55 V, since the current falls as well.)

## 77. Example (Mohan 10-1)
**Click 2:** with $A_1 = A_2$ and $C_1 = C_2$ the general formula shrinks to $T_p = C[sI-A]^{-1}B_1V_d$. The inverse of a $2\times2$ matrix gives a second-order denominator.

**Clicks 3 and 4:** the denominator is the standard form of an oscillating system with damping. The numerator contains the ESR zero.

The result agrees with the one from the averaged switch, with $r_L$ added to the damping. Here the numerator has the correct $s r_C C$.

## 78. Example (Mohan 10-1)
**Click 1:** compare the last terms: $\omega_0^2 = 1/LC$. **Click 2:** compare the terms with $s$: $2\xi\omega_0 = 1/RC + (r_C + r_L)/L$.

All three resistances contribute to the damping. A heavier load, smaller $R$, damps more. The dangerous case for a real converter is therefore light load, where only the parasitic resistances are left.

The figure separates both parts for the example. The parasitic resistances give 0.30 at every load, the load resistor adds 0.125 at 0.2 Ω and almost nothing at light load. Without the parasitic resistances the damping would go to zero. Above about 5 Ω the diode stops the current and the converter leaves this model.

## 79. Example (Mohan 10-1)
Only the form has changed: $1 + s r_C C = (s + \omega_z)/\omega_z$ and $1/LC = \omega_0^2$. This is the function of the case study earlier in the lecture, now derived.

In this form you can draw the Bode plot without calculation: start at $20\log V_d$, bend down by 40 dB per decade at $\omega_0$, and bend up by 20 dB per decade at $\omega_z$.

## 80. Example (Mohan 10-1)
The values of the example again. The results: $\omega_0 = 10^4$ rad/s, $\omega_z = 5\cdot10^4$ rad/s, $\xi = 0.425$ and a dc gain of 8, or 18.1 dB.

Exercise: which component would you change for a faster converter? A smaller $L$ or $C$ moves $\omega_0$ up. With $C$ reduced to 1 mF and the same ESR, $\omega_0$ becomes $1.41\cdot10^4$ and $\omega_z$ becomes $10^5$ rad/s. The price is a larger output ripple.

The figure shows these numbers in time, without a controller. The duty cycle jumps from 0.6875 to 0.7275, and the output goes from 5.0 to 5.29 V. The damping of 0.425 alone would give an overshoot of 23 %, the ESR zero makes it 25 %. The peak comes after 0.31 ms. The averaged model runs exactly through the middle of the switched simulation.

## 81. Example (Mohan 10-1)
Verify the plot with the asymptotes. From $10^4$ to $5\cdot10^4$ rad/s are 0.7 decades. With −40 dB per decade the gain should fall by 28 dB, from 18 to −10 dB. The exact curve shows −7 dB at $\omega_z$, 3 dB above the corner of the asymptotes, as expected at a single zero.

From there it falls with 20 dB per decade: at $10^6$ rad/s, 1.3 decades later, the asymptote gives −36 dB, and so does the curve.

## 82. Example (Mohan 10-1)
The phase follows from the pole pair and the zero. At $\omega_0$ the poles give −90°, and the zero already +11°, so the curve passes −79°. At $\omega_z$ the zero gives +45°. At $10^6$ it reaches +87°, and the total approaches −90°.

For the controller this means: around 5 to 10 kHz the power stage has a phase of −131° to −121°. With an integrator (another −90°) you need a boost of 76° to 86° for a margin of 45°. This is at the limit of type 2, so choose type 3.

## 83. Flyback Converter
The derivation for the flyback follows the same recipe, but now $A_1 \ne A_2$ and $C_1 \ne C_2$. The term $(A_1 - A_2)X$ contains the steady-state inductor current, and it produces the zero in the right half-plane.

For a flyback converter $\omega_{z2} = \frac{(1-D)^2R'}{D\,L}$, with the load $R'$ referred to the side where $L$ is measured. The zero moves to **lower** frequency at high load and at high duty cycle. Design the loop for full load and minimum input voltage, which is the worst case.

The curves are calculated for $L = 100$ µH. At 5 Ω the zero falls from 7.2 kHz at $D = 0.4$ to 2.1 kHz at $D = 0.6$.

## 84. Flyback Converter
**Click 1:** the values that you need for the design: 26.5 dB at dc, a sharp resonance at 785.6 rad/s (125 Hz), and 0 dB at about $3.8\cdot10^3$ rad/s (0.6 kHz).

The narrow peak is dangerous. If you lower the loop gain to get a crossover below the resonance, the peak may rise above 0 dB again, and the loop has a second crossover with a phase near −180°. Put the crossover clearly above the resonance, or far enough below it that the peak stays under 0 dB.

## 85. Flyback Converter
**Click 1:** between $10^3$ and $4\cdot10^4$ rad/s the phase lies between −170° and −140°. An integrator would take another 90°, so a margin of 45° needs a boost of about 100° or more: type 3.

Many flyback converters use peak current control instead. The inner current loop removes the double pole, the power stage behaves like a first-order system, and a type 2 network is enough. The right-half-plane zero remains, and it still limits the crossover.
