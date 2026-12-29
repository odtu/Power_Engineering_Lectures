## 2. Review: What is an Inductor?
An inductor is a coil that stores energy in a magnetic field. All the parts in the photo do this. They differ in their core: iron, ferrite or powder, with or without an air gap. At the end of this lecture you will know why there are so many materials and shapes.

The two links repeat self inductance and mutual inductance.

## 3. Inductance
A short repetition: $L$ is the flux linkage per ampere, and for a linear core $L = N^2/\mathcal{R}$. The slide writes the reluctance as $R$. Do not read it as a resistance.

Today the same formula is seen from the side of energy. A small $\mathcal{R}$ gives a large $L$. Whether it also gives a large stored energy is another question, and the answer will surprise you.

## 4. Magnetic Energy
**Click 1.** Two opposite poles attract and pull your hands together. The magnets do work on you, so energy must come from somewhere. It comes from the magnetic field. When the gap closes, the volume of air filled with field becomes smaller, and with it the stored energy.

To separate the magnets you do work and put the energy back. This connection of energy and force is the basis of all electric machines: the force acts in the direction in which energy can be converted into mechanical work.

## 5. Magnetic Energy
**Click 1.** From the circuit side: the power into an inductor is $p = vi = L\,i\,di/dt$. Integrate from zero to $i$:

$$W = \int_0^i L\,i\,di = \frac12Li^2$$

In the integral we took $L$ out as a constant. If the core saturates, $L$ depends on $i$, and the result is wrong. If a part moves, $L$ depends on the position.

**Click 2.** So we need an expression that does not use $L$ at all. The derivation starts from the flux.

## 6. Magnetic Energy
The electric energy that enters in the time $dt$ is $dw = vi\,dt$. With $v = N\,d\Phi/dt$ the time cancels:

$$dw = Ni\,d\Phi = \mathcal{F}\,d\Phi$$

**Click 1.** The integral is the area between the $\mathcal{F}$-$\Phi$ curve and the flux axis. It holds for every curve, also with saturation.

**Click 2.** For a core with length $l$ and area $A$, $\mathcal{F} = Hl$ and $d\Phi = A\,dB$. Divide by the volume $Al$ and you get the energy density $\int H\,dB$ in J/m³. Multiply it by the volume to get the energy in joules. Note that $H$ is integrated over $B$, not the other way round.

## 7. Total Energy Stored (Linear Systems)
In a linear material $H = B/\mu$ and the area is a triangle:

$$w = \frac{B^2}{2\mu}, \qquad W = \frac12\mathcal{R}\Phi^2 = \frac12\frac{\mathcal{F}^2}{\mathcal{R}} = \frac12Li^2$$

All forms are equal. Check with $L = N^2/\mathcal{R}$ and $\mathcal{F} = Ni$. ($R$ on the slide is the reluctance.)

Look at $\mu$ in the denominator. At 1 T, one cubic metre of air stores 398 kJ, and one cubic metre of iron with $\mu_r = 4000$ only about 100 J. At the same $B$ the energy sits where the permeability is low, that is in the air gap.

## 8. Hysteresis Loss
Now use the area rule on real iron. On the way up from $P_1$ to $P_2$, the red area goes into the core. On the way back from $P_2$ to $P_3$ you get only the green area. The difference is lost as heat.

After a full cycle the energy lost per volume is the area of the loop, $\oint H\,dB$, and the power is this area times $f$ times the volume.

The data sheet in the link gives the loss directly in W/kg for a certain peak value and frequency, for example at 1.5 T and 50 Hz. It contains both hysteresis and eddy losses.

## 9. Hysteresis loss, live
Watch the violet curve, the integral $\int H\,dB$. In each half cycle it climbs while the field builds up and falls a little when the field collapses. The part that falls is the stored energy that comes back. The part that remains is heat.

At $H_{max} = 220$ A/m the core loses 225 J/m³ per cycle. Compare the red and green areas at 60 A/m and at 400 A/m. Beyond the knee the loop area hardly grows any more, because $B$ can no longer increase.

## 10. Example
The example is solved on the board. Here is one with the core we know: $l = 0.5$ m, $A = 25$ cm², $\mu_r = 4000$, 5 turns with 10 A, and a gap of 3 mm.

$B = 0.0201$ T in the core and in the gap. The energies are

$$W_{gap} = \frac{B^2}{2\mu_0}Ag = 1.21\ \text{mJ}, \qquad W_{core} = \frac{B^2}{2\mu_0\mu_r}Al = 0.05\ \text{mJ}$$

The gap has less than 1 % of the volume and holds 96 % of the energy. Check: $L = 25/995\,000 = 25.1$ µH and $\frac12Li^2 = 1.26$ mJ, the sum of both.

## 11. Magnetic Materials
The rest of the lecture compares core materials. For each one ask four questions:

- How much flux density can it carry before it saturates?
- How large is its permeability?
- How much does it lose at my frequency?
- What does it cost, and in what shapes can I buy it?

No material wins all four. The choice depends first of all on the frequency.

## 12. Electrical Steel Laminations
The core is a stack of thin sheets, stamped as E and I. The winding goes over the centre leg, then the I closes the magnetic path. In transformers the sheets are often stacked in alternating directions, so that the joints overlap and the gap stays small.

**Click 1.** Steel has the highest useful flux density, 1.5 to 2 T, but it conducts, so eddy losses grow with $f^2$. This limits it to low frequencies, 50 Hz in the grid and 400 Hz in aircraft.

**Click 2.** Stamping is fast, and the E-I shape wastes almost no material: the two windows of a pair of E sheets give the I sheets.

## 13. (Soft) Ferrite Cores
**Click 1.** Ferrite is a ceramic, not a metal. Iron oxide powder is mixed with oxides of manganese and zinc (or nickel and zinc), pressed into a form and sintered in a furnace. So almost any shape is possible: toroids, E and U cores, rods, beads, pot cores and flat plates.

"Soft" does not mean that you can bend it. It means that it is easily magnetized and demagnetized. Hard ferrite, the black material of cheap magnets, is a relative with a wide loop.

## 14. (Soft) Ferrite Cores
**Click 1.** It saturates at 0.4 to 0.5 T, a quarter of steel, and less when it is hot. At the same frequency a ferrite core must be larger.

**Click 2.** It breaks like a cup when it falls.

**Click 3.** The permeability is similar to that of steel, 1500 to 3000.

Why use it, then? Its electrical resistivity is millions of times higher than that of steel, so there are practically no eddy currents and no need for laminations. At 100 kHz it is the standard material. And since $V \propto fB$, a hundred times higher frequency more than makes up for the low $B$.

## 15. (Soft) Ferrite Cores
**Click 1.** The thick piece on a USB cable is a ferrite bead around all the wires. The signal and its return current have zero sum, so the bead does not see them. High-frequency noise that runs in the same direction on all wires does make flux. For this common-mode current the bead is an impedance, and it turns the noise into heat.

**Click 2.** A core of two halves in a plastic case can be clipped onto a finished cable. Here losses at high frequency are welcome.

## 16. Quick Question
**Click 1.** For the same flux density, it is easier with low permeability.

**Click 2.** $w = B^2/2\mu$: the smaller $\mu$, the more energy per volume. The limit of the core is $B_{sat}$, not the current. At 0.3 T, air stores 36 kJ/m³ and ferrite with $\mu_r = 2000$ only 18 J/m³.

So an inductor for energy storage gets an air gap, and the core serves only to lead the flux to it. A transformer should not store energy, and gets no gap. Keep the two cases apart: an inductor stores, a transformer passes on. The flyback "transformer" is really an inductor with two windings, and has a gap.

## 17. E-core without gap
**Click 1.** Two E halves of ferrite put together with polished faces. All three legs touch. The reluctance is small, and so is the magnetizing current. This is a core for a transformer.

The centre leg has twice the area of an outer leg, because its flux divides between the two sides. The winding fits in the two windows around the centre leg.

## 18. E-core with gap
**Click 1.** The same pair, but the centre legs are ground shorter. The outer legs touch, the centre has a gap of some tenths of a millimetre up to a few millimetres.

Why only in the centre? The winding covers the gap there, so less stray field reaches the outside. A sheet of paper between the halves would put a gap into all three legs. That is good for a test, but it makes noise in the neighbourhood.

With the gap the inductance is $L \approx N^2\mu_0A/g$, smaller than before, and the current at which the core saturates rises in the same proportion.

## 19. Gapped Toroids
A ring with one cut. For the flux the cut is a series reluctance as in every other core.

One gap in a toroid has two disadvantages. The outstanding feature of a toroid, no field outside, is lost near the cut. And the flux that bulges out of the gap passes through the turns above it and heats them with eddy currents. Windings are kept at a distance from the gap, or the gap is distributed.

Gapped toroids are common in current sensors: a Hall element in the slot measures $B$, which is proportional to the current through the ring.

## 20. Inductor with an air gap, live
The page designs a 100 µH inductor for 5 A with a ripple of 1.5 A, on a ferrite E core. It needs 24 turns and a gap of 0.56 mm. The peak flux density is 0.29 T, just below the limit.

The energy at the peak current is $\frac12\cdot100\,\mu\text{H}\cdot5.75^2 = 1.65$ mJ, nearly all of it in the small gap.

Reduce the number of turns below 24. $B$ rises above the chosen limit, and below 18 turns the core saturates (0.39 T). Take more turns: $B$ falls, the gap becomes longer, and the copper loss rises. Then choose a larger core and see that fewer turns are enough.

## 21. A Better Solution?
**Click 1.** Do not make one large gap, but millions of tiny ones. The core is pressed from fine particles of an iron alloy. Each particle has an insulating coating. On its way around the ring the flux must cross one thin layer of insulation after the other, and together they act like an air gap.

There is no single place where the flux bulges out, so no extra heating of the winding. The insulation also cuts the paths of the eddy currents: each particle is a lamination in three dimensions.

## 22. Distributed Gap Cores
**Click 1.** The effective permeability is 20 to 200, set by the amount of insulation between the particles. The magnetic field needs no further gap.

**Clicks 2 and 3.** The types differ in the alloy:

- **Kool Mµ** (a trade name; the alloy is known as Sendust): iron, silicon and aluminium. A good compromise of loss and price.
- **MPP:** molybdenum permalloy, with much nickel. Lowest loss, highest price.
- **Iron powder:** the cheapest, with the highest loss.

These cores saturate gradually. The inductance falls smoothly with the current, while a gapped ferrite falls suddenly.

## 23. KOOL Mu Powder Core
The material is available as E cores, U cores, blocks and toroids. Large inductors, for example for solar inverters, can be built from blocks. No gap has to be ground into any of these shapes, since it is already in the material.

## 24. KOOL Mu Powder Core
Both axes are logarithmic, so the straight lines mean power laws $P \propto B^\beta$. In both diagrams the slope is about 2.

Read a point: at 10 kHz and 100 mT, Kool Mµ loses about 39 mW/cm³, steel A about 52 and steel B about 65. The diagrams start at 10 kHz, outside the usual range of steel, where the eddy currents in the laminations dominate. At 50 Hz steel would win, because it can work at 1.5 T.

Always compare core losses at the same frequency and the same peak flux density.

## 25. Distributed Gap Cores
The table orders four powder materials. Go to the left for lower losses and a wider choice of permeability, to the right for lower cost. Go down for a better behaviour under DC current, that is for a higher saturation flux density.

- **MPP:** lowest loss, for filters with little DC current.
- **Kool Mµ:** cheaper, the usual choice.
- **High Flux** (nickel-iron): saturates at about 1.5 T, for a large DC current.
- **XFlux** (silicon-iron): similar saturation, cheaper, with higher loss.

DC bias performance tells how much of the inductance is left when a large direct current flows.

## 26. Distributed Gap vs. Gapped Ferrite
**Click 1.** Compare the flux lines. On the left the lines run evenly in the material. There is no gap, so no flux leaves the core.

On the right the lines bulge out at the gap. This is the fringing flux. It crosses the window where the copper is, and it alternates, so it induces eddy currents in the wires near the gap. With thick wire or foil the winding can burn there. The remedies are litz wire, a distance between winding and gap, several short gaps instead of a long one, or a powder core.

The ferrite still has the lower core loss. If the ripple is large, choose ferrite; if there is mainly DC current, choose powder.

## 27. Amorphous and Nanocrystalline Laminations
If a molten alloy is cooled extremely fast, it has no time to form crystals. The result is an amorphous ribbon, about 0.02 mm thick. A heat treatment of certain alloys gives the nanocrystalline structure with grains of about 10 nm.

Without large crystals the domains move easily, so the hysteresis loop is very narrow. The thin ribbon with its high resistivity keeps eddy currents small. The ribbon is wound to a core and, for a C-core as in the photo, cut in two halves.

The permeability on the slide, 10 000, is a typical value; nanocrystalline material can reach about 100 000. Amorphous cores are used in distribution transformers with low no-load loss, nanocrystalline ones in common-mode chokes and medium-frequency transformers.

## 28. Comparison of Materials
The horizontal axis is the saturation flux density: further right means a smaller core. The vertical axis is the permeability, on a logarithmic scale: higher up means less magnetizing current and usually less hysteresis loss.

Conventional materials lie below the green line. You can have a high $B_s$ (iron, silicon steel) or a high permeability (cobalt-based amorphous alloys), but not both. Ferrite is low on both axes, and still the most used material at high frequency, for a reason that this diagram does not show: its resistivity.

The research group behind the original picture reports new alloys, NANOMET, that cross the line: nearly the $B_s$ of silicon steel with a permeability more than ten times higher.

## 29. Comparison of Materials
The original picture is no longer online. A summary with typical values does the same job:

- **Silicon steel:** $B_s \approx 2$ T, used from 50 Hz to about 1 kHz, cheap.
- **Amorphous iron:** $B_s \approx 1.5$ T, low loss at 50 Hz, useful to some tens of kilohertz.
- **Nanocrystalline:** $B_s \approx 1.2$ T, very high $\mu$, up to about 100 kHz.
- **Powder cores:** $B_s \approx 0.7$ to 1.5 T, $\mu_r$ 20 to 200, inductors with DC current.
- **MnZn ferrite:** $B_s \approx 0.4$ to 0.5 T, from about 20 kHz to a few megahertz.

First choose by frequency, then decide between storing energy (gap or powder) and passing it on (high $\mu$).

## 30. More Reading Materials
Start with the TI document on magnetic core characteristics. It explains the B-H loop, energy storage and air gaps from the point of view of a power supply designer. The other links treat powder cores and the choice of a core for a given task.
