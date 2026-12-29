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

Look at the phase current at the bottom. It is a positive block of 120° and never becomes negative. The spectrum therefore has a DC bar and even harmonics. This is the real weakness of the circuit, and it is the subject of slide 7.

## 6. 3-Phase Half Wave Rectifier
Each output pulse is a 120° slice of a sine around its peak. Average it with the origin at the peak:

$$V_{dc} = \frac{3}{2\pi}\int_{-\pi/3}^{\pi/3}\sqrt2V_{ph}\cos\theta\,d\theta = \frac{3\sqrt6}{2\pi}V_{ph} = 1.17\,V_{ph}$$

$V_{rms}$ on the slide is the *phase* voltage. A 400 V grid is named by its line-to-line voltage, so $V_{ph} = 400/\sqrt3 = 231$ V and $V_{dc} = 270$ V.

**Comparison:** a single-phase bridge gives $0.9\cdot230 = 207$ V with a ripple down to zero. Three diodes here give 30 % more voltage and much less ripple.

## 7. 3-Phase Half Wave Rectifier
- **Neutral current:** there is no return path through other diodes, so the neutral carries the full $I_d$ all the time.
- **DC in the transformer:** each phase current has the average $I_d/3$. This DC magnetizes the core in one direction and pushes it into saturation, unless a special winding such as a zigzag cancels it.
- **Ripple:** the output moves between $\sqrt2\cdot231 = 327$ V and half of that. The difference is 163 V at 150 Hz.

The bridge on the next slides removes all three problems with three more diodes.

## 8. 3-Phase Full Wave (Bridge) Rectifier
Industrial modules contain all six diodes. Count the terminals: three for the AC lines and two for DC. The symbol printed on the label shows the same circuit as the next slide.

*Six-pulse* means that the output voltage has six equal pulses in each line period. The metal base goes on a heat sink and is electrically insulated from the diodes.

## 9. 3-Phase Full Wave (Bridge) Rectifier
Three diodes with joined cathodes ($D_1, D_3, D_5$) form the upper group, three with joined anodes ($D_4, D_6, D_2$) the lower group. Two diodes conduct in series with the load: one of each group. No neutral wire is needed.

The numbers follow the order in which the diodes start to conduct: 1, 2, 3, 4, 5, 6, one every 60°. That is why $D_4$ sits below $D_1$: the two diodes of a leg are three steps apart.

## 10. 3-Phase Full Wave (Bridge) Rectifier
Without $L_s$ the bridge becomes two half-wave rectifiers in series.

- The upper group connects $P$ to the highest phase voltage: $v_{Pn} = \max(v_{an},v_{bn},v_{cn})$.
- The lower group connects $N$ to the lowest: $v_{Nn} = \min(v_{an},v_{bn},v_{cn})$.
- The output is the difference, $v_d = v_{Pn} - v_{Nn}$.

The neutral point $n$ is only a reference for the voltages. No current flows in it.

## 11. 3-Phase Full Wave (Bridge) Rectifier
The thick upper line is $v_{Pn}$ and the thick lower line is $v_{Nn}$. The colour shows which phase is connected.

Take $\omega t = 0$. Phase $a$ is the highest and phase $b$ the lowest, so $D_1$ and $D_6$ conduct and $v_d = v_{an}-v_{bn} = v_{ab}$. Phase $a$ keeps the upper group for 120°. In the middle of this time the lower group changes from $b$ to $c$.

The upper and lower groups never change at the same instant. They take turns every 60°.

## 12. 3-Phase Full Wave (Bridge) Rectifier
The distance between the two envelopes is $v_d$, drawn below. It consists of the peaks of the line-to-line voltages $v_{ab}, v_{ac}, v_{bc}, v_{ba}, v_{ca}, v_{cb}$, 60° each.

The shaded area A is one pulse, from $-\pi/6$ to $\pi/6$ around the peak of $v_{ab} = \sqrt2V_{LL}\cos\omega t$. The average $V_{d0}$ is this area divided by its width $\pi/3$. At the edges the voltage is $\cos30° = 0.866$ of the peak, so the ripple is small even without any filter.

## 13. 3-Phase Full Wave (Bridge) Rectifier
Two half-wave groups in series give twice the half-wave value. You can also integrate one pulse of the line-to-line voltage directly:

$$V_{dc} = \frac{3}{\pi}\int_{-\pi/6}^{\pi/6}\sqrt2V_{l-l}\cos\theta\,d\theta = \frac{3\sqrt2}{\pi}V_{l-l} = 1.35\,V_{l-l}$$

Both formulas agree since $V_{l-l} = \sqrt3V_{ph}$. For 400 V the result is 540 V.

Remember 540 V: it is the typical DC link voltage of a motor drive on a 400 V grid. A drive without load charges its capacitor to the peak, 566 V.

## 14. 3-Phase Full Wave (Bridge) Rectifier
The plot shows the six line-to-line voltages: $v_{ab}, v_{bc}, v_{ca}$ and their negatives. The output is the upper envelope of all six, so you only see the top 60° of each curve.

Trace the envelope and write the conducting pair for each pulse. In the order of the pulses the pairs are 6-1, 1-2, 2-3, 3-4, 4-5, 5-6. Each diode appears in two pulses that follow each other, so it conducts for 120°.

## 15. 3-Phase Full Wave (Bridge) Rectifier
Step through one period and watch the current path in the circuit. At each step only one of the two diodes changes, and the output moves to the next line-to-line voltage.

Use the switch between half-wave and full bridge: the average doubles from 270 V to 540 V, the ripple falls from 163 V to 76 V and its frequency rises from 150 Hz to 300 Hz. The line current becomes symmetrical, so the DC bar in the spectrum disappears.

## 16. What about the current waveforms?
With a constant load current, each phase current has three levels.

- $+I_d$ for 120°, while its upper diode conducts.
- $-I_d$ for 120°, while its lower diode conducts.
- 0 for two gaps of 60°, while the other two phases carry the current.

Compare the three plots at any instant: one current is $+I_d$, one is $-I_d$ and one is zero. The sum is always zero, so no neutral wire is needed. The current of phase $a$ is centered on the peak of $v_{an}$, so the fundamental is in phase with the voltage.

## 17. What about the current waveforms?
**No third harmonic.** The 60° gaps remove it. The coefficient is $\dfrac{4I_d}{h\pi}\cos\dfrac{h\pi}{6}$, which is zero for $h = 3, 9, 15$. There is also a circuit reason: third harmonics are equal in all three phases, and without a neutral they have no return path. The orders $6k\pm1$ remain, that is 5, 7, 11, 13.

The numbers: $I_s = \sqrt{2/3}\,I_d = 0.816I_d$ and $I_{s1} = \dfrac{\sqrt6}{\pi}I_d = 0.78I_d$. So $DF = 3/\pi = 0.955$ and

$$THD = \sqrt{\frac{\pi^2}{9}-1} = 31.1\,\%$$

against 48.3 % for the single-phase bridge.

## 18. Harmonics of the Line Current, live
The page starts with the three-phase current. With the harmonics 1, 5 and 7 you already recognize the shape with its 60° gaps.

Switch to single phase and back. The bars at 3, 9 and 15 vanish, while the others keep the same height relative to the fundamental: 1/5, 1/7, 1/11. The THD therefore falls from 48.3 % to 31.1 %.

The lowest harmonic is now the fifth, at 250 Hz. A filter for it is smaller than one for 150 Hz.

## 19. Comparison of Rectifiers
The table uses a 400 V grid with 230 V per phase. $\Delta V_{out}$ is the peak-to-peak ripple.

- **Single phase:** 207 V, and the output falls to zero twice per period, so the ripple equals the peak, 325 V.
- **Half-wave:** 270 V, ripple 163 V at 150 Hz.
- **Full bridge:** 540 V, ripple 76 V at 300 Hz.

Look at the relative ripple: 157 %, 60 % and 14 % of the average. In addition the frequency rises, and an LC filter attenuates with the square of the frequency. The three-phase bridge therefore needs only a small filter, or none.

## 20. Commutation in 3-Phase Rectifiers
Now we bring back the line inductance $L_s$. The phase current cannot jump from $I_d$ to zero, so when one diode takes over from another, both conduct for the angle $u$.

The difference from the single-phase bridge: only *one* group commutates at a time. The third diode, in the other group, goes on conducting. So three diodes conduct during the commutation, and the output is not short-circuited. The output voltage dips but does not fall to zero.

## 21. Commutation in 3-Phase Rectifiers
$D_5$ hands over to $D_1$ while $D_6$ carries $I_d$. The two conducting diodes connect phases $a$ and $c$, and the voltage $v_{comm} = v_{an}-v_{cn}$ drives a loop current $i_u$ through both inductors. So $i_a = i_u$ rises and $i_c = I_d - i_u$ falls. Their sum is always $I_d$.

The loop contains two inductors:

$$v_{comm} = 2L_s\frac{di_u}{dt}$$

With $v_{comm} = \sqrt2V_{LL}\sin\omega t$, integration up to $i_u = I_d$ gives

$$\cos u = 1-\frac{2\omega L_sI_d}{\sqrt2V_{LL}}$$

For 400 V, 2 mH and 40 A: $\cos u = 0.911$, $u = 24.3°$.

## 22. Commutation in 3-Phase Rectifiers
During $u$ the terminal $P$ is connected to both phases through equal inductors, so it sits in the middle: $v_{Pn} = \tfrac12(v_{an}+v_{cn})$. Without $L_s$ it would follow $v_{an}$. The difference is $v_{an} - v_{Pn} = \tfrac12v_{comm} = L_s\,di_u/dt$, the voltage across the inductor of phase $a$.

The green area is therefore

$$A_u = \int_0^u \omega L_s\frac{di_u}{d(\omega t)}\,d(\omega t) = \omega L_sI_d$$

The lower group loses the same area 60° later. There are six such areas per period.

## 23. Commutation, live
The page starts with 2 mH and 40 A, in the middle of a commutation. $D_1$, $D_5$ and $D_6$ conduct. The average falls from 540.2 V to 516.2 V, a loss of 24 V.

- Increase $I_d$: the notches widen and the average falls in proportion.
- Watch the phase current: the vertical edges become curves, and the THD falls from 31 % to about 22 %.
- Set $L_s = 0$ to return to the ideal case.

The notches also appear in the line voltage, where other equipment sees them.

## 24. Average Voltage
One area $A_u = \omega L_sI_d$ is lost in every 60°, an interval of $\pi/3$. The loss in the average is

$$\Delta V_d = \frac{\omega L_sI_d}{\pi/3} = \frac{3}{\pi}\omega L_sI_d$$

**Example:** 400 V, 50 Hz, 2 mH, 40 A give $\omega L_s = 0.628$ Ω and $\Delta V_d = 24$ V, so $V_{dc} = 516$ V.

Compare with the single-phase bridge, where the loss is $\dfrac{2}{\pi}\omega L_sI_d$ of a much smaller voltage. As before, the rectifier behaves like a DC source with an internal resistance, here $3\omega L_s/\pi$, which lowers the voltage but produces no heat.
