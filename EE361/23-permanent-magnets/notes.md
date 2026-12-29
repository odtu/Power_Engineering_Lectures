## 2. Permanent Magnets
A permanent magnet gives a magnetic field without a current, and so without copper loss, without a power supply and without sliding contacts. In a motor this means higher efficiency and less volume for the same torque.

The price: the field cannot be switched off or easily changed, the material is expensive, and heat or a strong opposing field can destroy the magnetization. These three points run through the whole lecture.

The horseshoe shape is old. It brings both poles close together, so that the flux has only a short way through the air.

## 3. Applications
Four typical uses:

- **Motors and generators:** magnets on the rotor replace the field winding. The stator field pulls them around.
- **Loudspeakers:** the voice coil sits in the ring-shaped gap of a magnet. The current in the field gives a force $F = Bli$, which moves the cone.
- **Open MRI magnets:** two magnet plates on an iron yoke make a uniform field for the patient, without current and without cooling.
- **Magnetic couplings:** two discs with alternating poles pull each other around through a sealed wall. Pumps for dangerous liquids then need no shaft seal.

Others are sensors, disc drives, holding magnets, separators and wind turbines.

## 4. History
The vertical axis is the maximum energy product $(BH)_{max}$, the best single number for the strength of a magnet material. Steel magnets a century ago had about 1 MGOe, Alnico reached around 10, ferrites are weak but cheap, samarium-cobalt came to about 30, and neodymium magnets have passed 50 (1 MGOe = 7.96 kJ/m³).

The cylinders at the top left show what this means: the volume needed for the same magnetic energy shrinks from the long steel rod to the small red disc. Much of the progress of small motors in the last decades follows this curve.

## 5. Neodymium Magnets (NdFeB)
NdFeB is an alloy of neodymium, iron and boron. It has the highest energy product of all magnets in use. The prices on the slide show the order of magnitude; the raw material market changes them a lot from year to year.

Typical magnets are small blocks, discs, rings and balls with a shiny nickel coating. The coating is necessary, because the alloy corrodes easily. The other weak point is temperature. Standard grades lose strength for good above about 80 °C; grades with dysprosium stand more, and cost more.

Take the videos seriously. Two large magnets attract each other with a force that crushes a hand, and they break into sharp pieces when they collide.

## 6. Magnetization Directions
The shape of a magnet does not tell you where its poles are. The material is magnetized in a chosen direction by a short, very strong field, and the arrow inside the magnet points from S to N.

- Blocks and discs: usually through the thickness (axial). A disc can also be magnetized across its diameter, for example for an angle sensor at the end of a shaft.
- Rings: axial for loudspeakers, radial or with several poles for rotors.
- Arc segments: radial, glued on the rotor of a motor.

Most strong magnets are anisotropic. The powder was aligned in a field during pressing, and the magnet can be magnetized well only along this direction. When you order a magnet you must state it.

## 7. B-H Curve of a Magnet
**Clicks 1 to 3.** A good magnet needs both properties. High remanence $B_r$ gives much flux. High coercivity $H_c$ means that it keeps this flux against an opposing field. One without the other is of little use: Alnico has a high $B_r$, but a weak field demagnetizes it.

**Click 4.** Compare the two loops. The soft material, on the left, follows the field with little loss. It is right for a transformer core. The hard material, on the right, has a wide loop. To push it around once costs much energy, and that is exactly why it stays magnetized.

A magnet works in the second quadrant, where $B$ is positive and $H$ negative. The next slides show only this part.

## 8. Magnet Strength Comparison
The second quadrant for six materials, in the units of the magnet industry: 10 kilogauss = 1 T and 1 kilo-oersted = 79.6 kA/m. So N52 has $B_r = 1.48$ T.

- **Neodymium** is highest everywhere. Its line is straight over a wide range.
- **SmCo** is lower, but keeps its values at high temperature.
- **Alnico** starts high and falls like a stone. A reverse field of 50 kA/m is enough for Alnico 5.
- **Ceramic** (ferrite) is weak but very cheap.

For a straight line with $\mu_{rec} \approx 1.05$, $(BH)_{max} = B_r^2/(4\mu_0\mu_{rec})$. For N52 this gives 415 kJ/m³ or 52 MGOe. The number in the name is the energy product.

## 9. Intrinsic vs Normal B-H Charateristics
The field inside a magnet has two sources. The material gives $B_i$, the intrinsic flux (also written $J$). The outside field adds $\mu_0H$, as in air. Together $B = B_i + \mu_0H$, the normal curve.

At $H = 0$ both are equal to $B_r$. In the second quadrant $H$ is negative, so the normal curve lies below the intrinsic one. At $H_c$ the total flux is zero, but the material is still magnetized. Only at $H_{ci}$ is the magnetization itself lost. A magnet at $H_c$ recovers when the field is removed, if it has not passed the knee.

A measurement gives the normal curve, since a coil catches all flux. The intrinsic curve is calculated from it. Use the normal curve for the magnetic circuit and the intrinsic one to judge the danger of demagnetization.

## 10. Demagnetization of PMs
This is the data sheet of a neodymium magnet, for six temperatures. The purple curve is the intrinsic and the red one the normal curve at 20 °C.

The green load line belongs to the circuit, not to the magnet. Its slope, the permeance coefficient, comes from the geometry: a short gap gives a steep line. The magnet works where both cross, here at about 0.77 T and −408 kA/m.

Now follow the grey curves. With rising temperature the knee moves up and to the right. At 140 °C the load line meets the curve below the knee, and the magnet loses strength without any external field. An external opposing field shifts the load line to the left, with the same result. Long magnets and short gaps are the best protection.

## 11. Demagnetization of PMs
Start with a new magnet and magnetize it from 0 to $a$. Switch the field off, and it stays at $b$ with $B_r$. Now apply a reverse field $-H_1$. The point moves down to $c$.

When you remove the reverse field, the magnet does not go back along the same curve. It returns along the lower path to a smaller value on the $B$ axis. If the reverse field comes and goes, the point runs around the narrow minor loop. We replace this loop with one straight line, the **recoil line**, whose slope is nearly $\mu_0$.

If $c$ lies on the straight part of a modern magnet, the recoil line and the curve are the same, and nothing is lost. If $c$ lies below the knee, the strength is lost until somebody magnetizes the magnet again.

## 12. Load line and recoil, live
A 10 mm magnet with $B_r = 1.3$ T drives flux through an ideal iron yoke and an air gap. A pulse in the coil pushes against the magnet, and the green load line moves to the left and back.

- At 20 °C with a 5 mm gap, a pulse of 500 kA/m does no harm. The point returns to 0.85 T.
- At 80 °C the same pulse passes the knee. The point returns on the red recoil line and stops at 0.67 T instead of 0.80 T.
- At 100 °C it loses 43 %.
- Set the reverse field to zero at 140 °C. With a long gap the working point is already at the knee.

The case to fear in a motor is a combination: hot magnets and the large opposing current of a short circuit.

## 13. Magnets with Temperature
Heat acts in two ways. $B_r$ falls slowly, a reversible effect: the magnet recovers when it cools. $H_{ci}$ falls faster, and the knee moves towards the working point. If the point passes the knee, the loss is permanent until the next magnetization.

The curves on the slide are drawn from typical values of Sm₂Co₁₇, not copied from a data sheet. For a design, use the data sheet of the chosen grade.

Typical values: for NdFeB $B_r$ falls by about 0.11 % per kelvin and $H_{ci}$ by about 0.6 % per kelvin. For Sm₂Co₁₇ it is only about 0.03 % and 0.2 to 0.3 % per kelvin.

This is why samarium-cobalt is used in hot places, up to about 300 °C, although it is weaker at room temperature, brittle and more expensive. Above the Curie temperature, roughly 310 °C for NdFeB and 800 °C for Sm₂Co₁₇, the magnetization disappears completely.

## 14. Magnets with Temperature: Numbers
Between room temperature and the usual working temperatures both quantities fall almost linearly. $\alpha$ and $\beta$ are the temperature coefficients of the data sheet.

**Click 1.** Typical values. $\beta$ is about five times $\alpha$ or more. For NdFeB it depends strongly on the grade.

**Click 2.** A motor magnet at 120 °C. The remanence is down by 11 %, so the motor needs about 12 % more current for the same torque and has more copper loss, which heats the magnet further. This loss of flux comes back on cooling. The coercivity is down to 40 %. If the grade has $H_{ci} = 1600$ kA/m at 20 °C, only 640 kA/m are left, and the knee moves into the working range of the last slides. That damage is permanent.

Samarium-cobalt loses 3 % and 25 % over the same 100 K. The straight lines are an approximation; the data sheet gives measured curves.

## 15. What is Magnetic Force?
Feynman is asked why magnets attract each other, and he explains why a short honest answer is hard: a "why" always rests on something the listener already accepts.

**Click 1.** The second video shows one deeper answer. The magnetic force between a current and a moving charge can be derived from the electric force and special relativity. For an engineer the useful answer is another one. The field stores energy, and the force acts in the direction in which the system can change this energy. That is the way to the force formulas later in this course.

## 16. Magnetic Circuits with Magnets, Load Line
A magnet and an air gap in a ring of ideal iron. There is no coil and no current. The magnet has the length $l_m = 10$ mm in the direction of magnetization, $B_r = 1.2$ T and $\mu_{rec} = 1.05$. The gap is $g = 2$ mm with the same area.

Is the flux density in the gap 1.2 T? No. $B_r$ is the value of a magnet whose poles are connected by ideal iron. Here the flux must also cross the gap, and the next slide calculates how much this costs.

## 17. Load Line: Derivation
**The first line.** Go once around the circuit. The iron needs no $H$, and no current is enclosed. So the $H$ in the magnet and the $H$ in the gap have opposite signs. $H_m$ is negative although nobody applies an opposing field: the gap alone demagnetizes the magnet.

**Click 1.** The same flux passes through magnet and gap, and the areas are equal. Leakage is neglected.

**Click 2.** Eliminate $H_g$. This is a straight line through the origin, and it depends only on the geometry.

**Click 3.** The second equation belongs to the material: the straight part of its demagnetization curve.

**Click 4.** The magnet works where both lines cross.

**Click 5.** For the example $B_m = 0.99$ T and $H_m = -158$ kA/m. The figure adds two longer gaps: 5 mm gives 0.79 T, 10 mm gives 0.59 T. Even with a gap as long as the magnet, half of $B_r$ is left. With a gap area larger than the magnet area, or with leakage, the slope changes by the ratio of the areas.

The result holds only while the working point stays on the straight part, above the knee.

## 18. The Magnet as a Circuit Element
A real battery is a voltage source with a series resistance. In the same way a magnet is an MMF source $\mathcal{F}_m$ with a series reluctance $\mathcal{R}_m$. The upper figure shows the core with the magnet and its circuit. The iron is ideal, so the only other reluctance is the gap $\mathcal{R}_g$.

**Click 1.** Multiply the material equation by $l_m/(\mu_0\mu_{rec})$ and write $B_m = \Phi/A$. The left side is the MMF that the magnet offers to the rest of the circuit. At $\Phi = 0$ it is $\mathcal{F}_m$, the open-circuit value. With iron across the poles it is zero and the flux is $B_rA$, the short-circuit value.

Check it with the example: $\Phi = \mathcal{F}_m/(\mathcal{R}_m+\mathcal{R}_g)$ gives again $B = B_r/(1+\mu_{rec}g/l_m)$.

Note that $\mathcal{R}_m$ is large. For all other coils in the circuit the magnet is almost an air gap of 10 mm.

**Clicks 2 and 3.** A coil with the same effect needs 9100 ampere-turns. At 5 A/mm² and with half of the winding area filled by copper, this is 36 cm². The lower figure draws the magnet and one side of this coil to the same scale. The coil loses about 0.26 W in every cubic centimetre of winding. This is the best answer to the question at the beginning, why we use permanent magnets. The advantage is greatest in small machines, because $\mathcal{F}_m$ shrinks only with $l_m$, while the winding area shrinks with the square of the size.

## 19. How Much Magnet Do I Need?
The first line repeats the two laws of the load line, now with different areas $A_m$ and $A_g$ for magnet and gap.

**Click 1.** Multiply them. $l_mA_m$ is the volume of the magnet and $g\,A_g$ the volume of the gap, and $H_g = B_g/\mu_0$.

**Click 2.** The task of the design fixes $B_g$ and $V_g$. The magnet volume is smallest where the product $|B_mH_m|$ is largest. This is the meaning of the energy product in the data sheets.

**Click 3.** On the straight line the product is the area of the rectangle in the figure, a parabola in $B_m$ with its maximum in the middle. For $B_r = 1.2$ T and $\mu_{rec} = 1.05$ it is 273 kJ/m³ or 34 MGOe.

**Click 4.** $0.8^2\cdot2\cdot10^{-6}/(4\pi10^{-7}\cdot273\cdot10^3) = 3.7\cdot10^{-6}$ m³. Leakage and the MMF of the iron come on top.

In practice one uses a longer magnet and works above $B_r/2$, further away from the knee. Motors with NdFeB often have $B_m$ of 0.6 to 0.9 $B_r$. The extra magnet volume is the insurance against heat and short-circuit currents.

## 20. Magnetic Levitation
You cannot float one magnet freely above another. The position is always unstable in at least one direction (Earnshaw's theorem). There are three ways around it.

- **Moving conductor:** a magnet that moves over a metal sheet induces eddy currents, and these repel it. The hoverboard turns its magnets with motors to get this effect at standstill. It works only above metal.
- **Superconductor:** it keeps the field out or pins it, and the magnet stays in place.
- **Control:** electromagnets with position sensors correct the current all the time. Some maglev trains use this, others use the induced currents of superconducting magnets at speed.
