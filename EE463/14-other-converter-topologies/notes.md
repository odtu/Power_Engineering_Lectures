## 2. What's the name of this rectifier?
Count before you answer. The secondary side has six windings in a star, each with one diode, and the common point of the star is one dc terminal. So six voltages, 60° apart, compete for the output, and each device conducts for 60°.

**Answer:** a six-phase half-wave rectifier, which gives six pulses per period. The name of a rectifier usually contains the number of pulses, meaning how many times per mains period the output voltage reaches a maximum.

## 3. 6-pulse (Diode or Thyristor) Rectifier
The output waveform is the same as that of the three-phase full bridge: six pulses and the same ripple. The circuits differ in their use of the parts.

- In the star circuit only **one** device conducts at a time. In the bridge there are two in series, with two voltage drops.
- In the star circuit each device blocks twice the peak phase voltage, $2V_m$, for an output of $0.955V_m$. In the bridge the blocking voltage is about the output voltage.
- Each secondary winding conducts only 60° per period, so the transformer is used badly.

This makes the star circuit interesting only for low voltage and very high current.

## 4. What's the name of this rectifier?
The transformer has one star-connected primary and two secondaries, one in star and one in delta. Each secondary feeds a three-phase bridge, and the two bridges are connected in series on the dc side.

**Answer:** a 12-pulse rectifier. Each bridge gives six pulses, and the line voltages of the star and the delta winding are 30° apart, so the pulses of one bridge fall between those of the other.

## 5. 12-pulse Rectifier
The numbering of the valves V1 to V12 is the order in which they fire, one every 30°. At any time two valves conduct in each bridge, so four valves are in series.

For equal line voltages $V_{LL}$ on both secondaries the average output is twice that of one bridge:

$$V_d = 2\cdot\frac{3\sqrt2}{\pi}V_{LL}\cos\alpha = 2.70\,V_{LL}\cos\alpha$$

To get equal line voltages, the delta winding needs $\sqrt3$ times as many turns as the star winding.

## 6. 12-pulse Rectifier: Source Side
The shift between the bridges comes from the winding connection only. In a delta winding, the voltage of the winding is the line voltage. In a star winding, the line voltage is the difference of two winding voltages, which is 30° away from them. All windings on the same limb have voltages in phase, so the line voltages of the two secondaries are 30° apart.

The primary current is the sum of the currents that both bridges reflect to the primary side. This is where the harmonics cancel, as the input current will show. The cancellation needs equal currents in the two bridges.

## 7. How can you obtain 24 pulse, or 48 pulse?
Star and delta give only 0° and 30°. For more pulses you need other angles: with $m$ bridges the shift between neighbours is $60°/m$. That is 15° for 24 pulses and 7.5° for 48 pulses.

**Click 2:** a zigzag connection produces any angle. Take the voltage of one phase (solid) and add a small voltage of another phase in series. The dashed sum is rotated. The number of turns of the small winding sets the angle. All three phases must be rotated in the same direction, as in the figure.

## 8. 12-pulse Rectifier: Devices
**Answer:** each device blocks only the peak line voltage of its own bridge, $\sqrt2V_{LL}$. With two bridges in series, the output is $2.70V_{LL}$. So the device voltage is about

$$\frac{1.414}{2.70} = 0.52$$

of the average output voltage. In a single bridge with the same output it would be 1.05 times. The series connection halves the voltage stress, and this is one reason why high-voltage systems use it.

In the figure the two outputs are drawn separately. You may connect them in series for high voltage, or in parallel through an interphase reactor for high current.

## 9. 12-pulse Rectifier
In an HVDC converter the output is hundreds of kilovolts, while one thyristor blocks several kilovolts. Therefore each symbol in the circuit stands for a **valve**: many thyristors in series, as shown in the detail.

**Answer to the question:** the whole valve must block about half of the output voltage, plus a margin for overvoltages. Example: for 350 kV dc, a valve sees about $0.52\cdot350 = 182$ kV. With 8 kV thyristors used at half of their rating, that needs around 46 devices in series.

The devices must share the voltage, so each has a parallel resistor and a snubber, and all must be fired at the same moment.

## 10. 12-pulse Rectifier: Thyristors in Series
The previous slide needs about 46 thyristors in one valve. This one shows what it takes to make them share the voltage.

**The problem:** a blocking thyristor is nearly a current source of some milliamperes. In series all currents must be equal. The device with the smallest leakage then takes voltage until its leakage is as large as that of the others, and it can break down.

**Click 1:** the resistor $R$ in parallel makes the voltage nearly equal, because it carries more current than the difference of the leakage currents. In the worst case thyristor 1 has no leakage and all others have $\Delta I$. The string current is $V_1/R$, so the others see $V_1 - R\,\Delta I$.

**Click 2:** solve for $V_1$. A smaller $R$ improves the sharing, but its loss grows. With 100 kΩ it is $3.96^2/0.1 = 157$ W for each resistor, for a constant voltage. In a rectifier the voltage changes, and the average loss is smaller.

**Click 3:** the numbers are those of the previous slide, with an assumed spread of the leakage current of 10 mA. The limit of 8 kV is reached near 410 kΩ.

**Click 4:** the thyristors also turn off at slightly different times, because their stored charges differ by $\Delta Q$. The first one to recover takes the voltage $\Delta Q/C$ more than the others. The capacitor in the snubber keeps this small, and its resistor limits the discharge current at the next turn-on.

## 11. 12-pulse Rectifier: Output
The curves are the rectified line voltages of the two bridges, 30° apart. The black envelope has twelve maxima per period.

With bridges in series the output is the **sum** of both bridge voltages, not the larger one. The sum has the same shape: two sine waves shifted by 30° add to one sine wave in the middle between them.

The ripple falls from 14 % peak to peak of the average for 6 pulses to 3.4 % for 12 pulses. Its lowest frequency rises from 300 Hz to 600 Hz with 50 Hz mains, so a smaller dc filter is enough.

## 12. 12-pulse Rectifier: Average and Ripple
The previous slide shows the line voltages. Here are the output voltages of the two bridges and their sum, with the correct scale. The rms value of the line voltage is the unit.

**Click 1:** each bridge output consists of pieces of sine waves with the peak $\sqrt2 V_{LL}$. The sum of two pieces that are 30° apart is again a piece of a sine wave. Its peak is a little less than twice as high, because the two maxima do not come at the same time.

**Click 2:** with $p$ pulses, each piece lasts $2\pi/p$ around its peak:

$$V_d = \frac{p}{2\pi}\int_{-\pi/p}^{\pi/p}\hat V\cos\theta\,d\theta = \hat V\,\frac{p}{\pi}\sin\frac{\pi}{p}$$

For one bridge, $p=6$ and $\hat V = \sqrt2V_{LL}$ give the known $1.35\,V_{LL}$. For $p=12$ and $2.73\,V_{LL}$ the result is $2.70\,V_{LL}$, exactly twice as much. Adding a phase shift does not change the average, only the ripple.

**Click 3:** the ripple is measured peak to peak and divided by the average.

This holds for diodes, or thyristors with $\alpha = 0$, and without commutation overlap. With a firing angle the average falls with $\cos\alpha$ and the ripple grows.

## 13. 12-pulse Rectifier: Input
The two upper curves are the currents that the bridges draw on the primary side, for a smooth dc current. The star bridge gives the known 120° blocks. The current of the delta bridge changes its shape in the transformer to a two-step wave.

Both contain the 5th and 7th harmonics with the same amplitude, but with opposite sign. In the sum they vanish, and the line current becomes a staircase close to a sine wave. Its distortion is 15 %, against 31 % for the six-pulse bridge.

## 14. Where Do the 5th and 7th Harmonics Go?
The previous slide shows that the sum looks better. This slide explains it harmonic by harmonic. Red belongs to the star bridge, blue to the delta bridge, both seen from the primary side.

**Click 1:** the whole current waveform of the second bridge comes 30° later. A shift of the waveform by 30° is a shift of the $h$-th harmonic by $h\cdot30°$ of its own period.

**Click 2:** the transformer that delays the voltages by 30° brings the fundamental of the current back into phase on the primary side. It does the same with every positive-sequence current. In a three-phase system the 7th and the 13th harmonic have positive sequence, the 5th and the 11th have negative sequence. A star-delta transformer shifts a negative-sequence system in the other direction.

**Click 3:** the total shift is 180° for 5 and 7, so the phasors cancel, and 360° for 11 and 13, so they add. The same calculation for 17 and 19 gives $510+30=540°$ and $570-30=540°$, again opposite phase.

**Click 4:** the 5th harmonic of each bridge is 20 % of its fundamental. With 0.55 and 0.45 of the current the rest is $0.1 \cdot 20\,\% = 2\,\%$. Bridges in series carry the same dc current and share well by themselves. Bridges in parallel need a control or a reactor between them.

## 15. What about harmonics?
A rectifier with $p$ pulses produces, on the ac side, only the harmonics

$$h = n\,p \pm 1, \qquad n=1,2,3,\ldots$$

- 6 pulses: 5, 7, 11, 13, …
- 12 pulses: 11, 13, 23, 25, …
- 18 pulses: 17, 19, 35, 37, …
- 24 pulses: 23, 25, 47, 49, …

With ideal commutation each remaining harmonic has the amplitude $1/h$ of the fundamental, so a higher pulse number removes the largest ones. Harmonics divisible by three do not occur, because the three line currents must add up to zero. On the dc side the harmonics are the multiples of $p$.

**The figure** shows the ideal amplitudes $1/h$. The dashed bars are the harmonics of the six-pulse rectifier that cancel. The remaining bars do not change their height: more pulses remove harmonics, but they do not reduce the others. The THD is calculated from all harmonics up to a very high order.

## 16. Multi-pulse Rectifiers, live
Left: the line voltages of all bridges as rotating vectors. In each bridge the vector that points highest is conducting. With more bridges, one of them is always close to the vertical axis, so the sum hardly changes.

Middle: the ripple of the output, magnified, and the line current. Right: the harmonics. The grey bars are those that cancel.

Go through 6, 12, 18 and 24 pulses. The distortion falls from 31 % to 15 %, 10 % and 8 %. The first step brings the most, and every further one costs another transformer and bridge.

## 17. What about harmonics?
The figure gives typical values of real installations, so they differ from the ideal $1/h$ rule. The area of each circle is the harmonic current in percent of the fundamental, the bar is the total distortion.

- A six-pulse rectifier with capacitor and no line reactor on a strong grid is far worse than the ideal: 80 % fifth harmonic, because the current comes in short pulses.
- A line reactor of 2 to 5 % spreads the pulses and reduces the distortion to 44 % or 34 %. It is the cheapest improvement.
- With 12 pulses the 11th is the largest harmonic. Small 5th and 7th harmonics remain, since the bridges never share the load perfectly.
- An 18-pulse rectifier or a harmonic filter comes below 5 %.

## 18. HVDC Rectifiers
High-voltage direct current transmission is the most important use of the 12-pulse thyristor bridge. A dc line has no reactive power, needs only two conductors, and connects networks of different frequency. The converter stations are expensive, so HVDC pays off for long overhead lines (roughly above 600 to 800 km) and for sea cables longer than about 50 km. The next slides show real installations.

**Click 1, the circuit:** each converter is a 12-pulse thyristor bridge. The rectifier works with a small $\alpha$, the inverter with $\alpha$ near 150°, so that its voltage has the opposite sign and it takes power from the dc side. The line has no reactance in steady state, and only the resistance $R_{line}$ limits the current. A small change of one voltage therefore changes the current a lot: 1 % of 350 kV is 3.5 kV, and this gives 350 A or 17 % of the current. So one converter, normally the rectifier, controls the current, and the other one controls the voltage. The voltage drop of the converters due to commutation is not in the formula. The line resistance of 10 Ω is an example value.

**Click 2, the cost:** the diagram shows the principle and has no scale for the cost. A dc line starts with expensive converter stations. Each kilometre costs less, since two conductors are enough instead of three and no reactive power has to be compensated. For sea cables the capacitive charging current makes ac impossible beyond some tens of kilometres, and the break-even comes much earlier.

## 19. How does it look like?
The tall hanging structures are the thyristor valves. They hang from the ceiling, which protects them in an earthquake and keeps the high-voltage end away from the floor. Each contains many thyristors in series with their snubbers and grading resistors, cooled by water.

The valves are fired by light through glass fibres, since the electronics sit at hundreds of kilovolts above ground. The rounded metal parts prevent a high electric field at corners.

## 20. How does it look like?
The schematic shows the complete link between Benmore on the South Island and Haywards on the North Island. It has two poles, one positive and one negative, each with a 12-pulse converter at both ends. The dc line crosses the sea in cables.

If one pole fails, the other can continue with the current returning through the ground electrode, at reduced power. To reverse the power, the thyristor converters keep the direction of the current and reverse the voltage, since thyristors conduct in one direction only.

## 21. How does it look like?
The map shows long dc lines in China. The hydro power stations in the west and the cities at the coast are far apart, the case for which HVDC at 800 kV was developed.

Watch the video of the injected fault with a question in mind: an ac line fault makes thyristors in the inverter miss their commutation. This commutation failure short-circuits the dc side for a moment. The rectifier then reduces the current by delaying its firing angle.

## 22. Even more pulses?
Four six-pulse bridges give 24 pulses if their supplies are shifted by 15° each. Two transformers produce the four voltages. Each has a star and a delta secondary, 30° apart. The primary windings shift one transformer by $+7.5°$ and the other by $-7.5°$, so the bridges get 0°, 15°, 30° and 45°.

The bridges are in series here. The same current flows in all of them, and this gives good cancellation without extra control.

## 23. Even more pulses?
Compare the rows. The output ripple falls from 14 % to 3.4 % and 0.9 %, and the line current approaches a sine wave. In the 24-pulse case the first harmonics are the 23rd and 25th.

The steps have a limit. Real transformers have small angle and voltage errors, the grid voltages are never perfectly balanced, and the lower harmonics come back at a level of a few percent. Beyond 24 pulses, active rectifiers with pulse width modulation are often the simpler solution.

## 24. Even more pulses?
This system connects two 33 kV networks through a dc link. Each side has eight three-level GTO converters, and $8\times6=48$ pulses. The transformers add the eight output voltages, each shifted by 7.5°.

The advantage is that the switches operate only once per mains period. GTOs switch slowly, so high-frequency modulation was not possible at this power. The harmonics are removed by the transformers, not by fast switching. The two capacitors $C_1$ and $C_2$ form the midpoint N, which the three-level converters need.

## 25. Frequency Conversion
**Click 2:** a cycloconverter builds a low-frequency voltage directly from pieces of the mains voltage.

**Click 3:** there is no dc link and no large capacitor. Power passes through only one conversion stage and can flow in both directions.

**Click 4:** its field is large, slow machines: ore mills, ship propulsion, rolling mills. The output frequency is limited to about 40 % of the input frequency, because each output half wave needs enough pieces. The drawbacks are the many thyristors, a poor power factor, and input harmonics that move with the output frequency. Voltage source inverters have taken over most of the market.

**The figure** shows both circuits with their voltages. In the upper one a rectifier makes a nearly constant dc voltage, and the inverter switches it on and off to form pulses. Their average is the red sine. The dc link makes the output frequency independent of the input.

In the lower one two thyristor bridges connect one phase of the motor directly to the mains. Bridge P carries the positive half wave of the current, bridge N the negative one. The black motor voltage always follows one of the grey line voltages of the mains. A three-phase motor needs three of these circuits, 36 thyristors in all.

## 26. Cycloconverters
The circuit consists of two controlled bridges in anti-parallel on one load. The positive converter P can carry only positive load current, the negative converter N only negative current. Together they work in all four quadrants.

Both bridges must not conduct at the same time without precautions: a thyristor of P and one of N would short the source. Either the control blocks one bridge until the current of the other is zero, or a reactor between them limits the circulating current.

## 27. Cycloconverters
The upper curve is the mains voltage and the lower one the output with a resistive load. For three half waves the converter P rectifies, then N does the same with opposite sign. One output period takes three input periods, so $f_o=f_s/3$.

The firing angle changes within each half cycle: here 60°, 0°, 60°. The delay reduces the first and the last pulse, so the local average follows the dashed sine wave. With a constant angle of 0° the output would resemble a square wave with strong low-order harmonics.

## 28. Cycloconverters
With a three-phase source, two three-pulse converters are enough for one output phase. The three thyristors of P have a common cathode and drive positive current through the load to the neutral. The three thyristors of N have a common anode and carry the negative current.

At any instant the control can choose between three input voltages, so the output follows the reference much better than in the single-phase case. Commutation is natural: a thyristor that is fired has a higher voltage than the one that conducts, and it takes over the current.

## 29. Cycloconverters
The upper diagram shows the desired output voltage and the load current, which lags behind it. The sign of the **current** selects the converter: P for positive and N for negative.

- Voltage and current with the same sign: the active converter rectifies, power flows to the load.
- Opposite signs: it inverts, and power returns to the mains.

Below, the thick line is the real load voltage, made of pieces of the six input voltages. Its average follows the dashed reference. The firing instants result from comparing the reference with cosine waves, so that $\cos\alpha$ is proportional to the desired voltage.

## 30. Cycloconverters: The Firing Angle
The previous slide says that the firing instants come from cosine waves. Here is the formula behind it.

**Click 1:** if the output frequency is low, the reference hardly changes within one pulse. The bridge then gives its usual average voltage for the present angle.

**Click 2:** solve for $\alpha$. In the positive half wave $\alpha_P$ is below 90° and the converter P rectifies. In the negative half wave it is above 90°. Converter N is connected in reverse, so it needs the angle $180° - \alpha_P$ for the same voltage. With these angles both have the same average voltage at any time, and the current can change from one to the other without a jump.

**Click 3:** $V_{d0} = 1.35 \cdot 400 = 540$ V and $V_o = 0.9 \cdot 540/\sqrt2 = 344$ V. A value of $r=1$ is not possible: $\alpha$ would have to reach 180°, and the thyristors need time for commutation and turn-off before that. Here the largest angle is 154°.

**Click 4:** a bridge with the angle $\alpha$ takes a current that lags by $\alpha$. The angle varies between 26° and 154° for $r=0.9$ and stays near 90° most of the time for small $r$. A cycloconverter therefore always takes reactive power, even with a resistive load.

The formula assumes continuous load current and no overlap.

## 31. Cycloconverters
With 12 pulses the converter can choose among twice as many input voltages. The pieces are shorter, the steps smaller, and the average follows the reference more closely. The intervals of rectifying and inverting are unchanged, because they depend only on the phase angle of the load.

The same transformer trick as in the 12-pulse rectifier is used: star and delta windings give voltages shifted by 30°. The benefit goes to both sides, with less ripple current in the motor and fewer harmonics in the mains.

## 32. Cycloconverter, live
The red area is the time in which converter P conducts, the blue area belongs to N. The text below gives the present firing angle.

- Set the load angle to 0°: there is no inverting interval. At 90° the converter inverts for half of the time and the average power is zero.
- Reduce the amplitude: the firing angle stays near 90° even at the peak. The current is then switched at large delay, and the input power factor is poor.
- Raise the output frequency to 25 Hz with 3 pulses: only a few pieces are left per half wave, and the output is badly distorted. This is why the frequency is limited.

## 33. Cycloconverters
Each output phase has its own dual converter with 12 thyristors, 6 for P and 6 for N. Three phases need 36 thyristors. The three references are 120° apart.

All bridges are connected to the same three supply lines, so the load phases must not be connected to each other. Otherwise two bridges would short the supply through the common point. The motor therefore has six terminals, as drawn. The alternative is a separate transformer winding for every bridge, which then permits a star-connected motor.

## 34. Cycloconverters
Here every output phase has two bridges in series for each current direction. The red block carries positive current, the blue block negative current. Each group contains 24 thyristors, which makes 72 in total.

Every phase has a transformer with one star and one delta secondary, 30° apart. This gives 12 pulses, and it also isolates the output phases from each other. So the load can be connected in star, as drawn at the bottom.

The effort is large, but it pays off in drives of many megawatts at low speed, where no gearbox and no fast switching are needed.
