## 2. Review of Magnetic Circuits
Two pages to read before this lecture: the properties of magnetic materials, and a complete transformer design from the course EE564. You need three relations from them: Ampere's law $\oint H\,dl = NI$, the flux $\Phi = BA$, and Faraday's law $v = N\,d\Phi/dt$. Every formula of magnetic design is one of these three.

## 3. Transformer Design
Five references, each with its own strength. Mohan gives a short textbook chapter. Erickson derives the design with one constant per core size, so you can choose a core from a table. The Würth cookbook is written for practice. Hurley optimises the balance between copper loss and core loss.

Read one of them completely before you start a project, and do not mix formulas from two: some use the peak value of $B$, others the peak-to-peak value $\Delta B$.

## 4. Inductor Design
The four steps depend on each other, so a design is a loop, not a straight line.

- **Click 1, magnetic:** choose a core and check that $B$ stays below saturation. The stored energy $\tfrac12 L I^2$ sits almost completely in the air gap.
- **Click 2, electrical:** the turns follow from $N \ge L\hat I/(B_{max}A_c)$, the copper area from the window.
- **Click 3, parameters:** calculate inductance, leakage and resistance of what you have designed.
- **Click 4, thermal:** add copper loss and core loss and check the temperature. If it is too hot, take a larger core and start again.

## 5. Typical Core
The most common construction uses two E-shaped halves. The winding is wound on a plastic bobbin first, on a machine. Then the two halves are pushed into the bobbin from both ends and held with glue, tape or a clip.

All flux passes the centre leg and returns in halves through the two outer legs. Each outer leg therefore needs only half the cross-section of the centre leg. For an inductor you grind the centre leg shorter: the gap then sits inside the winding, and its stray field disturbs the surroundings less.

## 6. Core Types
The shape decides cost, leakage and stray field.

- **U and I:** simple and cheap, large window, used for high power.
- **E:** easy to wind on a bobbin, easy to gap, cools well.
- **Toroid:** no gap in the path, the winding covers the whole core, so little stray field. It is harder to wind.
- **Pot:** the core surrounds the winding and shields it. Heat and thick leads get out with difficulty.

## 7. Core Materials
The choice follows from frequency and flux density.

- **Ferrite:** a ceramic, so its resistivity is high and eddy currents are small. It saturates early, at roughly 0.3 to 0.4 T. Standard above some 20 kHz.
- **Laminated steel:** saturates near 1.5 to 2 T, but the eddy current loss limits it to low frequency.
- **Kool Mu and powdered iron:** metal grains in an insulating binder. The gap is distributed between the grains, which suits dc inductors, and they saturate softly.
- **Metglas:** a thin amorphous metal ribbon, about 1.5 T with low loss at medium frequency.

## 8. Core Bobbin
The bobbin (karkas) holds the wire, insulates it from the core and carries the pins for the circuit board. The videos show how a machine winds a bobbin, and how a toroid is wound with a shuttle that passes through the hole.

Remember the bobbin when you calculate: its walls take space from the window, and the safety distance between primary and secondary takes more. The usable area is clearly smaller than the window area in the core data sheet.

## 9. E-Core
These halves have a **round** centre leg between two flat outer legs. For the same area a circle has the shortest circumference, so each turn needs less copper than on a square leg. Thick wire also bends better around it. The bobbin with its pins fits on the centre leg.

The link lists cores that you can buy in small numbers. In practice you start from such a list: first see what is available, then design.

## 10. Pot Core
In a pot core the ferrite surrounds the winding almost completely, and only slots remain for the leads. The stray field is small, which is useful near sensitive circuits. The hole in the centre takes a screw, or a tuning slug that adjusts the inductance.

The price is poor cooling, since the copper is enclosed, and little room for thick leads. Pot cores suit filters and small signal transformers more than high power.

## 11. Inductor Fundamentals
The links repeat what this lecture assumes. For an inductor with an air gap $g$ and a core of high permeability:

$$L = \frac{N^2}{\mathcal R} \approx \frac{\mu_0 N^2 A_c}{g}$$

The gap sets the inductance and keeps it constant, even though the permeability of the core changes with current and temperature. A transformer is the opposite case: it should store little energy, so it has no intentional gap, except in the flyback.

## 12. Winding Design
**Click 1:** the window area of the core is fixed, but only a part of it is copper. The rest is insulation, air between round wires, the bobbin and the tape.

**Clicks 2 and 3:** the fill factor is $k_{cu} = N A_{wire}/A_{window}$. Litz wire has the lowest value, because each thin strand has its own insulation. Rectangular wire or foil fills best.

Example: a window of 150 mm² with round wire holds $0.6 \cdot 150 = 90$ mm² of copper. For 30 turns each conductor gets 3 mm², which carries 12 A at 4 A/mm². With Litz wire it is only 1.5 mm² and 6 A. Do not forget that a transformer shares the window between both windings.

## 13. Core Loss
Both axes are logarithmic, so the straight lines mean power laws. Choose the flux swing on the horizontal axis, go up to your frequency, and read the loss per volume.

At $\Delta B = 0.1$ T the loss is about 0.056 W/cm³ at 100 kHz, 0.16 W/cm³ at 200 kHz and 1 W/cm³ at 500 kHz. A core with 10 cm³ would have 0.6 W, 1.6 W and 10 W. Doubling the flux at 100 kHz multiplies the loss by about 8.

This is the reason why the flux density must fall when the frequency rises. Above roughly 100 kHz the core loss limits the design, not saturation.

## 14. Core Loss
Steinmetz's equation is a fit to the curves of the previous slide, not a law of physics. $A_c l_c$ is the core volume. Typical ferrites have $\alpha$ between 1 and 2 and $\beta$ between 2 and 3. From the lines of the previous slide, $\beta \approx 3$ at 100 kHz and $2.4$ at 500 kHz.

Three warnings: the constants hold only for a limited frequency range, only for sinusoidal flux, and only at one temperature. Check also if the data sheet uses the peak value $\hat B$ or the peak-to-peak value $\Delta B$: with $\beta = 3$ the mistake is a factor of 8.

## 15. Inductor design, live
Change the specification of the inductor and watch the design. With 100 µH, 5 A dc and 1.5 A ripple on an E32 core, the minimum number of turns is

$$N = \frac{L\hat I}{B_{max}A_e} = \frac{100\,\mu\text{H}\cdot 5.75\,\text{A}}{0.3\,\text{T}\cdot 83\,\text{mm}^2} = 23.1 \rightarrow 24$$

- More turns reduce the flux swing and the core loss, but the copper loss grows. The total loss has a minimum.
- With small ripple, saturation sets $N$ and nearly all loss is in the copper. Choose the preset with high ripple: now the core loss counts and the best $N$ lies higher.
- Follow the gap length: it must grow with $N^2$ to keep the inductance.

## 16. Skin Effect
An alternating current produces an alternating field inside its own wire. This field induces eddy currents that oppose the current in the middle and support it at the surface. The current density falls as $e^{-x/\delta}$ below the surface, with

$$\delta = \sqrt{\frac{\rho}{\pi\mu_0 f}} = \frac{7.5}{\sqrt f}\ \text{cm at 100 °C}, \quad f \text{ in Hz}$$

At 50 Hz this gives 10.6 mm, at 100 kHz only 0.24 mm. A wire much thicker than $2\delta$ carries almost no current in its middle, so extra copper is wasted.

## 17. Skin Depth
The skin depth falls with the square root of the frequency: two decades in frequency give one decade in depth. Hot copper has a higher resistivity, so its skin depth is a little **larger**.

The right scale compares the depth with wire diameters. At 100 kHz, $\delta = 0.24$ mm is about the diameter of AWG 30 (0.255 mm). As a rule choose a strand diameter below $2\delta$, here AWG 24 or 25. If you need more copper area, use several insulated strands in parallel, twisted so that every strand takes every position: Litz wire.

## 18. Proximity Effect
Skin effect comes from the wire's own field, proximity effect from the field of its **neighbours**.

**Click 1:** conductor 1 carries a high-frequency current $i$, which flows on the side facing conductor 2. The flux $\Phi$ between them cannot enter conductor 2, so a current $-i$ flows on its near surface and cancels the field inside. Conductor 2 is open and its total current must be zero. A current $+i$ therefore flows on its far side.

Conductor 2 has losses although it delivers nothing. The two shaded areas in it have the same size and opposite signs.

## 19. Increased copper loss
Now several layers are in series, and the field adds up from layer to layer. Next to layer 1 the flux is $\Phi$, then $2\Phi$, then $3\Phi$. Layer 3 must carry $-2i$ on its left surface to cancel the field of its neighbours, and $+3i$ on its right surface so that the net current is still $i$.

The loss follows the squares of the surface currents:

- layer 1: $1^2 = 1$
- layer 2: $1^2 + 2^2 = 5$
- layer 3: $2^2 + 3^2 = 13$

The three layers have a loss of 19 units instead of 3, a factor of 6.3. A thicker conductor does not help, because the current stays at the surfaces. Fewer layers help.

## 20. Leakage Flux
**Click 1:** the thick line is the mutual flux. It runs in the core, links both windings and transfers the power. The thin lines are the leakage flux. They cross the window between the turns and link only some of them.

Use Ampere's law along one of the thin loops: the core part needs almost no MMF, since $\mu \gg \mu_0$. The whole enclosed current therefore drives flux through the air of the window. The loop between primary and secondary encloses the complete primary current, so the leakage field is strongest there.

## 21. Leakage Flux
Go through the window from left to right and count the enclosed ampere-turns. Each layer has four turns with current $i$, so the MMF rises by $4i$ inside a layer and stays constant between layers. The two primary layers give $8i$. The secondary current flows the other way and brings it back to zero.

The field in the window is $H = \mathcal F/l_w$, with $l_w$ the height of the window. The leakage inductance follows from the energy in it:

$$\tfrac12 L_{leak} I^2 = \int \tfrac12 \mu_0 H^2 \, dV$$

The energy depends on the **square** of the MMF, so a lower peak is worth much.

## 22. Interleaving Windings
**Click 1:** put a secondary layer next to each primary layer. The ampere-turns cancel after every pair, so the MMF never exceeds $i$, instead of $3i$ for three separate layers. Each surface current is only $i$, and no layer has to carry circulating currents.

For the three layers of the earlier slide the loss falls from 19 units to 3. The leakage energy falls as well. The price is more insulation between primary and secondary, more work in production, and a larger capacitance between the windings.

## 23. Interleaving Windings
The complete primary lies on one side and the complete secondary on the other. The MMF rises over three primary layers to $N_{pri}I_{pri}$ and falls again over the secondary. This is the simplest transformer to wind and to insulate, and the worst one for proximity loss and leakage.

The label $N_{pri}I_{pri} = N_{sec}I_{sec}$ neglects the magnetising current. In a flyback converter this equality does not hold at any instant, since only one winding conducts at a time.

## 24. Interleaving Windings
Split the primary into two halves and put the secondary between them. The MMF rises to $N_{pri}I_{pri}/2$, passes zero in the middle of the secondary and goes to $-N_{pri}I_{pri}/2$.

With half the peak in the same window the leakage energy is one quarter, so the leakage inductance also falls to about one quarter. The secondary now behaves as two halves with their layers counted from the middle. This sandwich costs little and is the usual choice in flyback and forward transformers.

## 25. Interleaving Windings
With the sections P/4, S/2, P/2, S/2, P/4 the peak falls to one quarter of $N_{pri}I_{pri}$. The leakage energy is then $1/16$ of the worst case, in theory. In practice the insulation layers take space, and flux also passes through them, so the gain is smaller.

"Best" refers only to leakage and proximity loss. Four boundaries between primary and secondary need insulation, and their capacitance carries common-mode noise. Many designs stop at the sandwich.

## 26. Winding loss and interleaving, live
Compare the three arrangements with one click. At 100 kHz with four layers of 0.5 mm foil the relative thickness is $\varphi = h/\delta = 2.1$, and the ac resistance is about 20 times the dc resistance without interleaving.

- Choose the sandwich and then full interleaving, and follow the MMF and the loss of each layer.
- Make the foil thinner. The ac resistance **falls**, although the dc resistance rises. Thick copper is not always better.
- Lower the frequency until $\varphi$ is well below 1: all arrangements become equal, and proximity effect disappears.

## 27. How to use an RLC Meter?
You will measure every magnetic component that you wind, because the calculated values are estimates. An LCR meter applies a small sinusoidal voltage, measures current and phase, and converts the impedance to $L$ and $R$ in a model that **you** choose.

Set the frequency close to the switching frequency. An LCR meter does not show saturation, since its test current is tiny. For that you need a voltage pulse and an oscilloscope.

## 28. How to use an RLC Meter?
The meter measures one complex number $Z = R + jX$ and cannot see the circuit inside the part. It reports two values for one of two models.

- **Series model:** a reactance in series with $R_s$, as for the copper resistance of a coil.
- **Parallel model:** a reactance in parallel with $R_p$, as for the core loss of a coil or the leakage of a capacitor.

Both describe the same impedance at one frequency. With the quality factor $Q = X_s/R_s$ the values are linked by $L_p = L_s(1 + 1/Q^2)$. For a high $Q$ they are equal, for a poor coil they differ clearly.

## 29. Equivalent Circuit Models
A real coil has both resistances: $R_s$ for the copper and $R_p$ for the core loss. The table shows which one matters, by the reactance $X_L = 2\pi f L$.

- $X_L$ small (blue, up to about 100 Ω): the small $R_s$ in series is noticeable and $R_p$ is not. Choose $L_s$.
- $X_L$ large (pink, above about 10 kΩ): the current through $R_p$ is noticeable and $R_s$ is not. Choose $L_p$.
- Between them, try both. If the results agree, the choice does not matter.

Example: 1 mH at 100 kHz has 630 Ω, so it depends on the case. The coils of our converters usually need $L_s$.

## 30. How to use an RLC Meter?
Leave the other winding **open** and measure from the primary: you get the primary self-inductance, that is magnetising plus primary leakage inductance. Repeat it from the secondary. The ratio of the two values is about the square of the turns ratio.

The four terminals belong to a Kelvin connection. Hc and Lc carry the current, Hp and Lp sense the voltage directly at the part, so the resistance of the leads does not count.

$C$ is the winding capacitance. Near the resonance of $L$ and $C$ the reading is meaningless, and above it the coil looks like a capacitor. Measure well below.

## 31. How to use an RLC Meter?
**Short** the secondary and measure from the primary. The short circuit forces the mutual flux almost to zero, since any flux through the secondary would induce a large current against it. What remains is the leakage flux of both windings:

$$L_{sc} = L_{\sigma 1} + a^2 L_{\sigma 2} \parallel L_m \approx L_{\sigma 1} + a^2 L_{\sigma 2}, \qquad a = N_1/N_2$$

In the right figure both currents enter at the top. Their main fluxes oppose each other in the core, and the leakage fluxes $\Phi_{\sigma1}$ and $\Phi_{\sigma2}$ close through the window. Make the short circuit with thick, short wire: with many turns on the primary its resistance and inductance are multiplied by $a^2$.

## 32. Mutual Inductance Measurement: L_m = (L_a - L_o)/4
Connect both windings in series and measure twice, the second time with one winding reversed.

$$L_a = L_1 + L_2 + 2M, \qquad L_o = L_1 + L_2 - 2M$$

Subtract the two: $L_a - L_o = 4M$, so $M = (L_a - L_o)/4$. In measurement 2 the current enters both dots and the fields add. In measurement 1 it leaves one dot, and they oppose.

You need no knowledge of the winding direction: the larger reading is always $L_a$. The dots therefore follow from the measurement. With $M$ you also know the coupling factor $k = M/\sqrt{L_1L_2}$.

## 33. Mutual Inductance Measurement: L_m = (L_a - L_o)/4
The same method with the terminals of the meter. On the left the current passes both coils from the dot to the other end, the fluxes add, and the reading is $L_a$. On the right the second coil is reversed and the reading is $L_o$.

Example: 520 µH and 40 µH give $M = 480/4 = 120$ µH. With two equal coils, $L_1 + L_2 = (520 + 40)/2 = 280$ µH, each has 140 µH and $k = 120/140 = 0.86$.

When the coupling is close to 1, $L_o$ is small and the lead inductance disturbs it. For the leakage of a good transformer the short-circuit test is the better method.

## 34. How to use an RLC Meter?
Apply a sinusoidal voltage to one winding, leave the other open and measure both voltages. Their ratio is the turns ratio, as long as the coupling is close to 1:

$$\frac{v_2}{v_1} = k\sqrt{\frac{L_2}{L_1}} \approx \frac{N_2}{N_1}$$

Feed the winding with **more** turns: the output voltage is then small and safe, and the magnetising current is low. Choose the frequency so that the magnetising reactance is large compared with the resistance of the winding.

## 35. Application Notes
Coilcraft sells inductors, so the notes are written for people who select a part and not for those who wind one. Look for the difference between the two current ratings in a data sheet: $I_{sat}$ is the current where the inductance has dropped by a given percentage, $I_{rms}$ the current that causes a given temperature rise. The peak current must stay below the first and the rms current below the second.

## 36. Application Notes
Use these notes when you design the transformer of your project. The OnSemi, TI and Fuji notes on the flyback go step by step from the input voltage range to the number of turns and the gap.

A flyback transformer is a coupled inductor: it stores the energy of each cycle in its gap. Design it with the inductor equations from this lecture, and check the peak flux density at the lowest input voltage and full load.
