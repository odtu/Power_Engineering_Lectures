## 2. Drive Circuits
The controller works with 3.3 V and a few milliamperes. A power switch needs about 15 V at the gate and several amperes for a short time. The gate drive circuit stands between them.

Follow the diagram from left to right. The PWM signal crosses the **isolation**, the driver amplifies it, and the output goes to gate and emitter. The driver needs its own **isolated supply**, because its reference is the emitter, and the emitter of an upper switch jumps with the switch node. A fault signal goes back the same way.

Everything right of the red line can be at several hundred volts. Never connect a grounded oscilloscope probe there.

## 3. Requirements
- **Voltage and current.** A MOSFET usually gets 0 to 10 or 12 V, an IGBT about +15 V and often −5 to −8 V to turn off (bipolar). The peak current charges the gate: $I_g \approx Q_g/t_{sw}$. For 50 nC in 50 ns this is 1 A. A microcontroller pin gives about 20 mA.
- **Switching time.** Shorter times mean less switching loss, but more ringing and EMI. The gate resistor sets the compromise.
- **Isolation.** For safety, and to allow the reference of the driver to move with the emitter.
- **Protection.** Dead time prevents that both switches of a leg conduct together. Under-voltage lockout prevents slow, lossy switching with a weak gate voltage.

The average drive power is small: $P = Q_g\,V_g\,f_{sw}$, here $50\,\text{nC} \cdot 12\,\text{V} \cdot 100\,\text{kHz} = 60$ mW.

**The graphs** compare the two kinds of drive, with 10 Ω into a gate of 4.2 nF. The gate takes current only while its voltage changes. The first moment decides the size of the driver: 12 V across 10 Ω are 1.2 A, and the bipolar step of 23 V needs 2.3 A. The negative voltage of the IGBT holds it off safely when the other switch of the leg turns on. The Miller plateau is left out here.

## 4. Gate Charge: How Much Current and Power?
This curve is in every MOSFET datasheet. It says how much charge the gate needs for a given voltage. Charge is easier to use than capacitance, because $C_{gd}$ changes a lot with the voltage.

**Three parts.** First $C_{gs}$ is charged, and the current rises. On the plateau all of the gate current goes into $C_{gd}$ while $v_{DS}$ falls; this part is $Q_{gd}$. Then both capacitances are charged up to the driver voltage, which lowers $R_{DS(on)}$. The numbers are an example for a 100 V MOSFET with $Q_g = 50$ nC, the value used in this lecture.

**The current** is simply charge per time, so $I_g = Q_g/t$ is a mean value. It tells you at once if you need a driver.

**Click 1, the power.** The charge leaves the 12 V supply and returns to ground at turn-off. The energy per period is the whole orange rectangle, $50\,\text{nC} \cdot 12\,\text{V} = 0.6$ µJ. It becomes heat in the gate resistor, in the driver and in the resistance inside the MOSFET. As in the RC snubber, the resistor changes the speed but not the energy.

**Click 2.** 60 mW is little. At 1 MHz with a large module of 1 µC it would be 12 W, and the driver supply becomes a converter of its own.

## 5. Basic Drive Circuits
The simplest drive: the signal source is connected to the gate through $R_1$. The gate is a capacitor, so the voltage rises with the time constant $R_1 C_{iss}$.

This works for slow switching. A logic output has perhaps 5 V and 20 mA. With $Q_g = 50$ nC the switching takes $50\,\text{nC}/20\,\text{mA} = 2.5$ µs, which is a quarter of a period at 100 kHz, and the MOSFET spends all this time with high voltage and high current. It would burn.

Do not set $R_1$ to zero either. It limits the current of the source and damps the ringing between the gate capacitance and the stray inductance.

## 6. Basic Drive Circuits
Two transistors now supply the gate current. $Q_1$ (npn) pulls the gate up to $V_G$, $Q_2$ (pnp) pulls it down to ground.

When $v_i$ is high, $Q_1$ conducts and charges the gate. When $v_i$ is low, the emitter of $Q_2$ is higher than its base, so $Q_2$ conducts and discharges the gate. The input supplies only the base current, smaller by the current gain. $Q_1$ and $Q_2$ cannot conduct at the same time, because their base-emitter voltages have opposite signs.

An emitter follower has a voltage gain of about one: the gate reaches only $v_i - 0.7$ V. So $v_i$ must already have the full gate voltage, about 10 to 12 V.

## 7. Basic Drive Circuits
A logic signal of 3.3 V is too low for the followers, so a level shifter is added. The transistor in the control circuit has an open collector, and $R_2$ pulls it up to $V_G$.

- $v_i$ low: the transistor is off, $R_2$ pulls the bases up, the MOSFET turns **on**.
- $v_i$ high: the bases go to ground, the MOSFET turns **off**.

The stage **inverts** the signal, so the software or logic has to take this into account. A dangerous case: if the controller is not running and $v_i$ is low, the MOSFET is on. Today you would buy all this as one gate driver IC, with the right behaviour at start-up.

## 8. Choose the Gate Resistor
The gate resistor sets the speed of the voltage edge, and with it the switching loss, the ringing and the EMI.

**The formula.** During the plateau the gate stays at $V_{plt}$, so the current through the resistor is constant. It must deliver the charge $Q_{gd}$ of the previous curve in the wanted time.

**Click 1.** The edge of 30 ns is a choice. At 48 V it means 1.6 V/ns. The 14 Ω are the **total** resistance: the output stage of the driver, the resistor on the board and the internal gate resistance, often 1 to 3 Ω each. The peak current at the start is $12/14 = 0.86$ A.

**Click 2.** At turn-off the driver pulls the gate to 0 V. The voltage across the resistor is then only $V_{plt}$, so the edge is slower: $15\,\text{nC} \cdot 14\,\Omega/5\,\text{V} = 42$ ns.

**Click 3.** The diode conducts only when current flows out of the gate, so $R_{off}$ works at turn-off in parallel with $R_{on}$. A small $R_{off}$ also holds the gate down when the drain voltage jumps. This matters in a bridge, as a later slide shows.

$Q_{gd}$ and $V_{plt}$ are typical values. They change with the drain voltage and the load current, so test the edge on the board and correct the resistor.

## 9. Low Side vs. High Side Switches
A synchronous buck with its two switches.

- **Low side (LS):** the source is connected to ground. The driver uses the same ground, and a gate voltage of 12 V is enough.
- **High side (HS):** the source is connected to the **switch node**. When the switch is on, this node is at the input voltage. To keep it on, the gate must be 12 V **above** the input voltage.

The small circle at the lower driver is an inversion: the two switches are never on together. A real driver also adds dead time.

A buck has its main switch on the high side, a boost on the low side. This is one reason why a boost converter is easier to drive.

## 10. High Side Switch
When the switch is on, source and drain are both at $V_s$. The gate must be about 10 V higher than the highest voltage in the circuit. There are three common ways.

- **Bootstrap:** a capacitor is charged while the switch node is low, and floats up with it. Cheap; needs regular switching.
- **Pulse transformer:** transmits signal and gate power together. No steady ON state.
- **Optocoupler with a floating supply:** the signal goes by light, the power by an isolated DC/DC converter. Works for any duty cycle, but costs more.

A fourth way is a p-channel MOSFET, which needs a gate voltage **below** $V_s$. It is used at low voltage and low power, since its on-resistance is higher.

**The graph** shows a high-side switch at 48 V. Its source (blue) follows the switch node between 0 and 48 V. The gate (red) has to follow it and stay 12 V higher while the switch is on, so it needs 60 V against ground. No supply in the circuit has this voltage. The driver only has to provide the orange difference, 12 V, but its reference point moves by 48 V in some nanoseconds.

## 11. Bootstrap Circuits (Charge Pumps)
The capacitor on the left will be the supply of the gate. $S_3$ is a diode, $S_1$ and $S_2$ are small transistors switched together by the control signal.

Note where the capacitor is connected: its lower end goes to the **source** of the main switch, not to ground. So its voltage is always measured from the source, exactly what the gate needs.

$S_2$ connects source and capacitor to ground for charging. $S_1$ pulls the gate down. The next two slides show the two states.

## 12. S1, S2 are ON, S3(diode) becomes ON, Main Switch OFF
Control signal high: $S_1$ and $S_2$ conduct.

- $S_1$ pulls the gate to 0 V. $S_2$ pulls the source to 0 V. So $V_{gs} = 0$ and the main switch is off.
- The red path charges the capacitor: from $V_s$ through the diode $S_3$, the capacitor and $S_2$ to ground, until it has $V_s$ minus the diode drop.

Some current also flows through the resistor and $S_1$ during this time. The resistor should not be too small because of this loss, and not too large because it charges the gate in the next state.

## 13. S1, S2, S3 are OFF, Main Switch ON
Control signal low: $S_1$ and $S_2$ open.

The capacitor now charges the gate through the resistor, and the main switch starts to conduct. Its source rises from 0 V towards $V_s$. The lower end of the capacitor rises with it, so the upper end reaches $2V_s$. The diode $S_3$ sees $2V_s$ against $V_s$ and blocks, which keeps the charge in the capacitor.

$V_{gs}$ stays about $V_s$ although the source has moved. This is the whole trick: the supply rides on the source.

Two limits. $V_s$ must not exceed the gate rating, usually ±20 V; for a higher input voltage a separate low supply charges the capacitor, as on the next slide. And the charge slowly leaks away, so the switch cannot stay on for ever.

## 14. Charging a Bootstrap Circuit
A half-bridge driver IC with an external bootstrap circuit. The bias supply $V_{DD}$, about 12 V, is separate from the high voltage HV.

When Q2 is on, the pin HS is connected to ground. The current flows from $C_{VDD}$ through $R_{BOOT}$, $D_{BOOT}$, $C_{BOOT}$ and Q2 to ground, and charges $C_{BOOT}$ to $V_{DD}$ minus the diode drop.

- $R_{BOOT}$ limits the first charging pulse, a few ohms.
- $D_{BOOT}$ must block the full HV later, and must be fast.
- $C_{VDD}$ supplies the pulse, so it should be about ten times larger than $C_{BOOT}$.

At start-up the low side must switch **first**, otherwise $C_{BOOT}$ is empty.

## 15. Discharging a Bootstrap Circuit
Q2 is off and Q1 should turn on. Inside the IC, the driver connects HB to HO. The charge flows from $C_{BOOT}$ through pin HB, out of HO, through the gate resistor into the gate of Q1, and back from the source to HS.

HS rises to HV, and HB rises to $HV + 12$ V. The diode blocks.

Size of the capacitor: each turn-on takes the gate charge $Q_g$, and the driver takes a small leakage current. So

$$C_{BOOT} \ge \frac{Q_g + I_{leak}\,t_{on}}{\Delta V}$$

With $Q_g = 50$ nC and an allowed drop of 0.5 V this is 100 nF. Use a ceramic capacitor directly at the pins HB and HS, because the fast gate current flows through this loop.

## 16. Size of the Bootstrap Capacitor
**The graph** shows the voltage of the capacitor for three sizes, solved for $Q_g = 50$ nC, $V_{DD} = 12$ V, a diode drop of 0.6 V, 10 Ω and 0.1 mA. When Q1 turns on, the voltage falls at once by $Q_g/C$. While Q1 is on, it falls a little more because of the leakage. When Q2 is on, it is charged again.

**Click 1.** With 100 nF the drop is 0.5 V and the gate gets 10.9 V. With 20 nF it is 2.5 V, so $R_{DS(on)}$ is higher. With 10 nF the voltage falls below 8 V, and the under-voltage lockout (UVLO) switches the driver off.

Two practical points. An X7R capacitor of 25 V loses part of its value at 12 V, so take 220 nF where 100 nF are calculated. And for a duty cycle near 100 %, or at a low frequency, the leakage counts: 0.1 mA for 10 ms are 1 µC, 20 times the gate charge.

**Click 2.** The capacitor can recharge only while Q2 is on. After three time constants it has 95 % of the missing voltage. The limit of 70 % is for a full charge. At a higher $D$ the voltage settles lower, and the live page shows when it becomes critical.

## 17. Bootstrap Supply, live
The red dots show the current. In the graphs, HB always stays one capacitor voltage above HS.

- Start with 100 nF and 50 %. Each turn-on takes 0.5 V from the capacitor, and the low side has 5 µs to refill it. The lowest voltage is 10.9 V.
- Reduce $C_{boot}$ to 20 nF. The drop becomes 2.5 V. At 50 % duty the capacitor still refills completely.
- Now raise the **duty cycle** to 97 % and more. The time for charging is only $(1-D)\,T$, below 0.3 µs. The capacitor no longer reaches $V_{DD}$, and the voltage settles lower. Below 8 V the driver switches off (UVLO).

A larger $C_{boot}$ does not solve this, because it also has a longer time constant $R_{boot}C_{boot}$. For a duty cycle near 100 % you need a charge pump or an isolated supply.

## 18. A Few Commercial Products
Some gate driver ICs. The IR2117 is a single high-side driver with bootstrap input; the MIC5018 is a high-side driver with an internal charge pump, so it can stay on without switching. The other links lead to the driver families of three manufacturers.

When you compare them, look at: peak output current, maximum voltage of the floating channel, propagation delay and its difference between channels, under-voltage lockout level, and allowed dv/dt.

## 19. Useful Readings
Start with the training videos if you have never designed a gate drive. The application notes explain gate charge, gate resistor and bootstrap design step by step. The last link is a presentation on gate drivers by Fırat Deveci.

## 20. Isolation
Isolation has two reasons.

- **Safety:** nobody who touches the output or the control panel may come into contact with the mains.
- **Function:** circuits with different reference potentials must exchange signals and energy.

The diagram shows an isolated converter. The barrier crosses it from top to bottom, and only two parts bridge it: the **transformer** for the power and the **optocoupler** for the feedback signal. Everything left of the line belongs to the input side, everything right to the output side.

One forgotten connection makes the whole barrier useless. On a circuit board you should see the barrier as a strip without any copper.

## 21. Isolation
The inside of a laptop charger, with labels. Find the **isolation boundary** in the upper middle: it runs through the transformer.

On the primary side you find the bridge rectifier, the PFC circuit with its inductor and large capacitor, and the drive transistors. The secondary side has diodes, filter capacitors and a microcontroller. An opto-isolator carries the feedback across.

On the left you touch the laptop connector, on the right is the mains. The distance between the two sides is a safety distance fixed by standards, typically several millimetres.

## 22. Creepage and Clearance
A barrier can fail in two ways, so there are two distances.

**Clearance.** Air breaks down within nanoseconds if the peak voltage is high enough. So the clearance follows from the highest **surge** that can come from the mains, not from the working voltage. It grows with the altitude, because thin air breaks down more easily.

**Creepage.** On the surface of the board, dust and moisture form a thin conducting film. Small currents and sparks slowly burn a carbon track into the material, until the barrier fails. So the creepage follows from the **rms working voltage**, the pollution and the material. FR4 is one of the weaker materials in this respect.

**Click 2.** The numbers follow from the tables of IEC 60664-1 for mains of 230 V, overvoltage category II, pollution degree 2, FR4 and reinforced insulation: 3.0 mm and 5.0 mm. Reinforced means that this single barrier replaces two independent ones. The standard of your product can ask for more, so always check it. For the optocoupler and the transformer the same distances apply between their pins, inside and outside.

**The slot.** The creepage path has to go around the slot, because there is no surface to follow. The way through the air stays the same. The slot must be at least 1 mm wide to count.

Common mistakes: a track, a screw or a ground plane in an inner layer that enters the barrier strip.

## 23. (Galvanic) Isolation
Galvanic isolation means that no conductor connects the two sides, so no direct current can flow between them. Energy and information cross by a field.

A transformer does it with magnetic flux. It transfers power well, and the turns ratio adapts the voltage. Two properties to remember: it cannot transmit DC, and the capacitance between its windings still lets fast common-mode currents pass.

Isolation transformers for 50 Hz are large. At high frequency the same power needs only a small core, so converters have transformers of a few cubic centimetres.

## 24. (Galvanic) Isolation
One transformer drives both switches of a half bridge. The secondary windings are connected with **opposite dots**, so one gate gets a positive voltage while the other gets a negative one. The two switches cannot be on together, and the negative voltage holds the off switch safely.

The red path shows the gate current $i$ in the lower gate loop. The transformer supplies the gate **energy** too, so no floating supply is needed.

The limit is the volt-second balance: the average winding voltage must be zero. A long ON time would saturate the core, so the duty cycle is limited to about 50 % without extra circuits. The leakage inductance also slows the edges.

## 25. (Galvanic) Isolation
A ready-made pulse transformer in an IC package, from the outside and opened. Several small ring cores sit inside, each with a few turns of thin wire. "Hipotted" on the label means that each part has passed a high voltage test.

This one is made for network signals, but gate drive transformers look much the same. Small ring cores give a tight coupling, and the thin insulation of the wires is the isolation barrier.

## 26. (Galvanic) Isolation
The transformer can be put on the chip itself. Two flat spiral coils lie on top of each other, with a layer of polyimide between them. The drawing gives 20 µm for more than 5 kV.

At high frequency no iron core is needed. A short pulse of about a nanosecond is enough to transmit an edge, so the coils can be tiny. The photo shows the real chip with the coils and the output drivers side by side in one package.

Compared with an optocoupler there is no LED that ages, and the delay is shorter and more constant.

## 27. (Galvanic) Isolation
The block diagram of such a driver. Each channel has its own on-chip transformer for the signal and its own output stage. The dashed lines are isolation barriers: between input and outputs, and between the two outputs.

So each output can float freely, one at the switch node, one at ground, and either may be the higher one. The signal crosses the barrier, but the **gate power does not**: each side needs its own supply, for example a bootstrap circuit for the upper channel.

(The figure labels both supplies $V_{DD1}$; they are two separate supplies.)

## 28. (Galvanic) Isolation
Two capacitors can also form the barrier. The electric field passes, a DC current does not.

The example transfers power. The driver IC MAX256 puts out a square wave of opposite phase at ST1 and ST2. The two 0.45 µF capacitors carry the alternating current, and a diode bridge rectifies it on the isolated side.

The weak point: fast voltage jumps between the two sides also drive a current through the capacitors, $i = C\,dv/dt$. For 50 V/ns even 1 pF gives 50 mA. That is why large coupling capacitors like these fit only when the two grounds move slowly. Isolated gate drivers with capacitive signal transfer use tiny capacitors inside the chip.

## 29. Optic Isolation
The control signal feeds a light emitting diode. Its light reaches a phototransistor on the other side, and only light crosses the barrier. The dashed box is the optocoupler.

When the LED is on, the phototransistor conducts and pulls the bases down, so the MOSFET turns off. When the LED is off, the resistor pulls the bases up and the MOSFET turns on. The rest is the double emitter follower that you know.

The output side needs its own floating supply. A simple phototransistor is slow, with some microseconds of delay, and the LED loses brightness with age. Gate drive optocouplers with a built-in amplifier are much faster.

## 30. Optic Isolation
Here only one optocoupler isolates the controller from the power side. Behind it, a **level shifter** inside the driver IC passes the signal to the high-side driver, which floats on the switch node.

The dashed line in the optocoupler is a **shield**. It leads the capacitive current caused by fast dv/dt to ground, so that it does not switch the output by mistake.

The driver outputs have separate supplies, $V_{DD1}$ for the high side and $V_{DD2}$ for the low side. The level shifter gives no galvanic isolation; only the optocoupler does.

## 31. Isolated Driver Examples
Real parts to look at: an IGBT gate driver, the same with a built-in isolated DC/DC converter, which saves the floating supply, and two Infineon families. The 2EDF7175F has two isolated outputs for the two switches of a leg.

Read the first page and the block diagram of one of them. Find the isolation barrier, the peak current and the protection functions.

## 32. Comparison of Isolation Types
Each column shows one way to carry the gate signal over the barrier (red dashed line). Below it are the command, the quantity that crosses the barrier, and the gate voltage.

- **Pulse transformer:** the flux crosses. Only a change of flux induces a voltage, so the average gate voltage is zero. With a large duty cycle the positive part becomes too low. Choose **Stays on**: the flux settles and the gate voltage decays.
- **Coils on the chip** and **capacitor:** a high-frequency carrier crosses while the command is on. The other side detects it, so the output can stay on as long as you like. The carrier is drawn much slower than it is.
- **Optocoupler:** light crosses. It can also stay on, but the LED ages and the signal comes a little later.
- **Power for the gate:** only a transformer with a core transfers enough power easily. The others need a separate supply.

For fast switches such as SiC and GaN, check the **CMTI**, the common-mode transient immunity, in kV/µs or V/ns. It says how fast the two sides may move against each other before the signal is disturbed. 100 V/ns is a typical requirement.

## 33. Application Notes
Application notes on driver design. Useful topics to look for: how to calculate the gate resistor and the driver power from the gate charge, how to use the gate charge curve, and how to choose between isolation methods. The Texas Instruments and Semikron notes are good starting points for the calculations.

## 34. Considerations/Problems
From a simulation to a working board is a long way. The three pictures are the schematic, the layout and the finished converter.

In the schematic a wire is ideal. On the board every track has resistance, inductance and capacitance to its neighbours, and heat has to leave somewhere. Two boards with the same schematic can behave completely differently. The next slides collect the typical mistakes. Study them **before** you draw your board.

## 35. Not all grounds are same!
"Ground" is only a name for a reference. As soon as current flows through the copper, two points of the ground have different voltages.

- **PGND** carries large pulsed currents.
- **DGND** carries the fast currents of the logic.
- **AGND** is the quiet reference of sensors and of the control loop.

Example: 5 A through 2 mΩ of copper gives 10 mV. An ADC with 12 bits and 3.3 V has steps of 0.8 mV, so the error is 12 steps. A di/dt of 0.5 A/ns through 1 nH gives even 0.5 V. Connect the grounds at **one** well chosen point.

**The figure** shows this example. Sensor and controller are connected by a signal wire and by the ground copper. The power stage sends its pulses of 5 A through the same copper, here with 2 mΩ and 1 nH. The controller measures the signal against its own ground, so the voltage along the copper is added to it. The 10 mV during the pulse are hardly visible beside the 0.5 V at each edge of 10 ns. The inductance matters far more than the resistance, so a wider track alone does not help. The power current must not flow through this piece at all.

## 36. Use Ground or Power Planes
A board with a filled copper area as ground. A plane gives every signal a return path of low resistance and low inductance.

At high frequency the return current does not take the shortest way. It flows directly under the track, because this loop has the smallest inductance. So the plane must be **continuous** under important tracks. A slot or a row of vias across the path forces the current to make a detour, and the loop becomes an antenna.

## 37. Use Ground or Power Planes
The cut through a four-layer board: components outside, power plane and ground plane inside.

The short vertical vias connect each part to its plane. Where a via should not connect, the plane has a gap around it. The two planes lie close together and form a distributed capacitor with very low inductance.

Rules: one or more vias right at each ground pin, several in parallel for power, no long tracks from pin to via. A via has about 1 nH.

## 38. Avoid Ground Loops
Device A sends a small signal to device B. Both grounds are connected by the signal ground, and both have their own wire to earth. These wires form a closed loop.

The return current of the power stage arrives at the ground of B. It finds two ways to earth: 10 mΩ directly, or 20 mΩ through the signal ground and the wire of A. One third takes the long way. At 6 A, 2 A flow through the signal ground and put the ground of A 20 mV below the ground of B. B receives the signal of 10 mV with an error of 20 mV.

Choose **Earthed only through B**: there is no loop, no return current in the signal ground, and the signal is clean. A changing magnetic field through the loop would cause the same problem, $v = A\,\dfrac{dB}{dt}$.

Other remedies: isolation (optocoupler, transformer), differential signals, or one star point for all grounds. Never break the protective earth to remove a loop.

## 39. Avoid Ground Loops
Splitting the plane keeps the digital return current on the left and the analogue one on the right. The gap stops the noisy current from flowing under the analogue part.

But there is a trap: **no track may cross the gap**. The return current of such a track cannot follow it and has to go a long way around through the bridge at the top. The loop is large, it radiates, and it couples into the other side.

In many designs one solid plane with a good separation of the parts works better than a split plane.

## 40. Connection of Different Grounds
Where does the common return go to the power supply?

- **Worst:** at the analogue end. All digital return current passes through AGND.
- **Better:** at the digital end. AGND carries only its own current, but its reference moves with the voltage drop in DGND.
- **Best:** at the bridge between the two. Neither current flows through the other area.

The rule behind it is always the same: draw the path of each return current and make sure that no noisy current shares copper with a quiet one.

## 41. Identify High dI/dt paths
A boost converter with its currents in colour.

- **Green, inductor current:** continuous, low di/dt. The input loop is not critical.
- **Blue, MOSFET current** and **red, diode current:** both jump between zero and the inductor current. High di/dt.

The red and blue paths together form the output loop: MOSFET, diode, output capacitor. The inductance of **this** loop causes the voltage spike at turn-off. Place these three parts first and as close as possible, and put a ceramic capacitor right there.

For a buck converter the critical loop is at the **input**: input capacitor, high-side and low-side switch. Find it by asking which branches carry current in only one of the two switching states.

## 42. Be extremely careful with gate signals
- $L_{GS}$ (twice): the wires from driver to gate and back. They ring with the gate capacitance, and the gate voltage can exceed ±20 V. Keep them short and close together.
- $R_G$ damps the ringing and sets the speed. $C_{GE}$ and the two zener diodes protect the gate. $R_{GE}$ keeps the IGBT off when the driver has no supply.
- $L_{ES}$ carries the **load current**. If the driver return is connected to the power emitter, the voltage $L_{ES}\,di/dt$ is subtracted from the gate voltage. With 5 nH and 1 A/ns this is 5 V: the switching becomes slower, or the switch turns on again.

So use the **auxiliary emitter** (Kelvin connection). It connects the driver directly to the chip and carries no load current.

## 43. Be extremely careful with gate signals
The gate loop of the boost converter: driver, gate, source and back. The marked area is the loop.

$V_{GATE}$ is a square wave, but the current $I_{GATE}$ consists of short pulses, positive at turn-on and negative at turn-off, with peaks of one or more amperes. So the gate loop is a **high di/dt loop** as well.

- Put the driver next to the MOSFET and the return track directly under the gate track.
- Put the decoupling capacitor of the driver at its supply pins; the gate pulse comes out of it.
- Do not let the gate loop share copper with the power loop. The link explains the connections in detail.

## 44. Be extremely careful with gate signals: Turn-on by dv/dt
The lower switch is off, and its driver holds the gate at 0 V. Now the upper switch turns on, and the switch node rises from 0 to 400 V in 8 ns. The capacitance $C_{gd}$ between drain and gate has to be charged. Its current goes through the gate resistor to the driver, and a part goes into $C_{gs}$.

**Click 1.** If the edge lasts long enough, the whole current flows through $R_g$ and the formula gives the gate voltage. For a short edge $C_{gs}$ takes part of it:

$$\Delta v_{GS} = R_g C_{gd}\frac{dv}{dt}\left(1 - e^{-t_r/\tau}\right), \quad \tau = R_g\,(C_{gs}+C_{gd})$$

**Click 2, numbers** for $C_{gs} = 3$ nF and $C_{gd} = 50$ pF. With 10 Ω the gate reaches 5.8 V. With 2 Ω the limit is 5 V and the exact value is 3.7 V, still above the threshold of 3 V. With 1 Ω it is 2.3 V. If the switch turns on, a short-circuit current flows through both switches at every edge. It is not destructive at once, but the loss and the noise are high.

**Click 3.**

- A small $R_{off}$ with a diode, as in the slide about the gate resistor.
- A negative gate voltage. The grey curve starts at −5 V and stays below 1 V even with 10 Ω.
- A Miller clamp: a small transistor in the driver connects the gate directly to the source after turn-off.
- A slower edge, or a device with a smaller ratio $C_{gd}/C_{gs}$.

The inductance of the gate loop adds to the problem, since it hinders the driver just like the resistor. The internal gate resistance also counts, and nothing outside can remove it. The threshold falls with temperature, so test when hot. The curves assume constant capacitances; the real $C_{gd}$ is much larger at low $v_{DS}$, and the first part of the edge is worse than calculated.

## 45. Place decoupling/filtering capacitors properly
Two boards with the same capacitors.

**Do this:** the capacitors sit directly at the pins of the IC, with short, wide connections.

**Don't do this:** they stand far away and are connected by long thin tracks. With 10 nH per cm, a track of 2 cm adds about 20 nH. At 50 MHz this is 6 Ω, while the capacitor itself has far less than 1 Ω. The capacitor is still in the schematic, but for fast pulses it is no longer there.

Place the decoupling capacitors before you route any signals, the smallest one nearest to the pin.

## 46. Place decoupling/filtering capacitors properly
The subject here is the routing of bypass capacitors when all parts and connections are on one layer.

The current should pass **through** the pads of the capacitor on its way to the pin: supply, then capacitor, then IC pin. If the capacitor hangs on a side branch, its connection inductance is in series with it, and part of the noise goes past it.

The ground pad matters as much as the supply pad. Connect it to the ground pin of the IC by the shortest way, or with several vias at the pad if there is a plane.

## 47. Be careful when placing inductors
An inductor with an open core has a field outside the winding, near the air gap most of all.

- In a **copper plane** below, the changing field induces eddy currents. They cause loss and reduce the inductance.
- In nearby **signal tracks** it induces a voltage. High impedance nodes, such as the feedback divider or a current sense input, suffer most.

What to do: use a shielded inductor, keep sensitive tracks away and never route them under the inductor. Whether to remove the copper below it depends on the part: check the recommendation of the manufacturer. The switch node pad needs little copper in any case.

## 48. Sometimes noise just exist due to measurement
The probe is connected with its long ground lead. Lead and probe form a large loop, parallel to the board. The changing magnetic field of the converter passes through this loop and induces a voltage, which appears as spikes on the triangular ripple.

The spikes are not in the circuit, they are made by the measurement. Students often add filters against noise that does not exist. Check first with the tip on its own ground: if the spikes stay, they are pickup.

## 49. Sometimes noise just exist due to measurement
The same board, the same signal. Now the probe uses a short ground spring, and the small loop is perpendicular to the board. Less area and less flux through it, so the induced voltage is much smaller, and the true triangular ripple appears.

Compare the two screens: the triangle is the same, only the spikes are different. Use this method for the ripple measurement of your project, and switch on the 20 MHz bandwidth limit.

## 50. Considerations/Problems
Cables couple through electric and magnetic fields. Two measures help.

- **Twisting:** the small loops between the two wires have alternating direction, so the voltages induced by an external magnetic field cancel. It also reduces the inductance.
- **Shielding:** a foil or braid leads the capacitive current of an electric field to ground.

UTP has twisted pairs without a shield. FTP has a foil, STP a shield around the pairs, S/FTP a braid outside and foils around each pair. For gate signals and encoder cables near an inverter, use twisted and shielded cable, and connect the shield over its whole circumference, not with a long wire.

## 51. Considerations/Problems
An isolated gate drive still has capacitance across its barrier: $C_{ps}$ between the windings of the isolated power supply and $C_{op}$ between the two sides of the optocoupler.

The source of the upper MOSFET, which is the "isolated ground", jumps by $V_{dc}$ at every edge. This dv/dt drives common-mode currents through the two capacitances into the control ground, shown in green.

Example: 10 pF and 50 V/ns give 0.5 A. It flows through the ground of the controller and can cause a reset or a wrong gate pulse, exactly at the moment of switching.

Remedies: supplies and couplers with low coupling capacitance, a common-mode choke in the supply line, a separate supply for each driver, and a small $L_\sigma$ in the gate connection.

## 52. Considerations/Problems
In high power converters the connection between DC capacitor and power module is a bus bar with hundreds of amperes. Its inductance produces the spike at turn-off.

Two separate bars at a distance enclose a large area. For flat plates on top of each other the inductance per length is

$$L' = \mu_0\,\frac{d}{w}$$

With an insulation of $d = 0.5$ mm and a width of $w = 50$ mm this is 13 nH per metre. Two bars with 50 mm between them have around 0.9 µH per metre, about 70 times more.

The currents in the two plates are opposite, so their magnetic fields cancel almost everywhere except in the thin insulation. The plates also form a capacitor, which helps to filter.

## 53. Considerations/Problems
Guides for the layout of your board: layout for low EMI, techniques for high-speed boards, common design problems and general guidelines.

Use them as a checklist before you order the board: small commutation loop, small gate loop, capacitors at the pins, solid ground plane without slots, quiet signals away from the switch node, and test points for the ground spring.
