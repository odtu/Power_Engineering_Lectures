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

## 10. 12-pulse Rectifier: Output
The curves are the rectified line voltages of the two bridges, 30° apart. The black envelope has twelve maxima per period.

With bridges in series the output is the **sum** of both bridge voltages, not the larger one. The sum has the same shape: two sine waves shifted by 30° add to one sine wave in the middle between them.

The ripple falls from 14 % peak to peak of the average for 6 pulses to 3.4 % for 12 pulses. Its lowest frequency rises from 300 Hz to 600 Hz with 50 Hz mains, so a smaller dc filter is enough.

## 11. 12-pulse Rectifier: Input
The two upper curves are the currents that the bridges draw on the primary side, for a smooth dc current. The star bridge gives the known 120° blocks. The current of the delta bridge changes its shape in the transformer to a two-step wave.

Both contain the 5th and 7th harmonics with the same amplitude, but with opposite sign. In the sum they vanish, and the line current becomes a staircase close to a sine wave. Its distortion is 15 %, against 31 % for the six-pulse bridge.

## 12. What about harmonics?
A rectifier with $p$ pulses produces, on the ac side, only the harmonics

$$h = n\,p \pm 1, \qquad n=1,2,3,\ldots$$

- 6 pulses: 5, 7, 11, 13, …
- 12 pulses: 11, 13, 23, 25, …
- 18 pulses: 17, 19, 35, 37, …
- 24 pulses: 23, 25, 47, 49, …

With ideal commutation each remaining harmonic has the amplitude $1/h$ of the fundamental, so a higher pulse number removes the largest ones. Harmonics divisible by three do not occur, because the three line currents must add up to zero. On the dc side the harmonics are the multiples of $p$.

## 13. Multi-pulse Rectifiers, live
Left: the line voltages of all bridges as rotating vectors. In each bridge the vector that points highest is conducting. With more bridges, one of them is always close to the vertical axis, so the sum hardly changes.

Middle: the ripple of the output, magnified, and the line current. Right: the harmonics. The grey bars are those that cancel.

Go through 6, 12, 18 and 24 pulses. The distortion falls from 31 % to 15 %, 10 % and 8 %. The first step brings the most, and every further one costs another transformer and bridge.

## 14. What about harmonics?
The table gives typical values of real installations, so they differ from the ideal $1/h$ rule.

- A six-pulse rectifier with capacitor and no line reactor on a strong grid is far worse than the ideal: 80 % fifth harmonic, because the current comes in short pulses.
- A line reactor of 2 to 5 % spreads the pulses and reduces the distortion to 44 % or 34 %. It is the cheapest improvement.
- With 12 pulses small 5th and 7th harmonics remain, since the bridges never share the load perfectly.
- An 18-pulse rectifier or a harmonic filter comes below 5 %.

## 15. HVDC Rectifiers
High-voltage direct current transmission is the most important use of the 12-pulse thyristor bridge. A dc line has no reactive power, needs only two conductors, and connects networks of different frequency. The converter stations are expensive, so HVDC pays off for long overhead lines (roughly above 600 to 800 km) and for sea cables longer than about 50 km. The next slides show real installations.

## 16. How does it look like?
The tall hanging structures are the thyristor valves. They hang from the ceiling, which protects them in an earthquake and keeps the high-voltage end away from the floor. Each contains many thyristors in series with their snubbers and grading resistors, cooled by water.

The valves are fired by light through glass fibres, since the electronics sit at hundreds of kilovolts above ground. The rounded metal parts prevent a high electric field at corners.

## 17. How does it look like?
The schematic shows the complete link between Benmore on the South Island and Haywards on the North Island. It has two poles, one positive and one negative, each with a 12-pulse converter at both ends. The dc line crosses the sea in cables.

If one pole fails, the other can continue with the current returning through the ground electrode, at reduced power. To reverse the power, the thyristor converters keep the direction of the current and reverse the voltage, since thyristors conduct in one direction only.

## 18. How does it look like?
The map shows long dc lines in China. The hydro power stations in the west and the cities at the coast are far apart, the case for which HVDC at 800 kV was developed.

Watch the video of the injected fault with a question in mind: an ac line fault makes thyristors in the inverter miss their commutation. This commutation failure short-circuits the dc side for a moment. The rectifier then reduces the current by delaying its firing angle.

## 19. Even more pulses?
Four six-pulse bridges give 24 pulses if their supplies are shifted by 15° each. Two transformers produce the four voltages. Each has a star and a delta secondary, 30° apart. The primary windings shift one transformer by $+7.5°$ and the other by $-7.5°$, so the bridges get 0°, 15°, 30° and 45°.

The bridges are in series here. The same current flows in all of them, and this gives good cancellation without extra control.

## 20. Even more pulses?
Compare the rows. The output ripple falls from 14 % to 3.4 % and 0.9 %, and the line current approaches a sine wave. In the 24-pulse case the first harmonics are the 23rd and 25th.

The steps have a limit. Real transformers have small angle and voltage errors, the grid voltages are never perfectly balanced, and the lower harmonics come back at a level of a few percent. Beyond 24 pulses, active rectifiers with pulse width modulation are often the simpler solution.

## 21. Even more pulses?
This system connects two 33 kV networks through a dc link. Each side has eight three-level GTO converters, and $8\times6=48$ pulses. The transformers add the eight output voltages, each shifted by 7.5°.

The advantage is that the switches operate only once per mains period. GTOs switch slowly, so high-frequency modulation was not possible at this power. The harmonics are removed by the transformers, not by fast switching. The two capacitors $C_1$ and $C_2$ form the midpoint N, which the three-level converters need.

## 22. Frequency Conversion
**Click 2:** a cycloconverter builds a low-frequency voltage directly from pieces of the mains voltage.

**Click 3:** there is no dc link and no large capacitor. Power passes through only one conversion stage and can flow in both directions.

**Click 4:** its field is large, slow machines: ore mills, ship propulsion, rolling mills. The output frequency is limited to about 40 % of the input frequency, because each output half wave needs enough pieces. The drawbacks are the many thyristors, a poor power factor, and input harmonics that move with the output frequency. Voltage source inverters have taken over most of the market.

## 23. Cycloconverters
The circuit consists of two controlled bridges in anti-parallel on one load. The positive converter P can carry only positive load current, the negative converter N only negative current. Together they work in all four quadrants.

Both bridges must not conduct at the same time without precautions: a thyristor of P and one of N would short the source. Either the control blocks one bridge until the current of the other is zero, or a reactor between them limits the circulating current.

## 24. Cycloconverters
The upper curve is the mains voltage and the lower one the output with a resistive load. For three half waves the converter P rectifies, then N does the same with opposite sign. One output period takes three input periods, so $f_o=f_s/3$.

The firing angle changes within each half cycle: here 60°, 0°, 60°. The delay reduces the first and the last pulse, so the local average follows the dashed sine wave. With a constant angle of 0° the output would resemble a square wave with strong low-order harmonics.

## 25. Cycloconverters
With a three-phase source, two three-pulse converters are enough for one output phase. The three thyristors of P have a common cathode and drive positive current through the load to the neutral. The three thyristors of N have a common anode and carry the negative current.

At any instant the control can choose between three input voltages, so the output follows the reference much better than in the single-phase case. Commutation is natural: a thyristor that is fired has a higher voltage than the one that conducts, and it takes over the current.

## 26. Cycloconverters
The upper diagram shows the desired output voltage and the load current, which lags behind it. The sign of the **current** selects the converter: P for positive and N for negative.

- Voltage and current with the same sign: the active converter rectifies, power flows to the load.
- Opposite signs: it inverts, and power returns to the mains.

Below, the thick line is the real load voltage, made of pieces of the six input voltages. Its average follows the dashed reference. The firing instants result from comparing the reference with cosine waves, so that $\cos\alpha$ is proportional to the desired voltage.

## 27. Cycloconverters
With 12 pulses the converter can choose among twice as many input voltages. The pieces are shorter, the steps smaller, and the average follows the reference more closely. The intervals of rectifying and inverting are unchanged, because they depend only on the phase angle of the load.

The same transformer trick as in the 12-pulse rectifier is used: star and delta windings give voltages shifted by 30°. The benefit goes to both sides, with less ripple current in the motor and fewer harmonics in the mains.

## 28. Cycloconverter, live
The red area is the time in which converter P conducts, the blue area belongs to N. The text below gives the present firing angle.

- Set the load angle to 0°: there is no inverting interval. At 90° the converter inverts for half of the time and the average power is zero.
- Reduce the amplitude: the firing angle stays near 90° even at the peak. The current is then switched at large delay, and the input power factor is poor.
- Raise the output frequency to 25 Hz with 3 pulses: only a few pieces are left per half wave, and the output is badly distorted. This is why the frequency is limited.

## 29. Cycloconverters
Each output phase has its own dual converter with 12 thyristors, 6 for P and 6 for N. Three phases need 36 thyristors. The three references are 120° apart.

All bridges are connected to the same three supply lines, so the load phases must not be connected to each other. Otherwise two bridges would short the supply through the common point. The motor therefore has six terminals, as drawn. The alternative is a separate transformer winding for every bridge, which then permits a star-connected motor.

## 30. Cycloconverters
Here every output phase has two bridges in series for each current direction. The red block carries positive current, the blue block negative current. Each group contains 24 thyristors, which makes 72 in total.

Every phase has a transformer with one star and one delta secondary, 30° apart. This gives 12 pulses, and it also isolates the output phases from each other. So the load can be connected in star, as drawn at the bottom.

The effort is large, but it pays off in drives of many megawatts at low speed, where no gearbox and no fast switching are needed.
