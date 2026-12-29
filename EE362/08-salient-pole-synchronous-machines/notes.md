## 2. Cylindrical Machine vs. Salient Pole
A salient pole sticks out from the rotor body, with its field coil wound around it. The air gap is short in front of a pole and long between two poles. The reluctance seen by a stator winding depends on where the poles stand, and so does its inductance:

$$L = \frac{N^2}{\mathcal{R}}$$

Low reluctance means high inductance. In a cylindrical rotor the field winding lies in slots and the gap is uniform, so the inductance does not depend on the position. Salient poles are cheaper to build with many poles and suit slow machines such as hydro generators. Fast turbo generators need the cylindrical rotor because of the centrifugal force.

## 3. Torque in Cylindrical Rotor, Cylindrical Stator
Coil 1 is on the stator and coil 2 on the rotor. Turning the rotor does not change the air gap, so the self inductances $L_{11}$ and $L_{22}$ are constant. Only the mutual inductance changes with the angle, for example $M = M_0\cos\theta$:

$$T = i_1i_2\frac{\partial M}{\partial\theta} = -i_1i_2M_0\sin\theta$$

The torque needs both currents. It tries to align the two magnetic axes, and it is zero when $\theta = 0$. This is the synchronous (or mutual) torque.

## 4. Torque in Salient Rotor, Cylindrical Stator
Now the self inductance of the stator coil depends on the rotor position. It is largest when the rotor points along the coil axis and repeats every half turn: $L_{11} = L_0 + L_2\cos 2\theta$. The second term of the torque is

$$\frac{1}{2}i_1^2\frac{\partial L_{11}}{\partial\theta} = -i_1^2L_2\sin 2\theta$$

This reluctance torque needs only the stator current. It pulls the iron into the position of smallest reluctance, whatever the direction of the current. $L_{22}$ stays constant, because the rotor coil always sees the same round stator. That is why no term with $i_2^2$ appears.

## 5. Torque in Multiply Excited Machines, live
Choose the machine type first: round, salient stator or salient rotor. Then turn the rotor and change the two currents.

- **Round / round:** both self inductances are flat lines and the torque is a pure sine of $\theta$.
- **Salient rotor:** $L_{11}$ varies with $2\theta$ and a second torque component appears.
- Set the rotor current $i_2$ to zero. In the round machine the torque vanishes. In the salient machine the reluctance torque remains.
- Reverse $i_1$: the mutual torque changes its sign, the reluctance torque does not, because it depends on $i_1^2$.

## 6. Cylindrical Rotor Synchronous Machine
The field winding lies in slots of a smooth steel cylinder, and wedges and retaining rings hold it against the centrifugal force. The gap is almost uniform, so the inductance is the same in every direction and one synchronous reactance $X_s$ is enough.

The torque is $T = T_{max}\sin\delta$ without a second term. Two-pole machines of this type turn at 3000 rpm at 50 Hz and are long and slim. The slots cause a very small saliency in reality, which we neglect.

## 7. SMPM: Surface Mount Permanent Magnet Motor
The magnets sit on the surface of a round rotor core. The magnet material has a permeability close to that of air ($\mu_r \approx 1.05$). For the stator field the magnets are therefore part of the air gap, and the gap looks equally long along the d axis and the q axis.

The result is $L_d \approx L_q$ and no reluctance torque, although the rotor does not look uniform. The d axis goes through the middle of a magnet. The q axis lies between two magnets, 45 mechanical degrees away in this four-pole machine, which is 90 electrical degrees.

## 8. Salient Pole Rotor Synchronous Machines
The photo shows a wound salient-pole rotor in the workshop. Each pole consists of an iron body, a wider pole shoe facing the gap and a coil around the body.

Two effects produce torque at the same time. The field current creates the synchronous torque, as in a cylindrical machine. The shape of the iron adds the reluctance torque. The rotor would develop some torque even with the field current switched off.

## 9. Motors With Saliency (has reluctance torque)
On the left the magnets are on the surface. On the right they are buried inside the rotor steel.

In the interior magnet rotor, flux along the d axis has to cross the magnets, which behave like air. Flux along the q axis finds a path through steel. So $L_q > L_d$, the opposite of a wound salient-pole rotor, and a reluctance torque appears. The steel also holds the magnets at high speed, and less magnet material is needed for the same torque.

The grey material is laminated silicon steel.

## 10. Motors With Saliency (has reluctance torque)
A synchronous reluctance rotor has no winding and no magnets in its basic form. Slots filled with air, the flux barriers, guide the flux.

- **d axis:** flux runs in the steel segments between the barriers, so the reluctance is low.
- **q axis:** flux has to cross all barriers, so the reluctance is high.

The larger the ratio $L_d/L_q$, the larger the torque. There are no currents in the rotor, so the rotor copper loss of an induction motor disappears. The weak point is the power factor. Small magnets in the barriers, shown on the right half, improve power factor and torque.

The slide uses the letters SRM, which many books reserve for the switched reluctance motor. The usual short name for this machine is SynRM.

## 11. Motors With Saliency (has reluctance torque)
The rotors of these hybrid and electric cars all have magnets inside the steel, often in V shapes or in several layers. The designers use both torque components. With a current angle between the d and q axis, the magnet torque and the reluctance torque add up.

There is a second reason. At high speed the magnet voltage would exceed the battery voltage. A negative d-axis current weakens the field, and in a salient machine this current also contributes to the reluctance torque. The car keeps its power over a wide speed range.

## 12. Motors With Saliency (has reluctance torque)
Compare the magnet arrangements of the BMW, Nissan, Bolt and Model 3 rotors. All are interior magnet machines with openings in the lamination that act as flux barriers. The differences are in the number of layers, the angle of the V and the amount of magnet material.

The coloured pictures come from field calculations. They show the flux density, and with them the designers choose the barrier shape so that the steel saturates in the thin bridges but not in the main path.

## 13. Salient Pole Synchronous Motor
This car motor has a wound rotor. You can see the copper coils of the salient poles at the front of the rotor. A field current through slip rings or a similar system replaces the permanent magnets.

The advantages are the absence of rare earth magnets and a field that can be adjusted: strong for starting, weak for high speed and motorway cruising. The price is the copper loss in the rotor and the system that feeds the current.

## 14. D-Q Axis
The rotor carries its own coordinate system. The d axis points along the pole, in the direction of the field flux. The q axis lies $90°$ (electrical) behind it for the rotation shown. The dashed lines are the negative directions of the axes.

The axes $a$, $b$ and $c$ belong to the stator phases and stand still. $\theta$ is the angle from the $a$ axis to the d axis, and it grows as the rotor turns. In this two-pole machine mechanical and electrical angles are equal.

## 15. D-Q Axis
**Direct axis (d):** the axis of the rotor pole. The gap is short, the reluctance is small and the inductance $L_d$ is large in a wound salient-pole machine.

**Quadrature axis (q):** between the poles, 90 electrical degrees away. The gap is long, and $L_q$ is small.

Any stator field can be split into a d and a q component. Each component always meets the same gap, because the axes turn with the rotor. This turns a problem with position dependent inductances into two simple problems with constant ones.

## 16. D-Q Axis
Follow the two flux paths. The red flux enters the rotor at the pole, runs through iron and crosses only two short gaps. The green flux crosses the rotor sideways and has to pass the wide air spaces next to the poles.

The same magnetomotive force gives much more flux along the d axis. The rotor always tries to turn so that the flux gets the easy path. If the stator field is at an angle to the d axis, this is the source of the reluctance torque.

## 17. Reluctance Torque, live
A bar of iron turns in the gap of a magnet with a single coil. Turn the rotor and watch the inductance and the torque.

- $L$ is largest when the rotor is aligned with the poles.
- The torque is $\frac{1}{2}i^2\,dL/d\theta$. It is zero at the maximum and at the minimum of $L$. The aligned position is stable, the crosswise position is not.
- Choose the round rotor with the button *Rotor shape*: $L$ becomes constant and the torque disappears.
- With a constant current the average torque over a full turn is zero. To keep the rotor turning, the current has to be switched or alternating in step with the rotor.

## 18. D-Q Axis
Both rotors have four poles, so the angle between d and q axis is 45 mechanical degrees, equal to 90 electrical degrees.

**(a)** Flux barrier rotor: the steel strips lead the flux along the d axis, and the barriers block the q axis. The rotor surface is round and smooth.

**(b)** Simple salient rotor: the material between the poles is removed. The ratio $L_d/L_q$ is lower than in (a), because the q-axis flux spreads through the large openings and into the sides of the poles.

## 19. D-Q Axis
The reactances follow the inductances. The d axis has the short gap, so its reactance is larger.

$X_d$ and $X_q$ both contain the same leakage reactance. They differ in the armature reaction part. A typical value of $X_q$ is 0.6 to 0.7 of $X_d$ for a wound salient-pole machine. For the cylindrical rotor both are equal, and the theory falls back to the single $X_s$.

Be careful with permanent magnet machines: with buried magnets the d axis goes through the magnet and $X_d < X_q$.

**The figure** turns the stator field around the rotor. When the field points along the poles, its flux crosses only two short gaps and the inductance has its largest value $L_d$. A quarter turn later the field has to cross the wide gaps, and the inductance falls to $L_q$. In between it follows

$$L = \frac{L_d + L_q}{2} + \frac{L_d - L_q}{2}\cos 2\theta$$

Two periods fit into one electrical turn, because north and south poles are equal for the iron. The curve is drawn for $L_q = 0.65\,L_d$. In steady state the field and the rotor turn together, so the angle stays constant. A cylindrical rotor gives a horizontal line. It is drawn at an arbitrary height.

## 20. The Slip Test: measuring Xd and Xq
The two reactances can be seen on an oscilloscope. The stator gets a balanced voltage well below the rated value, and another motor drives the rotor at a speed a little different from synchronous speed. The field winding stays open, so $E_f = 0$ and the stator current is limited by the reactance only.

**Click 1:** the stator field turns with synchronous speed, the rotor a little slower or faster. The poles come into line with the field and out of line again, twice per slip period.

**Click 2:** in line with the d axis the reactance is $X_d$, the largest value, and the current is smallest. A quarter slip period later the reactance is $X_q$ and the current is largest.

The waveform is calculated for $X_q = 0.65\,X_d$, 5 % slip and no resistance. The slip in a real test is below 1 %, so that the currents induced in the damper bars stay small. With a large slip these currents would weaken the difference, and the measured $X_d$ would be too small. The voltage has to be low, because without excitation the reluctance torque could pull the rotor into synchronism.

## 21. Phasor Diagram in a Salient Pole Machine
One reactance is not enough, because the armature field meets a different gap in each axis. The solution is to split the current.

- $\vec{I}_d$ lies along the field flux. It strengthens or weakens the main field. Its drop uses $X_d$.
- $\vec{I}_q$ is perpendicular to the flux and in phase with $\vec{E}_f$. It carries the active power of $E_f$. Its drop uses $X_q$.

$\vec{E}_f$ is $90°$ away from the flux, because the induced voltage is the derivative of the flux linkage, and a derivative means a factor $j\omega$. So the direction of $\vec{E}_f$ is the q axis in the phasor diagram. For a generator without resistance:

$$\vec{E}_f = \vec{V}_t + jX_d\vec{I}_d + jX_q\vec{I}_q$$

**The figure** puts $\vec{E}_f$ on the horizontal q axis. The field flux $\phi_f$ and the d axis are $90°$ behind it. $I_a$ lags $V_t$ by $\theta$, and $V_t$ lags $E_f$ by $\delta$, so the current is $\delta + \theta$ behind $E_f$. This gives $I_d = I_a\sin(\delta + \theta)$ and $I_q = I_a\cos(\delta + \theta)$.

All phasor diagrams of the next slides use the same operating point: $V_t = 1$, $X_d = 1$, $X_q = 0.6$ and $I_a = 0.8$ per unit at $25°$ lagging. It follows that $\delta = 19.9°$, $I_d = 0.565$, $I_q = 0.567$ and $E_f = 1.505$.

## 22. Phasor Diagram in a Salient Pole Machine (Generating)
In this figure $E_t$ is the terminal voltage and $E_o$ is the voltage induced by the field.

1. Start with $E_t$ from $O$ to $A$ and the current $I$, lagging by $\varphi$.
2. $I_q$ lies along $E_o$ and $I_d$ perpendicular to it. Together they give $I$.
3. The drop $jI_dX_d$ is $90°$ ahead of $I_d$, so it runs parallel to $E_o$, from $A$ to $H$.
4. The drop $jI_qX_q$ is $90°$ ahead of $I_q$, perpendicular to $E_o$, from $H$ to $G$.

A difficulty: to split $I$ you need the direction of $E_o$, which you do not know yet. The way out is the helper phasor $\vec{E}_t + jX_q\vec{I}$. It has the same direction as $\vec{E}_o$, only a different length. Its angle is $\delta$.

## 23. Phasor Diagram in a Salient Pole Machine (Motoring)
For the motor the current goes in and the drops are added to $E_f$ to reach the terminal voltage:

$$\vec{V}_s = \vec{E}_f + jX_d\vec{I}_d + jX_q\vec{I}_q$$

$E_f$ is drawn horizontally. $V_s$ leads it by $\delta$, because the motor receives power. $I_q$ is in phase with $E_f$, and $I_d$ points down.

Three angles appear: $\delta$ between $E_f$ and $V_s$, $\theta$ between $V_s$ and the current $I_s$ (the power factor angle), and $\varphi$ between $E_f$ and $I_s$. Here $\theta = \delta + \varphi$. The current lags $V_s$, so this motor is under-excited, and $I_d$ strengthens the weak field.

## 24. Phasor Diagram in a Salient Pole Machine
Project everything on the direction of $E_f$ (generator, $R_a$ neglected). $V_t$ contributes $V_t\cos\delta$, the drop $X_dI_d$ lies along this direction, and the drop $X_qI_q$ is perpendicular and contributes nothing.

$$|E_f| = V_t\cos\delta + X_dI_d$$

$I_d$ acts along the axis of the field winding, so it has to be compensated by the field current. It is the current that belongs to reactive power and excitation.

**The figure** shows this projection. Check with the numbers: $1\cdot\cos 19.9° + 1\cdot 0.565 = 0.940 + 0.565 = 1.505$.

## 25. Phasor Diagram in a Salient Pole Machine
Now project on the direction perpendicular to $E_f$. $E_f$ has no component there, so the component of $V_t$ must equal the drop of $I_q$:

$$V_t\sin\delta = X_qI_q$$

More active power needs more $I_q$ and therefore a larger $\delta$. With the current angle known, the load angle follows directly:

$$\tan\delta = \frac{X_qI_a\cos\theta}{V_t + X_qI_a\sin\theta}$$

Here $\theta$ is positive for a lagging generator current. The example at the end uses this formula.

**The figure** marks both sides of the equation in orange. The check is $1\cdot\sin 19.9° = 0.340$ and $0.6\cdot 0.567 = 0.340$. The next slide derives the formula for $\tan\delta$.

## 26. Finding the Load Angle
This slide solves the practical problem of every salient pole calculation. You know $V_t$, $I_a$ and $\theta$, but the d and q axes are unknown until you have $\delta$.

**Click 1:** the drop on $I_d$ is written with $X_q$ first, and the missing part $j(X_d - X_q)\vec{I}_d$ is added again. Since $\vec{I}_d + \vec{I}_q = \vec{I}_a$, the first part contains only known quantities.

**Click 2:** $\vec{I}_d$ is perpendicular to the q axis, and the factor $j$ turns it onto the q axis. $\vec{E}_f$ is also on the q axis, so $\vec{E}_Q$ must be there as well. It is shorter than $\vec{E}_f$, but it has the right direction.

**Click 3:** the height of the tip of $\vec{E}_Q$ is $X_qI_a\cos\theta$, and its horizontal position is $V_t + X_qI_a\sin\theta$. The ratio is $\tan\delta$. $\theta$ is positive for a lagging generator current.

**Numbers:** $\tan\delta = 0.6\cdot 0.8\cos 25°/(1 + 0.6\cdot 0.8\sin 25°) = 0.435/1.203$, so $\delta = 19.9°$.

For a round rotor $X_d = X_q$ and the orange part disappears. $\vec{E}_Q$ is then $\vec{E}_f$ itself.

## 27. Phasor Diagram in a Salient Pole Machine
The figure includes the armature resistance. $\hat{E}_{af}$ is on the quadrature axis and drawn horizontally. $\hat{V}_a$ lags it by $\delta$, and the current $\hat{I}_a$ lags $\hat{V}_a$ by $\phi$.

From the tip of $\hat{V}_a$ add three drops: $\hat{I}_aR_a$ parallel to the current, $j\hat{I}_dX_d$ parallel to the quadrature axis, and $j\hat{I}_qX_q$ parallel to the direct axis. You arrive at the tip of $\hat{E}_{af}$.

The resistance drop is drawn large for clarity. In a real machine of some size it is hardly visible.

## 28. Phasor Diagram in a Salient Pole Machine
Project the diagram with resistance on both axes. The drop $R_a\vec{I}_a$ has the component $R_aI_q$ along $E_f$ and the component $R_aI_d$ perpendicular to it.

- Along $E_f$: $|E_f| = V_t\cos\delta + X_dI_d + R_aI_q$
- Perpendicular: $V_t\sin\delta + R_aI_d = X_qI_q$

Set $R_a = 0$ and you get the two equations of the previous slides. The helper phasor becomes $\vec{V}_t + (R_a + jX_q)\vec{I}_a$. For a motor the signs of all drops change.

The diagram of the previous slide is repeated here, so that you can follow the projections. In it $\hat{E}_{af}$ is $E_f$ and $\hat{V}_a$ is $V_t$.

## 29. Power in Salient Pole Machines
We want the power as a function of $V_t$, $E_f$ and $\delta$ only. So the current and the angle $\theta$ have to go.

**Click 1:** $I_a\cos\theta$ is the projection of the current on $V_t$. The projection of a sum is the sum of the projections. $I_q$ makes the angle $\delta$ with $V_t$ and contributes $I_q\cos\delta$. $I_d$ makes the angle $90° - \delta$ and contributes $I_d\sin\delta$.

**Click 2:** multiply by $3V_t$. The next slide replaces the two currents.

**The figure** draws $I_d$ from the tip of $I_q$, so that both end at the tip of $I_a$. The two projections on $V_t$ add up to $I_a\cos\theta$. For the operating point of these slides: $0.567\cos 19.9° + 0.565\sin 19.9° = 0.533 + 0.192 = 0.725$, equal to $0.8\cos 25°$.

## 30. Power in Salient Pole Machines
Take the two projection equations and solve each for its current.

- From the perpendicular direction: $I_q = V_t\sin\delta/X_q$
- From the direction of $E_f$: $I_d = (E_f - V_t\cos\delta)/X_d$

Each current needs only one reactance. This is the benefit of the d-q components. If $E_f$ is smaller than $V_t\cos\delta$, $I_d$ is negative, which means that the armature current helps to magnetize the machine.

The figures repeat the two projections: on the left the one that gives $I_q$, on the right the one that gives $I_d$.

## 31. Power in Salient Pole Machines: derivation
**Click 1:** the term with $E_f$ stays alone. The other two contain $V_t^2\sin\delta\cos\delta$, once with $-1/X_d$ and once with $+1/X_q$. The difference of the two fractions is $(X_d - X_q)/(X_dX_q)$, which is the form on the next slide.

**The figure** shows what this step means. The black curve is the total power, and it is the same in both diagrams. Above it is the sum of the powers of the two current components. Below the same total is cut into a part that needs the field and a part that comes from the shape of the rotor. The coloured column marks the operating point at $19.9°$. Only the cut inside the column changes.

**Click 2:** a formula should pass its limiting cases. Without saliency the second bracket is zero and $P = 3V_tE_f\sin\delta/X_s$ remains. Without field current only the second term remains. It repeats after $180°$, because a rotor without excitation has no north and south pole.

**Click 3:** the numbers belong to the operating point of the phasor diagrams. The per-unit formula has no factor 3. About 30 % of the power is reluctance power in this example, although the machine is over-excited.

The resistance is neglected, so the power at the terminals equals the power that crosses the air gap. Divide by $\omega_s$ to get the torque.

## 32. Power in Salient Pole Machines
The two terms have different causes. The figure shows a rotor for each of them, at the same load angle of $40°$. $\Phi_R$ is the field in the air gap, and the values are for $E_f = 1.3$, $X_d = 1$ and $X_q = 0.6$ per unit.

- **First term, click 1:** the field current makes the rotor a magnet with N and S. The field pulls its north pole into line. The power follows $\sin\delta$ and is proportional to $E_f$. This is the same as in the cylindrical machine, with $X_d$ for $X_s$.
- **Second term, click 2:** there is no field current, but the iron of the rotor still wants to stand along the field. The power follows $\sin 2\delta$: it is largest at $45°$ and zero at $90°$, where both directions are equal. It depends on $V_t^2$ and on the difference $X_d - X_q$, so it vanishes for a round rotor.

In both pictures the torque $T$ turns the rotor back towards the field. A salient machine that loses its excitation can therefore stay in step at light load.

## 33. Power in Salient Pole Machines
The blue curve is the field term and has its peak at $90°$. The orange curve is the reluctance term. It has twice the frequency, its peak is at $45°$, and it is zero at $90°$. The red curve is the sum.

Two effects of saliency are visible. The maximum is higher and comes earlier, below $90°$. And the curve is steeper around zero, so the machine is stiffer: the same load change needs a smaller change of angle.

The names in the figure are $E_{af}$ for the field voltage, $V_{EQ}$ for the voltage of the external system, and the index T for total reactances that include the external system.

## 34. Power in Salient Pole Machines, live
The load angle swings and the three points show the two parts and their sum. On the left is the phasor diagram for the same instant, with the rotating d and q axes.

- Set $X_q/X_d = 1$: the orange curve disappears and the maximum moves to $90°$.
- Set $E_f = 0$: only the reluctance power remains, with a maximum at $45°$.
- Lower $X_q/X_d$: the maximum grows and moves to a smaller angle.

Check the rule with the start values $E_f = 1.3$, $X_d = 1$, $X_q = 0.6$: at $\delta = 45°$ the parts are $1.3\sin 45° = 0.92$ and $0.33\sin 90° = 0.33$.

## 35. The Largest Power and the Stiffness
$P_r = \frac{V_t^2}{2}\left(\frac{1}{X_q} - \frac{1}{X_d}\right)$ is the amplitude of the reluctance term. With $X_d = 1$ and $X_q = 0.6$ it is 0.333.

**Click 1:** at the pull-out point the slope is zero. With $\cos 2\delta = 2\cos^2\delta - 1$ the condition becomes a quadratic equation:

$$4P_r\cos^2\delta + \frac{V_tE_f}{X_d}\cos\delta - 2P_r = 0$$

**Click 2:** the positive solution is $\cos\delta = 0.371$, so $\delta = 68.2°$, and $P = 1.207 + 0.230 = 1.437$.

**Click 3:** the slope is called the synchronizing power. It is the spring constant between rotor and grid. Near $\delta = 0$ it is $V_tE_f/X_d + 2P_r$. A stiffer spring means a smaller load angle for the same power and a faster swing after a disturbance. The dashed lines are the slopes at zero.

The gain is large when the excitation is small. A machine with $E_f = 0$ still has a stiffness of 0.67 and can carry up to 0.33 pu.

## 36. Example
The terminal voltage is missing on the slide, and the answer depends on it. For numbers we assume 400 V line to line, so $V_t \approx 230$ V per phase. $X_d = 10\ \Omega$, $X_q = 6.5\ \Omega$, $I_a = 10$ A at $20°$ lagging.

**a) Load angle:** $\tan\delta = \dfrac{6.5\cdot 10\cos 20°}{230 + 6.5\cdot 10\sin 20°} = \dfrac{61.1}{252.2}$, so $\delta = 13.6°$.

**b) Current components:** the angle between $E_f$ and the current is $\delta + \theta = 33.6°$. $I_d = 10\sin 33.6° = 5.54$ A and $I_q = 10\cos 33.6° = 8.33$ A.

**c)** $E_f = 230\cos 13.6° + 10\cdot 5.54 = 278.9$ V per phase.

Check with the power: $3\cdot 230\cdot 10\cos 20° = 6484$ W, and the formula with both terms gives the same value. Never use $X_d$ in step a).
