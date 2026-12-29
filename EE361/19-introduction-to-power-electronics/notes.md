## 2. How to Transmit Electricity?
Almost all electric energy travels the same way: power plants generate it, high-voltage lines carry it over long distances, and substations and cables distribute it in the city. Every step in this chain is AC with a fixed frequency, because transformers work only with AC and change the voltage cheaply and with little loss.

Keep this picture in mind during the lecture. Power electronics adds a second tool beside the transformer: it can change not only the voltage, but also the frequency and the form (AC or DC).

## 3. How to Transmit Electricity?
The generator produces a medium voltage, a step-up transformer raises it to 154 or 400 kV, and step-down transformers lower it again near the consumers.

The reason is the loss in the lines. For the power $P=\sqrt{3}\,V I\cos\varphi$, a ten times higher voltage needs a ten times smaller current, and the line loss $3I^2R$ becomes one hundred times smaller.

Notice what this system cannot do: every consumer receives 50 Hz AC. A battery, a processor or a motor with variable speed needs something else, and that is the job of power electronics.

## 4. For curious students
In the 1880s and 1890s Edison promoted DC and Westinghouse, with Tesla's patents, promoted AC. AC won because the transformer could raise the voltage for transmission, and DC had no equivalent device.

Today semiconductor switches do for DC what the transformer does for AC. That is why DC returns: long HVDC lines, solar panels, batteries, LED lamps and data centres all use it. The links tell this story; the last one is only the band.

## 5. But now we have the power semiconductors
Four families of devices do most of the work:

- **Diode**: conducts in one direction, has no control terminal.
- **MOSFET**: a voltage at the gate turns it on and off; very fast, best at low and medium voltage.
- **IGBT**: also controlled by a gate voltage, slower than the MOSFET, but better at high voltage and high current.
- **SiC and GaN transistors**: made of wide-bandgap materials. They switch faster and lose less than silicon devices of the same voltage.

All of them are used as switches, either fully on or fully off. A fully on device carries current with a small voltage, a fully off device blocks voltage with almost no current, so $p=v\,i$ is small in both states.

The large discs in the photo are thyristors. The next slide compares diode, thyristor, MOSFET and IGBT.

## 6. Power Switches: What Turns Them On and Off? Live
Each column shows the symbol, the voltage drop when it is on, the gate signal and the current in a load of 10 Ω. The dashed curve is the current that the source would drive through a plain wire.

**The circuit turns them off.**

- **Diode:** it conducts as soon as the voltage across it is positive. It stops when the current reaches zero.
- **Thyristor:** it waits for a short gate pulse. After the pulse the gate has no effect any more. It also stops only when the current reaches zero. Move the firing angle $\alpha$: a later pulse gives a smaller average current.

An AC source brings the current to zero in every period. With a DC source the thyristor would never turn off by itself.

**The gate turns them off.**

- **MOSFET:** about 15 V at the gate keep it on, 0 V turn it off. It behaves like a small resistance $R_{DS}$, so its characteristic starts at zero. The diode in the symbol is part of the device: current in the reverse direction is not blocked.
- **IGBT:** the same gate signal. Its drop starts at about 1 V and then rises slowly, so it is better than a silicon MOSFET at high voltage and high current. It needs a separate diode for reverse current.

Move the on-time $D$: the average current is $D$ times the full current. This is the principle of all switching converters.

The drops are typical values. The loss while the switch is on is this voltage times the current: about 1 V at 30 A gives 30 W, while the load receives 9 kW.

## 7. Frequency vs Power Ratings of Power Semiconductors
Both axes are logarithmic. The horizontal axis is the switching frequency, the vertical axis the power that a converter with this device handles. Each area shows where a device is a good choice, and the arrows name typical applications.

The areas run from the upper left to the lower right: no device is good at very high power and very high frequency together. Every switching action costs some energy, and this energy grows with voltage and current, so the switching loss $P_{sw}=E_{sw}f_s$ limits the frequency of large devices.

SCRs (thyristors) carry the highest power, close to grid frequency, IGBTs cover motor drives in the middle, and MOSFETs dominate small power supplies above some 10 kHz. The chart is some years old: SiC and GaN devices have moved the borders to higher frequency.

## 8. Typical Power Transistors
The same basic function, a controlled switch, comes in very different sizes. A small MOSFET is soldered on a circuit board and carries a few amperes. An IGBT module like the one beside the pencil blocks 3300 V and carries 1200 A.

A large module contains many chips in parallel, because a single chip has a limited current. Its base plate is flat, since the heat must flow into a heat sink: at 1200 A, an on-state voltage of only 3 V already means 3.6 kW of heat.

## 9. Fundamental Block Diagram of Power Converters
A power converter has two power ports and one control input. The input power enters on the left, the converter changes its voltage, current or frequency, and the output power leaves on the right. The control input carries almost no power; it only tells the switches when to turn on and off.

The efficiency is $\eta = P_{out}/P_{in}$. We want it close to 100 %, not only to save energy: the lost power becomes heat inside the box, and heat decides the size and price of the converter. This is why the box contains switches, inductors and capacitors, but no resistors.

## 10. Why Efficiency Matters
A user sees the efficiency, a designer sees the heat. Insert $P_{in}=P_{out}/\eta$ into $P_{loss}=P_{in}-P_{out}$ and the formula follows.

**Click 1.** The figure is this formula for an output of 100 kW. At 90 % the converter must remove 11.1 kW, as much as several room heaters. At 98 % it is 2.04 kW, at 99 % 1.01 kW.

**Click 2.** The step from 98 % to 99 % looks small, but the heat is halved. The heat sink and the fan become about half as large, or the same box can deliver nearly twice the power. This is why engineers work hard for the last percent.

## 11. Different Source Voltage Characteristics
The source decides which converter we need at the input.

- **DC**: batteries, solar panels, DC buses. The voltage is rarely constant; a battery voltage falls as it discharges.
- **Single-phase AC**: the wall socket, for powers up to a few kilowatts. The power pulsates at twice the grid frequency, so the converter needs an energy store, usually a large capacitor.
- **Three-phase AC**: for higher power. The total power is constant in a balanced system, so smaller filters are enough.

The figure shows two periods of the grid. A 230 V socket has a peak of $\sqrt2\cdot230=325$ V, and this peak, not the rms value, decides which voltage the semiconductors must block. In the three-phase set one curve is always near its peak, which is why a three-phase rectifier needs little filtering.

## 12. Different Requirements at the Output
The load decides the output of the converter.

- **Regulated DC**: processors, electronics. The voltage must stay constant when the load or the input changes.
- **Adjustable DC**: speed control of a DC motor, battery charging.
- **AC, constant frequency, variable magnitude**: light dimmers, heaters, soft starters.
- **AC, variable frequency and magnitude**: speed control of AC motors. The voltage must change together with the frequency to keep the flux of the motor constant.

Combine a source of the previous slide with a load of this one and you know the type of converter.

The four curves on the right follow the list. In the first one the input (dashed) moves and the output does not: this is what *regulated* means. In the last one the motor speeds up, so the frequency and the magnitude rise in proportion.

## 13. Control is almost always needed
The controller compares the output with a **reference** and changes the control input until both agree. This is **feedback**: it corrects every error, whatever its cause, but only after the error has appeared.

**Feedforward** measures the input. If the input voltage falls, the controller changes the switching immediately, before the output has time to react.

The same controller also protects the converter. It limits the current in an overload, shapes the input current for good power quality, and synchronizes the output with the grid before a grid converter connects.

## 14. Basic Building Blocks
Two forms of electricity give four combinations. Choose one below the figure. The red parts carry the current at this moment, and the dot on the curves shows the same moment.

- **AC to DC**: rectifier, the subject of the next lecture. In each half-wave two diodes connect the source so that the output keeps its sign. They conduct only near the peak, when the source is higher than the capacitor. Between the peaks the capacitor feeds the load.
- **DC to AC**: inverter, for motors, solar plants and uninterruptible supplies. Four switches connect the load to $+V$, to $-V$ or short-circuit it. The pulses (light blue) are wide at the peak of the sine and narrow near zero. The inductance of the load makes the current (red) almost a sine.
- **DC to DC**: buck and boost converters. A switched-mode power supply (SMPS) contains one, usually after a rectifier. The figure shows a buck: the dashed pulses are the voltage at the diode, the blue line is their average at the output.
- **AC to AC**: a cycloconverter makes a lower frequency directly from the grid. Here three half-waves with positive sign follow three with negative sign, so 50 Hz becomes 16.7 Hz. Each switch is a pair of thyristors, one for each direction. Most modern systems use a rectifier and an inverter with a DC link instead.

## 15. Grid Connected PV System
Solar panels produce DC, the grid is three-phase AC. The boxes at the ends of the rows are string inverters: each one takes the DC of several strings of panels and feeds AC into the grid.

A single panel gives only some 30 to 40 V, so many panels are connected in series to reach several hundred volts. Several small inverters instead of one large one have an advantage: each group of panels works at its own best voltage, and one failure stops only a small part of the plant.

## 16. V-I Characteristics of a Photo-voltaic Cell
The left curve shows current against voltage at a fixed level of sunlight. From zero up to about 80 % of the open-circuit voltage the cell behaves like a current source; near $V_{oc}$ the current collapses.

The power $P=V\,I$ is zero at both ends: at short circuit $V=0$, at open circuit $I=0$. In between, at the knee of the curve, it has a maximum. This is the maximum power point, with $V_{mp}$ and $I_{mp}$.

A load connected directly to the panel works where its own characteristic crosses this curve, and that is rarely the maximum. A converter between panel and load makes the panel see the right voltage. The point moves with sunlight and temperature, so the converter must search for it all the time.

## 17. V-I Characteristics: Model of the Cell
The shape of the curve on the previous slide follows from a simple circuit. Light produces the current $I_{ph}$, proportional to the irradiance. The cell is a large pn junction, so a diode lies in parallel and takes a part $I_D$ of this current.

- At low voltage the diode is off and all of $I_{ph}$ leaves the cell: the flat part of the curve.
- Near 0.6 V the diode starts to conduct. Its current grows exponentially and soon takes everything: the knee and the steep fall. At open circuit $I_D\approx I_{ph}$.

**Click 1.** The purple resistors are parasitic. $R_s$ is the resistance of the silicon and of the metal fingers, $R_p$ the leakage at the edges and through defects. $R_s$ makes the fall less steep, $R_p$ gives the flat part a small slope. Both cut the corner of the curve, and the corner is where the power is taken.

The curves are solved from the equation for a cell of about 9 A with $V_{oc}=0.65$ V, $n=1.1$ and $V_T=25.7$ mV at 25 °C. The maximum falls from 4.83 W to 4.34 W. A panel is 60 or 72 of these cells in series, so the voltage axis is multiplied by this number.

## 18. Maximum power point tracking, live
The tracker uses a simple rule called *perturb and observe*. It changes the panel voltage by a small step. If the power rises, it continues in the same direction; if the power falls, it turns back. At the top it oscillates a little around the maximum.

**Try it**

- Watch the point climb the power curve, then change the sunlight. The current changes almost in proportion, but the best voltage moves only a little.
- Select "By hand" and find the maximum yourself. The shaded rectangle under the current curve is the power $V\,I$; the best point gives the largest rectangle.
- Move the voltage beyond the maximum: the power falls much faster on this side.

## 19. Grid Connected PV System
A microinverter sits behind one panel and connects it to the grid. Read the diagram from left to right:

- The input capacitor smooths the panel current.
- The **DC-DC boost stage** raises the low panel voltage and performs the maximum power point tracking.
- The bus capacitor stores energy. Single-phase power pulsates at 100 Hz, the panel power should be constant, and the capacitor absorbs the difference.
- The **PWM inverter** produces a sinusoidal current, and the output filter removes the switching frequency.
- The relay connects to the grid only after synchronization.

The control unit measures the voltage and current of panel, bus and grid, and produces the switching signals $S_1$ to $S_{5N}$. This is the block diagram with feedback of slide 13 in a real product.

## 20. Wind Turbine
The speed of the wind changes, and a turbine catches the most energy when its speed changes with the wind. The generator frequency is $f = \dfrac{p\,n}{120}$ with $p$ poles and $n$ in rpm, so frequency and voltage follow the speed.

The grid accepts only 50 Hz and its own voltage. A direct connection would force one fixed speed on the turbine. A power converter between generator and grid removes this limit: each side has the frequency it needs.

## 21. Wind Turbine
Follow the power from left to right. The blades turn slowly, the gearbox raises the speed, and the generator produces AC of variable frequency. The first converter (AC/DC) rectifies it, the capacitor holds the DC voltage, and the second converter (DC/AC) produces 50 Hz. Filter and transformer connect it to the grid.

*Full-scale* means that all of the power passes through the converter, so it must be rated for the full turbine power. In return, generator and grid are completely decoupled: any speed, any generator type. Some turbines without a gearbox use a large, slow generator with many poles; the converter stays the same.

## 22. Wind Turbine
Here the two converter boxes are open. Both are the same circuit: a bridge of six IGBTs, each with an antiparallel diode. They stand back to back on a common DC link.

- The **generator-side converter** works as a rectifier. It controls the generator current, and with it the torque and the speed.
- The **grid-side converter** works as an inverter. It holds the DC-link voltage constant by sending exactly as much power to the grid as arrives from the generator. It also sets the reactive power.

The bridges are symmetrical, so the power can flow in both directions. The green arrow marks the normal direction in a wind turbine.

## 23. Power Electronics in an Electric Car
An electric car is a power electronics laboratory on wheels. The battery is DC, the motor needs AC of variable frequency, the socket supplies AC, and lamps and computers need low-voltage DC. Each of these interfaces needs a converter.

Before the next slide, list the converters you expect and the direction of the power in each of them.

## 24. Power Electronics in an Electric Car
All converters meet at the high-voltage battery.

- **Inverter**: turns the battery DC into three-phase AC for the motor. When the car brakes, the power flows back into the battery, so it must work in both directions.
- **On-board charger**: a rectifier with DC-DC stage for AC charging. A fast charging station has the rectifier in the station and supplies DC directly.
- **DC/DC converters**: from the high voltage to 12 V or 48 V for lights, electronics and pumps.

The battery management system (BMS) measures the cells and protects them; it is not a power converter.

## 25. Power Electronics in an Electric Car
This is the energy flow of a hybrid car. Green arrows are mechanical power, orange arrows AC, blue arrows DC.

- **Driving**: battery, inverter, traction motor, wheels.
- **Braking**: wheels, generator, rectifier, DC-DC converter, battery. The kinetic energy returns to the battery instead of heating the brakes.
- **Charging**: the mains or the engine-driven generator supply the rectifier.

Motor and generator can be the same machine; the sign of its torque decides the direction of the power. The dashed ellipses mark the current sensors, which the controller needs for torque control and protection.

## 26. HVDC Transmission Line
The valve hall holds the converter of an HVDC station. Each hanging tower contains many semiconductor switches in series, because a single device blocks only a few kilovolts and the link works with hundreds of kilovolts. The towers hang from the ceiling to keep a safe distance to earth.

Why DC for a long line? A DC line has no reactive power, no skin effect and needs two conductors instead of three. A long AC line or cable needs a large charging current for its own capacitance, and in a cable this current can use up the whole rating after some tens of kilometres. The converter stations are expensive, so HVDC pays off only for long overhead lines, sea cables, or links between grids that are not synchronous.

## 27. HVDC Transmission Line
Read the diagram from left to right. A converter transformer adapts the voltage of the first AC system, a **rectifier** turns it into DC, the line carries the current $I_d$, and an **inverter** turns it back into AC for the second system.

The thyristors allow current in one direction only. The size of the current follows from the small difference between the two DC voltages:
$$I_d=\frac{V_{d1}-V_{d2}}{R_{line}}$$

The control of the converters sets both voltages, so the operator can choose the power exactly. In an AC line the power follows from the phase angles of the grid. To reverse the power in a thyristor link, the voltage changes its polarity while the current keeps its direction.

## 28. HVDC Transmission Line: Why Not AC?
The conductor and the grounded screen of a cable form a capacitor along the whole length. $C'$ is its capacitance per kilometre.

**Click 1.** $I_c=2\pi50\cdot0.2\cdot10^{-6}\cdot\dfrac{400\,000}{\sqrt3}=14.5$ A per km. The figure uses a cable with a rated current of 1000 A.

**Click 2.** For a resistive load the charging current leads the load current by 90°, so the two add as the sides of a right triangle. After 30 km the load still gets 900 A. After 69 km the charging current alone fills the cable, and no active power can be sent.

**Click 3.** A DC cable is charged once, when it is switched on. Its length is limited only by the resistance.

Assumptions: the cable is fed from one end, and the voltage is the same along the cable. In practice reactors at both ends supply the charging current and make AC cables of about twice this length possible. An overhead line has only about 10 nF/km, twenty times less, so for lines the break-even distance is several hundred kilometres and is set by cost.

## 29. Summary
These four blocks are enough for every power conversion task. The figure shows all four at work. The two on the left have a DC output with a capacitor, the two on the right have an AC output. The time axes are different: some periods of the grid, but only 80 µs for the DC/DC converter.

Complicated systems are only chains of these blocks:

- Wind turbine: AC/DC + DC/AC
- Phone charger: AC/DC + DC/DC
- Solar plant: DC/DC + DC/AC
- HVDC link: AC/DC + long line + DC/AC

The next lectures open three of these boxes: the rectifier, the step-down converter and the step-up converter.

## 30. Electric Grid of the F̶u̶t̶u̶r̶e̶! Present
The one-way grid of the first slide has changed. Now the house has solar panels, a battery and an electric car, and it can send energy back to the grid.

Panels and batteries are DC, and all of them connect through a converter. Two consequences follow. Power flows in both directions in the distribution grid, which was built for one direction. And converters have no rotating mass, so they do not support the frequency by themselves as large generators do; their control must take over this task.
