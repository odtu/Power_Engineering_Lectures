## 2. Diode
A diode is the simplest power switch: two terminals and no control input. The circuit around it decides when it turns on and off. The ring printed on the body marks the cathode, so forward current enters at the plain end and leaves at the ring.

In leaded parts like these the leads carry most of the heat away. That limits them to a few amperes.

## 3. Power Diode (>50 A)
For tens or hundreds of amperes the package becomes a mechanical part. The threaded stud is one terminal of the diode and at the same time the thermal path: you bolt it to a heat sink. The flexible cable is the other terminal, and it bends so that thermal expansion does not stress the silicon.

Remember that the stud is electrically live. If several diodes with different stud potentials share a heat sink, they need an insulating washer, and the washer adds thermal resistance.

## 4. Ideal Diode
The ideal diode is a switch operated by the circuit.

- **Forward biased**, anode positive: closed switch, $v=0$, any positive current can flow.
- **Reverse biased**, cathode positive: open switch, $i=0$, any reverse voltage is blocked.

To analyse a converter, assume a state, solve the circuit, then check the assumption. A conducting diode must have a positive current. A blocking diode must have a negative anode-cathode voltage. If the check fails, the other state was the right one.

## 5. Ideal Diode
The ideal characteristic consists of two straight lines: the positive current axis ($v=0$, on) and the negative voltage axis ($i=0$, off). The operating point always lies on one of them.

On both lines the product $v\,i$ is zero, so an ideal diode has no conduction or blocking loss. The origin is the only point where the lines meet. An ideal diode therefore turns off exactly at zero current, and in this lecture you will see that a real pn diode does not.

## 6. Practical Diode
Four quantities separate a real diode from the ideal one.

- **Forward voltage** gives a loss of roughly $V_F I_{avg}$ even at small current.
- **Reverse breakdown voltage** is the limit of the blocking voltage. Designers keep a margin for ringing and mains transients.
- **On-resistance** adds a voltage that grows with current, so the loss gets a term $R_{on}I_{rms}^2$.
- **Switching times**: turn-on is fast, but turn-off needs the reverse recovery time, and this often decides which diode you can use at high frequency.

**The figure** marks the four values on one switching period. While the diode conducts, its voltage follows $V_0 + R_{on}\,i$, so it rises a little with the current. While it blocks, the voltage must stay above the breakdown line. At turn-on there is a short voltage peak, the forward recovery. At turn-off the current becomes negative for a moment, the reverse recovery. The voltage axis is not to scale: a real diode drops about 1 V and blocks hundreds of volts.

## 7. Practical Diode: V-I Characteristics
Read the curve in three parts. In the forward direction almost nothing flows up to the knee, about 0.3 V for germanium and 0.7 V for silicon. Above it the current rises steeply. In the reverse direction only a small leakage current flows. At the breakdown voltage the current rises suddenly.

Note the different scales: the upper axis is in milliamperes, the lower one in microamperes. On a common scale the leakage would lie on the axis.

A power diode follows $v = V_0 + R_{on}\,i$ above the knee. At rated current its drop is 1 to 3 V, not 0.7 V, because the resistance of the thick blocking layer adds to the junction voltage.

## 8. A few Data-sheets
Open both data sheets and compare the same lines: repetitive peak reverse voltage $V_{RRM}$, average forward current, forward voltage at rated current, reverse recovery time or charge, and thermal resistance.

The first is a 1200 V ultrafast pn diode, the second a 100 V field-effect rectifier. Expect a clearly lower forward voltage from the 100 V part. Check also at which junction temperature each value holds: the forward voltage usually falls with temperature, while leakage and recovery charge rise.

## 9. Reverse Biased Diode
The source makes the n side positive. Holes in the p region and electrons in the n regions are pulled away from the junction, and a region without mobile carriers remains: the depletion region. The fixed charges in it create the field $E$, and the area under the field is the blocked voltage.

The middle layer, called $n^-$, has a low doping concentration on purpose. Low doping lets the depletion region spread widely, so the same voltage gives a lower peak field. A high-voltage diode therefore needs a thick, lightly doped layer. The price is that such a layer is a poor conductor.

## 10. Forward Biased Diode
Now the p side is positive. Holes are injected from p into the $n^-$ layer, and electrons enter it from the n side to keep the region neutral. The layer is flooded with far more carriers than its own doping supplies, and its resistance collapses. This is **conductivity modulation**.

It explains how a diode can block 1000 V and still drop only 1 to 2 V. The holes are minority carriers in the $n^-$ layer, and they form a stored charge. This charge is the reason for the low on-state voltage and also for the slow turn-off on the next slides.

## 11. Diode Switching Waveforms
Follow the numbers below the axes.

- **(1)** The diode blocks: negative voltage, zero current.
- **(2)** The current rises, set by the external circuit. First the depletion region must be discharged, so the voltage climbs to zero. Then the $n^-$ layer is still empty and has a high resistance, and the voltage overshoots.

As carriers fill the layer, the resistance falls and the voltage drops to its small steady value. The overshoot is called forward recovery. It grows with $di/dt$ and can reach several volts, but it is short and usually costs little energy.

## 12. Diode Switching Waveforms
Intervals (1) to (3) are turn-on and conduction. Turn-off begins at (4).

- **(4)** The circuit forces the current down with a fixed slope $di/dt$. It passes through zero and becomes negative, yet the diode voltage stays slightly positive, because the $n^-$ layer is still full of carriers.
- **(5)** The charge at the junction is gone. The junction can block now, and the reverse current falls while it charges the depletion capacitance. The voltage goes negative.
- **(6)** The diode blocks.

The shaded area is the recovered charge $Q_r$. The time $t_r$ runs from the zero crossing until the current is practically zero again.

## 13. Diode Switching Waveforms
During recovery the current flows backwards through the diode: the stored holes leave the $n^-$ layer towards the p region. While they are there, the junction stays forward biased and the diode cannot block.

There are two ways for the charge $q$ to disappear:

$$\frac{dq}{dt} = i(t) - \frac{q}{\tau}$$

A negative current pulls it out, and recombination removes it with the carrier lifetime $\tau$. With a slow $di/dt$, recombination does much of the work and the reverse peak stays small. With a fast $di/dt$, nearly all of the charge has to come out as reverse current.

## 14. Reverse Recovery
The current falls with the slope $di/dt$ given by the circuit, crosses zero, reaches $I_{rr}$ and returns to zero. The time $t_{rr}$ is measured from the zero crossing. The area is the charge $Q_{rr}$, and for a triangular shape

$$Q_{rr} \approx \tfrac{1}{2}\, I_{rr}\, t_{rr}$$

The diode is not the only victim. In a converter the transistor that is turning on carries the load current plus $I_{rr}$ while it still sees the full voltage. Data-sheet values of $t_{rr}$ are only comparable at the same current, $di/dt$ and temperature.

## 15. Reverse Recovery
The recovery time has two parts. In $t_a$ the current goes from zero to the negative peak $I_{RR}$. In $t_b$ it returns, counted here until 25 % of the peak. The **softness factor** is $S = t_b/t_a$.

- **Soft recovery**, large $S$: the current returns gently.
- **Abrupt recovery**, small $S$: the current snaps back. The large $di/dt$ in the stray inductance produces an overvoltage $L_\sigma\,di/dt$ and rings with the diode capacitance.

A diode with a short $t_{rr}$ is therefore not automatically the better one. An abrupt diode can need a snubber and can cause electromagnetic interference.

## 16. Reverse Recovery, live
The circles are the stored holes in the $n^-$ layer. Watch them during the negative current: the diode voltage stays positive until they are gone, and only then does the depletion region grow.

Try these steps:

- Raise $di/dt$: the peak $I_{rr}$ grows and the time $t_{rr}$ shortens.
- Shorten the lifetime $\tau$: less charge is stored. This is how fast diodes are made, at the cost of a higher forward voltage.
- Lower the softness: the current snaps back.
- Choose the Schottky diode: no stored charge, no recovery current.

The model uses $dq/dt = i - q/\tau$ and ignores the capacitance of the junction.

## 17. Types of Power Diodes
- **Standard recovery** diodes are optimised for low forward voltage. Their recovery takes microseconds, which is fine for 50 Hz rectifiers.
- **Fast and ultrafast** diodes have a shorter carrier lifetime, with recovery from hundreds of nanoseconds down to tens. They fit switched-mode converters.
- **Schottky** diodes use a metal-semiconductor junction. Only electrons carry the current, no minority charge is stored, and $t_{rr}$ is practically zero. A small capacitive current remains.

The limit of about 100 V holds for silicon: without conductivity modulation the resistance rises quickly with voltage rating, and the leakage is high. Silicon carbide Schottky diodes are available for 600 V, 1200 V and above.

**The figure** shows why. The $n^-$ layer of the pn diode is full of holes and electrons during conduction, and the holes must leave before the diode can block. In the Schottky diode electrons alone carry the current.

Both curves are computed for the same turn-off: 10 A, falling with 200 A/µs, against 60 V. The pn diode has a carrier lifetime of 250 ns. It reaches 25 A in the reverse direction. The Schottky diode only charges its junction capacitance of 400 pF, with a peak of about 1.3 A.

## 18. Types of Power Diodes
**Question on the slide:** within one family the forward voltage rises with the rated voltage. Compare the ultrafast parts: 0.975 V at 150 V, 1.2 V at 600 V and 2.6 V at 1200 V. The Schottky parts show the same trend: 0.48 V at 30 V, 0.69 V at 45 V and 1.19 V at 150 V.

The reason is the blocking layer. A higher voltage needs a thicker and more lightly doped layer, which has more resistance. So never choose a diode with much more voltage rating than you need.

Compare across families too. At 150 V the Schottky diode has no advantage in forward voltage over the ultrafast diode, but it still has no recovery.

## 19. Losses
**Conduction loss** follows from the on-state model $v = V_0 + R_{on}\,i$:

$$P_{cond} = V_0\, I_{avg} + R_{on}\, I_{rms}^2$$

**Switching loss** is energy lost per transition, multiplied by the number of transitions per second:

$$P_{sw} = (E_{on} + E_{off})\, f_s$$

For a diode the turn-off energy dominates, because of reverse recovery. Conduction loss sets a floor that does not depend on frequency. Switching loss grows linearly with it, and at some frequency it becomes the larger part.

**The figure** uses example values: $V_0 = 1$ V, $R_{on} = 10$ mΩ. At small current the loss is nearly proportional to the current, at large current the square term takes over. The lower diagram adds the switching loss to a conduction loss of 28 W. A device that loses 0.6 mJ per period instead of 0.2 mJ reaches twice the conduction loss already at about 47 kHz. The next slide derives the conduction loss.

## 20. Conduction Losses: Derivation
The exponential characteristic is awkward to integrate. Above a few amperes it is nearly a straight line, so replace it by a voltage $V_0$ and a resistance $R_{on}$. Data sheets give both values, or you read them from the forward characteristic: the line meets the voltage axis at $V_0$ and its slope is $1/R_{on}$. For the curve in the figure this gives 0.76 V and 10.5 mΩ.

**Click 1:** the instantaneous loss is $v\,i = V_0 i + R_{on} i^2$. The average of $i$ is $I_{avg}$, and the average of $i^2$ is by definition $I_{rms}^2$.

**Click 2:** so the loss needs both values of the current. For the same average, a pulsed current has a higher rms value and causes more loss.

**Click 3:** for a rectangular current with duty cycle $D$, $I_{avg} = D\,I$ and $I_{rms} = \sqrt{D}\,I$. With 40 A and $D=0.5$ the resistance term is $0.01 \cdot 40^2 \cdot 0.5 = 8$ W.

Take the values for a hot junction. $V_0$ falls with temperature and $R_{on}$ rises. The same formula holds for thyristors, and for IGBTs with their own $V_0$ and $r$. A MOSFET has only the resistance term.

## 21. Switching Losses
The figure shows a transistor that switches an inductive load current $I_o$ with straight-line transitions. At turn-on the current must rise fully ($t_{ri}$) before the voltage can fall ($t_{fv}$), because the freewheeling diode holds the voltage as long as it conducts. At turn-off the order is reversed: first the voltage rises ($t_{rv}$), then the current falls ($t_{fi}$).

During each transition the power peaks at $V_dI_o$. The area of the triangle is the energy:

$$P_{sw} = \tfrac{1}{2}\, V_d I_o\, f_s\, (t_{c(on)} + t_{c(off)})$$

Example: 300 V, 20 A, $t_{c(on)}+t_{c(off)} = 200$ ns and 50 kHz give 30 W. A common mistake is to use the delay times $t_d$ in this formula: they cost no energy.

## 22. Reverse Recovery: Losses
This is the turn-on of the previous slide with a real diode. The current of the transistor rises with the slope $di/dt$. The diode current falls with the same slope, since both add up to the constant $I_o$.

**Click 1:** the diode current does not stop at zero. It continues until the charge $Q_{rr}$ is out. The shaded triangle in the upper diagram has the base $t_{rr}$ and the height $I_{rr}$. With $Q_{rr}=300$ nC and 500 A/µs you get $t_{rr} = 34.6$ ns and $I_{rr} = 17.3$ A. The transistor sees a peak of 37 A for a load of 20 A.

**Click 2:** during $t_{rr}$ the diode still has almost no voltage, so the transistor holds the full $V_d$. The charge that passes through it is $I_o t_{rr}$ from the load plus $Q_{rr}$ from the diode.

**Click 3:** $400 \cdot (20 \cdot 34.6\,\text{ns} + 300\,\text{nC}) = 0.40$ mJ. This comes on top of the triangles of the previous slide.

Assumptions: an abrupt diode, so nearly the whole $t_{rr}$ lies before the current peak, and a constant $Q_{rr}$. In a real diode $Q_{rr}$ grows with $di/dt$, with the current and with temperature. With a soft diode part of the loss occurs in the diode itself. A slower turn-on reduces $I_{rr}$ but lengthens the normal switching time. A SiC Schottky diode removes this loss.

## 23. Losses
These application notes go deeper than the slides. Read them with one question in mind: which device data and which operating conditions do I need to compute the junction temperature? The method is always the same: average and rms current, conduction loss, switching energy at the real voltage and current, then the thermal resistances.

## 24. Thyristor
A thyristor has the anode and cathode of a diode plus a gate next to the cathode. Without a gate pulse it blocks in both directions. A gate pulse while the anode is positive turns it on, and from then on it behaves like a diode.

The gate lets you choose the moment of turn-on. Everything in phase-controlled rectifiers follows from this one freedom.

## 25. Thyristor
The device has four layers: P, N, P, N. Cut it diagonally in thought and you get two transistors, a pnp on top and an npn below. The collector current of each one is the base current of the other.

A gate current turns on the npn transistor. Its collector current drives the pnp, whose collector current feeds the npn again. When the sum of the current gains reaches one, $\alpha_1+\alpha_2 \ge 1$, the loop keeps itself on without any gate current. This is latching, and it explains why a short pulse is enough.

## 26. Thyristor
The gate can delay the start of conduction, but it cannot end it. Once the two transistors feed each other, the gate current is not needed, and taking it away changes nothing.

To turn the thyristor off, the circuit must bring the anode current below the holding current and then keep the voltage negative for at least the turn-off time $t_q$, so that the stored carriers vanish. In mains-fed rectifiers the supply voltage does this in every cycle. In a dc circuit it does not happen by itself, which is why thyristors there need an extra commutation circuit.

## 27. Thyristor: Why Does It Latch?
Cut the four layers into a pnp transistor $Q_1$ and an npn transistor $Q_2$. The two share the middle junction, and the current through this junction is the anode current.

**Click 1:** three currents cross the middle junction: the collector current $\alpha_1 I_A$ of $Q_1$, the collector current $\alpha_2 I_K$ of $Q_2$, and the leakage current. $Q_2$ has the larger emitter current, because the gate current is added.

**Click 2:** solve for $I_A$. While both gains are small, the denominator is near one and only a small leakage flows. This is the blocking state. Example: with $\alpha_1+\alpha_2 = 0.4$ and 1 mA leakage the thyristor carries 1.7 mA.

**Click 3:** the gain of a silicon transistor rises with its current. A gate current raises $\alpha_2$, and with it the anode current, which raises both gains further. When the sum reaches one, the formula has no finite solution. The external circuit then limits the current.

The same equation explains the other ways of turn-on: high temperature raises $I_{leak}$, and a fast voltage rise sends a current through the capacitance $C_J$ of the middle junction. A slide after the characteristics returns to $C_J$.

## 28. Thyristor
Two typical packages. The flat pack is screwed to a small heat sink and suits some tens of amperes. The stud type is bolted to the heat sink. In both, one of the main terminals usually is the mounting surface. Check in the data sheet which one, since the heat sink then carries that potential.

## 29. Thyristor
A module holds several chips in one insulated housing, here with three screw terminals for the power circuit and small pins for the gates. Two devices in series with the middle point brought out make one leg of a bridge. Three such modules build a three-phase bridge.

The base plate is isolated from the chips by a ceramic layer, so all modules can share one grounded heat sink.

## 30. Thyristor: Controlled Rectifier
A thyristor in series with a lamp works as a half-wave rectifier with adjustable output. The three rows show the same mains voltage with the gate pulse at three different delays. The current begins at the pulse and ends at the zero crossing of the voltage, since the lamp is resistive.

With the firing angle $\alpha$, the average voltage is

$$V_{avg} = \frac{V_m}{2\pi}\,(1 + \cos\alpha)$$

At $\alpha=0$ this is the diode rectifier, $V_m/\pi$. At 90° it is half of that, and at 180° it is zero.

## 31. Thyristor
- **Highest ratings:** a single thyristor can block several kilovolts and carry several kiloamperes. That is why they are used in HVDC converters.
- **Slow:** the stored charge of a large four-layer device needs tens to hundreds of microseconds to disappear. Use it at mains frequency, not at tens of kilohertz.
- **Latching:** the gate can only start conduction. The current must reach the latching current while the gate pulse is still present, otherwise the device drops out again. Inductive loads therefore need a long pulse or a pulse train.

**Click 4 and the figure:** with an inductive load the current starts with the slope $V/L$, here 100 V / 10 mH = 10 A/ms. It needs 15 µs to reach the latching current of 150 mA. The pulse of 8 µs on the left ends too early, the loop gain is still below one, and the current dies out. The pulse of 22 µs on the right is long enough. The resistance of the load is neglected, and the decay on the left is drawn with an assumed time constant of 2.5 µs.

## 32. Thyristor
The characteristic has three regions.

- **Reverse blocking:** anode negative. It behaves like a diode in reverse and breaks down at high voltage.
- **Forward blocking:** anode positive, no gate pulse. Only leakage flows. A diode does not have this state.
- **Forward conducting:** latched, with a drop of about 1 to 2 V.

A thyristor can enter the conducting state by a gate pulse, by exceeding the breakover voltage, by a too fast $dv/dt$, or by high temperature. Only the first is intended.

**The figure** shows which of the three junctions holds the voltage. The grey zone is the depletion region.

- Reverse: $J_1$ and $J_3$ are reverse biased. $J_3$ lies between two highly doped layers and holds only a few volts, so $J_1$ does the work.
- Forward, no gate pulse: $J_1$ and $J_3$ are forward biased, and $J_2$ blocks.
- Conducting: all layers are flooded with carriers, and no junction blocks. The voltage is that of one junction plus a small resistance.

Both blocking voltages are held by the same thick N layer, and therefore they are about equal.

## 33. V-I Characteristics
Follow the curve $I_G=0$ from the origin: the forward voltage rises to the breakover voltage $V_{BO}$, then the curve bends back to a small voltage and a large current. With gate current the bend comes earlier. With a strong gate current ($I_G\gg 0$, dashed) the blocking region disappears and the curve looks like that of a diode.

Two currents matter at the boundary. The **latching current** is the minimum anode current at turn-on, before the gate pulse may end. The **holding current** is the minimum that keeps an already conducting thyristor on. In a real device the latching current is always the larger of the two, although the labels $I_L$ and $I_H$ in this drawing suggest the opposite.

## 34. V-I Characteristics
The same characteristic with the names of the regions. Forward blocking runs along the voltage axis up to the breakover voltage. The dashed line is the jump to the on state when the gate triggers. The on state is the steep line close to the current axis.

Going down along that line, the device returns to blocking when the current falls below the holding current. In reverse direction the gate has no useful effect, and beyond the reverse breakdown voltage the device is destroyed unless the energy is limited.

## 35. Thyristor: Unwanted Turn-on
**dv/dt.** In the forward blocking state the middle junction $J_2$ holds the voltage. It is a capacitor. A rising anode voltage charges it, and the charging current flows into the base of $Q_2$ just like a gate current. With the assumed 100 pF and 1000 V/µs it is 100 mA, more than many thyristors need as a gate trigger current. Manufacturers therefore short the cathode junction at many points, which diverts part of this current. Users add an RC snubber, which limits $dv/dt$.

**Click 1, turn-off time.** The current falls through zero, and the circuit applies a reverse voltage. The outer junctions recover first. The carriers around $J_2$ can only disappear by recombination. On the left the reverse voltage lasts longer than $t_q$, and the thyristor blocks the returning forward voltage. On the right the forward voltage comes back too early, the remaining charge acts as a gate current, and the device conducts again without a pulse.

In a mains converter $t_q$ limits how close the firing angle may come to 180° in inverter operation. The waveforms are drawn to show the principle, not measured.

## 36. Types of Thyristors
- **SCR**, the silicon controlled rectifier: the normal thyristor, one current direction, turn-on by the gate.
- **TRIAC**: conducts in both directions with one gate. The **DIAC** has no gate. It switches on when its voltage exceeds a fixed limit, and is used to trigger TRIACs in dimmers.
- **GTO**: a thyristor that the gate can also turn off.

The slides that follow treat the GTO and the TRIAC.

**The figure** puts the four devices side by side. Blue is blocking, green is conducting, and the dashed line is the jump when the gate triggers.

- The SCR and the GTO conduct only from anode to cathode. In the first quadrant they look the same: the difference is that the GTO can return from the green line by a gate pulse.
- The TRIAC has the same curve in the first and the third quadrant.
- The DIAC has no gate. It blocks up to the breakover voltage, about 30 V, and then its voltage drops by some volts.

Many GTOs block only a few volts in the reverse direction. The curve here is for the symmetrical type.

## 37. GTOs
Both symbols are thyristor symbols with an addition at the gate. The double arrow or the crossing stroke means that gate current can flow in both directions: positive to turn on, negative to turn off. The direction of the main current is unchanged, from anode to cathode.

## 38. GTOs
This disc-shaped package is called a press pack. The two large faces are anode and cathode. The device is clamped between two heat sinks, so both sides are cooled and no solder joints or bond wires can fail. The small tabs at the edge belong to the gate and the auxiliary cathode.

A device for 4500 V and 3000 A belongs in megawatt drives, traction and grid equipment.

## 39. GTOs
The gate of a GTO is divided into many narrow fingers between the cathode strips, so a negative gate current can pull the carriers out of the whole area and break the latching loop.

The price is the gate drive. The turn-off gain, anode current divided by gate current, is only about 3 to 5. Turning off 3000 A needs a negative pulse of several hundred amperes. GTOs also need large snubbers to limit $dv/dt$, and they switch at a few hundred hertz. IGCTs and IGBTs have replaced them in most new designs.

**The figure:** after the turn-on pulse a small gate current continues, so that all the narrow cathode fingers stay on. For turn-off the gate current becomes negative. During the storage time the anode current does not change, because the gate first has to pull the carriers out. Then the current falls quickly to the tail current, which decays as the remaining carriers recombine. The figure is drawn with a turn-off gain of 4.

**Click 1:** the limit on the gain follows from the two-transistor model. The gate must remove more base current from $Q_2$ than $Q_1$ supplies:

$$\beta_{off} = \frac{\alpha_2}{\alpha_1+\alpha_2-1}$$

A GTO is therefore built with $\alpha_1+\alpha_2$ only slightly above one, and it pays with a higher on-state voltage.

## 40. Types of Thyristors
A TRIAC blocks and conducts in both directions, so it can control ac power with one device and one gate. Its terminals are called MT1 and MT2, because neither one is always the anode.

It can be triggered with positive or negative gate current in either half cycle, but the sensitivity differs between the four combinations. It must turn off at the current zero crossing and right away block the other polarity. With inductive loads this can fail because of the high $dv/dt$, and then two separate thyristors are the safer choice.

**The figure** shows the usual application, phase control. One gate pulse per half wave turns the TRIAC on at the angle $\alpha$, and it turns off at the zero crossing. Here the pulses have the same sign as the voltage, positive in the first half wave and negative in the second.

**Click 1:** the rms value follows from the mean square of the remaining part of the sine wave:

$$V_{rms}^2 = \frac{1}{\pi}\int_\alpha^\pi 2V_s^2\sin^2\theta\,d\theta = V_s^2\left(1-\frac{\alpha}{\pi}+\frac{\sin 2\alpha}{2\pi}\right)$$

Check the limits: $\alpha=0$ gives $V_s$ and $\alpha=\pi$ gives zero. At 90° the power is exactly one half.

## 41. Types of Thyristors
From left to right: the layer structure, the equivalent circuit and the symbol. The left stack conducts from MT2 to MT1, the right one from MT1 to MT2. The gate is connected to both, so one gate serves both directions.

For light dimming, heating control and small motors the TRIAC is the cheap solution. For high power, engineers use two real thyristors in anti-parallel, since each then has a full half cycle to recover.

## 42. Datasheet Exercise
Work through the data sheet of a 50 A, 1200 V thyristor and find:

- the average and rms current ratings and the case temperature at which they hold;
- the peak repetitive voltages $V_{DRM}$ and $V_{RRM}$;
- the gate trigger current and voltage at the lowest temperature, since the gate driver must work there too;
- latching and holding current;
- the limits for $di/dt$ and $dv/dt$, and the turn-off time $t_q$;
- the surge current for one half cycle and the $I^2t$ value, which you compare with the fuse.

Note that for a half sine wave the rms current is $\pi/2 \approx 1.57$ times the average current.

## 43. MOSFET
A MOSFET is controlled by the voltage between gate and source. The gate is insulated, so in steady state it needs no current.

- **N or P channel:** the arrow points to the channel for N, away from it for P.
- **Enhancement type:** the broken channel line means that no channel exists at $V_{GS}=0$. The device is normally off.
- **Depletion type:** the solid line means that it conducts at $V_{GS}=0$. You must apply a voltage to turn it off.

Power converters nearly always use N-channel enhancement devices. They are off when the driver fails, and electrons move more easily than holes, so the on-resistance is lower.

## 44. MOSFET
This cross-section shows a lateral MOSFET as in integrated circuits. A positive gate voltage attracts electrons to the surface below the oxide. Above the threshold voltage they form a thin conducting channel of length $L$ between the two n+ regions, and current flows from drain to source.

Power MOSFETs use the same principle but are built vertically: the drain is on the bottom of the chip and thousands of cells work in parallel. The voltage is blocked by a thick, lightly doped layer below the cells, as in the power diode. The channel has only majority carriers, so there is no stored charge to remove at turn-off.

## 45. MOSFET
Each curve belongs to one gate voltage.

- **Below threshold** (hatched at the bottom) the device is off.
- **Triode region**, $V_{DS}<V_{GS}-V_{Th}$: the MOSFET behaves like a resistor $R_{DS(on)}$ whose value falls with rising gate voltage.
- **Saturation or active region**, $V_{DS}>V_{GS}-V_{Th}$: the current depends on the gate voltage only.

As a switch, the device should be either off or deep in the triode region. It crosses the active region at every transition, and this is where switching loss arises. Do not confuse the names: a "saturated" bipolar transistor is fully on, while a MOSFET in saturation is not.

## 46. MOSFET
Every power MOSFET contains a diode between source and drain. It comes from the pn junction between body and drain, because the body is connected to the source inside the device. In an N-channel MOSFET it conducts from source to drain, so the MOSFET can block only one polarity.

In bridges and synchronous converters the body diode carries the freewheeling current during the dead time. It is a pn diode with a relatively high drop and slow recovery. When the gate is on, the channel conducts in reverse too and takes the current over from the diode, with lower loss.

## 47. MOSFET
The three capacitances decide the switching speed.

- $C_{gs}$ is large and nearly constant.
- $C_{gd}$, the Miller capacitance, is small but depends strongly on voltage. It connects the output to the input: when the drain voltage changes, a current $C_{gd}\,dv/dt$ flows through the gate.
- $C_{ds}$ is charged and discharged by the power circuit.

Data sheets give other combinations: $C_{iss}=C_{gs}+C_{gd}$, $C_{oss}=C_{ds}+C_{gd}$ and $C_{rss}=C_{gd}$. The resistor $R_g$ contains the external gate resistor, the driver and the internal gate resistance.

## 48. MOSFET
Turn-on with an inductive load has four intervals.

- **1:** the driver charges the gate capacitances up to $V_{th}$. Nothing happens in the power circuit.
- **2:** the drain current rises to the load current. $V_{DS}$ stays high because the freewheeling diode still conducts.
- **3:** the current is complete and $V_{DS}$ can fall. The whole gate current now goes into $C_{gd}$, so $V_{GS}$ stands still. This is the Miller plateau.
- **4:** $V_{GS}$ rises to the driver voltage and $R_{DS(on)}$ reaches its minimum.

Loss occurs in intervals 2 and 3. The voltage fall time follows from the plateau: $t_{fv} = C_{gd}V_d/I_g$ with $I_g=(V_{drive}-V_{plt})/R_g$.

## 49. MOSFET Turn-on, live
Purple dots are gate current, red dots drain current, orange dots the diode current. Watch where the gate current goes: through $C_{gs}$ in intervals 1, 2 and 4, and through $C_{gd}$ during the plateau.

- Double the gate resistor: both the current rise and the voltage fall take twice as long, and so the loss doubles.
- Raise the load current: the plateau $V_{plt}=V_{th}+I_o/g_m$ moves up, which leaves less gate current for the voltage fall.
- Raise $V_d$: only interval 3 becomes longer.

The model uses constant capacitances (3 nF and 0.1 nF), $g_m=10$ S and an ideal diode without recovery.

## 50. MOSFET Comparison
Look at the parts with about the same current. The IRF510 and the IRF540 both block 100 V, but the larger chip has 0.077 Ω instead of 0.54 Ω and needs 72 nC instead of 8.3 nC. You pay for low resistance with gate charge.

The product $R_{on}Q_g$ is a figure of merit: about 2 Ω·nC for the 60 V part, 35 Ω·nC for the 400 V IRF740 and 150 Ω·nC at 1000 V. The on-resistance rises steeply with the voltage rating, because the blocking layer has no conductivity modulation.

At 10 A the IRF740 drops 5.5 V. An IGBT does this better, as the comparison a few slides later shows.

## 51. MOSFET: On-Resistance and Voltage Rating
The table on the previous slide shows that the resistance rises steeply with the rated voltage. Here is the reason.

**Blocking.** The voltage lies across the lightly doped $n^-$ layer, the drift region. The field is largest at the junction with the p region and falls linearly towards the drain, because of the fixed charge of the dopant atoms. The voltage is the area of the triangle. The peak must stay below the critical field $E_c$, about 30 V/µm in silicon.

**Click 2:** a higher voltage needs a thicker layer, $W \propto V$, and also a lower doping, $N_D \propto 1/V$.

**Click 3:** both changes raise the resistance, so it grows with $V^2$. For silicon with $\varepsilon_r=11.7$, $\mu=1350$ cm²/Vs and $E_c=3\cdot10^5$ V/cm the result at 600 V is 38 mΩ·cm², with a layer 40 µm thick.

**Click 4:** $38/0.5 = 76$ mΩ at 25 °C, for the drift region alone.

Assumptions: the field just reaches zero at the drain layer, the current fills the whole area, and $E_c$ is constant. In fact $E_c$ rises a little with doping, and the exponent becomes about 2.5. Superjunction MOSFETs avoid this limit with alternating p and n columns. An IGBT avoids it by flooding the layer with carriers.

## 52. MOSFET
- **Fast:** only majority carriers, so no stored charge in the channel.
- **Easy to drive:** the gate needs charge, not a steady current. The average driver power is $Q_g V_{drive} f_s$.
- **Voltage below about 500 V:** above that, the resistance of ordinary silicon parts becomes too high. Superjunction and SiC MOSFETs have moved this limit upwards.
- **Positive temperature coefficient:** a hotter device has more resistance, so the current moves to the cooler one. Parallel devices share the current by themselves.
- **Body diode:** takes the full current but recovers slowly.
- **Switching time** is set by the gate capacitances and the gate resistor, so the designer can choose it.

**The figure** shows the temperature coefficient. The mobility of the electrons falls with temperature, here as $T^{-2.4}$ with $T$ in kelvin, which is typical for high-voltage silicon parts. At 125 °C the resistance is twice the value on the first page of the data sheet. Always use the hot value for loss calculations.

The same effect that costs loss makes parallel operation easy: the device that gets hotter takes less current. This holds for the fully-on state. During switching the MOSFET with the lower threshold voltage carries more current, and there temperature makes the difference larger.

## 53. MOSFET: Safe Operating Area
The safe operating area (SOA) tells which combinations of drain voltage and drain current the device survives. Both axes are logarithmic, so a constant power is a straight line with the slope −1.

**Clicks 1 to 3:** the left border is not a danger but a physical limit: a fully-on MOSFET cannot have less voltage than $R_{DS(on)}I$. The upper border is the pulse current, the right one the breakdown voltage.

**Click 4:** the sloping lines come from the junction temperature. For short pulses the heat stays in the chip, and the thermal impedance $Z_{th}$ is much smaller than the steady value $R_{th}$.

**Click 5:** $125/0.5 = 250$ W in steady state, and $250/400 = 0.63$ A. In the 10 µs case $Z_{th}$ is only 0.0033 K/W, and the power may reach 37 kW.

A converter uses the corners of this diagram: fully on (low voltage, high current) and fully off. In a hard-switched transition the operating point passes through the upper right corner, at $V_d$ and $I_o$, for some tens of nanoseconds. A linear regulator or a slow gate stays in the middle, and there the dc line applies.

The diagram is computed for an example device: 650 V, 120 mΩ hot, 100 A pulse, 0.5 K/W, and a thermal network with three time constants. Real SOA diagrams often fall faster at high voltage on the dc line, because the current concentrates in hot spots.

## 54. IGBT
IGBT stands for insulated-gate bipolar transistor. The picture shows a power module: the large screw terminals carry the load current, and the small pins on the side are the gate and auxiliary emitter connections.

The auxiliary emitter is there for a reason. If the gate driver used the main emitter terminal as its reference, the voltage across the terminal inductance during switching would act against the gate signal.

## 55. IGBT
An IGBT combines the input of a MOSFET with the output of a bipolar transistor. The MOSFET part supplies the base current of the bipolar part, so you control the device with a gate voltage and still get conductivity modulation in the blocking layer.

Two consequences follow. The on-state voltage is almost constant, about 1.5 to 3 V, instead of proportional to the current. And at turn-off the stored carriers must recombine, which causes a **tail current** and extra loss. A classical IGBT has no body diode, so modules contain a separate anti-parallel diode.

## 56. IGBT
- **Slower than the MOSFET:** the tail current makes turn-off expensive, so typical switching frequencies stay below 20 to 30 kHz.
- **Lower on-state voltage at high voltage and current:** compare $V_{CE(sat)}\,I$ with $R_{DS(on)}I^2$. At small currents the MOSFET wins, since it has no threshold voltage.
- **Higher voltage:** 600, 1200 and 1700 V are common. Devices for 3300 V and more exist for traction and grid converters.
- **Parallel operation:** newer generations have a positive temperature coefficient at rated current.

Rule of thumb: below about 250 V choose a MOSFET, above 1000 V and at kilowatts choose an IGBT. In between, frequency decides.

**The figure** compares two chips of similar size for about 600 V, both hot: a MOSFET with 120 mΩ and an IGBT with $V_0=1$ V and $r=25$ mΩ. The curves cross at

$$I = \frac{V_0}{R_{DS(on)}-r} = \frac{1}{0.095} = 10.5\ \text{A}$$

Below that current the MOSFET loses less, above it the IGBT. At 40 A the MOSFET would drop 4.8 V, the IGBT 2 V. This is why converters that often work at light load, for example in solar inverters and vehicles, gain from MOSFETs even at high voltage. The values are examples, not those of a certain part.

## 57. IGBT: Tail Current
The low on-state voltage of the IGBT comes from holes that flood the $n^-$ layer. This slide shows the price.

At turn-off the voltage rises first, then the current falls, as in every hard-switched device with an inductive load. The fast part of the fall is the channel current. What remains is the hole current of the bipolar part. The gate cannot stop it. The holes leave slowly or recombine with the lifetime $\tau$.

**Click 1:** the current is small, but it flows at the full voltage. The integral of an exponential function is its initial value times the time constant.

**Click 2:** $600 \cdot 4 \cdot 250\,\text{ns} = 0.6$ mJ. In the figure the first part of the turn-off costs about 1.25 mJ, so the tail adds one half to it. At 100 kHz the tail alone would heat the chip with 60 W, and this explains the usual limit of 20 to 30 kHz.

A shorter lifetime reduces the tail but raises the on-state voltage, the same compromise as in the diode. Manufacturers offer both kinds: devices for low frequency with low $V_{CE(sat)}$ and fast devices with a small $E_{off}$. The tail grows with temperature. The values here are assumed: 40 A, 60 ns voltage rise, 40 ns current fall, and a tail of 10 %.

## 58. IGBT Comparison
Compare these with the MOSFET table. The IGBT HGTG32N60E2 blocks 600 V and carries 32 A with 2.4 V. That corresponds to 0.075 Ω at rated current. The 500 V MOSFET APT5025BN has 0.25 Ω and drops 5.75 V at 23 A.

The last column shows the price: fall times of 0.3 to 0.6 µs, against some tens of nanoseconds for a MOSFET. Within the single-chip group, the 1200 V part again has the higher on-state voltage. The modules reach hundreds of amperes by putting many chips in parallel.

## 59. Data-Sheet Exercise
Use this 1200 V, 40 A device for a small loss estimate. Take from the data sheet $V_{CE(sat)}$ at your current and at high junction temperature, and the switching energies $E_{on}$ and $E_{off}$ with their test conditions.

$$P \approx V_{CE(sat)}\, I_{avg} + (E_{on}+E_{off})\, f_s\, \frac{V}{V_{test}}\frac{I}{I_{test}}$$

Then check the junction temperature with $R_{th(j-c)}$. Two more points to look up: the maximum gate voltage, and the time for which the device survives a short circuit, if it is specified.

## 60. Some New Transistor Technologies
Gallium nitride has a wide band gap of about 3.4 eV, against 1.1 eV for silicon. It withstands a critical field roughly ten times higher, so the blocking layer can be thinner and better conducting. The current flows laterally in a very mobile electron layer at the surface of the crystal.

The result is a very small gate charge and no body diode recovery. GaN transistors work at hundreds of kilohertz up to megahertz, mostly at 650 V and below. The fast edges demand careful layout: a few nanohenries in the gate loop already cause ringing. The packages in the picture have no long leads for this reason.

## 61. Some New Transistor Technologies
Silicon carbide also has a wide band gap, about 3.3 eV, and conducts heat about three times better than silicon. SiC MOSFETs for 650 to 1700 V combine the low switching loss of a MOSFET with voltages that used to belong to the IGBT.

The picture compares two power units for vehicles. Lower loss means a smaller heat sink, and higher switching frequency means smaller inductors and capacitors, so the whole converter shrinks, not only the chips. The driver needs more care: SiC devices often want about 18 V to turn on and a small negative voltage to stay safely off.

## 62. Some New Transistor Technologies
The map shows which device fits which power and switching frequency. Both axes are logarithmic.

- **Silicon IGBT and GTO:** highest power, low frequency.
- **Silicon and superjunction (SJ) MOSFET:** lower power, up to about 100 kHz.
- **SiC:** high power at tens to hundreds of kilohertz, for example traction inverters.
- **GaN:** lower power, up to megahertz.

The areas overlap, and there cost, efficiency and size decide. Every region slopes down to the right, because switching loss grows with frequency and leaves less room for conduction loss.

## 63. Si, SiC and GaN: Why Are They Better?
The advantage of wide-bandgap devices follows from one number, the critical field. A larger band gap means that electrons need more energy to start an avalanche.

**Table:** the layer thickness is $W = 2V/E_c$. For 1200 V it is 80 µm in silicon and 9.6 µm in SiC.

**Click 1:** this is the result of the slide "MOSFET: On-Resistance and Voltage Rating". The critical field enters with its third power.

**Click 2:** for SiC $(250/30)^3 = 580$. The lower mobility and permittivity of SiC take back a part, and about 330 remains. At 1200 V the ideal values are 153 mΩ·cm² for silicon and 0.45 mΩ·cm² for SiC.

**Click 3:** for the same resistance the chip can be much smaller. Its capacitances shrink, and so do the switching times and losses. A SiC MOSFET can therefore replace a silicon IGBT at 1200 V and has no tail current.

These are ideal limits of a vertical drift region. Real SiC MOSFETs have several times more resistance, mainly from the channel and the substrate. Superjunction silicon MOSFETs go below the silicon line. Commercial GaN transistors are lateral devices, so the GaN line shows only what the material allows. The material constants vary between sources: here $\mu$ is 1350, 950 and 1000 cm²/Vs.

## 64. Power Devices: Comparison
The upper row shows for every device its symbol, its on-state curve and its gate signal. The map below shows typical ranges of products on the market. Choose an example or move the sliders. The devices that fit are highlighted.

Read the cards as three questions.

- **Can the gate turn it off?** Not the diode and the thyristor. These two need a circuit in which the current reaches zero by itself. The GTO needs a large negative pulse.
- **Voltage or current?** Thyristor and GTO need a gate current. The others need only the charge of a gate capacitance.
- **Threshold voltage or only a resistance?** Devices with stored carriers have a threshold $V_0$ (orange point) and switch slowly. MOSFET and GaN behave like a resistor and switch fast.

The map follows from this. High voltage needs stored carriers, so the thyristor and the IGBT are on the left. SiC and GaN need a much thinner layer, so they reach high voltage without stored carriers.

- **HVDC line:** thyristors, many in series.
- **Motor drive:** 1200 V and 8 kHz, an IGBT.
- **Car charger:** 1200 V and 80 kHz, a SiC MOSFET.
- **Phone charger:** 650 V and 500 kHz, a GaN transistor.

The voltage is the rated voltage of the device, not the working voltage. A device can always switch slower than its range shows.
