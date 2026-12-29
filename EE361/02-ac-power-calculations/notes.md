## 2. Why do we need AC?
The War of Currents ended with AC for one main reason: a transformer can change an AC voltage easily and with little loss. DC had nothing similar at that time. This lecture gives you the tools for calculating with AC: sinusoids, phasors, impedance, and active and reactive power.

## 3. Alternating-Current Grid
This is the short form of the argument from the first lecture. Power is voltage times current. A higher voltage carries the same power with less current, and the line loss falls with the square of the current. Thinner wires, longer distances and higher efficiency all follow from this one fact.

The figure sends 10 MW over the same line, 5 Ω per phase. At 15.4 kV the current is 375 A and the wires turn 2.1 MW into heat. Choose 154 kV: the current is ten times smaller, and the loss is a hundred times smaller, 21 kW. Only a transformer can change the voltage so easily, and a transformer needs AC.

## 4. Why do we need AC?
The sentence is usually attributed to Nikola Tesla, but nobody has found it in his writings. For this course it is still good advice. Energy is what we transport, and frequency decides how: at 50 Hz every voltage and current is a sinusoid, and inductors, capacitors, transformers and AC motors all depend on it.

## 5. Not only in Power Engineering
A sinusoid appears whenever a system with a spring-like restoring force swings: a pendulum, a string, an LC circuit. It is also the only periodic waveform that keeps its shape when you differentiate or integrate it.

Fourier showed that any periodic signal is a sum of sinusoids. MP3 and JPEG use this: they store the strong components and drop those that nobody hears or sees. We use it too. Once a circuit is solved for one sinusoid, it is solved for all of them.

The figure builds a square wave. The sinusoid with the frequency $f$ has the amplitude $4/\pi$, the next ones have $3f$ and $5f$ with one third and one fifth of it. Three terms already look like the square wave, twenty come close. Only the small overshoot at the jumps stays, however many terms you add.

## 6. Sinusoid
Sine and cosine have the same shape; cosine is only a quarter period earlier. You may choose either, but keep to one of them within a calculation. In this course phasors refer to the cosine, unless a slide says otherwise.

A rotating generator gives a sinusoid naturally: the flux through a turning coil changes with the cosine of its angle.

## 7. V(t) = V_max sin (omega t)
The argument $\omega t$ is an angle. It grows by $2\pi$ in one period $T$, so

$$\omega = 2\pi f = \frac{2\pi}{T}$$

For the 50 Hz grid $T = 20$ ms and $\omega = 314$ rad/s. For 60 Hz, $\omega = 377$ rad/s.

$V_{max}$ is measured from zero to the peak, not from peak to peak. Set your calculator to radians when you put in $\omega t$, and convert $\phi$ if it is given in degrees.

The figure has two scales below the axis: time for 50 Hz, and the angle $\omega t$. One period is 20 ms or $2\pi$.

## 8. Phase Difference: V(t) = V_max sin (omega t + phi)
The solid curve is $v_1 = V_m \sin\omega t$, the dashed one $v_2 = V_m \sin(\omega t + \phi)$. Find a zero crossing with rising slope. The dashed curve has it at $\omega t = -\phi$, so everything happens earlier by $\phi$: $v_2$ **leads** $v_1$.

The usual mistake is to read "further to the left" as "later". The horizontal axis is time, so left means earlier.

You can compare the phase of two signals only when they have the same frequency. In time, the shift is $\Delta t = \phi/\omega$; at 50 Hz, 90° are 5 ms.

## 9. Can you answer the following?
**Click 1 and 2.** $\cos(\omega t - \pi) = -\cos(\omega t)$: a shift by half a period turns the curve upside down.

**Click 3 and 4.** $\cos(\omega t - \pi/2) = \sin(\omega t)$: delay the cosine by a quarter period and it peaks at $\pi/2$, which is the sine.

**Click 5 and 6.** $\sin(\omega t + \pi/2) = \cos(\omega t)$: advance the sine by a quarter period and you get the cosine.

The figure appears with the first answer. Choose the identity with the buttons. The grey curve is the function without the shift, the red one moves by the angle in the brackets. Minus means later, so the curve moves to the right. The circle shows the same with an arrow. The cosine points to the right, the sine points down, because it lags by 90°. Minus turns the arrow clockwise, plus turns it anticlockwise. The next slide uses these axes.

A quick test without a figure: put in $\omega t = 0$ and look at the slope there.

## 10. Phase Difference
The axes are a graphical memory aid. $+\cos\omega t$ points to the right and $+\sin\omega t$ points **down**, because the sine lags the cosine by 90°, and lagging means turning clockwise.

Left: turning $+\sin$ by 180° leads to the dashed line, which is $-\sin$. So $\sin(\omega t \pm 180°) = -\sin\omega t$. Right: turning $+\cos$ by $-90°$ gives $+\sin$, so $\cos(\omega t - 90°) = \sin\omega t$.

A positive angle turns anticlockwise, a negative one clockwise.

## 11. What about sinusoid operations?
Two sinusoids of the same frequency always add up to one sinusoid of that frequency. In the picture of the last slide, 3 points right and 4 points down. The sum has the length $\sqrt{3^2 + 4^2} = 5$ and lies 53.1° below the cosine axis:

$$3\cos\omega t + 4\sin\omega t = 5\cos(\omega t - 53.1°)$$

**Click 1.** With another angle $\phi$ the arrows are not perpendicular, but the method is the same: draw both arrows and add them as vectors. This is what phasors do. The amplitudes do not simply add: 3 and 4 give 5, not 7.

## 12. Where does a phasor come from?
Euler's formula puts a point on the unit circle at the angle $\theta$. With $\theta = \omega t + \phi$ the point rotates, and its real part is a cosine.

**Click 1.** The exponential splits into two factors. $V_m e^{j\phi}$ holds what is special about this signal: its amplitude and phase. $e^{j\omega t}$ is the rotation.

**Click 2.** In a linear circuit with one frequency every voltage and current has the same factor $e^{j\omega t}$. It cancels in all equations, so we leave it out. What remains is the phasor. To return to time, multiply by $e^{j\omega t}$ and take the real part.

## 13. Phasors, live
The real axis points up here, so that you can follow the real part of the rotating arrow straight across to the waveform. The arrows turn anticlockwise and pass their peak when they point up.

The starting values are the example from two slides ago: $V_1 = 3\angle 0°$ is $3\cos\omega t$, and $V_2 = 4\angle{-90°}$ is $4\sin\omega t$. The red arrow is their sum, $5\angle{-53.1°}$, and the red curve is the sum of the two curves at every instant.

Try this:

- Press "dropped". The arrows stop, but the curves stay the same. The phasor keeps all the information.
- Set $V_2 = 0$ and move $\phi_1$ from 0 to 90°. The curve moves to the left: it leads.
- Set equal lengths and the angles 0° and 180°. The sum vanishes.

## 14. Phasors
A phasor is a complex number, so it can be written with a real part $x$ and an imaginary part $y$, and drawn as an arrow in a plane. It does not depend on time.

**Click 2.** The angle always means the same, but the length has two conventions. Circuit theory books use the peak value. Power engineers use the RMS value, because then $P = VI\cos\theta$ holds without a factor of one half. In this course the length is RMS. A phasor is only valid for one frequency; never add phasors of 50 Hz and 150 Hz.

## 15. Complex Numbers
The table shows that complex numbers are no stranger than negative ones. Multiplying by $-1$ turns the number line around, a rotation by 180°. Doing it twice brings you back.

Now ask for an operation that gives $-1$ when done **twice**: that is a rotation by 90°, and it is called $j$. So $j \times j = -1$ needs no mystery. The cycle $1, j, -1, -j$ is four quarter turns.

Mathematicians write $i$. Electrical engineers write $j$, because $i$ is the current.

## 16. Phasors
The rectangular form $x + jy$ and the polar form $r\angle\phi$ describe the same arrow. For $8 + j6$ in the figure, $r = \sqrt{64 + 36} = 10$ and $\phi = \tan^{-1}(6/8) = 36.9°$. Use rectangular for adding and subtracting, polar for multiplying and dividing:

$$r_1\angle\phi_1 \cdot r_2\angle\phi_2 = r_1 r_2\,\angle(\phi_1 + \phi_2)$$

Take care with $\tan^{-1}(y/x)$: it cannot tell $3 + j4$ from $-3 - j4$. If $x$ is negative, add 180°. Example: $-3 + j4 = 5\angle 126.9°$, not $5\angle{-53.1°}$. The function atan2 on a computer does this for you.

## 17. Phasors
This is the way back from polar to rectangular: $x = r\cos\phi$ and $y = r\sin\phi$, the two sides of the right triangle under the arrow. Together with Euler's formula, $z = r e^{j\phi}$.

Example: $10\angle 36.9° = 10\,(0.8 + j0.6) = 8 + j6$. You will meet this impedance again at the end of the lecture. Learn to change between the forms on your calculator; you will do it in every problem.

## 18. Phasors
**Click 2 to 4.** Differentiate the sine:

$$\frac{d}{dt}\sin(\omega t + \phi) = \omega\cos(\omega t + \phi) = \omega\sin(\omega t + \phi + 90°)$$

The amplitude is multiplied by $\omega$ and the angle grows by 90°. In the phasor domain both together are one multiplication, by $j\omega$.

This is the reason for using phasors: differential equations become ordinary algebra. Integration is division by $j\omega$, a turn by $-90°$. The price is that you see only the steady state, not what happens after switching on.

In the upper figure the derivative is divided by $\omega$, so that both curves have the same height. Where $i$ is flat, its derivative is zero, and the derivative peaks a quarter period earlier. Below, the same fact is one turn of the arrow by 90°.

## 19. Phasor Circuit Analysis: Inductor
An inductor opposes changes of its current: $v = L\,di/dt$. Replace $d/dt$ by $j\omega$ and you get $\mathrm{V} = j\omega L\,\mathrm{I}$.

The magnitude gives $V = \omega L\,I$, an "Ohm's law" with the reactance $X_L = \omega L$ in ohms. The $j$ tells you that voltage and current are 90° apart. The reactance grows with frequency: for DC an inductor is a wire, at high frequency it is almost open.

**Click 1.** The voltage of an inductor is the slope of its current, times $L$. At the top of $i$ the slope is zero, so $v = 0$. At the rising zero crossing the slope is largest, so $v$ peaks there, a quarter period before $i$.

**Click 2.** The short proof: write the current as $\mathrm I\,e^{j\omega t}$ and differentiate. The phasor $\mathrm I$ is a constant, only $e^{j\omega t}$ changes, and its derivative brings the factor $j\omega$. Then $e^{j\omega t}$ cancels on both sides.

## 20. Phasor Circuit Analysis: Inductor
On the left is the circuit in the time domain, on the right the same circuit with phasors. Only the symbols change: small $v$ and $i$ become $\mathbf{V}$ and $\mathbf{I}$, and $L\,d/dt$ becomes $j\omega L$.

The current enters at the $+$ terminal. This is the passive sign convention, and the signs in $v = L\,di/dt$ and in $P = VI\cos\theta$ are only right with it. Mark the polarity before you write any equation.

## 21. Phasor Circuit Analysis: Inductor
The current phasor lies at the angle $\phi$. Multiplying by $j\omega L$ turns it 90° forward, so the voltage stands perpendicular to it. Everything rotates anticlockwise with $\omega$, and the voltage passes first: the current **lags** by 90°.

The physical reason: at the current peak $di/dt = 0$, so the voltage is zero just then. Its own peak came a quarter period earlier, when the current was rising fastest.

## 22. Phasor Circuit Analysis: Capacitor
For the capacitor the roles are exchanged: $i = C\,dv/dt$, so $\mathrm{I} = j\omega C\,\mathrm{V}$ and

$$\mathrm{V} = \frac{1}{j\omega C}\,\mathrm{I} = -j\,\frac{1}{\omega C}\,\mathrm{I}$$

because $1/j = -j$. The reactance $1/(\omega C)$ falls with frequency: a capacitor blocks DC and passes high frequencies.

## 23. Phasor Circuit Analysis: Capacitor
Now the voltage lies at $\phi$ and the current is 90° ahead: the current **leads**. A capacitor must first receive charge before its voltage can rise, so the current comes first.

To remember both cases, use "ELI the ICE man". In an inductor L, the voltage E comes before the current I. In a capacitor C, the current I comes before the voltage E.

## 24. Impedance
Impedance is the ratio of the voltage phasor to the current phasor, in ohms. It is complex because it must describe two things: how many times larger the voltage is, and by what angle it leads.

- Resistor: $R$, real, angle 0°.
- Inductor: $j\omega L$, angle $+90°$.
- Capacitor: $1/(j\omega C) = -j/(\omega C)$, angle $-90°$.

All rules for resistors apply: series, parallel, voltage divider, Kirchhoff, Thévenin. An impedance is not a phasor. It does not stand for a sinusoid, it only connects two of them.

The graph has $R = 10\ \Omega$, $L = 31.8$ mH and $C = 318$ µF, chosen so that all three have 10 Ω at 50 Hz. Both axes are logarithmic. At ten times the frequency the inductor has 100 Ω and the capacitor 1 Ω, while the resistor stays the same. Real components follow these lines only in a limited range: the capacitance between the turns of a coil and the inductance of the leads of a capacitor bend them back at high frequency.

## 25. Impedance
In series, impedances add like resistors, but as complex numbers. The real part $R$ and the imaginary part $X$ are the sides of a right triangle:

$$|Z| = \sqrt{R^2 + X^2}, \qquad \theta = \tan^{-1}\frac{X}{R}$$

In the figure 8 Ω and 6 Ω give 10 Ω, not 14 Ω. The angle $\theta$ of the impedance is also the angle by which the voltage leads the current, and it will reappear as the power factor angle.

## 26. What is the magnitude of grid voltage?
The sign means it. What harms the body is the current through it, and 230 V can drive a deadly one. The skin's resistance falls when it is wet. About 30 mA for a short time can already be dangerous, which is why residual current devices trip at 30 mA.

So what is the voltage in the socket: 220 V, 230 V, 311 V or 325 V? The next slides explain which number means what.

## 27. Low-Voltage Grid = 230 Vrms (325 V peak)
The grid voltage is a sinusoid with 230 V RMS. Its peak is

$$\hat V = \sqrt{2} \cdot 230 = 325\ \text{V}$$

It swings between $+325$ V and $-325$ V fifty times a second, so it passes zero a hundred times a second. Use the RMS value for power and heating. Use the peak value for insulation, for diodes, and for the capacitor behind a rectifier, which charges to about 325 V.

## 28. What is RMS?
The upper curve is the voltage. Its average is zero, so the average says nothing about its effect. A resistor becomes warm for both directions of the current, because its power is $v^2/R$.

The lower curve is $v^2$. It never goes below zero and swings between 0 and $V_m^2$, twice per period of $v$. Its mean value lies exactly in the middle, at $V_m^2/2$: the areas above the line fill the gaps below it. The square root of this mean is the RMS value, $0.707\,V_m$. A DC voltage of this size, the red line, heats the resistor just as much.

## 29. What is RMS?
Read the name backwards, and you have the recipe: **square** the signal, take the **mean** over one period, take the square **root**.

**Click 2.** Why the square? The average power in a resistor is

$$P = \frac{1}{T}\int_0^T \frac{v^2}{R}\,dt = \frac{V_{rms}^2}{R}$$

So the RMS value is defined such that the DC formula $P = V^2/R$ stays true. $R$ cancels, so the RMS value does not depend on the resistor. The definition holds for every periodic waveform, not only for sinusoids.

## 30. RMS of a Sinusoid
**Click 1.** Use $\cos^2 x = \tfrac{1}{2}(1 + \cos 2x)$. Over a full period the $\cos 2x$ part averages to zero, and one half remains. So the mean of $V_m^2\cos^2\omega t$ is $V_m^2/2$.

**Click 2.** $230 \cdot \sqrt 2 = 325$ V.

The factor $\sqrt 2$ belongs to the sinusoid. Other shapes have other factors: for a square wave RMS equals peak, for a triangle RMS is peak$/\sqrt 3 = 0.577$ of the peak.

## 31. What is RMS?
The answer is $P = I_{rms}^2 R = 1^2 \cdot 1 = 1$ W. No factor $\sqrt 2$ and no $\tfrac{1}{2}$, because the current is given as RMS.

The graph shows the details. The current has a peak of 1.41 A, so the instantaneous power $i^2 R$ swings between 0 and 2 W with twice the frequency. Its average is 1 W, the same as for 1 A of direct current.

## 32. In Power Engineering RMS values are almost always used instead of peak values !
A value without a further remark is an RMS value: 230 V in the socket, 16 A on the fuse, the numbers on a nameplate and on a multimeter. Phasors in this course have RMS lengths too.

With them the average power is $P = VI\cos\theta$. The factor $\tfrac12$ that you know from circuit theory has gone into the two factors $1/\sqrt 2$, one in $V$ and one in $I$.

## 33. Peak or RMS phasors?
Both conventions give the same power. Put $V_m = \sqrt2\,V$ and $I_m = \sqrt2\,I$ into the left formula:

$$\tfrac{1}{2}\,V_m I_m\cos\theta = \tfrac12\cdot\sqrt2\,V\cdot\sqrt2\,I\,\cos\theta = VI\cos\theta$$

Impedances do not change either, because the factor $\sqrt 2$ cancels in $V/I$. Trouble starts only when you mix the conventions. Write "rms" beside your first phasor and stay with it.

## 34. Peak vs RMS
Read the two boxes at the lower left. The length of the arrow differs by $\sqrt 2$, the power is the same. With peak values the formula has the factor ½, with RMS values it has none. The buttons change the length of the arrow.

The lower waveform is $v^2$, the heating power. The parts above the mean value fill the hatched parts below it. The mean value is $V_{rms}^2$. This is true for every position of the slider.

Look also at the heating box: for a 10 Ω resistor at 230 V, $V_{rms}^2/R = 5.29$ kW is right. Using the peak value gives 10.58 kW, twice too much. That is the first mistake on the next slide.

## 35. Common Peak/RMS mistakes
- **Click 1.** The peak squared is $2V_{rms}^2$, so the power comes out twice too high.
- **Click 2.** With only one of the two values as a peak, the error is $\sqrt 2$, 41 %. It is harder to notice, because the result still looks reasonable.
- **Click 3.** $\sqrt2$ is only for sinusoids. For a square wave the factor is 1, for a triangle $\sqrt3$, for a PWM pulse train it depends on the duty ratio: $V_{rms} = V_p\sqrt D$.
- **Click 4.** Cheap multimeters measure the average and multiply by the factor for a sinusoid. For distorted waveforms you need a "true RMS" meter.

The figure shows the RMS value as a dashed line for the same peak $V_p$. Each one follows from the definition. The square wave has $v^2 = V_p^2$ all the time, so the RMS value is the peak. The triangle is a straight line, and the mean of $x^2$ from 0 to 1 is $\tfrac13$, which gives $V_p/\sqrt3$. The PWM wave has $v^2 = V_p^2$ for the part $D$ of the period, so its mean square is $D V_p^2$; for $D = 0.4$ the RMS value is $0.63\,V_p$.

## 36. Active and Reactive Power
The voltage across the inductor is 1 V, the current is 1 A, but the average power is **0 W**.

In the graph, voltage and current are 90° apart. Their product is a sinusoid of twice the frequency that is as long positive as negative. While it is positive, the inductor takes energy from the source and builds up its magnetic field. While it is negative, the field collapses and gives everything back.

## 37. Active and Reactive Power
The answer is zero watts. With $v = \sqrt2\,V\cos\omega t$ and a current that lags by 90°,

$$p(t) = VI\sin 2\omega t$$

which has no average. The energy $\tfrac12 L i^2$ fills and empties twice per period.

Reactive power is the amplitude of this exchange: here $Q = VI = 1$ var. It does no work, but the current is real. It flows through the lines, heats them and occupies their capacity. That is why we count it.

In the figure the power is positive in one quarter period and negative in the next. The lowest curve is the stored energy: it grows while $p > 0$, is largest when the current peaks, and is back at zero when the current crosses zero. Its slope is the power.

## 38. Active and Reactive Power
**Click 1 and 2.** The product of the two RMS values is the **apparent power** $S$, in VA. It says how large the equipment must be: the voltage fixes the insulation, the current fixes the conductor.

**Click 3.** Only the part of the current in phase with the voltage carries average power, and this part is $I\cos\theta$, the green arrow. The purple one, $I\sin\theta$, stands at 90° to the voltage and has no average power, as in the inductor before. So $P = VI\cos\theta$, in watts.

**Click 4.** The power factor $P/S$ lies between 0 and 1. For sinusoids it is $\cos\theta$. The three units W, var and VA have the same dimension; the different names keep you from adding the wrong things.

## 39. Active and Reactive Power: Derivation
Both waveforms have RMS values $V$ and $I$, and the current lags by $\theta$.

**Click 1.** Use $2\cos a\cos b = \cos(a-b) + \cos(a+b)$ with $a = \omega t$ and $b = \omega t - \theta$. The factor $\sqrt2\cdot\sqrt2 = 2$ is used up here. The power has a constant part and a part with twice the frequency.

**Click 2.** Expand $\cos(2\omega t - \theta) = \cos 2\omega t\cos\theta + \sin 2\omega t\sin\theta$ and collect the terms with $\cos\theta$ and with $\sin\theta$.

**Click 3.** The green part $P(1 + \cos 2\omega t)$ pulsates, but it never becomes negative. It flows only to the load, and its average is $P$. The purple part swings around zero with the amplitude $Q$. Nothing of it remains on average.

**Click 4.** The numbers belong to the load 8 Ω and 6 Ω that comes back in the example. The upper curve is the real power $v\,i$, up to 9.52 kW and down to $-1.06$ kW. In general the extremes are $P \pm S$. In the red part the load returns energy to the source.

The result holds for sinusoidal voltage and current in steady state. For $\theta = 0$ only the green part is left, for $\theta = 90°$ only the purple one.

## 40. Unity Power Factor
Voltage and current cross zero together and peak together, so $\phi = 0$ and $\cos\phi = 1$. The product $v \cdot i$ is never negative: energy flows only towards the load. The current is the smallest one that can deliver this power at this voltage.

Pure resistors behave like this. "Compensated" means that a capacitor beside an inductive load supplies its reactive power, so that the grid sees a resistor.

## 41. Lagging Power Factor
The current crosses zero after the voltage, by the angle $\phi$; in the phasor diagram it points below the voltage. The load contains inductance: motors, transformers, magnetic ballasts. This is the usual case in industry.

The word lagging always describes the **current**, with the voltage as reference. Between the zero crossings of $v$ and $i$ the product is negative, and for that time the load returns energy to the source.

A power factor of 0.8 alone is not complete information. Say 0.8 lagging or 0.8 leading.

## 42. Leading Power Factor
Now the current crosses zero first and its phasor points above the voltage. The load contains capacitance: capacitor banks, long unloaded cables, some electronic power supplies.

Inductive and capacitive reactive currents have opposite signs, so they cancel when both loads are in parallel. This is the idea behind power factor correction. Too much capacitance is also bad: the power factor becomes low again, now leading, and the voltage at the load rises.

## 43. Explore: Phasors, Waveforms & Power
The page starts with the RL load of the example: $R = 8\ \Omega$ and $X = 6\ \Omega$ give a current of 23 A that lags by 36.9°, and the power triangle on the lower left. A small part of the power curve is red: this energy goes back to the source in each half period.

Then choose the other loads and watch the power curve. With R alone it stays above zero. With L or C alone the green and the red areas are equal, and $P = 0$. Move $X$ from the inductive to the capacitive side and see $Q$ change its sign, while the current changes from lagging to leading.

## 44. S = sqrtP^2 + Q^2
The three powers form a right triangle, because $P$ belongs to the part of the current in phase with the voltage and $Q$ to the part 90° away. Therefore

$$S = \sqrt{P^2 + Q^2}, \qquad \cos\theta = \frac{P}{S}, \qquad \tan\theta = \frac{Q}{P}$$

It is the impedance triangle multiplied by $I^2$: $P = I^2R$, $Q = I^2X$, $S = I^2|Z|$. The angle is the same.

Active powers of several loads may be added, and so may reactive powers. Apparent powers may not: 3 kVA and 4 kVA give 7 kVA only if their angles are equal.

## 45. S = sqrtP^2 + Q^2
You pay for the whole bag, the kVA, and the bag must be large enough for its whole content. What you can eat is the kW part. The air on top is the kvar part: it takes room, but it does not feed anyone.

The picture has one weakness. It adds kW and kvar like lengths on one line. In reality they stand at right angles: 4 kW and 3 kvar make 5 kVA, not 7. As with the air in the bag, some reactive power has a use: it magnetises motors and transformers.

## 46. Complex Power
Multiply the voltage phasor by the **conjugate** of the current phasor. With $V\angle\theta_v$ and $I\angle\theta_i$,

$$S = VI\,\angle(\theta_v - \theta_i) = VI\cos\theta + j\,VI\sin\theta = P + jQ$$

The conjugate changes the sign of $\theta_i$, so the difference of the angles appears. Without it you would get the sum, which depends on where you started to count time and has no meaning.

With this definition $Q$ is positive for an inductive load: it consumes reactive power, and a capacitor supplies it.

**Click 2.** The conjugate turns $+\theta_i$ into $-\theta_i$. The figure draws $S$ as an arrow. To the right a device takes active power, to the left it delivers it. Upwards it takes reactive power, downwards it supplies it. A motor lies in the upper right. The generator in the figure supplies both; a synchronous generator can be moved up and down with its field current, as you will see in EE362.

## 47. Example
**Click 1.** $X_L = 314.16 \cdot 0.0191 = 6.0\ \Omega$, so $|Z| = \sqrt{8^2+6^2} = 10\ \Omega$ and $\theta = \tan^{-1}(6/8) = 36.9°$.

**Click 2.** With the voltage as reference, $I = 230\angle 0° / 10\angle 36.9° = 23\angle{-36.9°}$ A.

**Click 3.** PF $= \cos 36.9° = 8/10 = 0.8$, lagging because the load is inductive.

**Click 4.** $P = 23^2 \cdot 8 = 4232$ W, $Q = 23^2 \cdot 6 = 3174$ var, $S = 230 \cdot 23 = 5290$ VA. Check: $\sqrt{4232^2 + 3174^2} = 5290$. Do not calculate $P$ as $230^2/8$: only a part of the 230 V is across the resistor.

The phasor diagram is a check: the resistor voltage $23 \cdot 8 = 184$ V lies along the current, the inductor voltage $23 \cdot 6 = 138$ V stands 90° ahead of it. Their sum is $\sqrt{184^2 + 138^2} = 230$ V.

## 48. Why do we care about power factor?
For 10 kW the current is $I = P/(V\cos\theta)$: 43.5 A at unity and 54.3 A at 0.8. The customer gets the same useful power, but the line carries 25 % more current.

In the figure the green arrow is the part of the current that does the work. It is always 43.5 A. The purple arrow is the reactive part. At 0.8 it is 32.6 A. The cable must carry both, and together they are 54.3 A, not the sum, because the two parts are 90° apart.

**Click 1.** Loss goes with $I^2$: $1.25^2 = 1.56$. With 0.1 Ω in the cable the heat rises from 189 W to 295 W. Move the slider to 0.5: twice the current, four times the heat.

**Click 3.** Switch the capacitor on. Its current is opposite to the reactive part of the motor, so the reactive current flows only between the two. The motor still takes 54.3 A, the cable carries 43.5 A.

For the previous example the capacitor must supply $Q = 3174$ var at 230 V:

$$C = \frac{Q}{\omega V^2} = \frac{3174}{314.16 \cdot 230^2} = 191\ \mu\text{F}$$

The 191 µF belong to that 4.2 kW load. The 10 kW load of the figure needs 7.5 kvar and 451 µF; the next two slides calculate it.

## 49. Power Factor Correction: the Capacitor
The load is not changed: it still takes its 54.3 A and its 7.5 kvar. Only the way of the reactive power changes. It now swings between the load and the capacitor beside it, and no longer through the line.

**Click 1.** In the power triangle $Q = P\tan\theta$. Before, $Q_1 = P\tan\theta_1$, afterwards the grid delivers only $Q_2 = P\tan\theta_2$. The difference comes from the capacitor.

**Click 2.** The capacitor has the reactance $1/(\omega C)$, so its current is $\omega C V$, and all of it is reactive.

**Click 4.** From $\cos\theta_1 = 0.8$ follows $\tan\theta_1 = 0.75$, from $\cos\theta_2 = 0.95$ follows $\tan\theta_2 = 0.329$. Then $Q_C = 4.21$ kvar and

$$C = \frac{4213}{314.16 \cdot 230^2} = 254\ \mu\text{F}$$

The apparent power falls from 12.5 to 10.5 kVA. The line loss falls to $(45.8/54.3)^2 = 71\ \%$ of its value. Assumptions: sinusoidal voltage and current, and a capacitor without losses.

The capacitor stands in parallel, because in series it would change the voltage at the load.

## 50. Power Factor Correction: How Much?
The curve is the grid current of the same 10 kW load at 230 V. The active part, 43.5 A, always remains. The capacitor can only remove the reactive part, which adds at right angles. That is why the curve is flat near its minimum.

**Click 1.** From PF 0.8 to 0.95 the current falls by 8.6 A. From 0.95 to 1 it takes nearly as much capacitance again and saves only 2.3 A. In practice one stops at about 0.95 to 0.98, or where the penalty ends.

**Click 2.** With 903 µF the load has a power factor of 0.8 again, now leading, and the current is as large as without any capacitor. A leading current through the inductance of the grid also raises the voltage.

**Click 3.** A capacitor that is right at full load is too large when the machines stand still. A controller therefore switches several capacitors as needed.

In practice there is one more limit. The capacitor and the inductance of the supply transformer form a resonant circuit. If rectifiers draw harmonic currents near its frequency, the capacitor is overloaded, so it gets a small inductor in series.

## 51. Important AC Power Equations
All single-phase power calculations come from the first line. $\mathbf V$ and $\mathbf I$ in bold are phasors with RMS lengths, plain letters are magnitudes, and the star means the conjugate.

- The magnitude of $\mathbf S$ is the apparent power, its real part $P$, its imaginary part $Q$.
- The angle $\theta_v - \theta_i$ equals the angle of the load impedance.
- $\cos(\theta_v - \theta_i)$ has the same value for positive and negative angles, so always add "lagging" or "leading".

If you know two of $P$, $Q$, $S$ and the power factor, you can find the others from the triangle.

## 52. Any questions?
To test yourself: an AC motor takes 5 A at 230 V with a power factor of 0.8 lagging. Then $S = 1150$ VA, $P = 920$ W and $Q = 690$ var. If you can explain each of these numbers and their signs, you are ready for three-phase systems.
