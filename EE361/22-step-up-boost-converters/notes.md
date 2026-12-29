## 2. Step-Up (Boost) Converter
The converter has the same parts as the buck converter: one switch, one diode, one inductor and one capacitor. Now the inductor sits at the input, the switch connects its right end to the lower rail, and the diode leads to the output.

If the switch never closes, the source charges the capacitor through $L$ and the diode, and $V_o=V_d$. The switch can only add energy, so the output of an ideal boost converter is never lower than the input.

The diode has a second task: it stops the output capacitor from discharging through the switch.

## 3. Step-Up (Boost) Converter
The closed switch connects the inductor directly across the source:
$$v_L=V_d>0 \quad\Rightarrow\quad \frac{di_L}{dt}=\frac{V_d}{L}$$

The current rises in the red loop and stores energy in the inductor. The node between $L$ and the switch is at zero volts, so the diode sees $-V_o$ and blocks.

The load is cut off from the source in this interval. The capacitor alone supplies it (orange loop). Its voltage falls a little, and the capacitor must be large enough to keep this ripple small.

If the switch stayed closed, the current would rise until something burns. The switch must open again.

## 4. Step-Up (Boost) Converter
The switch opens, but the inductor current cannot stop. It finds the only path that is left: through the diode into the capacitor and the load.

Source and inductor are now in series, and
$$v_L=V_d-V_o$$

In steady state the current must fall in this interval, because it rose in the other one. So $v_L$ is negative and $V_o>V_d$. The inductor produces the additional voltage that the source does not have.

The energy that the inductor has stored during $t_{on}$ goes to the output, together with energy that comes directly from the source.

## 5. Mechanical Analogy: Ram Pump
A ram pump lifts water without a motor. Water runs down a pipe and gains speed, then it escapes through the open waste valve. The flow slams this valve shut. The moving water column cannot stop at once, its pressure rises, opens the check valve, and pushes some water into the air chamber and up to the house. Then the cycle repeats.

| Pump | Converter |
|---|---|
| height of the supply | $V_d$ |
| moving water in the pipe | $i_L$ in the inductor |
| waste valve | switch |
| check valve | diode |
| air chamber | capacitor |
| height of the house | $V_o$ |

The mass of the water plays the role of the inductance: both resist a sudden change of the flow.

## 6. Ram pump and boost converter, live
The pump on the left and the converter on the right run through the same cycle.

- **Valve open, switch on**: the water gains speed, $i_L$ rises. The check valve and the diode are closed. The air chamber and the capacitor feed the output.
- **Valve shut, switch off**: the moving water is forced upwards, $i_L$ falls while it flows through the diode.

Increase $D$: the water has more time to gain speed, and it reaches a greater height. The dashed line marks the supply level; the output lies above it for every $D$ greater than zero.

One difference remains. The pump spills the water of the first interval. In the converter this current returns to the source, so an ideal converter loses nothing.

## 7. Step-Up (Boost) Converter
Try both questions on paper before you look at the next slides.

- Draw $v_L$ first: it has only two values, one for each state of the switch.
- Then draw $i_L$: a straight line up while $v_L>0$, a straight line down while $v_L<0$.
- Use the condition that the average of $v_L$ is zero.

The method is the same as for the buck converter. Only the two values of $v_L$ are different. The simulation on the Plexim page lets you check the curves.

## 8. Step-Up (Boost) Converter
The inductor voltage is $V_d$ during $t_{on}$ and $V_d-V_o$, a negative value, during $t_{off}$. The current rises and falls between two limits, and the areas A and B are equal.

The circuits below show why. On the left the switch short-circuits the right end of the inductor, and the output lives on its capacitor. On the right the inductor is connected to the output.

Compare it with the buck converter: here the dashed average $I_L$ is the **input** current $I_d$, not the output current. The input current of a boost converter is smooth, and the diode current that feeds the output comes in pulses.

## 9. Output Voltage
**Click 1 and 2.** The volt-second balance with the two values of $v_L$:
$$V_dDT_s+(V_d-V_o)(1-D)T_s=0$$

The terms with $V_dD$ cancel, and $V_d=V_o(1-D)$ remains.

**Click 3.** So $V_o=\dfrac{V_d}{1-D}$. For $D=0$ the output equals the input, for $D=0.5$ it is twice the input, for $D=0.75$ four times.

**Click 4 and 5.** Power balance gives $I_o=(1-D)I_d$. The converter raises the voltage and lowers the current. It does not create power: a load current of 1 A at twice the voltage costs 2 A at the input.

## 10. Try It: Boost Converter Basics
Press the buttons to hold the switch in one state and follow the current. While the switch is on, the load receives nothing from the source, yet its voltage stays almost constant because of the capacitor.

Move $D$ from small to large values and compare two steps of the same size, one near 0.3 and one near 0.7. The output rises much faster near 1, because $1/(1-D)$ is not linear. Watch the input current at the same time. The load current of the page is constant, 5 A, so $I_d=I_o/(1-D)$ grows in the same proportion as the output voltage: 10 A at $D=0.5$, 20 A at $D=0.75$.

## 11. Example: Toyota Prius
A hybrid car needs a small battery and a powerful motor. The battery has about 200 V, the motor drive works with up to 650 V, and a boost converter connects them.

$$\frac{V_o}{V_d}=\frac{1}{1-D} \;\Rightarrow\; 1-D=\frac{200}{650}=0.31 \;\Rightarrow\; D=0.69$$

**Click 3.** Why the effort? For 50 kW the motor side carries $50\,000/650=77$ A of DC current instead of 250 A at 200 V. Losses grow with $I^2$, so the same wires lose about ten times less. The higher voltage also lets the motor reach a higher speed. The battery side still carries the large current, but over a short distance.

## 12. Ideal vs. Reality
**Click 1.** The ideal formula has no limit: for $D\to1$ the output goes to infinity.

**Click 2.** The real curve reaches a maximum and falls to zero at $D=1$. The reason is easy to see at the end point: the switch is always on, the inductor is connected to the source for ever, and nothing reaches the output.

With the winding resistance $r_L$ and the load $R$ the ratio becomes
$$\frac{V_o}{V_d}=\frac{1-D}{(1-D)^2+r_L/R}$$

Near $D=1$ the input current is very high and the loss $r_LI_L^2$ takes all the power. The maximum lies at $1-D=\sqrt{r_L/R}$. The drawn curve uses $r_L/R=0.012$, which gives a maximum of 4.6 at $D=0.89$. In practice a simple boost converter is used up to a ratio of about 4 or 5.

## 13. USB Killer
A USB killer looks like a memory stick, but it contains a small DC/DC converter and a row of capacitors, the brown blocks on the board. It charges them from the 5 V supply of the port and then discharges them into the data lines.

The inductor marked "100" and the small chips beside it form the converter. The links show tests and the protection that a port needs. It destroys equipment, so treat it as a lesson about protection circuits, not as a tool.

## 14. USB Killer
**Click 1.** The ideal boost formula gives $D=1-\dfrac{5}{200}=0.975$. The voltage ratio is 40.

**Click 2.** The last slide with the real curve tells you that this does not work: with ordinary parasitic resistances the ratio never reaches 40. The switch would be off for only 2.5 % of the period, the peak current would be high, and the switch would have to carry this current *and* block 200 V.

Circuits with a transformer or coupled inductor solve the problem: the turns ratio provides most of the step, and the duty cycle stays in a comfortable range. EE463 treats them (flyback converter).

## 15. Summary
Both converters follow from one method: write $v_L$ for each state of the switch, set its average to zero, and use the power balance for the currents.

- The **buck** has the inductor at the output: smooth output current, pulsed input current.
- The **boost** has the inductor at the input: smooth input current, pulsed current into the output capacitor.

A quick check for an exam: for $D\to0$ the buck gives 0 and the boost gives $V_d$. For $D\to1$ the buck gives $V_d$, and the ideal boost has no limit. Both formulas assume continuous inductor current.

## 16. Next: EE463 & EE462
EE463 (power electronics) treats these circuits in depth: real rectifiers with commutation and harmonics, isolated power supplies, inverters, thermal design. EE462 uses the converters to control electric motors. The method of this lecture, volt-second balance and power balance, remains the first step in both courses.
