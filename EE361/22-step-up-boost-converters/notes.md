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
Try both questions on paper before you look at the next slides. The figure gives you the two circuits and empty axes. Red is the path of the inductor current. While the switch is on, the capacitor alone feeds the load (orange).

- Draw $v_L$ first: it has only two values, one for each state of the switch. Read them from the two circuits.
- Then draw $i_L$: a straight line up while $v_L>0$, a straight line down while $v_L<0$.
- Use the condition that the average of $v_L$ is zero.

The method is the same as for the buck converter. Only the two values of $v_L$ are different. The simulation on the Plexim page lets you check the curves.

## 8. Step-Up (Boost) Converter
Here is the answer to the last slide. Each circuit stands above its part of the period.

**Left, switch on.** The switch connects the right end of the inductor to the negative line, so $v_L=V_d$ and the current rises. The output lives on its capacitor (orange).

**Right, switch off.** The inductor is connected to the output through the diode, so $v_L=V_d-V_o$. The current must fall here, so this value is negative: $V_o$ is larger than $V_d$. The areas A and B are equal.

Compare it with the buck converter: here the dashed average $I_L$ is the **input** current $I_d$, not the output current. The input current of a boost converter is smooth, and the diode current that feeds the output comes in pulses.

## 9. Output Voltage
**Click 1 and 2.** The volt-second balance with the two values of $v_L$:
$$V_dDT_s+(V_d-V_o)(1-D)T_s=0$$

The terms with $V_dD$ cancel, and $V_d=V_o(1-D)$ remains.

**Click 3.** So $V_o=\dfrac{V_d}{1-D}$. For $D=0$ the output equals the input, for $D=0.5$ it is twice the input, for $D=0.75$ four times.

**Click 4 and 5.** Power balance gives $I_o=(1-D)I_d$. The converter raises the voltage and lowers the current. It does not create power: a load current of 1 A at twice the voltage costs 2 A at the input.

The figure is drawn for $D=0.4$, so $V_o=1.67\,V_d$ and area B has the height $0.67\,V_d$. Compare it with the buck converter: the shapes are the same, only the levels are different.

## 10. Try It: Boost Converter Basics
Press the buttons to hold the switch in one state and follow the current. While the switch is on, the load receives nothing from the source, yet its voltage stays almost constant because of the capacitor.

Move $D$ from small to large values and compare two steps of the same size, one near 0.3 and one near 0.7. The output rises much faster near 1, because $1/(1-D)$ is not linear. Watch the input current at the same time. The load current of the page is constant, 5 A, so $I_d=I_o/(1-D)$ grows in the same proportion as the output voltage: 10 A at $D=0.5$, 20 A at $D=0.75$.

## 11. Step-Up (Boost) Converter: Ripple
Both formulas come from the interval in which the switch is on, because then everything is simple: the inductor sees $V_d$, and the capacitor sees $-I_o$.

**Click 1.** The diode is off during $DT_s$. The capacitor loses the charge $I_oDT_s$, and its voltage falls along a straight line.

**Click 2.** These are the values of the live page, with a capacitor of 100 µF. $D=0.5$ and $T_s=20$ µs give $\Delta i_L=\dfrac{50}{10^{-4}}\cdot10^{-5}=5$ A and $\Delta V_o=\dfrac{5}{10^{-4}}\cdot10^{-5}=0.5$ V. The average input current is $I_d=I_o/(1-D)=10$ A, so $i_L$ moves between 7.5 A and 12.5 A.

**Click 3.** In the buck converter the capacitor receives the small ripple of the inductor. Here it receives the full pulses of the diode current minus $I_o$. For the same power a boost converter therefore needs a larger output capacitor with a low series resistance.

Assumptions: ideal elements, continuous conduction, constant load current.

## 12. Example: Toyota Prius
A hybrid car needs a small battery and a powerful motor. The battery has about 200 V, the motor drive works with up to 650 V, and a boost converter connects them.

$$\frac{V_o}{V_d}=\frac{1}{1-D} \;\Rightarrow\; 1-D=\frac{200}{650}=0.31 \;\Rightarrow\; D=0.69$$

**The figure** shows the real circuit for 25 kW, about the power that this battery can give. The thickness of the lines follows the current, losses are neglected. The battery always gives 125 A.

Move the motor side voltage. At 200 V the motor side also needs 125 A. At 650 V it needs only 38 A. Losses grow with $I^2$, so the same wires lose 9 % of the first value, about ten times less. The higher voltage also lets the motor reach a higher speed. The battery side still carries the large current, but over a short distance.

In the car a second transistor lies parallel to the diode, so that power can also flow back to the battery when the car brakes.

## 13. Ideal vs. Reality
**Click 1.** The ideal formula has no limit: for $D\to1$ the output goes to infinity.

**Click 2.** The real curve reaches a maximum and falls to zero at $D=1$. The reason is easy to see at the end point: the switch is always on, the inductor is connected to the source for ever, and nothing reaches the output.

With the winding resistance $r_L$ and the load $R$ the ratio becomes
$$\frac{V_o}{V_d}=\frac{1-D}{(1-D)^2+r_L/R}$$

Near $D=1$ the input current is very high and the loss $r_LI_L^2$ takes all the power. The maximum lies at $1-D=\sqrt{r_L/R}$. The drawn curve uses $r_L/R=0.012$, which gives a maximum of 4.6 at $D=0.89$. In practice a simple boost converter is used up to a ratio of about 4 or 5.

## 14. Ideal vs. Reality: Winding Resistance
The previous slide shows that the real curve falls. This slide calculates it with only one parasitic element, the winding resistance.

The average of the inductor voltage is zero. The source gives $V_d$, the resistance takes $r_LI_L$, and the node after the inductor has the average voltage $(1-D)V_o$, because it is at $V_o$ only while the switch is off.

**Click 1.** The inductor current grows as $1/(1-D)$. Its loss $r_LI_L^2$ grows with the square. The first factor of the result is the ideal ratio, the second is the efficiency $V_oI_o/(V_dI_d)$.

**Click 2.** Set the derivative to zero: the maximum lies at $1-D=\sqrt{r_L/R}$. There the bracket is $1+1$, so the efficiency is exactly 50 %, for every $r_L$. The highest voltage is therefore never a useful operating point. A good design stays far to the left: at $D=0.5$ and $r_L/R=1\,\%$ the efficiency is still 96 %.

There is a second danger. To the right of the maximum a larger $D$ *lowers* the output. A controller that raises $D$ to get more voltage would then run to $D=1$. Real controllers limit the duty cycle.

The model leaves out the voltage drops of switch and diode and the switching losses, which lower the curve further. $R$ is the load resistance.

## 15. USB Killer
A USB killer looks like a memory stick, but it contains a small DC/DC converter and a row of capacitors, the brown blocks on the board. It charges them from the 5 V supply of the port and then discharges them into the data lines.

The inductor marked "100" and the small chips beside it form the converter. The links show tests and the protection that a port needs. It destroys equipment, so treat it as a lesson about protection circuits, not as a tool.

## 16. USB Killer
**Click 1.** The ideal boost formula gives $D=1-\dfrac{5}{200}=0.975$. The voltage ratio is 40.

**Click 2.** The formula for the winding resistance tells you that this does not work. A maximum of 40 needs $\frac12\sqrt{R/r_L}=40$, so $r_L$ must be below $R/6400$, and even then half of the power is lost. The switch would be off for only 2.5 % of the period, the peak current would be high, and the switch would have to carry this current *and* block 200 V.

Circuits with a transformer or coupled inductor solve the problem: the turns ratio provides most of the step, and the duty cycle stays in a comfortable range. EE463 treats them (flyback converter).

## 17. Summary
Both converters follow from one method: write $v_L$ for each state of the switch, set its average to zero, and use the power balance for the currents.

**The figure** shows them with the same source of 100 V and the same average inductor current of 10 A. The parts are the same: one switch, one diode, one inductor (orange) and one capacitor. Only the order is different.

- The **buck** has the inductor at the output: smooth output current, chopped input current. $V_o=DV_d$ and $I_o=I_d/D$.
- The **boost** has the inductor at the input: smooth input current, chopped current into the output capacitor and the load. $V_o=V_d/(1-D)$ and $I_o=(1-D)I_d$.

Move $D$. In both circuits the side with the inductor keeps 10 A, and the average on the other side changes. Input and output power are always equal, because all parts are ideal.

A quick check for an exam: for $D\to0$ the buck gives 0 and the boost gives $V_d$. For $D\to1$ the buck gives $V_d$, and the ideal boost has no limit. Both formulas assume continuous inductor current.

## 18. Next: EE463 & EE462
EE463 (power electronics) treats these circuits in depth: real rectifiers with commutation and harmonics, isolated power supplies, inverters, thermal design. EE462 uses the converters to control electric motors. The method of this lecture, volt-second balance and power balance, remains the first step in both courses.
