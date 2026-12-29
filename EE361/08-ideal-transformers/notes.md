## 2. Ideal Transformer
Two coils share one core. The source drives $i_1$ through the primary with $N_1$ turns, the load takes $i_2$ from the secondary with $N_2$ turns. The dashed line is the common flux $\phi$.

Check the directions with the right-hand rule. $i_1$ enters the dotted terminal and drives flux up the left limb, so clockwise around the core. $i_2$ leaves the dotted terminal, and its MMF $F_2$ pushes up in the right limb, against the flux. This is Lenz's law: the secondary current opposes the cause that produces it.

No wire connects the two sides. The energy crosses through the magnetic field.

## 3. Ideal Transformer
Both windings surround the same flux, so each turn, on either side, has the same voltage $d\Phi/dt$. A winding with more turns collects more of it.

**Click 1.** Divide the two equations. The flux cancels, and only the turns remain:

$$\frac{V_1}{V_2} = \frac{N_1}{N_2}$$

$V = e$ holds because the ideal winding has no resistance. Note what is not in the result: the load, the frequency and the size of the core. The condition is that the flux changes. With direct current $d\Phi/dt = 0$, and there is no transformer.

## 4. Higher the number of turns
**Click 1.** The winding with more turns has the higher voltage. Volts per turn is the same number on both sides, and designers use it as the starting point.

Example: 230 V on 460 turns is 0.5 V per turn. For 12 V you need 24 turns. The same transformer turned around, with 12 V on the 24 turns, gives 230 V on the other side.

**The figure** is this example. All turns lie on one line through the origin, whichever winding they belong to. The slope is $d\Phi/dt$, here as an rms value of 0.5 V per turn. To get another voltage you only choose another number of turns.

## 5. What about current?
**Click 1.** An ideal transformer has no loss, and it stores no energy, because its core needs no MMF. At every moment the power that goes in comes out.

**Clicks 2 and 3.** From $V_1I_1 = V_2I_2$ the current ratio is the inverse of the voltage ratio. The high-voltage side carries the small current.

Example: 230 V to 23 V with a load of 10 A. The primary takes 1 A, and both sides have 230 VA. This is why power is transmitted at high voltage: the same power needs less current, and the line loss falls with the square of the current.

**The figure** draws the example to scale: voltage up, current to the right. The area is the apparent power, and it is the same on both sides. The transformer changes the shape of the rectangle, never its area.

## 6. Current is Inversely Proportional to Turns Ratio
**Click 1.** $N_1/N_2 = I_2/I_1$, or simpler to remember: $N_1I_1 = N_2I_2$.

**Click 2.** The magnetic circuit gives the same result without the power. Around the core,

$$N_1i_1 - N_2i_2 = \Phi\mathcal{R}$$

In the ideal core $\mu$ is infinite, so $\mathcal{R} = 0$ and the two MMFs must balance. When the load takes more current, its MMF tries to reduce the flux. The source voltage requires the same flux, so exactly as much additional primary current flows. In a real transformer a small difference remains, the magnetizing current.

**The figure** is the magnetic circuit of the core: two MMF sources that push against each other, and the reluctance between them. If $\mathcal{R}$ goes to zero, the flux stays finite only if the two sources are equal. This is the same argument as for two equal voltage sources connected by a wire.

## 7. Ideal transformer, live
A 230 V, 50 Hz source feeds $N_1 = 200$ turns. With $N_2 = 100$ and 10 Ω the secondary has 115 V and 11.5 A, and the primary 5.75 A.

- Watch the red arrows in the window: the two MMFs are equal at every moment and push against each other around the core.
- Disconnect the load. Both currents vanish, but the flux keeps its peak of 5.18 mWb. The voltage sets it, not the current.
- Change $N_2$. The flux still does not change. Voltage and current of the secondary do.
- The source sees $a^2R = 4\cdot10 = 40$ Ω. This is the subject of a later slide.

## 8. Transformer Ratio
The turns ratio is $a = N_1/N_2$, primary over secondary. If $a > 1$ the transformer steps the voltage down, if $a < 1$ it steps it up.

The symbol shows the reference directions we will use: $i_1$ enters at the dot, $i_2$ leaves at the dot, and both voltages have their plus at the dot. With this choice all ratios are positive: $v_1 = a\,v_2$ and $i_1 = i_2/a$. If a drawing uses another direction for $i_2$, the sign of the current equation changes.

## 9. Transformer Schematic
The two bars between the coils stand for the iron core. The text $a:1$ is the usual way to write the ratio.

The dots are not decoration. They mark the terminals that are positive at the same moment. A current into one dot and a current into the other dot make flux in the same direction.

**Upper circuit:** both dots are at the top. $v_S$ has the same phase as $v_P$ and is smaller by the ratio, here $a = 2$. $I_P$ enters at one dot, and $I_S$ leaves at the other.

**Lower circuit:** only the dot of the secondary has moved to the bottom. The plus sign of $V_S$ is still at the top, so the voltage is now reversed, a phase shift of 180°. The real current leaves the winding at the dot, at the bottom.

This matters when you connect windings in series or in parallel, in three-phase connections, and in switched converters, where the dot decides when the diode conducts. With the dots wrong, two windings in parallel are a short circuit.

## 10. Transformer with Load
The same circuit with a source and a load, here with arrows for the voltages. The arrow points from the minus to the plus side. $E_P$ and $E_S$ are the induced voltages. In the ideal transformer they equal $V_P$ and $V_S$.

All in one line:

$$\frac{V_P}{V_S} = \frac{I_S}{I_P} = \frac{N_P}{N_S}$$

Remember the order of the indices: primary over secondary for voltage and turns, secondary over primary for current.

## 11. Transformations between primary and secondary
We want to calculate without the transformer in the middle. So we ask: what does the secondary look like from the primary terminals? The prime marks a value that has been moved to the other side.

- Voltage: $V_2' = aV_2$.
- **Click 1.** Current: $I_2' = I_2/a$. The power $V_2'I_2'$ is unchanged, as it must be.
- **Click 2.** Impedance: $Z_2' = V_2'/I_2' = a^2 Z_2$.

Example: $a = 10$ and a load of 2 Ω. The source sees $100\cdot2 = 200$ Ω. The square is the part that is most often forgotten.

**The figure** shows the two circuits. From the primary terminals no measurement can tell them apart. This is what "referred to the primary" means.

## 12. Transformations between primary and secondary
In the other direction, from primary to secondary, all rules are inverted: divide the voltage by $a$, multiply the current by $a$, divide the impedance by $a^2$.

A quick check avoids mistakes: on the side with the higher voltage every impedance looks larger. Example with $a = 10$: a primary resistance of 5 Ω appears as 0.05 Ω on the low-voltage side.

You may choose either side for a calculation. Choose one, move everything there, and only then add impedances. Never add a primary and a secondary impedance without moving one of them.

**The figure** is a source with a series impedance on the primary. From the secondary terminals it looks like a source $V_1/a$ with the series impedance $Z_1/a^2$: the Thevenin equivalent of source, impedance and transformer.

## 13. Transformations: Why the Square, and an Example
**Click 1.** Referring multiplies the voltage by $a$ and divides the current by $a$. The impedance is their ratio, so $a$ appears twice.

**The example.** A 230 V source feeds a 2 Ω heater over a line of 4 Ω and a 10:1 transformer. In the upper circuit two loops are coupled. In the lower one there is only one loop.

**Click 2.** The heater seen from the primary is $10^2\cdot2 = 200$ Ω.

**Click 3.** One division gives the primary current, $230/204 = 1.127$ A.

**Click 4.** Return to the real values: $I_2 = aI_1 = 11.27$ A and $V_2 = 22.5$ V, not the 23 V of the ideal ratio, because the line takes 4.5 V.

**Click 5.** The power in the referred resistor equals the real one. This must always be so, since the ideal transformer has no loss. It is the best check of a referred circuit.

Forget the square, and the heater would look like 20 Ω, and the current would be 9.6 A instead of 1.13 A.

## 14. Properties of an Ideal Transformer
Each assumption removes one element of the real circuit that follows in the next lecture:

- No winding resistance: no copper loss, no $R_1$ and $R_2$.
- Infinite permeability: no magnetizing current, no $X_m$.
- No leakage: all flux links both coils, no $X_1$ and $X_2$, coupling factor $k = 1$.
- No core loss: no $R_c$.
- No capacitance between the windings: true enough at 50 Hz, but not for steep voltage pulses or at high frequency.

The first four are good approximations for large transformers.

**The figure.** The black part is the ideal transformer. Each purple element belongs to one line of the list. The next lecture puts them back one by one. The capacitance is drawn between the windings; there is also some within each winding and to ground.

## 15. Unfortunately ideal transformers do not exist
The rainbow cat is the ideal transformer: nice to look at, and nobody has met one. Still, the model is good. Large power transformers have efficiencies above 99 %, and the ideal equations predict their voltages and currents at full load within a few percent. We will keep the ideal transformer and add its imperfections around it.

## 16. Real Transformers
**Click 1.** Small transformers for mains frequency. You can recognize the parts: a stack of laminated iron, copper windings under insulating tape, and flexible leads for the taps. The largest one here handles perhaps some tens of watts.

At 50 Hz even low power needs a lot of iron. From $V = 4.44fN\Phi_{max}$, a higher frequency needs less flux and a smaller core. This is why modern chargers first make a high frequency and then use a tiny transformer.

## 17. Real Transformers
The transformer in a phone charger weighs a few grams and handles some watts. The units in the grid are millions of times larger, but the equations are the same. What changes with size is the engineering around them: insulation for hundreds of kilovolts, cooling with oil, and the forces between the windings during a short circuit.

## 18. Real Transformers
A large power transformer in a factory hall. The person in front shows the size. On top are the bushings, the long insulators that lead the high-voltage conductors out of the grounded tank. The cylinder above the tank is the oil conservator, which gives the oil room to expand when it warms up. At the sides are the radiators for cooling.

What does 320 MVA mean? At 400 kV it is a line current of $320\cdot10^6/(\sqrt3\cdot400\cdot10^3) = 462$ A. With 0.5 % losses at full load, 1.6 MW of heat must still be removed.

## 19. Real Transformers: What Sets the Size?
Two areas set the size of a transformer: iron for the flux and a window for the copper.

The first line is the formula of the lecture on AC excitation, with $\Phi_{max} = B A_c$.

**Click 1.** Both windings have the same ampere-turns, $N_1I_1 = N_2I_2$, so together they need $2N_1I_1$. $J$ is the current density in the copper. $k_w$ is the part of the window that is really copper; insulation and gaps between round wires take the rest.

**Click 2.** Multiply $V_1$ and $I_1$. The turns cancel. The product of the two areas follows from the power, the frequency and the material limits $B$ and $J$.

**Click 3.** For 1 kVA with $J = 3$ A/mm² and $k_w = 0.3$. The two drawings have the same scale and the usual proportions of E-I cores, with a square centre leg: 17 cm and 5 cm wide. The volume of the core is about 40 times smaller.

The frequency is 2000 times higher, but the size shrinks much less. At 100 kHz the core loss allows only about 0.1 T, and all lengths grow only with the fourth root of $A_cA_w$. The small transformer also has less surface to give off its heat.

A phone charger rectifies the mains first and then makes 100 kHz for this reason.

## 20. Different Applications
Wireless charging of a car is a transformer whose primary lies on the ground (ground assembly) and whose secondary is under the car (vehicle assembly). Between them there is only air, usually 10 to 25 cm.

Without a common iron core the coupling is weak, with $k$ far below 1, and the magnetizing current is large. Two measures help: a high frequency, 85 kHz in the SAE J2954 standard, because the induced voltage grows with $\omega$; and capacitors in resonance with the leakage inductance, which cancel its reactance.

## 21. Different Applications
The photo shows a charging pad on the ground under an electric car. The driver parks over the pad, and charging starts without a plug.

Position matters. If the coils are not aligned, less flux of the ground coil passes through the car coil, $M$ falls, and with it the power that can be transferred at good efficiency. The car therefore guides the driver to the right position, or the system must be designed with a tolerance of some centimetres.

## 22. Different Applications
The next step is charging while driving. Coils under the road are switched on one after the other when a car passes over them. The car then needs a smaller battery.

The physics is the same as in the parking space. The difficulties are practical: many coils and converters per kilometre, short contact time, changing alignment, and the cost of the road.

## 23. Wireless Phone Chargers
In the opened phone you see the flat receiving coil on the back. The charger has a similar coil. When the phone lies on the pad, the two are a few millimetres apart and form a transformer with moderate coupling.

A thin ferrite sheet behind each coil guides the flux and keeps it out of the battery and the metal parts, where it would only cause eddy currents. The systems work at 100 kHz and above, and the power is some watts to some tens of watts.

## 24. Transformers, same logic behind
**Click 1.** This is the picture from the lecture on mutual inductance. The transformer adds nothing new to it. It is a pair of coils with $k$ as close to 1 as possible.

From the coupled-coil equations with $k = 1$ and no resistance,

$$\frac{V_2}{V_1} = \frac{M}{L_1} = \frac{N_1N_2/\mathcal{R}}{N_1^2/\mathcal{R}} = \frac{N_2}{N_1}$$

and the turns ratio comes out by itself.

## 25. Coupled coils, live
Now the coupling is 0.98, close to that of a transformer. Nearly all flux lines run through both coils. Lower $k$ and watch the leakage lines around each coil grow.

With separate coils the page shows the energy of each part. Reverse one of the currents: the fluxes nearly cancel, and the energy falls to almost zero. This is the state of a loaded transformer, where the two MMFs balance and only a small magnetizing flux remains.

## 26. Transformers
Why the highly permeable core? For three reasons. It guides the flux through both coils, so that $k$ is close to 1. It lowers the reluctance, so that a small magnetizing current is enough to make the flux. And it lets you use a flux density of 1.5 T and more with few ampere-turns, which keeps the machine small.

The price are the core losses and saturation. At very high frequencies, where the losses in iron and even in ferrite become too large, transformers without a core are used.

**Click 1** answers the question with numbers. A coil of 300 turns at 230 V and 50 Hz needs a peak flux of 3.45 mWb, whatever is inside. On the core of our lectures ($l = 0.5$ m, 25 cm², $\mu_r = 4000$) the magnetizing current is 0.32 A. With air in the same path it would be 4000 times larger, about 1300 A. The iron saves this current. (The calculation assumes the same path for the flux in air. In reality the flux would spread out, and the current would be somewhat smaller, but still far too large.)

## 27. keysan.me/ee361
The page of the course, with the lecture notes, exercises and old exams. The next lecture leaves the ideal transformer and adds losses, leakage and the magnetizing current.
