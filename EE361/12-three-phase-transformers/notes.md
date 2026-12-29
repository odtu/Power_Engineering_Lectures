## 2. WHY 3-PHASE?
- **More power per wire:** for the same line voltage, power and line loss, three wires need only 75 % of the copper that two single-phase wires need.
- **Constant power:** single-phase power pulsates at twice the line frequency. In a balanced three-phase system the three pulsations are 120° apart and cancel, so the sum is constant. Motors and generators see a smooth torque.
- **Rotating MMF:** three windings shifted in space with three currents shifted in time make a field that turns by itself. This is the basis of ac machines and a main topic of EE362.

The figure shows the second point with resistive loads. One phase gives $p = VI(1 + \cos 2\omega t)$, which falls to zero 100 times per second in a 50 Hz network. The three pulsating parts are $240^\circ$ apart and add up to zero, so the sum is $3VI$ at every instant.

## 3. Delta (Delta) - Wye (Y) Connection
Three identical elements can be connected in two ways. In delta each element lies between two lines and there is no common point. In wye each element lies between one line and a common point, the neutral.

The source, each side of a transformer, and the load can each use either connection, and they do not have to match.

## 4. Wye(or Star) Connection (Y)
In wye, the line current has nowhere to go but through the phase element, so $I_{line} = I_{phase}$.

The line voltage is the difference of two phase voltages, $V_{12} = V_1 - V_2$. Two phasors of equal length, 120° apart, differ by $2V\cos 30^\circ = \sqrt3\,V$, and for phase order 1-2-3 the line voltage leads $V_1$ by 30°. The Turkish network gives an example: 230 V to neutral, 400 V between lines.

The neutral carries the sum of the three currents, which is zero in a balanced system.

## 5. Delta Connection (Delta)
In delta each winding is connected directly between two lines, so $V_{LL} = V_{phase}$. At each corner two phase currents meet. For corner A, KCL gives $I_A = I_a - I_c$. The two currents are 120° apart, so the line current is $\sqrt3$ times the phase current and lags $I_a$ by 30° (phase order A-B-C).

Read the figure in this order: polarity marks on the three windings, arrows of the phase currents, then the line currents leaving the corners. The braces on the right name the voltages between the lines. A delta has no neutral.

## 6. Power Relations
**Click 1.** Each phase gives $V_{ph} I_{ph}$, so three phases give $S = 3V_{ph}I_{ph}$. The figure shows both connections on the same line, 400 V and 10 A. In wye a phase has 231 V and 10 A. In delta it has 400 V and 5.77 A. The product is the same, 2.31 kVA per phase and 6.93 kVA in total.

**Click 2.** Replace the phase values by line values:

- wye: $3\,(V_{LL}/\sqrt3)\,I_L = \sqrt3\,V_{LL} I_L$
- delta: $3\,V_{LL}\,(I_L/\sqrt3) = \sqrt3\,V_{LL} I_L$

The result is the same. This is useful because in practice you measure line quantities and often do not know the connection inside. Do not mix the two forms: $3V_{LL}I_L$ is wrong by a factor of $\sqrt3$. When data do not say otherwise, a three-phase voltage is a line-to-line value.

## 7. Try it: Line vs Phase
The explorer shows where $\sqrt3$ and 30° come from. In wye, watch how the line voltage appears as the difference between two phase voltages. In delta, watch the same construction for the currents.

Try to predict the phase shift before you look. If you can draw both diagrams by hand, you do not need to memorize which quantity gets the factor $\sqrt3$.

## 8. Impedance Transformation
The two networks are equivalent if every pair of terminals shows the same impedance. For equal elements, look between $N_1$ and $N_2$ with $N_3$ open:

- wye: $2Z_Y$
- delta: $Z_\Delta \parallel 2Z_\Delta = \tfrac{2}{3} Z_\Delta$

Setting them equal gives $Z_\Delta = 3Z_Y$. For unequal elements the general rule is $R_1 = R_b R_c/(R_a + R_b + R_c)$: multiply the two delta resistors that touch the node and divide by the sum.

The conversion lets us draw every three-phase circuit as one phase to neutral.

## 9. 3-Phase Transformers
The left side shows the three windings as they sit on the core. The grey bars are the links between their ends. The right side shows the same connection as a circuit. The dot marks the start of a winding.

- **Star:** all lower ends are joined and form the neutral $N$. The starts go to the lines A, B, C.
- **Delta:** the end of each winding is joined to the start of the next one, so the three form a closed ring. Winding a lies between A and B, b between B and C, c between C and A. Each corner feeds one line.

The windings are identical in both cases; only the links between the ends differ. This can be done independently for the primary and the secondary.

## 10. 3-Phase Transformer
You can use three single-phase transformers or put all six windings on one core. The three fluxes in a balanced system add up to zero, so the common return limbs are not needed. One three-limb core replaces three complete cores.

This saves steel, weight, core loss and money. The bank of three units also has advantages: each unit is easier to transport, and one spare unit covers all phases. Very large transformers are sometimes built this way.

## 11. 3-Phase Transformers
Each limb carries the primary and the secondary of one phase, and one grey band marks all windings of one three-phase side. Windings on the same limb share the same flux, so $V_1/V_4 = N_1/N_4$, just like in a single-phase transformer.

The core does not decide between wye and delta. All six windings have their own two terminals, and the connection is made outside. In a real transformer the two windings of a limb lie inside each other, not above each other, to keep the leakage flux low.

## 12. A Real 3-Phase Transformers
Three limbs, three blue winding packages, and the terminal block on top. Compare it with the previous drawing: each package contains the primary and the secondary of one phase, wound one over the other. The orange wires bring the winding ends and tappings to the terminals, where the connection is made.

This is a dry-type transformer. It is cooled by air and needs no tank.

## 13. Flux Path in a 3-Phase Transformer
The animation shows the result of a field calculation. The purple arrows are the flux in the core, the red arrows belong to the windings around the limbs.

Follow one limb through a cycle: its flux rises, falls and reverses, and the neighbouring limbs follow 120° later. The flux seems to move from limb to limb, although nothing in the core turns.

## 14. Flux Path in a 3-Phase Transformer
The same core seen from the front. At the moment when the flux in one limb is at its maximum and points upwards, each of the other two carries half of it downwards: $\cos 0 = 1$, $\cos(\pm 120^\circ) = -\tfrac12$.

The path for the middle limb is shorter than for the outer ones. The magnetizing currents of a three-limb core are therefore slightly different in the three phases, even with perfectly balanced voltages.

## 15. Flux in a Three-Limb Core, live
The arrows are the instantaneous fluxes, and the lower curve is their sum.

- **Balanced sinusoids:** the sum is zero at every instant. The yokes only pass flux from one limb to the others.
- **3rd harmonic:** $3 \cdot 120^\circ = 360^\circ$, so the third harmonics of the three phases are in phase. They add instead of cancelling, and the sum must return through oil and tank, where it causes extra loss.
- **Phase c missing:** the other two fluxes do not cancel. The sketch draws the rest outside the core; in a real core much of it can use the free limb.

## 16. 3-Phase Transformers
There are two ways to combine steel and copper.

- **Core type:** the windings surround the limbs. It is easy to insulate and to repair and is the common choice for power and distribution transformers.
- **Shell type:** the steel surrounds the windings. The middle limb carries the full flux and the outer limbs half each. Leakage is low and the windings are well supported against short-circuit forces.

The E-I transformer in the previous lecture was a single-phase shell type.

## 17. Connection Options
The transformer is the same in all four pictures: three windings on the primary side and three on the secondary side. Windings with the same colour sit on the same limb. Only the grey links at the ends are different. A star needs one bar. A delta needs three links, each from the end of one winding to the start of the next.

The first letter is the primary, the second the secondary. The clicks show Y-Y top left, Δ-Δ top right, Y-Δ bottom left, Δ-Y bottom right. Three questions decide between them.

- Do we need a neutral? Only a wye has one, at the bar.
- Which winding sees which voltage? In wye the winding sees $V_{LL}/\sqrt3$, which saves insulation at high voltage. In delta it carries $I_L/\sqrt3$, which suits high currents.
- What happens to third harmonics and to the phase angle? The ring of a delta gives the third harmonic a closed path. Mixed connections shift the voltages by 30°.

## 18. Transformer Nameplates
How to read this 100 kVA distribution transformer:

- **Currents:** $100\,000/(\sqrt3 \cdot 11\,000) = 5.25$ A and $100\,000/(\sqrt3 \cdot 415) = 139$ A, as printed.
- **Dyn11:** HV delta, LV wye with neutral brought out, LV leads HV by 30° (11 o'clock).
- **Short-circuit impedance 3.88 %:** this fraction of rated voltage drives rated current in the short circuit test.
- **Losses:** 145 W no-load, 1750 W at full load. Efficiency at full load and unity pf is 98.1 %; the best load is $\sqrt{145/1750} = 29$ %.
- **Taps:** ±5 % in steps of 2.5 %, set without load.
- **ONAN:** oil natural, air natural cooling.

## 19. Wye-Wye: (Y-Y)
Both sides are in wye, so $V_{1a}$ and $V_{2a}$ are the voltages of the same limb and in phase. Line voltages are $\sqrt3$ times larger on both sides, so the line ratio equals the turns ratio and the phase shift is zero.

The weak point is the third harmonic. The core needs a magnetizing current with a third harmonic to make a sinusoidal flux. Without a neutral wire the three equal harmonics cannot flow, because their sum must be zero. The flux and the phase voltages are then distorted. With a neutral the current flows but disturbs the network and telephone lines. A third winding in delta is the usual cure.

## 20. Delta-Delta: (Delta- Delta)
Each winding is connected directly between two lines on both sides, so $V_{AB} = V_{1a}$ and $V_{ab} = V_{2a}$. The line ratio is the turns ratio and there is no phase shift.

The third-harmonic magnetizing current circulates inside the delta and does not enter the lines, so the flux stays sinusoidal. Another advantage: with a bank of three units, the system can continue with two units in open delta at about 58 % of the original rating. The disadvantages are that there is no neutral, and each winding must be insulated for the full line voltage.

## 21. The 3rd Harmonic Problem
This slide explains the remarks about harmonics on the two slides before.

**Upper plot.** The applied voltage fixes a sinusoidal flux. Because of saturation the current that belongs to it is pointed. In this example the 3rd harmonic is 28 % of the fundamental.

**Click 1, middle plot.** The fundamentals of the three phases are 120° apart and cancel. The 3rd harmonics are shifted by $3 \cdot 120^\circ = 360^\circ$, so they are in phase and add. What remains is a current of three times the line frequency. The same is true for the 9th, 15th and so on.

**Click 2.** This sum must flow somewhere. In a delta all three windings form a ring, and the current circulates in it without entering the lines. In Y-Y without neutral the sum is forced to zero. Then the flux cannot be sinusoidal any more.

**Lower plot.** The dashed curve is the sinusoidal phase voltage, the solid one the voltage without a path for the 3rd harmonic. Its peak is 37 % higher, which stresses the insulation. The line-to-line voltages stay sinusoidal, because the equal harmonics cancel in the difference.

The curves are computed for a bank of three single-phase units with $i = 0.4\lambda + 0.6\lambda^9$ (per unit), without hysteresis. In a three-limb core the 3rd harmonic flux must return through air and tank, so the distortion of the voltage is much smaller.

## 22. Wye-Delta: (Y-Delta)
Here the primary winding sees $V_{AN} = V_{AB}/\sqrt3$, while the secondary winding is connected directly between lines $a$ and $b$. So $V_{ab}$ is in phase with $V_{AN}$, and $V_{AN}$ lags $V_{AB}$ by 30°. The secondary line voltage lags the primary one by 30° with this wiring.

The line ratio is $\sqrt3\,N_1/N_2$: the connection steps down by an extra factor of $\sqrt3$. The wye on the high voltage side needs less insulation and gives a neutral for grounding, so it fits step-down units at the receiving end of a line.

## 23. Delta-Wye: (Delta-Y)
The primary winding lies between two lines, so $V_{an}$ is in phase with $V_{AB}$. The secondary line voltage $V_{ab}$ leads $V_{an}$ by 30°, so it leads $V_{AB}$ by 30°. The line ratio is $N_1/(\sqrt3\,N_2)$.

As a step-up unit the generator side is delta and the high voltage side is wye, with less insulation and a grounded neutral. In distribution it is used to step down as Dyn: the low voltage neutral gives 230 V for homes, and unbalanced single-phase loads and third harmonics are taken care of by the delta.

## 24. Where Does the 30° Come From?
Every phase shift in a transformer connection follows from one rule: the two windings on one limb have voltages in phase.

- **Click 1:** in delta-wye the primary winding lies between lines A and B, the secondary winding between terminal a and the neutral. So $V_{an}$ is parallel to $V_{AB}$ (red arrows).
- **Click 2:** the network sees the line voltage. $V_{ab}$ goes from the tip of $V_{bn}$ to the tip of $V_{an}$.
- **Click 3:** $1 - 1\angle{-120^\circ} = 1.5 + j0.866 = \sqrt3\,\angle 30^\circ$. The secondary line voltage leads the primary one by 30°. This is vector group Dy11: the secondary phasor stands at 11 o'clock when the primary stands at 12.
- **Click 4:** in Y-Y and Δ-Δ both sides use the same kind of voltage, and neither the factor nor the angle appears.

If the delta is closed the other way, with the winding between A and C, the shift is −30° (Dy1). For Y-Δ make the same construction with the roles exchanged. The phase order is A-B-C; with the opposite order the sign of the angle changes. Leakage and resistance are neglected.

## 25. The Four Connections Compared
Each picture shows the primary on the left and the secondary on the right, drawn as phasors. Windings with the same colour sit on one limb, so they are always parallel. The turns ratio is 25 in all four cases and the primary line voltage is 10 kV. The long arrows are the line voltages $V_{AB}$ and $V_{ab}$.

- **Clicks 1 and 2:** the two sides have the same shape. $V_{ab}$ is parallel to $V_{AB}$, and the line ratio is the turns ratio, 10 kV to 400 V.
- **Click 3, Y-Δ:** the primary winding sees only $10/\sqrt3 = 5.77$ kV. This gives 231 V in the secondary winding, and in a delta this is also the line voltage. The dashed line is the direction of $V_{AB}$: $V_{ab}$ lags by 30°.
- **Click 4, Δ-Y:** the primary winding sees 10 kV, the secondary winding has 400 V, and two windings in series give $400\sqrt3 = 693$ V between the lines. $V_{ab}$ leads by 30°.

A neutral exists only on a wye side. Homes need it for 230 V, high voltage networks need it for grounding. Put the wye on the side with the higher voltage, because each winding is insulated for only 58 % of the line voltage. The distribution transformer is the exception: there the neutral on the low voltage side is more important.

The uses are common practice, not strict rules.

## 26. Explore: Connection Types
The two windings of one limb see the same flux, so their voltages are in phase and their ratio is $N_1/N_2 = 25$. This is true for every connection. In the picture one colour is one limb, and the windings of one colour are always parallel on both sides.

The connection decides only what a winding sees. In a delta it sees the line voltage. In a star it sees the voltage from line to neutral, which is $\sqrt3$ smaller and 30° behind $V_{AB}$. Read the row of values from left to right: purple steps change the size and the angle.

- **Y-Y:** the two purple steps cancel, so the ratio is 25 and there is no shift.
- **Y-Δ:** only the first step remains. The line ratio is $25\sqrt3 = 43.3$, and $V_{ab}$ lags by 30°.
- **Δ-Y:** only the last step remains. The line ratio is $25/\sqrt3 = 14.4$, and $V_{ab}$ leads by 30°.
- **Δ-Δ:** no purple step at all, ratio 25 and no shift.

At 50 Hz, 30° is 1.67 ms. The sign belongs to the way the delta is wired here, with winding a between A and B. If the delta is closed the other way round, the sign changes. Transformers may be connected in parallel only if their shifts are equal. The link opens the page of Prof. Keysan, where you can also change the wiring.

## 27. Why the Shift Matters: Parallel Operation
For the calculation of one transformer the 30° can be ignored. When two transformers feed the same busbar, it decides between normal service and a fault.

- **Click 1:** both have the same rated voltages, so a voltmeter on each one shows the same value. The difference of the two phasors is the red arrow. The triangle is isosceles with 30° at the top, so its base is $2V\sin 15^\circ = 0.518\,V$.
- **Click 2:** this voltage drives a current around the loop of the two secondary windings. The primary sides are connected to the same stiff network. $z_1$ and $z_2$ are the short-circuit impedances in per unit, both on the same rated power and with the same $X/R$.
- **Click 3:** $0.518/0.08 = 6.5$. The protection trips at once.
- **Click 4:** a small difference of the ratio also drives a circulating current, for example 1 % difference gives $0.01/0.08 = 12.5\ \%$. If the impedances differ, the load does not divide in proportion to the ratings.

Before two transformers are connected in parallel for the first time, the voltage between corresponding terminals is measured. It must be zero.

## 28. Turns-Ratio vs Line Voltage Ratio
The turns ratio belongs to the windings on one limb: $n = N_1/N_2 = V_{1,ph}/V_{2,ph}$. The line ratio belongs to the terminals.

- Y-Y and Δ-Δ: line ratio $= n$
- Y-Δ: line ratio $= \sqrt3\, n$
- Δ-Y: line ratio $= n/\sqrt3$

The nameplate and the network use line-to-line voltages, so the line ratio is what you need for calculations. Use it also to refer impedances once everything is converted to per-phase wye. Using the turns ratio there is the most common mistake in this topic.

The table takes the same three transformers, 1000 V on the primary winding and 100 V on the secondary winding, and connects them in the four ways. The turns ratio is always 10. The line ratio changes by a factor of three between Δ-Y and Y-Δ, only by moving wires at the terminals.

## 29. Per-Phase Analysis of 3-Phase Transformers
A balanced three-phase circuit repeats itself three times, so one phase is enough.

1. Convert every delta to wye, impedances divided by 3.
2. Draw one line and the neutral. The neutral has no current, so it may be drawn as an ideal return.
3. Refer with the square of the line ratio. With everything in wye, the phase ratio is $(V_{1,LL}/\sqrt3)/(V_{2,LL}/\sqrt3)$, so $\sqrt3$ cancels. The formula on the slide moves an impedance from side 1 to side 2.
4. The 30° shift moves all voltages and currents of one side together, so magnitudes, losses and regulation do not change.

The figure shows the steps one below the other. In drawing 1 a delta load becomes a wye load. In drawing 2 one phase is left, with the line voltage ratio written on the ideal transformer. In drawing 3 the source and the impedance of side 1 have moved to side 2 (marked with a prime), and the ideal transformer is gone.

## 30. Example on 3-ph Transformers
Each unit has 10 kV on its HV winding and 230 V on its LV winding.

- HV in delta: $V_{LL} = 10$ kV. Winding current $2\,\mathrm{MVA}/10\,\mathrm{kV} = 200$ A, line current $\sqrt3 \cdot 200 = 346$ A.
- LV in wye: $V_{LL} = \sqrt3 \cdot 230 = 398$ V. Winding current $2\,\mathrm{MVA}/230\,\mathrm{V} = 8696$ A, and the line current is the same.

Check: $\sqrt3 \cdot 398 \cdot 8696 = 6$ MVA.

## 31. Example on 3-ph Transformers
b) Three units of 2 MVA give $S = 6$ MVA. The connection does not change this, because each winding still works at its own rated voltage and current.

c) The turns ratio is $10\,000/230 = 43.5$. The line ratio is $10\,000/398 = 25.1$. Their quotient is $\sqrt3$, as expected for Δ-Y.

## 32. Assume the transformer has an equivalent reactance transferred to LV side : jx_1' + jx_2 = j8mOmega
Work per phase in wye on the LV side. The source reactance is on the HV side and is moved with the square of the line ratio:

$$X'_s = \frac{0.3125}{25.1^2} = 0.496\ \mathrm{m}\Omega \approx 0.5\ \mathrm{m}\Omega$$

The equivalent circuit is a source $V'_s$ in series with $j0.5$ (source), $j8$ (transformer) and $j1.5$ mΩ (feeder), and then the load: $j10$ mΩ in total. The $8$ mΩ need no conversion, because they are already given on the LV side, where the windings are in wye.

## 33. Assume the transformer has an equivalent reactance transferred to LV side : jx_1' + jx_2 = j8mOmega
Rated current is 8696 A, and at unity power factor it is in phase with the load voltage:

$$V'_s = 230 + j\,8696 \cdot 0.010 = 230 + j87.0 = 245.9\,\angle 20.7^\circ\ \mathrm{V}$$

This is a line-to-neutral voltage on the LV side. As a line-to-line voltage on the HV side it is $245.9 \cdot \sqrt3 \cdot 25.1 = 10.69$ kV. The source must be about 7 % above 10 kV, although the drop is 87 V out of 230 V: at unity power factor the reactive drop is perpendicular to the voltage and mainly turns it.

## 34. Example: Solution
Compare your results with the list. Two checks are worth doing every time.

- Power on both sides: $\sqrt3 \cdot 10\,\mathrm{kV} \cdot 346\,\mathrm{A} = \sqrt3 \cdot 398\,\mathrm{V} \cdot 8696\,\mathrm{A} = 6$ MVA.
- Direction of referring: from HV to LV impedances become smaller (0.3125 Ω to 0.5 mΩ), voltages smaller, currents larger.

If you had used the turns ratio 43.5 instead of 25.1, $X'_s$ would be three times too small. The result in e) would change little here, but only because the source reactance is a small part of the total.

## 35. Example: Circuit and Phasors
The same solution as a drawing. The three reactances in series give $j10$ mΩ. The orange one was moved from the high voltage side.

**Click 1:** the phasor diagram is to scale. At unity power factor the current points along the load voltage, so the drop $jXI = j87$ V is at a right angle to it. The source voltage is the hypotenuse, $\sqrt{230^2 + 87^2} = 245.9$ V. A drop of 38 % of the load voltage raises the source voltage by only 6.9 %, but it turns it by 20.7°.

This angle is what carries the active power through a reactance. You will meet it again as the load angle of the synchronous machine in EE362.

## 36. Example (P.Sen Ex. 2.8)
The chain is: source, HV feeder, Y-Δ transformer bank, LV feeder, load. The clicks add the data one after the other.

Notice two details. The impedance $0.12 + j0.25\ \Omega$ is given for one transformer on its 230 V winding, and these windings are connected in delta. So it must be divided by 3 before it enters a per-phase wye circuit. And the load voltage of 230 V is line-to-line, so the phase value is $230/\sqrt3 = 132.8$ V.

## 37. Example (P.Sen Ex. 2.8)
The drawing shows all three phases. The wye with the HV windings is on the left; each winding sees $V_{LL}/\sqrt3 = 1330$ V at rated voltage, so the HV line voltage is 2304 V. On the right the LV windings form a delta with 230 V between the lines.

Each line has its own feeder impedance on both sides. Because everything is balanced, the three phases carry the same current with 120° shift, and one phase is enough for the calculation.

## 38. Example (P.Sen Ex. 2.8)
This is the per-phase wye circuit with an ideal transformer in the middle.

- Line ratio: $\sqrt3 \cdot 1330/230 = 10.02$, written as 10:1.
- Transformer impedance in wye on the LV side: $(0.12 + j0.25)/3 = 0.04 + j0.083\ \Omega$. On the HV side: multiplied by $10.02^2$, this gives $4.01 + j8.36\ \Omega$.

The HV feeder $0.8 + j5$ and the LV feeder $0.003 + j0.015$ keep their values, each on its own side.

## 39. Example (P.Sen Ex. 2.8)
Now everything is moved to the LV side and added.

- HV feeder: $(0.8 + j5)/100.3 = 0.008 + j0.050\ \Omega$
- Transformer: $0.040 + j0.083\ \Omega$
- LV feeder: $0.003 + j0.015\ \Omega$

The sum is $0.051 + j0.148\ \Omega$. The figure uses Sen's rounding, $V_L = 133$ V and $j0.149$, which gives 67.67 A. The next slide uses 132.8 V and gets 67.8 A. The difference is rounding only.

## 40. Example (P.Sen Ex. 2.8): Solution (per-phase Y, LV side)
The current is $27\,000/(\sqrt3 \cdot 230) = 67.8$ A, at $-\arccos 0.9 = -25.8^\circ$. Then

$$V'_s = 132.8 + 67.8\,\angle{-25.8^\circ}\,(0.051 + j0.148) = 140.5\,\angle 3.1^\circ\ \mathrm{V}$$

The line voltage at the source is $140.5 \cdot 10.02 \cdot \sqrt3 = 2437$ V. With the rounded ratio 10.0 you would get 2433 V. The source must be 6 % above the 2304 V that an ideal system would need, because of the drops in the feeders and the transformer.

## 41. Example on 3-ph Transformers
Refer everything to the 10 kV side. The transformer reactance is already given there as a per-phase wye value, so it needs no factor 3. Line ratio: $10/0.4 = 25$.

- Source: $E_s/\sqrt3$ in series with $jX_s$
- Cable: $j1\ \Omega$
- Transformer: $j10/3 = j3.33\ \Omega$
- Feeder: $1\ \mathrm{m}\Omega \cdot 25^2 = j0.625\ \Omega$
- Load: its per-phase wye impedance multiplied by 625

The total series reactance is $j(X_s + 4.96)\ \Omega$. Notice that 1 mΩ on the 400 V side counts like 0.6 Ω on the 10 kV side: short thick cables matter at low voltage.

## 42. Three-Phase Transformer: From the Tests to One Phase
The tests are the same as for one phase, with three lines. The voltmeter reads a line-to-line voltage, the ammeter a line current, and the wattmeter the total power of the three phases. The numbers belong to the nameplate of this lecture: load loss 1750 W, no-load loss 145 W, short-circuit impedance 3.88 %.

**Click 1.** Choose one phase, wye, seen from the 415 V side. The delta on the 11 kV side does not matter for the calculation, because we refer with the line ratio.

**Click 2.** Each phase takes one third of the 1750 W. At rated current this gives $R_{eq}$. Forgetting the factor 3 is the most common mistake.

**Click 3.** In the short-circuit test 427 V between the lines drive the rated 5.25 A. This is 3.88 % of 11 kV. The phase value divided by the current is 46.9 Ω on the 11 kV side. The square of the line ratio brings it to 66.8 mΩ on the 415 V side.

**Click 4.** The core loss does not depend on the load. We keep it as a total for the efficiency. $I_0$ is not given on the nameplate. It would be needed for $X_m$, but not for regulation and efficiency.

## 43. Three-Phase Transformer: Regulation and Efficiency
The page uses the values of the last slide. The voltage at the load is kept at 415 V between the lines, 239.6 V per phase.

**Rated current at 0.8 lagging:**

$$V'_1 = 239.6 + 139.1\,(0.8 - j0.6)(0.0301 + j0.0596) = 247.9 + j4.1\ \mathrm{V}$$

The magnitude is 248.0 V, so the regulation is $8.4/239.6 = 3.49$ %. On the 11 kV side the line voltage must be $1.0349 \cdot 11\,000 = 11\,384$ V.

The output is $3 \cdot 239.6 \cdot 139.1 \cdot 0.8 = 80$ kW. The losses are $145 + 1750 = 1895$ W for the three phases, and $\eta = 80/81.895 = 97.69$ %.

**The phasors** are cut on the left and enlarged, because the drops are only a few per cent of the voltage. The dashed line is a circle around the origin. It carries the length of $V'_1$ down to $V_2$, and the purple bar is the difference of the two lengths.

**Move the power factor** to leading. The triangle of the drops turns with the current, and the regulation becomes negative: the voltage rises under load. The losses do not change, because they depend on the current only.

**Move the load current.** The regulation is almost proportional to it. The efficiency has its maximum where the copper loss equals the core loss, at $\sqrt{145/1750} = 29$ % load. Use the line ratio and the factor 3 correctly, and a three-phase transformer needs nothing new compared with a single-phase one.

## 44. Extra Reading Material
These texts cover the same topic in more detail: the construction and connections of three-phase transformers, and the lecture notes of Osman Sevaioğlu on METU OpenCourseWare. Use them for more solved examples, especially on vector groups and per-phase circuits.
