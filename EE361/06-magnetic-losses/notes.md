## 2. B-H Characteristics
In air $\mu$ is a constant and $B$ follows $H$ on a straight line. In iron $\mu$ depends on the working point, and there is a practical limit for $B$: saturation.

There is a second difference, and it is the subject of this lecture. Air returns all the energy that you put into its field. Iron returns only a part. The rest becomes heat, by hysteresis and by eddy currents.

**The figure** shows both. In air the point goes up and down on the same line. In iron it returns on another path, and the enclosed area is the energy that one cubic metre loses in one cycle. The next slides explain why.

## 3. Magnetic Saturation
The blue curve rises steeply, bends at the knee and then goes on with a small slope. Designers place the peak flux density near the knee: below it the iron is not fully used, above it the current grows quickly for little extra flux.

The line from the origin gives the apparent permeability $B/H$, the tangent gives the incremental permeability $dB/dH$. Both fall in saturation, the tangent much faster. The green line is a linear material such as air. Its slope is drawn far too large, because at true scale it would lie on the axis.

## 4. Magnetic Saturation
Switch the current off, and iron does not forget. Some domains stay aligned, and a residual flux density remains.

Both pictures use this memory. The tape of a music cassette is a plastic strip with a thin magnetic layer. The recording head magnetizes it in step with the sound, and the pattern stays. The bus tickets of Ankara carry a dark magnetic strip that stores the ticket data in the same way.

For memory you want a material that is hard to demagnetize. For a transformer you want the opposite, a material that follows the field with as little resistance as possible.

## 5. Hysteresis Loss
Follow the loop in the direction of the arrows. The dashed line is the first magnetization from zero to saturation, point a.

- a to b: $H$ falls to zero, but $B$ stays at the **retentivity** (also called remanence).
- b to c: a reverse field is needed to bring $B$ to zero. Its size is the **coercivity**.
- c to d: saturation in the opposite direction.
- d to e to f to a: the same in the other half cycle.

$B$ always lags behind $H$, which is what the Greek word hysteresis means. The path up and the path down are different, so the state of the iron depends on its history.

## 6. Hysteresis Loss
The energy per volume that goes into the field is $\int H\,dB$, the area between the curve and the $B$ axis.

On the way up from $P_1$ to $P_2$ you pay the red area. On the way back from $P_2$ to $P_3$ you receive only the smaller green area. The difference stays in the iron as heat. Over a full cycle this difference is exactly the area of the loop.

**Click 1.** Every cycle costs one loop area, so the power is area times frequency: $P_h = f \cdot W_{loop}$. This is why hysteresis loss is proportional to $f$, if the peak flux density stays the same.

## 7. Hysteresis Loss
These are loops of one steel, measured with different peak values. $B_R$ and $H_C$ are marked on the largest one.

A larger peak gives a larger loop, but the area does not grow in proportion. Steinmetz found the empirical rule

$$P_h = k_h\, f\, B_{max}^{\,n}, \qquad n \approx 1.6 \text{ to } 2$$

Look at the outer loop. From 1.5 T to 1.7 T the peak field $H$ grows from about 46 A/m to 138 A/m, three times as much. The last 0.2 T are expensive in current. The tips of the loops together form the normal magnetization curve.

## 8. Hysteresis Loss: Steinmetz Equation
The seven points are the areas of the loops on the last slide, in J/m³ per cycle: 5.6 at 0.3 T, 47 at 1.0 T, 175 at 1.7 T.

**Click 1.** Plot the area against $B_{max}$ with both axes logarithmic. The points lie close to a straight line, and a straight line on such axes is a power law. Its slope is the exponent, here $n = 1.9$.

**Click 2.** Charles Steinmetz found this rule in the 1890s, with $n = 1.6$ for the iron of his time. $k_h$ and $n$ are fitted for each material. The last point, at 1.7 T, lies above the line: in deep saturation the loop grows tips, and the rule becomes inaccurate.

**Click 3.** The loop at 1.5 T has 115 J/m³. Fifty loops per second give 5.7 kW/m³, and with a density of 7650 kg/m³ this is 0.75 W/kg. Reducing $B_{max}$ from 1.5 T to 1.2 T saves about a third.

The areas are read from the drawn loops, so take them as accurate to a few percent. In power electronics the same name is used for a formula with free exponents for $f$ and $B$, which covers the total core loss.

## 9. Hysteresis loss, live
The point runs around the loop in time with $H$. The red area is energy going into the iron, the green area is energy coming back. The violet curve adds up both. It goes up and down, but after each full cycle it is higher by exactly one loop area.

- With 220 A/m at 50 Hz the loss is 225 J/m³ per cycle, or 11.2 kW/m³. Set 100 Hz and it doubles.
- Reduce $H_{max}$ to 100 A/m. $B$ falls from 1.57 T to 1.18 T, but the loss falls to one third.
- Look at $B(t)$ at a high $H_{max}$: a sinusoidal current gives a flattened flux.

## 10. Lenz's Law
The minus sign gives the direction of the induced voltage: the current it drives makes a flux that opposes the change.

**Click 1.** Note that it opposes the change, not the flux itself. If the flux through a ring grows, the induced current makes a flux against it. If the flux falls, the induced current tries to keep it up.

It could not be otherwise. With the opposite sign, a small increase would drive a current that increases the flux further, and energy would appear from nothing. The current must cost the source energy, and in a resistive ring this energy becomes heat.

**The figure.** The flux points up in both cases. On the left it grows: the current runs clockwise, seen from above, and its own flux $\Phi_i$ points down. On the right it falls: the current runs the other way, and $\Phi_i$ points up. Check both with the right hand.

## 11. Eddy Current Losses
The coil carries alternating current, and its field passes through the metal plate (DUT means device under test). The changing flux induces a voltage around every closed path in the plate. The metal conducts, so currents circulate. They are called eddy currents.

In the drawing the coil current is growing, so the eddies run against it. They weaken the field in the plate and heat it with $I^2R$.

In the linked video a magnet falls slowly through a copper tube. Copper is not magnetic, but the moving magnet induces currents in the tube that brake it. The energy of the fall becomes heat in the copper.

## 12. Transmission Lines
Look at the wires on the tower: each phase does not consist of one thick conductor, but of a few thinner ones side by side.

**Click 1.** The answer has to do with the eddy currents of the last slide. Alternating current makes an alternating field inside its own conductor. The next slides show what this does to the current. Keep the question in mind until then.

## 13. Transmission Lines
From closer you see that the conductors of one phase run in parallel, at a fixed distance. They carry the same voltage, and the current divides between them. The small dark parts along the line are spacers.

## 14. Transmission Lines
Here the bundle has three conductors, and a triangular spacer holds them apart. The spacer keeps them from touching or striking each other in the wind, and it also takes the force that parallel currents in the same direction exert on each other: they attract.

## 15. Side Question
The balls are markers for aircraft. The conductors, and above all the thin earth wire at the top, are almost invisible from the air. The balls make the line visible where helicopters and small aircraft fly low, for example at river crossings, in valleys and near airfields. They have no electrical function.

## 16. Side Question
This is the situation the balls should prevent: a small aircraft in the lines. The video shows how the balls are mounted on a line.

## 17. AC Resistance vs DC Resistance
**Click 1.** The AC resistance is higher. The copper is the same, so the reason must be the way the current is distributed.

Direct current spreads evenly over the cross-section. Alternating current induces eddy currents in its own conductor. They add to the current near the surface and reduce it in the centre. The loss is $\int \rho J^2 dV$, and for a given total current it is smallest when $J$ is uniform. Any other distribution costs more, which we describe as a higher resistance.

**The curves** are the exact solution for a single round copper wire. Each one is flat at first and then rises with $\sqrt f$, a slope of one half on these axes. A 10 mm wire has 1.45 times its DC resistance at 1 kHz and 38 times at 1 MHz. A 1 mm wire does not notice anything up to about 10 kHz. At 50 Hz all three have a ratio of 1.00.

## 18. Skin Depth
The colour shows the current density in a round wire at high frequency: high at the edge, almost zero in the middle. The distance $\delta$ from the surface to the dashed circle is the skin depth. There the density has fallen to $1/e = 37\,\%$ of its value at the surface.

A useful picture: the wire behaves as if all the current flowed evenly in a tube of wall thickness $\delta$. The copper in the centre is paid for, but does not work.

## 19. Skin Depth
The conductor is cut along its axis. The main current $I$ (red) flows upwards. It makes a field $H$ (green) that circles around the axis also inside the conductor. On the right of the axis it goes into the page, on the left it comes out. This field alternates, so it induces eddy currents $I_w$ (purple) in the plane of the cut.

Check the direction for a rising current. By Lenz's law the eddies oppose the change of $H$. In the middle they flow down, against $I$. Near the surface they flow up, with $I$.

**The curve below** is the sum across the wire, calculated for a radius of 3.2 skin depths. The current density is highest at the surface and lowest in the middle. The dashed line is the same total current as direct current. The higher the frequency, the stronger the effect.

## 20. Skin Depth
The current density falls exponentially with the distance $d$ from the surface. The slide writes the skin depth as $\sigma$. Most books use $\delta$, since $\sigma$ usually means conductivity.

$$\delta = \sqrt{\frac{2\rho}{\omega\mu_r\mu_0}}$$

Three things make the skin thin: high frequency, low resistivity and high permeability. In copper at 50 Hz, with $\rho = 1.72\cdot10^{-8}$ Ωm, $\delta = 9.3$ mm. In electrical steel with $\mu_r = 4000$ it is only about 0.8 mm at 50 Hz. A solid steel core would carry flux only in a thin outer layer, one more reason for laminations.

**The figure.** After one skin depth 37 % of the density is left, after two 14 %, after three 5 %. The blue rectangle has the same area as the curve. This is why one may calculate the AC resistance as if the current flowed evenly in a layer of thickness $\sigma$. The loss agrees exactly for a conductor that is much thicker than the skin depth.

## 21. Skin Depth: Where It Comes From
The conductor fills everything below a flat surface. The current runs parallel to the surface, and all quantities depend only on the depth, which is called $x$ here to keep the derivatives readable ($d$ on the last slide). (The slide of the original lecture calls the skin depth $\sigma$. It is not the conductivity, which appears here as $1/\rho$.)

**Click 1.** Faraday's law: an alternating field $H$ between two layers makes a difference of the electric field between them. In the conductor $E = \rho J$. The rms or peak phasors behave alike, so $d/dt$ becomes $j\omega$.

**Click 2.** Ampere's law: the current between two layers makes the difference of $H$ between them. The displacement current is neglected, which is right in any metal.

**Click 3.** Differentiate the first equation and put in the second. Since $(1+j)^2 = 2j$, the constant $j\omega\mu/\rho$ equals $(1+j)^2/\sigma^2$ with $\sigma^2 = 2\rho/(\omega\mu)$.

**Click 4.** The solution that does not grow with depth is $J_S\,e^{-(1+j)x/\sigma}$. It has two factors. The first is the decay of the last slide. The second is a phase lag, one radian (57°) per skin depth.

**The figure** shows the density at four moments. The grey lines are the envelope $\pm e^{-x/\sigma}$. The current in the depth lags so much that at some moments it flows against the current at the surface.

A round wire needs Bessel functions instead of the exponential, but if it is thick compared with $\sigma$, the result is the same.

## 22. Skin Depth for Copper
All values follow from one of them, because $\delta \propto 1/\sqrt{f}$: 100 times the frequency gives one tenth of the depth. An easy rule for copper is $\delta \approx 66/\sqrt{f}$ mm with $f$ in hertz.

Now choose conductors. A wire helps only if its radius is not much larger than $\delta$. At 50 Hz a 10 mm wire is fine. At 100 kHz, a usual frequency in power electronics, 0.21 mm of depth means wires of about 0.4 mm diameter at most. For larger currents one takes many thin insulated strands in parallel (litz wire) or thin foil.

**Click 4** also shows a 10 mm wire at the five frequencies. The colour is the amplitude of the current density compared with the surface, calculated exactly. At 1 kHz the centre still carries a good part. At 100 kHz only a ring of 0.2 mm works, and the resistance is 12 times the DC value.

## 23. Skin effect, live
The left side shows the cross-section of a copper wire. Red is current towards you, blue away from you. The curve shows the density across the wire. The total current is the same in all cases.

- 10 mm at 50 Hz: almost uniform, $R_{ac}/R_{dc} = 1.00$.
- 10 mm at 1 kHz: the ratio is 1.45. At some moments the centre carries current in the opposite direction.
- 10 mm at 1 MHz: the ratio is 38. Only a thin ring works.
- Keep 100 kHz and reduce the diameter to 0.2 mm: the ratio returns to 1.00.

What counts is the diameter compared with $\delta$, not the frequency alone.

## 24. How to increase conductor area without increasing thickness?
The first answer is the bundle. Several thinner conductors in parallel have the same total copper or aluminium area as a thick one, but each is thin compared with the skin depth, and the current uses all of it.

The bundle has two more advantages. The electric field at the surface is lower, because the group acts like a conductor with a large radius. This reduces corona, the discharge in the air around the wire that causes losses, noise and radio interference. And the inductance of the line falls, so the line can carry more power.

## 25. How to increase conductor area without increasing thickness?
The second answer is foil. A wide, thin sheet of copper has a large area, but in the direction in which the field enters it is thinner than the skin depth.

On the left, a thick round wire carries its current in a ring of depth $\delta$, and the centre is nearly empty. On the right, each turn is a foil as high as the winding, insulated from the next one. Foil is common in the low-voltage windings of transformers and in high-frequency magnetics, where few turns carry a large current.

## 26. Foil windings, live
Thin foil solves the skin effect of a single conductor. In a winding there is a second effect: each layer also sits in the field of all the other layers. This is called the proximity effect, and it grows with the number of layers.

The page shows primary layers P and secondary layers S and the current density in each. With 4 layers of 0.5 mm at 100 kHz the AC resistance is about 20 times the DC value. Then try two remedies: make the foil thinner, or interleave primary and secondary, so that the field in the window does not build up so high.

## 27. Hollow Conductors
If the centre carries no current, leave it out. Hollow conductors save material and weight, and the hole can carry cooling water directly inside the copper. They are used in busbars, in induction heating coils and in the windings of very large generators.

## 28. AC Resistance
The calculator gives the AC resistance of a wire for its size and frequency.

**Click 1.** At 50 Hz the skin effect is small for ordinary sizes. A round copper wire of 10 mm has $R_{ac}/R_{dc} = 1.00$, of 20 mm 1.03 and of 28 mm about 1.10. The rule $R_{ac} \simeq 1.1 R_{dc}$ is therefore a safe estimate for large conductors in power systems, where neighbouring conductors add a little. Do not use it at kilohertz frequencies.

**The curve** is the exact solution for a single round copper conductor at 50 Hz. It reaches 1.1 at 28 mm, that is 625 mm². At 50 mm it is already 1.6. Conductors for very large currents are therefore made of insulated segments or tubes, not of one thicker rod.

## 29. Power Dissipated due to Eddy Currents
The formula holds for a sheet of thickness $d$ with the flux along the sheet, volume $V$, and $k = 6$. For thin round wires $k$ is different.

It is easy to understand. The induced voltage around a path in the sheet is proportional to $f B d$. The loss is voltage squared over resistance, so all three appear squared.

Numbers for electrical steel at 1.5 T and 50 Hz with $\rho = 4.7\cdot10^{-7}$ Ωm: a sheet of 0.35 mm loses about 0.32 W/kg, a sheet of 0.5 mm 0.64 W/kg, a plate of 5 mm 64 W/kg. So we make $d$ small, and add silicon to raise $\rho$.

**The figure** draws the formula at 1.5 T. Follow one curve: twice the thickness gives four times the loss. Follow one thickness from 50 to 100 Hz: again four times. This is why machines for higher frequencies use thinner sheets, 0.20 to 0.35 mm.

## 30. Power Dissipated due to Eddy Currents: Derivation
The figure shows the section of one sheet, much enlarged in the direction of $d$. The flux runs along the sheet and comes out of the page. $B$ is uniform.

**Click 1.** Take a loop at the distance $x$ on both sides of the middle. It encloses the flux $2xh\,B$. The electric field is $E$ on the two long sides; the short sides at the ends are neglected because $h \gg d$. $E$ grows linearly from the middle to the surface, and so does $J = E/\rho$.

**Click 2.** The loss per volume at $x$ is $E^2/\rho$. Take the mean over the thickness: $\frac1d\int_{-d/2}^{d/2}x^2dx = d^2/12$.

**Click 3.** For $B = B_{peak}\sin\omega t$ the derivative has the peak $2\pi f B_{peak}$, and the mean of a squared sine is one half.

**Click 4.** Multiply the three parts: $2\pi^2/12 = \pi^2/6$. This is the $k = 6$ of the last slide, for thin sheets.

**Click 5.** With $\rho = 4.7\cdot10^{-7}$ Ωm and 7650 kg/m³.

**Assumptions.** The eddy currents are too weak to change $B$, which holds if $d$ is small compared with the skin depth. The sheets are insulated from each other, and $B$ is a sine. Real steel loses more than hysteresis plus this value, because the flux changes in jumps at the moving domain walls. A sheet of the grade M400-50A may lose up to 4.0 W/kg at 1.5 T and 50 Hz; the formula explains 0.6 W/kg of it.

## 31. Magnetic Losses
Both losses together are the core loss (iron loss):

$$P_{core} = k_h f B^{n} + k_e f^2 B^2$$

The frequency separates them. Divide by $f$ and plot $P/f$ against $f$ at constant $B$: you get a straight line, whose intercept is the hysteresis part and whose slope is the eddy part.

A typical exam question: a core loses 100 W at 50 Hz, 60 W by hysteresis and 40 W by eddy currents. At 100 Hz and the same $B$ it loses $60\cdot2 + 40\cdot4 = 280$ W.

**The figure** is this example. In the upper diagram the hysteresis part grows in proportion to $f$ and the eddy part with $f^2$. In the lower one everything is divided by $f$: the hysteresis part becomes the constant 1.2 W/Hz, and the eddy part a line with the slope 0.016 W/Hz². Two measurements at different frequencies are enough to find both. Keep $V/f$ constant during the test, so that $B$ does not change.

## 32. Several Applications
Eddy currents are not always a loss. Two effects are used: heat and force.

- **Brakes and retarders:** a conducting disc turns between magnets. The induced currents brake it without contact and without wear. The force vanishes at standstill, so a friction brake is still needed.
- **Separators:** a rotating magnet drum throws aluminium and copper pieces out of a stream of waste.
- **Levitating coil:** the repulsion between a coil and its image currents in a metal plate carries the weight.
- **Induction heating and cooking:** the coil heats the pot, not the glass. In the photo the water boils in half a pot while the ice beside it, on the same hob, does not melt.
