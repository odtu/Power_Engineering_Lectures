## 2. Review
Each coloured curve is the MMF of one phase around the air gap. It stays in place and only changes its height. The black sum keeps its height of $\tfrac32F_m$ and travels. The horizontal axis is the angle around the air gap, and each frame is one instant.

This travelling wave is the starting point for all ac machines: $F = \tfrac32F_m\cos(\theta-\omega t)$.

## 3. Review
At the left, the three phase vectors are placed one after the other. Each keeps its own direction and changes only in length and sign. The black resultant always ends on the circle of radius 1.5.

At the right are the three currents against time. When the red current is at its maximum, the resultant points along the axis of phase A. One period of the current is one turn of the field in a two-pole machine.

## 4. Fundamental Idea of all AC Machines
The rotor behaves like a magnet in the field of the stator: it tries to align with the rotating MMF, because the aligned position has the lowest magnetic energy at constant flux. The field keeps moving, so the rotor follows.

The angle between rotor and field gives the torque. A synchronous rotor follows at the same speed with a constant angle. An induction rotor must be slower than the field, because it needs a relative speed to have currents induced in it.

## 5. Synchronous Machines
The generators in thermal, nuclear and hydro power plants are synchronous machines, so they supply most of the electrical energy. The figure of 90 % is a round number, and the share of solar and wind converters is growing.

In electric cars, permanent magnets replace the rotor winding. The rotor then has no excitation losses, which gives high efficiency and high torque for its size. The field of the magnets cannot be switched off, so at high speed the stator current must weaken it.

## 6. Synchronous Machines
The armature is the winding in which the voltage is induced and which carries the main power. In a synchronous machine it is on the stator, so the large current needs no sliding contact.

Click 1: the rotor carries the field winding with direct current. The rotor field stands still relative to the rotor and rotates with it. A rotor with permanent magnets works in the same way with a constant field current.

"Moves the carrot" refers to the rotating MMF of the stator.

The figure shows both rotors in the same stator, with two poles and two slots per pole and phase. The colours mark the three phases, and dot and cross mark the positive current direction. In both rotors the direct current comes out of the page on the left and goes in on the right, so the north pole is at the top. The salient rotor has a long gap at the sides.

## 7. Synchronous Machines: Rotor
Direct current turns the rotor into an electromagnet with fixed north and south poles. The copper-coloured rings at the end of the shaft are the slip rings. Two are needed: one for the current into the rotor and one for the way back. Carbon brushes slide on them.

The excitation power is only a small part of the rated power, so brushes are acceptable. Large machines often use a brushless exciter: a small ac generator on the same shaft with rotating rectifiers feeds the field winding.

## 8. Theory of Operation
The machine has three stator windings A, B, C displaced by $120^\circ$ and a two-pole rotor with direct current $I_f$. The current enters at the top right and crosses the front from right to left. Its field points down, so the north pole is at the bottom.

If three-phase currents are supplied to the stator, they create a rotating MMF. If instead the rotor is turned, the same windings deliver three voltages with $120^\circ$ between them, as the graph shows. The rotor turns anticlockwise and passes A, B, C in this order.

## 9. Theory of Operation
The stator coils are switched on one pair after the other, so the stator field jumps in steps of the coil pitch. Red and green mark opposite polarity. Unlike poles attract, so the rotor follows each jump.

Averaged over time, stator field and rotor have the same speed. This is synchronous operation. Concentrated winding means that each coil sits around one tooth. It is simple and has short end windings, but its field is not sinusoidal.

## 10. Theory of Operation
The same principle with visible stator teeth. Only the teeth with colour carry current at this moment. The controller must know the rotor position, usually from Hall sensors, and switches to the next coils before the rotor is aligned.

Two rules follow. If the switching stopped, the rotor would align and the torque would vanish. If the switching ran too fast for the load, the rotor would lose the field and stop.

## 11. Theory of Operation
Now all coils carry current at the same time, and the shades of colour show how the MMF varies smoothly around the stator. With sinusoidal currents the pattern turns evenly instead of jumping.

A field with constant size and speed gives a torque without ripple, less noise and lower rotor losses. This is the ideal of all ac machines and the reason for distributed windings.

## 12. Theory of Operation
Three coil pairs A, B, C are fed from a three-phase supply. At each instant the arrows in the centre show the MMF of the individual phases, and the sum turns.

The current direction determines the direction of each arrow by the right-hand rule. If a phase current becomes negative, its arrow points the other way along the same axis. The picture carries the title "induction motor", but the stator of a synchronous machine produces its field in the same way.

## 13. Stator of AC Machines
The simplest three-phase stator: two poles, six slots, one coil per phase. The four parts show the same instant $t_1$.

- (a) Phase U is at its positive maximum: into the page at U1, out at U2. V and W are at $-\tfrac12$, so their current enters at V2 and W2. Slots 6, 1, 2 together carry current into the page and 3, 4, 5 out of it. The flux encircles these two groups and crosses the bore from right to left.
- (b) The winding cut open and laid flat. Each coil spans three slots, which is one pole pitch.
- (c) The coils in space with their end connections at the back.
- (d) The currents, with $t_1$ at the peak of U.

## 14. MMF from three phase
Go around the air gap with the angle $\alpha$ and change the MMF at every slot by the current in that slot. At $t_1$ slot 1 carries the full current and slots 2 and 6 half of it, so the steps at slot 1 are twice as high.

The result is a staircase with six steps per turn. The grey line is its fundamental, with the height $3/\pi = 0.955$ of the highest step.

Compare with the previous slide: the flux points to the left, which is $\alpha=180^\circ$, and there the MMF has its maximum. With more slots per pole and phase, the steps become smaller and the curve approaches a sine wave.

## 15. MMF of a Distributed Winding, live
Start with $q=1$, the winding of the last two slides, and raise the number of slots per pole and phase. The steps become finer and the black curve follows the red fundamental more closely.

The price is a small loss: the coils of one phase no longer lie at the same place, so their MMFs add as vectors. The distribution factor is $k_d = \sin 30^\circ/(q\sin(30^\circ/q))$, for example 0.966 for $q=2$ and 0.960 for $q=3$.

With "phase a only" the staircase pulsates in its place. With three phases it travels, and it changes its shape a little on the way.

## 16. Distributed Winding: Winding Factor
The number of slots per pole and phase is $q$. The slot angle in electrical degrees is $\alpha = 180^\circ/(3q)$.

- Click 1, distribution factor: a rotating field reaches the slots one after the other, so the voltages of the coils are shifted by $\alpha$. Placed head to tail they lie on a circle. One phasor is a chord of the angle $\alpha$, the sum is a chord of the angle $q\alpha$. A chord has the length $2R\sin(\text{angle}/2)$, and the ratio of the two gives the formula.
- Click 2, pitch factor: the two sides of a full-pitch coil lie $180^\circ$ apart and their voltages add directly. If the coil spans only $\beta$, the voltages are shifted by $180^\circ-\beta$. The sum is $2e\cos\frac{180^\circ-\beta}{2} = 2e\sin(\beta/2)$.
- Click 3: both effects multiply.
- Click 4: $q=3$ and a coil that spans 8 of 9 slots. $\sin30^\circ/(3\sin10^\circ) = 0.960$ and $\sin80^\circ = 0.985$.

$N$ turns in this winding act like $k_wN$ concentrated turns. The same factor holds for the MMF, because the MMFs of the coils add in the same way. The question is answered on the next slide: the harmonics lose much more than the fundamental. A shorter coil also saves copper in the end windings.

## 17. Winding Factor and Harmonics
Harmonic $n$ of the field has $n$ times as many poles. An angle of $20^\circ$ for the fundamental is $100^\circ$ for the fifth harmonic, so the voltages or MMFs of the coils point in very different directions and nearly cancel.

- Click 1: the rectangular wave of one coil has the harmonics $1/n$. The winding factor multiplies them. For $q=3$ and pitch 8/9 the factors are 0.945 for the fundamental, 0.140 for the fifth and 0.061 for the seventh.
- Click 2: with three phases, the shift in space is $n\cdot120^\circ$ and the shift in time stays $120^\circ$. For $n = 3, 9$ the three phases are equal in space, and the balanced currents add to zero. For $n=5$ the shift $600^\circ$ equals $-120^\circ$: the wave rotates backward. For $n=7$ it is $+120^\circ$: forward. The speed is $\omega/n$, because the pattern must move by only one of its own short wavelengths per period.
- Click 3: $0.140/(5\cdot0.945) = 3.0\ \%$ instead of 20 %. The loss of the fundamental is 5.5 %.

The upper graph shows the exact staircases at the instant when the current of phase a has its maximum, scaled to equal fundamentals. The dashed line is the fundamental.

Not all harmonics can be removed. The slot harmonics $n = 6q\pm1$, here 17 and 19, have the same winding factor as the fundamental. Skewed slots help against them.

## 18. Distributed Winding Manufacturing
In the videos, look for the slot insulation, the way the coils are inserted, the end windings that connect the coil sides outside the core, and the impregnation with resin. The end windings produce no torque, but they add resistance and leakage reactance.

EE568 treats the design of electrical machines in more depth.

## 19. Synchronous Machines: Rotor
Both machines have the same type of stator. The difference is the rotor.

- Left, cylindrical rotor: the field winding lies in slots in a round solid steel body. The air gap is the same everywhere.
- Right, salient pole rotor: each pole is a projecting body with a concentrated coil. The gap is short under the poles and long between them.

The dashed flux lines leave a north pole, cross the gap, run through the stator back iron and return through the neighbouring south poles.

## 20. Cylindrical Rotor vs Salient Pole Rotor
The salient rotor (a) has four separate poles with pole shoes fixed to the rotor body. It has a large diameter and a short length. The cylindrical rotor (b) has its winding in slots along a long, slim cylinder. The part without slots is the pole.

Centrifugal force decides the shape. At 3000 rpm, projecting poles could not be held safely, so high-speed machines need the smooth cylinder with metal wedges closing the slots and strong rings over the end windings.

## 21. Cylindrical Rotor Synchronous Machines
The rotor is round, so the stator winding sees the same air gap at every angle. Its self inductance is constant, $dL/d\theta = 0$, and there is no reluctance torque.

The mutual inductance between stator and rotor varies as $M = M_{max}\cos\theta$. The torque is $i_1i_2\,dM/d\theta$, as in the machine with round rotor and round stator in the lecture on multiply excited systems. The slots change the inductance only slightly.

## 22. Cylindrical Rotor Synchronous Machines
Steam and gas turbines are efficient at high speed. At 50 Hz a two-pole generator turns at 3000 rpm and a four-pole one at 1500 rpm. Four poles are common in large nuclear units.

The diameter is limited by the centrifugal force, so more power requires a longer machine. The yellow body in the picture is the generator, and the turbine is on the same shaft.

## 23. Salient Pole Rotor Synchronous Machines
The gap is short at the pole centre (direct axis, d) and long between the poles (quadrature axis, q). The inductance of the stator therefore depends on the rotor position.

There are two torque components:

- Synchronous torque between rotor field and stator field, proportional to $\sin\delta$.
- Reluctance torque from the shape of the rotor, proportional to $\sin2\delta$. It remains even without field current.

This leads to two reactances $X_d > X_q$ in a later lecture.

## 24. Salient Pole Rotor Synchronous Machines
Water turbines turn slowly, often below 200 rpm, and the frequency must still be 50 Hz. Slow rotation needs many poles, and many poles need a large circumference. The machine becomes a wide, short ring.

Example: 50 Hz at 100 rpm requires $p = 120\cdot50/100 = 60$ poles. At this speed the centrifugal force is moderate, so projecting poles are possible, and they are easier to build.

## 25. Synchronous Machines are usually big machines
Click 1: in a direct-drive wind turbine the generator is on the same shaft as the blades, without a gearbox. The speed is only some 10 to 15 rpm.

Power is torque times speed, so at low speed the torque is enormous. The size of a machine follows its torque, not its power. This is the reason for the very large diameter. Permanent magnets avoid excitation losses and allow many small poles.

## 26. Synchronous Machines are usually big machines
At 50 Hz, 3000 rpm is the highest possible synchronous speed, because no machine can have fewer than two poles. High speed means low torque for a given power, so a turbo generator is slim compared with a hydro generator of the same rating.

Compare the torque of a 500 MW set: $500\cdot10^6/314.2 = 1.6$ MNm at 3000 rpm. The same power at 91 rpm needs about 52 MNm.

## 27. Very Big
Click 1: a gearless wind generator at 12 rpm. The people in front of it show the scale. At 12 rpm, a direct connection to a 50 Hz grid would need $120\cdot50/12 = 500$ poles.

Wind turbines therefore use a power electronic converter between the generator and the grid. The generator frequency can then be low and variable, and the turbine can change its speed with the wind.

## 28. Very Very Big
An orchestra plays inside the stator of one generator. 20 units of 700 MW give 14 GW in total. The dam is on the border of Brazil and Paraguay.

The stator is this wide because the machine is slow: many poles need a long circumference, and the large torque needs a large radius.

## 29. Very Very Big: 700 MW Synchronous Generator
The speed gives the number of poles. At 50 Hz, 66 poles give $6000/66 = 90.9$ rpm, which matches the 91 rpm on the slide.

The rotor surface moves with $\pi\cdot16\cdot90.9/60 = 76$ m/s, about 270 km/h, although the shaft seems slow. The torque at 700 MW is $700\cdot10^6/9.52 = 73.5$ MNm.

## 30. Even Bigger: Three Gorges Dam, China
Click 1: 22.5 GW is the installed power. The energy per year depends on the water, and the comparison with Turkey's consumption refers to energy.

The reservoir lifts a large mass of water above the earlier river level. This raises the moment of inertia of the earth a little. Angular momentum $J\omega$ is conserved, so $\omega$ falls and the day becomes longer by about 0.06 microseconds.

## 31. Assume the stator is not excited, only the rotor is excited with DC.
The rotor turns with constant dc excitation and the stator terminals are open. Each stator coil sees a flux linkage that changes with the rotor position. If the air gap flux density is sinusoidal around the circumference, then $\lambda = \lambda_m\cos\omega t$ and the voltage $e = d\lambda/dt$ is also sinusoidal.

Click 1: three coils displaced by $120^\circ$ give three equal voltages displaced by $120^\circ$ in time. If the flux density were rectangular, the voltage of one full-pitch conductor would be rectangular too. Pole shoes are shaped and windings distributed to get a sine wave.

## 32. i.e. the machine is working as a generator (no-load)
Click 1: when the north pole passes conductor a at the top, the voltage of phase a has its maximum, because the conductor lies in the largest flux density. The marks change between dot and cross with the direction of the voltage.

The rotor passes the phases in the order a, b, c, which gives the phase sequence. The stator carries no current, so there is no electrical torque except for losses. The prime mover only covers friction and iron losses.

## 33. Induced Voltage Magnitude Proportional to?
Click 1: the rms phase voltage is $E_f = 4.44\,f\,N k_w\Phi$. The flux $\Phi$ is proportional to the field current as long as the iron is not saturated, so $E_f \propto I_f\cdot f$.

Click 2: the graph shows the voltage at constant speed and open terminals.

- At $I_f=0$ a small voltage remains because of the residual magnetism.
- In the linear region the air gap determines the flux. The dashed air-gap line continues this part.
- At high $I_f$ the iron saturates, and more current gives little more voltage.

Rated voltage usually lies near the knee.

## 34. Induced Voltage Magnitude: Derivation
- Start: the flux density of the rotor is a sine wave around the air gap with the peak $B_m$. The mean value of a half sine is $2/\pi$ of the peak, and the area of one pole is $\tau l$ with the pole pitch $\tau = \pi D/p$.
- Click 1: at $t=0$ the pole is centred on the coil, and the coil links the whole flux $\Phi$. The wave moves, and the linkage changes as a cosine. $N$ is the number of turns in series per phase. $k_w$ takes account of the distribution of the coils.
- Click 2: the derivative gives the factor $\omega$. The voltage is zero when the linkage is largest. The sign belongs to the generator direction, $e = -d\lambda/dt$.
- Click 3: rms value of a sine. It is the same formula as for a transformer, with $k_w$ added. In a transformer the flux pulsates, here it moves.
- Click 4: $\Phi = 2\cdot1\cdot1.2\cdot6/2 = 7.2$ Wb and $E_f = 4.44\cdot50\cdot8\cdot7.2 = 12.8$ kV. These are typical dimensions of a 500 MVA turbo generator. It needs only about 9 turns in series per phase.

This is the reason for the proportionality of the previous slide: $f$ comes from the derivative, and $\Phi$ is proportional to $I_f$ as long as the iron does not saturate.

## 35. Open-Circuit Curve: Why Does It Bend?
The curve is calculated for the generator of the previous slide with a gap of 100 mm. Ampère's law along one flux line through half of the magnetic circuit gives the MMF per pole.

- Click 1: at 1 T the gap needs $B g/\mu_0 = 0.1/(4\pi10^{-7}) = 79.6$ kA. This part is proportional to the voltage and gives the air-gap line. The iron part follows the magnetization curve of the steel. The teeth saturate first, because the slots leave them little width and they carry about 1.7 times the flux density of the gap.
- Click 2: at 1.0 per unit the teeth reach 1.7 T and need 3.8 kA. At 1.2 per unit they reach 2.04 T and need 18.7 kA.
- Click 3: together 83.4 kA and 114.2 kA, which is a ratio of 1.37. The copper loss of the field winding grows with the square, by 87 %.

This is why a machine is normally used near the knee: below it the iron is not used well, above it the excitation becomes expensive. Residual magnetism is left out here.

Assumptions: 1.5 m of steel path with 1.7 times the gap flux density everywhere, steel curve $H = 100B+20B^9$ in A/m. A real design calculates teeth, stator yoke and rotor separately.

## 36. Mechanical Rotation Frequency vs. Electrical Frequency
Click 1: the left machine has two poles. One turn of the rotor moves one north and one south pole past the coil, which gives one period of voltage. The right machine has four poles, so one turn gives two periods.

The lower scale shows this: at $\theta_m = 2\pi$ the electrical angle is $2\pi$ on the left and $4\pi$ on the right. In the four-pole machine, a coil spans only $90^\circ$ mechanical, which is $180^\circ$ electrical. In both machines the current directions of the field winding define the poles by the right-hand rule.

## 37. Poles, Speed and Frequency, live
Try three settings that all give 50 Hz: 2 poles at 3000 rpm, 4 poles at 1500 rpm, 6 poles at 1000 rpm. Always $f = pn/120$.

Then keep the poles and halve the speed. The frequency falls to half, and so does the voltage, because $E_f\propto I_ff$. The field current changes only the height of the curves, never the frequency.

This is how a power plant works: the turbine sets the frequency, the field current sets the voltage. The motion is shown 100 times slower than in reality.

## 38. Number of Poles: 2-pole machine
The field winding has crosses on the upper right side and dots on the lower left side, so the rotor field points to the upper left. The flux leaves the rotor there, splits into two halves in the stator and returns to the other side.

The armature coil has its sides at $a$ and $-a$, half a circumference apart. Its magnetic axis points up, perpendicular to the plane of the coil. $\theta_a$ is measured from this axis.

## 39. Number of Poles: 4-pole machine
Poles alternate: north at the left and right, south at the top and bottom. Four flux loops exist, each linking two neighbouring poles. There are two coils in the stator, $a_1,-a_1$ and $a_2,-a_2$, and each spans one quarter of the circumference.

Both coils have the same voltage at every instant, so they can be connected in series or in parallel. After half a mechanical turn the magnetic picture is the same again: two electrical periods per turn.

## 40. How many poles does this machine has?
Count the poles that you can see and estimate the rest. About ten or eleven red poles are visible on the front side, so the total is probably somewhat above twenty. The number must be even. The picture does not allow an exact count.

Click 1: the speed for 50 Hz is $n = 6000/p$. If the rotor had 24 poles, the speed would be $6000/24 = 250$ rpm. With 28 poles it would be 214 rpm. Always check that $p$ is an even integer.

## 41. Electrical Speed is not equal to Mechanical Speed!
One pair of poles is one electrical period of $360^\circ$. A machine with $p$ poles has $p/2$ pairs, so $p/2$ electrical periods fit into one mechanical turn.

**The figure** shows three rotors that have turned by the same mechanical angle of $60^\circ$. The red conductor at the top belongs to phase a, and the curves show its voltage over one full turn. The purple area is the passed angle. It is $60^\circ$ electrical with 2 poles, $120^\circ$ with 4 poles and $180^\circ$ with 6 poles. With 6 poles a south pole has already arrived at the conductor, and the voltage is at its negative peak.

The coils of the three phases are $120^\circ$ electrical apart. In a 6-pole machine this is $40^\circ$ mechanical. All phasors, load angles and phase shifts are in electrical degrees. Usual mistake: using $\omega_{elec}$ in $P = T\omega$. The torque needs the mechanical speed.

## 42. Synchronous Machines
The rotor field is fixed to the rotor. Only if the rotor turns with the stator field is the angle between the two constant, and only then is the average torque different from zero.

Click 1: $n_s = 120f/p$. At 50 Hz: 3000 rpm for 2 poles, 1500 for 4, 1000 for 6, 750 for 8.

A load does not reduce the speed. It increases the load angle. If the load exceeds the maximum torque, the machine loses synchronism. For variable speed the supply frequency must be changed by a converter. A synchronous motor also cannot start by itself at a fixed frequency.

The table gives the synchronous speed for both grid frequencies. Speeds between these values are impossible at a fixed frequency: there is nothing between 3000 and 1500 rpm at 50 Hz. Steam and gas turbines want high speed, water turbines low speed, and the number of poles is the only way to match them without a gearbox. The 50 Hz units of Itaipu have 66 poles.

## 43. A few videos to watch
The videos cover the range of synchronous machines: car motors with a wound rotor or with magnets, a slow wind generator, a ship propulsion motor and power plant generators. For each one, ask three questions: how many poles, what speed, and how is the rotor excited?

## 44. Equivalent Circuit of Synchronous Machines
From here on, the machine is replaced by a circuit for one phase. The steps are: the voltage induced by the rotor field, the effect of the stator current on the air gap field, the leakage flux, and the winding resistance.

The result is a voltage source $E_f$ behind an impedance $R_a + jX_s$.

## 45. Induced Voltage
The chain of cause and effect, step by step. Each picture shows the machine from the front at the same instant. The rotor turns anticlockwise.

- **Clicks 1 to 3, first picture:** the field current creates an MMF, and the MMF drives the flux $\Phi_f$ along the rotor.
- **Click 4, second picture:** the rotating flux induces voltages in the stator conductors. They are largest where the poles are. Dot means out of the page, and a larger symbol means a larger voltage.
- **Clicks 5 to 7, third picture:** if a load is connected, currents flow. They lag the voltages by $30^\circ$ in this example, so the pattern stands $30^\circ$ behind the pole. The currents create their own flux $\Phi_{ar}$, which turns at the same speed.
- **Click 8, fourth picture:** both fluxes add as vectors to the resultant air gap flux $\Phi_R$. It is smaller than $\Phi_f$ and stands behind the rotor. The angle between them is the load angle, $41^\circ$ here.

The line above the equation calls it resultant MMF, but the equation adds fluxes. This is allowed only without saturation. At no load $\Phi_{ar}=0$ and $\Phi_R = \Phi_f$.

## 46. Armature Reaction
The stator currents create a rotating MMF with the same speed as the rotor. It changes the size and the direction of the air gap field. This influence is called armature reaction.

It depends on the size of the current and on its phase angle. The next slides build the vector picture for a lagging current.

The figure shows the air gap unrolled at one instant, with $\theta$ measured in the direction of rotation. The rotor field $B_f$ has its maximum at $\theta=0$. The armature field $B_{ar}$ is drawn with half the height, for a current that lags $E_f$ by $50^\circ$. Its maximum lies $140^\circ$ behind the rotor. The sum $B_R$ is again a sine wave. Here its height is 0.70 and its maximum lies $\delta = 27.5^\circ$ behind the rotor field. All three waves move with the same speed, so the picture stays the same for an observer on the rotor.

Adding the waves point by point gives the same result as adding the vectors on the next slides.

## 47. No Stator Current (No-load)
Without stator current, only the rotor field $B_f$ exists. It points along the rotor axis and turns with $\omega_m$ anticlockwise.

Rotor field and resultant field are the same, and the load angle is zero. The terminal voltage equals $E_f$.

## 48. Armature Reaction: Lagging Current
Two dashed lines are added. The line $E_a$ marks the position of the conductor whose voltage is at its maximum. It lies under the centre of the pole, so it has the same direction as $B_f$.

If the current lags, the current of that conductor reaches its maximum later. At this moment, the conductor with the maximum current is the one that the pole passed a little earlier. The line $I_a$ therefore lies clockwise of $E_a$, behind it in the direction of rotation, by the angle of lag.

## 49. B_ar: Armature reaction flux density
The stator currents form a belt with its maximum on the line $I_a$. By the right-hand rule, the field of this belt is perpendicular to that line. $B_{ar}$ therefore lies $90^\circ$ behind $I_a$.

With a lagging current, $B_{ar}$ has a component against $B_f$. It weakens the field. With a current that leads $E_a$, this component supports $B_f$ and strengthens the field.

## 50. B_R: Resultant flux density
The vector sum $B_R = B_f + B_{ar}$ is the field that really exists in the air gap. It lies behind the rotor field $B_f$.

The angle between $B_R$ and $B_f$ is the load angle $\delta$. In a generator the rotor is ahead: the turbine pulls it forward, and the field holds it back with the electromagnetic torque. The induced voltage of the phase belongs to $B_R$, not to $B_f$.

## 51. Armature Reaction, live
The triangle at the right is the same as the vectors in the machine at the left. This is why the armature reaction can be written as a voltage drop.

- Lag $0^\circ$: $B_{ar}$ is perpendicular to $B_f$. The current mainly turns the field.
- Lag $90^\circ$: $B_{ar}$ is opposite to $B_f$. The field becomes weaker, and $\delta = 0$ because no active power flows.
- Lead $90^\circ$ (slider at $-90^\circ$): $B_{ar}$ supports $B_f$ and the field grows.

The size of the circles on the stator shows the current distribution. The lag here is measured from $E_f$, not from the terminal voltage.

## 52. Torque in Synchronous Machines
Click 1: two magnetic fields try to align. The torque is proportional to both strengths and to the sine of the angle between them.

Clicks 2 to 5 explain the symbols. $\delta$ is the angle between the rotor flux and the resultant flux in electrical degrees. The same torque follows from the rotor flux and the armature flux, because $\Phi_f\times\Phi_f=0$: $\Phi_f\times\Phi_R = \Phi_f\times\Phi_{ar}$.

At constant field current and terminal voltage, both fluxes are nearly constant. Then $\delta$ alone adapts to the torque.

The figure shows the same three fluxes as in the armature reaction slides. The green triangle has the area $\tfrac12\Phi_f\Phi_R\sin\delta$, so the area is a direct measure of the torque. No armature current means no triangle and no torque. If $\Phi_{ar}$ points along $\Phi_f$, the triangle is flat: current flows, but there is no torque. This is the case of purely reactive current.

The constant follows from the power: $P = 3\frac{E_fE_R}{X_Q}\sin\delta$ divided by the mechanical speed, with $E_f$ and $E_R$ proportional to the fluxes. The factor $K$ contains the turns, the poles and $X_Q$.

## 53. Torque vs Load Angle
Positive $\delta$ means that the rotor is ahead of the resultant field.

- $\delta>0$: the turbine pushes the rotor ahead, mechanical power becomes electrical power. Generator.
- Click 1, $\delta<0$: the load holds the rotor behind the field, and the field pulls it. Motor.
- Click 2, $\delta=\pm90^\circ$: the sine is largest. This is the limit of stable operation for a cylindrical rotor.
- Click 3, $\delta=0$: rotor and field are aligned, no torque. The donkey has reached the carrot.

In the figure the resultant flux points up in all four cases, and everything turns anticlockwise. $T_e$ is the electromagnetic torque on the rotor. In the generator it acts against the rotation, and the turbine must overcome it. In the motor it acts in the direction of rotation and drives the load. The drawing uses two poles, so electrical and mechanical angle are equal. The picture at $\pi/2$ is a generator. The motor has its maximum at $-\pi/2$. A salient rotor is drawn because its position is easy to see. The rule for the maximum at $90^\circ$ belongs to the cylindrical rotor.

## 54. Torque vs Load Angle
Point g is a generator with positive $\delta$ and point m is a motor with negative $\delta$. The torque of the turbine or the load determines where the machine works on the curve.

Between $-90^\circ$ and $90^\circ$ the operation is stable. If the turbine torque rises a little, the rotor advances, $\delta$ grows, and the electromagnetic torque grows until balance returns. Beyond $90^\circ$ a larger angle gives less torque, so the rotor runs away from the field.

$\delta_{RF}$ is the angle between resultant and rotor field, the same $\delta$ as before.

## 55. Load Angle, live
Set the shaft torque to 0.5: the rotor settles at $\delta = 30^\circ$ ahead of the field, because $\sin30^\circ = 0.5$. It swings a few times before it rests. Set $-0.5$ and it falls behind by the same angle.

Now go above the maximum torque. The rotor loses synchronism and slips past the field, and the torque alternates. Raise the field current: the curve becomes higher, the angle smaller, and the machine locks again when the maximum torque is large enough.

With the salient rotor a part $\sin2\delta$ is added. The maximum is higher and appears before $90^\circ$. The swinging is shown much slower than in a real machine.

## 56. Phasor Diagram
A flux that changes as $\cos\omega t$ induces a voltage that is $90^\circ$ behind the flux in the generator convention. So $E_{ar}$ lags $\Phi_{ar}$ by $90^\circ$. The flux $\Phi_{ar}$ is in phase with the current $I_a$ that creates it.

- Clicks 1 and 2: $E_{ar}$ is proportional to $I_a$ and lags it by $90^\circ$: $E_{ar} = -jX_QI_a$. This is exactly the voltage across an inductance.
- Click 3: the total air gap voltage is $E_R = E_f + E_{ar} = E_f - jX_QI_a$.

A complicated field effect has become one reactance, here called $X_Q$.

The figure draws both triangles with the values of the armature reaction slide: $\Phi_{ar}$ is half of $\Phi_f$, and $I_a$ lags $E_f$ by $50^\circ$. The voltage triangle is the flux triangle turned by $90^\circ$ clockwise. Each voltage lags its own flux by $90^\circ$. $E_{ar}$ also lags the current by $90^\circ$, because $\Phi_{ar}$ and $I_a$ are in phase. The angle between $E_R$ and $E_f$ is the same $\delta$ as between $\Phi_R$ and $\Phi_f$.

## 57. Simple Equivalent Circuit
Click 1: the equation $E_R = E_f - jX_QI_a$ is the circuit of a voltage source $E_f$ in series with the reactance $X_Q$. $E_f$ is controlled by the field current. $E_R$ is the voltage induced by the resultant air gap flux.

The marks at $E_{ar}$ show a voltage rise from left to right. With the generator current from left to right, $E_{ar} = -jX_QI_a$, which is the negative of the usual voltage drop.

One single reactance is correct only for a cylindrical rotor, where the armature flux finds the same air gap in all directions.

## 58. Where Does the Armature Reactance Come From?
Nothing new is needed. The derivation uses the MMF of the winding from the last lecture and the induced voltage of this lecture.

- Click 1: $N$ turns per phase are spread over $p$ poles, so each gap gets $N/p$ turns. $4/\pi$ takes the fundamental of the rectangle, $\sqrt2$ makes the peak value of the current, and $\tfrac32$ comes from the three phases.
- Click 2: ideal iron, so the whole MMF drives flux through one gap. The flux per pole is the same formula as for the rotor field.
- Click 3: this rotating flux induces a voltage in the winding that created it. It is proportional to the current and $90^\circ$ behind it.
- Click 4: insert everything: $\sqrt2\pi\cdot2\cdot\tfrac6\pi\cdot\sqrt2 = 24$.
- Click 5: $24\cdot50\cdot4\pi10^{-7}\cdot1.2\cdot6\cdot8^2/(4\cdot0.1) = 1.74\ \Omega$. The base impedance is $22^2/500 = 0.968\ \Omega$, so $X_Q = 1.79$ per unit. At rated current the armature field is larger than the field at rated voltage. This is normal for large generators.

What the designer can do: the reactance falls with a larger gap, as the graph shows. A larger gap costs field current in the same proportion. This is why turbo generators have gaps of several centimetres, while induction motors, which must create their field from the stator, have less than a millimetre up to a few millimetres.

Assumptions: cylindrical rotor, no saturation, slot openings neglected.

## 59. Simple Equivalent Circuit
A part of the stator flux does not cross the air gap. It closes around the slots and around the end windings. This leakage flux links only the stator winding and causes a further voltage drop $jX_lI_a$.

Click 1: both reactances carry the same current, so they add to the synchronous reactance $X_s = X_Q + X_l$. The leakage part is small, often 0.1 to 0.2 per unit, while $X_s$ is about 1 to 2 per unit in large machines.

The figure shows two places where leakage occurs. In the slots, a part of the flux crosses the slot opening instead of the air gap. This part grows with deep and narrow slots. At both ends of the machine, the end windings are surrounded by air and create their own field, which does not reach the rotor. Further small parts are the flux across the tooth tips and the harmonics of the air gap field.

In our example $X_Q = 1.79$ and an assumed $X_l = 0.15$ per unit give $X_s = 1.94$ per unit. The main path is dominated by the gap, the leakage paths by air in the slots, so saturation of the iron changes $X_Q$ much more than $X_l$.

## 60. Simple Equivalent Circuit
The voltage after the synchronous reactance is $E = E_f - jX_sI_a$. Without winding resistance this is the terminal voltage of one phase.

At no load $I_a = 0$, so the terminal voltage equals $E_f$. This is why $E_f$ can be measured in an open-circuit test.

## 61. What about the resistance of the phase windings?
Click 1: the phase winding has the resistance $R_a$, so the terminal voltage is $V_{ph} = E_f - (R_a+jX_s)I_a$.

In large machines $R_a$ is about 1 % of $X_s$ and can be neglected for voltages and angles. It must be kept for efficiency, because $3I_a^2R_a$ is the copper loss of the stator.

## 62. How Large is the Synchronous Reactance? Two Tests
Both tests run at rated speed. They are the counterpart of the open- and short-circuit tests of the transformer.

- Open circuit: no current, so the terminal voltage is $E_f$.
- Click 1: the terminals are short-circuited at zero excitation, then $I_f$ is raised slowly. Without $R_a$, the whole $E_f$ drives the current through $X_s$. The line is straight, because the armature reaction cancels most of the rotor flux and the iron is not saturated.
- Click 2: divide phase voltage by phase current at the same field current.
- Click 3: on the air-gap line the ratio is constant. At the point of rated voltage, the open-circuit curve has already bent, so the ratio is a little smaller. This value is used for operation near rated voltage. The difference is larger in machines with a small gap.
- Click 4: with the field current for rated voltage at no load, a lasting short circuit gives only $1/1.86 = 0.54$ of the rated current. This number is called the short-circuit ratio. In the first moments after a sudden short circuit the current is many times larger, because the rotor winding resists the change of flux. That needs the transient reactances, which are not part of this model.

The curves are calculated for the example generator with $X_Q = 1.79$ and $X_l = 0.15$ per unit. The field current is in per unit of the value that gives rated voltage on the air-gap line.

## 63. Motoring and Generating Convention
The circuit is the same for both modes. Only the reference direction of the current changes.

- Generator: $I_A$ flows out of the machine. $E_f = V_{ph} + (R_a+jX_s)I_a$, and $E_f$ leads $V_{ph}$.
- Motor: $I_A$ flows into the machine. $E_f = V_{ph} - (R_a+jX_s)I_a$, and $E_f$ lags $V_{ph}$.

Choose one direction at the beginning of a problem and keep it. If you use the generator convention for a motor, the active power simply becomes negative.

## 64. Remember the Equivalent Circuit is per Phase
In the wye connection, one end of each phase is joined at the neutral point. The line current equals the phase current, $I_L = I_A$. The line voltage is the difference of two phase voltages, $V_T = \sqrt3V_\phi$.

The equivalent circuit contains phase quantities. Example: a 22 kV machine has $V_\phi = 22/\sqrt3 = 12.7$ kV. Large generators are always wye connected: the insulation to ground is stressed only by the phase voltage, and the neutral is available for earthing.

## 65. Remember the Equivalent Circuit is per Phase
In the delta connection, each phase lies between two lines. The phase voltage equals the line voltage, $V_\phi = V_T$, and the line current is $I_L = \sqrt3I_A$.

The three sources are in series around the closed loop. Balanced voltages add to zero, so no current circulates. Third harmonics do not cancel and drive a circulating current, which is another reason to prefer wye in generators.

A given delta machine can be replaced by a wye with $Z_Y = Z_\Delta/3$ for calculation.

## 66. Most important definitions
- Load angle $\delta$: from $V_{ph}$ to $E_f$. It decides the active power, $P = 3\frac{V_{ph}E_f}{X_s}\sin\delta$.
- Power factor angle $\theta$: from $V_{ph}$ to $I_a$. It decides the ratio of active and reactive power, $P = 3V_{ph}I_a\cos\theta$ and $Q = 3V_{ph}I_a\sin\theta$.

**The figure** shows both angles between the peaks of the waveforms. The field voltage $e_f$ (solid blue) reaches its peak first. The phase voltage $v_t$ (dashed) follows after $\delta$, and the current $i_a$ follows after $\theta$. This is a generator with a lagging current.

Both angles use the terminal voltage as reference but have different meanings. Without resistance and leakage, the electrical angle between $V$ and $E_f$ equals the space angle between the resultant field and the rotor field.

## 67. Load Angle and Power Factor
Click 1: take $\tilde V$ as reference. The current lags by $\phi$. The drop $j\tilde IX_s$ is perpendicular to the current, $90^\circ$ ahead of it. Adding it to $\tilde V$ gives $\tilde E$.

Read two equations from the triangle:

$$E\sin\delta = IX_s\cos\phi, \qquad E\cos\delta = V + IX_s\sin\phi$$

The first gives $P = 3\frac{VE}{X_s}\sin\delta$. With a lagging current, $E$ is larger than $V$: the machine is overexcited and supplies reactive power. The angle $\phi$ is the power factor angle that the last slide calls $\theta$.

## 68. A few exercises with the simple equivalent circuit
Method for all exercises without $R_a$:

1. Convert to phase values: $V_{ph} = V_{LL}/\sqrt3$ for wye.
2. Find the current: $I_a = P/(3V_{ph}\cos\theta)$, with the angle negative for lagging.
3. Calculate $\vec E_f = \vec V_{ph} + jX_s\vec I_a$ (generator).
4. Read $E_f$ and $\delta$, and check with $P = 3V_{ph}E_f\sin\delta/X_s$.

## 69. A few exercises with the simple equivalent circuit
An example in per unit with $V=1$, $I_a=1$, $X_s=1$, generator:

- Power factor 0.8 lagging: $E_f = 1+j1\cdot(0.8-j0.6) = 1.6+j0.8$, so $E_f=1.79$ and $\delta=26.6^\circ$.
- Unity: $E_f = 1+j1$, so $E_f=1.41$ and $\delta=45^\circ$.
- 0.8 leading: $E_f = 0.4+j0.8$, so $E_f=0.89$ and $\delta=63.4^\circ$.

Check of the first case: $P = 1\cdot1.79\cdot\sin26.6^\circ/1 = 0.8$, as expected. A leading generator needs little excitation, but its load angle is large and it is closer to the stability limit.

## 70. Full Equivalent Circuit with Field Circuit
Two separate circuits belong to the machine. The dc field circuit at the left has $R_F$, which includes an adjustable resistor, and $L_F$. The ac circuit of one stator phase is at the right. They are connected through the magnetic field: $I_F$ determines $E_f$.

In steady state $dI_F/dt=0$, so $L_F$ has no voltage and $I_F = V_F/R_F$. In transients $L_F$ matters: the field current needs time to change, often some seconds in large machines.

Raising $I_F$ raises $E_f$. At constant $P$, this changes reactive power and voltage, not the active power.

## 71. That big generator is equivalent to
The large generator with its many poles behaves electrically like one source $E_f$ behind one impedance for each phase. The size of the machine appears only in the values: a small reactance in ohm and a very large current rating.

The number of poles does not appear in the circuit. It connects frequency and speed: $n = 120f/p$.

## 72. Full Equivalent Circuit with Field Circuit
This is the complete steady-state model for the next lectures. Remember the roles:

- The turbine or the load sets the active power and therefore $\delta$.
- The field current sets $E_f$ and therefore voltage or reactive power.
- The three phases are identical, so the total power is three times the power of this circuit.

The model holds for a cylindrical rotor, balanced operation and steady state.
