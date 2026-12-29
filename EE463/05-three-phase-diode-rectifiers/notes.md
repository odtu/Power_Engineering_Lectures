## 2. 3-Phase Half Wave Rectifier
Click 2 shows the general half-wave rectifier with $m$ phases. All cathodes are joined, so only one diode can conduct at a time: the one with the highest phase voltage. Its voltage appears at the output and reverse-biases all the others.

The rule for this group is therefore

$$v_o = \max(v_1, v_2, \dots, v_m)$$

The load current returns through the neutral. More phases mean that the maximum changes hands more often, so the output is smoother and the average comes closer to the peak.

## 3. 3-Phase Half Wave Rectifier
For three phases, $v_o$ follows the highest of the three curves. Between $t_1$ and $t_2$ this is $v_1$, then $v_2$, then $v_3$. Each diode conducts for 120°.

The change happens where two phase voltages cross, 30° after the zero crossing of the new phase. At this point the voltage is half the peak, so $v_o$ varies between $0.5V_s$ and $V_s$. It never reaches zero, in contrast to the single-phase rectifier. The ripple has three pulses per period, so its frequency is 150 Hz on a 50 Hz grid.

## 4. 3-Phase Half Wave Rectifier
Draw the output voltage yourself on this grid. Trace the upper envelope: $v_{cn}$ until 30°, $v_{an}$ from 30° to 150°, $v_{bn}$ from 150° to 270°, $v_{cn}$ from 270° to 390°. Mark the conducting diode under each piece.

Then draw the voltage of the diode in phase $a$. While it conducts, the voltage is zero. While $b$ conducts, it is $v_{an}-v_{bn}$, a line-to-line voltage. So each diode must block $\sqrt6V_{ph}$, which is 566 V on a 400 V grid.

## 5. 3-Phase Half Wave Rectifier, live
Check your drawing against the live waveform. The page shows the values for a 400 V grid: an average of 270 V and a ripple of 163 V.

Look at the phase current at the bottom. It is a positive block of 120° and never becomes negative. The spectrum (*More*, then *Harmonics*) therefore has a DC bar and even harmonics. This is the real weakness of the circuit, and it is the subject of slide 8.

## 6. 3-Phase Half Wave Rectifier
Each output pulse is a 120° slice of a sine around its peak. Average it with the origin at the peak:

$$V_{dc} = \frac{3}{2\pi}\int_{-\pi/3}^{\pi/3}\sqrt2V_{ph}\cos\theta\,d\theta = \frac{3\sqrt6}{2\pi}V_{ph} = 1.17\,V_{ph}$$

$V_{rms}$ on the slide is the *phase* voltage. A 400 V grid is named by its line-to-line voltage, so $V_{ph} = 400/\sqrt3 = 231$ V and $V_{dc} = 270$ V.

**Comparison:** a single-phase bridge gives $0.9\cdot230 = 207$ V with a ripple down to zero. Three diodes here give 30 % more voltage and much less ripple.

## 7. More Pulses: Average and Ripple
One formula covers all uncontrolled rectifiers. The first slide of this lecture showed the circuit with $m$ phases; this is its output.

**Derivation.** Put the origin at the peak of a pulse. The pulse ends where the next phase becomes higher, half a pulse width away, at $\pi/m$. The integral of the cosine gives $2\sin(\pi/m)$.

**Click 1.** Check the limits. For $m = 2$ the result is $2\sqrt2/\pi = 0.9$ times $V$, the single-phase bridge. For very large $m$ the sine approaches its angle, and the output approaches the peak.

**Click 2.** The ripple is the difference between the peak and the value at the edge of the pulse.

**The chart.** Going from 2 to 3 pulses removes the zero, and from 3 to 6 brings the ripple to 13 % of the peak. After that little is left to gain at the output: 12 pulses raise the average by only 3.5 %. The reason to use 12 pulses is the line current, as you will see in the lecture on other converter topologies.

For the bridge, $m = 6$ and $V$ is the *line-to-line* voltage. The formula holds for $L_s = 0$ and ideal diodes.

## 8. 3-Phase Half Wave Rectifier
- **Neutral current:** there is no return path through other diodes, so the neutral carries the full $I_d$ all the time.
- **DC in the transformer:** each phase current has the average $I_d/3$. This DC magnetizes the core in one direction and pushes it into saturation, unless a special winding such as a zigzag cancels it.
- **Ripple:** the output moves between $\sqrt2\cdot231 = 327$ V and half of that. The difference is 163 V at 150 Hz.

The bridge on the next slides removes all three problems with three more diodes.

The figure explains the second point. The phase current consists of positive blocks only. The transformer cannot transfer its DC part to the primary side, so nothing on the primary cancels the DC ampere-turns. The flux still swings by the same amount, since the grid voltage fixes the swing, but its centre moves up. At the upper end the core saturates and the magnetizing current becomes very large in every cycle. The B-H curve is a typical shape, not measured data.

## 9. 3-Phase Full Wave (Bridge) Rectifier
Industrial modules contain all six diodes. Count the terminals: three for the AC lines and two for DC. The symbol printed on the label shows the same circuit as the next slide.

*Six-pulse* means that the output voltage has six equal pulses in each line period. The metal base goes on a heat sink and is electrically insulated from the diodes.

## 10. 3-Phase Full Wave (Bridge) Rectifier
Three diodes with joined cathodes ($D_1, D_3, D_5$) form the upper group, three with joined anodes ($D_4, D_6, D_2$) the lower group. Two diodes conduct in series with the load: one of each group. No neutral wire is needed.

The numbers follow the order in which the diodes start to conduct: 1, 2, 3, 4, 5, 6, one every 60°. That is why $D_4$ sits below $D_1$: the two diodes of a leg are three steps apart.

## 11. 3-Phase Full Wave (Bridge) Rectifier
Without $L_s$ the bridge becomes two half-wave rectifiers in series.

- The upper group connects $P$ to the highest phase voltage: $v_{Pn} = \max(v_{an},v_{bn},v_{cn})$.
- The lower group connects $N$ to the lowest: $v_{Nn} = \min(v_{an},v_{bn},v_{cn})$.
- The output is the difference, $v_d = v_{Pn} - v_{Nn}$.

The neutral point $n$ is only a reference for the voltages. No current flows in it.

## 12. 3-Phase Full Wave (Bridge) Rectifier
The thick upper line is $v_{Pn}$ and the thick lower line is $v_{Nn}$. The colour shows which phase is connected.

Take $\omega t = 0$. Phase $a$ is the highest and phase $b$ the lowest, so $D_1$ and $D_6$ conduct and $v_d = v_{an}-v_{bn} = v_{ab}$. Phase $a$ keeps the upper group for 120°. In the middle of this time the lower group changes from $b$ to $c$.

The upper and lower groups never change at the same instant. They take turns every 60°.

## 13. 3-Phase Full Wave (Bridge) Rectifier
The distance between the two envelopes is $v_d$, drawn below. It consists of the peaks of the line-to-line voltages $v_{ab}, v_{ac}, v_{bc}, v_{ba}, v_{ca}, v_{cb}$, 60° each.

The shaded area A is one pulse, from $-\pi/6$ to $\pi/6$ around the peak of $v_{ab} = \sqrt2V_{LL}\cos\omega t$. The average $V_{d0}$ is this area divided by its width $\pi/3$. At the edges the voltage is $\cos30° = 0.866$ of the peak, so the ripple is small even without any filter.

## 14. 3-Phase Full Wave (Bridge) Rectifier
**Click 1.** The bridge consists of two half-wave rectifiers in series. The upper group holds $P$ at $+270$ V on average, measured from the neutral point $n$. The lower group holds $N$ at $-270$ V. The output is the difference, 540 V.

The pulses of the two groups are shifted by 60°. So $v_d$ has six pulses per period instead of three, and its ripple is smaller than the ripple of each group: 76 V instead of 163 V.

**Click 2.** Both formulas agree since $V_{l-l} = \sqrt3V_{ph}$.

Remember 540 V: it is the typical DC link voltage of a motor drive on a 400 V grid. A drive without load charges its capacitor to the peak, 566 V.

## 15. Where Does 1.35 Come From?
This is area A of the waveform slide, enlarged. The pulse is the top of $v_{ab}$, 30° to each side of its peak.

**Click 1.** The average is the area divided by the width $\pi/3$. All six pulses are equal, so one is enough.

**Clicks 2 and 3.** $\sin 30° = 1/2$, so the bracket is 1. The average is $3/\pi = 0.955$ of the peak. At the edges the voltage is $\cos30° = 0.866$ of the peak, 490 V. The ripple is $566 - 490 = 76$ V.

**Click 4.** The same picture gives the ratings of the diodes. Each diode conducts for 120° of 360°, so its average current is $I_d/3$. While it blocks, the highest voltage across it is the peak of a line-to-line voltage, 566 V. With a grid tolerance of 10 % and voltage spikes on the line, designers choose 1200 V or 1600 V devices for a 400 V grid.

## 16. 3-Phase Full Wave (Bridge) Rectifier
The plot shows the six line-to-line voltages: $v_{ab}, v_{bc}, v_{ca}$ and their negatives. The output is the upper envelope of all six, so you only see the top 60° of each curve.

Trace the envelope and write the conducting pair for each pulse. In the order of the pulses the pairs are 6-1, 1-2, 2-3, 3-4, 4-5, 5-6. Each diode appears in two pulses that follow each other, so it conducts for 120°.

## 17. 3-Phase Full Wave (Bridge) Rectifier
Step through one period and watch the current path in the circuit. At each step only one of the two diodes changes, and the output moves to the next line-to-line voltage.

Use the switch between half-wave and full bridge: the average doubles from 270 V to 540 V, the ripple falls from 163 V to 76 V and its frequency rises from 150 Hz to 300 Hz. The line current becomes symmetrical, so the DC bar in the spectrum disappears.

## 18. What about the current waveforms?
With a constant load current, each phase current has three levels.

- $+I_d$ for 120°, while its upper diode conducts.
- $-I_d$ for 120°, while its lower diode conducts.
- 0 for two gaps of 60°, while the other two phases carry the current.

Compare the three plots at any instant: one current is $+I_d$, one is $-I_d$ and one is zero. The sum is always zero, so no neutral wire is needed. The current of phase $a$ is centered on the peak of $v_{an}$, so the fundamental is in phase with the voltage.

## 19. What about the current waveforms?
**No third harmonic.** The 60° gaps remove it. The coefficient is $\dfrac{4I_d}{h\pi}\cos\dfrac{h\pi}{6}$, which is zero for $h = 3, 9, 15$. There is also a circuit reason: third harmonics are equal in all three phases, and without a neutral they have no return path. The orders $6k\pm1$ remain, that is 5, 7, 11, 13.

The numbers: $I_s = \sqrt{2/3}\,I_d = 0.816I_d$ and $I_{s1} = \dfrac{\sqrt6}{\pi}I_d = 0.78I_d$. So $DF = 3/\pi = 0.955$ and

$$THD = \sqrt{\frac{\pi^2}{9}-1} = 31.1\,\%$$

against 48.3 % for the single-phase bridge.

## 20. Line Current: RMS, THD and Power Factor
**RMS value.** Squaring removes the sign. The square is $I_d^2$ during two thirds of the period, so the mean is $\tfrac23I_d^2$.

**Click 1.** The Fourier coefficient of a square wave is $4I_d/\pi$. Here each half wave is shorter: it covers only 120°, from 30° to 150°. The integral $\frac2\pi\int_{\pi/6}^{5\pi/6}I_d\sin\theta\,d\theta$ gives the additional factor $\cos30°$. Division by $\sqrt2$ turns the peak into an RMS value.

**Click 2.** The fundamental is in phase with the phase voltage, so $DPF = 1$ and the power factor equals the distortion factor.

**Click 3.** Use $THD = \sqrt{(I_s/I_{s1})^2-1}$ from the lecture on basics.

**Check with the power.** The DC side takes $V_{dc}I_d = \frac{3\sqrt2}{\pi}V_{l-l}I_d$. The AC side delivers $\sqrt3V_{l-l}I_{s1} = \sqrt3\,\frac{\sqrt6}{\pi}V_{l-l}I_d$, and this is the same. For $I_d = 40$ A the line current is 32.7 A, with 6.2 A at 250 Hz and 4.5 A at 350 Hz.

The assumptions are $L_s = 0$ and a constant load current. With a capacitor directly behind the bridge the result is much worse, as the last slide of this lecture shows.

## 21. Harmonics of the Line Current, live
The page starts with the three-phase current. With the harmonics 1, 5 and 7 you already recognize the shape with its 60° gaps.

Switch to single phase and back. The bars at 3, 9 and 15 vanish, while the others keep the same height relative to the fundamental: 1/5, 1/7, 1/11. The THD therefore falls from 48.3 % to 31.1 %.

The lowest harmonic is now the fifth, at 250 Hz. A filter for it is smaller than one for 150 Hz.

## 22. Comparison of Rectifiers
The table uses a 400 V grid with 230 V per phase. $\Delta V_{out}$ is the peak-to-peak ripple. The figure shows the three circuits with the same voltage scale and the same time cursor. The red path is the current at this moment.

- **Single phase:** two diodes conduct. The average is 207 V, and the output falls to zero twice per period, so the ripple equals the peak, 325 V.
- **Half-wave:** the phase with the highest voltage conducts, and the current returns through the neutral. The average is 270 V with a ripple of 163 V at 150 Hz.
- **Full bridge:** the highest phase feeds the load, and the current returns to the lowest phase. The output is a line-to-line voltage: 540 V with a ripple of 76 V at 300 Hz.

Look at the relative ripple: 157 %, 60 % and 14 % of the average. In addition the frequency rises, and an LC filter attenuates with the square of the frequency. The three-phase bridge therefore needs only a small filter, or none.

The dashed line is the average, and the violet band is the ripple.

## 23. Commutation in 3-Phase Rectifiers
Now we bring back the line inductance $L_s$. The phase current cannot jump from $I_d$ to zero, so when one diode takes over from another, both conduct for the angle $u$.

The difference from the single-phase bridge: only *one* group commutates at a time. The third diode, in the other group, goes on conducting. So three diodes conduct during the commutation, and the output is not short-circuited. The output voltage dips but does not fall to zero.

## 24. Commutation in 3-Phase Rectifiers
$D_5$ hands over to $D_1$ while $D_6$ carries $I_d$. The two conducting diodes connect phases $a$ and $c$, and the voltage $v_{comm} = v_{an}-v_{cn}$ drives a loop current $i_u$ through both inductors. So $i_a = i_u$ rises and $i_c = I_d - i_u$ falls. Their sum is always $I_d$.

The loop contains two inductors:

$$v_{comm} = 2L_s\frac{di_u}{dt}$$

With $v_{comm} = \sqrt2V_{LL}\sin\omega t$, integration up to $i_u = I_d$ gives

$$\cos u = 1-\frac{2\omega L_sI_d}{\sqrt2V_{LL}}$$

For 400 V, 2 mH and 40 A: $\cos u = 0.911$, $u = 24.3°$.

## 25. Commutation in 3-Phase Rectifiers
During $u$ the terminal $P$ is connected to both phases through equal inductors, so it sits in the middle: $v_{Pn} = \tfrac12(v_{an}+v_{cn})$. Without $L_s$ it would follow $v_{an}$. The difference is $v_{an} - v_{Pn} = \tfrac12v_{comm} = L_s\,di_u/dt$, the voltage across the inductor of phase $a$.

The green area is therefore

$$A_u = \int_0^u \omega L_s\frac{di_u}{d(\omega t)}\,d(\omega t) = \omega L_sI_d$$

The lower group loses the same area 60° later. There are six such areas per period.

## 26. Commutation Angle: Derivation
The method is the one from the single-phase rectifier. Only the driving voltage and the number of inductors change.

**First lines.** $D_1$ and $D_5$ conduct together, so phases $a$ and $c$ are connected at $P$. Their difference drives the current $i_u$ through both inductors. The time starts where the two phase voltages cross.

**Click 1.** Integrate until $i_u$ has reached $I_d$. In the figure the green area is $2\omega L_sI_d$. At the same time the current of phase $c$ has fallen to zero, because $i_a + i_c = I_d$, and $D_5$ blocks.

**Click 3.** The two equal inductors divide the voltage. Between $v_{an}$, the voltage without $L_s$, and $P$ lies only one of them. So the output loses half of the green area. This is the area $A_u$ of the previous slide.

**Click 4.** $\omega L_s = 0.628$ Ω and $2 \cdot 0.628 \cdot 40 = 50.3$ V. The angle is 24.3°, or 1.35 ms. The formula holds as long as $u$ is smaller than 60°. For a larger current the next commutation begins before this one has ended.

## 27. Commutation, live
The page starts with 2 mH and 40 A, in the middle of a commutation. $D_1$, $D_5$ and $D_6$ conduct. The average falls from 540.2 V to 516.2 V, a loss of 24 V.

- Increase $I_d$: the notches widen and the average falls in proportion.
- Watch the phase current: the vertical edges become curves, and the THD falls from 31 % to about 22 %.
- Set $L_s = 0$ to return to the ideal case.

The notches also appear in the line voltage, where other equipment sees them.

## 28. Average Voltage
One area $A_u = \omega L_sI_d$ is lost in every 60°, an interval of $\pi/3$. The loss in the average is

$$\Delta V_d = \frac{\omega L_sI_d}{\pi/3} = \frac{3}{\pi}\omega L_sI_d$$

**Example:** 400 V, 50 Hz, 2 mH, 40 A give $\omega L_s = 0.628$ Ω and $\Delta V_d = 24$ V, so $V_{dc} = 516$ V.

Compare with the single-phase bridge, where the loss is $\dfrac{2}{\pi}\omega L_sI_d$ of a much smaller voltage. As before, the rectifier behaves like a DC source with an internal resistance, here $3\omega L_s/\pi$, which lowers the voltage but produces no heat.

The figure shows this case. The dashed curve is the output without $L_s$. Each green area is $\omega L_sI_d$, and it is lost six times per period. The vertical axis does not start at zero, so the notches look deeper than they are: the lowest value is 446 V.

## 29. With a Capacitor: the Input of a Motor Drive
The formulas of this lecture assume a constant load current. A real drive has a DC link capacitor, here 1 mF, with a load of about 10 kW (29.2 Ω). The curves are a simulation of the circuit with ideal diodes.

**Click 1.** The capacitor voltage lies near the peak of the line-to-line voltages. A diode pair conducts only when its line-to-line voltage exceeds the capacitor voltage. Phase $a$ takes part in $v_{ab}$ and in $v_{ac}$, whose peaks are 60° apart, so its current has two pulses in each half cycle. There is still no third harmonic, because there is no neutral wire. The fifth is 80 % and the seventh 63 % of the fundamental.

**Click 2.** A choke of 1.5 mH in each line, a reactance of about 3 % for this load, joins the two pulses. The RMS current falls by 30 %, although the power falls by only 8 %, and the THD falls from 107 % to 44 %. The price is a DC voltage that is 24 V lower: the capacitor is no longer charged close to the peak, so its voltage moves towards the average of 540 V and below. Most drive manufacturers recommend or build in such a choke.

If the power must also flow back to the grid, or if the THD has to be below 5 %, the diodes are replaced by transistors. This is the active front end.
