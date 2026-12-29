## 2. Line Frequency Diode Rectifiers
The box stands for any diode rectifier. AC enters on the left, DC leaves on the right, and the capacitor smooths the output voltage $v_d$.

*Line frequency* means that the diodes turn on and off once per grid period, driven by the grid itself. The circuit is cheap, robust and efficient, but nothing in it can be controlled: the output voltage follows the grid voltage, and the shape of the line current follows from the load.

## 3. Line Frequency Diode Rectifiers
An ideal rectifier behaves like a resistor towards the grid and like a battery towards the load.

- Click 1: ripple-free output, so the load sees pure DC.
- Click 2: sinusoidal input current in phase with the voltage, so the power factor is 1.
- Clicks 3 and 4: little loss and small size.

The diode rectifiers of this lecture reach the third and fourth goals easily and fail at the second. Judge each circuit that follows against this list.

## 4. Simplest Case: One diode with resistive load
The ideal diode conducts when the current is positive and blocks when its voltage is negative. In the positive half cycle it conducts and $v_d = v_s$. In the negative half cycle it blocks, the current is zero and the diode takes the whole negative voltage. The current $i = v_d/R$ has the same shape as $v_d$.

The average is the area of one half sine divided by the full period:

$$V_d = \frac{1}{2\pi}\int_0^{\pi}\sqrt2 V_s\sin\theta\,d\theta = \frac{\sqrt2}{\pi}V_s = 0.45\,V_s$$

For 230 V this gives 103.5 V. The diode must block the peak, 325 V. The line current has a DC component, which is bad for a transformer.

## 5. One Diode with R-L Load
The inductor in series changes when the current stops. While the diode conducts,

$$v_s = L\frac{di}{dt} + R\,i$$

The current starts from zero and cannot jump. It rises more slowly than the voltage and reaches its peak later. The interesting question is what happens at $\pi$, when the source voltage becomes negative but the current is still positive. Look at the next slide before you try the interactive page.

## 6. One Diode with R-L Load
Follow the three time marks.

- **0 to $t_1$:** $v_s > v_R$, so $v_L$ is positive and the current rises. Area A stores energy in the inductor.
- **$t_1$ to $t_2$:** $v_R > v_s$. The current falls, and the inductor voltage reverses to keep it going. The current peak is at $t_1$, where $v_L = 0$.
- **$t_2$ to $t_3$:** the source is negative, but the inductor still drives current, so the diode stays on and $v_d$ follows $v_s$ below zero.

At $t_3$ the current reaches zero and the diode blocks. The current starts and ends at zero, so $\int v_L\,dt = 0$: area A equals area B. After $t_3$ the diode carries the full negative source voltage.

## 7. R-L Load, live
Start with the R-L preset: with 10 Ω and 40 mH the diode conducts until about 233° and the average output falls from 103.5 V to 82.7 V.

- Increase $L$: the current stops later, the negative piece of $v_d$ grows, and the average falls.
- Decrease $L$ towards zero: you return to the resistive case with 180° conduction.

Check in every case that the areas A and B stay equal. That condition alone fixes the instant of turn-off.

## 8. One Diode with R-L Load
The diode turns off when its *current* reaches zero, not when the source voltage does. Commutation is the general name for the transfer of current from one device to another. Here there is no second device, so the current simply dies out.

The average output is

$$V_d = \frac{1}{2\pi}\int_0^{t_3}\sqrt2V_s\sin\theta\,d\theta = \frac{\sqrt2V_s}{2\pi}\,(1-\cos t_3)$$

For $t_3 = \pi$ this is $0.45V_s$. For the waveform on slide 6, $t_3 = 217°$ and the average is 90 % of that. The part of $v_d$ between $\pi$ and $t_3$ is negative and subtracts. The average over $L$ is zero, so the load resistor receives this same average.

## 9. One Diode with back-emf (i.e. DC Motor)
The load is now a DC voltage $E_d$, for example the back-emf of a motor or a battery that is being charged. The inductor limits the current.

Before conduction the current is zero, so $v_L = 0$ and the diode sees $v_s - E_d$. It turns on when this becomes positive, at

$$\theta_1 = \sin^{-1}\frac{E_d}{\sqrt2 V_s}$$

For $E_d = 200$ V and $V_s = 230$ V this is 38°. Without the inductor the current would be limited only by the small resistances of the circuit.

## 10. One Diode with back-emf (i.e. DC Motor)
- **$t_1$:** $v_s$ rises above $E_d$, the diode turns on, and $v_L = v_s - E_d$ is positive.
- **$t_2$:** $v_s = E_d$ again. The inductor voltage is zero, so the current is at its peak.
- **$t_3$:** the negative area B has cancelled area A. The current is zero and the diode blocks.

Note that the current peak is at $t_2$, not at the peak of the voltage. The current depends on the area under $v_L$, not on its momentary value.

When the diode is off, it sees $v_s - E_d$. The largest reverse voltage is $\hat V_s + E_d$, here $325 + 200 = 525$ V. The back-emf raises the voltage rating of the diode.

## 11. Back-emf Load, live
The preset is a 200 V load with 20 mH. The diode turns on at 38° and off at 199.5°.

- Raise $E_d$ towards 325 V: the conduction interval shrinks and the current becomes a small, short pulse.
- Set $E_d$ to zero: the inductor alone makes the diode conduct for the whole period, and the current never becomes negative.
- Change $L$ with $R = 0$: the height of the current changes, but the angles do not. The equal-area condition does not contain $L$.

## 12. Single-Phase Diode Rectifier
The bridge is so common that you buy it as one part. The square module with four terminals screws onto a heat sink; the flat one goes into a circuit board. Two terminals are marked with ~ for the AC side, the others with + and −.

Check two ratings: the average output current and the repetitive peak reverse voltage. On a 230 V line the peak is 325 V, and transients come on top, so devices of 600 V to 1000 V are usual. Two diodes conduct at a time, so the loss is about $2V_F I_d$, roughly 2 W per ampere.

## 13. Single-Phase Diode Rectifier
The bridge uses both half cycles. In the positive half cycle the current leaves through one upper diode and returns through the lower diode of the other leg. In the negative half cycle the other pair conducts. The load current keeps its direction.

$L_s$ is not a component you add. It represents the inductance of the transformer and the lines. We set it to zero first, because then the diodes switch instantly and the voltages are easy to find. Later we put it back and see the effect.

## 14. Single-Phase Diode Rectifier
The current source represents a load with a large series inductor. Its current has no time to change within a half cycle.

- $v_s > 0$: $D_1$ and $D_2$ conduct. Then $v_d = v_s$ and $i_s = +i_d$.
- $v_s < 0$: $D_3$ and $D_4$ conduct. Then $v_d = -v_s$ and $i_s = -i_d$.

So $v_d = |v_s|$. A blocking diode sees the peak $\sqrt2V_s$, half of what the center-tap circuit of a later slide requires.

## 15. Single-Phase Diode Rectifier
The same circuit is easier to read in this form. $D_1$ and $D_3$ have their cathodes joined at $P$. The one with the higher anode voltage conducts, and its voltage blocks the other. $D_4$ and $D_2$ have their anodes joined at $N$. The one with the lower cathode voltage conducts.

So the upper group always selects the most positive line terminal and the lower group the most negative. You will use exactly this rule for the three-phase bridge, with three diodes per group instead of two.

## 16. Single-Phase Diode Rectifier
**Average voltage.** The output is a rectified sine with period $\pi$:

$$V_d = \frac1\pi\int_0^\pi\sqrt2V_s\sin\theta\,d\theta = \frac{2\sqrt2}{\pi}V_s = 0.9\,V_s$$

This is 207 V for a 230 V grid, twice the half-wave value.

**Input current.** With constant load current it is a square wave: $+I_d$ in the positive half cycle and $-I_d$ in the negative one.

**THD.** Every square wave has a THD of 48.3 %. The next two slides derive it.

## 17. Single-Phase Diode Rectifier
The left plot shows the square current $i_s$ and its fundamental $i_{s1}$. The fundamental is in phase with $v_s$, so $\phi_1 = 0$ and $DPF = 1$. The spectrum contains only odd harmonics, and each has the size $1/h$ of the fundamental.

The RMS value is $I_s = I_d$, and $I_{s1} = \dfrac{2\sqrt2}{\pi}I_d$. Insert both into $THD = \sqrt{I_s^2-I_{s1}^2}/I_{s1}$. The square in the numerator applies to the whole fraction:

$$THD = \frac{\sqrt{1-\left(\frac{2\sqrt2}{\pi}\right)^2}}{\frac{2\sqrt2}{\pi}}$$

## 18. Single-Phase Diode Rectifier
With numbers: $2\sqrt2/\pi = 0.90$ and $1 - 0.81 = 0.19$, so the THD is $0.436/0.9 = 0.484$. Without rounding it is 0.483.

The power factor is $PF = DF \cdot DPF = 0.9 \cdot 1 = 0.9$. This sounds acceptable, but a third harmonic of 33 % exceeds many limits for equipment connected to the grid. The current also depends on the assumption of a large DC inductor. With a capacitor filter it is much worse, as you will see on slide 37.

## 19. Short Review of Fourier Series
The statement holds for the periodic waveforms of this course. A periodic wave is a sum of sines whose frequencies are multiples of the basic frequency. A non-periodic signal needs a continuous range of frequencies.

Why is this useful for us? Linear circuits answer each sine separately. If we know the spectrum of a rectifier current, we can calculate the voltage drop, the loss and the filter effect for each harmonic and add the results.

## 20. Fourier Series
The animation builds a square wave from its odd harmonics: $\sin\theta$, then $\tfrac13\sin3\theta$, $\tfrac15\sin5\theta$, $\tfrac17\sin7\theta$, all multiplied by $4/\pi$. Each circle turns faster and is smaller than the one before. The height of the last point draws the wave.

With every new harmonic the flat part becomes flatter and the edge steeper. The links lead to further demonstrations, including sound, where you can hear what harmonics do.

## 21. Fourier Series
Each coefficient answers the question: how much of this sine or cosine is contained in $f$? You multiply $f$ by that function and average. All other frequencies cancel, since sines and cosines of different orders are orthogonal.

**Example: the square current.** The wave is odd, so all $a_n$ are zero, and

$$b_n = \frac{2}{\pi}\int_0^\pi I_d\sin(nx)\,dx = \frac{2I_d}{n\pi}\,(1-\cos n\pi)$$

For even $n$ this is zero. For odd $n$ it is $4I_d/(n\pi)$. The coefficient is a peak value; divide by $\sqrt2$ for RMS.

## 22. Fourier Synthesis of the Line Current, live
Each arrow stands for one harmonic. Arrow $h$ turns $h$ times as fast as the first and is $h$ times shorter. Placed end to end, their tip has the height of the current.

- Move the slider from 1 upwards. The THD of the sum climbs towards 48.3 %. The third harmonic alone already gives 33 %.
- The overshoot at the edges does not disappear with more harmonics. It only becomes narrower. This is the Gibbs effect.
- Switch to the three-phase current. The orders 3, 9 and 15 are missing, and the limit is 31.1 %. You will need this in the next lecture.

## 23. Some Important Functions
Symmetry tells you which coefficients are zero before you integrate.

- **Even function:** a mirror image about the vertical axis. It needs only cosines.
- **Odd function:** it needs only sines.
- **Half-wave symmetry:** the second half period is the negative of the first. There are no even harmonics and no DC. Every normal rectifier bridge has it, because it treats both half cycles equally.
- **Even quarter-wave:** both properties, so only odd cosines remain.

The choice of $t = 0$ decides whether a wave is even or odd. The amplitudes of the harmonics and the half-wave symmetry do not depend on it. Choose the origin that saves work.

## 24. Effect of Line Inductance
With $L_s$ in the line, a square current would need an infinite voltage at the edges, since $v = L_s\,di/dt$. So $i_s$ needs a finite time to go from $-I_d$ to $+I_d$.

But the load current $I_d$ is constant and has to flow. During the transition, the old pair of diodes still carries a part of it while the new pair takes over. For a short time all four diodes conduct. This transfer is the commutation, and its length is the angle $u$.

## 25. Let's start with a simple circuit
We study the process first in a circuit with only two diodes.

- **$v_s < 0$:** $D_2$ carries $I_d$, $i_s = 0$ and $v_d = 0$. $D_1$ blocks.
- **Commutation, just after $v_s$ becomes positive:** $D_1$ turns on. $D_2$ still conducts, so $v_d = 0$ and the full source voltage lies across $L_s$. The current $i_s$ rises, and $D_2$ carries $I_d - i_s$.
- **$i_s = I_d$:** the current of $D_2$ has reached zero and it blocks. Now $v_d = v_s$, and $v_L = 0$ since $i_s$ is constant.

At $\pi$ the reverse takes place: $v_s$ becomes negative and brings $i_s$ back to zero, while $D_2$ takes over.

## 26. Voltage Waveforms
Compare the three plots during $0 < \omega t < u$. The output $v_d$ stays at zero although $v_s$ is already positive. The missing piece of the sine appears across the inductor as area $A_u$. During this time $i_s$ rises from 0 to $I_d$ along $1-\cos\omega t$.

After $\pi$ the source is negative and $i_s$ falls to zero during another angle $u$. The output is zero anyway in this half cycle, because $D_2$ conducts. So this second commutation costs no output voltage. Only one area $A_u$ per period is lost.

## 27. Commutation with Two Diodes, live
The preset has $L_s = 5$ mH and $I_d = 20$ A, so $\omega L_s = 1.57$ Ω. The page shows $u = 25.4°$ and an average of 98.5 V instead of 103.5 V.

- Double $I_d$: the lost voltage doubles from 5 V to 10 V, but $u$ grows less than double, because the sine is larger later in the cycle.
- Set $L_s = 0$: $u$ disappears and the current becomes a square pulse.

Press Play in slow mode and watch both diodes conduct during $u$.

## 28. How to calculate the commutation period (u)?
During commutation the source voltage drives the current in $L_s$:

$$\sqrt2V_s\sin\omega t = \omega L_s\frac{di_s}{d(\omega t)}$$

Integrate from 0 to $u$ on the left, and from 0 to $I_d$ on the right:

$$\sqrt2V_s(1-\cos u) = \omega L_s I_d$$

Solve for $\cos u$ to get the slide. A larger $L_s$ or $I_d$ needs more volt-seconds, so $u$ grows. A larger $V_s$ delivers them faster, so $u$ shrinks.

**Example:** 230 V, 50 Hz, 5 mH, 20 A give $\cos u = 1 - 31.4/325.3 = 0.903$, so $u = 25.4°$ or 1.41 ms.

## 29. How does the average voltage changes?
Without $L_s$ the average is half of the bridge value, $0.45V_s$. The area lost is $A_u = \int_0^u\sqrt2V_s\sin\theta\,d\theta = \omega L_sI_d$, once per period of $2\pi$. So

$$V_d = 0.45\,V_s - \frac{\omega L_s}{2\pi}I_d$$

For the example, the loss is $1.571\cdot20/2\pi = 5.0$ V.

The drop is proportional to the current, just like the drop of an internal resistance of value $\omega L_s/2\pi$. But this resistance produces no heat. It only describes voltage that never reaches the output.

## 30. What about commutation in single phase rectifier?
Back to the full bridge. Before the zero crossing $D_3$ and $D_4$ carry $I_d$ and $i_s = -I_d$. When $v_s$ becomes positive, $D_1$ and $D_2$ turn on as well.

With all four diodes on, the DC output is short-circuited: $v_d = 0$. The AC terminals of the bridge are short-circuited too, so the full $v_s$ lies across $L_s$. The commutation ends when $i_s$ reaches $+I_d$ and the currents of $D_3$ and $D_4$ become zero.

## 31. Voltage-Current Waveforms
The picture repeats every half cycle now. After each zero crossing of $v_s$ the output stays at zero for the angle $u$, and the current swings from one sign to the other.

Compare it with the two-diode circuit. The current changes by $2I_d$, not by $I_d$, so the area is

$$A_u = 2\omega L_sI_d, \qquad \cos u = 1-\frac{2\omega L_sI_d}{\sqrt2V_s}$$

The edges of $i_s$ are now sloped. This reduces the high harmonics, but the fundamental lags the voltage by roughly $u/2$. So $L_s$ improves the THD and lowers the displacement power factor.

## 32. Commutation in the Bridge, live
With the same 5 mH and 20 A as before, the bridge needs $u = 36.2°$, and the output falls from 207 V to 187.1 V.

- The loss of 20 V is four times that of the two-diode circuit: twice the current change, and twice per period.
- The THD falls from 48.3 % to about 35 %, while the displacement power factor falls from 1 to about 0.91.

Look at the spectrum while you change $L_s$: the high orders shrink first.

## 33. How does the average voltage changes?
Take the ideal value and subtract the lost area. The period of $v_d$ is $\pi$, and one area $A_u = 2\omega L_sI_d$ is lost in each:

$$V_d = 0.9V_s - \frac{A_u}{\pi} = 0.9V_s - \frac{2\omega L_s}{\pi}I_d$$

**Example:** $207 - 2\cdot1.571\cdot20/\pi = 207 - 20 = 187$ V.

Compared with the two-diode circuit, one factor of 2 comes from the change from $-I_d$ to $+I_d$, the other from two commutations per period.

## 34. Rectifier with DC Side Voltage
Now the load is a DC voltage instead of a constant current. This is the model of a rectifier with a large filter capacitor, the most common input circuit of electronic equipment. If the capacitor is large, its voltage $V_d$ is almost constant.

The diodes can conduct only while $|v_s|$ is higher than $V_d$, or while $L_s$ still carries current. $L_s$ is the only element that limits the current. This is the back-emf circuit of slide 9, used in both half cycles.

## 35. Can you plot the voltage waveforms?
Three angles describe one pulse.

- $\theta_b$, begin: $|v_s| = V_d$, so $\theta_b = \sin^{-1}\!\left(V_d/\sqrt2V_s\right)$.
- $\theta_p$, peak: $|v_s|$ has fallen to $V_d$ again, so $\theta_p = \pi - \theta_b$.
- $\theta_f$, final: area B equals area A and the current is zero.

In this plot $V_d$ is 87 % of the peak, which gives $\theta_b = 60.5°$, $\theta_p = 119.5°$ and $\theta_f = 150°$. The dashed line is the average current $I_d$, which the load takes. The pulse must be much higher than this average, because it flows only for a part of the time.

In the second pulse $v_L$ has the opposite sign, since the line current flows in the other direction.

## 36. Average current
Integrate $i(\theta) = \dfrac{1}{\omega L_s}\int_{\theta_b}^{\theta}\left(\sqrt2V_s\sin\alpha - V_d\right)d\alpha$ over the pulse and divide by $\pi$. There is no simple formula for $\theta_f$, so books give the result as a curve of $V_d$ against $I_d$, scaled by the short-circuit current.

With $V_d = 0$ the whole source voltage lies across $L_s$. The line current is then a sine with the RMS value $V_s/(\omega L_s)$, the value on the slide. The *average* of the rectified current is $2\sqrt2/\pi = 0.9$ times that. So read the slide as the RMS short-circuit current, which is a convenient reference.

## 37. Rectifier with a Capacitor Filter, live
Choose the filter and look at both sides of the converter.

- **C:** the load voltage is smooth, but the grid current flows in short pulses. With 470 µF and 100 Ω the peak is 28.5 A, the THD is 157 % and the power factor is only 0.54.
- Increase C: the ripple falls, the pulses become shorter and higher, and the THD rises.
- **L:** the current comes closer to a square wave, and the average voltage is lower than with the capacitor.
- **LC:** a compromise that costs a large inductor.

A good DC voltage and a good line current pull in opposite directions. Power factor correction circuits solve this conflict.

## 38. Some Alternative Topologies
The bridge is the standard, but two other circuits are worth knowing. The center-tap rectifier saves diodes, which helps at low output voltage. The voltage doubler lets one supply work on both 115 V and 230 V.

## 39. Centre-Tap Rectifier
The secondary winding has a tap in its center (CT), which is grounded. The two halves give voltages of equal size and opposite sign, $V_{sec}/2$ each, seen from the tap.

In the positive half cycle the upper end is positive and $D_1$ conducts. In the negative half cycle the lower end is positive and $D_2$ conducts. Both feed the same output, so $R_L$ sees a full-wave rectified voltage with the amplitude of *half* the secondary winding. The fuse F protects the primary side.

## 40. Centre-Tap Rectifier
The same circuit with a filter capacitor. The dashed line is the rectified voltage without a capacitor. The solid line is the real output: the capacitor charges near each peak and discharges through the resistor between the peaks.

The ripple has twice the line frequency. With a load current $I$, the voltage falls by about

$$\Delta V \approx \frac{I}{2fC}$$

For 1 A at 50 Hz with 1000 µF this gives 10 V. A larger capacitor reduces the ripple but makes the diode current pulses shorter and higher.

## 41. Centre-Tap Rectifier
Compare both circuits for the same output voltage.

| | Center tap | Bridge |
|---|---|---|
| Diodes | 2 | 4 |
| Diodes in series with the load | 1 | 2 |
| Peak reverse voltage | $2\sqrt2V$ | $\sqrt2V$ |
| Transformer | needed, with a tap | optional |

$V$ is the RMS voltage of one half winding, or of the bridge input.

**Current waveform.** The primary current is the same in both. But each half of the secondary carries current only in one half cycle. With a constant load current the secondary winding must be rated for $1.57P_d$ instead of $1.11P_d$.

**Cost.** The center tap wins at low voltage and high current, for example 5 V at 20 A, where one diode drop less matters. The bridge wins at high voltage.

## 42. Voltage Doubler Rectifier
Older computer supplies have a small red slide switch at the back, marked 115 V and 230 V. It does not switch a transformer. It changes the rectifier circuit, as the next slide shows.

The danger is known: if the switch is set to 115 V and you connect the supply to 230 V, the DC voltage doubles to about 650 V and the capacitors fail. Modern supplies accept the whole range automatically.

## 43. Voltage Doubler Rectifier
**230 V position (switch open).** An ordinary bridge charges $C_1$ and $C_2$ in series to the peak: $\sqrt2\cdot230 = 325$ V.

**115 V position (switch closed).** The neutral line is connected to the midpoint of the capacitors. In the positive half cycle $D_1$ charges $C_1$ to $\sqrt2\cdot115 = 163$ V. In the negative half cycle $D_2$ charges $C_2$ to the same value. The output is the sum, again about 325 V. The two right-hand diodes never conduct.

So the DC/DC converter behind the rectifier sees the same input voltage in both countries.

## 44. Voltage Doubler, live
Follow the red path in both positions.

- **115 V:** one diode and one capacitor per half cycle. Each capacitor is charged only once per period, so its own ripple has the line frequency. The two ripples are shifted by half a period, and their sum has twice the line frequency.
- **230 V:** two diodes, both capacitors in series, charged twice per period.

Watch how short the charging intervals are. For the rest of the time the capacitors alone feed the load.

## 45. Quiz
Assume that the three phases feed equal rectifiers, each with constant load current. Each phase current is a square wave, shifted by 120°. Add them: at any instant two currents have one sign and one has the other, so the sum is $+I_d$ or $-I_d$.

The neutral current is a square wave with the height $I_d$ and *three times* the line frequency, 150 Hz. Its RMS value equals the phase current. With linear, balanced loads it would be zero. Slide 50 shows this with a capacitor load, where the result is even worse.

## 46. Effects of Single Phase Rectifiers
Many small single-phase rectifiers together disturb the network in three ways, and each has its own slide.

1. **Voltage waveform:** the harmonic currents cause voltage drops in the line inductance, so all neighbours receive a distorted voltage.
2. **Neutral current:** the third harmonics add up in the neutral.
3. **THD:** the harmonic currents heat cables and transformers and lower the power factor.

## 47. Effects of Single Phase Rectifiers
The line current $i_s$ of a rectifier with a capacitor is split into its parts. $i_{s1}$ is the fundamental and $i_{s3}$ the third harmonic. The distortion current is everything except the fundamental:

$$i_{dis} = i_s - i_{s1}$$

In this example the peak of $i_s$ is about 2.4 times the fundamental peak and the third harmonic is almost 80 % of the fundamental. Between the pulses $i_s$ is zero, so there $i_{dis} = -i_{s1}$ exactly.

Only $i_{s1}$ carries power. $i_{dis}$ has the RMS value $\sqrt{I_s^2-I_{s1}^2}$, and dividing it by $I_{s1}$ gives the THD.

## 48. Effects of Single Phase Rectifiers
The line inductance is split at the point of common coupling (PCC), where other equipment is connected. $L_{s1}$ belongs to the grid, $L_{s2}$ to the rectifier. The other customers receive

$$v_{PCC} = v_s - L_{s1}\frac{di_s}{dt}$$

The current pulse rises and falls quickly near the voltage peak, so $v_{PCC}$ becomes flat at the top. With a constant DC current, the commutation makes notches near the zero crossings instead.

A strong grid (small $L_{s1}$) suffers less. An extra inductor in $L_{s2}$ also helps, since it stretches the pulse.

## 49. Effects of Single Phase Rectifiers
The curve shows the voltage of phase $a$ and the neutral current of three equal single-phase rectifiers with capacitors. The neutral current makes three cycles in one line period: 150 Hz.

**Why?** The fundamentals are shifted by 120° and cancel. The third harmonics are shifted by $3\cdot120° = 360°$, so they are in phase and add. The same holds for the orders 9, 15 and so on.

If the pulses of the phases do not overlap, the neutral RMS current is $\sqrt3$ times the phase current. In this figure they overlap a little, and the factor is about 1.57. In old buildings the neutral conductor is often thinner than the phase conductors and has no fuse, so it can overheat without warning.

## 50. Neutral Line Current, live
The two arrow diagrams show the reason. On top, the three fundamentals always add up to zero. Below, the third harmonics point in the same direction, because each phase shift is multiplied by three.

- **Resistor:** no harmonics, no neutral current.
- **Rectifier with constant $I_d$:** the neutral carries a 150 Hz square wave with an RMS value equal to the phase current.
- **Rectifier with capacitor:** the pulses fill the gaps of each other. The neutral current is 1.73 times the phase current.

The factor $\sqrt3$ follows from the pulses that do not overlap: the squares of the three currents simply add.
