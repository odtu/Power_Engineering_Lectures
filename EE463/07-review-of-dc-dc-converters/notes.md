## 2. DC/DC Converters
A dc/dc converter changes one dc voltage into another by switching, not by dissipating the difference. That is why it can be efficient: an ideal switch has either zero voltage or zero current.

- **Click 2:** step down, the buck converter
- **Click 3:** step up, the boost converter
- **Click 4:** both, the buck-boost converter and its relatives

The figure gives one example for each case. A laptop supply of 19 V feeds a processor with about 1 V. A solar panel of 35 V feeds the 400 V input of a grid inverter. The battery of a phone starts at 4.2 V and ends at 3.0 V, but a circuit needs 3.3 V all the time. At the violet point the converter must change from step down to step up.

In all of them power is conserved apart from losses. When the voltage goes down, the current goes up by the same factor.

## 3. DC/DC Converter Applications
Almost every electronic device contains several of these converters. The board in the picture is a buck converter that makes 5 V from a higher voltage at up to 25 W.

You can identify the parts of the circuit that follows: the grey block is the inductor, the two cans are the input and output capacitors, and the flat black packages are the switching devices. The controller chip measures the output and adjusts the duty cycle.

## 4. DC/DC Converter Applications
The power of a PV array depends on its terminal voltage and has one maximum. That maximum moves with sunlight and temperature. A directly connected load would fix the voltage and miss it.

The converter separates the two sides. The controller measures $i_{pv}$ and $v_{pv}$, computes the power, and changes the duty cycle $D$ until the power no longer increases. This is maximum power point tracking (MPPT). Seen from the array, the converter is an adjustable load resistance. The dc side then feeds a load, a battery or an inverter.

## 5. DC/DC Converter Applications
In this hybrid vehicle the traction battery and the dc link work at a high voltage, while lamps, electronics and auxiliary systems need 12 to 42 V. One dc/dc converter supplies this low-voltage network. A second one handles the battery and must work in both directions: it feeds the motor inverter during driving and charges the battery during regenerative braking.

Follow the coloured arrows in the diagram: green is mechanical power, orange is ac and blue is dc.

## 6. DC/DC Converter Applications
This converter processes 200 kW in a volume of 1.4 litres, as the label in the picture says, which gives about 143 kW per litre.

Two ideas make it possible. SiC switches allow a high switching frequency, so inductors and capacitors become small. And the power is divided over many parallel phases that switch one after the other, so the ripple of the total current is small. This interleaving comes back in the lecture on other dc/dc converters.

## 7. Which components do you see?
**Answer:** the ring in the middle is the inductor, copper wire on a toroidal core. The cylinders are electrolytic capacitors for input and output. The aluminium profiles on both sides are heat sinks, and the power transistor and the diode are screwed to them. The blue parts are the screw terminals and the trimmer potentiometers for the output voltage and the current limit.

The size tells you where the design effort goes: inductor, capacitors and cooling fill nearly the whole volume. The switches themselves are tiny.

## 8. Which components do you see?
**Answer:** two shielded inductors, input and output electrolytic capacitors, a controller chip, a diode and a blue trimmer to set the output voltage.

A buck or a boost converter needs only one inductor. Two inductors of equal size suggest a topology such as the SEPIC, which can both raise and lower the voltage, or a two-stage converter. You cannot be sure from a photo, but counting the magnetic parts is a good first step to identify a topology.

## 9. Step-Down (Buck) Converter
The simplest step-down converter is a switch in series with a resistive load. Closed, the load sees $V_d$. Open, it sees zero. By opening and closing the switch quickly you control the average.

Compare this with a series resistor or a linear regulator, which would also lower the voltage but turn the difference into heat. Here the ideal switch has no loss.

## 10. Step-Down (Buck) Converter
The output is a rectangular wave between $V_d$ and 0. Its average is the area divided by the period:

$$V_o = \frac{1}{T_s}\int_0^{T_s} v_o\,dt = \frac{t_{on}}{T_s}V_d = D\,V_d$$

$D$ is the duty cycle, between 0 and 1. The average is right, but the waveform is not acceptable for most loads: its ripple is as large as $V_d$. A heater would accept it, a processor would not.

## 11. Let's make the output voltage smoother
We want the average and not the switching frequency, so a low-pass filter is the natural choice. An LC filter does it without loss in principle, while an RC filter would dissipate power in the resistor.

The inductor carries the current to the load, and the capacitor takes the ripple part of it. Note the voltage $v_{oi}$ at the filter input: it is still the rectangular wave of the previous slide. The filter only passes its average to $V_o$.

## 12. Let's make the output voltage smoother
The filter passes frequencies below its corner frequency

$$f_c = \frac{1}{2\pi\sqrt{LC}}$$

and attenuates higher ones with 40 dB per decade. Place $f_c$ far below the switching frequency. With $f_s = 100 f_c$ the ripple at $f_s$ is reduced by 80 dB, a factor of 10 000.

Near $f_c$ the filter is resonant. With little damping it amplifies, so a load step makes the output ring at this frequency. The control loop must take care of it, and this is the reason why the filter appears again in the lectures on control.

## 13. Why do we have the diode for?
When the switch opens, the inductor current cannot jump to zero. Without another path the inductor would raise its voltage, $v_L = L\,di/dt$, until the switch breaks down.

**Click 1:** the diode offers this path. As soon as the switch opens, the inductor pulls the left node below zero, the diode turns on, and the current continues through diode, inductor and load. It is called the freewheeling diode. It also clamps $v_{oi}$ to zero during the off time, which is exactly what the averaging formula assumes.

## 14. Operating Modes (in CCM)
Two circuits alternate.

- **On:** the inductor voltage is $V_d - V_o$, positive, and the current rises.
- **Off:** the inductor voltage is $-V_o$, and the current falls.

In steady state the current at the end of a period equals the current at its start. So the average inductor voltage must be zero, and the areas A and B are equal:

$$(V_d-V_o)\,t_{on} = V_o\,t_{off} \;\Rightarrow\; V_o = D V_d$$

Continuous conduction mode (CCM) means that $i_L$ never reaches zero. The average inductor current equals the load current, because the average capacitor current is zero.

## 15. Buck Converter Basics, live
Hold the switch on and off by hand first and watch which path the current takes. Then let it run and move the duty cycle.

Two observations are worth making. The output follows $V_o = D V_d$ exactly, whatever the inductance. And the current through the inductor never jumps, although its path changes twice in every period. The source, however, delivers current only while the switch is on, so $I_d = D I_o$.

## 16. Step-Down (Buck) Converter
**Click 1:** $V_o = D V_d$ holds in continuous conduction with ideal parts.

**Click 2:** with no losses the powers are equal, $V_d I_d = V_o I_o$, so $I_o = I_d/D$. The converter behaves like a transformer for dc with a turns ratio that you can adjust by $D$.

A numerical example: 24 V in, 12 V and 5 A out. Then $D=0.5$ and $I_d = 2.5$ A on average. The switch still carries 5 A while it is on. Do not size it for the average input current only.

**The figure** shows this example. The input current is the inductor current, cut out during the on time. Its height is about $I_o$ and its width is $D T_s$, so its average is $D\,I_o$. The voltage is reduced by the factor $D$ and the current is increased by the same factor.

## 17. Buck Converter: Real Output Voltage
The ideal formula leaves out the voltage drops, drawn in purple. The method stays the same: write the inductor voltage in both states and set the average to zero.

**Click 2:** multiply the first line by $D$, the second by $1-D$ and add. The switch drop counts during the on time, the diode drop during the off time, and the resistance all the time.

**Click 3:** $0.275 \cdot 11.9 - 0.725 \cdot 0.5 - 0.1 = 2.81$ V. To get 3.3 V the duty cycle must be

$$D = \frac{V_o + V_F + r_L I_o}{V_d - V_{on} + V_F} = \frac{3.9}{12.4} = 0.315$$

At low output voltage the diode has the largest part: it conducts for most of the period and 0.5 V is a lot compared with 3.3 V. This leads to the synchronous buck converter later in the lecture. The drops also depend on the load current, and this is one reason for closed-loop control.

Assumptions: continuous conduction, small ripple, constant drops. The resistance of the source and of the wiring adds to $r_L$.

## 18. Transition to DCM
When the load current decreases, the triangle of $i_L$ moves down without changing its shape, since its slopes depend on voltages only. At the boundary it just touches zero at the end of each period.

At this point the average current is half the peak: $I_{LB} = \tfrac12 i_{L,peak}$. For any smaller load the current would have to become negative, but the diode blocks it. The converter then enters discontinuous conduction mode (DCM).

## 19. Transition to DCM
The boundary current follows from the peak:

$$I_{LB} = \tfrac12 i_{L,peak} = \frac{1}{2}\,\frac{(V_d-V_o)\,D T_s}{L}$$

**Click 2:** insert $V_o = D V_d$ to get $I_{LB} = \dfrac{T_s V_d}{2L}\,D(1-D)$. The product $D(1-D)$ is largest at $D=0.5$, where it equals 1/4, so $I_{LB,max} = T_sV_d/(8L)$.

If the smallest load current is above this value, the converter stays in CCM at every duty cycle.

**The figure** shows a converter with 24 V input, $D = 0.5$, 30 µH and 100 kHz. Its boundary current is $\frac{0.5 \cdot 10\,\mu\text{s}}{2 \cdot 30\,\mu\text{H}} \cdot 12 = 1$ A.

- 1.6 A: the triangle lies above zero. The output voltage is 12 V.
- 1 A: the triangle touches zero.
- 0.4 A: the current is zero for 30 % of the period. The output voltage has risen to 17 V, so the current rises more slowly and falls faster than before.

The slides on the discontinuous mode derive this voltage.

## 20. Transition to DCM
The curve is the parabola $I_{LB} = 4\,I_{LB,max}\,D(1-D)$ for constant input voltage. Load currents above the curve give continuous conduction, and currents below it give discontinuous conduction.

At $D$ near 0 or 1 the ripple is small, so even a light load stays continuous. The worst case is in the middle, at $D=0.5$. This applies to supplies with a fixed input and a variable output, such as a dc motor drive.

## 21. Transition to DCM
Set the load current $V_o/R$ equal to the boundary current and solve for $L$:

$$\frac{V_o}{R} = \frac{V_o(1-D)}{2 L f_s} \;\Rightarrow\; L_{min} = \frac{(1-D)R}{2 f_s}$$

Use the largest $R$, meaning the lightest load, and the smallest $D$, meaning the highest input voltage.

**Click 1:** the ripple $\Delta i_L$ follows from $v_L = L\,\Delta i/\Delta t$ in either interval. In practice you choose $L$ for a ripple of about 20 to 40 % of the full load current, which usually gives more than $L_{min}$ at full load.

**Click 2 and the figure:** $L_{min} = \frac{0.5 \cdot 12}{2 \cdot 10^5} = 30$ µH. All three curves have the average of 1 A, which the load fixes. The inductance changes only the ripple: 2 A, 1 A and 0.4 A peak to peak. With 150 µH the ripple is 40 % of the load current, a usual design value.

## 22. Discontinuous Conduction Mode
Now there are three intervals: the switch conducts for $DT_s$, the diode for $\Delta_1T_s$, and nothing conducts for $\Delta_2T_s$. In the third one $i_L=0$ and $v_L=0$, and the capacitor alone supplies the load.

The volt-second balance uses only the first two intervals:

$$(V_d-V_o)D = V_o\Delta_1 \;\Rightarrow\; \frac{V_o}{V_d} = \frac{D}{D+\Delta_1}$$

Since $D+\Delta_1<1$, the output voltage is higher than $DV_d$. The load current is the average of the triangles, $I_o = \tfrac12 i_{L,peak}(D+\Delta_1)$. These two equations together give $V_o$ as a function of $I_o$.

## 23. Discontinuous Conduction Mode: Derivation
In continuous conduction one equation was enough. Here the length $\Delta_1$ of the diode interval is not known, because the current decides when the diode turns off. The load current gives the second equation.

**Click 1:** from the balance $D + \Delta_1 = D\,V_d/V_o$, and $\Delta_1 = D\,(V_d-V_o)/V_o$.

**Click 2:** the average of the inductor current is the area of the triangle divided by $T_s$. The base is $(D+\Delta_1)T_s$, and the peak follows from the falling slope.

**Click 3:** insert $\Delta_1$ in both places:

$$I_o = \frac{T_s}{2L}\,(V_d-V_o)\,D^2\,\frac{V_d}{V_o} = 4\,I_{LB,max}\,D^2\,\frac{V_d-V_o}{V_o}$$

with $I_{LB,max} = T_sV_d/(8L)$. Solve for $V_o/V_d$.

**Click 4:** $0.25/(0.25+0.0625) = 0.8$. Check the limits: for $I_o \to 0$ the output reaches $V_d$, and at the boundary $I_o = 4 I_{LB,max}D(1-D)$ the formula returns $V_o/V_d = D$.

The derivation assumes ideal parts and a constant output voltage within one period.

## 24. Discontinuous Conduction Mode
Each curve belongs to a fixed duty cycle at constant input voltage. To the right of the dashed line the output is flat: $V_o = DV_d$, independent of the load. To the left the voltage rises when the load gets lighter:

$$\frac{V_o}{V_d} = \frac{D^2}{D^2 + \tfrac14\, I_o/I_{LB,max}}$$

At no load $V_o$ reaches $V_d$, because every pulse adds charge to the capacitor and nothing removes it. Check one point: $D=0.5$ and $I_o=I_{LB,max}$ give $0.25/(0.25+0.25)=0.5$, exactly the boundary.

## 25. Discontinuous Conduction Mode
Usually the output voltage is regulated, so the controller must change $D$. In CCM the duty cycle does not depend on the load. In DCM it has to be reduced:

$$D = \frac{V_o}{V_d}\sqrt{\frac{I_o/I_{LB,max}}{1-V_o/V_d}}$$

For constant $V_o$ the boundary current is $I_{LB} = \dfrac{T_sV_o}{2L}(1-D)$. This is a straight line, the dashed one, and its maximum lies at $D=0$, not at $D=0.5$. The value $D=0.5$ belongs to the previous case with constant $V_d$.

## 26. Voltage Ripple
Follow the three waveforms from top to bottom. The inductor voltage shapes the inductor current. The load takes the average $I_o$, and the capacitor takes the difference $i_C = i_L - I_o$.

While $i_L$ is above the average, the capacitor charges and $v_o$ rises. The shaded triangle is the charge $\Delta Q$. Its base is half a period and its height is $\Delta i_L/2$. The voltage reaches its extremes where $i_L$ crosses the average, not where $i_L$ has its peaks.

## 27. Voltage Ripple
**Click 2:** the area of the triangle is

$$\Delta Q = \frac12\cdot\frac{T_s}{2}\cdot\frac{\Delta i_L}{2} = \frac{\Delta i_L\,T_s}{8}$$

and $\Delta V_o = \Delta Q/C$.

**Click 3:** insert $\Delta i_L = V_o(1-D)T_s/L$ to get the relative ripple. It does not depend on the load, as long as the converter is in CCM. Doubling the switching frequency reduces the ripple to a quarter, since $\Delta i_L$ and the charging time both halve.

**Click 4:** the nicer form uses the corner frequency of the filter. It is on the next slide.

**The figure** enlarges the capacitor current of the previous slide. The positive area is a triangle with the base $T_s/2$ and the height $\Delta i_L/2$. The voltage below is its integral, so it is made of parabolas and not of a sine wave. It is highest when the current returns to zero.

## 28. Voltage Ripple
With $f_c = 1/(2\pi\sqrt{LC})$ we have $1/(LC) = 4\pi^2f_c^2$, and the formula becomes

$$\frac{\Delta V_o}{V_o} = \frac{\pi^2}{2}(1-D)\left(\frac{f_c}{f_s}\right)^2$$

Only the ratio of corner frequency to switching frequency matters. Example: $f_c = 1$ kHz, $f_s=100$ kHz and $D=0.5$ give 0.025 %. For 5 V output that is about 1.2 mV peak to peak. In reality the ripple is larger, because of the capacitor's series resistance.

**The figure** shows the formula with logarithmic axes. The slope is −2: ten times the switching frequency gives one hundredth of the ripple. This is the −40 dB per decade of the LC filter. The duty cycle moves the line only a little.

## 29. Buck Converter, live
This page shows all waveforms together. Try the following:

- Choose *Boundary* and then *DCM*. The load resistance grows, the inductor current reaches zero, and an interval with zero current appears. The output voltage rises above $DV_d$.
- Compare the areas A and B of the inductor voltage. They stay equal in every mode.
- Halve the inductance or the frequency and watch the ripple double.

The inductance, the frequency, the output ripple and a slow motion are under "More".

## 30. Effect of Capacitor ESR
A real capacitor has an equivalent series resistance $r_C$. The whole ripple current of the inductor flows through it, so it adds the voltage $\Delta i_L\,r_C$, in phase with the current.

Example: $\Delta i_L = 1$ A and $r_C = 50$ mΩ give 50 mV. With $C=470$ µF at 100 kHz the ideal ripple would be only $1/(8\cdot 10^5\cdot 470\cdot10^{-6})\approx 2.7$ mV. With electrolytic capacitors the ESR determines the ripple, and more capacitance helps only because it usually brings a lower ESR. The same resistance heats the capacitor. Ceramic capacitors in parallel are the usual remedy.

## 31. Effect of Capacitor ESR: Waveforms
Both capacitors carry the same triangular current of 1 A peak to peak at 100 kHz.

**Electrolytic, 470 µF and 50 mΩ:** the capacitance alone gives 2.7 mV, the ESR 50 mV. The output ripple is a triangle in phase with the current. Such a triangular ripple on the oscilloscope is the sign of ESR.

**Ceramic, 47 µF and 3 mΩ:** ten times less capacitance, and yet only half of the ripple. The capacitance gives 27 mV, the ESR 3 mV. The ripple is made of parabolas.

**Click 2:** compare the two formulas and $\Delta i_L$ cancels. The product $r_C C$ is a time constant, typical for each kind of capacitor. For the electrolytic one a larger capacitance helps only because a larger can has less ESR.

The two parts do not reach their peaks at the same time, so do not add the peak-to-peak values: $26.6$ and $3$ mV give 26.7 mV. Two effects are left out. The inductance of the capacitor adds a small step at every switching edge. And the capacitance of a ceramic capacitor falls with dc voltage, often to less than half, so check the value at $V_o$.

## 32. Synchronous Buck Converter
**Answer:** $S_2$ replaces the diode during the off time. The diode loses about $V_F I_o$, and at low output voltage this is a large share. With $V_F=0.5$ V and 20 A it is 10 W. A MOSFET with 5 mΩ loses $20^2\cdot0.005=2$ W while it conducts.

$S_1$ and $S_2$ must never conduct together, since that would short the input. The controller inserts a dead time, and the diode beside $S_2$ carries the current in this short interval. The current can also reverse in $S_2$, so a synchronous buck does not enter DCM unless $S_2$ is turned off at zero current.

## 33. Synchronous Buck Converter: Losses
At low output voltage the duty cycle is small, and the lower switch conducts for most of the period, here for 90 %.

**Diode:** $0.5 \cdot 20 \cdot 0.9 = 9$ W, more than a third of the output power. A lower output voltage makes it worse, since the 0.5 V stay.

**Click 1:** the MOSFET has no threshold voltage: $0.005 \cdot 400 \cdot 0.9 = 1.8$ W.

**Click 2:** both switches must be off for a short time $t_d$ at each transition, or they would short the input. In this time the inductor current flows through the body diode. With 0.8 V and 30 ns the loss is $2 \cdot 0.8 \cdot 20 \cdot 30\,\text{ns} \cdot 200\,\text{kHz} = 0.19$ W. The recovery of the body diode comes on top. A longer dead time is safe but costs efficiency.

The MOSFET loss grows with the square of the current. The two curves would meet at $I = V_F/R_{DS(on)} = 100$ A. The way out is parallel MOSFETs or several phases.

## 34. Design Decisions
**Click 2:** the required product $LC$ falls with $1/f_s^2$ for a given ripple, so a higher switching frequency shrinks the filter quickly.

The switching loss grows in proportion to $f_s$, and it needs a larger heat sink. The total volume therefore has a minimum at some frequency. To the left of it the filter dominates, to the right the cooling. Faster devices such as GaN and SiC move the minimum to higher frequencies.

**The figure** is a model with example numbers: the volume of $L$ and $C$ falls with $1/f_s$, and the heat sink has a constant part for the conduction loss plus a part that grows with $f_s$. The sum has its minimum near 95 kHz. The curve is flat there, so the exact choice is not critical. With faster switches the orange line rises more slowly, and the minimum moves to the right and down.

## 35. Design Decisions
If efficiency is the goal, keep $f_s$ low. Then the filter grows, and with it the copper and core of the inductor.

A synchronous rectifier removes most of the diode loss. The saved loss can be used for a higher frequency at the same efficiency. But it needs a second switch, a second gate driver and dead time control, so the cost rises.

No single converter is best in size, efficiency and cost. Write down the priority before you start calculating.

**The figure** compares both versions for 12 V to 3.3 V and 10 A, with a diode of 0.5 V or a MOSFET of 8 mΩ. The switching loss is computed for 50 ns per period and the gate loss for 20 nC per switch. The synchronous converter has a loss that grows a little faster, because it has a second gate and the dead time. Still, it has 88 % at 950 kHz, where the diode version must stay at 200 kHz. The filter can be about five times smaller. Core losses are not included.

## 36. Step-Up (Boost) Converter
The parts are those of the buck converter in a different order: inductor at the input, switch to ground, diode to the output.

Two facts are visible without calculation. If the switch never closes, the output is charged to $V_d$ through inductor and diode, so the output is never below the input. And if the output is short-circuited, the switch cannot interrupt the current, so a boost converter needs an additional protection.

## 37. Step-Up (Boost) Converter
**(a) Switch on:** the inductor is connected directly to the input, $v_L=V_d$, and its current rises. The diode blocks, because its anode is at ground and its cathode at $V_o$. The capacitor alone supplies the load.

**(b) Switch off:** the current must continue, so the diode conducts. The inductor voltage becomes $V_d-V_o$, which is negative. The current falls, and the energy of the inductor and of the source goes to the output.

The ram pump works in the same way: flowing water is stopped suddenly, and its inertia lifts a part of it above the level of the source.

## 38. Step-Up (Boost) Converter
Try it before you go on. Draw $v_L$ first: $V_d$ during $t_{on}$ and $V_d-V_o$ during $t_{off}$. Then draw $i_L$ as its integral: straight lines, rising and falling, with the same value at the start and the end of the period.

For the relation between the voltages, use the volt-second balance: the average of $v_L$ over one period is zero. The solution follows on the next slides.

## 39. Step-Up (Boost) Converter
Area A is $V_d t_{on}$ and area B is $(V_o-V_d)t_{off}$. In steady state they are equal. The current rises with the slope $V_d/L$ and falls with $(V_o-V_d)/L$.

Note that here $I_L$ is the average **input** current. In the buck converter it was the output current. The output receives current only during $t_{off}$, through the diode.

The two circuits at the bottom show why the capacitor is important in the boost converter: during $t_{on}$ it is the only source for the load.

## 40. Boost Converter Basics, live
Hold the switch in the on position and watch the inductor current rise while the load lives from the capacitor. Then turn it off: the inductor voltage reverses and adds to the source.

Move the duty cycle towards 1. The output voltage rises faster and faster, and so does the input current, because the input power must equal the output power. Hold the switch on for too long in a real circuit and the inductor saturates.

## 41. Step-Up (Boost) Converter
**Click 1:** the volt-second balance of the inductor.

**Click 2:** $V_d(t_{on}+t_{off}) = V_o t_{off}$ gives $V_o/V_d = 1/(1-D)$.

**Click 3:** equal power on both sides gives $I_o/I_d = 1-D$.

Example: 12 V in, 48 V and 1 A out. Then $1-D = 0.25$, $D=0.75$, and $I_d=4$ A. The switch must block the output voltage, 48 V, and carry the input current, 4 A plus half the ripple. The common mistake is to use the input voltage for the switch rating.

**The figure** shows this example. The output receives the inductor current only while the diode conducts, for a quarter of the period. So the average output current is a quarter of the inductor current. The peaks of the diode current are more than four times the load current, and the output capacitor must smooth them.

## 42. Transition to DCM
The picture resembles the one for the buck converter, but the inductor voltage is $V_d$ during the on time. The peak current is $V_dDT_s/L$, and the average at the boundary is half of it:

$$I_{LB} = \frac{V_d D T_s}{2L} = \frac{T_sV_o}{2L}D(1-D)$$

The load current at the boundary is smaller than this, since $I_o = (1-D)I_L$:

$$I_{oB} = \frac{T_sV_o}{2L}D(1-D)^2$$

## 43. Transition to DCM
Both curves are for constant output voltage, the normal case for a boost converter.

- $I_{LB}\propto D(1-D)$ has its maximum at $D=0.5$, with $T_sV_o/(8L)$.
- $I_{oB}\propto D(1-D)^2$ has its maximum where the derivative is zero, $(1-D)(1-3D)=0$, so at $D=1/3$. There $D(1-D)^2 = 4/27$ and $I_{oB,max} = \tfrac{2}{27}\,T_sV_o/L = 0.074\,T_sV_o/L$.

A load current above $0.074\,T_sV_o/L$ keeps the converter in CCM for every duty cycle.

## 44. DCM
At light load the inductor current reaches zero before the period ends. The balance becomes

$$V_d D = (V_o-V_d)\Delta_1 \;\Rightarrow\; \frac{V_o}{V_d} = \frac{D+\Delta_1}{\Delta_1}$$

In every on-interval the inductor stores $\tfrac12 L i_{peak}^2$ and delivers it to the output. If $D$ stays constant and the load disappears, this energy has nowhere to go. The output voltage rises until something breaks down. A boost converter must never run without load and without control.

## 45. DCM
For constant output voltage the duty cycle has to fall in the discontinuous region:

$$D = \sqrt{\frac{4}{27}\,\frac{V_o}{V_d}\left(\frac{V_o}{V_d}-1\right)\frac{I_o}{I_{oB,max}}}$$

To the right of the dashed line $D$ is constant, $D=1-V_d/V_o$. For $V_d/V_o=0.5$ that is 0.5, for 0.25 it is 0.75, as you can read from the flat parts.

The converter behaves differently in the two regions, and so does its small-signal model. A controller tuned for CCM must be checked in DCM as well.

## 46. Ideal vs. Reality
**Answer:** the ideal formula goes to infinity, but the real output voltage goes to zero. At $D=1$ the switch is always closed, and no energy reaches the output.

With only the inductor resistance $r_L$ the result is

$$\frac{V_o}{V_d} = \frac{1}{1-D}\cdot\frac{1}{1+\dfrac{r_L}{R(1-D)^2}}$$

The gain has a maximum at $1-D=\sqrt{r_L/R}$, where the efficiency is only 50 %. In practice a single boost stage is used up to a ratio of about 4 to 5. The falling part of the curve is dangerous for control, since more duty cycle gives less voltage there.

## 47. Ideal vs. Reality: Derivation
The step from the ideal to the real converter needs only one new element, the resistance of the inductor.

**First line:** during both intervals the resistance takes $r_L I_L$. The rest is the ideal volt-second balance.

**Click 1:** the output gets the inductor current only during $1-D$. Near $D=1$ the inductor current is therefore very large.

**Click 2:** insert and solve. The first factor is the ideal gain. The second factor is the efficiency, since the output current is $(1-D)I_L$ in both cases.

**Click 3:** set the derivative to zero. At the maximum both terms of the denominator are equal, and half of the input power heats the inductor.

**Click 4:** $r_L/R = 0.01$ gives $D=0.9$ and a gain of 5. The blue curve reaches an efficiency of 90 % only up to $D = 0.7$, where the gain is 3. This is the practical range.

The resistances of switch and diode act in the same way. Beyond the maximum a controller that raises $D$ to raise the voltage gets the opposite. Limit the duty cycle in the controller.

## 48. Output Ripple
The upper curve is the diode current. While the switch is on, it is zero, and the capacitor delivers the full load current. The charge removed is $\Delta Q = I_oDT_s$, so

$$\Delta V_o = \frac{I_o D T_s}{C}, \qquad \frac{\Delta V_o}{V_o} = \frac{D T_s}{RC}$$

While the diode conducts, the same charge flows back. Unlike in the buck converter, the inductor does not smooth the output current, and the ripple is proportional to the load. A boost converter needs a larger output capacitor with a high ripple current rating.

## 49. Boost Converter, live
Watch the capacitor current: it is negative and constant during the on time, and positive during the diode interval. Both charges are equal.

- Increase $D$ and observe that the diode conducts for a shorter time with a higher current.
- Reduce the load until the inductor current reaches zero. The switch voltage then no longer stays at $V_o$ for the whole off time.
- Compare the average of the switch voltage with $V_d$. They are always equal, because the average inductor voltage is zero.

## 50. Boost Converter: First Down, Then Up
This behaviour is the main difficulty in the control of a boost converter.

**Click 1:** with a larger duty cycle the diode conducts for a shorter time. The inductor current cannot jump, so the output receives less current immediately, and the capacitor voltage falls.

**Click 2:** at the same time the average inductor voltage becomes positive: $\Delta D\,V_o$. The inductor current rises, and after a while the output current is larger than before.

**Click 3:** set the gain equal to the loss. $\Delta D$ cancels, and the time depends only on the operating point.

**Click 4:** the reaction in the wrong direction is called a right-half-plane zero, and $f_z = R(1-D)^2/(2\pi L)$ is its frequency. A controller that reacts faster than this sees the voltage fall, raises $D$ further and makes it worse. The usual rule is to keep the bandwidth below about $f_z/5$ to $f_z/3$. A larger inductor and a heavier load make it slower. The buck converter does not have this zero, because its inductor feeds the output all the time.

The curves are solved from the averaged equations for 12 V input, 300 µH, 47 µF, 10 Ω and a step from $D=0.5$ to 0.6. The voltage dips by 0.6 V and then rises to 30 V.

## 51. Can you obtain the operating modes of this converter?
Inductor and switch have changed places compared with the buck converter: the inductor is now connected to ground.

**Answer:** with the switch closed, the inductor sees $V_d$ and charges. The diode has the positive input at its cathode and blocks. With the switch open, the inductor current continues downwards. It comes back through the load and the diode, so it charges the lower side of the capacitor positive. The output voltage has the opposite sign of the input.

There is no moment at which the source feeds the load directly. All the energy passes through the inductor.

## 52. Buck-Boost Converter
Switch on: the source drives $I_L$ downwards through the inductor, and $v_L = V_s$ makes it rise with the slope $V_s/L$. The diode blocks the voltage $V_s+V_o$ and is not drawn.

The right-hand circuit is separate. The capacitor supplies the load. Its current leaves at the positive, lower plate, so the output voltage falls a little.

## 53. Buck-Boost Converter
Switch off: the source is disconnected. The inductor current keeps its direction, downwards, flows along the bottom line and returns through the load and the capacitor. In both of them the current goes upwards, so their lower terminals are positive.

The inductor voltage is now $-V_o$, and the current falls with the slope $V_o/L$. The switch must block $V_s+V_o$. This is more than in the buck or the boost converter.

## 54. Buck-Boost Converter
The volt-second balance gives $V_d D = V_o(1-D)$ and so

$$V_o = \frac{D}{1-D}V_d$$

For $D<0.5$ the converter steps down, at $D=0.5$ the magnitudes are equal, and above it steps up. The formula gives the magnitude, and the polarity is reversed as marked in the circuit.

You can read the result as buck times boost: $D\cdot\frac{1}{1-D}$. Example: 12 V in and 24 V out need $D = 24/36 = 0.67$. The current relation is $I_o/I_d = (1-D)/D$.

**The figure** compares the three gains. The buck converter stays below one, the boost converter above one, and the buck-boost passes one at $D=0.5$. The buck line is straight. The other two rise without limit as $D$ approaches one, and there the losses decide, as for the boost converter.

## 55. Buck-Boost Converter, live
Check three points with the slider: $D=0.33$ gives half the input voltage, $D=0.5$ the same magnitude, $D=0.67$ twice the input.

Look at both the source current and the diode current. Each one is chopped, so both the input and the output need good filtering. Watch also the switch voltage in the off state: it is the sum $V_d+V_o$.

## 56. Non-Inverting Buck-Boost Converter
This circuit is a buck converter followed by a boost converter, with one shared inductor. The output has the same polarity as the input.

With both switches on, the inductor lies between input and ground, $v_L=V_s$. With both off, the two diodes conduct and the inductor lies between ground and output, $v_L=-V_o$. The result is $V_o = \frac{D}{1-D}V_s$ without a sign change.

Compared with the inverting circuit, each switch has less voltage to block: $Q_1$ sees $V_s$ and $Q_2$ sees $V_o$. The price is one more switch and diode, with one more conduction loss.

## 57. Non-Inverting Buck-Boost Converter
With $Q_2$ always off, the right half does nothing except pass the current through diode $D$. The rest is a normal buck converter: $V_o = D\,V_s$.

This is better than the buck-boost mode whenever the output is well below the input. Only one switch has switching losses, and the inductor carries only the load current, not $I_o/(1-D)$.

## 58. Non-Inverting Buck-Boost Converter
With $Q_1$ always on, the inductor is connected to the input permanently, the first diode blocks, and $Q_2$ makes a boost converter: $V_o = V_s/(1-D)$.

A battery-powered device can use this well. While the battery is full, its voltage is above the output and the circuit works as a buck. When the battery is nearly empty, the controller changes to boost. $Q_1$ also has a useful side effect: it can disconnect the output from the input, which a simple boost converter cannot do.

## 59. Generalized Version: 4-switch buck-boost
Both diodes are replaced by MOSFETs, as in the synchronous buck. The left leg, $Q_1$ and $Q_2$, connects the inductor to the input. The right leg, $Q_3$ and $Q_4$, connects it to the output. Red marks the time in which the inductor current rises, green the time in which it falls.

- **Buck mode:** $Q_1$ and $Q_2$ alternate, $Q_4$ stays on, $Q_3$ off. With $D = 0.5$ the output is 12 V.
- **Boost mode:** $Q_3$ and $Q_4$ alternate, $Q_1$ stays on, $Q_2$ off. With $D = 0.5$ the output is 48 V.
- **Buck-boost mode:** $Q_1$ and $Q_3$ conduct together, then $Q_2$ and $Q_4$. With $D = 0.5$ the output is 24 V, equal to the input and not inverted.

In the first two modes only two switches work, and in one part of the period the source feeds the output directly. In the buck-boost mode all four switch, and all the energy first goes into the inductor. This mode has the highest losses, so controllers use it only when input and output voltage are nearly equal.

Without diodes the current can flow both ways, so power can go in either direction. This suits battery chargers and USB power supplies.

## 60. Can you compare the input/output noise level?
The rule: a current that flows through an inductor is smooth, and a current that flows through a switch or a diode is chopped.

- **Buck:** the switch is at the input, so the input is noisy. The inductor is at the output, which is quiet.
- **Boost:** the inductor is at the input, so the input is quiet and the output is noisy.
- **Buck-boost:** switch at the input, diode at the output. Both sides are noisy.

A chopped current needs a good capacitor directly at that side. This raises a question for later: is there a converter with an inductor on both sides? The Ćuk converter is the answer.

## 61. Buck, Boost, Buck-Boost: Compared
The three converters have the same input voltage, 24 V, the same power, 60 W, and the same duty cycle. So all of them take 2.5 A on average from the source. The vertical scales are the same in all columns.

- **Switch voltage.** In the off state the buck switch blocks $V_d$, the boost switch $V_o$, and the buck-boost switch $V_d + V_o$.
- **Input current.** It is smooth only in the boost converter, because there the inductor sits at the input.
- **Output current.** This is the current into the capacitor and the load. It is smooth only in the buck converter.
- **Switch current.** In the on state it is $I_o$ in the buck, $I_d$ in the boost and $I_d + I_o$ in the buck-boost converter.

The last line multiplies voltage and current of the switch. At $D = 0.5$ the buck and the boost switch need 120 VA, the buck-boost switch 240 VA. With $P$ the power, the values are $P/D$, $P/(1-D)$ and their sum. So use a buck-boost converter only if the output must lie above and below the input.

Move $D$ to 0.2: the boost converter gives 30 V with a small switch, but the buck converter needs a large one. A converter works best when input and output voltage are close to each other.

## 62. Ways to Reduce Noise
The measurement shows two kinds of noise. The slow, wavy part is the ripple at the switching frequency, from the capacitor and its ESR. The narrow spikes come from the switching edges. They contain very high frequencies.

They need different remedies. For the ripple, use more inductance, more capacitance or a second LC filter. For the spikes, make the loop of switch, diode and input capacitor small, slow the gate slightly, add a snubber or a ferrite bead, and use ceramic capacitors.

Measure with a very short ground connection at the probe. A long ground lead picks up the spikes and shows noise that is not on the output.

## 63. keysan.me/ee463
The course page collects the slides, assignments and further material.
