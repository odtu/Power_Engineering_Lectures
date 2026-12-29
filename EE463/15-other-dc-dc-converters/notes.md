## 2. Slobodan Ćuk
Slobodan Ćuk developed the converter that carries his name during his research at the California Institute of Technology in the 1970s. He looked for a topology with an inductor at both the input and the output. The same work produced the averaged models of switching converters that are still used to design controllers.

The name is pronounced "chook".

## 3. Ćuk converter
Read the circuit from left to right: inductor $L_1$, switch $T$, coupling capacitor $C_1$, diode $D$, inductor $L_2$ and output capacitor.

- **Click 1:** the output is negative with respect to the common line. Note the polarity marks at $V_o$.
- **Click 2:** both ports have an inductor, so the currents are smooth. If the diode is replaced by a transistor, power can flow in both directions.
- **Click 3:** in the converters before, an inductor transferred the energy. Here the capacitor $C_1$ does it. All the power passes through $C_1$.

Its average voltage follows from the outer loop. The average inductor voltages are zero, so $V_{C1} = V_d + V_o$.

## 4. Ćuk converter
Draw the two circuits yourself before going on. Start from the inductor currents, since they cannot jump. Both flow towards the middle of the circuit: $i_{L1}$ from the source, $i_{L2}$ from the output.

- Switch closed: both currents pass through $T$.
- Switch open: both currents must pass through $D$.

Then find the direction of the current in $C_1$ in each state. It has to reverse, because the average current of a capacitor is zero.

## 5. ON State
**Click 1:** $T$ connects the positive side of $C_1$ to ground. The other side, the anode of the diode, is at $-V_{C1}$, and the diode blocks.

**Click 2:** the switch carries $i_{L1}+i_{L2}$. The first comes from the source, the second from the output loop.

**Click 3:** $i_{L2}$ flows through $C_1$ and discharges it. The energy goes to $L_2$ and to the load. The inductor voltages are $v_{L1}=V_d$ and $v_{L2}=V_{C1}-V_o$. Since $V_{C1}=V_d+V_o$, the second one is also $V_d$. Both currents rise.

## 6. OFF State
**Click 1:** the inductor currents force the diode on. It carries $i_{L1}+i_{L2}$.

**Click 2:** the inductor voltage is $v_{L1}=V_d-V_{C1}=-V_o$, so $i_{L1}$ falls. In the output loop $v_{L2}=-V_o$, so $i_{L2}$ falls as well.

**Click 3:** $i_{L1}$ flows through $C_1$ and charges it. The source and $L_1$ fill the capacitor again, while $L_2$ feeds the load.

Switch and diode must both block $V_{C1}=V_d+V_o$ and carry the sum of the currents, the same stress as in the buck-boost converter.

## 7. Operating States
The two inductor voltages are identical: $V_d$ while the switch is on and $-V_o$ while it is off. Check this for $L_2$: $V_{C1}-V_o = V_d+V_o-V_o = V_d$.

The areas above and below the axis must be equal:

$$V_d\,D T_s = V_o\,(1-D)T_s$$

Equal voltages at all times also mean that you can wind both inductors on one core. With the right coupling, the ripple of one of the currents can even be made zero.

## 8. Operating States
Both currents fall during $t_{off}$ and rise during $t_{on}$. The plot begins with the off state. The ripple is

$$\Delta i_{L1} = \frac{V_dDT_s}{L_1}, \qquad \Delta i_{L2} = \frac{V_dDT_s}{L_2}$$

The averages are different. $I_{L1}$ is the input current and $I_{L2}$ is the output current, with $I_{L2}/I_{L1} = (1-D)/D$. You can also get this from the charge balance of $C_1$: it gains $I_{L1}(1-D)T_s$ and loses $I_{L2}DT_s$.

## 9. Ćuk Converter, live
Red dots are $i_{L1}$, orange dots $i_{L2}$. Hold the switch on: the orange loop passes backwards through $C_1$, the energy in the capacitor falls and the load is fed. Hold it off: now the red loop passes through $C_1$ and the energy rises.

Neither inductor current is ever interrupted, unlike in the buck-boost converter. Move $D$ through 0.5. Below it, the output voltage is smaller than 10 V and the output current is the larger one. Above it, the order reverses. The voltage of $C_1$ always lies $V_d$ above the output voltage.

## 10. Ćuk converter
The volt-second balance gives

$$\frac{V_o}{V_d} = \frac{D}{1-D}$$

This is the same relation as for the buck-boost converter, with a reversed polarity as well. For $D<0.5$ the magnitude goes down, above it goes up.

You can see the circuit as a boost converter ($L_1$, $T$) followed by a buck converter ($L_2$, $D$), with the gains $\frac{1}{1-D}$ and $D$. The two share one switch and one diode.

## 11. Input/Output Ripple?
Look at the position of the inductor in each circuit. Where the inductor is in series with a port, the current of this port is continuous.

- **Buck:** continuous at the output, chopped at the input.
- **Boost:** continuous at the input, chopped at the output.
- **Buck-boost:** chopped at both ports, because the inductor is connected to ground.

The arrows show size and polarity of the voltages. In the third circuit the output arrow points the other way. Chopped currents load the capacitors with a high rms current and cause conducted interference.

## 12. Ćuk converter
With an inductor at each port, the source sees only the triangle ripple of $i_{L1}$ and the output capacitor only that of $i_{L2}$. The chopped currents exist, but they circulate inside the converter, through $T$, $D$ and $C_1$.

For the output ripple you can use the formula of the buck converter, because the output stage is the same: $\Delta V_o = \Delta i_{L2}T_s/(8C)$.

## 13. Ćuk converter
- "Ripple free" should be read as "with small ripple". Both currents are continuous with a triangle on top, and the inductance sets its size.
- **Click 1:** a smaller filter is enough on both sides, and EMI limits are easier to meet.
- **Click 2:** a nearly constant source current suits batteries, fuel cells and PV arrays. It also allows a current sensor without a pulsating signal.

## 14. Ćuk converter
- **Click 1:** $C_1$ must carry all the transferred energy, so it is large. Its ripple is $\Delta v_{C1} = I_{L1}(1-D)T_s/C_1$.
- **Click 2:** it carries $I_{L1}$ in one state and $-I_{L2}$ in the other. The rms value is $I_o\sqrt{D/(1-D)}$, of the order of the load current. Film or ceramic capacitors are suitable, while an electrolytic capacitor would overheat.
- **Click 3:** there are two inductors and two capacitors. The transfer function has order four, and resonances between $L_1$, $L_2$ and $C_1$ make the control difficult.

## 15. Practical Product: LM2611
Find the parts of the circuit in the application diagram: $L_1$ (15 µH), the coupling capacitor $C_{CUK}$ (1 µF), the diode to ground, $L_2$ (47 µH) and the output capacitor (22 µF). The switch is inside the chip between SW and GND.

The converter makes $-5$ V at 300 mA from $+5$ V. The magnitudes are equal, so the duty cycle is about 0.5. The two feedback resistors divide the output voltage for the NFB pin, which is made for a negative voltage. The parts are this small because the chip switches at more than 1 MHz.

## 16. Practical Product: LM2611
The evaluation board shows the real size. The two inductors, the coupling capacitor and the chip sit close together, so the loop of switch, $C_1$ and diode has a small area. This loop carries the chopped current, and its stray inductance would cause voltage spikes.

For low power the drawback of a "bulky" capacitor disappears: at above 1 MHz a ceramic chip capacitor of 1 µF is enough.

## 17. Example
**Duty cycle:** $D/(1-D)=5/10$, so $D=1/3$. The currents are $I_{L2}=I_o=5/5=1$ A and $I_{L1}=5/10=0.5$ A. With $T_s=20$ µs, $V_{C1}=10+5=15$ V.

**Capacitor voltage:**

$$\Delta V_{C1} = \frac{I_{L1}(1-D)T_s}{C_1} = \frac{0.5\cdot\tfrac23\cdot20\,\mu\text{s}}{5\,\mu\text{F}} = 1.33\ \text{V}$$

This is 8.9 % of 15 V.

**Inductor currents:**

$$\Delta i_{L1}=\Delta i_{L2} = \frac{V_dDT_s}{L} = \frac{10\cdot\tfrac13\cdot20\,\mu\text{s}}{1\,\text{mH}} = 0.067\ \text{A}$$

This is 13.3 % of $I_{L1}$ and 6.7 % of $I_{L2}$. All values are peak to peak. The assumption of constant values is acceptable for a first design.

## 18. SEPIC Converter
**Click 1:** the name stands for single-ended primary-inductor converter.

**Click 2:** compare it with the Ćuk converter. The left part is the same: $L_1$, switch and coupling capacitor. On the right, $L_2$ and the diode have changed places.

**Click 3:** the left part resembles a boost converter, the right part ($L_2$, diode, $C_2$) a buck-boost converter. The result can step up and down like the buck-boost, but the output is **positive**.

## 19. SEPIC Converter
A lithium cell has 4.2 V when full and about 3 V when empty. A 3.3 V supply lies between the two, so the converter must first step down and later step up. The SEPIC does it with one switch connected to ground, which is easy to drive.

**Click 1:** with the switch off, $C_1$ blocks the dc path from input to output, and the output voltage falls to zero. In a boost converter the input remains connected to the output through inductor and diode.

## 20. Operating Modes
Get the average values first. In the loop $V_s$, $L_1$, $C_1$, $L_2$ the average inductor voltages are zero, so $V_{C1}=V_s$. The coupling capacitor holds the input voltage, whatever the duty cycle.

The average current in $C_1$ is zero. Therefore the average of $i_{L1}$ is the input current and the average of $i_{L2}$ equals the load current. Mind the reference directions: $i_{L2}$ points upwards, and the plus sign of $v_{L2}$ is at the bottom.

## 21. Operating Modes: ON State
The closed switch puts $L_1$ across the source: $v_{L1}=V_s$. On the other side it puts $C_1$ across $L_2$. With $V_{C1}=V_s$ this gives $v_{L2}=V_s$ too, so both currents rise.

The switch carries $i_{L1}+i_{L2}$. The capacitor $C_1$ delivers $i_{L2}$ and discharges, so $i_{C1}=-i_{L2}$ with the arrow in the figure. The diode blocks the voltage $V_s+V_o$, and $C_2$ alone supplies the load.

## 22. Operating Modes: OFF State
Both inductor currents flow through the diode to the output. $i_{L1}$ passes through $C_1$ and charges it.

Kirchhoff's voltage law in the outer loop gives the equation on the slide. **Click 1:** with $v_{C1}=V_s$ the source cancels, and $v_{L1}=-V_o$. The volt-second balance is then

$$V_s\,D = V_o\,(1-D) \;\Rightarrow\; V_o = \frac{D}{1-D}V_s$$

$L_2$ lies directly across the output, so $v_{L2}=-V_o$ as well. The open switch blocks $V_s+V_o$.

## 23. Operating Modes: Currents
All curves share the same time axis.

- $V_{Q1}$ alternates between 0 and $V_{IN}+V_{OUT}$: the rating of the switch.
- $I_{Q1}$ and $I_{D1}$ are the two parts of the sum $I_{L1}+I_{L2}$. Their level is $I_{IN}+I_{OUT}$ plus ripple.
- $I_{Cs}$, the current of the coupling capacitor, jumps between $-I_{OUT}$ and $I_{IN}$. Both areas are equal.
- $I_{L1}$ is the input current, smooth. $I_{L2}$ has the load current as its average.

The output capacitor is fed by $I_{D1}$, which is chopped. This is the difference to the Ćuk converter.

## 24. Example (Handout)
The exercise itself is on the handout. As preparation, here is a typical calculation with numbers of our own: $V_s=9$ V at the lowest input, $V_o=12$ V, $I_o=2$ A, $f_s=100$ kHz.

- Duty cycle: $D=V_o/(V_s+V_o)=12/21=0.571$
- Input current: $I_{in}=24/9=2.67$ A
- For a ripple of 1 A in each inductor: $L=V_sD/(f_s\Delta i)=51$ µH
- Switch voltage: $9+12=21$ V. Peak current: $2.67+2+0.5+0.5=5.67$ A
- With $C_1=10$ µF: $\Delta v_{C1}=I_oD/(C_1f_s)=1.14$ V

Always design at the lowest input voltage, since duty cycle and currents are largest there.

## 25. SEPIC With Mutually Coupled Inductors
Both inductors see the same voltage at every moment: $V_s$ in the on state and $-V_o$ in the off state. So they can be wound on one core with the turns ratio 1:1. The dots mark the ends with the same polarity: the end of $L_1$ at the source and the grounded end of $L_2$.

With ideal coupling each winding shares half of the ripple, and half of the inductance is enough for the same ripple:

$$L_{coupled} = \frac{V_sD}{2f_s\,\Delta i}$$

## 26. SEPIC Converter
- **Click 1:** the output has the same polarity as the input, and it can be higher or lower. The buck-boost and the Ćuk converter invert the voltage, and the four-switch converter needs more switches.
- **Click 2:** when the switch stays off, no dc current flows from input to output. The standby loss is very low and an output short circuit does not load the source.

The input current is continuous because of $L_1$.

## 27. Disadvantages
- The diode current is chopped, so the output needs a capacitor with low series resistance.
- $C_1$ carries the full power and needs a high ripple current rating.
- **Click 2:** two inductors and two capacitors give a transfer function of fourth order with resonances. The controller must be slow or well damped.
- The switch carries $I_{in}+I_o$ and blocks $V_s+V_o$, more than in a buck or a boost converter of the same power. This limits the efficiency.

The last point on the slide, the ability to turn off completely, is an advantage and belongs to the previous list.

## 28. SEPIC Converter
A single core with two windings is cheaper and smaller than two separate inductors, and many 1:1 coupled inductors are sold for this purpose.

The coupling also affects the oscillation between $L_1$, $L_2$ and $C_1$. In practice a little leakage inductance is welcome: without it, the small ripple voltage of $C_1$ would drive a large circulating current between the windings. A resistor in series with a second capacitor, in parallel to $C_1$, damps the resonance.

## 29. Interleaved Converters
Two buck converters share the source, the output capacitor and the load. Each has its own switch, diode and inductor. The switches have the same duty cycle but operate half a period apart.

Each phase carries half of the load current. The conduction loss in resistive parts is $2\,(I/2)^2R = \tfrac12I^2R$, half as much as with one phase. The heat is spread over two places. Processor supplies use this idea with 4 to 16 phases.

## 30. Interleaved Converters
The current of each inductor has the ordinary triangle ripple, shifted by $T_s/2$. When one current rises, the other one falls for most of the time, and the slopes partly cancel in the sum.

Two effects reduce the filter: the ripple of the sum is smaller, and its frequency is $2f_s$. For two phases and $D\le 0.5$ the ripple of the sum is

$$\Delta i_{sum} = \frac{V_dT_s}{L}\,D(1-2D)$$

It vanishes at $D=0.5$. The ripple in each inductor is unchanged, so the inductors do not benefit, only the capacitors do.

## 31. Interleaved Converters, live
The black curve is the sum of the inductor ripples, and the diagram on the right gives its size for every duty cycle.

- With two phases set $D=0.5$: the sum is a straight line. One current rises exactly as fast as the other falls.
- With $N$ phases there are zeros at $D=k/N$. At $D=0.36$, two phases leave 44 % of the single-phase ripple and three phases 11 %.
- The ripple frequency of the sum is $N f_s$, so the capacitor filters it more easily.

Real phases differ a little in inductance and timing, so the cancellation is never perfect. The controller must also make the phases share the current equally.

## 32. Interleaved Converters
The same idea for the boost converter. Now the inductors are at the input, so the ripple of the **input** current cancels. The two diodes deliver current pulses at different times, and the rms current in the output capacitor falls.

This circuit is common in power factor correction and in fuel cell and PV converters, where the source should see a smooth current. For $D=0.5$ the input ripple disappears, and one of the diodes conducts at any time.

## 33. Reading Assignments
Start with the application note on designing a SEPIC converter: it goes step by step through duty cycle, inductors, coupling capacitor and switch ratings, and you can compare it with the example in these notes. The MATLAB page compares all the topologies of this lecture with the same input and output. The last article explains when a flyback converter is the better choice than a SEPIC, for instance when you need isolation or several outputs.
