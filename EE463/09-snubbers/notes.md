## 2. What is a Snubber?
Outside electrical engineering, a snubber is a device that absorbs shocks. This one is a rubber buffer with a threaded bolt: it stands under a machine, and the rubber turns vibration into a little heat instead of passing it on.

An electrical snubber does the same with a sudden change of voltage or current: it takes up the energy and turns it into heat in a resistor.

## 3. What is a Snubber?
A mooring snubber for boats. A wave pulls the boat suddenly; without the rubber part the rope would tighten with a jerk and could break the cleat. The rubber stretches, so the same energy is absorbed over a longer time with a smaller force.

Compare: mass corresponds to inductance, speed to current, force to voltage. Stopping a current suddenly gives a high voltage, stopping it softly gives a low one.

## 4. Why do we need snubbers in power electronics?
- **Voltage transients:** stray inductance creates a spike at turn-off that can exceed the rating of the device.
- **dv/dt:** a fast voltage edge pushes current through the gate-drain capacitance and can turn a MOSFET or thyristor on by accident.
- **Switching loss:** the snubber takes over the current while the voltage rises. The loss moves from the transistor to a resistor, which is easier to cool. The total loss does not always get smaller.
- **EMI:** slower edges and less ringing mean less high frequency noise.
- **Arcing:** when a relay contact opens an inductive load, the snubber gives the current another path, so no arc burns the contact.

## 5. Let's tart From Your Project: the Synchronous Buck
The example for this lecture is the hardware project: a synchronous buck from 48 V to 12 V at 100 kHz.

Click 1: Q1 connects the switch node to 48 V for 25 % of the period, Q2 connects it to ground for the rest.

Click 2: the inductor current has a mean of 5 A and a ripple of about 2 A peak to peak, so it is about 6 A when Q1 turns off. A switching edge lasts some 10 ns, only 0.1 % of the period. In this time the current hardly changes, so we can treat the inductor as a constant 6 A current source.

Click 3 asks if the edges are clean on a real board. The next slide answers: no.

## 6. Zoom In on a Switching Edge
Click 1: when Q1 is off it should see the input voltage, 48 V. The measurement shows a spike to 84 V.

Click 2: the zoom shows an overshoot of 36 V and a damped oscillation at about 50 MHz.

Click 3: there are two problems. A 100 V MOSFET has only 16 V left, and at a higher load current or input voltage the margin disappears. And the 50 MHz ringing radiates and couples into the rest of the board.

Note the time scales: the switching period is 10 µs, one ringing period 20 ns. On a normal scope setting you see only a thin vertical line, so zoom in.

## 7. The Ideal Turn-off
The switching cell is the part of the circuit where the current changes its path. The inductor is replaced by a current source of 6 A.

Click 1: when Q1 stops conducting, the 6 A must continue. The voltage at the switch node falls until the diode of Q2 conducts.

Click 2: with the diode on, the switch node is at ground and Q1 has exactly $V_{in} = 48$ V across it. No overshoot is possible, because nothing in the ideal circuit stores energy except the source and the constant current.

Click 3: so the spike must come from parts that are missing in this schematic.

## 8. Reasons for Transients
Every conductor has inductance, and $v = L\,\dfrac{di}{dt}$. With slow signals you never notice it. In a converter $di/dt$ reaches 1 A per ns, so 10 nH already gives 10 V.

- **Device inductance:** bond wires and legs of the package. A TO-220 or TO-247 has around 10 nH, a flat SMD package 1 to 2 nH.
- **PCB or line inductance:** tracks, vias, cables, and the capacitors themselves.

You choose the package and draw the layout, so a large part of it is in your hands.

## 9. Where are the Parasitic Components?
This is the schematic everybody draws: input capacitor, two switches, inductor, output capacitor and load. It contains only the parts you buy.

Before you go on, try to mark the places where a real board has extra inductance, capacitance or resistance.

## 10. Synchronous Buck with Parasitic Components
The blue parts are the parasitic ones.

- $L_{P1}$, $L_{P2}$: legs and tracks of the two switches. $L_{P3}$: ground connection. $L_{P4}$: inductance of the input capacitor.
- $C_{P1}$, $C_{P2}$: output capacitances of the switches, with their body diodes beside them.
- $R_{P1}$: track resistance. ESR and ESL: series resistance and inductance of the output capacitor.

Follow the loop $C_{IN}$, upper switch, lower switch, ground and back. The current in this loop is switched on and off in nanoseconds, so its inductances **add up** to $L_s = L_{P1}+L_{P2}+L_{P3}+L_{P4}$. The inductor $L$ is not in this loop, and a few nH in series with it do no harm.

## 11. Reduce Parasitic Components
Inductance is set by the area between the outgoing and the returning conductor. Bring them close together and the magnetic fields cancel.

- **Transformer:** the leakage inductance depends on the winding. Interleave primary and secondary.
- **PCB:** put the return path directly under the forward path, on a plane in the next layer. Place the input capacitor right at the switches.
- **Large DC links:** wide flat plates for plus and minus with a thin insulating sheet between them. Such a laminated bus bar reaches some tens of nH where cables would have some hundreds.

This costs nothing during the design, and it is hard to change afterwards.

## 12. L_s, C_p and t_f
All the parasitics of the previous slides reduce to two numbers.

Click 1: $L_s$ is the inductance of the whole **commutation loop**, marked in the circuit. The load inductor is not in it.

Click 2: $C_p$ is the capacitance from the switch node that has to be charged when Q1 turns off, mainly $C_{oss}$ of Q1, plus Q2 and the board.

Click 3: $t_f$ is the time in which the current in Q1 falls. A stronger gate drive makes it shorter: less switching loss, but more $di/dt$.

Before the turn-off, the 6 A flows through $L_s$. Afterwards it must be zero there. The energy $\tfrac12 L_s I^2$ has to go somewhere, and only $C_p$ is available.

## 13. Where Does the Spike Come From?
The first estimate uses $v = L\,di/dt$. The current in the loop has to change by 6 A in 10 ns:

$$\Delta V = 20 \text{ nH} \cdot \frac{6 \text{ A}}{10 \text{ ns}} = 12 \text{ V}$$

Click 2 gives a rule worth remembering: 1 cm of wire or track is about 10 nH. So 20 nH is only 2 cm of connection.

But the scope showed 36 V, three times more. The formula assumes that the current in $L_s$ follows the switch. In fact $C_p$ keeps the current flowing after the switch is off, and the pair oscillates. The estimate is good only if $t_f$ is longer than the ringing period of 20 ns.

## 14. The Energy View: L_s Rings with C_p
When the switch is off, $L_s$ and $C_p$ form a resonant circuit. The current $I$ in $L_s$ falls to zero while $C_p$ charges above 48 V. All the energy is then in the capacitor:

$$\Delta V = I\sqrt{L_s/C_p} = I\,Z_0$$

Click 1 with 20 nH and 500 pF: $Z_0 = 6.3$ Ω, $\Delta V = 6 \cdot 6.3 = 38$ V, peak 86 V. At 7.5 A it is $48 + 47 = 95$ V.

The simple formula ignores the fall time and all losses, so it gives an upper limit. The scope shows 84 V. The ringing frequency is $f_0 = 1/(2\pi\sqrt{10^{-17}}) = 50$ MHz.

Note: the overshoot depends on the **current**, not on the input voltage. Test at full load.

## 15. Voltage Waveforms (For IGBT)
A real measurement on an IGBT module at turn-off: 200 V and 400 ns per division.

**Black, without snubber:** the voltage shoots far above $V_{CC}$. The spike $V_1$ is about 2.8 divisions, more than 500 V.

**Brown, with a snubber capacitor:** the first spike $V_2$ is only about 150 V. It is followed by a slow oscillation $V_3$ of about the same height.

So the snubber did not remove the energy. It moved it into a larger capacitor, where the same energy gives a smaller voltage and a lower frequency. The half period of about 0.8 µs means about 650 kHz.

## 16. Equivalent Circuit for IGBT
The equivalent circuit explains the two waveforms. Black bars are inductances.

- **DC link capacitor** with its parasitics $L_{ESR}$ and $R_{ESR}$, far away.
- **Bus bars** $L_{DC+}$ and $L_{DC-}$.
- **Snubber capacitor** with its own small inductance $L_{Snubber}$, mounted directly on the module terminals DC+ and DC−.
- **Module** with internal inductances $L_C$ and $L_E$, which no external part can reach.

Without snubber the current loop includes everything. With snubber the fast current takes the short way through $C_{Snubber}$, and the bus bar inductance is no longer in the fast loop.

## 17. RC Snubber
The simplest dissipative snubber: a resistor and a capacitor in series, connected directly across the switch.

When the switch opens, the current can flow through R into C, so the voltage rises more slowly. The resistor damps the oscillation between the stray inductance and the capacitances. The capacitor is needed to block the DC: without it the resistor would burn power all the time.

When the switch closes, C discharges through R and the switch. Without R this current would be a dangerous spike.

## 18. RC Snubber
RC snubbers can be bought as ready parts with resistor and capacitor in one housing. The photo shows some of them with a scale in millimetres; the values, such as 0.1 µF and 120 Ω, are printed on them.

They are typical for mains voltage: across relay contacts, triacs and motor switches. For a converter with 50 MHz ringing they are far too large and too inductive. There you use two small SMD parts right at the switch.

## 19. Snubber Equations
The formulas belong to the module circuit with a snubber capacitor. $i_c$ is the current at turn-off.

- $\Delta V_1$: without snubber the total inductance $\Sigma L$ counts.
- $\Delta V_2$: with snubber only the module and the snubber itself count, $L_C + L_E + L_{Snubber}$. Choose a snubber capacitor with low inductance.
- $\Delta V_3$: the energy of the bus bars goes into the snubber, $\tfrac12 L_{DC-Link}\, i_c^2 = \tfrac12 C_{Snubber}\, \Delta V_3^2$. A larger capacitor makes it smaller.
- $f$ is the resonance of the bus inductance with the snubber capacitor.

Example: 100 nH, 1 µF and 400 A give $\Delta V_3 \le 400\sqrt{0.1} = 126$ V and $f = 500$ kHz.

## 20. Interactive: RC Snubber Explorer
The page starts with the project values: 20 nH, 500 pF, 6 A and nothing across the switch. You see the 84 V peak and 50 MHz ringing.

Work through the method of the next slides:

- Choose **Test capacitor** and read the new frequency.
- Choose **RC snubber** with $R_s \approx 6.3$ Ω and $C_s = 2$ nF. The peak falls to about 58 V and the ringing is gone after two cycles.
- Make $R_s$ very small: the ringing returns at a lower frequency, because $C_s$ now simply adds to $C_p$.
- Make $R_s$ very large: the snubber is almost disconnected, and the original ringing returns.

## 21. Step 1: Measure the Parasitics
You know neither $L_s$ nor $C_p$, but the ringing contains both. One measurement gives one equation, so a second one with a known capacitor is needed.

$f \propto 1/\sqrt{C}$ with the same $L_s$. Dividing the two frequencies removes $L_s$:

$$\left(\frac{f_1}{f_2}\right)^2 = 1 + \frac{C_{test}}{C_p}$$

Click 3: $(50/25)^2 = 4$, so $C_p = 1.5/3 = 0.5$ nF and $L_s = \dfrac{1}{(2\pi \cdot 50 \cdot 10^6)^2 \cdot 0.5 \cdot 10^{-9}} = 20$ nH.

A useful shortcut: if the frequency **halves**, then $C_p = C_{test}/3$. Choose $C_{test}$ so that the frequency changes clearly.

## 22. Step 1: Measure the Parasitics
The long ground lead of a probe forms a loop with the tip. It has around 100 nH or more, and together with the input capacitance of the probe it rings by itself, often between 50 and 200 MHz. You would then measure your probe and not your board.

Use the short **ground spring** on the bare tip, and touch the two pins of the switch directly. A passive probe adds about 10 pF, small compared with 500 pF. Check also the bandwidth: for 50 MHz ringing use a scope and probe of 200 MHz or more, and no bandwidth limit.

## 23. Step 2: Choose R_s and C_s
**Resistor.** $L_s$ and $C_p$ ring because nothing takes their energy. A resistor near the characteristic impedance $Z_0$ takes it fastest. Much smaller and $C_s$ just adds to $C_p$; much larger and the snubber does nothing. Here $R_s \approx 6.3$ Ω; take 6.2 or 6.8 Ω.

**Capacitor.** To give the resistor full effect, $C_s$ must be clearly larger than $C_p$: 3 to 4 times, here 1.5 to 2 nF.

**Loss.** Every cycle C is charged through R, which loses $\tfrac12 C_sV^2$, and discharged through R, which loses the other half. For 2 nF, 48 V, 100 kHz:

$$P = 2 \cdot 10^{-9} \cdot 48^2 \cdot 10^5 = 0.46 \text{ W}$$

R decides how fast this happens, not how much. A 0402 resistor would burn: choose the power rating. At 400 V the same capacitor would lose 32 W.

## 24. Choosing Snubber Parts
**Capacitor.** C0G and polypropylene keep their value at any voltage and have low loss. An X7R part may have only half its capacitance at the working voltage. The current is $C\,dv/dt$: 2 nF with 48 V in 10 ns is about 10 A, so check the pulse rating.

**Resistor.** A wire-wound resistor is a coil. Some 100 nH in series would make the snubber useless at 50 MHz. Use a chip or carbon composition resistor, and split the loss over several in parallel.

**Placement.** The snubber can only act on the inductance outside its own loop. If its connections are 2 cm long they add 20 nH, as much as the problem itself. Put it across drain and source.

## 25. RC Snubber Applications Notes
All four notes use the same method: measure the ringing, calculate the parasitics, choose R and C, check the loss. The second is a short recipe in seven steps and a good start for the project. The third has layouts for buck converters. The last one is for snubber capacitors on IGBT modules, and the previous module figures come from this kind of document.

## 26. Diode Snubbers
Without the diode, opening the switch forces the inductor current to stop at once, and $L\,di/dt$ becomes a very high voltage that arcs over the switch.

With the diode, the current continues in the loop of L and diode. The voltage across L is limited to about 0.7 V, so the switch sees only the source voltage plus 0.7 V.

The price is time: the current decays slowly with $L/R_L$. A relay with a simple diode opens late. A resistor or zener diode in series with the diode gives a higher voltage and a faster decay. Watch the direction: in normal operation the diode must block.

## 27. Diode Snubbers: RCD Snubber
The snubber is the blue part: diode D in parallel with resistor R, in series with capacitor C, across the switch Q. The load inductor carries the constant current $I$, and $D_f$ is its freewheeling diode.

**Turn-off:** the load current moves from Q through D into C. The voltage rises with $dv/dt = I/C$ instead of jumping, while the current in Q falls to zero. So Q never sees a high voltage and a high current together. At $v = V$ the diode $D_f$ takes the current.

**Turn-on:** C discharges through R and Q. D blocks, so R limits this current to $V/R$.

Design: $C \approx \dfrac{I\,t_f}{2V}$ lets the voltage reach $V$ just at the end of the current fall. Choose R so that $3RC$ is shorter than the smallest on-time.

## 28. RCD Snubber, live
Follow the dots to see where the load current flows. The circuit has 400 V, and the current in Q falls in 0.2 µs.

- **Q on:** the current flows through Q, and C is empty.
- **Turn-off:** the dots move into D and C, and $v_Q$ rises as a ramp. The grey line is the voltage without a snubber.
- **C full:** the current circulates in $D_f$.
- **Turn-on:** C empties through R. This current adds to the load current in Q.

Try $C$ from 1 to 20 nF at 20 A. The loss in Q falls from its value without snubber, $\tfrac12 V I t_f = 800$ µJ, to almost nothing, but the loss in R grows as $\tfrac12 CV^2$. With 10 nF the sum is already larger than without a snubber. A small C, about 2 to 3 nF here, gives the lowest total, about 450 µJ. Then change R: the loss stays the same, only the current peak and the discharge time change.

## 29. Diode Snubbers: RCD Snubber
In a flyback converter the primary current should move to the secondary when the switch opens. The part of the flux that does not reach the secondary, the **leakage inductance**, cannot transfer its energy. Its current would charge the drain capacitance to a very high voltage.

The RCD network gives it a path: the current flows through the diode into $C_s$, and $R_s$ turns the energy into heat until the next cycle.

Note the difference to the previous circuit. Here C is large and keeps a nearly constant voltage, so it works as a **clamp**: it limits the peak voltage but does not slow the edge. The clamp voltage must be higher than the reflected output voltage $V_{ro}$; otherwise it also takes energy that belongs to the load.

## 30. Interactive: RCD Clamp Explorer
The drain voltage has three levels: $V_{in}$, plus the reflected output voltage $V_{ro}$, plus the leakage spike up to $V_{in}+V_{sn}$. The clamp loss is

$$P = \tfrac12 L_{lk} I_{pk}^2 f_{sw} \cdot \frac{V_{sn}}{V_{sn}-V_{ro}}$$

- Raise $R_{sn}$: the clamp voltage goes up and the loss goes down, but the MOSFET needs a higher rating.
- Bring $V_{sn}$ close to $V_{ro}$: the loss rises steeply.
- A clamp voltage of 2 to 2.5 times $V_{ro}$ is a usual compromise. The loss is then 1.7 to 2 times the leakage energy.
- Halve $L_{lk}$: the loss halves. A better transformer is better than a better clamp.

## 31. Summary
Follow this order.

1. **Layout.** The energy is $\tfrac12 L_s I^2$, so half the inductance means half the problem, for free.
2. **Measure** $f_1$, add $C_{test}$, measure $f_2$, and calculate $C_p$, $L_s$, $Z_0$.
3. **Design** only if the peak or the ringing is really too high. A snubber costs power.
4. **Choose parts** with low inductance and enough power rating.
5. **Check** the result with a short ground spring. If nothing changes, the snubber is too far away or its values are wrong.

## 32. Your Hardware Project: Ringing or Ripple?
The output must stay within 120 mV peak to peak. Two different things appear on the scope.

- **Ripple** at $f_{sw}$: from the inductor current, the output capacitor and its ESR. You fix it with L, C and ESR.
- **Spikes** at about 50 MHz: from the switching edges, coupled through stray capacitance and the probe loop. A bigger output capacitor does not remove them.

Clicks 2 and 3: measure directly on the output capacitor with the ground spring and the 20 MHz limit; this is the usual way to specify ripple. Click 4 is a test for your setup: connect the tip to its own ground **on the board**. Whatever remains is picked up by the probe.

Click 5: a snubber can be added to a finished board if the leads are only millimetres long.

## 33. Final Exercise (40 min)
The worksheet repeats the whole lecture on one board. Use this order.

- **A:** $\Delta V = I\sqrt{L_s/C_p}$, then compare $V_{in}+\Delta V$ with the rating.
- **B:** $C_p = \dfrac{C_{test}}{(f_1/f_2)^2-1}$, then $L_s = \dfrac{1}{(2\pi f_1)^2 C_p}$.
- **C:** $R_s = \sqrt{L_s/C_p}$, $C_s = 3$ to $4\,C_p$, then the loss $C_sV^2f_{sw}$.
- **D:** decide by frequency: 100 kHz is ripple, 50 MHz is ringing.
- **E:** open the link with your group number. Measure with the cursors, enter your values and check the design.

Measure the time of several ringing cycles and divide; this is more accurate than one cycle.
