## 2. Review: What is an Inductor?
An inductor is a coil that stores energy in a magnetic field. All the parts in the photo do this. They differ in their core: iron, ferrite or powder, with or without an air gap. At the end of this lecture you will know why there are so many materials and shapes.

The two links repeat self inductance and mutual inductance.

## 3. Inductance
A short repetition: $L$ is the flux linkage per ampere, and for a linear core $L = N^2/\mathcal{R}$. The slide writes the reluctance as $R$. Do not read it as a resistance.

**The figure:** the current $I$ drives the flux $\Phi$ through the core. The flux passes through all $N$ turns, so the flux linkage is $\lambda = N\Phi$. The slope of $\lambda$ over $I$ is the inductance. The numbers belong to a core that this lecture uses several times: 200 turns, 25 cm², 0.5 m of iron with $\mu_r=4000$ and a gap of 1 mm. The reluctance is 358 000 A/Wb, so $L = 200^2/358\,000 = 0.11$ H.

Today the same formula is seen from the side of energy. A small $\mathcal{R}$ gives a large $L$. Whether it also gives a large stored energy is another question, and the answer will surprise you.

## 4. Magnetic Energy
**Click 1.** Two opposite poles attract and pull your hands together. The magnets do work on you, so energy must come from somewhere. It comes from the magnetic field. When the gap closes, the volume of air filled with field becomes smaller, and with it the stored energy.

To separate the magnets you do work and put the energy back. This connection of energy and force is the basis of all electric machines: the force acts in the direction in which energy can be converted into mechanical work.

## 5. Magnetic Energy
**Click 1.** From the circuit side: the power into an inductor is $p = vi = L\,i\,di/dt$. Integrate from zero to $i$:

$$W = \int_0^i L\,i\,di = \frac12Li^2$$

In the integral we took $L$ out as a constant. If the core saturates, $L$ depends on $i$, and the result is wrong. If a part moves, $L$ depends on the position.

**Click 2.** So we need an expression that does not use $L$ at all. The derivation starts from the flux.

**The figure** is an example: 10 mH at 50 V. The current rises evenly and reaches 5 A after 1 ms. The power $v\,i$ is a triangle with the height 250 W, and its area is $\frac12\cdot250\ \text{W}\cdot1\ \text{ms} = 125$ mJ, equal to $\frac12Li^2$. After 1 ms the voltage is zero and the current goes on. No power flows, but the energy stays.

## 6. Magnetic Energy
The electric energy that enters in the time $dt$ is $dw = vi\,dt$. With $v = N\,d\Phi/dt$ the time cancels:

$$dw = Ni\,d\Phi = \mathcal{F}\,d\Phi$$

**Click 1.** The integral is the area between the $\mathcal{F}$-$\Phi$ curve and the flux axis. It holds for every curve, also with saturation.

**Click 2.** For a core with length $l$ and area $A$, $\mathcal{F} = Hl$ and $d\Phi = A\,dB$. Divide by the volume $Al$ and you get the energy density $\int H\,dB$ in J/m³. Multiply it by the volume to get the energy in joules. Note that $H$ is integrated over $B$, not the other way round.

**The figure** shows the area. One thin strip has the width $\mathcal{F}$ and the height $d\Phi$. All strips together fill the space between the curve and the flux axis. The space below the curve is not stored energy. It will get its own name, co-energy, in the lecture on energy conversion.

## 7. Total Energy Stored (Linear Systems)
In a linear material $H = B/\mu$ and the area is a triangle:

$$w = \frac{B^2}{2\mu}, \qquad W = \frac12\mathcal{R}\Phi^2 = \frac12\frac{\mathcal{F}^2}{\mathcal{R}} = \frac12Li^2$$

All forms are equal. Check with $L = N^2/\mathcal{R}$ and $\mathcal{F} = Ni$. ($R$ on the slide is the reluctance.)

Look at $\mu$ in the denominator. At 1 T, one cubic metre of air stores 398 kJ, and one cubic metre of iron with $\mu_r = 4000$ only about 100 J. At the same $B$ the energy sits where the permeability is low, that is in the air gap.

**The figure** shows both triangles at 1 T. They look alike, but the $H$ axis of the air is in kA/m and that of the iron in A/m. The area is 4000 times larger.

## 8. Total Energy Stored: With Saturation
This is the answer to "what if $L$ is variable".

With $\lambda = N\Phi$ and $\mathcal{F} = Ni$ the integral of the last slides becomes $\int i\,d\lambda$. It uses only quantities that can be measured at the terminals, and it is correct for every curve without hysteresis.

**Click 1.** If the curve is a straight line, the area is a triangle.

**Click 2.** The core of our lectures ($l = 0.5$ m, 25 cm², no gap) with the saturating iron. At 2.5 A the line from the origin gives $L = \lambda/i = 0.28$ H, and $\frac12Li^2 = 0.87$ J is the triangle above the dashed line. The real curve bends far to the left of it, and the area is only 0.42 J. The formula is wrong by a factor of two. With the unsaturated inductance of 1.0 H it would even be 3.1 J.

The reason: most of the flux was made while the current was still small, so it cost little energy.

## 9. Hysteresis Loss
Now use the area rule on real iron. On the way up from $P_1$ to $P_2$, the red area goes into the core. On the way back from $P_2$ to $P_3$ you get only the green area. The difference is lost as heat.

After a full cycle the energy lost per volume is the area of the loop, $\oint H\,dB$, and the power is this area times $f$ times the volume.

The data sheet in the link gives the loss directly in W/kg for a certain peak value and frequency, for example at 1.5 T and 50 Hz. It contains both hysteresis and eddy losses.

## 10. Hysteresis loss, live
Watch the violet curve, the integral $\int H\,dB$. In each half cycle it climbs while the field builds up and falls a little when the field collapses. The part that falls is the stored energy that comes back. The part that remains is heat.

At $H_{max} = 220$ A/m the core loses 225 J/m³ per cycle. Compare the red and green areas at 60 A/m and at 400 A/m. Beyond the knee the loop area hardly grows any more, because $B$ can no longer increase.

## 11. Example
The core we know: $l = 0.5$ m, $A = 25$ cm², $\mu_r = 4000$, 5 turns with 10 A, and a gap of 3 mm. The flux density is $B = 0.0201$ T in the core and in the gap.

**Click 1.** The energies are

$$W_{gap} = \frac{B^2}{2\mu_0}Ag = 1.21\ \text{mJ}, \qquad W_{core} = \frac{B^2}{2\mu_0\mu_r}Al = 0.05\ \text{mJ}$$

The two columns of the figure compare volume and energy. The gap has less than 1 % of the volume and holds 96 % of the energy. The reason is $\mu_r$: at the same $B$, one litre of air stores 4000 times more than one litre of this iron.

**Click 2.** Check: $L = 25/995\,000 = 25.1$ µH and $\frac12Li^2 = 1.26$ mJ, the sum of both.

## 12. Magnetic Materials
The rest of the lecture compares core materials. The figure shows typical magnetization curves. The axis of $H$ is logarithmic.

- **How much flux density can it carry before it saturates?** Read the height at the right: silicon steel 2 T, ferrite only 0.4 T.
- **How large is its permeability?** Read how far to the left the curve rises: nanocrystalline material needs the smallest field. The powder core needs far more field than the others, because it has many small gaps inside.
- How much does it lose at my frequency? The figure cannot show this. It is the reason why ferrite is used in spite of its low saturation.
- What does it cost, and in what shapes can I buy it?

No material wins all four. The choice depends first of all on the frequency.

## 13. Electrical Steel Laminations
The core is a stack of thin sheets, stamped as E and I. The winding goes over the centre leg, then the I closes the magnetic path. In transformers the sheets are often stacked in alternating directions, so that the joints overlap and the gap stays small.

**Click 1.** Steel has the highest useful flux density, 1.5 to 2 T, but it conducts, so eddy losses grow with $f^2$. This limits it to low frequencies, 50 Hz in the grid and 400 Hz in aircraft.

**Click 2.** Stamping is fast, and the E-I shape wastes almost no material: the two windows of a pair of E sheets give the I sheets.

## 14. (Soft) Ferrite Cores
**Click 1.** Ferrite is a ceramic, not a metal. Iron oxide powder is mixed with oxides of manganese and zinc (or nickel and zinc), pressed into a form and sintered in a furnace. So almost any shape is possible: toroids, E and U cores, rods, beads, pot cores and flat plates.

"Soft" does not mean that you can bend it. It means that it is easily magnetized and demagnetized. Hard ferrite, the black material of cheap magnets, is a relative with a wide loop.

## 15. (Soft) Ferrite Cores
**Click 1.** It saturates at 0.4 to 0.5 T, a quarter of steel, and less when it is hot. At the same frequency a ferrite core must be larger.

**Click 2.** It breaks like a cup when it falls.

**Click 3.** The permeability is similar to that of steel, 1500 to 3000.

Why use it, then? Its electrical resistivity is millions of times higher than that of steel, so there are practically no eddy currents and no need for laminations. At 100 kHz it is the standard material. And since $V \propto fB$, a hundred times higher frequency more than makes up for the low $B$.

## 16. (Soft) Ferrite Cores
**Click 1.** The thick piece on a USB cable is a ferrite bead around all the wires. The signal and its return current have zero sum, so the bead does not see them. High-frequency noise that runs in the same direction on all wires does make flux. For this common-mode current the bead is an impedance, and it turns the noise into heat.

**Click 2.** A core of two halves in a plastic case can be clipped onto a finished cable. Here losses at high frequency are welcome.

## 17. Quick Question
**Click 1.** For the same flux density, it is easier with low permeability.

**Click 2.** $w = B^2/2\mu$: the smaller $\mu$, the more energy per volume. The limit of the core is $B_{sat}$, not the current. At 0.3 T, air stores 36 kJ/m³ and ferrite with $\mu_r = 2000$ only 18 J/m³.

So an inductor for energy storage gets an air gap, and the core serves only to lead the flux to it. A transformer should not store energy, and gets no gap. Keep the two cases apart: an inductor stores, a transformer passes on. The flyback "transformer" is really an inductor with two windings, and has a gap.

**The figure** is the core of our lectures with 200 turns, up to 1.4 T. Without a gap the limit is reached at 0.70 A, with 1 mm at 6.3 A. The flux linkage at the limit is the same, so the area grows with the current: 0.24 J and 2.19 J. The inductance falls from 1.0 to 0.11 H in the same step. A smaller inductance that can carry nine times the current stores nine times the energy.

## 18. Quick Question: How Long Must the Gap Be?
The energy density is $B^2/2\mu_0$ in the gap and $B^2/2\mu_0\mu_r$ in the core. Multiply each by its volume, $gA$ and $lA$. Fringing is neglected.

**Click 1.** Solve for the gap. The energy the inductor must store, the area and the allowed flux density decide. The number of turns does not appear.

**Click 2.** A typical inductor of a converter: 5 A with ripple, 5.75 A at the peak, on a ferrite core with $l = 74$ mm and $\mu_r = 2000$. The whole core counts like 0.04 mm of air. The gap holds 94 % of the energy.

**Click 3.** The turns follow from $N B A = L\hat I$, the flux linkage at the peak: $100\cdot10^{-6}\cdot5.75/(0.29\cdot83\cdot10^{-6}) = 23.9$.

**The figure** shows 24 turns on this core. Without a gap the ferrite saturates at 0.5 A. With 0.25 mm it saturates at 3.7 A, still too early. With 0.56 mm the peak current gives 0.29 T, and there is a reserve up to 7.8 A. The curves are simplified: the ferrite is linear up to 0.39 T and then fully saturated. A live page later in this lecture designs the same inductor.

## 19. E-core without gap
**Click 1.** Two E halves of ferrite put together with polished faces. All three legs touch. The reluctance is small, and so is the magnetizing current. This is a core for a transformer.

The centre leg has twice the area of an outer leg, because its flux divides between the two sides. The winding fits in the two windows around the centre leg.

## 20. E-core with gap
**Click 1.** The same pair, but the centre legs are ground shorter. The outer legs touch, the centre has a gap of some tenths of a millimetre up to a few millimetres.

Why only in the centre? The winding covers the gap there, so less stray field reaches the outside. A sheet of paper between the halves would put a gap into all three legs. That is good for a test, but it makes noise in the neighbourhood.

With the gap the inductance is $L \approx N^2\mu_0A/g$, smaller than before, and the current at which the core saturates rises in the same proportion.

## 21. Gapped Toroids
A ring with one cut. For the flux the cut is a series reluctance as in every other core.

One gap in a toroid has two disadvantages. The outstanding feature of a toroid, no field outside, is lost near the cut. And the flux that bulges out of the gap passes through the turns above it and heats them with eddy currents. Windings are kept at a distance from the gap, or the gap is distributed.

Gapped toroids are common in current sensors: a Hall element in the slot measures $B$, which is proportional to the current through the ring.

## 22. Inductor with an air gap, live
The core of this lecture: 200 turns, 25 cm², 0.5 m of iron with $\mu_r=4000$ that saturates at 1.4 T. The shaded area between the curve and the $\lambda$ axis is the stored energy, $W=\int i\,d\lambda$. The bar on the right divides it: grey in the iron, orange in the gap.

**Start with the gap at zero.** The curve is steep, and already 0.7 A saturate the core. The area is small: 0.25 J at most. More current gives almost no more flux.

**Now open the gap to 1 mm.** The curve becomes flatter, because the gap needs most of the ampere-turns. The core stands 6.3 A, and the area grows to 2.2 J. The flux at the limit is the same in both cases. Almost 90 % of the energy is in the gap, which has 0.2 % of the volume.

**With 2 mm** the limit is about 4.1 J, but the inductance falls again by almost one half. So the gap is a choice: long enough that the peak current does not saturate the core, but not longer.

The red dashed line is the largest energy for this gap before the iron saturates. Fringing is neglected.

The link opens a design page for a real ferrite core: choose the number of turns and see the flux density and the gap that belongs to it.

## 23. A Better Solution?
**Click 1.** Do not make one large gap, but millions of tiny ones. The core is pressed from fine particles of an iron alloy. Each particle has an insulating coating. On its way around the ring the flux must cross one thin layer of insulation after the other, and together they act like an air gap.

There is no single place where the flux bulges out, so no extra heating of the winding. The insulation also cuts the paths of the eddy currents: each particle is a lamination in three dimensions.

## 24. Distributed Gap Cores
**Click 1.** The effective permeability is 20 to 200, set by the amount of insulation between the particles. The magnetic field needs no further gap.

**Clicks 2 and 3.** The types differ in the alloy:

- **Kool Mµ** (a trade name; the alloy is known as Sendust): iron, silicon and aluminium. A good compromise of loss and price.
- **MPP:** molybdenum permalloy, with much nickel. Lowest loss, highest price.
- **Iron powder:** the cheapest, with the highest loss.

These cores saturate gradually. The inductance falls smoothly with the current, while a gapped ferrite falls suddenly.

**The figure** compares two cores with the same effective permeability of 60. The powder curve is the fit published by the manufacturer for toroids of Kool Mu 60. The ferrite curve is calculated for a material with $\mu_r = 2000$ that saturates at 0.42 T and has a gap that brings the effective permeability to 60.

The ferrite keeps its inductance and then loses it within a few percent of additional current. The powder core has lost a quarter at 4 kA/m, but it still has half at 7.5 kA/m. An overload is therefore less dangerous with powder. The design must use the inductance at the working current, not the value printed on the core.

## 25. KOOL Mu Powder Core
The material is available as E cores, U cores, blocks and toroids. Large inductors, for example for solar inverters, can be built from blocks. No gap has to be ground into any of these shapes, since it is already in the material.

## 26. KOOL Mu Powder Core
Both axes are logarithmic, so the straight lines mean power laws $P \propto B^\beta$. In both diagrams the slope is about 2.

Read a point: at 10 kHz and 100 mT, Kool Mµ loses about 39 mW/cm³, steel A about 52 and steel B about 65. The diagrams start at 10 kHz, outside the usual range of steel, where the eddy currents in the laminations dominate. At 50 Hz steel would win, because it can work at 1.5 T.

Always compare core losses at the same frequency and the same peak flux density.

## 27. Distributed Gap Cores
The figure compares four powder materials with the same permeability of 60. The data are from the 2024 powder core catalogue of Magnetics.

**Left:** DC bias performance tells how much of the inductance is left when a large direct current flows. High Flux and XFlux keep 80 % at 8 kA/m, MPP at 4.8 and Kool Mµ at 3.6 kA/m. The reason is the saturation flux density: 1.5 and 1.6 T against 0.8 and 1.0 T.

**Right:** loss at 50 kHz and 0.1 T, and the price relative to Kool Mµ.

- **MPP:** lowest loss and highest price, for filters with little DC current.
- **Kool Mµ:** low loss and cheap, the usual choice.
- **High Flux** (nickel-iron): for a large DC current, expensive.
- **XFlux** (silicon-iron): the same DC current for a low price, but with more than twice the loss.

No material is the best in all three pictures. If the ripple is small, the loss does not matter much and XFlux is a good choice.

## 28. Distributed Gap vs. Gapped Ferrite
**Click 1.** Compare the flux lines. On the left the lines run evenly in the material. There is no gap, so no flux leaves the core.

On the right the lines bulge out at the gap. This is the fringing flux. It crosses the window where the copper is, and it alternates, so it induces eddy currents in the wires near the gap. With thick wire or foil the winding can burn there. The remedies are litz wire, a distance between winding and gap, several short gaps instead of a long one, or a powder core.

The ferrite still has the lower core loss. If the ripple is large, choose ferrite; if there is mainly DC current, choose powder.

## 29. Amorphous and Nanocrystalline Laminations
If a molten alloy is cooled extremely fast, it has no time to form crystals. The result is an amorphous ribbon, about 0.02 mm thick. A heat treatment of certain alloys gives the nanocrystalline structure with grains of about 10 nm.

Without large crystals the domains move easily, so the hysteresis loop is very narrow. The thin ribbon with its high resistivity keeps eddy currents small. The ribbon is wound to a core and, for a C-core as in the photo, cut in two halves.

The permeability on the slide, 10 000, is a typical value; nanocrystalline material can reach about 100 000. Amorphous cores are used in distribution transformers with low no-load loss, nanocrystalline ones in common-mode chokes and medium-frequency transformers.

## 30. Comparison of Materials
The horizontal axis is the saturation flux density: further right means a smaller core. The vertical axis is the permeability, on a logarithmic scale: higher up means less magnetizing current and usually less hysteresis loss.

Conventional materials lie below the green line. You can have a high $B_s$ (iron, silicon steel) or a high permeability (cobalt-based amorphous alloys), but not both. Ferrite is low on both axes, and still the most used material at high frequency, for a reason that this diagram does not show: its resistivity.

The research group behind the original picture reports new alloys, NANOMET, that cross the line: nearly the $B_s$ of silicon steel with a permeability more than ten times higher.

## 31. Comparison of Materials: Where Each One Is Used
The map uses the typical values of the last slide. The horizontal axis is the frequency range in which the material is usually applied, the vertical axis the flux density at which it saturates.

The boxes go down from left to right. A material for high frequency must have a high resistivity or very thin sheets or particles, and this costs magnetic material per volume. At 50 Hz steel uses 1.5 T and more. At 100 kHz the ferrite is the usual choice, although it saturates at a quarter of that value.

In a transformer above some tens of kilohertz saturation is no longer the limit. The core loss is, and the ferrite works at 0.1 to 0.2 T only.

Powder cores overlap with the others because the choice there is a different one: they are for inductors, with the gap already in the material. The borders of the boxes are not sharp; look into the data sheet for the loss at your frequency and flux density.

## 32. More Reading Materials
Start with the TI document on magnetic core characteristics. It explains the B-H loop, energy storage and air gaps from the point of view of a power supply designer. The other links treat powder cores and the choice of a core for a given task.
