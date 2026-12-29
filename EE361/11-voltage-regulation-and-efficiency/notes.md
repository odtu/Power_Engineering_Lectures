## 2. Voltage Regulation
Voltage regulation measures how much the output voltage changes between no load and full load.

An ideal transformer has no series impedance, so its output is the same with and without load. In a real transformer the load current flows through $R_{eq} + jX_{eq}$ and part of the voltage is lost there. The word "generally" on the slide matters: with a capacitive load the output can rise above the no-load value, as the phasor diagrams show.

The curves are computed at constant input voltage for a 10 kVA transformer with $R_{eq} = 1.9\ \%$ and $X_{eq} = 3.5\ \%$, the one measured in the last lecture. With rated current at 0.8 power factor lagging, the output falls to 96.4 % of its no-load value. The distance $\Delta V$ divided by the full-load voltage is the regulation, here 3.8 %. The next slide writes this as a formula.

## 3. Voltage Regulation
Regulation is the change of voltage divided by the full-load voltage, usually given in per cent:

$$\mathrm{Reg} = \frac{V_{2,NL} - V_{2,FL}}{V_{2,FL}} \times 100$$

**The figure** shows how to measure it. The source voltage stays the same. With the switch open the voltmeter reads 238.4 V. Close the switch, and the load current makes a voltage drop inside the transformer: the reading falls to 230 V. The regulation is 3.65 %. The values are calculated for a 10 kVA transformer with 4 % impedance at 0.8 power factor lagging.

**Click 1.** Small is good, because the customer sees a constant voltage. An ideal transformer has zero.

Use magnitudes here, not phasors. The phase angle between the two voltages does not matter to the load. A typical mistake is to calculate the complex difference first and then take its magnitude; this gives the drop on the impedance, not the regulation.

## 4. Voltage Regulation with Phasors
Refer everything to one side and drop the shunt branch. The transformer becomes one impedance between source and load:

$$V_P = V'_S + I'_S (R_{eq} + jX_{eq})$$

At no load the current is zero, so the output equals $V_P$. Under load the output is $V'_S$. The regulation is therefore $(|V_P| - |V'_S|)/|V'_S|$.

The shunt branch may go because it is connected directly across the source in this approximate circuit. It changes the source current, but not the load voltage.

## 5. Voltage Regulation
The load voltage $V_R$ is the reference, and the three diagrams use the same current magnitude. The resistive drop $I_R R$ is parallel to the current, the reactive drop $I_R X_L$ is 90° ahead of it. The source voltage $V_S$ closes the diagram.

- Lagging: both drops point mostly along $V_R$, so $V_S$ is clearly longer than $V_R$.
- Unity: the reactive drop is perpendicular to $V_R$ and mainly turns the phasor.
- Leading: the reactive drop points backwards, so $V_S$ can be shorter than $V_R$.

## 6. Voltage Regulation
Take the part of the drop that lies along $V_R$, with $\varphi$ positive for a lagging load:

$$\mathrm{Reg} \approx \frac{I\,(R_{eq}\cos\varphi + X_{eq}\sin\varphi)}{V}$$

For inductive loads and for resistive loads (**click 1**) both terms are positive or zero, so the regulation is positive. For a capacitive load (**click 2**) $\sin\varphi$ is negative. Think about the sign before the next click.

**Click 3** shows the output voltage of the same transformer with the three loads. The source voltage is constant. The inductive load pulls the voltage down by almost 4 % at rated current, the resistive load by 2 %. With the capacitive load the voltage rises above its no-load value, so the regulation is negative.

A capacitive load does not always give a negative value. The regulation is still positive for a slightly leading load, becomes zero when $\tan|\varphi| = R_{eq}/X_{eq}$, and is negative beyond that point.

## 7. Voltage Regulation: Approximate Formula
The exact calculation needs complex numbers. This formula needs only the two projections, and it shows at once what matters.

- **Click 1:** the dashed arc carries the length of $V_1$ down to the axis. The piece between the projection and the arc is neglected. The drops in the figure are drawn about ten times larger than in a real transformer, so that you can see them.
- **Click 2:** the drop $IR_{eq}$ points along the current, at the angle $-\varphi$. Its part along $V_2$ is $IR_{eq}\cos\varphi$. The drop $IX_{eq}$ is 90° ahead of the current. Its part along $V_2$ is $IX_{eq}\sin\varphi$.
- **Click 3:** for a leading current $\sin\varphi$ is negative and the reactive part changes sign. So a capacitive load can have positive, zero or negative regulation. This answers the question of the previous slide.
- **Click 4:** at 0.8 lagging $1 \cdot 0.8 + 4 \cdot 0.6 = 3.2\ \%$, at 0.8 leading $1 \cdot 0.8 - 4 \cdot 0.6 = -1.6\ \%$. The exact value for the lagging load is 3.23 %.

The largest regulation is $I|Z_{eq}|/V_2$, when the load has the same angle as $Z_{eq}$. The neglected part is about $(IX_{eq}\cos\varphi - IR_{eq}\sin\varphi)^2/2V_2$. It counts only when the regulation itself is close to zero.

## 8. Voltage Regulation
The horizontal axis is the power factor, with 1 in the middle, leading on the left and lagging on the right. The curve is computed for the 1000 VA transformer of the last lecture at rated current ($R_{eq} = 1.06$ %, $X_{eq} = 4.0$ %).

- It crosses zero at a slightly leading power factor (0.967), not at unity.
- At unity power factor the regulation equals the resistive part, about 1.1 %.
- The largest value is $|Z_{eq}|$ in per cent. It occurs when the load has the same angle as the transformer impedance.

## 9. Voltage Regulation, live
Move the load angle from 90° to −90° and watch the green drop $IX$ turn. When it points back towards the origin, $V_S$ becomes shorter than $V_L$ and the red dot crosses the zero line.

Then try the parameters. With $X_{eq} = 0$ the curve is symmetrical about unity power factor. With $R_{eq} = 0$ it passes through zero almost exactly at unity. Large power transformers are close to the second case, so their regulation is almost entirely decided by reactive power.

## 10. Voltage Regulation
The same phasor diagram describes a power line. The chart shows the voltage of a feeder during one day.

- Without solar power (blue) the voltage falls during the evening peak, when the load current is highest.
- With 20 % PV (orange) the voltage is higher while the sun shines, and it jumps when clouds pass.
- With volt-var control (green) the PV inverters absorb or supply reactive power and keep the voltage flatter.

A solar plant at the end of a weak line can push the voltage above its limit, because its current flows in the opposite direction. The links discuss this and the "duck curve" of the net load.

## 11. Example
Work on the 230 V side: $V'_2 = 230$ V, $I = 1000/230 = 4.35$ A, $Z_{eq} = 0.558 + j2.13\ \Omega$. Then $V_1 = 230 + I Z_{eq}$ with the current at the load angle.

- a) $\varphi = 36.9^\circ$ lagging: $|V_1| = 237.6$ V, regulation $+3.3$ %
- b) unity: $|V_1| = 232.6$ V, regulation $+1.1$ %
- c) $36.9^\circ$ leading: $|V_1| = 226.6$ V, regulation $-1.5$ %

With the short formula you get 3.26 %, 1.06 % and −1.57 %, which is close enough for most purposes. The common mistake is the sign of the current angle: a lagging current has a negative angle.

## 12. Transformer Efficiency
Efficiency compares useful output power with input power. Both are active powers in watts, never volt-amperes.

The second form is the practical one. Transformer efficiency is often above 95 %, so input and output are almost equal. If you measured both with 1 % error, the error would be as large as the losses themselves. Calculating the losses from the two tests and adding them to the output is far more accurate.

The figure shows the power flow of the 10 kVA transformer of the last lecture at rated current and 0.8 power factor: $\eta = 8000/8290 = 96.5\ \%$. The loss branches are drawn much too wide; to scale they would be thin lines. The core loss leaves the flow first, because the parallel branch is at the input.

## 13. Transformer Efficiency
The same definition written from the input side: output equals input minus losses. Use this form when the input is known, and the form with $P_{out} + \mathrm{Losses}$ when the load is known. Both give the same number. Do not mix them in one calculation.

**The figure** shows why we write the losses at all. The transformer of the last slide gives 8000 W and loses 290 W. Suppose every reading may be wrong by 1 %. If you divide two wattmeter readings, the result lies anywhere between 94.6 and 98.5 %. If you measure the losses instead, a 1 % error of 290 W is only 3 W, and the efficiency is known within less than 0.1 points.

This is the reason why the efficiency of a transformer is found from the open-circuit and the short-circuit test, not by loading it.

## 14. Transformer Efficiency
Two losses matter in a transformer.

- **Core loss** depends on the flux, and the flux depends on voltage and frequency. Both are constant in normal service, so the core loss is the same at no load and at full load. The open circuit test measures it.
- **Copper loss** grows with the square of the current. At half load it is one quarter of its full-load value. The short circuit test measures it.

A distribution transformer is energized all day, so its core loss costs money even at night when nobody uses power.

The figure uses the test results of the 10 kVA transformer, 100 W core loss and 190 W copper loss at rated current. At half load the total is $100 + 190/4 = 148$ W, not half of 290 W.

## 15. Best Power Transformer
All three wishes work against each other. Higher efficiency needs more copper and a larger core of better steel, which raises cost. Lower regulation needs a smaller leakage reactance, but a small reactance also means a larger short-circuit current when a fault happens.

So a designer does not minimize $X_{eq}$; he chooses a value that balances voltage drop and fault current. The best transformer is the one with the lowest total cost over its life, purchase price plus losses.

The figure shows one of these conflicts. It is computed with $R_{eq} = 1\ \%$ and a load at 0.8 power factor lagging. With $X_{eq} = 4\ \%$ the regulation is 3.2 % and the fault current 24 times rated. With 12 % the regulation is 8.4 %, but the fault current is only 8 times rated. Small distribution transformers have about 4 to 6 %, large power transformers 10 % and more, and their voltage drop is corrected with a tap changer.

## 16. Golden Rule of Engineering Projects
The three circles are time, quality and cost. You can have it fast and good, but not cheap; good and cheap, but not fast; or fast and cheap, but not good.

For a transformer the same rule appears as efficiency, regulation and cost. Decide early which of the three is free to move, and tell the customer.

## 17. Temperature Effect
A kettle heats water with a resistor, so think of the wire inside it. Does it draw the same current cold and hot?

In metals, the atoms vibrate more when the temperature rises, the electrons collide more often, and the resistance increases. Kettle elements use alloys whose resistance changes little. Copper windings are different: their resistance rises clearly with temperature, and this affects losses and regulation.

## 18. Temperature Effect
For copper $\alpha = 0.00393$ per °C at 20 °C. From 20 °C to 100 °C: $1 + 0.00393 \cdot 80 = 1.31$, which is the 30 % on the slide.

The consequence: a transformer tested cold shows a copper loss that is too low. Test reports therefore correct the resistance to the working temperature. There is also a feedback. More loss heats the winding, higher temperature raises the resistance, and the loss grows further until cooling balances it.

The formula also works backwards: measure the winding resistance before and after operation and you know its average temperature.

The grey line answers the question of the kettle. Nickel-chromium wire changes its resistance by about 0.02 % per degree, so the kettle draws almost the same current cold and hot. The line for copper is drawn with the formula on the slide.

## 19. Losses and Cooling
A 200 kVA distribution transformer with 98 to 99 % efficiency still turns a few kilowatts into heat, as much as an electric heater, inside a closed tank.

The tank is filled with oil, which insulates and carries heat. Hot oil rises, cools in the corrugated fins and sinks again, without a pump. The small cylinder on top is the conservator: it gives the oil room to expand when it warms up.

## 20. Losses and Cooling: Small Transformers
A small transformer with an E-I core has no oil, no fan and no fins. The surface of the core and the winding is enough to give the heat to the air.

This works because a small body has a lot of surface for its volume. The next slides explain why the same idea fails for a large unit. The leads on the left belong to the primary and the secondary winding, both wound on the middle limb.

## 21. Losses and Cooling: Large Transformers
In a large substation transformer the smooth tank wall is far too small to remove the heat. The tall panels on the sides are radiators: oil flows through many thin channels and offers a large surface to the air. Fans can be added to blow air through them, and pumps can force the oil flow.

The people standing next to it give the scale.

## 22. Losses and Cooling: Large Transformers
Here a tank has been cut open. The orange-brown cylinders are the windings of the three phases, each around one limb of the core. The high voltage bushings enter from the top. The fins of the tank stand close around the active part.

Between winding and tank there must be enough oil for insulation, and enough free channels for the oil to circulate.

## 23. Losses and Cooling: Large Transformers
This unit stands outdoors on a concrete basin that collects the oil if the tank leaks. The ribs on the tank are for mechanical strength; large separate coolers and fans handle the heat.

As the rating grows, the question changes from "how do we transform the voltage?" to "how do we get the heat out?".

## 24. Losses and Cooling: Large Transformers
Elephants have large bodies and therefore little skin for each kilogram. Their ears are thin, full of blood vessels and have a large surface, so they work as radiators. When the elephant is hot, it sends more blood to the ears and moves them.

Transformer fins do the same job for the same reason.

## 25. Who’ll Freeze First? A Puzzle About Size and Staying Warm
A small mouse and a large one stand in the same cold rain. Which one loses its heat first? Think about two quantities: how much heat the body holds or produces, and through how much skin it loses heat.

## 26. Who’ll Freeze First? A Puzzle About Size and Staying Warm
To make the problem simple, replace the mouse by a cube. The shape does not matter for the argument, only the size. All lengths of the animal are described by one number, the edge length.

## 27. Who’ll Freeze First? A Puzzle About Size and Staying Warm
The small cube has edge 1, the large one edge 2. Before you continue, calculate for both the surface and the volume, and then their ratio.

## 28. Who’ll Freeze First? A Puzzle About Size and Staying Warm
Eight small cubes fit into the large one.

- Edge 1: surface 6, volume 1, ratio 6
- Edge 2: surface 24, volume 8, ratio 3

Twice the size means four times the skin but eight times the body. Each part of the large animal has only half as much skin, so the small mouse freezes first. For the same reason small animals must eat much more, compared with their weight, than large ones.

## 29. (Heat propto Mass, Heat Dissipation propto Surface Area)
For a transformer with the same flux density and current density, the losses are proportional to the volume ($\sim l^3$) and the cooling surface to $l^2$. The temperature rise is roughly loss divided by surface, so it grows with $l$.

The rated power grows even faster: voltage goes with core area, current with conductor area, so $S \sim l^4$. Large transformers are therefore more efficient (loss per kVA $\sim 1/l$), but harder to cool. This is why small ones need nothing and large ones need oil, radiators and fans, like the ears of the elephant.

## 30. Size and Losses: Scaling Laws
The square-cube law written for a transformer. All lengths grow by the same factor, the materials are used in the same way.

- **Click 1:** the voltage per turn is proportional to the flux, $B$ times the core area, $\propto l^2$. The ampere-turns are current density times the copper area in the window, also $\propto l^2$. The product is $l^4$.
- **Click 2:** at fixed $B$ and $J$ each kilogram of steel and copper has the same loss, so the total loss goes with the volume.
- **Click 3:** divide. The efficiency improves with size, the temperature rise becomes worse.
- **Click 4:** double size as an example.

So a large transformer with the same $B$ and $J$ would overheat without additional cooling. Radiators, fans and oil pumps increase the surface and the heat transfer, and the designer also reduces $J$. Real transformers therefore do not follow $l^4$ exactly. The vertical axis of the figure is logarithmic. The temperature law assumes the same heat transfer per square metre and degree.

## 31. Example
At rated current and pf 0.8 the output is $P_{out} = 1000 \cdot 0.8 = 800$ W.

- Core loss from the no-load test: 30 W
- Copper loss: $I^2 R_{eq} = 4.35^2 \cdot 0.558 = 10.5$ W

$$\eta = \frac{800}{800 + 30 + 10.5} = 95.2\ \%$$

If you take the core loss at the actual input voltage of 237.6 V instead of 230 V, it becomes 32 W and the efficiency is 95.0 %. Note that the output is 800 W, not 1000 W: the losses depend on the current, the output on the power factor.

## 32. Question
At no load the output is zero, so the efficiency is zero. So the maximum lies somewhere at a real load, but not necessarily at full load.

For the power factor the answer is simple. The losses depend on the current only. For a given current, unity power factor delivers the most watts, so it gives the highest efficiency. Lagging and leading loads with the same power factor give the same efficiency. The next slides find the best load.

## 33. Transformer Efficiency
All three curves start at zero, rise quickly and then fall slowly. At low load the constant core loss dominates; at high load the copper loss, which grows with $I^2$, takes over.

A lower power factor lowers the whole curve, because the output drops while the losses stay the same. The dashed line shows that the best current is the same for all three curves. The curves are drawn with large losses to make the shape visible; a real transformer is much flatter near its maximum.

## 34. A transformer has maximum efficiency when
Write the efficiency for a load current $I$ and divide by $I$:

$$\eta = \frac{V\cos\varphi}{V\cos\varphi + P_c/I + I R_{eq}}$$

The numerator is constant, so the maximum is where $P_c/I + I R_{eq}$ is smallest. The derivative $-P_c/I^2 + R_{eq} = 0$ gives $I^2 R_{eq} = P_c$: copper loss equals core loss.

The best load is $x = \sqrt{P_c/P_{cu,rated}}$. In our example $\sqrt{30/10.5} = 1.69$, above the rated current, so this small transformer never reaches its maximum in normal service.

## 35. Maximum Efficiency: Derivation
$P_{cu}$ is the copper loss at rated current, $S$ the rated power and $x$ the load as a fraction of rated current.

- **Click 1:** divide numerator and denominator by $x$. The numerator is then constant, so the efficiency is highest when the loss term in the denominator is smallest.
- **Click 2:** set the derivative with respect to $x$ to zero. The second derivative $2P_{core}/x^3$ is positive, so this is a minimum of the loss term.
- **Click 3:** the copper loss at this load equals the core loss. The power factor has cancelled, so it does not move the best load.
- **Click 4:** $x = \sqrt{100/190} = 0.725$. The losses are then $100 + 100 = 200$ W and the output is 7255 W: $\eta = 7255/7455 = 97.3\ \%$. At 0.8 power factor the maximum is 96.7 %, at the same load. At full load and unity power factor it is 97.2 %, almost the same: the maximum is flat.

The figure shows the two terms per delivered VA. One falls with $1/x$, the other rises with $x$. Their sum has its minimum where the curves cross.

## 36. Maximum Efficiency, live
Set the load and look at the two bars. When they are equal, the efficiency is at its maximum and the grey line meets the green one.

Change the power factor: the efficiency curve moves down, but the best load stays. Raise the core loss: the best load moves to the right. Distribution transformers run at low load most of the day, so they are designed with low core loss and a best load well below 100 %.

## 37. All-Day Efficiency
The efficiency at one load does not tell the whole story. The customer of a distribution transformer pays for energy, so count kilowatt-hours over the day.

The load profile is an assumption for a residential area with an evening peak of 74 % and an average of 38 %. The data are those of the 100 kVA transformer whose nameplate you will read in the next lecture.

- **Click 2:** the core loss is always there, $0.145\ \mathrm{kW} \cdot 24\ \mathrm{h} = 3.48$ kWh. The copper loss is added hour by hour with the square of the load, 7.09 kWh in total. Do not use the average load for the copper loss: $0.375^2 \cdot 1.75 \cdot 24 = 5.9$ kWh is too low.
- **Click 3:** $810/(810 + 3.48 + 7.09) = 98.7\ \%$.
- **Click 4:** at full load the core loss is 145 W of 1895 W. Over the day it is a third of all losses, and 1270 kWh per year. This is why distribution transformers are built with a small core loss and reach their best efficiency at 30 to 50 % load.
