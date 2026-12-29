## 2. DC/DC Converters
A transformer cannot change a DC voltage, because its flux must change with time. DC/DC converters do this job with switches, inductors and capacitors.

- **Buck**: the output is lower than the input, for example 12 V to 1 V for a processor.
- **Boost**: the output is higher, for example from a battery to a motor drive.
- **Buck-boost**: the output can be lower or higher. This helps when a battery starts above the desired voltage and ends below it.

The figure shows a phone. One lithium cell gives 4.2 V when it is full and about 2.8 V when it is empty. The processor needs 1 V, always below the battery: buck. A 5 V output is always above it: boost. The 3.3 V supply is the difficult one, because the battery starts above and ends below it: buck-boost.

## 3. Let's start with a simple Step down Converter
The task: a source of 100 V must supply a 5 Ω load with 50 V. The load current is $I=50/5=10$ A and the load power is $50\times10=500$ W.

The converter must therefore drop 50 V while 10 A flow, whatever is inside the box. Try to find a circuit before you see the next slides, and always ask the second question: where does the remaining power go?

## 4. Resistive Voltage Divider
The simplest idea is a series resistor. It must drop 50 V at 10 A, so $R_s=5$ Ω, and it works: the load gets 50 V.

The price is high. The resistor turns $50\times10=500$ W into heat, as much as the load receives. The source supplies $100\times10=1000$ W and the efficiency is 50 %.

There is a second problem. If the load current changes, the voltage drop changes too, so somebody must adjust the resistor all the time. The arrow through the symbol stands for this adjustment.

## 5. Series Regulator (Transistor in linear mode)
A transistor replaces the adjustable resistor. The circuit compares the output voltage with $V_{ref}$, amplifies the difference and drives the base. If the output is too low, the transistor conducts more. The output voltage stays constant without any manual adjustment.

The loss has not changed. The transistor still carries 10 A with 50 V across it, so it burns about 500 W. Source and load carry the same current, so in general the efficiency of a linear regulator is
$$\eta=\frac{V I}{V_g I}=\frac{V}{V_g}$$

Linear regulators are still used where the voltage difference or the current is small, because their output is very clean and they need no inductor.

## 6. Avoid lossy elements for high efficiency!
Sort the components by their loss.

- A **resistor** always turns power into heat.
- Ideal **capacitors** and **magnetic components** (inductors, transformers) store energy and give it back.
- A **transistor in linear mode** has voltage and current at the same time, so it behaves like a resistor.
- A **transistor in switched mode** is either on, with $v\approx0$, or off, with $i=0$. In both states $p=v\,i\approx0$.

A high-efficiency converter therefore contains only switches, inductors and capacitors. The small pulse diagram shows the gate signal: on for the time $DT_s$, off for the rest of the period $T_s$.

## 7. DC/DC Converter Applications
Almost every electronic device contains several DC/DC converters: computers, phones, lamps, cars, satellites. The board in the picture has the parts that you will meet in this lecture: the black block in the middle is the inductor, the cylinders are the input and output capacitors, and the flat packages are the semiconductor switches and the control circuit. The green and blue terminals carry the input and the output.

## 8. Which components do you see?
Look for these parts:

- **Inductor**: the ring core with thick copper wire in the centre.
- **Capacitors**: the cylinders, at the input and at the output.
- **Heat sinks**: the aluminium fins at both sides. Transistors and diodes are usually mounted against them.
- **Potentiometers**: the small blue blocks with a screw. They set the output voltage or the current limit.

The thick wire shows that the inductor carries the full load current. A large heat sink shows that the efficiency is high, but not 100 %.

## 9. Which components do you see?
The same parts, now smaller:

- the dark square blocks are shielded inductors,
- the silver cylinders are electrolytic capacitors at the input and the output,
- the blue block with the screw is the potentiometer that sets the output voltage,
- the flat black package is the integrated circuit with switch and controller.

A higher switching frequency allows smaller inductors and capacitors, because they must store energy only for a shorter period. This is why modern converters are so small.

## 10. Step-Down (Buck) Converter
Replace the resistor by a switch. When the switch is closed, the load sees the full input: $v_o=V_d$. When it is open, $v_o=0$.

An ideal switch has no loss in either state: closed, it has no voltage; open, it has no current. All the power that leaves the source reaches the load.

The output is not 50 V at any moment. It jumps between 100 V and 0. But its **average** can be 50 V, and the ratio of the two times sets this average.

## 11. Step-Down (Buck) Converter
The switch is closed for $t_{on}$ and open for $t_{off}$. Together they form the switching period $T_s$, which repeats thousands of times per second.

The dashed line is the average $V_o$. The rectangle under the dashed line over one period has the same area as the shaded pulse: $V_o\,T_s=V_d\,t_{on}$.

A lamp or a heater would accept this voltage. A processor would not, so the ripple must go. That is the next step after the duty cycle.

## 12. Duty Cycle
The duty cycle is the part of the period in which the switch is on. It has no unit and lies between 0 and 1.

The average is the area of the pulse divided by the period:
$$V_o=\frac{1}{T_s}\int_0^{T_s}v_o\,dt=\frac{V_d\,t_{on}}{T_s}=D\,V_d$$

For our task: $D=50/100=0.5$. The switch is closed half of the time.

The frequency does not appear in the result. It decides only how small the filter can be. Changing $D$ at a constant frequency is called pulse width modulation (PWM).

The figure has a 100 V input and three duty cycles. The period is the same, only the width of the pulse changes, and the average follows it exactly.

## 13. Let's make the output voltage smoother
The voltage before the filter, $v_{oi}$, contains the wanted DC part and an AC part at the switching frequency and its multiples. A low-pass filter passes the first and stops the second. $L$ and $C$ do this without loss, a resistor would not.

The filter works well when its corner frequency is far below the switching frequency:
$$f_c=\frac{1}{2\pi\sqrt{LC}}\ll f_s$$

Then $v_o$ is practically constant, and we write it as $V_o$. The inductor carries the difference $v_L=v_{oi}-V_o$. The link opens a page in which you can change the duty cycle.

## 14. Why do we need the diode?
The switch can interrupt the source current at once, but the inductor current cannot jump. The energy $\frac12 L i_L^2$ must go somewhere. The diode gives the current a path when the switch is open; it *freewheels*.

**Click 1.** Without the diode the current would have to fall to zero in the short time in which the switch opens. With the numbers of the slide:
$$|v_L|=L\frac{\Delta i}{\Delta t}=250\,\mu\text{H}\cdot\frac{10\,\text{A}}{100\,\text{ns}}=25\,\text{kV}$$

No transistor survives this voltage. The same effect makes the spark when you open the circuit of a coil.

While the switch is on, the diode sees $V_d$ in reverse and blocks. It needs no control signal.

## 15. Operating Modes of Buck Converter
The converter has two states.

- **Switch closed (solid line)**: source, switch, inductor, load and back to the source.
- **Switch open (dashed line)**: inductor, load, diode and back to the inductor. The source is disconnected.

The current in the inductor has the same direction in both states. Only the way back changes: through the source or through the diode. The names here are $V_{IN}$ and $V_{OUT}$; the next slides use $V_d$ and $V_o$.

## 16. Switch ON
The red part of the circuit carries the current. The left end of the inductor is connected to $V_d$ and the right end to $V_o$, so
$$v_L=V_d-V_o>0 \quad\Rightarrow\quad \frac{di_L}{dt}=\frac{V_d-V_o}{L}$$

The current rises linearly, because $V_d$ and $V_o$ are constant. The source supplies the load and also increases the energy in the inductor. The diode sees $-V_d$ and blocks.

## 17. Switch OFF
The switch is open and the diode conducts. It connects the left end of the inductor to the lower rail, so $v_{oi}=0$ and
$$v_L=0-V_o=-V_o<0 \quad\Rightarrow\quad \frac{di_L}{dt}=-\frac{V_o}{L}$$

The current keeps its direction but falls. The inductor now works as a source and gives back the energy it has stored. The input current is zero in this interval, so the source current of a buck converter has steps, while the output current is smooth.

## 18. Operating Modes
Each circuit stands above its own part of the period. The current path is red, parts without current are grey.

**Left, switch on.** The diode blocks. The inductor lies between source and output, so $v_L=V_d-V_o$. This is positive and the current rises.

**Right, switch off.** The inductor current must continue, so it takes the path through the diode. Now $v_L=-V_o$ and the current falls. The slopes follow from $v_L=L\,di_L/dt$.

The **areas A and B are equal**. If A were larger, the current would end each period higher than it started and would grow without limit. The figure is drawn for $D=0.5$; for another $D$ the heights change, but the areas stay equal.

The dashed line is the average inductor current. It equals the load current, $I_L=I_o$, because a capacitor carries no DC current in steady state.

## 19. Voltage and Current Waveforms
The two assumptions make the analysis simple. In **steady state** every period looks like the one before, so $i_L(0)=i_L(T)$. With a **large capacitor** $V_o$ is constant, so all voltages are steps and all currents are straight lines.

Read the figure from top to bottom. It is drawn for $D=0.4$.

- **Switch:** on for $DT_s$, off for the rest of the period.
- **Diode voltage** $v_D$: equal to $V_d$ while the switch is on and zero while the diode conducts. Its average is $V_o=DV_d$, here 40 % of $V_d$.
- **Inductor voltage** $v_L=v_D-V_o$: the same curve, moved down by $V_o$. So its average is zero, and area A equals area B. A is high and short, B is low and long.
- **Inductor current:** it rises during A, falls during B, and moves between $I_{min}$ and $I_{max}$ around $I_o$.

The ripple is $I_{max}-I_{min}=\Delta i_L=\dfrac{(V_d-V_o)\,D\,T_s}{L}$: a larger inductor or a higher frequency makes it smaller.

## 20. Voltage Output Characteristics
This balance is the main tool for all DC/DC converters.

**Click 1.** Write $v_L$ for both intervals.
**Click 2.** The rise and the fall of the current are equal, so the two volt-second areas are equal.
**Click 3.** Solve it: $V_dD-V_oD=V_o-V_oD$, and therefore $V_o=D\,V_d$.

The result agrees with the average of the chopped voltage. This is no surprise: the inductor has no average voltage, so the average of $v_{oi}$ must appear at the output.

The formula holds as long as the inductor current never reaches zero (continuous conduction). At light load the diode stops the current for part of the period, and the output voltage becomes higher than $D\,V_d$.

The figure is drawn for $D=0.4$. Area A is high and short, area B is low and long. The slope of the current is $v_L/L$ in each interval, so equal areas and equal rise and fall are the same statement.

## 21. Step-Down (Buck) Converter
The ideal converter has no loss, so input and output power are equal:
$$V_dI_d=V_oI_o \quad\Rightarrow\quad I_o=\frac{V_d}{V_o}I_d=\frac{I_d}{D}$$

For our example: 100 V and 5 A at the input, 50 V and 10 A at the output, 500 W on both sides. $I_d$ is the average of the pulsed input current: 10 A for half of the time.

The step-down converter lowers the voltage and raises the current, like a transformer with the turns ratio $1:D$. Unlike a transformer it works with DC, its ratio can be changed at any time, and it gives no galvanic isolation.

The figure shows where the current ratio comes from. The inductor carries 10 A all the time. The source delivers it only while the switch is on, half of the period, so its average is 5 A. The diode carries it in the other half. The source therefore sees steps of 10 A, and a capacitor at the input must supply them.

## 22. Current Ripple: How Large Must L Be?
The volt-second balance gives the average values but not the size of the inductor. That follows from the ripple.

**Click 1.** The voltage across the inductor is constant during $t_{on}$, so the current rises along a straight line: slope times time. $\Delta i_L$ is the peak-to-peak value.

**Click 2.** The product $D(1-D)$ is largest at $D=0.5$, where it is 1/4. Our converter works in the worst case.

**Click 3.** $\dfrac{100\cdot0.25}{250\cdot10^{-6}\cdot50\cdot10^3}=2$ A. A ripple of 20 to 40 % of the load current is a usual choice: a smaller one needs a large inductor, a larger one increases the losses. Twice the frequency allows half the inductance. This is why converters became small when the switches became fast.

**Click 4.** The current swings 1 A above and below its average. If the load takes less than 1 A, the current would have to become negative, but the diode blocks. It stays at zero for a part of the period, and the output rises above $D\,V_d$. This is discontinuous conduction; EE463 treats it.

## 23. Voltage Ripple: How Large Must C Be?
Until now $V_o$ was constant because $C$ was *large*. This slide says how large.

**Click 1.** Look at the upper curve. While $i_L$ is above $I_o$, the capacitor is charged. This lasts for half of a period, and the height of the triangle is half of the peak-to-peak ripple.

**Click 2.** The voltage rises by $\Delta Q/C$, from its minimum at 5 µs to its maximum at 15 µs. Note the delay: the voltage is highest when the current crosses zero, not when the current is highest.

**Click 3.** $\dfrac{2}{8\cdot100\cdot10^{-6}\cdot50\cdot10^3}=0.05$ V.

**Click 4.** A real capacitor has a small series resistance $r_C$. The ripple current produces the voltage $2\,\text{A}\cdot30\,\text{m}\Omega=60$ mV across it, more than the capacitor itself. Both parts have their peaks at different times, so the total is 68 mV and not 110 mV. With electrolytic capacitors the resistance usually decides the ripple, and designers choose the capacitor by its resistance and its current rating.

Assumption: the load current is constant, so the whole ripple flows into $C$.

## 24. Real Buck Converter: Where Is the Loss?
The purple elements make the converter real: the on-state resistance of the switch, the forward voltage of the diode, and the resistance of the winding.

The formula comes from the same balance as before. During $DT_s$ the inductor sees $V_d-R_{DS}I_o-r_LI_o-V_o$, during $(1-D)T_s$ it sees $-V_F-r_LI_o-V_o$. Set the average to zero and solve for $V_o$.

**Click 1.** Values: $V_F=0.9$ V, $r_L=30$ mΩ, $R_{DS}=50$ mΩ, 100 ns for the two switching transitions together, 50 kHz.

- Diode: $V_FI_o(1-D)=4.5$ W
- Inductor: $r_LI_o^2=3$ W
- Switch, conducting: $R_{DS}I_o^2D=2.5$ W
- Switching: $\frac12V_dI_o\cdot100\,\text{ns}\cdot f_s=2.5$ W (the orange bar; EE463 derives it)

The bars use $D=0.5$. The controller corrects the small voltage drop by raising $D$ to 0.51.

**Click 2.** At a low output voltage the diode conducts for most of the period, and its 0.5 V is half of the output voltage. With $D=1.5/12.5=0.12$ the diode loses $0.88\cdot0.5=0.44$ W for each ampere, while the load gets 1 W: $\eta=1/1.44=69\,\%$. For this reason the supplies of processors replace the diode by a second MOSFET. This is the synchronous buck converter.

## 25. Try It: Buck Converter Basics
The page uses the example of this lecture: 100 V input, 5 Ω load.

- Press "Switch ON" and "Switch OFF" and follow the current path. The current through $R$ hardly changes.
- Move $D$. The output voltage and the load current follow in proportion; the average of $v_{oi}$ is always $V_o$.
- At $D=0.5$: 50 V and 10 A at the output, 5 A average at the input.

Watch the slopes of $i_L$. With a small $D$ the current rises steeply for a short time and falls slowly for a long time.

## 26. Summary
Four sentences to remember. A resistor or a linear transistor pays for the voltage difference with heat. A switch chops the voltage instead, and the average follows the duty cycle. The inductor and the capacitor make it smooth, and the diode gives the inductor current a path when the switch is open. The converter then behaves like an ideal DC transformer.

**The figure** gives both circuits the same task: 100 V source, 5 Ω load. Move the output voltage.

- **Above:** the resistor takes the rest of the voltage and carries the full current. At 50 V it burns 500 W, as much as the load receives. The efficiency is always $V_o/V_d$, so at 10 V only 10 % arrive.
- **Below:** the switch is never between on and off. When it is on, it has no voltage; when it is off, it has no current. So its loss is zero in the ideal case, at every output voltage. Only the width of the pulses changes. A real converter for 50 V loses about 12 W.

The answer to the last question is yes. If the same parts are arranged in another order, so that the inductor sits at the input, the voltage rises.

