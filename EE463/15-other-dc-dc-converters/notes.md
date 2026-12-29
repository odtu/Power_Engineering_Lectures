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

**The figure** marks the two stages. $L_1$ and $T$ boost the input voltage to $V_{C1} = V_d/(1-D)$. On the other side the switch connects $C_1$ to $L_2$ during $D$, and the diode carries the current for the rest of the period. So $L_2$ sees the average voltage $D\,V_{C1}$, as in a buck converter.

**Click 1:** $12/0.6 = 20$ V and $0.4 \cdot 20 = 8$ V. Check with the loop equation: $V_{C1} = V_d + V_o = 12+8 = 20$ V.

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

**The figure** compares the port currents for the same task: 12 V to 12 V, 3 A, 100 kHz and 40 µH. All four averages are 3 A. In the buck-boost converter the current jumps between zero and nearly 7 A at both ports. In the Ćuk converter it varies by 1.5 A peak to peak, and it never jumps. The rms current in a filter capacitor at the port falls from 3 A to about 0.43 A.

## 14. Ćuk converter
- **Click 1:** $C_1$ must carry all the transferred energy, so it is large. Its ripple is $\Delta v_{C1} = I_{L1}(1-D)T_s/C_1$.
- **Click 2:** it carries $I_{L1}$ in one state and $-I_{L2}$ in the other. The rms value is $I_o\sqrt{D/(1-D)}$, of the order of the load current. Film or ceramic capacitors are suitable, while an electrolytic capacitor would overheat.
- **Click 3:** there are two inductors and two capacitors. The transfer function has order four, and resonances between $L_1$, $L_2$ and $C_1$ make the control difficult.

**The figure** shows an example: 24 V to 12 V, 3 A, 100 kHz and $C_1 = 10$ µF, with the ripple of the inductor currents neglected. The two areas are equal, since the charge that leaves during the on time must return during the off time. The next slide derives the ripple and the rms current.

## 15. Ćuk converter: Sizing C1
**First line:** in the on state $C_1$ carries the current of $L_2$, in the off state the current of $L_1$. The average must be zero. The ratio of the two currents, $I_{L2}/I_{L1} = (1-D)/D$, is the inverse of the voltage ratio, as the power balance demands.

**Click 1:** the capacitor loses the charge $I_o D T_s$ in every period. A ripple of 5 to 10 % of $V_{C1}$ is a usual choice.

**Clicks 2 and 3:** insert $I_{L1} = I_o D/(1-D)$:

$$I_{C1}^2 = I_o^2\left(D + \frac{D^2}{1-D}\right) = I_o^2\,\frac{D}{1-D}$$

**Click 4:** $D = 12/36 = 1/3$. The ripple is $3 \cdot \tfrac13 \cdot 10\,\mu\text{s}/10\,\mu\text{F} = 1$ V, and the rms current is $3\sqrt{0.5} = 2.1$ A.

The curve shows the cost of a high step-up ratio. At $V_o = V_d$ the capacitor carries the full load current, at $V_o = 3V_d$ 1.7 times as much. This current heats the series resistance of the capacitor, and it, not the ripple voltage, often decides the size. Continuous conduction is assumed and the inductor ripple is neglected.

## 16. Practical Product: LM2611
Find the parts of the circuit in the application diagram: $L_1$ (15 µH), the coupling capacitor $C_{CUK}$ (1 µF), the diode to ground, $L_2$ (47 µH) and the output capacitor (22 µF). The switch is inside the chip between SW and GND.

The converter makes $-5$ V at 300 mA from $+5$ V. The magnitudes are equal, so the duty cycle is about 0.5. The two feedback resistors divide the output voltage for the NFB pin, which is made for a negative voltage. The parts are this small because the chip switches at more than 1 MHz.

## 17. Practical Product: LM2611
The evaluation board shows the real size. The two inductors, the coupling capacitor and the chip sit close together, so the loop of switch, $C_1$ and diode has a small area. This loop carries the chopped current, and its stray inductance would cause voltage spikes.

For low power the drawback of a "bulky" capacitor disappears: at above 1 MHz a ceramic chip capacitor of 1 µF is enough.

## 18. Example
**Duty cycle:** $D/(1-D)=5/10$, so $D=1/3$. The currents are $I_{L2}=I_o=5/5=1$ A and $I_{L1}=5/10=0.5$ A. With $T_s=20$ µs, $V_{C1}=10+5=15$ V.

**Capacitor voltage:**

$$\Delta V_{C1} = \frac{I_{L1}(1-D)T_s}{C_1} = \frac{0.5\cdot\tfrac23\cdot20\,\mu\text{s}}{5\,\mu\text{F}} = 1.33\ \text{V}$$

This is 8.9 % of 15 V.

**Inductor currents:**

$$\Delta i_{L1}=\Delta i_{L2} = \frac{V_dDT_s}{L} = \frac{10\cdot\tfrac13\cdot20\,\mu\text{s}}{1\,\text{mH}} = 0.067\ \text{A}$$

This is 13.3 % of $I_{L1}$ and 6.7 % of $I_{L2}$. All values are peak to peak. The assumption of constant values is acceptable for a first design.

## 19. SEPIC Converter
**Click 1:** the name stands for single-ended primary-inductor converter.

**Click 2:** compare it with the Ćuk converter. The left part is the same: $L_1$, switch and coupling capacitor. On the right, $L_2$ and the diode have changed places.

**Click 3:** the left part resembles a boost converter, the right part ($L_2$, diode, $C_2$) a buck-boost converter. The result can step up and down like the buck-boost, but the output is **positive**.

## 20. SEPIC Converter
A lithium cell has 4.2 V when full and about 3 V when empty. A 3.3 V supply lies between the two, so the converter must first step down and later step up. The SEPIC does it with one switch connected to ground, which is easy to drive.

**Click 1:** with the switch off, $C_1$ blocks the dc path from input to output, and the output voltage falls to zero. In a boost converter the input remains connected to the output through inductor and diode.

## 21. Operating Modes
Get the average values first. In the loop $V_s$, $L_1$, $C_1$, $L_2$ the average inductor voltages are zero, so $V_{C1}=V_s$. The coupling capacitor holds the input voltage, whatever the duty cycle.

The average current in $C_1$ is zero. Therefore the average of $i_{L1}$ is the input current and the average of $i_{L2}$ equals the load current. Mind the reference directions: $i_{L2}$ points upwards, and the plus sign of $v_{L2}$ is at the bottom.

## 22. Operating Modes: ON State
The closed switch puts $L_1$ across the source: $v_{L1}=V_s$. On the other side it puts $C_1$ across $L_2$. With $V_{C1}=V_s$ this gives $v_{L2}=V_s$ too, so both currents rise.

The switch carries $i_{L1}+i_{L2}$. The capacitor $C_1$ delivers $i_{L2}$ and discharges, so $i_{C1}=-i_{L2}$ with the arrow in the figure. The diode blocks the voltage $V_s+V_o$, and $C_2$ alone supplies the load.

## 23. Operating Modes: OFF State
Both inductor currents flow through the diode to the output. $i_{L1}$ passes through $C_1$ and charges it.

Kirchhoff's voltage law in the outer loop gives the equation on the slide. **Click 1:** with $v_{C1}=V_s$ the source cancels, and $v_{L1}=-V_o$. The volt-second balance is then

$$V_s\,D = V_o\,(1-D) \;\Rightarrow\; V_o = \frac{D}{1-D}V_s$$

$L_2$ lies directly across the output, so $v_{L2}=-V_o$ as well. The open switch blocks $V_s+V_o$.

## 24. SEPIC Converter: Conversion Ratio
The two states of the previous slides give the conversion ratio.

**First line:** go around the loop $V_s$, $L_1$, $C_1$, $L_2$. The inductors have no average voltage, so the capacitor holds the input voltage.

**Click 1:** $L_1$ sees $V_s$ in the on state and $-V_o$ in the off state. The volt-second balance gives the ratio of the buck-boost converter, but with a positive output. $L_2$ has the same voltages and gives the same result.

**Click 2:** in the off state the diode is in series with the output, so both inductors see $-(V_o+V_F)$.

**Click 3:** this is the battery supply mentioned before. The converter passes from step-down to step-up without any change of mode: only $D$ moves, and by less than 0.1. In the ideal case $D=0.5$ belongs to equal voltages. With the diode it is 0.53. With 3.3 V output the diode costs about 11 % of the efficiency, so real designs often use a MOSFET instead.

## 25. Operating Modes: Currents
All curves share the same time axis.

- $V_{Q1}$ alternates between 0 and $V_{IN}+V_{OUT}$: the rating of the switch.
- $I_{Q1}$ and $I_{D1}$ are the two parts of the sum $I_{L1}+I_{L2}$. Their level is $I_{IN}+I_{OUT}$ plus ripple.
- $I_{Cs}$, the current of the coupling capacitor, jumps between $-I_{OUT}$ and $I_{IN}$. Both areas are equal.
- $I_{L1}$ is the input current, smooth. $I_{L2}$ has the load current as its average.

The output capacitor is fed by $I_{D1}$, which is chopped. This is the difference to the Ćuk converter.

## 26. Example (Handout)
The exercise itself is on the handout. As preparation, here is a typical calculation with numbers of our own: $V_s=9$ V at the lowest input, $V_o=12$ V, $I_o=2$ A, $f_s=100$ kHz.

- Duty cycle: $D=V_o/(V_s+V_o)=12/21=0.571$
- Input current: $I_{in}=24/9=2.67$ A
- For a ripple of 1 A in each inductor: $L=V_sD/(f_s\Delta i)=51$ µH
- Switch voltage: $9+12=21$ V. Peak current: $2.67+2+0.5+0.5=5.67$ A
- With $C_1=10$ µF: $\Delta v_{C1}=I_oD/(C_1f_s)=1.14$ V

Always design at the lowest input voltage, since duty cycle and currents are largest there.

## 27. SEPIC With Mutually Coupled Inductors
Both inductors see the same voltage at every moment: $V_s$ in the on state and $-V_o$ in the off state. So they can be wound on one core with the turns ratio 1:1. The dots mark the ends with the same polarity: the end of $L_1$ at the source and the grounded end of $L_2$.

With ideal coupling each winding shares half of the ripple, and half of the inductance is enough for the same ripple:

$$L_{coupled} = \frac{V_sD}{2f_s\,\Delta i}$$

## 28. SEPIC Converter
- **Click 1:** the output has the same polarity as the input, and it can be higher or lower. The buck-boost and the Ćuk converter invert the voltage, and the four-switch converter needs more switches.
- **Click 2:** when the switch stays off, no dc current flows from input to output. The standby loss is very low and an output short circuit does not load the source.

The input current is continuous because of $L_1$.

**The figure** compares the state with the switch permanently off. In the boost converter a dc path remains from the source through inductor and diode to the load. The output stays at the input voltage, and a short circuit at the output cannot be interrupted. In the SEPIC converter the path contains $C_1$. It charges to $V_s$ once, and then no current flows.

## 29. Disadvantages
- The diode current is chopped, so the output needs a capacitor with low series resistance.
- $C_1$ carries the full power and needs a high ripple current rating.
- **Click 2:** two inductors and two capacitors give a transfer function of fourth order with resonances. The controller must be slow or well damped.
- The switch carries $I_{in}+I_o$ and blocks $V_s+V_o$, more than in a buck or a boost converter of the same power. This limits the efficiency.

The last point on the slide, the ability to turn off completely, is an advantage and belongs to the previous list.

**The figure** shows what makes the control difficult. It is the response of the output voltage to a small sine on the duty cycle, computed from the averaged equations for the example that follows the operating modes: 9 V to 12 V, 2 A, 51 µH, $C_1 = 10$ µF, with 100 µF at the output and 50 mΩ in each inductor.

The first resonance near 1.3 kHz is similar to that of the buck-boost converter. The SEPIC has a second one near

$$f = \frac{1}{2\pi\sqrt{(L_1+L_2)\,C_1}} = 5\ \text{kHz}$$

where $C_1$ resonates with both inductors. The gain hardly changes there, but the phase falls by another 360°. No simple controller can work beyond this frequency. Either stay well below it, or damp the resonance with a resistor and a second capacitor in parallel to $C_1$.

## 30. SEPIC Converter
A single core with two windings is cheaper and smaller than two separate inductors, and many 1:1 coupled inductors are sold for this purpose.

The coupling also affects the oscillation between $L_1$, $L_2$ and $C_1$. In practice a little leakage inductance is welcome: without it, the small ripple voltage of $C_1$ would drive a large circulating current between the windings. A resistor in series with a second capacitor, in parallel to $C_1$, damps the resonance.

**Click 2:** both windings have the same number of turns and always the same voltage, so their currents change at the same rate. The flux of the second winding adds to that of the first. Each winding then behaves like an inductor of $L+M$, almost twice its own inductance. The lower figure shows the input current of the example 9 V to 12 V, 2 A, 100 kHz with 51 µH: the ripple falls from 1 A to 0.5 A.

The core must carry the flux of both dc currents, $I_{in}+I_o$. The energy to store is the same as for two inductors, so the core is larger than one of them but smaller and cheaper than two.

## 31. Buck-Boost, Ćuk, SEPIC: Compared
All four converters can step up and down. They work here with the same input of 24 V, the same load of 3 A and the same duty cycle $D=\dfrac{V_o}{V_d+V_o}$. The coloured bands show the current from the source (red) and the current to the output side (orange).

- **Buck-boost:** the switch interrupts the input current, the diode the output current. Both are chopped, and both sides need a large filter capacitor.
- **Ćuk:** there is an inductor at the input and at the output, so both currents are smooth. The price is a second inductor and the capacitor $C_1$, which carries the full power at $V_d+V_o$.
- **SEPIC:** smooth input, chopped output, and the output is positive. Its capacitor sees only $V_d$.
- **Four-switch:** one inductor and a positive output. Each switch blocks only $V_d$ or $V_o$, not the sum. This is why it is preferred at higher power, although it needs four gate drivers.

Move the output voltage to 48 V: the duty cycle and the current peaks grow, but smooth stays smooth and chopped stays chopped.

The four-switch converter is shown with all four switches in operation. In buck mode its output current is smooth, and in boost mode its input current.

## 32. Interleaved Converters
Two buck converters share the source, the output capacitor and the load. Each has its own switch, diode and inductor. The switches have the same duty cycle but operate half a period apart.

Each phase carries half of the load current. The conduction loss in resistive parts is $2\,(I/2)^2R = \tfrac12I^2R$, half as much as with one phase. The heat is spread over two places. Processor supplies use this idea with 4 to 16 phases.

## 33. Interleaved Converters
The current of each inductor has the ordinary triangle ripple, shifted by $T_s/2$. When one current rises, the other one falls for most of the time, and the slopes partly cancel in the sum.

Two effects reduce the filter: the ripple of the sum is smaller, and its frequency is $2f_s$. For two phases and $D\le 0.5$ the ripple of the sum is

$$\Delta i_{sum} = \frac{V_dT_s}{L}\,D(1-2D)$$

It vanishes at $D=0.5$. The ripple in each inductor is unchanged, so the inductors do not benefit, only the capacitors do.

## 34. Interleaved Converters: Ripple
The previous slide shows the smaller ripple of the sum. This one calculates it.

**Click 1:** while $S_1$ is on, its current rises with $(V_d-V_o)/L$. The other phase is freewheeling, and its current falls with $V_o/L$. Add the slopes and insert $V_o=DV_d$.

**Click 2:** multiply by the on time. Then both phases freewheel, and the sum falls back with the slope $2V_o/L$ until $S_2$ turns on.

**Click 3:** the ratio of the two ripples is $(1-2D)/(1-D)$, here $0.4/0.7 = 0.57$. In addition the ripple of the sum has twice the frequency. The output voltage ripple is proportional to $\Delta i/(f C)$, so it falls to $0.57/2 = 29$ % with the same capacitor.

For $D>0.5$ the two on times overlap. Replace $D$ by $1-D$ in the result. The formula assumes equal inductors and exactly half a period between the phases.

## 35. Interleaved Converters, live
The black curve is the sum of the inductor ripples, and the diagram on the right gives its size for every duty cycle.

- With two phases set $D=0.5$: the sum is a straight line. One current rises exactly as fast as the other falls.
- With $N$ phases there are zeros at $D=k/N$. At $D=0.36$, two phases leave 44 % of the single-phase ripple and three phases 11 %.
- The ripple frequency of the sum is $N f_s$, so the capacitor filters it more easily.

Real phases differ a little in inductance and timing, so the cancellation is never perfect. The controller must also make the phases share the current equally.

## 36. Interleaved Converters: Current Sharing
In the ideal drawing each phase carries half of the current. In practice nothing guarantees it.

**First line:** in steady state the inductor has no average voltage. Each phase is then a voltage source $D_kV_d$ behind the resistance $r$ of switch and inductor. Both feed the same output.

**Click 1:** the output voltage cancels. The difference of the currents depends on the difference of the duty cycles, and the inductance plays no role.

**Click 3:** $0.005 \cdot 12 = 60$ mV, divided by 10 mΩ, gives 6 A. With a total of 40 A one phase carries 23 A and the other 17 A. At 500 kHz a duty cycle error of 0.5 % is a timing error of only 10 ns, about the tolerance of a gate driver.

**Click 4:** therefore multiphase controllers measure every phase current and correct the duty cycles. A better efficiency, meaning a smaller $r$, makes the sharing worse. Unequal resistances with equal duty cycles also cause a difference, but a smaller one. The analysis assumes continuous conduction.

## 37. Interleaved Converters
The same idea for the boost converter. Now the inductors are at the input, so the ripple of the **input** current cancels. The two diodes deliver current pulses at different times, and the rms current in the output capacitor falls.

This circuit is common in power factor correction and in fuel cell and PV converters, where the source should see a smooth current. For $D=0.5$ the input ripple disappears, and one of the diodes conducts at any time.

## 38. Reading Assignments
Start with the application note on designing a SEPIC converter: it goes step by step through duty cycle, inductors, coupling capacitor and switch ratings, and you can compare it with the example in these notes. The MATLAB page compares all the topologies of this lecture with the same input and output. The last article explains when a flyback converter is the better choice than a SEPIC, for instance when you need isolation or several outputs.
