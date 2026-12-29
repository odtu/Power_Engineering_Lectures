## 2. Where is the energy coming from?
The large wheel in this picture is the rotor of one of the 700 MW generators of the Itaipu hydroelectric plant, between Brazil and Paraguay. Compare it with the people standing around it.

Almost all electric energy comes from a rotating machine: a turbine turns a generator, and the generator turns mechanical power into electrical power. At the other end of the line, motors turn it back. This is the meaning of the quotation from Feynman: the small wheels in your home turn because a large wheel turns in a power plant, and the only connection between them is a pair of wires.

## 3. How it is transferred?
Transformers connect the voltage levels of the system. The generator voltage is stepped up to 154 or 400 kV for transmission and stepped down for industry and homes.

High voltage means small current for the same power, and the line loss $3I^2R$ falls with the square of the current. EE361 explained the machines in this chain. This course looks at its right end: how the energy is **used**, mostly in motors.

## 4. Electric System of Turkey
Put the numbers into relation.

- **Capacity 114 GW, maximum consumption 55 GW.** The capacity must be much larger, because sun, wind and water are not always available and some plants are under maintenance.
- **326 TWh per year** is an average power of $326\,000/8760=37$ GW. So the plants run on average at about one third of their capacity.
- **3800 kWh per person and year**: $326$ TWh divided by about 85 million people. This is an average of 435 W per person, day and night, including industry.
- **27 million kettles** of 2 kW each would need 55 GW.

Do not confuse power (GW), which the system must deliver at a moment, with energy (TWh), which it delivers over a year.

The bars compare the three powers. The green one is not on the list: it is the annual energy divided by the 8760 hours of a year.

## 5. Per Capita Consumption: 3800 kWh/year
Consumption per person follows the economy of a country. Industry with a high demand (steel, chips, chemicals) and electric heating push it up; war and economic crisis make it fall, and you can see such events directly in the curves.

Compare Turkey with the world average, with Germany and South Korea, and look at the curve of Syria. Then ask for each country: is the change caused by the population, by industry, or by efficiency?

## 6. Sources of Energy (Turkey, for 2023)
A hydroelectric plant turns the potential energy of water into electricity:
$$P=\eta\,\rho\,g\,Q\,H$$
with the flow $Q$ in m³/s and the head $H$ in m. For example, 100 m³/s with a head of 200 m and an efficiency of 0.9 gives 177 MW.

Water turbines are slow, a few hundred rpm, so their synchronous generators have many poles and a large diameter. A reservoir plant can start within minutes and follow the load. Its annual energy depends on the rain, so the share of hydro changes from year to year.

## 7. Sources of Energy (Turkey)
Coal is burned in a boiler, the steam drives a turbine at 3000 rpm, and a two-pole synchronous generator produces 50 Hz.

A thermal plant loses more than half of the heat in the cooling water and the exhaust; the efficiency is about 35 to 45 %. It works best at constant power, because the boiler needs hours to heat up. Coal has the highest CO₂ emission per kWh of the large sources.

## 8. Sources of Energy (Turkey)
A gas turbine burns the gas directly and can start fast. A combined-cycle plant uses the hot exhaust gas a second time to make steam for a steam turbine. The combination reaches about 60 % efficiency, far more than a coal plant, with roughly half of the CO₂ per kWh.

The disadvantage for Turkey is the fuel: almost all natural gas is imported.

## 9. Sources of Energy (Turkey)
The power of the wind through the rotor area $A$ grows with the cube of the wind speed:
$$P=\tfrac12\,\rho\,A\,C_p\,v^3$$
Here $\rho$ is the air density and $C_p$ the part that the turbine takes out, at most 0.59 (Betz limit).

At half the wind speed only one eighth of the power is left. The output therefore changes strongly during a day, and the link shows it in real time. The annual energy is typically 30 to 40 % of what the turbine would produce at full power all the time.

## 10. Sources of Energy (Turkey)
Solar cells produce DC without any moving part, and inverters feed it into the grid. The plant at Karapınar in Konya has 1350 MW, but only at noon with a clear sky.

A plant in this region produces about 1700 kWh per year for each kW of panels. With 8760 hours in a year this is a capacity factor of roughly 20 %. So 1 GW of solar panels replaces less energy than 1 GW of a coal or hydro plant; compare the shares in energy, not in installed power.

## 11. Sources of Energy (Turkey): All Together
The bars collect the shares of the previous slides. They add up to 94 %; the rest is mainly geothermal energy and biomass, which also use synchronous generators.

**Click 1.** 78 % of the energy comes from machines that turn in step with the grid. If a power plant fails, all the others slow down a little and give a part of their kinetic energy $\frac12J\omega^2$ to the grid. This happens without any control and gives the governors time to react.

**Click 2.** A solar plant has no rotating part. A modern wind turbine has a heavy rotor, but its converter decouples it from the grid frequency.

**Click 3.** The more converters feed the grid, the smaller is the inertia, and the faster the frequency changes after a fault. New control methods let converters imitate the behaviour of a synchronous generator (*grid-forming* control). So power electronics appears at both ends of the system: in the sources and in the motor drives.

## 12. Sources of Energy (Turkey)
The missing map showed the solar radiation in Turkey in kWh per m² and year. The values run from about 1400 on the Black Sea coast to about 1800 and more in the south, around Karaman, Antalya and Van.

Radiation is not yet electricity. A panel with 20 % efficiency turns 1600 kWh/m² into about 320 kWh/m² per year, and losses in heat, dust and inverter reduce this by another 15 to 20 %. High temperature also lowers the cell voltage, so cool and sunny highlands are better than hot plains.

## 13. Solar Energy Potential of Europe
This map shows the electricity that 1 kW of installed panels produces per year, in kWh/kWp. The colours run from about 800 in Scotland to 1900 in the darkest areas.

Compare two numbers: about 1000 to 1100 in northern Germany and 1500 to 1800 in large parts of Turkey. The same panel therefore yields around 50 % more in Turkey. Germany still built many more panels early, which shows that policy decides as much as the sun does.

## 14. Sources of Energy (Turkey)
The first link shows the generation of every type of plant in Turkey for each hour, the second the market price. Open both for the same day and compare:

- Solar power forms a bell around noon.
- Hydro and gas plants fill the gap in the evening, when people come home and the sun is gone.
- The price follows. It is set by the most expensive plant that must run in that hour, so it falls when there is much sun, wind or water, and rises in the evening.

## 15. How to Transmit Electricity?
The same picture opens the power electronics lecture of EE361. Generation, transmission and distribution form one machine: at every moment the generators must produce exactly the power that is consumed, because the lines store almost nothing. If the consumption is larger, all generators slow down and the frequency falls.

The article follows the electricity of New York from the plants to the city.

## 16. How to Transmit Electricity?
The slide of the transmission company TEİAŞ lists the network: 16 324 km of 400 kV lines, 33 203 km of 154 kV lines, and 648 substations with 108 378 MVA in total. All transmission lines together are 50 340 km long.

Look at the direction of the long 400 kV lines. The large hydro plants are in the east and south-east, the large consumers in the west, around Istanbul, Izmir and Bursa. Much of the energy crosses the country from east to west.

## 17. How electricity is consumed?
**Click 1 and 2.** Electric motors are by far the largest consumers of electricity: 46 % of the world's consumption. Lighting and heating follow with 19 % each.

The value of 65 % is usually quoted for industry, where pumps, fans, compressors and conveyors all use motors. The share in the total consumption is smaller.

The consequence for this course: an improvement of a few percent in motors and drives saves more electricity than many other measures. If all motors used 5 % less, the world would need $0.05\times46=2.3\,\%$ less electricity.

The data are from 2006, before LED lamps became common, so the exact shares are different today.

## 18. How electricity is consumed in Turkey?
The bars show the consumption of Turkey by sector in TWh: the value of 2020 and a forecast for 2025, 2030 and 2035. The total grows from 306 to 511 TWh, by 67 % in 15 years.

- **Industry** (sanayi) is the largest part, about 40 %, and grows from 120 to 208 TWh.
- **Services** (hizmetler) and **homes** (mesken) follow.
- **Transport** (ulaştırma) is hardly visible in 2020 and reaches 24.5 TWh in 2035: electric cars and trains.
- **Clean fuel production** (temiz yakıt üretimi), such as hydrogen, starts in 2030.

Growth of 67 % in 15 years means $1.67^{1/15}=1.035$, so 3.5 % per year.

## 19. How electricity is consumed in Turkey?
The same consumption, sorted by the type of device. Induction motors take 36 % and other electric motors 4 %, so motors use 40 % of the electricity. Lighting takes 19 %, home appliances and heating 15 % each, electronics 8 %.

Many home appliances (refrigerator, washing machine, air conditioner) contain motors as well, so the true share of motors is higher.

One machine type, the induction motor, uses more than a third of all electricity. This is why this course spends much time on it and on the converters that control its speed.

## 20. Towards more efficient motors
The curves show the efficiency of four-pole motors against the rated power for the classes IE1 (standard) to IE4 (super premium).

Two facts stand out. Larger motors are more efficient: about 85 % at a few kW and 95 % at 100 kW. And the classes differ most for small motors, where a better class saves several percent.

Is a better motor worth its price? A 15 kW motor that runs 6000 hours per year at full load and improves from 90 % to 92 % saves
$$15\left(\frac{1}{0.90}-\frac{1}{0.92}\right)6000=2170\ \text{kWh per year}$$
Over its life a motor costs many times more in electricity than in purchase. (On the vertical axis the mark between 87 and 91 should read 89.)

## 21. Towards more efficient motors: Is It Worth the Price?
A pump motor in a factory runs most of the year. Its electricity costs far more than the motor itself, and this slide calculates how much.

**Click 1.** The output power is given by the load, so a better motor takes less input power. The saved energy is the difference of the two input powers times the time.

**Click 2.** $15\left(\dfrac{1}{0.90}-\dfrac{1}{0.92}\right)6000=2170$ kWh per year.

**Click 3.** The figure uses 0.10 € per kWh and ten years. The motor consumes electricity for about 100 000 €, one hundred times its price. Two percent more efficiency saves about 2200 €. The additional price of a better class is a few hundred euros, so it pays back in one to three years.

The prices are round numbers for the order of magnitude: about 1000 € for a 15 kW motor, 0.10 €/kWh, full load. A motor that runs only a few hundred hours per year does not pay back.

## 22. EU enforces premium efficiency IE3 for all motors by 2017.
Read the chart like a map: the year on the horizontal axis, the rated power on the vertical axis, and the colour gives the lowest class that may be sold in the EU.

- **2011**: IE2 becomes the minimum.
- **2015 and 2017**: IE3 follows, first for the larger, then for the smaller motors. A motor of class IE2 was still allowed if it had a variable-speed drive.
- **2021**: IE3 for 0.75 to 1000 kW, and IE2 for the small motors below.
- **2023**: IE4 for 75 to 200 kW.

"Must be >IE4" means IE4 or better. The rule covers 2, 4 and 6-pole three-phase motors in this chart. Higher classes need more copper, better steel, or a permanent magnet or synchronous reluctance rotor.

## 23. Main Elements of Electric Drives
An electric drive controls the motion of a load. The picture shows a fan drive with its five parts:

1. The **controller** compares the measured speed or position with the desired value. Its output is only signals, some volts and milliamperes.
2. The **converter** adjusts voltage, current and frequency for the motor. Here it consists of a diode rectifier, a capacitor and an inverter with six transistors.
3. The **motor** turns electrical into mechanical power. The end shield is taken off, so the three-phase winding and the turning rotor can be seen.
4. The **load** decides which torque is needed at which speed. The torque of a fan grows with the square of the speed.
5. The **supply** gives the energy with fixed voltage and fixed frequency.

Two feedback paths return to the controller. The current feedback is fast; it controls the torque and protects the converter. The speed or position feedback is slower, because the inertia of the load lets the speed change only slowly. This is the usual cascade: a fast inner loop inside a slow outer loop.

The curves below belong to the parts above them. The mains voltage always stays the same. The motor voltage consists of pulses, and its average over one pulse is the green sine wave. Change the speed reference: during the acceleration the current is high, then the frequency and the current settle at the values that the load needs.

## 24. Main Elements of Electric Drives
The same system, now with two kinds of lines. **Red lines carry power**: from the source through the converter and the motor to the load, up to megawatts. **Black lines carry signals**: a few volts and milliamperes.

The controller receives the reference and three kinds of feedback: the voltage or current of the supply, those of the motor, and the speed or position of the shaft. Its only output is the switching signals.

The dashed box shows what belongs to the drive. The source and the load are outside, but the drive must be designed for both. The power in the red line can also flow back when the drive brakes the load.

## 25. Multi-Disciplinary Nature of Electric Drives
A drive engineer needs several fields at once. The electromechanical theory explains the motor, power electronics the converter, control theory the speed loop. The mechanical model describes inertia, friction and resonance of the load. Sensors and digital signal processors connect everything, and the power system supplies it.

Errors often appear at the borders. A fast current controller, for example, can excite a mechanical resonance of the shaft, and neither the electrical nor the mechanical engineer sees this alone. The next lecture treats the mechanical part.

## 26. A Review of Magnetic Circuits
The next slides repeat what you need from EE361: force on a conductor, the magnetic circuit, and the way from a simple core to a rotating machine. If a step is not familiar, return to the lectures on magnetic circuits and electromechanical energy conversion.

## 27. Simplest Electric Machine
**Click 1.** A conductor of length $L$ with the current $I$ in a perpendicular field $B$ feels the force $F=BIL$.

Apply the right-hand rule. The field points upwards. In wire 1 the current flows into the paper, and the force $\vec I\times\vec B$ points to the right. In wire 2 it flows out of the paper, and the force points to the left. The two forces form a torque in the clockwise direction:
$$T=-2\,B_0 I L R\sin\alpha$$
The minus sign means against the direction of $\hat\theta$.

The torque is zero at $\alpha=0$, where the forces pull along the line through the axis, and largest at $\alpha=90°$. To keep the torque in one direction, the current must reverse at the right moment. This is the job of a commutator or an inverter.

## 28. A Review of Magnetic Circuits
Both circuits follow the same rules. The driving force is the voltage or the MMF, the flow is the current or the flux, and the ratio is the resistance or the reluctance:
$$\mathcal{R}=\frac{l}{\mu A}\qquad\text{like}\qquad R=\frac{\rho\,l}{A}$$

The last two lines are the same laws for a point in the material. In $\vec J=\sigma\vec E$ the factor is the conductivity $\sigma$; the slide writes $\rho$, but with the resistivity the law reads $\vec E=\rho\vec J$. The magnetic law $\vec B=\mu\vec H$ has the permeability in the same place.

Two differences matter. A magnetic circuit stores energy, it does not consume it. And $\mu$ of iron is not constant: it falls when the iron saturates.

In the figure the coil with $N$ turns and the current $I$ is the source $\mathcal{F}=NI$, and the flux $\Phi$ takes the place of the current. The reluctance $\mathcal{R}$ is the sum of iron and air gap. The gap dominates: iron conducts flux some thousand times better, so 1 mm of air counts like metres of iron.

## 29. From Magnetic Circuits to Motors
The same idea in three steps. A coil drives flux through an iron core with an air gap (left). A second path makes the core symmetrical (middle). A round rotor and curved pole faces turn it into the shape of a machine (right).

Check the direction with the right-hand rule: the current goes into the paper on the left of the pole and comes out on the right, so the flux between them points downwards.

**Click 1.** No, it does not produce torque. The rotor is round, so the reluctance is the same for every position and there is no reluctance torque. And the rotor carries no current, so there is no force $BIL$. It needs one of the two: conductors with current on the rotor, or a rotor that is not round. The magnetic pull towards the poles exists, but it is radial and cancels.

## 30. Mechanical-Electrical Power
**Click 1.** A force $F$ at the radius $r$ gives the torque $T=Fr$.

**Click 2.** With $v=\omega r$ the mechanical power is $Fv=\dfrac{T}{r}\,\omega r=T\omega$. In an ideal machine this equals the electrical power $VI$.

**Click 3.** Energy is power over time.

Always use $\omega$ in rad/s: $\omega=2\pi n/60$. Example: 4 kW at 1500 rpm gives $\omega=157$ rad/s and $T=25.5$ N·m. The same power at 150 rpm needs ten times the torque.

The figure shows the machine as a box with two ports. On the left voltage times current, on the right torque times speed; in both cases one quantity pushes and the other one flows. The force $F$ acts at the rim of the pulley, which moves with $v=\omega r$. In a generator all arrows of power turn around. (**Click 4** shows the example.)

## 31. Specific Loadings of an Electric Machine
How hard is the iron of a machine used? The magnetic loading $\bar B$ is the average flux density in the air gap, taken over the whole cylindrical surface.

The left picture shows a part of the cross-section. The green flux lines leave the rotor, cross the air gap and close through the stator yoke. The bars on the right give the usual range of the flux density in each part (Say), the red marks the largest value (Lipo).

The teeth carry the highest flux density, because the slots leave only about half of the width for iron: the flux of the whole gap is squeezed into the teeth. With 0.8 T in the gap and teeth of half the width, the teeth have 1.6 T.

Iron saturates near 2 T, so $\bar B$ cannot grow much. A machine of today and one of fifty years ago have nearly the same flux density.

## 32. Electric loading: A, or q
How hard is the copper used? The electric loading $\bar A$ is the total current in all conductors around the air gap, divided by the circumference:
$$\bar A=\frac{\text{number of conductors}\times I}{2\pi r}\quad[\text{A/m}]$$

The limit is heat, so cooling decides the value. Air-cooled machines reach 30 to 80 kA/m, hydrogen cooling about 100, and water flowing inside the conductors 150 to 200 kA/m.

The lower rows give the current density $J$ in the copper. Compare it with a house wire at about 5 A/mm². The loss per volume grows with $J^2$, so small steps in $J$ need much better cooling.

## 33. Typical Tangential Stress Values
The product of both loadings is a force per area on the rotor surface, the tangential stress $\sigma$. For sinusoidal quantities
$$\sigma=\frac{\hat B\,A\cos\varphi}{\sqrt2}$$

Each bar goes from the minimum to the maximum, the dot is the average. Check the first row with average values: $0.8\times47\,500\times0.8/\sqrt2=21\,500$ Pa. This is the dot at 21.5 kPa.

The columns on the left show the reason for the differences. The flux density is nearly the same in all machines, because iron saturates. The electric loading $A$ differs by a factor of five, because it is limited by the cooling. Better cooling, from air to hydrogen to water inside the conductors, moves the turbogenerator to the right.

One square metre of the surface of a normal induction motor produces about 21 500 N, the weight of 2.2 tonnes. It is a small stress compared with hydraulics, which works with some 20 MPa, a thousand times more. This is why hydraulic cylinders are so compact, and why slow electric machines are large.

## 34. Can you guess the rated power of the following motors?
**Click 2.** 4 kW. The motor is an ordinary industrial induction motor with an aluminium frame; the fins carry the heat to the air, which a fan on the shaft end blows over them.

How can one estimate it? Two people can just carry a motor of this size. If it has six poles (about 960 rpm), its torque is $T=4000/100.5=40$ N·m. With $\sigma\approx20$ kPa the rotor volume follows from $T=2\sigma V$: one litre.

## 35. Can you guess the rated power of the following motors?
**Click 2.** 20 MW: five thousand times the power of the previous motor. It drives a propeller of the aircraft carrier HMS Queen Elizabeth.

A ship propeller turns slowly, so the torque is very high, and torque decides the size. That explains the dimensions beside the workers. An electric drive also separates the engines from the propeller: gas turbines and diesel generators can stand anywhere in the ship and run at their best speed.

## 36. Can you guess the rated power of the following motors?
**Click 2.** 7.5 MW, less than half of the ship motor, but the machine is much larger. The key is in the brackets: 12 rpm.
$$T=\frac{P}{\omega}=\frac{7.5\times10^6}{12\cdot2\pi/60}=6.0\ \text{MN·m}$$

The generator sits directly on the turbine shaft, without a gearbox. A gearbox would allow a small, fast generator, but it needs maintenance and can fail. The slow machine has a large diameter because the torque grows with $r^2$.

## 37. Torque and Motor Volume
**Click 1 and 2.** Start with the force on one conductor and replace $BI$ by the loadings. A piece of surface with the width $w$ carries the current $\bar A\,w$, so the force is $F=\bar B\,\bar A\,wL$.

**Click 3.** The surface of a cylinder is $2\pi r$ wide, so $F=\bar B\bar A\,2\pi rL$.

**Click 4.** The force acts at the radius $r$: $T=Fr=\bar B\bar A\,2\pi r^2L$.

The radius appears twice for a simple reason. A larger radius gives more surface for the force, and a longer lever arm.

The orange strip in the figure has the width $w$. All conductors in it together carry $\bar A\,w$. The product $\bar B\bar A$ is a force per area, the tangential stress $\sigma$ of the earlier table: the magnetic field pulls the surface of the rotor like a hand that turns a drum.

## 38. Torque of an Electric Machine
$\pi r^2L$ is the volume of the rotor. So
$$T=2\,\bar B\bar A\,V_{rotor}$$

**Click 1.** The loadings are limited by saturation and by heat and are similar for all machines of one type. Therefore the torque, not the power, sets the size.

**Click 2.** The power is torque times speed. The picture shows the same rotor of 0.64 litre twice. The torque is 25.5 N·m in both cases, but at 3000 rpm it delivers 8 kW instead of 4 kW. This is why the motors of electric cars and turbo compressors run very fast, with a gearbox if necessary. The speed is limited by the centrifugal force on the rotor, by the bearings and by the iron losses.

## 39. Torque of an Electric Machine: Example
With one number, the tangential stress, you can estimate the size of any machine. This is the first step of a real design.

**Click 1.** The torque follows from power and speed.

**Click 2.** Solve $T=2\bar B\bar A\,V_{rotor}$ for the volume: $25.5/(2\cdot20\,000)=0.64\cdot10^{-3}$ m³. The value 20 kPa comes from the table of tangential stresses for enclosed induction motors.

**Click 3.** The ratio of diameter and length is free. With $D=L$ the volume is $\pi D^3/4$. Outside the rotor there are still the stator and the housing, so the complete motor has roughly twice this diameter.

**Click 4.** At one tenth of the speed the torque and the volume are ten times larger. The diameter grows only by $\sqrt[3]{10}=2.15$, from 93 mm to 201 mm. This is why a gearbox with a small fast motor is often cheaper than a large slow motor.

## 40. Specific Power Output
Divide the power by the volume: $\dfrac{P}{V_{rotor}}=2\bar B\bar A\,\omega$.

There are three ways to more power from the same volume:

- higher $\bar B$: better steel, stronger magnets; limited by saturation,
- higher $\bar A$: better cooling, more copper; limited by temperature,
- higher $\omega$: limited by the mechanics.

The first two have limits that hardly move. The speed offers the largest gain, and power electronics makes it possible because the frequency is free: a two-pole motor on a 50 Hz grid never exceeds 3000 rpm, on an inverter it can.

**Click 2.** The formula divides $T\omega$ by the rotor volume. The figure is this formula for two values of the stress, in logarithmic scales. **Click 3.** Liquid cooling raises the line by a factor of about 3. Moving along the line does much more: from 1500 rpm to 16 000 rpm the power per litre grows by a factor of 10. The points show the ideal value for the rotor only, without stator, housing and converter.

## 41. Same power, different speed: how big is the machine? Live
The drawing is to scale, with a person of 1.75 m beside the machine. It uses the formulas of the last three slides.

- Start with 7.5 MW at 12 rpm: $T=6$ MN·m, a rotor volume of 124 m³ and, for $D/L=10$, a diameter of 11.7 m.
- Change the speed to 1500 rpm. The torque is 125 times smaller and so is the volume: 1 m³ for the same power.
- Raise $\bar A$, as with better cooling: the machine shrinks in proportion. $\bar B$ is fixed at 0.6 T, because saturation limits it.
- Change $D/L$: the volume stays the same, only the shape changes. A large diameter needs less length because the torque grows with $r^2$.

The surface speed turns red above 200 m/s, where the centrifugal force becomes a serious limit for ordinary rotors.

## 42. Aspect Ratio:(D/L)
**Click 2.** The same torque needs the same $D^2L$, but the shape is free. This servo motor is long and thin.

The reason is its inertia. Torque grows with $r^2L$, but inertia with $r^4L$, so the acceleration is
$$\frac{T}{J}\propto\frac{r^2L}{r^4L}=\frac{1}{r^2}$$

At the same torque a rotor with half the diameter must be four times as long, and it accelerates four times faster. Robots and machine tools start and stop all the time and need this shape. The price is a rotor that is difficult to cool and may vibrate if it becomes too slender.

## 43. Aspect Ratio:(D/L)
The opposite shape: a large diameter and a short length. This machine drives its load directly, without a gearbox, so it must produce a high torque at a low speed.

A large radius uses the material well. The active iron and copper form only a thin ring near the air gap, and for the same torque the surface $2\pi rL$ becomes smaller when $r$ grows. The inside can stay empty or hold bearings. The high inertia does no harm, because wind turbines, elevators and mills change their speed slowly.

## 44. Aspect Ratio: Inertia at the Same Torque
The last two slides showed a long servo motor and a flat direct-drive motor. This is the calculation behind the two shapes.

**Click 1.** For a solid cylinder $J=\frac12MR^2$. With $M=\rho\frac{\pi}{4}D^2L$ and $R=D/2$ this becomes $\rho\frac{\pi}{32}D^4L$. The next lecture derives the first formula.

**Click 2.** The torque contains $D^2L$, the inertia $D^4L$. If the torque is fixed, the inertia grows with $D^2$.

**Click 3 and 4.** Both rotors in the figure have $D^2L=1.15\cdot10^{-3}$ m³ and give the same torque. The thin one, 60 mm × 320 mm, has a quarter of the inertia of the thick one, 120 mm × 80 mm. It reaches its speed in a quarter of the time.

The formula counts only the inertia of the motor. With a load the gain is smaller, because the load inertia is added to both.

## 45. Discussions
Use these points to repeat the lecture.

- **Electrical loading**: limited by cooling. Better cooling gives a smaller machine, but also a lower efficiency, because $I^2R$ grows.
- **Torque per volume**: $2\bar B\bar A$, nearly the same for machines with the same cooling, small and large.
- **Efficiency and speed**: the copper loss depends on the torque. At the same torque a higher speed gives more output for the same copper loss, so the efficiency rises, until iron and friction losses dominate.
- **Rated voltage**: does not change the size much. More turns of thinner wire give a higher voltage with the same copper volume and the same $\bar A$.
- **Overloading**: the thermal limit is slow. A motor can deliver two or three times its rated torque for seconds or minutes, because the iron and copper need time to heat up. The converter cannot; its small chips heat up within milliseconds.
