## 2. Regulated Power Supplies
A regulated supply must hold its output voltage constant while the input voltage, the load and the temperature change. Feedback does this job.

Isolation protects the user from the grid, allows different grounds on both sides and lets one transformer make several outputs. The last three points work against each other. A higher switching frequency makes transformer and filter smaller, but it increases the switching loss. A cheap device costs efficiency, and lost power needs a bigger heat sink. Every topology of this lecture is another compromise between these five points.

## 3. Linear Regulators
The photo shows a 7805, a three-terminal regulator for 5 V. Its pins are input, ground and output. Inside, a transistor in series with the load acts as an adjustable resistor and drops the difference between input and output.

The input current is almost equal to the output current, so the best possible efficiency is $\eta=V_o/V_{in}$. From 12 V to 5 V at 1 A the regulator burns $7\,\text{V}\cdot1\,\text{A}=7$ W to deliver 5 W: 42%. The metal tab is there for the heat sink.

## 4. Linear Power Supplies
The line-frequency transformer steps the voltage down and isolates. The rectifier with its capacitor makes $v_d$. The transistor in series absorbs whatever is too much, $v_{CE}=v_d-V_o$. The error amplifier compares $V_o$ with $V_{o,ref}$ and adjusts the base current, so the transistor behaves like the variable resistor drawn above it.

In the lower plot the shaded band is the range of $v_d$: ripple plus grid tolerance. The design rule is $V_{d,min}>V_o$ at the lowest grid voltage and full load, plus a margin for the transistor. At high grid voltage the whole distance between band and $V_o$ becomes heat.

## 5. Linear Power Supplies
- **Transformer:** from $V=4.44fN\hat BA_c$, the area times the turns is proportional to $1/f$. At 50 Hz the core is large and heavy.
- **Loss:** the transistor conducts the full load current while a voltage stands across it, $P=(V_d-V_o)I_o$.
- **Efficiency:** the tolerance of the grid forces a high $V_d$, which leaves 30 to 60%.
- **Advantage:** no fast switching, so there is hardly any electromagnetic interference and very little output ripple. Sensitive analog circuits and measuring instruments still use linear regulators, often behind a switching supply that does the rough work.

**The figure** is an example with 5 V and 1 A. The transistor needs some voltage of its own, and the capacitor voltage has a ripple. So $V_d$ must be at least 8 V when the grid is 15% low. At the nominal grid voltage it is then 9.4 V, and at +10% it is 10.4 V. The current is the same in the transistor and in the load, therefore the power divides like the voltages: 5 W for the load, the rest is heat. The losses of transformer and rectifier come on top, which leads to the 30 to 60% of the slide.

## 6. Switching DC Power Supply
The grid voltage is filtered and rectified directly, without a 50 Hz transformer. A transistor chops the dc voltage at high frequency, a small high-frequency transformer isolates and scales it, and a second rectifier with filter makes dc again.

The red dashed line is the isolation boundary. Power crosses it through the HF transformer. The control signal must cross it too: the error amplifier sits at the output, the transistor at the input. A signal transformer does this here; an optocoupler is the common alternative. A direct wire across the line would destroy the isolation.

## 7. Switching DC Power Supply
One transformer with several secondaries gives several isolated voltages from one switch. There is only one duty ratio, so the feedback can regulate only one output, here $V_{o1}$.

The other outputs follow the turns ratio approximately. Their voltages move when the load of any output changes, because of winding resistance, diode drops and leakage inductance. This is called **cross regulation**. Outputs that need more accuracy get a small post-regulator, for example a linear regulator with a low voltage drop.

## 8. Case Study
The photo shows the opened charger of a laptop. Almost the whole volume belongs to passive parts: transformer, inductors, electrolytic capacitors and the input filter. The transistors are small in comparison.

This is why designers want a higher switching frequency: it shrinks the magnetic parts and the filter capacitors. The text behind the link explains the board part by part and is worth reading with the block diagram of slide 6 beside it.

## 9. Apple Charger Teardown
Find the blocks of slide 6 on the board:

- **Input:** pins, fuse, X capacitor, filter inductors, bridge rectifier.
- **PFC circuit:** boost inductor, transistor, diodes, and the large PFC capacitor. It makes the line current sinusoidal; see the lecture on bridge converters.
- **Primary:** drive transistors, resonant capacitor, transformer.
- **Secondary:** diodes and filter capacitors for the low dc voltage.

The optoisolator carries the feedback signal across the isolation boundary. The resonant capacitor and the pair of drive transistors point to a resonant converter, not a simple flyback, which suits this higher power.

## 10. New Versions of Chargers
These links show two things that changed. **GaN transistors** switch faster with less loss than silicon ones, so the frequency can rise and the charger shrinks. **USB Power Delivery** lets the device ask the charger for a voltage: the two negotiate over the cable, and the charger then moves its output voltage.

For the converter this means a wide range of output voltage, and therefore a wide range of duty ratio, at good efficiency. A charger of 20 W is a typical flyback application.

## 11. Flyback Converter
The photo shows a small isolated converter. The transformer in the middle is the largest part, with a tape around the core. The capacitors stand at the input and the output, and the small white part at the board edge has the shape of an optocoupler.

The flyback is the most common isolated topology below about 100 W, because it needs only one transistor, one diode, one magnetic part and one output capacitor. The next slides derive it from the buck-boost converter.

## 12. Flyback Converter Evolution
Start with the buck-boost converter of EE463. When $Q_1$ is on, the inductor takes energy from the source. When it is off, the inductor gives its energy to the output through $D_1$. The output polarity is inverted, so the + sign is at the bottom.

Source and load are never connected to each other at the same time. All energy passes through the inductor. That property makes isolation possible in the next steps.

## 13. Flyback Converter Evolution
Wind the inductor with two wires side by side and connect them in parallel at both ends. Nothing changes electrically: same core, same number of turns, same flux, same voltage. Each wire carries part of the current.

The dots mark ends with the same polarity. Both are at the top here because both wires run together in the same direction. They only say how the wires are wound, not how the current flows.

## 14. Flyback Converter Evolution
Now cut the connections between the two wires. The left wire stays with the source and the transistor, the right wire with the diode and the load. The circuit still works, because the wires never had to conduct together: the left one conducts while $Q_1$ is on, the right one while $D_1$ is on.

The **flux** cannot jump. When the left current stops, the right current starts at the value that keeps the ampere-turns constant. The converter is now isolated. $L_M$ is the inductance of the old inductor.

## 15. Flyback Converter Evolution
Two last changes:

- A turns ratio $1:n$ shifts the output voltage, so the duty ratio can stay near a comfortable value even for a large step.
- Turning the secondary round (its dot is now at the bottom) and reversing the diode gives a positive output voltage.

$Q_1$ moves to the lower side of the primary, where its source is connected to the negative input terminal and the gate drive is simple. The dots are now at opposite ends, and this is the mark of a flyback converter. If you copy the dots wrongly, you build a different converter.

## 16. Back to EE361
In an ideal transformer both windings see the same flux, so $\frac{v_1}{v_2}=\frac{N_1}{N_2}$. The core needs no magnetizing current, so the ampere-turns cancel: $N_1i_1=N_2i_2$ with the arrows of the figure.

The dot rule in one sentence: **a current that enters a dot at one winding makes a current leave the dot at the other winding, and all dotted ends are positive at the same time.** An ideal transformer stores no energy. What enters on the left leaves on the right in the same instant.

## 17. Back to EE361
The core shows where the dots come from. Current $i_1$ enters the upper terminal and crosses the front of the left limb. With the right-hand rule the flux goes up in the left limb and down in the right limb.

A current that enters the *upper* terminal of the right winding would also drive the flux down there. Both upper terminals therefore support the same flux direction and both get a dot. The real $i_2$ leaves the upper terminal, so it opposes the flux of $i_1$, as Lenz's law demands.

## 18. Back to EE361
The real transformer adds the following parts:

- $r_1$, $r_2$: winding resistances (copper loss)
- $L_1$, $L_2$: leakage inductances, flux that links only one winding
- $L_m$: magnetizing inductance, the current that builds the common flux
- $r_m$: core loss

At high switching frequency the leakage inductance matters more than the resistance. Its energy has nowhere to go when the transistor turns off, and it causes the voltage spikes that need a snubber.

## 19. Flyback Converter
Keep only $L_m$ and the ideal transformer. This model is enough to explain the operation.

$L_m$ takes the role of the inductor in the buck-boost converter: it stores the energy. The ideal transformer beside it only scales voltage and current. In a flyback converter $L_m$ is made small on purpose, with an **air gap** in the core, because the stored energy $\frac12L_m\hat i^2=\frac{\hat B^2}{2\mu_0}\cdot V_{gap}$ sits almost completely in the gap. The part is more a coupled inductor than a transformer.

## 20. Flyback Converter with Transformer
The same circuit with the real core. Look at the winding directions. On the left the upper lead crosses the front of the limb, on the right the *lower* lead does. The windings have opposite senses, so the dots are at the upper primary end and at the lower secondary end.

While the switch is closed, the upper end of the secondary is negative and the diode blocks. The primary current alone magnetizes the core. When the switch opens, the falling flux reverses the voltages and the diode conducts.

## 21. Flyback Converter with Transformer
Replace the core by $L_m$ and an ideal transformer. Read the dots: $v_1$ positive at its upper end means that $v_2$ is positive at its *lower* end, as the signs show.

For the operating modes ask two questions. Which device conducts? What is the voltage across $L_m$?

- **Switch on:** $v_1=V_s$, the diode is reverse biased, $L_m$ charges.
- **Switch off:** the diode conducts, $v_1=-V_oN_1/N_2$, $L_m$ discharges into the output.
- **Both off (only DCM):** no winding current; the capacitor feeds the load.

## 22. Flyback Converter
The source lies across $L_m$, so $v_1=V_s$ and

$$\Delta i_{L_m}=\frac{V_sDT}{L_m}$$

The secondary voltage puts the diode in reverse with $V_o+V_sN_2/N_1$. No secondary current means no current in the ideal primary either. That is the 0 above the arrow: the whole source current is magnetizing current, $i_s=i_{L_m}$. The output capacitor alone feeds the load.

An ordinary transformer transfers power while the switch is on. Here nothing reaches the output in this interval; energy is only stored.

## 23. Flyback Converter
The switch opens, but the magnetizing current cannot jump. It circulates through the ideal primary, *out of* the dot, and the secondary current must then enter its own dot at the bottom and leave at the top, through the diode: $i_D=i_{L_m}N_1/N_2$.

The conducting diode clamps the secondary to the output, so $v_2=-V_o$ with the signs of the figure, and $v_1=-V_oN_1/N_2$. The current in $L_m$ falls. KVL on the left gives the switch voltage

$$v_{SW}=V_s+V_o\frac{N_1}{N_2}$$

The switch must block more than the input voltage. The leakage inductance adds a spike on top.

## 24. Flyback Converter
The magnetizing current rises during $DT$ and falls during $(1-D)T$. It never jumps, because it represents the flux. The switch carries the rising part, the diode the falling part, scaled by the turns ratio.

So the current moves from one winding to the other at $DT$ and back at $T$. $i_s$ and $i_D$ are both pulsed, and their edges are steep. This gives high rms currents in the windings and in both capacitors, the main disadvantage of the flyback at higher power.

## 25. Flyback Converter
**Upper plot:** $i_C=i_D-I_o$. While the switch is on, the capacitor alone feeds the load with $V_o/R$. The gray area is the charge it loses, and the red area is the charge it gets back; they are equal. The gray area gives the ripple:

$$\Delta V_o=\frac{I_oDT}{C}\quad\Rightarrow\quad\frac{\Delta V_o}{V_o}=\frac{D}{RCf}$$

**Lower plot:** the primary voltage. Its two areas are equal as well, because the flux returns to the same value after each period. That equality gives the conversion ratio on slide 27.

## 26. Flyback Converter, live
The page shows the circuit, the flux in the core and the $B$-$H$ characteristic together. With 48 V, $D=0.4$ and $N_1:N_2=40:20$ the output is 16 V.

Try these steps:

- Follow the ampere-turns at the moment of turn-off: $N_1i_1$ disappears and $N_2i_2$ appears with the same value.
- Reduce the air gap (button *More*). $L_m$ becomes larger and the ripple smaller, but $B$ comes closer to saturation.
- See how much energy is in the gap: more than 90%.

## 27. Flyback Converter
All three ways describe the same steady state.

1. **Flux:** $\Delta\Phi_{on}=\frac{V_dDT_s}{N_1}$ must equal $\Delta\Phi_{off}=\frac{V_o(1-D)T_s}{N_2}$.
2. **Current:** the rise $\frac{V_dDT_s}{L_m}$ equals the fall $\frac{V_oN_1}{N_2}\cdot\frac{(1-D)T_s}{L_m}$.
3. **Volt-seconds:** the average of $v_1$ is zero, $V_dD=V_o\frac{N_1}{N_2}(1-D)$.

Clicks 1 to 3 write one line for each way, **click 4** gives the result. It is the buck-boost ratio times $N_2/N_1$. The formula holds for CCM only.

**The figure:** the flux is the quantity that never jumps, although the current changes from one winding to the other. It rises with $V_d/N_1$, set by the primary, and falls with $V_o/N_2$, set by the secondary. $i_{L_m}$ has the same shape. In the lower plot the two areas A are equal.

## 28. Switch Selection
**Current:** the average of $i_{L_m}$ during conduction is $\frac{1}{1-D}\frac{N_2}{N_1}I_o$, because the diode carries the load current only during $1-D$. Half of the ripple comes on top; this is the second term.

**Voltage:** $V_d+\frac{N_1}{N_2}V_o$. Insert the conversion ratio and it becomes $\frac{V_d}{1-D}$.

A larger $D$ lowers the peak current but raises the switch voltage. With $D=0.5$ the switch blocks $2V_d$. Add a margin for the leakage spike: for a rectified 230 V grid (325 V) people use transistors of 650 to 800 V and keep $D$ below 0.5. The diode blocks $V_o+V_dN_2/N_1$.

**The figure** shows both terms of each formula. In the current the first term is the height of the pulse in its middle, and half of the ripple leads to the peak. In the voltage the two parts add because the winding voltage reverses when the diode conducts: the lower end of the primary goes above $V_d$.

## 29. Switch Selection: Leakage Inductance
The purple parts are not in the ideal circuit. $L_{lk}$ is the flux of the primary that does not link the secondary, typically 1 to 3% of $L_m$. $C_{oss}$ is the output capacitance of the transistor, with the winding capacitance added.

When the transistor turns off, the current first charges $C_{oss}$ until the drain reaches $V_d+\frac{N_1}{N_2}V_o$. Then the diode conducts and takes over the current of $L_m$. The current of $L_{lk}$ has no path to the secondary, so it continues into $C_{oss}$.

**Click 1:** all of the leakage energy moves into the capacitor. Measured from the level $V_d+\frac{N_1}{N_2}V_o$, the voltage overshoots by the current times the characteristic impedance $\sqrt{L_{lk}/C_{oss}}$, here 224 Ω. This is the largest possible value, because the losses are neglected.

**Click 2:** the waveform is solved from the circuit with $V_d=325$ V, a reflected voltage of 100 V and 20 Ω for the losses. The peak is 738 V and the ringing frequency 7.1 MHz. A 650 V transistor does not survive this. A larger transistor has a larger $C_{oss}$ and a lower spike, but more switching loss. The usual answer is a clamp, which comes with the RCD circuit later in this lecture.

## 30. Flyback Converter: DCM
In discontinuous conduction mode the magnetizing current starts from zero in every period, rises during $DT$, falls back to zero and stays there until $T$. All stored energy goes to the output in each cycle:

$$P=\tfrac12L_m\hat i^2f_s=\frac{V_d^2D^2}{2L_mf_s}$$

The power depends on $D$, not the voltage. For a resistive load $V_o=V_dD\sqrt{\frac{R}{2L_mf_s}}$. The output voltage now changes with the load, and the turns ratio does not appear.

## 31. Flyback Converter: DCM
This picture shows **continuous** conduction, although the slide has DCM in its title. The upper plot has the primary current (red) and the secondary current (green). Both have a step at the switching moment, so the flux never returns to zero.

The lower plot shows $V_{DS}$. After turn-off it rises to $V_{in}+V_oN_1/N_2$. The ringing on top comes from the leakage inductance with the capacitance of the transistor. The transistor must survive the peak of that ringing, not only the flat value.

## 32. Flyback Converter: DCM
This is the **discontinuous** case; the text beside the picture still says CCM. Each current triangle starts at zero, and the peaks are higher than on the last slide for the same power.

After the secondary current has reached zero, both devices are off. $V_{DS}$ then falls from $V_{in}+V_oN_1/N_2$ and oscillates around $V_{in}$: the magnetizing inductance rings with the drain capacitance. A **valley-switching** controller turns the transistor on in a minimum of this oscillation, which reduces the turn-on loss.

## 33. Flyback Converter: DCM, live
The page starts with a load of 40 Ω, well above the boundary of 13.2 Ω, so the converter is in DCM and a gray interval with both devices off appears. In this interval the switch sees only $V_d$ and the primary voltage is zero.

Reduce $R$ slowly. The gray interval becomes shorter and disappears at the boundary. The output voltage, which was above 16 V, settles at the CCM value and stays there. 

## 34. Flyback Converter: DCM Gain
In CCM the output voltage follows from the volt-seconds alone. In DCM there is a third interval of unknown length, so an energy balance is the shorter way.

**Click 1:** the energy $\frac12L_m\hat i^2$ is taken once per period and given to the output completely. The power depends only on $V_d$, $D$, $L_m$ and $f_s$. The converter is a constant power source for a fixed $D$. **Click 2:** a resistor needs $V_o^2/R$, and this gives the output voltage. The turns ratio does not appear.

**The figure** has the data of the live page, $N_1:N_2=2:1$. Left of the dot the converter is in CCM and the voltage is constant. The boundary is where both formulas give the same voltage:

$$R_b=\frac{2L_mf_s}{(1-D)^2}\left(\frac{N_2}{N_1}\right)^2=13.2\ \Omega$$

**Click 3:** at 40 Ω the voltage has risen to 27.9 V. Without a load it would rise without limit, until something breaks. A flyback converter in DCM must never run without load or without feedback.

## 35. Flyback DCM vs CCM
**Why DCM can be more efficient:** the transistor turns on at zero current, and the diode has already stopped, so there is no reverse recovery. $L_m$ is smaller, so the magnetic part can be smaller too.

**The price:** for the same average current a triangle from zero has at least twice the peak of a flat pulse. The rms current, the conduction loss and the flux swing are higher.

**Control:** in CCM a longer $D$ first *reduces* the diode time, so the output voltage dips before it rises. This right-half-plane zero limits the control bandwidth. In DCM it moves to very high frequency. As a rule: DCM for small power and high voltage, CCM for larger current.

**The figure** compares two designs for the same job: 48 V to 16 V, 30 W, 50 kHz, $N_1:N_2=2:1$. Only $L_m$ is different.

- **Peak and rms:** the peak rises from 1.9 A to 4.5 A, the rms value from 1.0 A to 1.4 A. In a MOSFET the conduction loss grows with the square, by a factor of 1.9.
- **Core:** the largest stored energy $\frac12L_m\hat i^2$ falls from 0.95 mJ to 0.60 mJ, and this energy decides the size of the gap and the core.
- **Turn-on:** in DCM the switch current starts from zero, and $i_D$ has reached zero before the switch closes.

## 36. Flyback Example
**(a)** $V_o=V_s\frac{D}{1-D}\frac{N_2}{N_1}$ gives $\frac{D}{1-D}=\frac{5\cdot3}{24}=0.625$, so $D=0.385$.

**(b)** $I_{L_m}=\frac{V_o^2/R}{V_sD}=\frac{5}{24\cdot0.385}=0.542$ A. The ripple is $\Delta i=\frac{V_sDT}{L_m}=\frac{24\cdot0.385\cdot25\,\mu s}{500\,\mu H}=0.462$ A. So $i_{max}=0.542+0.231=0.773$ A and $i_{min}=0.311$ A. The minimum is above zero, which confirms CCM.

**(c)** $\frac{\Delta V_o}{V_o}=\frac{D}{RCf}=\frac{0.385}{5\cdot200\cdot10^{-6}\cdot40\,000}=0.0096$, about 1% or 48 mV.

Check of the switch: $24+3\cdot5=39$ V. The converter leaves CCM below $L_m=\frac{(1-D)^2R}{2f}\left(\frac{N_1}{N_2}\right)^2=213\,\mu$H.

## 37. Reading Materials
Read the first two links for the operation and the transformer design, and the DCM design guide when you do a project. While reading, compare two things with this lecture: which mode the author assumes, and in which direction the turns ratio is defined. Many texts write $n=N_1/N_2$, others $n=N_2/N_1$, and formulas copied with the wrong definition are a common source of errors.

## 38. Flyback Variations: Two Transistor Flyback
$T_1$ and $T_2$ turn on and off together and put the full input voltage across the primary. When they open, the leakage current needs a path. It flows from the negative rail through the lower-left diode, through the primary, and through the upper diode to the positive rail.

This does two good things. Each transistor is clamped to $V_d$, so no switch sees more than the input voltage. The leakage energy returns to the source instead of heating a snubber. The condition is that the reflected voltage $V_oN_1/N_2$ stays below $V_d$, because otherwise the clamp diodes would take the magnetizing energy too. This means $D<0.5$ in CCM. The upper transistor needs a floating gate drive.

## 39. Two Transistor Flyback, live
The narrow orange intervals after turn-off are the clamp intervals. The leakage current flows through $D_1$ and $D_2$ back into the source and both switch voltages sit at $V_d$. After that only the secondary conducts, and each switch sees about half of $V_d+V_oN_1/N_2$.

Compare with the dashed line, the voltage of a single-switch flyback without its spike. Increase the leakage inductance: the clamp interval becomes longer, but the switch voltage does not rise. In a single-switch flyback the spike would grow.

## 40. Flyback Variations: Paralled Flyback
Two flyback converters share input and output. Each carries half of the power, so the transistors, diodes and transformers are smaller and the heat is distributed.

The gate signals are shifted by half a period. The current pulses of the two diodes then fill each other's gaps. The capacitors see a smaller ripple at twice the frequency, which is the real benefit, because high capacitor current is the weak point of the flyback. Current sharing is not automatic; each converter needs its own current control.

## 41. Forward Converter
Take a buck converter and insert a transformer between the switch and the diode. The dots are now at the **same** ends. When the switch closes, $D_1$ conducts at the same time and the power goes straight *forward* to the output.

$D_2$ is the free-wheeling diode of the buck converter and $L$ its output inductor. The transformer only scales the voltage and isolates. It should store as little energy as possible, so its core has no air gap. That is the main difference to the flyback, where the transformer *is* the energy store.

## 42. Forward Converter
The red parts carry current. The gray parts carry none. Read $v_L$ from the two circuits, draw it into the empty axes and use the volt-second balance.

**Switch on:** the secondary voltage is $V_dN_2/N_1$, the upper diode conducts and

$$v_L=\frac{N_2}{N_1}V_d-V_o$$

**Switch off:** $L$ free-wheels through $D_2$ and $v_L=-V_o$. The average must be zero:

$$\left(\frac{N_2}{N_1}V_d-V_o\right)D=V_o(1-D)$$

Solve for $V_o$ before you go to the next slide.

## 43. Forward Converter
The result is the buck formula with an input voltage of $V_dN_2/N_1$. The turns ratio does the large voltage step and $D$ does the regulation.

Example: from 48 V to 5 V a buck converter needs $D=0.10$, with narrow pulses and high peak current. With $N_1/N_2=4$ the forward converter works at $D=0.42$. The formula assumes CCM of the output inductor and an ideal transformer. Both assumptions need care, as the next slides show.

**The figure** is drawn for this example. $v_x$ is the voltage across $D_2$: 12 V while the switch is on and zero while $D_2$ conducts. $V_o$ is its average. In $v_L$ the two areas A are equal, $7\,\text{V}\cdot0.42=5\,\text{V}\cdot0.58$.

## 44. Forward Converter
A real transformer has a magnetizing inductance $L_m$ (purple). While the switch is on, its current rises to $\hat i_m=\frac{V_dDT_s}{L_m}$ beside the load current. With 48 V, 4 µs and 1 mH this is 192 mA.

When the switch opens, $i_m$ must continue. The load current has a path through $D_2$, but $i_m$ has none. Its voltage turns around, so $D_1$ blocks. A flyback does not have this problem, because its secondary diode takes over the current.

**In the page** the moment of turn-off runs in slow motion. The only way for $i_m$ is the small output capacitance of the transistor, here $C_{oss}=100$ pF. The voltage passes the rating of 150 V after 57 ns. Without a limit it would reach

$$V_d+\hat i_m\sqrt{L_m/C_{oss}}=655\ \text{V}$$

The transistor breaks down and carries $i_m$ itself at 150 V. This costs 26 µJ in every period, or 2.6 W at 100 kHz, inside the transistor. A larger $L_m$ makes $i_m$ smaller, but the voltage still passes 150 V.

## 45. Forward Converter
$L_m$ must be discharged in every period. The volt-seconds of the on interval have to be removed by a negative voltage in the off interval. Otherwise the flux starts each period from a higher value and the core saturates after a few cycles.

**In the page** a third winding $N_3=N_1$ with the diode $D_3$ gives this path. At turn-off $D_3$ conducts and connects $N_3$ to the source. The transformer reflects $-V_d$ to $L_m$. So the switch sees $2V_d=96$ V and not more, and $i_m$ falls to zero in the same 4 µs in which it has risen. The energy of 18 µJ returns to the source. Press *None* to compare.

There are three common solutions: burn the energy in a resistor (RCD circuit), return it to the source with a third winding, or return it with two switches and two diodes. The next slides treat them in this order.

## 46. Simple Solution: RCD Reset Circuit
After turn-off the magnetizing current flows through $D_{reset}$ into the capacitor. The capacitor voltage $V_{sn}$ appears across $L_m$ with reversed sign and drives the current back to zero.

The resistor discharges the capacitor continuously, and $V_{sn}$ settles where the energy delivered equals the energy burnt. The switch must block $V_{DC}+V_{sn}$. A higher $V_{sn}$ resets the core faster and allows a larger $D$: the balance is $V_{DC}D=V_{sn}D_{reset}$ with $D_{reset}\le1-D$.

## 47. Simple Solution: RCD Reset Circuit
Three cheap parts and no extra winding: that is the advantage. The disadvantage is the loss. All magnetizing and leakage energy becomes heat:

$$P\approx\tfrac12L_m\hat i_m^2f_s+\tfrac12L_{lk}\hat i^2f_s$$

**The curves** use 48 V, $D=0.4$, 100 kHz and $L_m=1$ mH, with $V_{sn}=40$ V on the capacitor. After turn-off the switch sees $V_{DC}+V_{sn}=88$ V until $I_M$ is zero. This takes $192\,\text{mA}\cdot1\,\text{mH}/40\,\text{V}=4.8$ µs, less than the 6 µs that are left. The orange current goes into $R_{sn}$: 18 µJ in every period, 1.8 W in total. The leakage energy comes on top.

The loss grows with the switching frequency. Therefore the circuit is used at low power, or where a wide input range asks for a duty ratio above 0.5.

## 48. RCD Snubber
The circuit is the same as before, but its task in a flyback is different. The magnetizing energy of a flyback goes to the output, so it needs no reset. Only the energy of the **leakage** inductance is left over, and the RCD clamp takes it.

The clamp voltage must be higher than the reflected voltage $V_oN_1/N_2$. If it is equal or lower, the clamp also swallows the useful energy. The resistor dissipates

$$P=\tfrac12L_{lk}\hat i^2f_s\,\frac{V_{sn}}{V_{sn}-V_oN_1/N_2}$$

## 49. RCD Snubber: Clamp Voltage and Loss
The same converter as on the slide about the leakage inductance, now with an RCD clamp at $V_{sn}=200$ V and a reflected voltage $V_r=100$ V. The drain voltage stops at $V_d+V_{sn}=525$ V instead of 738 V.

**Click 1:** while the clamp diode conducts, the primary has $-V_{sn}$ across it. The secondary holds $L_m$ at $-V_r$, and the difference lies across $L_{lk}$. The current falls linearly, here in 75 ns.

**Clicks 2 and 3:** the clamp receives the triangle of current at the voltage $V_{sn}$. The result is larger than the energy that was stored in $L_{lk}$, because during $\Delta t$ the source of $V_r$, that is $L_m$, also delivers energy into the clamp. With $V_{sn}=2V_r$ the factor is 2. If $V_{sn}$ comes close to $V_r$, the factor grows without limit.

**Click 4:** 1.1 W becomes heat in the resistor. Its value follows from $R_{sn}=V_{sn}^2/P=36$ kΩ.

The waveform is solved with $C_{oss}=100$ pF and 20 Ω for the losses. A part of the current charges $C_{oss}$, so the simulated $\Delta t$ is a little shorter (61 ns) and the clamp gets less energy than the formula says. After the clamp the rest of the ringing remains.

## 50. RCD Clamp, live
The upper plot shows the drain voltage with the clamped spike, the lower plot the clamp loss against the clamp voltage. The loss rises steeply when $V_{sn}$ comes close to the reflected voltage $V_{ro}$.

Change $R_{sn}$. A small resistor gives a low clamp voltage and a high loss; a large one saves power but pushes the drain voltage towards the rating of the MOSFET. A usual start value is $V_{sn}\approx2V_{ro}$. Then double $L_{lk}$: the loss doubles for the same clamp voltage. A better transformer is the best snubber.

## 51. Practical Forward Converter
$N_3$ is wound on the same core as $N_1$, but its dot is at the other end, and $D_3$ is in series with it. While the switch is on, the lower end of $N_3$ is positive and $D_3$ blocks with $V_d(1+N_3/N_1)$.

When the switch opens, all winding voltages reverse. $D_3$ conducts, and the magnetizing current flows into the dot of $N_3$ and back into the positive terminal of the source. The energy is **recovered**, not burnt. Always check the dot of the reset winding first: with the dot at the wrong end, $D_3$ would conduct during the on interval.

## 52. Practical Forward Converter
The same circuit with $L_m$ drawn outside the ideal transformer. The switch carries the sum $i_{sw}=i_m+i_1$.

At turn-off $i_{sw}$ becomes zero, so $i_1=-i_m$: the magnetizing current turns through $N_1$. The ideal transformer passes it on to the reset winding, $i_3=\frac{N_1}{N_3}i_m$. $N_3$ is clamped to $V_d$, therefore $v_1=-V_dN_1/N_3$ and the switch blocks

$$v_{sw}=V_d\left(1+\frac{N_1}{N_3}\right)$$

For $N_3=N_1$ this is $2V_d$. $N_1$ and $N_3$ are wound together (bifilar), because leakage between them would cause a spike.

## 53. Forward Converter
The same converter in the notation of Hart. $N_3$ sits above $N_1$ and is joined to it at the positive terminal of the source. The dots of all three windings are at their upper ends.

$D_3$ is in series with the upper end of $N_3$ here. That is electrically the same as on the last slide: the current $i_3$ enters the dot of $N_3$ and leaves at the source terminal. Do not look at the position of a dot alone; ask which way the diode lets the current pass through the winding.

## 54. Forward Converter: Switch is ON
- **Primary:** $v_1=V_s$, so $i_{L_m}$ rises with $V_s/L_m$.
- **Secondary:** the dotted end is positive, $D_1$ conducts, $v_x=V_sN_2/N_1$. The inductor voltage $v_x-V_o$ is positive and $i_{L_x}$ rises.
- **Reset winding:** $v_3$ has + at the dot, $D_3$ sees $-V_s(1+N_3/N_1)$ and blocks.

The source supplies the reflected load current and the magnetizing current together: $i_s=\frac{N_2}{N_1}i_{L_x}+i_{L_m}$.

## 55. Forward Converter: Switch is OFF
**Left side:** $i_{L_m}$ circulates through $N_1$ against the direction of $i_1$, so $i_1=-i_{L_m}$. The current leaves the dot of $N_1$, therefore another current must enter a dot. $D_1$ forbids it on the secondary, so it enters $N_3$:

$$N_1i_1=N_2i_2-N_3i_3,\quad i_2=0\;\Rightarrow\; i_3=\frac{N_1}{N_3}i_{L_m}$$

This current returns to the source.

**Right side:** $D_1$ blocks, $D_2$ carries $i_{L_x}$, $v_x=0$. Reset and free-wheeling are two independent processes. The reset must be finished before the next on interval; the free-wheeling lasts for the whole off interval.

## 56. Forward Converter: Switch is OFF
The original slide is empty: the time for the reset is derived at the board. The steps are now on the clicks, so let the class try first.

**Click 1:** during the on time the magnetizing current rises to $\hat i_{L_m}$. **Click 2:** $D_3$ conducts and puts $N_3$ across the source, so $v_3=-V_s$ and $v_1=-V_s\frac{N_1}{N_3}$. **Clicks 3 and 4:** the two areas A must be equal, and this gives the reset time.

**Click 5:** the switch blocks the source voltage plus the reflected reset voltage. A smaller $N_3$ gives a faster reset, but also a higher switch voltage. After the reset all windings are at zero and the switch sees only $V_s$.

The figure is drawn for $D=0.4$ and $N_3=0.75N_1$: the reset takes $0.3T$, and the switch voltage is $2.33V_s$. The circuit is ideal. In a real one the leakage between $N_1$ and $N_3$ adds a spike.

## 57. Forward Converter
The two inductor currents behave differently. $i_{L_x}$ is the output current with its ripple. It is continuous, and it never comes near zero at normal load. $i_{L_m}$ starts from zero, rises during $DT$, returns to zero at $t_0=DT+\Delta T_x$ and waits.

Two rules follow. $L_x$ *should* stay in CCM, so that $V_o$ does not depend on the load. $L_m$ *must* return to zero, so that the core does not saturate. The magnetizing current is drawn too large here; normally it is a few percent of the load current.

## 58. Forward Converter
Follow one period from top to bottom:

- $i_1$: the reflected current $\frac{N_2}{N_1}i_2$ during the on interval, then $-i_{L_m}$ during the reset.
- $i_2$: a piece of the inductor current $i_{L_x}$, only while $D_1$ conducts.
- $i_3$: starts at $\frac{N_1}{N_3}\hat i_{L_m}$ at $DT$ and falls to zero at $t_0$.
- $v_x$: the chopped voltage. Its average is $V_o=DV_sN_2/N_1$.

$i_1$ is the current of the ideal winding. The switch current is $i_1+i_{L_m}$, which is zero during the reset, as it must be.

## 59. Forward Converter, live
Run the page and watch the core. During the on interval $N_1i_1$ and $N_2i_2$ almost cancel; only the small difference magnetizes the core. This is why a forward transformer needs no air gap.

Then press *D > Dmax* or raise $D$ above 0.5 with $N_3=N_1$. The operating point on the $B$-$H$ curve climbs from period to period until it reaches $B_{sat}$. Reduce $N_3$: the reset becomes faster and the larger duty ratio works again, but look at the peak switch voltage.

## 60. Practical Forward Converter
The reset time is $t_m=DT_sN_3/N_1$, and it must fit into the off interval $(1-D)T_s$:

$$D\frac{N_3}{N_1}<1-D\quad\Rightarrow\quad D_{max}=\frac{1}{1+N_3/N_1}$$

- $N_3=N_1$: $D_{max}=0.5$, switch voltage $2V_d$ (the usual choice)
- $N_3=N_1/2$: $D_{max}=0.67$, switch voltage $3V_d$
- $N_3=2N_1$: $D_{max}=0.33$, switch voltage $1.5V_d$

The product rule behind it is $V_{sw,max}=V_d/(1-D_{max})$.

**The figure** shows this trade-off. Every turns ratio is one point on the same curve. A duty ratio above 0.5 is possible, but the switch voltage rises quickly. $N_3=N_1$ is the usual choice, also because the two windings can then be wound together.

## 61. Practical Forward Converter
**Upper plot, $D<0.5$:** charging, reset and a rest interval $D_3T_s$ fit into one period. Each period starts from zero.

**Lower plot, $D>0.5$:** the off interval is too short. A part of the current remains, and the next period starts from there. The current climbs like a staircase.

**Click 1:** the flux follows the current, the core saturates, and $L_m$ collapses. Without $L_m$ the primary is almost a short circuit, and the switch current rises until the protection acts or the transistor fails. Controllers for forward converters therefore limit $D$ in hardware.

## 62. Transformer Reset, live
Here the waveforms show the same thing. The red area A is the volt-seconds applied to the primary, the orange area B the volt-seconds removed. With $D=0.4$ both are 384 Vµs, and the flux returns to zero before the period ends.

Move $D$ to 0.5: the interval *zero* disappears. Go beyond it and area B can no longer be as large as area A. The switch voltage has three levels: 0 while on, $V_d(1+N_1/N_3)$ during the reset and $V_d$ afterwards.

## 63. Advantages over Flyback
- **Transformer:** power passes directly from primary to secondary while the switch is on. The core does not store the transferred energy, so the same core handles more power.
- **No gap:** $L_m$ is large and the magnetizing current small. The peak current in the switch is lower.
- **Output:** the inductor $L$ feeds the capacitor continuously. The capacitor sees only a small triangular ripple instead of the pulsed diode current of a flyback, so it can be much smaller.

The forward converter is therefore preferred for low output voltage with high current, from about 100 W upwards.

**The figure** compares the current that reaches the output of both converters for 16 V and 30 W. The shaded area is the difference to $I_o=1.9$ A, and this difference flows through the capacitor.

The forward converter has an inductor with 30% ripple, and the capacitor carries 0.16 A. The flyback in CCM ($L_m=500$ µH, $D=0.4$) sends pulses, and the capacitor carries 1.57 A. **Click 1:** the loss in the series resistance of the capacitor goes with the square, $(1.57/0.16)^2\approx90$. This is the reason why flyback converters for high output current need several capacitors in parallel.

## 64. Drawbacks compared to Flyback
- **Cost:** an extra inductor, an extra diode and a reset circuit.
- **DCM:** at light load $L$ enters DCM and the voltage rises towards $V_dN_2/N_1$. The controller must then reduce $D$ a lot. A minimum load or a larger inductor avoids this.
- **MOSFET voltage:** with $N_3=N_1$ the switch must block $2V_d$ at any duty ratio. In a flyback it is $V_d/(1-D)$, which is lower for $D<0.5$.

With several outputs the forward converter needs one inductor per output, while the flyback needs only a diode and a capacitor for each.

**Upper plot:** gain of the forward converter against the load current for constant $D$. To the right of the dots the output inductor is in CCM and the voltage does not depend on the load. To the left it climbs to $\frac{N_2}{N_1}V_d$. With $D=0.2$ that is five times the wanted voltage. The curve is $\frac{D^2}{D^2+I_o/(4I_{LB,max})}$ with $I_{LB,max}=\frac{T_s}{8L}\cdot\frac{N_2}{N_1}V_d$, the formula of the buck converter.

**Lower plot:** the switch voltage without spikes. Below $D=0.5$ the flyback switch blocks less.

## 65. Forward Converter Alternatives
Both switches turn on and off together. When they open, the magnetizing current flows through the two diodes back to the source, exactly as in the two-transistor flyback. The primary itself is reset with $-V_d$, and no third winding is needed.

Charging and reset use the same voltage, so they take the same time and $D$ must stay below 0.5. In return each switch blocks only $V_d$ instead of $2V_d$. Compare the dots with the flyback version: here they are at the same ends, and the output has the inductor of a forward converter.

## 66. Forward Converter Alternatives
**Left, ON:** the current runs from $C_{in}$ through $Q_1$, the primary and $Q_2$ back to $C_{in}$. On the secondary the forward diode conducts through the inductor into the load. The gray devices are off.

**Right, OFF:** the magnetizing current keeps its direction in the winding. It now comes from the negative rail through $D_1$, passes the primary from the dot downwards and goes through $D_2$ to the positive rail. It flows *into* $C_{in}$, so the energy returns. The load current free-wheels through the second diode, independent of the primary side.

## 67. Two-switch forward converter
- **No snubber:** the diodes clamp the switches to $V_d$ and recover the leakage energy.
- **Less voltage stress:** after a 400 V dc link, transistors of 600 V are enough. A single-switch circuit would need more than 800 V. Transistors with lower voltage rating also have a lower on-resistance.
- **Several outputs:** add secondary windings as in any transformer converter.
- **Low loss and noise:** no ringing at high voltage, no energy burnt in resistors.

It is robust as well: the two switches in series can never short-circuit the source directly, because the transformer lies between them.

**The figure** shows the voltage of one switch in both circuits for $D=0.35$. During the reset the two clamp diodes put $V_d$ across each open switch. After the reset the winding voltage is zero, and the two switches share $V_d$. The plot is ideal: the single switch would show an additional spike from the leakage inductance, while the clamp diodes of the two-switch circuit prevent it.

## 68. Two-switch forward converter
Orange marks what the single-switch circuit does not have.

- **A second transistor.** The primary current passes $Q_1$ and $Q_2$ in series, so there are two on-state losses.
- **A floating gate drive.** The source of $Q_1$ is connected to the transformer. It is at $V_d$ while the switches are on and near 0 during the reset. The driver must follow this voltage, with a gate transformer or a bootstrap circuit.
- **A second clamp diode.** The first one replaces the diode of the reset winding.

The third winding of the single-switch circuit disappears. The duty ratio is limited to 0.5. In the range of about 150 to 750 W these points usually cost less than the snubber and the high-voltage transistor of the single-switch version.

## 69. Interleaved forward converter
Two forward converters work with a phase shift of half a period on the same output filter. Each has its own transformer, reset winding (middle winding, dot at the lower end) and diode to the positive rail.

The inductor sees the pulses of both, so its voltage has twice the switching frequency:

$$V_o=2D\,\frac{N_2}{N_1}V_d,\qquad D<0.5$$

The common duty ratio approaches 1, the ripple becomes small, and $L$ and $C$ shrink. Each transistor carries half of the power, and the input current is smoother as well.

## 70. Forward Converter Reading Materials
Both application notes go through a complete design: choice of $D_{max}$ and turns ratio, core size, output inductor, stress of the devices, reset winding. Use them as a checklist for a project. Follow one design with your own numbers and compare each step with the formulas of slides 43, 60 and 71.

## 71. Example
**(a)** $V_o=V_sD\frac{N_2}{N_1}=\frac{48\cdot0.4}{1.5}=12.8$ V and $I_{L_x}=V_o/R=1.28$ A.

$\Delta i_{L_x}=\frac{V_o(1-D)}{L_xf}=\frac{12.8\cdot0.6}{0.4\,\text{mH}\cdot35\,\text{kHz}}=0.55$ A, so $i_{max}=1.55$ A and $i_{min}=1.01$ A.

$\frac{\Delta V_o}{V_o}=\frac{1-D}{8L_xCf^2}=0.0015$, that is 0.15%.

**(b)** $\hat i_{L_m}=\frac{V_sD}{L_mf}=0.11$ A. The peak primary current is $\frac{1.55}{1.5}+0.11=1.15$ A.

**Reset:** $\Delta T_x=DT\frac{N_3}{N_1}=0.4T$. The flux is back at zero at $0.8T=22.9\,\mu$s, before the period of 28.6 µs ends.

## 72. Example
Use the circuit to place the numbers of the last slide. During the on interval $v_x=48/1.5=32$ V, so $v_{L_x}=32-12.8=19.2$ V, and during the off interval $v_{L_x}=-12.8$ V. Check: $19.2\cdot0.4=12.8\cdot0.6=7.68$.

With $N_1=N_3$ the switch blocks $2\cdot48=96$ V during the reset and 48 V afterwards. $D_3$ blocks 96 V during the on interval, $D_1$ 32 V during the reset, and $D_2$ 32 V during the on interval.

## 73. Push-Pull Converter
The primary has a centre tap connected to the source. $Sw_1$ connects the lower half $P_1$ to the source, $Sw_2$ the upper half $P_2$. All dots are at the upper ends, so $Sw_1$ makes the dotted ends positive and $Sw_2$ makes them negative. The transformer gets an **alternating** voltage from a dc source.

On the secondary, $D_1$ and $D_2$ form a full-wave rectifier, followed by the $LC$ filter of a buck converter. Both switches are referred to the negative terminal, so the gate drive is simple. The price is the switch voltage: while one half has $V_s$, the other half induces $V_s$ as well, and the open switch sees $2V_s$.

## 74. Push-Pull Converter
Each switch is on for $DT$, and the two pulses are shifted by $T/2$. Between them both switches are off.

The three sections are: $Sw_1$ on, both off, $Sw_2$ on (followed again by both off). Each switch must turn off before the other one turns on, so $D<0.5$. If both conducted at the same time, the two primary halves would cancel each other's flux and short-circuit the source.

## 75. Push-Pull Converter
$P_1$ has $V_s$ across it with + at the dot. Every winding then has + at its dot: the upper secondary half drives current through $D_1$, and the lower half puts $D_2$ in reverse with $2V_sN_2/N_1$.

The filter input is $v_x=V_sN_2/N_1$ and the inductor voltage is $v_x-V_o$. It is positive, so $i_L$ rises linearly. On the primary the switch carries $i_LN_2/N_1$ plus the small magnetizing current. $T1$ and $T2$ in the text are $Sw_1$ and $Sw_2$ in the figure.

**The figure** marks the current path in red. The source current enters the dot of the lower primary half, and the secondary current leaves the dot of the upper secondary half, through $D_1$. The open switch $Sw_2$ sees $V_s$ from the source plus $V_s$ induced in the upper primary half.

## 76. Push-Pull Converter
All winding voltages are reversed, the flux moves in the opposite direction, and $D_2$ takes over from $D_1$. After the rectifier nothing has changed: $v_x$ and $v_L$ have the same values as before.

The output filter cannot distinguish the two halves of the period. For the filter the converter is a buck converter with the frequency $2f_s$. The core does notice the difference: its flux changes sign, which uses the core better and resets it without an extra winding.

**The figure:** the current now goes *upwards* through the upper primary half, out of its dot, and returns through $Sw_2$. On the secondary the lower half and $D_2$ carry the load current. Compare with the last slide: the red path right of the diodes is the same.

## 77. Push-Pull Converter
The inductor current must continue. It splits between the two secondary halves: half of it enters each diode. The ampere-turns of the two halves are opposite and cancel, so they produce no flux. The two diodes together short-circuit the secondary, therefore all winding voltages are zero, $v_x=0$ and $v_L=-V_o$.

The flux does not change during $\Delta$; it stays at the value reached before. The equal split is an approximation. The magnetizing current makes one diode carry slightly more than the other.

**The figure:** the primary side carries no current. The load current enters the centre tap and divides. In the upper half it leaves the dot, in the lower half it enters the dot, so the ampere-turns cancel.

## 78. Repeating waveforms for every Ts/2
From top to bottom: the two gate signals, the rectified voltage $v_x$ and the inductor current. The gate signals have the period $T$, but $v_x$ and $i_{L_x}$ repeat after $T/2$.

The ripple frequency of the output is twice the switching frequency of each transistor. For the same ripple the filter inductor can be half as large as in a forward converter with the same switching frequency.

## 79. Push-Pull Converter, live
Watch the voltage of the open switch: 96 V with a source of 48 V, and 48 V when both are off. Then look at $i_{D1}$ and $i_{D2}$, which share the inductor current during $\Delta$.

Move the slider *T1 longer by* away from zero. The positive and negative volt-seconds of the primary are no longer equal, and the flux drifts to one side until the core saturates. This **flux walking** is the weak point of the push-pull converter. Current-mode control solves it, because it ends each pulse at the same peak current.

## 80. Push-Pull Converter
Half a period contains one on interval and one interval with both switches off: $DT_s+\Delta=T_s/2$, so $\Delta=\frac{(1-2D)}{2}T_s$.

$D$ is defined for *one* switch and the *full* period, so its maximum is 0.5, where $\Delta=0$. Some books define $D$ with $T_s/2$ and get values up to 1. Check the definition before you use a formula from another source.

**The figure** shows one and a half periods. The on time of one switch and the gap $\Delta$ fill exactly half a period. **Click 1:** with $T_s=10$ µs, $\Delta=0.1\cdot10=1$ µs. The gap must stay longer than the turn-off time of the transistor, so $D$ is limited to about 0.45 in practice.

## 81. Push-Pull Converter
Volt-second balance over half a period:

$$\left(\frac{N_2}{N_1}V_d-V_o\right)DT_s=V_o\Delta=V_o\left(\tfrac12-D\right)T_s$$

**Click 1:** this gives $V_o=2D\frac{N_2}{N_1}V_d$. **Click 2:** it is twice the forward converter for the same $D$, because there are two pulses per period. As the average of $v_x$ the result is visible at once: height $V_dN_2/N_1$, width $DT_s$, twice per period. $N_1$ is one half of the primary and $N_2$ one half of the secondary.

**The figure** shows one full period of the switches and two periods of the filter. The four areas A are equal. Because the gap is short, $v_L$ is small during the on time, and the current ripple is small as well.

## 82. Push-Pull Converter
**Left:** the forward converter magnetizes in one direction only. The flux moves between the remanence $B_R$ and a value below $B_{SAT}$, so the usable swing is $B_{SAT}-B_R$.

**Right:** the push-pull converter uses both directions, from $-\hat B$ to $+\hat B$. The usable swing is about twice as large or more, so the same volt-seconds need half the turns or half the core area.

This advantage is complete only at moderate frequency. At several hundred kilohertz the core loss, not saturation, limits the flux swing, and the loss depends on the swing in both cases. (10 000 gauss = 1 T.)

## 83. Flux in the Push-Pull Core, live
$T_1$ drives the flux up, $T_2$ drives it down, and during $\Delta$ it stays constant. On the $B$-$H$ plot the point moves through the origin symmetrically, while the forward converter with the same data uses only the marked upper part.

For 48 V, $D=0.4$ and 40 turns the flux density swings between $-0.096$ T and $+0.096$ T. The forward converter goes from 0 to 0.192 T with the same swing. The push-pull core therefore keeps more distance from saturation, or it can be made smaller.

## 84. Push-Pull Converter: Flux Walking
The push-pull converter has no reset winding. Its flux returns to the start value only if both pulses have the same volt-seconds.

**Click 1:** the turn-off delays of two transistors differ by some tens of nanoseconds, and their voltage drops differ too. The difference in volt-seconds is not removed. It adds up from period to period.

**Click 2:** the simulation uses the core of the live page: 48 V, 40 turns, 50 mm², 50 kHz, $D=0.4$, with 0.1 Ω in series. A difference of 100 ns against an on time of 8 µs is only about 1%. The flux swing of $\pm0.1$ T moves upwards by 2.4 mT per period. After about 3 ms its peak reaches $B_{sat}=0.4$ T. From then on the magnetizing current grows within each pulse of $Sw_1$ to many times its normal value, and it adds to the load current of that switch.

A resistance in the primary counteracts the drift, because the switch with the larger current gets a little less voltage. In a good converter it is too small to help in time.

**Click 3:** current-mode control ends each pulse at the same peak current, so the switch with the higher magnetizing current gets the shorter pulse. An air gap lowers $L_m$ and lets the core accept more dc current. A series capacitor blocks the dc component completely, but it works only with a bridge, not with the centre tap.

## 85. Extra Materials
These links go deeper into the flyback converter. The university lecture notes derive the equations, the application notes give complete designs, and the transformer texts explain how to choose core, air gap and turns. Start with the topology overview if you are not sure which converter suits your project, then read one design guide from beginning to end.

## 86. Extra Materials
The same for the forward converter: magnetic design of transformer and output inductor, a full converter design, and a video. While you read, check which reset method each design uses, because it decides the maximum duty ratio and the voltage rating of the transistor.

## 87. Design Exercise
Order of the design steps:

1. Choose $D_{max}$ (0.45 with $N_3=N_1$) and the turns ratio from $V_o=DV_dN_2/N_1$ at the *lowest* input voltage.
2. Find the primary turns from $N_1=\frac{V_dD}{f_s\,\Delta B\,A_e}$. The ETD 34 core has $A_e\approx97$ mm².
3. Compute the rms currents and choose the wire size. The skin depth in copper is about $0.21$ mm at 100 kHz, so use strands thinner than about 0.4 mm.
4. Check that all windings fit into the window with a fill factor of about 0.3 to 0.4.

If they do not fit, take a larger core or a higher frequency. The links give the core data, a skin effect calculator and the table of AWG wire sizes.
