## 2. Review
Read the table across. In every circuit something pushes, something flows, and something limits the flow. For the magnetic circuit these are the MMF $NI$, the flux $\Phi$ and the reluctance $\mathcal{R}$.

Each quantity also has a local version, per metre or per square metre: $H$ belongs to the MMF as $E$ belongs to the voltage, and $B$ belongs to the flux as $J$ belongs to the current. Today we use $H$ and $B$, because the material only knows these two. Permeability plays the part of conductivity.

## 3. Ampere's Law
A current makes a magnetic field that closes around it in circles. If you walk once around the wire and add up $H$ along the way, the sum equals the current you have enclosed. The size and shape of the path do not matter.

Around a straight wire $H$ is constant on a circle of radius $r$, so $H \cdot 2\pi r = I$. If the path is the centre line of a core, a coil passes through it $N$ times and the enclosed current is $NI$.

For the direction, point the right thumb along the current: the fingers curl along $H$. In the figure the current goes up, so the field runs anticlockwise when you look from above.

## 4. Ampere's Law
In a core with constant cross-section Ampere's law reads $Hl = NI$. Put in $H = B/\mu$ and $B = \Phi/A$:

$$NI = \Phi\,\frac{l}{\mu A} = \Phi\,\mathcal{R}$$

This has the form of Ohm's law, with $\mathcal{F} = NI$ in the place of the voltage. The unit of $\mathcal{F}$ is the ampere (often written ampere-turn), the unit of $\mathcal{R}$ is A/Wb.

The advantage is practical: you may use all you know about series and parallel resistors, voltage dividers and node equations to solve a core with several limbs and gaps.

## 5. Assumptions we make in this courses
- **No leakage.** Iron conducts flux a few thousand times better than air, so only a small part leaves the core. In transformers this small part matters, and we add it later as a leakage reactance.
- **Uniform flux density.** We use the mean path length and $B = \Phi/A$. In reality the inner edge of a corner carries more flux, because the path is shorter there.
- **No fringing.** At a gap the flux bulges outwards, which makes the effective gap area larger and the reluctance smaller. The error is small if the gap is short compared with the width of the core.
- **Infinite permeability.** Then $H = 0$ in the iron and all the MMF appears across the air gaps. This is a good first estimate when there is a gap and the iron does not saturate.

**The figure.** Both cores carry the same coil. On the left the flux runs as we assume. On the right the field is solved numerically for iron with $\mu_r = 4000$ and a gap of 10 mm. You see all of the first three errors at once: a line that crosses the window (leakage), lines that bulge out at the gap (fringing), and lines that crowd at the inner corners.

In this core only 58 % of the flux in the coil limb arrives at the pole faces. With a gap of 3 mm it is 80 %. The flux density in the gap still agrees with the simple calculation within 2 %. It is the coil limb that carries more flux than calculated, and the inductance is therefore higher. The solution is two-dimensional, for a core that is very deep; it is meant to show the size of the effect.

## 6. Fringing: How Large Is the Error?
The iron is an equipotential, so the flux lines leave it at right angles. At the edge of the gap they have more room and bow outwards. Some even start on the side faces of the poles.

**Clicks 1 and 2.** We replace the bulging field by a uniform one over a larger area. The usual rule adds one gap length to each side of the cross-section, $w$ and $d$ ($d$ is the depth of the core, into the page). The lines in the figure are solved for $g/w = 0.16$. Between the dashed lines the solved flux is that of a uniform field of width $1.15\,w$, and the rule gives $1.16\,w$.

**Click 3.** The core of the last lecture with a gap of 3 mm: $53 \cdot 53 = 2809$ mm². $\mathcal{R}_g$ falls from 955 000 to 850 000 A/Wb. With 50 A the flux rises from 50.3 to 56.2 µWb.

Use the rule for short gaps only. When $g$ is more than about a tenth of $w$, the flux that starts further up on the sides is no longer small, and one calculates the field.

## 7. Exercise
The core of the last lecture has $l = 0.5$ m, $A = 2500$ mm² and $\mu_r = 4000$. Its reluctance is $\mathcal{R} = 39\,800$ A/Wb.

$$\mathcal{F} = 5 \cdot 10 = 50\ \text{A}, \qquad H = \frac{50}{0.5} = 100\ \text{A/m}$$

$$B = \mu_0\mu_r H = 4\pi 10^{-7} \cdot 4000 \cdot 100 = 0.50\ \text{T}$$

The way over the flux gives the same: $\Phi = 50/39\,800 = 1.26$ mWb, divided by $0.0025$ m².

With the 3 mm gap, $\mathcal{R}$ rises to 995 000 A/Wb and $B$ falls to 0.020 T. Note that $H$ in the core did not need the material at all, only the ampere-turns and the length.

## 8. What happens if you double the current?
The MMF $NI$ always doubles. That part is Ampere's law and has nothing to do with the material.

Whether the flux doubles depends on $\mathcal{R}$. If the permeability is constant, $\Phi = \mathcal{F}/\mathcal{R}$ doubles as well. In our exercise $B$ goes from 0.50 T to 1.0 T. If the iron is near saturation, its permeability falls when $H$ grows, the reluctance rises, and the flux gains only a little.

The film scene shows a strong electromagnet on a truck. Ask yourself what limits it: the ampere-turns that the battery and the copper can give, and the large air gap to the target.

## 9. Double the current, live
The page starts with the exercise: 5 turns, 10 A, no gap, $B = 0.50$ T. Move the current to 20 A. The flux, $B$ and the point on the B-H line all double.

Then choose the saturating iron and repeat with 200 turns. From 1 A to 2 A, $B$ rises only from 1.12 T to 1.35 T. The bar shows how the MMF is shared between the core and the gap. Open the gap by 1 mm and watch the bar move to the gap side at once.

## 10. Linearity vs. Non-linearity
$B = \mu H$ is always a definition of $\mu$. The question is whether $\mu$ is a constant.

In a linear material it is. The best example is air, and copper, aluminium and plastics behave almost the same. Twice the $H$ gives twice the $B$, and superposition holds: you may calculate the flux of each coil alone and add the results.

In iron $\mu$ depends on $H$ and on the past of the material. Superposition fails there. You must add the MMFs first and then look up the flux.

**The figure** makes the same step twice, from $H = 400$ to 800 A/m. In air $B$ goes from 0.50 to 1.01 mT, exactly twice. In the iron it goes from 1.12 to 1.35 T, only 1.2 times. Look at the units: millitesla on the left, tesla on the right. The iron curve is the saturating material of the live page.

## 11. B-H Curve of Air/Vacuum (Linear)
The line goes through the origin with the constant slope $\mu_0 = 4\pi \cdot 10^{-7}$ H/m. Check one point: $H = 1600$ A/m gives $B = 1600 \cdot 1.257 \cdot 10^{-6} = 0.0020$ T.

Look at the size of the numbers. A field of 2000 A/m drives good iron well into the knee, above 1 T, but it gives only 2.5 mT in air. To reach 1 T in an air gap you need about 800 000 A/m, which is 800 ampere-turns for every millimetre of gap.

Air never saturates. The line continues straight for any field we can make.

## 12. Non-Linear B-H Characteristics
Iron consists of small magnetic domains. A small field turns many of them into its own direction, so $B$ rises steeply. When most of them are aligned, more current brings little. The iron is saturated, for electrical steel at about 1.5 to 2 T, and from there the curve climbs only with the slope of air.

A curve has two slopes at each point:

- The **apparent** permeability $B/H$ is the slope of the line from the origin. Use it for the flux at a given current.
- The **incremental** permeability $dB/dH$ is the slope of the tangent. Use it for a small AC ripple on top of a DC value.

In saturation the second falls much faster than the first.

## 13. Saturation, live
The core has no gap, 200 turns and saturating iron. At 4 A the field is $H = 200 \cdot 4/0.5 = 1600$ A/m and $B = 1.47$ T. The apparent relative permeability has dropped from 4000 to about 730.

Raise the current to 8 A. The field doubles to 3200 A/m, and $B$ moves only to 1.54 T. The two inductances behave differently: $\lambda/i$ falls slowly, $d\lambda/di$ falls almost to nothing.

Now add an air gap. The operating point moves back down to the linear part, because the gap takes most of the MMF. This is how gapped inductors avoid saturation.

## 14. Faraday's Law of Induction
A magnetic field that changes in time creates an electric field that closes around it. The differential form says this for one point, the integral form for a whole loop: the voltage around a closed path equals the rate at which the flux through it changes.

Two details are worth a second look. Only the change counts; a constant flux of any size induces nothing. And the loop does not have to be a wire. The electric field also exists in the iron itself, where it drives eddy currents.

Generators, transformers and induction motors all live from this one equation. That is why the slide calls it the most important one for the next course.

In the figure $\vec B$ points up and grows. By the right-hand rule the positive direction around the contour is anticlockwise, seen from above. The minus sign turns it around: $\vec E$ runs clockwise. Put a wire along $C$, and the current it drives makes a field pointing down, against the growth.

## 15. Faraday's Law of Induction
For one turn, $e = -d\Phi/dt$. For a flat turn in a uniform field $\Phi = BA\cos\theta$, so the flux can change in three ways: $B$ changes, the area $A$ changes, or the angle $\theta$ changes.

The minus sign is Lenz's law. It tells the direction: a current driven by the induced voltage makes a flux against the change. In circuit calculations we usually choose the polarity marks so that the sign is built in, and write $v = d\Phi/dt$ with the plus sign where the current enters.

The figure shows one turn. The flux rises by 2 mWb in 2 ms: $e = -1$ V. It stays constant: no voltage, although the flux is at its largest. It falls by 2 mWb in 1 ms: $e = +2$ V.

**Click 1.** Both shaded areas are $2\ \text{mVs} = 2$ mWb. A fast change gives a high voltage for a short time, a slow one a low voltage for a long time, and the area is always the change of the flux.

## 16. Ways to generate voltage in a coil
All four are the same law, only the reason for the change differs.

- **Flux varies in time**, coil at rest: transformers. The voltage is called transformer voltage.
- **Conductor moves in a constant field**: $e = Blv$ for a straight wire that cuts the field at right angles. This is called motional voltage.
- **Rotation**: the flux through the turn varies as $\cos\omega t$, so the voltage varies as $\sin\omega t$. This is how almost all electrical energy is generated.
- **Deformation**: if the coil area shrinks or grows in the field, the flux changes too. It is rare in machines, but it is a good test of whether you have understood the law.

Each click adds one picture: an alternating field through a resting coil, a bar on rails, a turn between two poles, a ring that is squeezed. In the last three the field itself is constant. Ask each time what happens to the flux through the loop.

## 17. Moving Conductor: e = Blv
The bar slides on two rails and closes a loop. The field $B$ points towards you and is constant. The flux through the loop is $B$ times the area $l\,x$.

**Click 1.** In the time $dt$ the bar moves by $v\,dt$, and the area grows by the dark strip $l\,v\,dt$. $B$ and $l$ are constants and come out of the derivative.

**Click 2.** The result holds if field, bar and velocity are at right angles to each other. Otherwise only the perpendicular parts count.

**Click 3.** One conductor gives only a few volts, even with a strong field and a high speed. Machines put many conductors in series.

**Direction.** The flux towards you grows, so the current makes a field away from you: it runs clockwise, down in the bar. The force on this current points to the left, against $v$. You have to push, and your mechanical work becomes electrical energy. This is a generator.

## 18. Faraday's Law of Induction
Each of the $N$ turns surrounds the same flux and gives $d\Phi/dt$. The turns are in series, so their voltages add:

$$V_{coil} = N\frac{d\Phi}{dt} = \frac{d\lambda}{dt}$$

This is why high-voltage windings have many turns. Example: a coil of 200 turns whose flux varies as $5\sin(314t)$ mWb has a peak voltage of $200 \cdot 314 \cdot 0.005 = 314$ V.

Turned around, the equation says that the voltage fixes the flux: $\lambda$ is the integral of the voltage. A coil on a 50 Hz supply must have this flux, whatever the core looks like.

**The figure** is the example. The voltage is largest where the flux crosses zero, since there the flux is steepest. At the peak of the flux the slope is zero, and so is the voltage. The voltage leads the flux by a quarter period, 5 ms.

## 19. Flux Linkage
Flux linkage counts how much flux is caught, turn by turn. If the same flux passes through all turns, $\lambda = N\Phi$. The unit is the weber, and people often say weber-turn to make clear that $N$ is included.

In the drawing the current goes up at the front of each turn. By the right-hand rule the field points to the left inside the coil and returns to the right outside.

Look closely at the lines near the ends. The inner lines pass through all four turns, but some lines leave the coil between two turns and link only a part of them. For such a coil $\lambda$ is the sum of the fluxes of the single turns. An iron core holds the flux together, and then $N\Phi$ is a very good approximation.

## 20. Kircchoff's Voltage Law
The first law belongs to a node: no charge collects there, so what flows in flows out, $a+b+c+d = e+f$.

The second law belongs to a loop: go around once, count every voltage with its sign, and you return to the same potential. In the drawing all voltages are marked in the same sense, so their sum is zero. At least one of them must then be negative.

The hidden condition of the second law is that no changing flux passes through the loop. For ordinary circuits this is a good approximation, and the next slide shows where it breaks.

## 21. Kircchoff's Voltage Law Out!
If a changing flux passes through a loop, the electric field around it does not add up to zero. It adds up to $-d\Phi/dt$. Faraday's law is the general one, and Kirchhoff's voltage law is the special case with no changing flux.

In the lectures of Walter Lewin two voltmeters are connected to the same two points of a circuit and show different values. Each voltmeter forms its own loop with its leads, and the loops enclose different amounts of changing flux.

In circuit theory we save Kirchhoff's law with a trick. We put the changing flux into an element, the inductor, and count its $L\,di/dt$ as a voltage drop. Outside this element the law then works again.

## 22. Two Voltmeters, the Same Two Points
This is the experiment of the linked lectures. Two resistors form a loop around a coil whose flux grows by 1 Wb per second, away from you. All wires are ideal. Both voltmeters are connected to the same points A and B, with the plus terminal at A.

The induced current opposes the growth, so its own flux points towards you, and it runs anticlockwise: from B up through the 900 Ω to A, then down through the 100 Ω.

**Click 1.** The left voltmeter and the 100 Ω form a loop without flux. Kirchhoff's law holds there, and the meter shows the drop over the 100 Ω. The current enters at A: +0.1 V.

**Click 2.** The same on the right. There the current leaves the 900 Ω at A: −0.9 V.

**Click 3.** Neither meter is wrong. With a changing flux the voltage between two points depends on the path of the leads. The path along both meters goes once around the flux, and the two readings differ by exactly $d\Phi/dt$. In the laboratory the same effect falsifies a measurement when the probe leads form a large loop near a transformer or an inductor.
