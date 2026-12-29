## 2. Electric Circuits vs. Magnetic Circuits
An electric circuit works because we have very good conductors and very good insulators. The electrons in a metal are free to move. In plastic or air they are bound, so almost no current flows.

Keep this picture in mind. In a magnetic circuit iron takes the place of copper, and we will ask what takes the place of the plastic.

## 3. Electric Circuits vs. Magnetic Circuits
A smaller resistivity means a better conductor, so the order is silver, copper, gold, aluminium. Silver is only 5 % better than copper and far more expensive, so wires are copper.

Aluminium has 1.7 times the resistivity of copper, but less than a third of its density. For the same resistance an aluminium wire is thicker and weighs about half. This is why overhead lines are aluminium and compact machines are wound with copper.

$$R = \rho\,\frac{l}{A}$$

The figure compares wires of the same length and the same resistance. The number in the circle is the cross-section relative to copper, $\rho/\rho_{Cu}$. Multiply it by the density (copper 8.96, aluminium 2.70, silver 10.49, gold 19.30 g/cm³) and you get the weight: aluminium needs 68 % more area but only half the weight. Gold is worse than copper in both.

## 4. Why some connectors are gold plated?
Gold is not a better conductor than copper. Its advantage is that it does **not corrode**. A copper or silver surface forms a thin layer that can disturb the contact between two parts. Gold stays clean, so a thin layer on the contacts of a plug is good engineering.

It does not improve the picture. HDMI sends digital data: the bits arrive correctly or they do not, and a certified cheap cable delivers the same bits. Terms such as "directionality" of a wire have no meaning for an alternating signal.

## 5. Electric vs. Magnetic Materials
In magnetic circuits the good "conductors" are the ferromagnetic materials: iron, cobalt, nickel and their alloys. Conducting now means guiding **flux**.

Their atoms are small magnets, ordered in regions called domains. A weak outer field turns the domains into its own direction, and their fields add to it. The flux becomes hundreds or thousands of times larger than in air; the factor is the relative permeability $\mu_r$. The scrap crane in the picture uses this: when its current is switched off, the iron falls.

## 6. Electric vs. Magnetic Materials
Copper and aluminium are excellent electric conductors, but for flux they are the same as air: $\mu_r \approx 1$. Do not mix up the two properties. A magnet does not pick up a copper coin.

This is useful in a machine. The copper windings in the slots do not guide flux away from the iron path.

## 7. How do you mine Iron ore?
The crushed rock runs over a drum or belt with a magnet inside. Iron ore sticks to it and is carried along, while the rest falls off earlier. Two materials that look the same are sorted by their permeability.

A scrap yard does the same with a shredded car: a magnet takes the steel. For aluminium and copper it uses a fast changing field, which induces eddy currents in them and throws them out of the stream.

## 8. Non-magnetic Materials
No material ignores a magnetic field completely.

- **Paramagnetic:** the atoms align weakly with the field. For aluminium $\mu_r = 1.00002$, so it is attracted, but too weakly to feel.
- **Diamagnetic:** the field changes the motion of the electrons so that they oppose it. For water and copper $\mu_r = 0.99999$, so they are pushed away.

A frog is mostly water. In a very strong magnet of about 16 T the weak push is enough to carry its weight, and it floats. For engineering, all of these have $\mu_r = 1$.

The figure is the exact field of a long round bar in a uniform field, but with $\mu_r = 2.5$ and 0.4 instead of the real values. With real aluminium or copper the lines would look perfectly straight. In iron the bending is much stronger than in the upper picture.

## 9. Electric Circuits
A pump creates a pressure difference, the water flows, and a narrow pipe limits the flow. In the same way a battery creates a voltage, the current flows, and a resistor limits it. For a given pipe, more pressure gives more flow; that is Ohm's law.

The analogy also shows two rules. Water does not disappear at a junction: Kirchhoff's current law. Around a closed loop the pressure rises and drops cancel: Kirchhoff's voltage law. Both have a magnetic version.

## 10. Magnetic Circuits
Read the table by rows. The excitation drives something, the outcome is what flows, and the limiter decides how much. The column to learn is the last one:

$$\mathcal{F} = NI \ \leftrightarrow\ V, \qquad \Phi \ \leftrightarrow\ I, \qquad \mathcal{R} \ \leftrightarrow\ R$$

The second line of each block gives the local quantity: field strength per metre, density per square metre.

The analogy has limits. A current in a resistor produces heat all the time. A constant flux in a reluctance needs no power at all: it stores energy. And the permeability of iron changes with the flux, while a resistor stays nearly constant.

## 11. Conducting Materials
The figure shows both circuits in one device. The current stays in the winding, the flux stays in the core.

**Electric (click 1 and 2):** copper where space is short, aluminium where weight and price matter.

**Magnetic (click 3 and 4):** iron is the base. Electrical steel is iron with a few percent of silicon. The silicon raises the electrical resistance, so an alternating flux drives smaller eddy currents. It is used in thin insulated sheets for the same reason. Magnetic losses are the subject of a later lecture.

A current that enters the upper end of the winding crosses the front to the right. With the right-hand rule it drives the flux upwards in the left limb.

## 12. Insulating Materials
**Electric (click 1 and 2):** the circle shows one wire of the winding in cross-section. A thin layer of plastic is enough to keep the current inside the copper.

**Magnetic (click 3 and 4):** copper and aluminium are the best conductors for current, but for flux they are no better than air.

There is a bigger difference. Air is an excellent electric insulator, but only a poor magnetic one, since its permeability is not zero. For flux there is no real insulator at normal temperatures; only superconductors keep a field out. The flux crosses the air gap, and it spreads there. Some of it (dashed) always takes the way through the air beside the core. We call it leakage flux.

## 13. Magnetic vs Electric Circuit
The numbers are orders of magnitude. The conductivity of copper is $6 \cdot 10^7$ S/m, of sea water about 5 S/m, and of dry air around $10^{-15}$ S/m.

With 22 powers of ten between the wire and the air, no measurable current leaves the wire. This is why you can draw an electric circuit with lines and forget the space around it.

## 14. Magnetic vs Electric Circuit
For flux the ratio is only a few thousand, and it falls when the iron saturates. Imagine an electric circuit in salt water whose wires are only 3000 times better than the water: part of the current would take the short way outside.

Two consequences follow. First, air belongs in the circuit: an air gap is a component with its own reluctance. A gap of 1 mm is as hard for the flux as 3 m of iron with $\mu_r = 3000$. Second, a magnetic circuit is always an approximation, because some flux leaks.

Both scales in the figure have the same length for each factor of ten. The conductivities of air and copper are 22 decades apart, the permeabilities of air and iron only 3.5. Air is closer to iron than sea water is to copper.

## 15. Magnetic Circuits
- **Flux** $\Phi$, in weber, is the total amount of field through a surface. It is the "current" of the magnetic circuit.
- **Flux density** $B = \Phi/A$, in tesla, is the flux per area. It decides whether the iron saturates, for electrical steel around 1.5 to 2 T. The magnetic field of the Earth is about 50 µT.
- **MMF** $\mathcal{F} = NI$, in ampere-turns, is the drive. One turn with 100 A and 100 turns with 1 A do the same job.

The unit of the MMF is the ampere, since turns have no dimension. We write A·turns to remember where it comes from.

**Click 3.** In the figure the same flux of 1.25 mWb goes around the whole core. In the wide limb it spreads over 2500 mm² and $B = 0.5$ T. The narrow limb has half the area, so $B = 1.25 \cdot 10^{-3}/1250 \cdot 10^{-6} = 1.0$ T. The narrow limb saturates first. The flux is the same everywhere because leakage is neglected.

## 16. Magnetic Circuits and Maxwell Equations
The four equations describe all classical electricity and magnetism. For magnetic circuits you need three of them.

- **Gauss for $\vec B$:** flux lines are closed, so flux is conserved. This becomes the current law of the magnetic circuit.
- **Ampère:** currents create a circulating magnetic field. This becomes $NI = \sum Hl$.
- **Faraday:** a changing flux creates a voltage. This gives transformers and generators.

The last term of Ampère's law, the displacement current, matters for radio waves. At 50 Hz it is negligible, and we leave it out. The form with $\mu_0$ is for free space; inside iron use $\nabla\times\vec H = \vec J$.

## 17. Ampere's Law
Go around a closed path and add up the part of $\vec H$ along the path times each step. The result is the total current through the surface that the path encloses. A coil that passes the path $N$ times counts $N$ times: $\oint \vec H\cdot d\vec\ell = NI$.

For a long straight wire take a circle around it. $H$ has the same size everywhere on it, so $H \cdot 2\pi r = I$.

**Direction:** the right hand holds the wire with the thumb along $I$, and the fingers show $\vec H$. In the figure the current flows up, and the field in front runs to the right.

The circulation of $H$ depends only on the currents. The material enters later, when you ask for $B = \mu H$. The surface in the integral is an open one, with the path $C$ as its edge.

## 18. Ampere's Law, live
You look along the wire. A dot in the circle means that the current comes towards you. The black point walks once around the path, and the red curve adds up $\vec H\cdot d\vec\ell$ on the way.

- With the path centred on the wire, $H$ is constant and the sum rises evenly to 60 A. Change the radius: $H = I/(2\pi r)$ changes, the final value does not.
- Move the centre to 30 mm. $H$ is now larger near the wire, but the end value is still 60 A.
- Move the centre to 80 mm, so that the wire is outside. $H$ is not zero, but the sum comes back to zero.
- Make the current negative. The field and the sum change their sign.

## 19. Maxwell Equations
Divergence measures whether field lines start or end at a point. For $\vec E$ they do: they begin on positive charges and end on negative ones, hence $\rho/\varepsilon_0$.

**Click 1.** For $\vec B$ the right side is zero. There are no magnetic charges, so the lines have no beginning and no end.

**Click 2.** In short: divergence asks how much flows out of a small box, curl asks how much a field circulates around a point. The links show both with pictures.

## 20. Gauss Law (for Magnetism)
Take any closed surface. The flux that enters equals the flux that leaves, so the sum is zero. If you cut a bar magnet in half, you get two magnets, each with a north and a south pole.

**Click 1.** For a magnetic circuit this is very practical. The dashed circle in the figure is a closed surface around the node. Where a core splits into two limbs,

$$\Phi_1 = \Phi_2 + \Phi_3$$

exactly as with currents in a node. And along an unbranched core the flux is the same everywhere, also in the air gap, if leakage is neglected.

## 21. Ohm's Law (for Magnetic Circuit)
**Click 4.** The formula for the reluctance follows from what we have. In a core with constant cross-section, $NI = Hl$, $B = \mu H$ and $\Phi = BA$. Put them together:

$$NI = \frac{B}{\mu}\,l = \Phi\,\frac{l}{\mu A} = \Phi\,\mathcal{R}$$

It has the same form as $R = l/(\sigma A)$: long and thin means difficult, thick and permeable means easy. The unit of $\mathcal R$ is A/Wb, or 1/H.

Reluctances add in series and in parallel like resistors. Remember that $\mu$ of iron is not constant, so the formula is exact only while the iron is not saturated.

## 22. Current Density vs. Magnetic Flux Density
Both lines say the same: density = material constant × field. $\vec J$ and $\vec E$ belong to the current, $\vec B$ and $\vec H$ to the flux.

The figure keeps the field the same and changes the material. Above, 0.05 V/m drive 2.9 A/mm² in copper, 1.8 A/mm² in aluminium and almost nothing in sea water. Below, 100 A/m give 0.50 T in steel, 0.25 T in ferrite and 0.00013 T in air. The number of lines shows the density.

This is Ohm's law without the geometry. Multiply the density by the area and the field by the length, and you are back at $I = V/R$ and $\Phi = \mathcal F/\mathcal R$.

Students often mix up $B$ and $H$. $H$ is the cause; it comes from the ampere-turns. $B$ is the effect; it depends on the material. $\sigma$ is nearly constant for copper, but $\mu$ of iron depends on $B$.

## 23. Permeability
$\mu_0 = 1.257 \cdot 10^{-6}$ H/m is a very small number, so air needs a large $H$: for 1 T in air, $H = 1/\mu_0 \approx 796\,000$ A/m. In iron with $\mu_r = 4000$ it takes only 199 A/m.

**Click 1.** The relative permeability has no unit. It is about 1 for air, copper and aluminium, and several thousand for electrical steel. The most common mistake in exams is to forget $\mu_0$ and to use $\mu_r$ alone.

**Click 2.** The last column is $H = B/(\mu_0\mu_r)$ for the same flux density, 0.3 T. The values of $\mu_r$ are typical ones; each grade has its own, and it changes with $B$ and with temperature. 0.3 T is chosen because a ferrite saturates soon above it, while electrical steel goes far beyond 1 T.

## 24. Exercise
The flux follows the dashed line, the mean path, of length $l_c$. The red surface is the cross-section $A_c$ that it passes through. By the right-hand rule the current drives the flux up in the left limb and clockwise around the core.

Convert first: $l = 0.5$ m and $A_c = 2500\ \text{mm}^2 = 2500\cdot10^{-6}\ \text{m}^2 = 0.0025\ \text{m}^2$. The factor for areas is $10^{-6}$, not $10^{-3}$. Then

$$\mathcal{R}_c = \frac{l}{\mu_0\mu_r A_c} = \frac{0.5}{\mu_0 \cdot 4000 \cdot 0.0025} = \frac{0.05}{\mu_0} \approx 39\,800\ \text{A/Wb}$$

## 25. Exercise
The core stays the same, so $\mathcal R_c = 0.05/\mu_0$. The 3 mm missing from the 500 mm of iron change it by less than 1 %. The gap has $\mu_r = 1$:

$$\mathcal{R}_g = \frac{g}{\mu_0 A_g} = \frac{0.003}{\mu_0 \cdot 0.0025} = \frac{1.2}{\mu_0} \approx 955\,000\ \text{A/Wb}$$

The flux passes both one after the other, so they are in series: $\mathcal R = 1.25/\mu_0 \approx 995\,000$ A/Wb.

Three millimetres of air have 24 times the reluctance of half a metre of iron. The total is 25 times larger than before, so the same current gives only 1/25 of the flux. In many problems you may neglect the iron and calculate with the gap alone; here the error is 4 %.

## 26. Draw Equivalent Circuits
On the left is an electric circuit, a source with two resistors in series. On the right is the core with the gap from the last exercise. The winding becomes the source $\mathcal F = NI$, the iron becomes $\mathcal R_c$, the gap $\mathcal R_g$, and the flux takes the place of the current.

The recipe for any core:

1. Mark the mean path and split it wherever material or cross-section changes.
2. Calculate $\mathcal R = l/(\mu A)$ for each piece.
3. Replace each winding by a source $NI$; the right-hand rule gives its polarity.
4. Solve the circuit with Kirchhoff's laws.

The reluctances are in series here because all the flux passes through both.

## 27. Magnetic circuit, live
The page starts with the core from the first exercise: 5 turns with 10 A give 50 A·turns, $\mathcal R_c = 39.8$ kA/Wb and

$$\Phi = \frac{50}{39\,800} = 1.26\ \text{mWb}, \qquad B = \frac{\Phi}{A} = 0.50\ \text{T}$$

Move $g$ to 3 mm. The flux falls to 0.05 mWb and $B$ to 0.02 T. The bar shows where the MMF is used: 96 % in the gap and 4 % in the iron.

Then remove the gap again, choose the saturating iron and raise the current. At first $B$ grows with $I$, then it bends. The equivalent circuit with a constant reluctance is only valid before the bend.

## 28. Air Gap: Fringing
Air beside the gap has the same permeability as air in the gap. So the flux also uses the space next to it, and the lines bulge out. The figure is a field calculation in two dimensions for the core of the exercise.

**Click 1.** A common rule adds the gap length $g$ to both sides $a$ and $b$ of the cross-section. It is an estimate for gaps that are short against the sides.

**Click 2.** With $g = 3$ mm the area grows from 2500 to 2809 mm², and the reluctance falls by 11 %.

**Click 3.** With the iron in series the total is $39\,800 + 850\,000 = 890\,000$ A/Wb, against $995\,000$ before. The flux for 50 A·turns rises from 50 to 56 µWb.

The rule is careful. In the field calculation the flux across the gap region is 20 % larger than the part between the two faces, with only two of the four sides of the gap counted. The wide arcs far from the gap make the difference. If you need the inductance of a gapped core precisely, calculate the field or measure.

Fringing flux also enters the windings and heats them with eddy currents when it alternates, so keep the copper away from the gap.

## 29. Leakage Flux
The whole core is calculated here as a field, in two dimensions, with 50 A·turns on the left limb, $\mu_r = 4000$ and 3 mm gap. The green lines cross the gap between the faces. The orange ones cross beside it, that is the fringing flux of the last slide. The purple ones leave the iron and return to the winding without passing the gap at all. There is little fringing and leakage flux, so its lines are drawn four times denser than the green ones.

**Click 1.** In the equivalent circuit the leakage path is a reluctance $\mathcal R_l$ in parallel with the gap. The winding must drive both fluxes. The calculation gives 64.4 µWb in the limb with the winding and 60.2 µWb through the gap region, so 7 % is lost on the way.

Nearly the whole MMF lies across the gap, about 48 of the 50 A. From this $\mathcal R_l \approx 48/4.2\,\mu\text{Wb} \approx 11 \cdot 10^6$ A/Wb, more than ten times $\mathcal R_g$. That is why we may often neglect it. Without a gap the iron needs only a small MMF, and leakage nearly disappears. With a larger gap, or with saturated iron, it grows.

Put the winding on the limb with the gap and the leakage becomes smaller. In transformers and machines the leakage flux links only one winding; you will meet it as the leakage reactance.

The numbers are for a two-dimensional field with 50 mm depth. The real core also leaks at its front and back, so its leakage factor is somewhat higher.

## 30. Solutions
The title is a link to the solved exercises. Work through them on paper first, then compare.

The results to expect: without the gap $0.05/\mu_0 \approx 39\,800$ A/Wb, with the gap $1.25/\mu_0 \approx 995\,000$ A/Wb. If you are wrong by a factor of 1000, look at the conversion of mm² to m².
