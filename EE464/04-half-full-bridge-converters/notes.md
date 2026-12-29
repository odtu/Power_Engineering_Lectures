## 2. Full Bridge Isolating Converter
Four switches connect the primary to the source in both directions. $Sw_1$ and $Sw_2$ are diagonal: together they give $v_P=+V_s$. $Sw_3$ and $Sw_4$ give $v_P=-V_s$. The secondary with its centre tap, two diodes and $LC$ filter is the one of the push-pull converter.

An open switch blocks only $V_s$, because the closed switch in the same leg connects the middle of the leg to one rail. In the push-pull converter it is $2V_s$. The primary needs no centre tap and is used in both half periods. Four transistors and two floating gate drives are the price, which pays off from about 500 W upwards.

## 3. Full Bridge Converter: Operating Modes
The diagonal pairs work alternately. Each pair is on for $DT$, the second one half a period after the first. Between the pulses all switches are off for $\Delta=(\frac12-D)T$.

The two switches of one leg, $Sw_1$ with $Sw_4$ or $Sw_3$ with $Sw_2$, must never conduct together, because that short-circuits the source. This limits $D$ to less than 0.5, and in practice a dead time takes away a little more.

## 4. Full Bridge Converter: Operating Modes
The primary sees $+V_s$, zero, $-V_s$, zero. The average is zero, so the flux returns to its start value after each period without a reset winding.

The rectifier folds the negative pulses up. $v_x$ has pulses of height $V_sN_S/N_P$ and width $DT$, twice per period. Its ripple frequency is $2f_s$. Any small difference between the two pulses is a dc voltage across the winding and pushes the flux to one side. A capacitor in series with the primary or current-mode control prevents that.

## 5. Full Bridge Converter, live
With $V_s=100$ V, $N_P:N_S=20:10$ and $D=0.35$ the pulses of $v_x$ are 50 V high and the output is $2\cdot0.35\cdot50=35$ V.

Look at the interval $\Delta$: the inductor current divides between $D_1$ and $D_2$, and the ampere-turns cancel. Each switch blocks $V_s$, not $2V_s$. Then switch the topology to *Half bridge* without changing the other values and see the output fall to one half.

## 6. Full Bridge Converter
The average of $v_x$: two pulses per period, each with the height $V_s\frac{N_S}{N_P}$ and the width $DT$. Therefore

$$V_o=2V_s\frac{N_S}{N_P}D,\qquad D<0.5$$

It is the same formula as for the push-pull converter, because the voltage per primary turn is the same. The highest possible output is $V_sN_S/N_P$ at $D=0.5$. Choose the turns ratio so that this value, minus the diode drops, is still enough at the lowest input voltage.

**Click 1:** the figure compares the voltage of one switch. In the push-pull converter the open switch sees the source and the induced voltage of the other half winding, together $2V_s$. In the full bridge the other switch of the same leg connects the middle of the leg to a rail, so the open switch sees $V_s$. While all four switches are off, the two switches of a leg share $V_s$. The curves are ideal, without ringing.

## 7. Full Bridge Converter: Leakage Inductance
The formula of the last slide assumes an ideal transformer. A real one has a leakage inductance $L_{lk}$ in series with the primary, and its current cannot jump.

During $\Delta$ the load current circulates in both secondary diodes and the primary current is zero. When a pair of switches closes, the primary current rises with the slope $V_s/L_{lk}$. As long as it is smaller than $\frac{N_S}{N_P}I_o$, the second diode still conducts and short-circuits the secondary.

**Click 1:** the source voltage is applied, but it lies completely across $L_{lk}$. The output sees nothing of it.

**Click 2:** the lost area is $\frac{N_S}{N_P}V_s\,\Delta t$, twice per period. $V_s$ cancels. The voltage drop is proportional to the load current, like the drop across a resistor, but it causes no loss. It is the same effect as the commutation of a diode rectifier with source inductance.

**Click 3:** $D=0.4$. The ideal output is 40 V, the loss is 2.5 V or 6%. The controller corrects it with a larger $D$, so the turns ratio needs a reserve. A higher frequency makes the effect stronger.

After turn-off the current of $L_{lk}$ flows through the antiparallel diodes back into the source. That is the short pulse of opposite sign in $v_P$. The figure assumes a constant $I_o$ and neglects the magnetizing current.

## 8. Half Bridge Isolating Converter
Two capacitors replace the second leg. They divide the source voltage, so the middle point sits at $V_s/2$. The primary lies between this point and the middle of the switch leg.

$Sw_1$ on gives $v_P=+V_s/2$, $Sw_2$ on gives $-V_s/2$. The switches still block only $V_s$. An advantage is that the capacitors are in series with the primary, so they block a dc current and the flux cannot walk away. The drawback: at half the voltage the same power needs twice the primary current.

## 9. Half Bridge Converter: Operating Modes
$Sw_1$ and $Sw_2$ are in the same leg, so there must always be an interval between their pulses. Each is on for $DT$, shifted by half a period, with $\Delta=(\frac12-D)T$ between them.

The timing is identical to that of the push-pull converter. The difference lies only in the connection of the switches: here the voltage stress is $V_s$ instead of $2V_s$.

## 10. Half Bridge Converter: Operating Modes
The waveforms have the shape of the full bridge with half the amplitude. $v_P$ alternates between $+V_s/2$ and $-V_s/2$. After the rectifier the pulses have the height $\frac{V_s}{2}\frac{N_S}{N_P}$.

While $Sw_1$ conducts, the primary current discharges $C_1$ and charges $C_2$; with $Sw_2$ it is the other way round. The capacitors must be large enough that their voltage stays near $V_s/2$ during a pulse.

## 11. Half Bridge Converter, live
Follow the current while $Sw_1$ is on. It splits at the capacitors: about half of the primary current comes from the source, and the capacitors supply the rest.

With 100 V, 20:10 turns and $D=0.35$ the output is 17.5 V, half of the full bridge. To get the same output the transformer needs half as many primary turns. The transistors then carry twice the current, so the half bridge suits medium power and the full bridge high power.

## 12. Half Bridge Converter
Same average as before with $V_s/2$ in place of $V_s$:

$$V_o=2\cdot\frac{V_s}{2}\cdot\frac{N_S}{N_P}D=V_s\frac{N_S}{N_P}D,\qquad D<0.5$$

The formula looks like that of the forward converter, but the circuit is different: here the core works in both flux directions and the ripple frequency is $2f_s$. A comparison at equal $V_s$ and power: the full bridge has four switches with current $I$, the half bridge two switches with current $2I$. The total silicon is similar.

**Click 1:** the figure shows the primary side of both circuits for 1 kW, with rectangular currents. During the pulses, 80% of the time, the full bridge applies 400 V, so the current is $1000/(0.8\cdot400)=3.1$ A. The half bridge applies 200 V and needs 6.3 A.

## 13. Isolated Converters: Comparison
Five converters behind the same 400 V dc link, with the same core and 60 primary turns. The output filter is not drawn. Red is the first switch, orange the second switch or the reset, green the diodes alone.

**Switch voltage.** The curve belongs to $S_1$. The flyback switch blocks $V_d/(1-D)$, the switches of forward and push-pull converter block $2V_d$. In the bridges the open switch is clamped to the dc link, so transistors for 650 V (dashed line) are enough. A margin for the leakage spike comes on top. This is why offline supplies above a few hundred watts use bridges, while the push-pull converter is found behind batteries of 12 to 48 V. There it has another advantage: only one switch lies in the current path.

**Flux density.** Flyback and forward converter use one direction only. The flyback core never becomes empty here, because it stores the energy for the output. The other three use both directions and stay further away from $B_{sat}$. The half bridge puts only $V_d/2$ on the primary, so its swing is half as large. It could use half the turns.

**Move $D$.** The flyback voltage changes, the others do not. The flux swing grows with $D$ in all of them.

$V_o/V_d$ is valid for continuous conduction with $n=N_2/N_1$. The power ranges are rules of thumb, not limits. The two-switch versions of flyback and forward converter also block only $V_d$.

## 14. Dual Active Full Bridge (DAB) Converter
Replace the diodes of the secondary by a second active bridge. Now both sides can drive the transformer, so power can flow in both directions. Applications are battery chargers that also feed the grid, and storage systems.

Both bridges normally work with 50% duty and produce square waves. The leakage inductance of the transformer, or an additional one, lies between the two square waves. The **phase shift** $\varphi$ between them controls the power, like the load angle between two synchronous generators:

$$P=\frac{V_1V_2'}{\omega L}\,\varphi\left(1-\frac{|\varphi|}{\pi}\right)$$

MOSFET channels in place of diodes also remove the diode voltage drop (synchronous rectification).

## 15. DAB Converter, live
Move the phase shift. A positive $\varphi$ means that the secondary bridge lags, and power flows from $V_{in}$ to $V_{out}$. A negative $\varphi$ reverses the power without any change in the circuit. The maximum is at 90°.

The inductor current is the integral of $v_1-v_2'$. With equal voltages its top is flat. With a voltage ratio different from 1 the top is sloped, and the peak current grows for the same power. At a small phase shift one of the two bridges then loses zero-voltage switching: the info line below the controls shows when.

## 16. Dual Active Full Bridge (DAB) Converter
A reference design with an input of 36 to 60 V (negative supply) and an output of 54 V. Two full bridges with MOSFETs stand on the two sides of the isolation line. Optocouplers bring the gate signals to the secondary side and the feedback signal back to the controller.

Look at the inductor at the output. A pure DAB has none, because its series inductance at the transformer does the work. With an output inductor the circuit operates as an isolated full-bridge buck converter whose secondary bridge is a synchronous rectifier.

## 17. Dual Active Full Bridge (DAB) Converter
The board of the same design. The transformer with the yellow tape is in the middle, the output inductor with its thick copper wire at the right edge. The black parts beside the transformer are heat sinks for the two bridges.

The arrangement follows the circuit from left to right: input capacitors, primary bridge, transformer, secondary bridge, inductor. Short current loops between each bridge and its capacitors keep the stray inductance and the voltage spikes small.

## 18. Current Source Converter
All converters so far were **voltage-fed**: a large capacitor holds the input voltage constant, and the current takes whatever value the circuit asks for.

In a **current-fed** converter a large inductor holds the input current constant, and the voltage across the switches takes whatever value results. The two are duals: exchange voltage with current, capacitor with inductor, series with parallel, open with closed. The abbreviation on the slide should read CSI (current source inverter).

**The figure** shows both inputs. On the left the capacitor holds the voltage, and the current of the switches may jump. On the right the inductor holds the current, and the voltage of the switches may jump. "Large enough" means that the value changes only by a few percent during one switching period.

## 19. Current Source Converter
$L_x$ stands between the source and the centre tap. Its current $i_{L_x}$ is nearly constant and always has to find a way through $P_1$ or $P_2$ to ground.

If only $Sw_1$ is closed, the current enters the dot of $P_1$, and $D_1$ conducts on the secondary. If only $Sw_2$ is closed, the current passes $P_2$ in the opposite direction, and $D_2$ conducts. If both are closed, the current splits, the ampere-turns cancel, all winding voltages are zero, and $L_x$ charges from $V_s$.

## 20. Current Source Converter
Compare the circuit with the push-pull converter. The transformer, the switches and the diodes are the same. Only the inductor has moved from the output side to the source side.

This changes the character of the converter. An inductor at the output makes it a buck type; an inductor at the input makes it a boost type. The source current is now smooth, which is good for batteries and fuel cells. The output capacitor receives current pulses and must be larger.

## 21. Voltage Source Converter
The two rules are again duals.

- **Voltage-fed:** two closed switches short-circuit the capacitor. The current is limited only by stray resistance and inductance, and the transistors fail within microseconds. Therefore a **dead time** with both switches off is inserted.
- **Click 1, current-fed:** two open switches interrupt the inductor current. The inductor drives the voltage up until something breaks down. Therefore an **overlap time** with both switches on is inserted.

A current-fed converter also needs a safe way to switch off: the energy of $L_x$ has to go somewhere, for example into a clamp circuit.

**The figures** put numbers on both rules. With a stray inductance of 40 nH and 400 V the short-circuit current rises by $400/40\,\text{n}=10$ A in every nanosecond. After 100 ns it is 1000 A, or less if the transistor limits it by itself.

In the current-fed case only the output capacitance of the switches is left as a path. With 20 A and 500 pF the voltage rises by $20/500\,\text{p}=40$ V per nanosecond and passes the rating of the switches after some ten nanoseconds.

## 22. Current Source Converter: Operating Modes
Each switch is closed for more than half of the period, $D>0.5$, and the two signals are shifted by $T/2$. So there is always at least one closed switch.

In the red intervals both are closed. There are two of them per period, each with the length $(D-\frac12)T$. During this overlap $L_x$ charges from the source, like the on interval of a boost converter. In the rest of the time exactly one switch is open, for $(1-D)T$, and the energy goes to the output.

## 23. Current Source Converter: Operating Modes
$D_1$ conducts while $S_2$ is open, $D_2$ while $S_1$ is open. The height of each pulse is $i_{L_x}N_P/N_S$ and the width $(1-D)T$. During the overlap no diode conducts, and the output capacitor feeds the load.

The sum $i_x=i_{D1}+i_{D2}$ flows into the output. Its average is the load current:

$$I_o=2(1-D)\frac{N_P}{N_S}I_{L_x}$$

With equal input and output power this leads to the voltage ratio two slides later.

## 24. Current Source Converter, live
Three colours for three states: both switches closed, only $Sw_1$, only $Sw_2$. During the overlap the two halves of the current cancel in the core, and the winding voltage is zero.

With 100 V, 20:10 turns and $D=0.65$ the output is 71 V. Increase $D$: the output rises, as in a boost converter. Look at the peak switch voltage of about 286 V. The open switch sees the reflected output voltage twice, $2V_oN_P/N_S$, the main limit of this topology.

## 25. Current Source Converter
Volt-second balance of $L_x$ over half a period. During the overlap $(D-\frac12)T$ the inductor has $+V_s$; during $(1-D)T$ it has $V_s-V_oN_P/N_S$:

$$V_s\left(D-\tfrac12\right)+\left(V_s-V_o\tfrac{N_P}{N_S}\right)(1-D)=0\;\Rightarrow\;V_o=V_s\frac{N_S}{N_P}\cdot\frac{1}{2(1-D)}$$

At $D=0.5$ the gain is just the turns ratio; above that it rises like that of a boost converter. With the duty ratio of the inductor charging, $D'=2D-1$, the factor becomes $\frac{1}{1-D'}$, exactly the boost formula.

**Click 1:** the two areas A in the upper plot are equal. **Click 2:** solve for $V_o$. **Click 3:** the example of the live page.

**The lower plot** joins both converters. The voltage-fed push-pull converter works below $D=0.5$, the current-fed one above. At $D=0.5$ both have the gain $N_S/N_P$, because then exactly one switch is closed at any time.

## 26. PFC?
PFC means power factor correction: shape the line current so that it is a sine in phase with the voltage. The load then looks like a resistor to the grid.

**Answer to click 2:** a single-phase diode rectifier with a capacitor has a power factor of about 0.55 to 0.7. The displacement factor is nearly 1, but the current consists of short pulses, so the distortion factor is poor. Because $PF=\frac{1}{\sqrt{1+THD^2}}$ for $DPF=1$, a THD of 138% gives 0.59.

## 27. Diode Rectifier
The bridge conducts only while $|v_s|$ is higher than the capacitor voltage, that is close to the peak. In this short time the charge for the whole half period must flow, so the pulses are high. A larger capacitor makes $v_o$ smoother and the pulses even narrower.

The line current contains strong 3rd, 5th and 7th harmonics. They carry no useful power, heat the cables and flatten the peaks of the grid voltage. In a three-phase system the 3rd harmonics of all three phases add up in the neutral conductor.

## 28. Diode Rectifier, live
At 300 W and 230 V the rms current is 2.25 A although a resistive load would need only $300/230=1.30$ A. The power factor is $1.30/2.25=0.58$.

The bars show the harmonics of the current, the black marks the limits of the standard IEC 61000-3-2 for class D equipment. The plain rectifier exceeds them. Then press one of the *PFC* buttons: the pulses turn into a sine and the harmonics fall below the limits.

## 29. PFC required for many applications
**Computer supplies and LED drivers** are small, but there are millions of them, and all draw their pulses at the same moment. The standard IEC 61000-3-2 limits their harmonics, so most supplies above 75 W contain a PFC stage.

**Arc furnaces and welding machines** are large single loads with a strongly changing current. A better power factor means a lower line current for the same power. A welding machine with PFC can deliver more output from the same socket and fuse, which its user notices at once.

## 30. PFC Circuit
A diode bridge without a large capacitor is followed by a boost converter. After the bridge the voltage is $|v_s|$. The controller makes the inductor current $i_L$ follow the shape of $|v_s|$. Then the line current $i_s$ is a sine in phase with $v_s$.

Why a boost converter? Its inductor is at the input, so the current is continuous and can be controlled directly. It works also when $|v_s|$ is close to zero, because it steps up. The condition is that $V_o$ stays above the peak, so 380 to 400 V is usual for a 230 V grid (peak 325 V). The duty ratio changes over the period: $D=1-|v_s|/V_o$.

## 31. PFC Current
**Upper plot:** the inductor current follows a rectified sine, with a high-frequency ripple around it. **Lower plot:** the bridge folds it out again, and the line current is a sine proportional to $v_s$. A small filter at the input removes the ripple.

This is continuous conduction mode with a fast current loop and a reference $k|v_s|$. A second, slow loop adjusts $k$ so that $V_o$ stays constant. It must be slow, below about 20 Hz: the output voltage has a ripple of 100 Hz, and a fast loop would react to it and distort the current.

## 32. PFC Current: Duty Cycle and Ripple
The mains voltage changes slowly compared with the switching frequency. In each switching period the converter is an ordinary boost converter with the input voltage $|v_s|$, so $V_o/|v_s|=1/(1-D)$.

The duty ratio starts near 1 at the zero crossing and has its minimum at the peak: $1-325/400=0.19$.

**Click 1:** during the on time $|v_s|$ lies across $L$ for $D/f_s$. **Click 2:** the product $|v_s|(V_o-|v_s|)$ is largest when both factors are equal, at 200 V. This value is used to choose the inductor.

**Click 3:** the figure is for 230 V, 1 kW, so the peak of the average current is 6.1 A. The ripple is 2 A at 200 V but only 1.2 A at the peak of the voltage. Near the zero crossing the average current is smaller than half of the ripple. There the converter enters DCM, and a small distortion remains in the line current.

## 33. PFC Current
In **critical conduction mode** the transistor turns on again exactly when the inductor current reaches zero. The current consists of triangles that touch each other.

The peak of each triangle is $\frac{|v_s|t_{on}}{L}$. With a *constant* on time the peaks follow the voltage by themselves. The average of a triangle is half its peak, so the average current is a sine too (dashed line). No multiplier and no fast current loop are necessary.

The diode turns off at zero current, without reverse recovery. In return the peak current is twice the average, and the switching frequency varies over the line period. CrM is common up to about 300 W. It is the border to DCM, not DCM itself.

## 34. PFC Current, live
Use the three buttons for *No PFC*, *CCM* and *CrM* at the same power. In CCM the width of the orange band is the ripple; reduce $L$ or $f_s$ (button *More*) and it becomes wider. In CrM the band reaches from zero to twice the average.

The lowest plot shows something that no PFC can avoid. The power from a single-phase grid pulsates with $\sin^2\omega t$, while the load takes constant power. The output capacitor takes the difference, so $v_o$ has a ripple with 100 Hz.

## 35. PFC: Output Capacitor
A perfect power factor has a price. Sinusoidal voltage times sinusoidal current gives a power that pulsates between zero and $2P_o$ with twice the mains frequency. The load wants constant power.

**Click 1:** the capacitor stores the difference. In the figure it charges in the blue areas and discharges in the red ones.

**Click 2:** integrate $-P_o\cos2\omega t$. The voltage ripple has the amplitude $\frac{P_o}{2\omega CV_o}$, and the peak-to-peak value is twice that. The approximation is that $v_o$ stays close to $V_o$. The figure is solved without it, and the difference cannot be seen.

**Click 3:** $\frac{1000}{314\cdot470\,\mu\cdot400}=17$ V. Neither the switching frequency nor the inductor appears in the formula. That is why the electrolytic capacitor stays the largest part of a single-phase supply. A three-phase PFC does not have this problem, because the total power of three phases is constant.

The ripple also explains the slow voltage loop: a controller that reacts to 100 Hz would distort the current.

## 36. PFC Effect
An oscilloscope record. The light blue trace is the ac input voltage, the dark blue trace the charging current. Without PFC the current comes in short pulses near the voltage peaks. With PFC it is nearly a sine in phase with the voltage.

The dark trace on the right is thicker near the peaks. That is the switching ripple of the inductor current, which the oscilloscope draws as a band. Look also at the voltage on the left: the pulses pull down its peaks slightly.

## 37. PFC Alternatives: Bridgeless PFC
In the standard circuit the current always passes three semiconductors: two bridge diodes, and then the switch or the boost diode. The bridge diodes alone cost about 2 V, which is around 1% of the power at 230 V and 2% at 115 V.

The bridgeless circuit integrates the boost converter into the bridge. $S_1$ and $S_2$ replace the lower diodes, $L_1$ moves to the ac side. Now only two devices conduct at any time. The disadvantage is noise: the output rails jump against the grid with the switching frequency, and this common-mode voltage needs a better EMI filter. The version with two inductors on the next slide reduces it.

## 38. PFC Alternatives: Bridgeless PFC
**(a) Positive half-cycle.** $Q_1$ on (solid line): the current flows through $L_1$, $Q_1$, and back through $D_4$, the body diode of $Q_2$, and $L_2$. The inductors charge. $Q_1$ off (dashed line): the current goes through $D_1$ into the output capacitor and returns through $D_4$.

**(b) Negative half-cycle.** The roles change: $Q_2$ switches, and $D_2$, the body diode of $Q_1$, carries the return current. $Q_2$ off: the current goes through $D_3$ into the output.

So one half works as a boost converter for each half-cycle. If the inactive transistor is turned on as well, its channel carries the return current with less loss than the body diode.

## 39. PFC Alternatives: Totem-Pole Bridgeless PFC
One leg switches fast (SiC transistors), the other leg only follows the polarity of the grid. In circuit (a) the slow leg has two diodes, in circuit (b) two silicon MOSFETs, which replace the diode drop by a small resistance.

In CCM the body diode of one fast transistor conducts just before the other turns on. The reverse recovery of a silicon MOSFET would cause a large loss here. SiC and GaN devices recover almost no charge, and this made the totem-pole circuit practical. It has the fewest parts and the best efficiency of the PFC circuits shown.

## 40. PFC Alternatives: Totem-Pole Bridgeless PFC
**Positive half cycle.** $S_{D2}$ is on for the whole half cycle and connects the lower ac terminal to the negative rail.

**(a)** $S_2$ is on: the grid voltage lies across $L$ and the current rises. The load is fed by the capacitor. $S_2$ is the active switch of the boost converter, with $D=1-|v_s|/V_o$.

**(b)** $S_2$ is off: the current goes through $S_1$ into the capacitor and the load and returns through $S_{D2}$. $S_1$ works as the synchronous boost diode. Only two devices are in the path in both states.

## 41. PFC Alternatives: Totem-Pole Bridgeless PFC
**Negative half cycle.** Now $S_{D1}$ is on and connects the lower ac terminal to the *positive* rail. The two fast switches exchange their roles.

**(a)** $S_1$ is on: the current rises in the opposite direction, through $S_{D1}$, $S_1$ and $L$. **(b)** $S_1$ is off: the current flows through $S_{D1}$ into the capacitor and returns through $S_2$ and $L$.

The critical moment is the zero crossing. The slow leg changes over, and the duty ratio of the active switch jumps from almost 1 to almost 0 for the same transistor. Without a soft start of the pulses a current spike appears there.

## 42. Totem-Pole PFC, live
The switching frequency is drawn much too low so that single pulses are visible; a real converter has many hundreds of them per line cycle.

Orange path: the inductor charges, no current in the capacitor branch. Green path: the inductor feeds the output. Follow the four gate signals. $S_1$ and $S_2$ are always complementary, and $S_{D1}$ and $S_{D2}$ change only at the zero crossings. Near the zero crossing the active switch is on almost all the time, near the peak only for a short time. A higher $V_o$ increases its duty ratio.

## 43. Commercial PFC Controllers
A PFC controller contains the voltage loop, the current loop or the zero-current detection, the gate driver and the protection. When you choose one, look first at the operating mode: CrM controllers for small power, CCM controllers for a few hundred watts and more.

Then open the data sheet and find the blocks of the control diagram on the right: voltage error amplifier, multiplier (or its replacement), current amplifier and PWM comparator.

**The figure** shows the blocks of a CCM controller. The voltage controller compares $V_o$ with its reference and gives the size $k$ of the current. The multiplier gives it the shape of $|v_s|$. The current controller makes $i_L$ follow the product $i_L^*=k\,|v_s|$ and drives the PWM. The two loops are far apart in speed: the current loop must follow the 100 Hz half waves with their sharp corners, the voltage loop must ignore them. The frequencies are typical values for a switching frequency near 100 kHz. In a CrM controller a comparator for the zero of the current replaces the current controller.

## 44. PFC Application Study: Welding Circuit
Read the diagram in three parts.

**Input stage:** diode bridge and boost converter ($L_b$, $S_b$, $D_b$, $C_b$). Its control unit has two loops. The voltage controller sets the amplitude, the multiplier shapes it with $|v_s|$, and the current controller makes $i_s$ follow.

**Output stage:** three full bridges with their inputs in parallel. The rectified outputs are in parallel too, because welding needs a low voltage and a very high current. The modules share the current.

**Output control:** a voltage and a current controller compete, and the smaller signal wins. In normal operation the voltage is controlled; when the electrode touches the work piece, the current controller limits the short-circuit current to $I_{SC}^*$.

## 45. Multi-Quadrant DC Converters
The vertical axis is the output voltage, the horizontal axis the output current. The example is an electric car with a dc machine. $V_o$ sets the speed and $I_o$ the force.

- **I:** $V_o=48$ V is higher than $E=40$ V. The current flows into the machine, and the car drives forwards.
- **II:** the car still moves forwards, so $E$ is still 40 V. The converter lowers $V_o$ to 32 V. Now the current reverses, the force brakes the car, and 512 W flow back to the battery.
- **III:** both signs change. The car drives backwards, and the power is positive again.
- **IV:** the car moves backwards and brakes.

In I and III the converter **delivers** power, in II and IV it **takes power back**.

The small planes at the bottom show which converter reaches the chosen quadrant. Type A is a buck converter, type B a boost converter from the load to the source, type C both together. Only the full bridge reaches all four. The next slides show these circuits.

## 46. First Quadrant Converter
This is the buck converter. With the chopper CH closed the load has $V_s$; with CH open the load current free-wheels through $D$ and the voltage is zero. The average is $V_o=DV_s$.

Voltage and current are both positive or zero, never negative. The current cannot reverse, because CH and $D$ conduct in one direction only. A dc motor on this converter can accelerate, but it cannot brake electrically; it can only coast.

## 47. Second Quadrant Converter
Here the load, with its internal voltage $E$, is the source of the energy. CH closed: $E$ drives a rising current through $L$, $R$ and CH. CH open: the inductor pushes the current through $D$ into $V_s$.

This is a boost converter seen from the load. Energy flows from the lower voltage $E$ to the higher $V_s$. The voltage $V_o$ is positive, and the current is negative against the arrow $i_o$. That is regenerative braking: the motor works as a generator and feeds the battery.

## 48. Two Quadrant Converter
Types A and B in one circuit. $CH_1$ with $D_1$ is the buck converter for positive current, $CH_2$ with $D_2$ is the boost converter for negative current. $V_o$ is always positive.

The two switches work as a complementary pair, so the average voltage is $V_o=DV_s$ for *both* current directions. The current is $I_o=\frac{V_o-E}{R}$: positive if $DV_s>E$, negative if $DV_s<E$. The change between motoring and braking needs no switching of modes. The current may be positive or negative here, not only negative as the text says. This circuit is one leg of every bridge converter.

## 49. First and Fourth Quadrant Converter
The two switches are on one diagonal, the two diodes on the other.

- $S_1$ and $S_2$ on: $v_{ab}=+V_{in}$, the current rises.
- Both off: the current continues through $D_1$ and $D_2$, $v_{ab}=-V_{in}$, and energy returns to the source.
- Only one switch on: the load is short-circuited, $v_{ab}=0$.

The current flows only from $a$ to $b$, but the average voltage can have both signs: $V_o=(2D-1)V_{in}$ when both switches work together. To stay in the fourth quadrant the load must supply energy, so $E$ must be reversed. The magnetizing winding of the two-switch forward converter uses the same circuit.

## 50. Full-Bridge (Four Quadrant) DC-DC Converter
Four switches connect the load to the source in either direction.

- $S_1$, $S_2$: $v_o=+V_{dc}$
- $S_3$, $S_4$: $v_o=-V_{dc}$
- $S_1$, $S_3$ or $S_4$, $S_2$: $v_o=0$

$S_1$ with $S_4$, or $S_3$ with $S_2$, would short-circuit the source. The switches must carry current in both directions, so that voltage and current can have any combination of signs. The next slide shows how a transistor with an antiparallel diode does it.

## 51. Full-Bridge (Four Quadrant) DC-DC Converter
Each switch is a transistor with a diode across it. The bridge consists of two legs A and B, and each leg is a two-quadrant converter. The output is the difference of the leg voltages:

$$v_o=v_{AN}-v_{BN}$$

The state of a leg fixes its voltage, whatever the current direction is. If $T_{A+}$ is on, $v_{AN}=V_d$: a positive $i_o$ flows through $T_{A+}$, a negative one through $D_{A+}$.

The small plot shows that all four quadrants are possible. Note its axes: here $v_o$ is horizontal and $i_o$ vertical, the opposite of slide 45, so the numbers of quadrants 2 and 4 change places.

## 52. Control of Full-Bridge Converter
Both methods compare a control voltage with a triangular carrier and give the same average output voltage $V_o$ (red). They differ in how the two legs are driven. In the figure $V_o=0.4V_d$ in both cases.

**Bipolar:** both legs switch at the same instant, always in opposite directions. The output jumps between $+V_d$ and $-V_d$.

**Unipolar:** each leg has its own comparison. When both legs are high or both are low, the output is zero. So the output jumps only between $0$ and $+V_d$, and there are two pulses in every period. The next slides compare the waveforms and the ripple.

## 53. Bi-polar Voltage Switching
The switches work in diagonal pairs: $(T_{A+},T_{B-})$ and $(T_{A-},T_{B+})$. The two pairs are complementary, so one of them is always on (apart from the dead time).

There is no state with zero voltage. The load sees the full $+V_d$ or the full $-V_d$ even if the wanted average is zero. Then both intervals have the same length, and the ripple current is at its maximum.

**The figure** shows both states with the path of a positive load current. In state 1 the source feeds the load through $T_{A+}$ and $T_{B-}$. In state 2 the current keeps its direction, because the load is inductive. It now flows through the antiparallel diodes of $T_{A-}$ and $T_{B+}$ back into the source. In both states the source current equals $\pm i_o$; it is never zero.

## 54. Bi-polar Voltage Switching
One comparison controls all four switches. If $v_{control}>v_{tri}$, the pair $(T_{A+},T_{B-})$ is on; otherwise $(T_{A-},T_{B+})$.

The triangle reaches $v_{control}$ at the time $t_1=\frac{v_{control}}{\hat V_{tri}}\cdot\frac{T_s}{4}$ after its zero crossing. The on time of the first pair in one period is $\frac{T_s}{2}+2t_1$, so its duty ratio is

$$D_1=\frac12\left(1+\frac{v_{control}}{\hat V_{tri}}\right)$$

$v_{AN}$ and $v_{BN}$ are always complementary.

## 55. Bi-polar Voltage Switching
Subtract the two leg voltages. $v_o$ is $+V_d$ while $(T_{A+},T_{B-})$ is on and $-V_d$ while $(T_{A-},T_{B+})$ is on. Each step has the height $2V_d$.

The dashed line is the average $V_o=(2D_1-1)V_d$. In the figure $v_{control}=0.6\,\hat V_{tri}$, so $D_1=0.8$ and $V_o=0.6V_d$. The output pulses have the frequency $f_s$.

"On-state" names the devices that receive a gate signal. Whether the transistor or its diode carries the current depends on the sign of $i_o$.

## 56. Bi-polar Voltage Switching, live
With $v_{control}=0.4$ and $V_d=100$ V the average is 40 V. The current ripple is 8.4 A at 5 kHz; remember this number for the unipolar case.

Set $v_{control}$ to zero: the average disappears, but the output still jumps between $\pm100$ V, and the ripple is at its maximum. Then change $e_a$ until the average current is negative. The output voltage stays the same, and the diodes take over a part of the conduction. The operating point is now in another quadrant.

## 57. Bi-polar Voltage Switching
Insert $D_1$ into $V_o=(2D_1-1)V_d$:

$$V_o=V_d\,\frac{v_{control}}{\hat V_{tri}}$$

The bridge is a linear amplifier with the gain $V_d/\hat V_{tri}$. The output follows the control voltage from $-V_d$ to $+V_d$ and does not depend on the load current, because in every instant the state of the switches defines the voltage. A dc converter without this property, such as a buck converter in DCM, would need a different formula.

**Clicks 1 and 2** combine the duty ratio of slide 54 with the average of slide 55. **The figure** shows the result as a characteristic. The line passes through zero, where $D_1=0.5$: the output still switches, but its average is zero. Beyond $\pm\hat V_{tri}$ the triangle no longer crosses the control voltage, the switching stops and the output stays at $\pm V_d$.

## 58. Uni-polar Voltage Switching
Leg A compares the triangle with $+v_{control}$, leg B with $-v_{control}$. Within each leg the switches are still complementary.

**Click 1:** four combinations are possible. If both upper or both lower switches are on, the load is short-circuited through one rail and $v_o=0$. The load current circulates there and the source current is zero. These two zero states are the difference to bipolar switching.

**The figure:** the upper two states are those of bipolar switching. In the lower two the red path does not pass the source. For positive $i_o$ the current circulates through one transistor and one diode: $T_{A+}$ and the diode of $T_{B+}$, or $T_{B-}$ and the diode of $T_{A-}$.

## 59. Uni-polar Voltage Switching
$T_{A+}$ is on while $v_{control}>v_{tri}$. $T_{B+}$ is on while $-v_{control}>v_{tri}$. So $v_{AN}$ goes to zero around the positive peak of the triangle, and $v_{BN}$ goes high around the negative peak.

The duty ratios are $D_A=\frac12\left(1+\frac{v_{control}}{\hat V_{tri}}\right)$ and $D_B=1-D_A$. Each leg alone looks like the leg of the bipolar case. The new effect comes from the time shift between the legs: their edges no longer coincide.

## 60. Uni-polar Voltage Switching
$v_o$ is $V_d$ only while $v_{AN}$ is high and $v_{BN}$ is low. That happens twice per period, for $2t_1$ each time, around the zero crossings of the triangle.

The states follow the order $(T_{A+},T_{B-})$, $(T_{A-},T_{B-})$, $(T_{A+},T_{B-})$, $(T_{A+},T_{B+})$. Each change needs switching in one leg only. The output pulses have the frequency $2f_s$, although every transistor switches with $f_s$, and each step is $V_d$ instead of $2V_d$. The average is $V_o=\frac{4t_1}{T_s}V_d$.

## 61. Uni-polar Voltage Switching, live
Same data as in the bipolar case: 100 V, $v_{control}=0.4$, 5 kHz, average 40 V. The current ripple is now 2.4 A instead of 8.4 A, with the same number of switching events per transistor.

Set $v_{control}$ to zero. Both legs then switch at the same moments, the output voltage is zero all the time and there is no ripple at all. Change the sign of $v_{control}$: the pulses become negative.

## 62. Uni-polar Voltage Switching
The average is the same as for bipolar switching: $V_o=(D_A-D_B)V_d=V_d\frac{v_{control}}{\hat V_{tri}}$.

**Click 1** asks the class. **Click 2** gives the answer: the point is the ripple.

- The effective switching frequency at the output is $2f_s$, without additional switching loss.
- The voltage steps are $V_d$ instead of $2V_d$.

Both make the current ripple smaller, so the filter can be smaller as well. The disadvantage is a common-mode voltage: in the zero states both output terminals jump together between the rails, which can disturb the environment and stress the motor bearings.

**The figure** is calculated for the data of the live pages: 100 V, 5 kHz, 1 mH, average 40 V. The load is an inductance with a constant back-emf, and its resistance is neglected. The current ripple is 8.4 A with bipolar and 2.4 A with unipolar switching.

## 63. Ripple Comparison
Homework, with $x=V_o/V_d$. The ripple is what remains after the average is removed: $V_{r,rms}=\sqrt{V_{o,rms}^2-V_o^2}$.

**(a) Bipolar:** $v_o=\pm V_d$ always, so $V_{o,rms}=V_d$ and $\frac{V_{r,rms}}{V_d}=\sqrt{1-x^2}$.

**(b) Unipolar:** $v_o=V_d$ for the part $|x|$ of the time and zero otherwise, so $V_{o,rms}^2=|x|V_d^2$ and $\frac{V_{r,rms}}{V_d}=\sqrt{|x|-x^2}$.

At $x=0.4$ this gives 0.92 against 0.49. The largest values are 1.0 at $x=0$ and 0.5 at $x=0.5$. In addition the unipolar ripple has twice the frequency, so the current ripple differs even more.

## 64. Ripple Comparison: Current Ripple
The last slide gives the ripple of the *voltage*. For the load the ripple of the *current* counts, and there the higher frequency helps as well.

The load is an inductance $L$ with a constant back-emf, its resistance is neglected. Then $\Delta i_o$ is the voltage across $L$ during one pulse, times the length of the pulse, divided by $L$.

**Click 1:** in bipolar switching there is one positive pulse per period with the length $D_1T_s=\frac{1+x}{2}T_s$. The product $(1-x)(1+x)$ gives $1-x^2$.

**Click 2:** in unipolar switching there are two pulses per period, each with half of the total on time $|x|T_s$. The formula is written for both signs of the output.

**Click 3:** the largest bipolar ripple appears at $x=0$ and is $\frac{V_d}{2Lf_s}$. The largest unipolar ripple appears at $|x|=0.5$ and is $\frac{V_d}{8Lf_s}$. A filter inductor for unipolar switching can be four times smaller.

**Click 4:** here $\frac{V_d}{2Lf_s}=10$ A, so the factors are $0.84$ and $0.24$. The dots are results of the time simulation and lie on the curves.

## 65. Dead Time (Blanking Time)
A transistor needs time to turn off. The upper curves are the gate signals, the lower curves show when the devices really conduct.

**Left:** both gates change at the same instant. The new device turns on before the old one is off. For a moment both conduct and short-circuit the dc link (**shoot-through**, orange).

**Right:** each turn-on is delayed by the dead time $t_\Delta$. Turn-off is not delayed. Now one device is off before the other turns on. The dead time must be longer than the turn-off time.

Typical values are a few microseconds for IGBTs, some hundred nanoseconds for silicon MOSFETs and less for SiC and GaN. During the dead time both transistors are off, and one of the diodes carries the load current.

## 66. Dead Time
During the dead time the **current direction** decides the output voltage of the leg: with positive $i_o$ the lower diode conducts, with negative $i_o$ the upper one. Each leg loses or gains $\frac{t_\Delta}{T_s}V_d$ on average. For the full bridge

$$\Delta V_o=\frac{2t_\Delta}{T_s}V_d$$

with a sign opposite to $i_o$. Example: 1 µs at 20 kHz gives $2\cdot0.02=4\%$ of $V_d$.

The error jumps when the current changes its sign. In an inverter this produces low-order harmonics (5th, 7th) near the zero crossings of the current. Controllers measure the current and correct $v_{ref}$ by the known error. Pulses shorter than the dead time vanish completely.

**The figure** shows one leg with positive load current. The violet bands are the dead times: both transistors are off. The current flows through the lower diode, and $v_{AN}$ stays zero. So each pulse starts later by $t_\Delta$ and ends in time. The third pulse is shorter than $t_\Delta$ and disappears completely.

With negative load current the upper diode conducts in the dead time, and each pulse becomes *longer* by $t_\Delta$. **Click 1:** in the full bridge one leg loses and the other one gains, therefore the factor 2: $2\cdot0.02\cdot400=16$ V.

## 67. Full Bridge as a DC Converter
A constant reference from the potentiometer is compared with the triangular carrier. The comparator output is high while the reference is above the triangle, so a higher reference gives wider pulses. The carrier sets the switching frequency, the reference the duty ratio.

With a constant reference all pulses are equal, and the bridge gives a dc voltage of either polarity. This is the drive for a dc motor with forward and reverse operation. The comparator output passes a dead-time circuit before it reaches the gates.

## 68. Full Bridge as an Inverter
**Click 1:** the circuit stays the same, only the reference changes with time. The red curve is the sinusoidal reference, the gray one the carrier, and the red pulses below are the result. The pulses are wide where the reference is high and narrow where it is low.

If the carrier is much faster than the reference, the reference is practically constant during one switching period. The average of each period then follows the formula of the dc converter, $v_{o,avg}(t)=V_d\frac{v_{ref}(t)}{\hat V_{tri}}$. The load inductance filters the pulses, and a nearly sinusoidal current remains.

## 69. Full Bridge as an Inverter, live
Unipolar switching with a sinusoidal reference, amplitude ratio $m_a=0.8$ and 15 carrier periods per output period. The fundamental of the output (dashed) has the peak $0.8V_d=80$ V.

Change $m_a$: the amplitude follows in proportion. Change $m_f$: the amplitude stays, and the current becomes smoother. Compare with *Bipolar* at the same settings and look at the current ripple. Then add dead time and watch the fundamental become smaller.

## 70. Full Bridge as an Inverter
Bipolar sine PWM: the output jumps between $+V_d$ and $-V_d$. Around the positive peak of the reference the positive pulses are wide; around the negative peak the negative ones are. The local average of the pulses is the sine.

The spectrum contains the wanted fundamental and groups of harmonics around the carrier frequency and its multiples. They are far from the fundamental, so a small filter removes them. The lecture on inverters treats modulation ratio, harmonics and overmodulation in detail.
