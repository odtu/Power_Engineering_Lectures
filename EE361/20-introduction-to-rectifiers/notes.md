## 2. Rectifiers (AC/DC) Converters
A rectifier turns the AC source voltage $v_s$ into the DC voltage $v_d$. The box with the diode symbol stands for any rectifier circuit; the next slides fill it.

The source current $i_s$ changes its direction in every half period, but $i_d$ can leave the box only upwards through the diodes. The capacitor across the output smooths the voltage: it charges near the peak of the AC voltage and supplies the load in between.

A diode rectifier has no control input. Its output voltage follows from the AC voltage alone.

## 3. Single-Phase Diode Rectifier
A bridge rectifier contains four diodes in one package, with two AC terminals (marked with a wave sign) and two DC terminals (+ and −). The four-pin part on the right suits a few amperes on a circuit board. The large module is screwed on a heat sink.

The diode loss explains the difference in size. The current always passes through two diodes in series, so with about 1 V per diode the bridge loses roughly $2\,\text{V}\times I$: at 60 A this is already 120 W.

## 4. Single Phase Half-Wave Rectifier
When $v_s$ is positive, the diode conducts and the load sees the full source voltage. When $v_s$ is negative, the diode blocks, no current flows, and the load voltage is zero. The diode then carries the reverse voltage, up to the peak $\sqrt{2}V_s$.

The average output voltage is
$$V_{o}=\frac{1}{2\pi}\int_0^{\pi}\sqrt{2}V_s\sin\theta\,d\theta=\frac{\sqrt{2}}{\pi}V_s=0.45\,V_s$$

For 230 V this gives 103.5 V. The circuit is simple, but it uses only half of the wave, the output ripple is large, and the source current has a DC component that can saturate a transformer. It is used only for very small power.

## 5. Half-wave rectifier, live
Choose the load and watch when the diode turns off.

- **R**: the current has the shape of the voltage, and the diode turns off at 180°. The average is 103.5 V.
- **R-L**: the inductor keeps the current flowing after $v_s$ has turned negative. The diode still conducts, so the output voltage becomes negative for a while and the average falls. The areas A and B of $v_L$ are equal, since the average inductor voltage is zero in steady state.
- **L-E**: the load contains a DC source, like a battery or a motor. The diode turns on only when $v_s$ exceeds $E_d$.

Remember the rule: a diode turns off when its **current** reaches zero, not when the source voltage does.

## 6. Single Phase Full-Wave Rectifier
Four diodes use both half periods.

- $V_{IN}$ positive: the current flows through $D_1$, the load from A to B, and $D_4$ back to the source.
- $V_{IN}$ negative: the current flows through $D_3$, the load again from A to B, and $D_2$.

The current in the load always has the same direction. At any time two diodes conduct and two block. A blocking diode sees the full source voltage in reverse, so its rating must exceed $\sqrt{2}V_{s}$, with some margin.

A simple way to see it: of the upper diodes, the one with the higher anode conducts; of the lower diodes, the one with the lower cathode conducts.

## 7. Which diodes conduct? Live
The red path carries the current, the grey diodes block. Use "Slow" and follow the current once around the loop in each half period. In the load it always flows downwards; in the source it reverses.

Then select the load with the large inductor. The output voltage does not change, but the load current is now constant. The source current becomes a square wave: $+I_o$ while $D_1$, $D_4$ conduct and $-I_o$ while $D_2$, $D_3$ conduct. It is no longer sinusoidal, and this means harmonics in the grid.

## 8. Single Phase Full-Wave Rectifier
The upper curve is the source voltage, the lower one the rectified output $|v_s|$. The negative half waves are folded up, so the output repeats every $\pi$ instead of $2\pi$. For a 50 Hz grid the ripple frequency is 100 Hz.

The average of a periodic curve is its area over one period divided by the length of the period. Because all half waves are equal, one of them is enough.

## 9. Average output voltage
The bridge connects either $v_s$ or $-v_s$ to the load, whichever is positive at this moment. The output is the upper envelope of the two sine curves.

The shaded area of one half wave with the peak $\sqrt{2}V_{ph}$ is
$$\int_0^{\pi}\sqrt{2}V_{ph}\sin\theta\,d\theta=\sqrt{2}V_{ph}\,[-\cos\theta]_0^{\pi}=2\sqrt{2}\,V_{ph}$$

Divide it by the length $\pi$ to get the average, the dashed line. It lies at $2/\pi=64\,\%$ of the peak.

## 10. Single Phase Full Bridge Rectifier
The area $2\sqrt{2}V_{ph}$ over the length $\pi$ gives the factor 0.9:
$$V_{DC}=\frac{2\sqrt{2}}{\pi}V_{ph}=0.9\,V_{ph}$$

**Click 1.** For 230 V: $0.9\times230=207$ V. This is twice the value of the half-wave rectifier.

Do not confuse three numbers: the rms value of the source is 230 V, the average of the output is 207 V, the peak is 325 V. With a large capacitor and a light load the output rises towards the peak, 325 V, because the capacitor charges to the maximum. The factor 0.9 holds without a capacitor.

## 11. Three Phase Full-Wave (Bridge) Rectifier
A third leg turns the bridge into a three-phase rectifier. The rules stay the same:

- Of the upper diodes $D_1$, $D_3$, $D_5$, the one with the **highest** phase voltage conducts.
- Of the lower diodes $D_2$, $D_4$, $D_6$, the one with the **lowest** phase voltage conducts.

The load is therefore always connected between two phases and sees a line-to-line voltage. Each diode conducts for 120°, and every 60° one of the diodes hands over to the next.

The diode numbers here follow the legs of the bridge. Many books number the diodes in the order in which they turn on; the circuit is the same.

## 12. Three Phase Full-Wave (Bridge) Rectifier
Check the first interval, 30° to 90°. Phase A is the highest and phase B the lowest, so the output is $V_{AB}$. At 90°, C becomes lower than B: the lower diode changes and the output continues with $V_{AC}$. At 150°, B becomes higher than A, and so on.

The six line-to-line voltages take turns, 60° each: AB, AC, BC, BA, CA, CB. The output has six pulses per period, a ripple of 300 Hz in a 50 Hz grid.

The ripple is small. The output varies only between $\sqrt{2}V_{ll}\cos30°$ and $\sqrt{2}V_{ll}$, that is between 87 % and 100 % of the peak, and it never touches zero.

The level names $\pm V_L$ in the upper diagram mark the peak of the phase voltages.

## 13. 3-Phase Full Wave (Bridge) Rectifier
Three phases give three line-to-line voltages, $v_{ab}$, $v_{bc}$, $v_{ca}$. Each can be connected to the load in both polarities, so there are six curves, shifted by 60°. The dashed curves are the negatives of the solid ones with the same colour.

The diodes always select the highest curve, so the output is the upper envelope of this family. Draw it with a pencil: follow the top curve and change to the next one at every crossing. Each piece is the top of a sine wave, 30° to the left and to the right of its peak.

## 14. 3-Phase diode rectifier, live
Move the angle slowly and watch three things together: the two green diodes, the current path, and the output voltage at the top of the envelope.

- With 400 V line to line the average is 540 V, the ripple about 76 V peak to peak at 300 Hz.
- The phase current is a block: $+I_d$ for 120°, zero for 60°, $-I_d$ for 120°, zero for 60°. Its harmonics have the orders 5, 7, 11, 13.
- Increase $L_s$. The current cannot jump any more, two diodes of the same side conduct together during the transition, and the average voltage falls. EE463 treats this effect, called commutation.

The page numbers the diodes in the order of turn-on, so the lower diodes have other names than on the previous slides.

## 15. 3-Phase Full Wave (Bridge) Rectifier
Try it before you go on. The method is the one you used for the single-phase bridge: area divided by length.

- Choose one of the six equal pieces. It is 60° long, which is $\pi/3$.
- Put the origin at the peak of the curve. The piece is then a cosine from $-\pi/6$ to $+\pi/6$ with the peak $\sqrt{2}V_{l-l}$.
- Integrate and divide by $\pi/3$.

## 16. 3-Phase Full Wave (Bridge) Rectifier
With the origin at the peak:
$$V_{DC}=\frac{1}{\pi/3}\int_{-\pi/6}^{\pi/6}\sqrt{2}V_{l-l}\cos\theta\,d\theta=\frac{3}{\pi}\sqrt{2}V_{l-l}\left(\sin\frac{\pi}{6}+\sin\frac{\pi}{6}\right)=\frac{3\sqrt{2}}{\pi}V_{l-l}$$

**Click 1.** A 230 V phase voltage means 400 V line to line, and $1.35\times400=540$ V. The peak is 566 V, so the average is already 95 % of the peak, even without a capacitor.

The usual mistake is to insert the phase voltage. The formula needs the **rms line-to-line** voltage.

## 17. Extra Material for Curious Students
The Plexim pages run a rectifier simulation in the browser. Use the first two to compare an inductive and a capacitive load: the inductor makes the current smooth, the capacitor makes the voltage smooth but draws the current in short, high pulses. The third repeats this for three phases. EE463 continues from here with commutation, harmonics and controlled rectifiers.
