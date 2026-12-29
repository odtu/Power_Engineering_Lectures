## 2. 2016 Final Exam, Q2-b)
**The net force is zero.** Follow the flux: left limb, left foot, gap $g_1$, plunger, gap $g_2$, right foot, and back through the top. There is only one path, so the same flux crosses both gaps. The faces have the same area, so $B$ is the same on both sides, although $g_1 < g_2$. Each side pulls with $B^2A/2\mu_0$, one to the left and one to the right.

Check with the inductance: $L = \mu_0 N^2 A/(g_1 + g_2)$. If the plunger moves, one gap grows by as much as the other shrinks, so $dL/dx = 0$ and the force is zero.

The trap is to think that the smaller gap pulls harder. That is true only when the gaps are in parallel.

## 3. 2016 Final Exam, Q2-c)
**No.** The flux of the coil goes up through the middle limb, across the air gap into the plunger, and back through the outer limbs. The gap between the middle limb and the plunger is the only important reluctance.

A magnetic force always acts to reduce the reluctance, so it pulls the plunger **down** to the middle limb. Reversing the current does not help, because the force depends on $i^2$. A larger current or more turns only pull harder.

To get an upward force you would need another structure, for example a second coil and a gap above the plunger, a permanent magnet on the plunger, or a spring that pushes it up.

## 4. 2016 Final Exam, Q2-d)
**The U-shaped magnet pulls harder.** Compare the magnetic circuits.

- **U-shaped:** the flux closes through iron and crosses two gaps of area $wL$: $\mathcal R = 2g/(\mu_0 wL)$, $B = \mu_0 NI/(2g)$. Two faces pull: $F = 2\cdot\dfrac{B^2}{2\mu_0}wL = \dfrac{\mu_0 N^2 I^2 wL}{4g^2}$.
- **Straight bar:** the lower face has the area $2wL$, but there is no iron for the return. The flux must go from the plate through the air back to the top of the bar. This long path has a reluctance much larger than that of the gap, so flux, $B$ and force are small.

The trap is to count only the gap $g$ under the bar. This would give four times the force of the U shape, but it forgets that flux lines must close. In the hint the pressure should read $B^2/2\mu_0$.

## 5. 2016 Final Exam, Q2-e)
Use $T = \tfrac12 i^2\, dL/d\theta$ with constant current $I$:

$$T = \frac{I^2}{2}\frac{d}{d\theta}\left(L_{max}\cos 2\theta\right) = -L_{max} I^2 \sin 2\theta$$

In the drawn position ($0 < \theta < 90^\circ$) the torque is negative, so it turns the rotor back to $\theta = 0$. The largest value, $L_{max}I^2$, occurs at $45^\circ$.

A real inductance cannot be negative, so the full expression would be $L_0 + L_2\cos 2\theta$. The constant part disappears in the derivative and the torque has the same form.

## 6. 2016 Final Exam, Q2-e)
**No.** Released with zero speed, the rotor accelerates towards the next aligned position, passes it, and slows down on the other side. The energy it gained before alignment is exactly what it needs to climb on the other side, so without friction it swings back and forth between $+\theta_0$ and $-\theta_0$. With friction it stops at $\theta = 0$.

The same follows from the average: over a full turn $\int \sin 2\theta\,d\theta = 0$, so constant current gives no average torque. If the rotor starts exactly at $0^\circ$ or $90^\circ$, there is no torque at all.

## 7. 2016 Final Exam, Q2-e)
Let the current flow only while the torque helps. For rotation in the positive direction the torque $-L_{max}I^2\sin 2\theta$ must be positive:

- **S closed** for $-90^\circ < \theta < 0$ and for $90^\circ < \theta < 180^\circ$: the rotor approaches alignment
- **S open** for $0 < \theta < 90^\circ$ and for $180^\circ < \theta < 270^\circ$: the rotor leaves alignment and coasts by its inertia

So S closes and opens twice per turn. The switch must be controlled by the rotor position, with a sensor on the shaft. In a sketch, draw $L(\theta)$, below it $dL/d\theta$, and below that the current blocks where the slope is positive. A real circuit also needs a path for the coil current when S opens. The motor cannot start by itself from an aligned position.

## 8. 2016 Final Exam, Q2-e) iii: Sketch
This is the sketch that the question allows. Draw the three curves below each other, with the same angle axis.

- **Click 1:** the rotor approaches alignment in these two intervals, and the inductance rises.
- **Click 2:** without the switch the torque would follow the dashed curve and its average would be zero. The switch removes the negative parts. The average of $\sin 2\theta$ over its positive half wave is $2/\pi$, and it acts during half of the time: $T_{avg} = L_{max}I^2 \cdot \tfrac{2}{\pi} \cdot \tfrac12 = L_{max}I^2/\pi$.
- **Click 3:** the inertia carries the rotor through the intervals without torque.

The current blocks are idealized. A real coil needs time to build up and to lose its current, so S is closed and opened a little earlier. When S opens, the coil current needs another path, for example a diode.

## 9. 2016 Final Exam, Q2-e)
The figure belongs to the 2015 midterm question on the next two slides. The electromagnet is a round pot: a cylindrical centre pole with area $A_1$ and a ring with area $A_2 = A_1$ around it. The coil sits on the centre pole.

The flux goes through the centre pole, crosses the air to the iron work piece, returns through the work piece to the ring and closes in the top. Rubber stoppers, 1.2 mm thick, keep a minimum distance. Rubber has $\mu_0$, so it counts as air. All iron has $\mu = \infty$.

## 10. 2015 MT-2
Let $x$ be the displacement upwards; the gap is $6\,\mathrm{mm} - x$, rubber included.

a) $R_1 = R_2 = \dfrac{0.006 - x}{\mu_0 \cdot 0.0201}$: 237.5 kA/Wb at $x = 0$ and 47.5 kA/Wb at $x = 4.8$ mm. They are in series.

b) $NI = 2 B l_r/\mu_0 = 2 \cdot 1 \cdot 0.0012/\mu_0 = 1910$ A, so $N = 1910/11.3 = 169$.

c) $L = \dfrac{\mu_0 N^2 A}{2(0.006 - x)}$, so $F = \dfrac{I^2}{2}\dfrac{dL}{dx} = \dfrac{\mu_0 A (NI)^2}{4(0.006-x)^2} = \dfrac{0.0230}{(0.006-x)^2}$ N, with $x$ in m.

d) At $x = 0$: $F = 640$ N. The weight is $50 \cdot 10 = 500$ N, so the magnet can lift the piece. The force grows while the gap closes, to 16 kN at the end.

## 11. 2015 MT-2
e) With infinite iron both characteristics are straight lines through the origin, $\Phi = \mathcal F/(R_1 + R_2)$. At $\mathcal F = 1910$ A:

- initial position: $\Phi = 1910/475\,000 = 4.02$ mWb
- final position: $\Phi = 1910/95\,000 = 20.1$ mWb

f) If the current stays constant during the motion, the work is the area between the two lines up to $\mathcal F = 1910$ A, a triangle:

$$\Delta W_{mech} = \tfrac12 \cdot 1910 \cdot (20.1 - 4.02)\cdot 10^{-3} = 15.4\ \mathrm{J}$$

Lifting 50 kg by 4.8 mm needs only 2.4 J. The rest is kinetic energy that is lost in the impact on the rubber.

## 12. 2015 MT-2: Φ-Ϝ Characteristics
The plot for e) and the shaded area for f). The numbers are explained in the notes of the previous slide.

- **Click 1:** the iron is ideal, so only the two gaps count. The final gap is five times smaller, and the flux is five times larger.
- **Click 2:** the operating point moves upwards along the red line, because the current stays at 11.3 A. The co-energy grows by the green triangle, and this is the mechanical work.

Check with the force of part c): integrate $F(x) = 0.0230/(0.006 - x)^2$ from 0 to 4.8 mm. The result is $0.0230\,(1/0.0012 - 1/0.006) = 15.3$ J, the same within rounding.

In reality the current does not stay constant during a fast movement. The true path lies between constant current and constant flux.

## 13. Solutions
The official solutions are on ODTUClass. Solve the questions first without them, and then compare the way, not only the numbers. For the force questions, always check two things: the direction (towards smaller reluctance) and the closed path of the flux.
