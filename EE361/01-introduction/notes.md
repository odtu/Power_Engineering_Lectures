## 2. About the Course
The course has three hours a week, on Tuesday and Thursday, in EA-310. There are no fixed office hours: send an email and agree on a time. The weekly schedule behind the link shows when the lecturer is free.

## 3. About the Course
Announcements and assignments are on ODTUClass. The slides are at keysan.me/ee361.

## 4. Grading
The two midterms and the final together make 60 % of the grade. The other 40 % is earned during the term: 25 % in the laboratory and 15 % in five quizzes, so each quiz is worth 3 %. Regular work in the lab and before the quizzes counts for more than one midterm.

## 5. Course Coordinator
Dr. Keyvan Firuzi coordinates the course. Contact him about matters that concern all sections, such as exams and the laboratory.

## 6. Coordinator Assistant
İsmail Macit is the coordinator's assistant. Write to him about practical and laboratory questions.

## 7. Textbooks
P.C. Sen's book follows the order of this course closely: magnetic circuits, transformers, energy conversion, then machines. Fitzgerald, Kingsley and Umans go deeper into the theory of energy conversion. Guru and Hızıroğlu is a third source with many worked examples.

One book is enough. Choose the one whose style suits you, read the chapter before the lecture and solve its problems afterwards.

## 8. Course Outline
The course has five chapters. Each one needs the one before it.

- **I. Introduction to Power Systems**, weeks 1 to 3: power and energy, single-phase AC, three-phase AC. These are the tools for the rest of the course.
- **II. Magnetic Circuits**, weeks 4 to 6: fields and materials, then cores with DC excitation and with AC excitation. How current makes flux in iron and air.
- **III. Transformers**, weeks 7 to 9: single-phase and three-phase. Two coils on one magnetic circuit.
- **IV. Electromechanical Energy Converters Basics**, weeks 10 to 12: what happens when a part of the magnetic circuit can move. This gives force and torque, and with them the DC machine.
- **V. Power Electronics**, weeks 13 and 14: changing the form of the voltage with switches and diodes.

## 9. Scope of EE361 (and 362)
**Motor and generator.** The same machine works in both directions. As a motor it takes 240 V and 5 A, which is 1.2 kW, and lifts a weight of 1000 N at 1 m/s, which is 1 kW. The rest becomes heat. As a generator it is driven by the falling weight. 1 kW goes in and 0.8 kW comes out at the lamp. Look at the current: its direction changes, the polarity of the voltage does not.

**Transformer.** It changes electrical energy into electrical energy at another voltage. Nothing moves, so it is not an electromechanical converter. It is in the course because its physics, coils coupled by flux in an iron core, is the physics of machines without the motion. The frequency stays the same.

**Power electronics.** Four switches connect the load to the source in one direction or the other. The thin line is the voltage at the load, the thick line its mean value: a sine of 25 Hz made from a DC source. A converter can change voltage and frequency, and it can also make DC. It is called static conversion because nothing moves here either.

The widths of the arrows are to scale. EE362 continues with AC machines: synchronous and induction.

## 10. Electric Motors
**Click 1.** Count: the fan of the projector, the fans of laptops, hard disks, the ventilation, motorised blinds, a watch. There are usually more motors than people in the room.

**Click 2 and 3.** The motor in the picture is about 1 cm long. It is a small DC motor with an unbalanced weight on its shaft. When it turns, the weight pulls the housing around with it, and the phone vibrates. Newer phones often use a linear actuator instead, a mass on a spring driven by a coil.

## 11. Electric Machines
The same principles work at megawatt size. In a podded ship drive the motor sits in the housing under the hull, directly on the propeller shaft. The whole pod can turn about its vertical axis, so it replaces the rudder, the long shaft and the gearbox. The people in the photo give the scale.

Large electric ship drives use induction or synchronous motors. Permanent magnet synchronous motors are common in pods because they are smaller for the same torque and have low rotor losses, which eases cooling inside the narrow housing.

## 12. Very Big
In a direct-drive wind turbine the generator turns at the speed of the blades, only a few turns per minute, without a gearbox. Power is torque times speed:

$$P = T\,\omega$$

With such a low speed, 7.5 MW needs an enormous torque. The torque of a machine grows with its rotor volume, about with $D^2 L$, so a large diameter is the way to get it. That is why the machine looks like a big, thin ring.

The slide calls it a synchronous motor in brackets. In the turbine it works as a synchronous **generator**.

## 13. Very Very Big: 700 MW Synchronous Generator
Water turbines turn slowly, so the generator needs many poles to give the grid frequency: $n = 120 f / p$. At 91 rpm and 50 Hz,

$$p = \frac{120 \cdot 50}{91} \approx 66 \text{ poles}$$

Sixty-six poles need a large circumference, hence the 16 m diameter. The rim of a 16 m rotor at 91 rpm moves at $\pi D n / 60 \approx 76$ m/s, about 270 km/h. The people standing in the stator bore show how large it is.

## 14. Electric System of Turkey
Keep two quantities apart: capacity and consumption in GW are **power**, the annual generation in TWh is **energy**.

- **Capacity 127 GW** is what all plants could give together. The peak demand is only 55 GW, because sun, wind and water are not always available. A kettle takes about 2 kW, and 55 GW / 2 kW = 27.5 million kettles.
- **363 TWh per year** is an average power of 363 000 GWh / 8760 h = 41 GW, a third of the capacity.
- **3900 kWh per person per year** is an average of 445 W for each person, day and night.

363 TWh divided by 3900 kWh gives 93 million people, more than the population. Generation is larger than consumption: lines and transformers lose a part, and power plants use some themselves.

The bars put the three powers beside each other. The average is the only one that contains the energy: 363 TWh spread evenly over the 8760 hours of a year.

## 15. Per Capita Consumption: 3900 kWh/year
Electricity use per person follows income and industry, but also climate and what a country heats with. The link compares several countries and explains their curves. Look for sudden changes: a war, a crisis or a new industry shows up at once in the electricity data.

## 16. Per Capita Consumption: 3900 kWh/year
The chart follows Turkey, the world average, Germany, South Korea, Greece and Syria. Read the slopes as well as the levels. South Korea shows how fast an industrialising country grows. Rich countries level off, because appliances become more efficient and heavy industry moves away. Syria shows what war does to an electric system.

Add or remove countries with the button on the chart.

## 17. Difference between Power and Energy?
Power is how fast energy flows; energy is the total that has flowed. Power is the slope of energy, and energy is the area under the power curve. Think of speed and distance.

One watt for one second is one joule. That is too small for daily use, so electricity is sold in kilowatt-hours:

$$1\ \text{kWh} = 1000\ \text{W} \cdot 3600\ \text{s} = 3.6\ \text{MJ}$$

The usual mistake is to write kW when kWh is meant, or to say "kW per hour". A 2 kW heater uses 2 kWh in one hour, not 2 kW per hour.

The figure shows an example hour in a kitchen. The base load is 0.15 kW, the kettle adds 2 kW for 4 minutes and the oven 1.5 kW for 24 minutes. The areas are $0.15$, $2 \cdot \tfrac{4}{60} = 0.13$ and $1.5 \cdot \tfrac{24}{60} = 0.60$ kWh, together 0.88 kWh. The kettle has the highest power, but the oven uses more energy. The lower curve is steep where the power is high.

## 18. DC Circuit: Power and Energy
A DC source feeds a heater of 24 Ω. At 120 V the current is 5 A and the power is

$$P = VI = 120 \cdot 5 = 600\ \text{W}$$

**Click 1.** Put Ohm's law into $VI$ and you get two other forms, $I^2R$ and $V^2/R$. All three give the same number. The line below the figure shows it for every position of the sliders. Move the voltage to 240 V: the current doubles too, so the power is four times as large, 2400 W.

**Click 2.** The lower graph records the power for one hour. The coloured area is the energy. When the power is constant the area is a rectangle, $W = P \cdot t$. In the recording 2.4 kW for 8 minutes give $2.4 \cdot \tfrac{8}{60} = 0.32$ kWh. The 600 W before and after need 32 minutes for the same energy.

$P = I^2R$ is the form for wires, because there you know the current. $P = V^2/R$ is the form for devices at the grid, because there you know the voltage.

## 19. Cost of Energy
**Click 1.** A kettle takes about 2 kW. In one minute it uses

$$W = 2\ \text{kW} \cdot \tfrac{1}{60}\ \text{h} = 0.033\ \text{kWh} = 120\ \text{kJ}$$

Multiply by the price of one kWh on your bill: the cost is one thirtieth of that price. Energy is cheap compared with the work it does, as the next slides show.

**Click 2.** The bills show the price over several years. Compare the price per kWh, not the total, and note that distribution charges and taxes come on top of the energy itself.

## 20. Electricity vs Human Force
In the film, slaves push a mill wheel in a circle. This is what doing work with muscles means: torque at the bar times slow rotation. How much power does one person give?

A healthy person can keep up about 75 W. To replace a 2 kW kettle for one minute this person would work 2000 / 74.5 = 27 minutes, without counting any loss. Even Usain Bolt's peak of 2.6 kW would run the kettle only for the moment he can hold it. This is why electric motors changed the world.

## 21. How much energy in a lunch?
Food energy is given in kilocalories; 1 kcal = 4.184 kJ. For this lunch:

$$850\ \text{kcal} \cdot 4.184\ \tfrac{\text{kJ}}{\text{kcal}} = 3.56\ \text{MJ} \approx 1\ \text{kWh}$$

One full meal holds as much energy as a kettle uses in half an hour. The body turns only about a quarter of it into mechanical work; the rest becomes heat.

## 22. Both of them stores 1 kWh of energy
A car battery of 12 V and 80 Ah stores

$$W = 12\ \text{V} \cdot 80\ \text{Ah} = 960\ \text{Wh} \approx 1\ \text{kWh}$$

the same as the lunch. The battery weighs around 20 kg, the lunch less than 1 kg. Chemical energy in food and fuel is far more concentrated than in batteries, which is the main difficulty of electric vehicles and aircraft.

Ampere-hours are charge, not energy. You must multiply by the voltage to compare two batteries.

## 23. Electricity vs Human Force
One kettle minute is 120 kJ. Lifting a mass needs $W = m g h$, so with 120 kJ you can lift

$$m = \frac{120\,000}{9.81 \cdot 1} \approx 12\,200\ \text{kg}$$

by one metre: twelve tonnes. Put differently, it lifts a 100 kg weight by 122 m. In the video a trained cyclist tries to toast bread with a generator. A toaster needs several hundred watts, near the limit of an athlete, and only for a short time.

## 24. Sources of Energy (Turkey, for 2025)
The shares are of the energy generated in 2025. Hydropower gave 15 %, less than its usual 20 %, because it follows the rain: the plants are the same every year, the water is not.

Water with height $h$ and flow $Q$ gives $P = \eta\,\rho\,g\,Q\,h$. A dam also stores energy. Its turbines start within minutes, so hydro plants are valuable for following the demand, apart from the energy they give.

## 25. Sources of Energy (Turkey)
Coal is the largest source with 34 %. The coal boils water, the steam drives a turbine, and the turbine turns a synchronous generator. Only 35 to 45 % of the heat becomes electricity, the rest leaves through the condenser and the stack.

Coal plants need hours to start, so they run steadily and leave the fast changes to others. They also give the most CO₂ per kWh of all sources in this list.

## 26. Sources of Energy (Turkey)
Natural gas gave 23 %. In a combined cycle plant the gas first drives a gas turbine, and its hot exhaust makes steam for a second turbine. The efficiency reaches about 60 %, much better than coal, and the plant can change its output quickly.

The weak point is the fuel: most of the gas is imported, so the price of electricity follows the price of gas.

## 27. Sources of Energy (Turkey)
Wind gave 11 %. The power of the wind through a rotor is

$$P = \tfrac{1}{2}\,\rho\,A\,C_p\,v^3$$

It grows with the **cube** of the wind speed: twice the wind gives eight times the power. This explains why the site matters more than anything else, and why the output changes so much. The link shows the wind generation at this moment.

## 28. Sources of Energy (Turkey)
Solar gave 10 %, and its share grows fastest. The Karapınar plant in Konya has 1350 MW. That is its peak power, at full sun. Over a year a solar plant in Turkey gives roughly a fifth of what it would give at full power all the time, because of nights, clouds and low sun.

Solar panels give direct current. Inverters turn it into alternating current for the grid; there is no rotating machine at all.

## 29. Sources of Energy (Turkey)
The solar potential of a place is the energy that the sun brings to each square metre in a year, in kWh/m². In Turkey it increases from the Black Sea coast towards the south. The Mediterranean mountains and the southeast of Anatolia are the best regions, the northern coast is the weakest.

Panels lose some output when they are hot, so a cool, sunny plateau such as Konya is a very good place.

## 30. Solar Energy Potential of Europe
The colours give the energy that 1 kW of installed panels produces in one year, in kWh per kWp. The scale runs from about 800 to 1900. Germany lies around 1000, the south of Turkey and Spain far above 1500.

The same panel therefore gives about one and a half times the energy in southern Turkey. Germany still built large solar capacity, which shows that policy and price count as much as sunshine.

## 31. Electricity Production is Variable
The chart covers eight days in September 2026, with the production of each hour stacked by source. The output swings between about 25 and 48 GWh per hour. A maximum comes every evening, and the lowest value is on Sunday 27 September, when factories and offices are closed.

Grids store almost no energy, so generation must equal consumption at every moment. The layers show who follows the demand: some change little during the day, others rise steeply for the evening peak.

## 32. Electricity Price is not Constant
The wholesale market sets a price for every hour. Within one week it moves between about 200 and 4500 TL/MWh. It is high in the evening, when demand peaks and expensive plants must run, and almost zero around noon on Sunday, when demand is low and sun and wind are plentiful.

For scale, 2500 TL/MWh is 2.5 TL/kWh. An hourly price rewards everyone who can move consumption or store energy: batteries, pumped hydro, electric vehicles.

## 33. How to Transmit Electricity?
Electricity is made where the water, the fuel or the wind is, and used where the people are. The drawing shows the three parts of the system: generation on the left, transmission in the middle, the consumers on the right. The article follows the electricity of New York along this way.

## 34. How to Transmit Electricity?
Follow the power from left to right.

1. The generator gives a medium voltage, some 10 to 20 kV. Its insulation does not allow much more.
2. The step-up transformer raises it to 154 or 400 kV for the long way.
3. Near the consumers a step-down transformer lowers it again: medium voltage for industry, low voltage for homes.

Every transformer keeps the power nearly constant, so raising the voltage lowers the current in the same ratio. The drawing still says 220 V for homes; the standard is 230 V today.

## 35. How to Transmit Electricity?
The Turkish transmission system has two main levels: 400 kV for the long distances and 154 kV for the regions. The slide lists 16 324 km of 400 kV and 33 203 km of 154 kV overhead line, about 50 000 km in total, and 648 transformer stations.

Overhead lines dominate and cables are only 220 km. A cable has a large capacitance, and at high voltage its charging current uses up much of its capacity over long distances. Cables are also much more expensive.

## 36. Power Transformers
This transformer carries 250 MVA at 330 kV. The current on that side is

$$I = \frac{S}{\sqrt{3}\,V} = \frac{250 \cdot 10^6}{\sqrt{3} \cdot 330 \cdot 10^3} = 437\ \text{A}$$

The three tall bushings lead the high voltage through the tank wall. The tank is full of oil, which insulates the windings and carries the heat to the radiators; the cylinder on top takes the oil when it expands.

Transformers of this size weigh hundreds of tonnes, so read the 24 tonnes on the slide with care.

## 37. Why do we need transformers?
In the first years every company put up its own wires for telegraph, telephone, light and power. Without transformers each voltage needed its own set of lines, and power could not travel far: the first Edison system supplied customers within about a mile of the station.

With transformers one high voltage line can carry the power for a whole city, and each street changes it to the voltage it needs.

## 38. War of Currents
In the 1880s two systems competed. Thomas Edison built direct current networks. George Westinghouse built alternating current networks, with transformers and with the induction motor of Nikola Tesla. AC won, because it could be transformed and so carried over long distances.

The rock band AC/DC took its name from the label on a sewing machine.

## 39. War of Currents
During the War of Currents, Edison's side showed the danger of AC by killing animals with it in public. The elephant in the picture, Topsy, was killed at Coney Island in 1903. That was about ten years after the contest had been decided, and Edison was no longer in charge of the electric company; a film company with his name recorded it. The story is widely told as on the slide, but historians do not accept that link.

Both kinds of current are dangerous at high voltage. Around 50 Hz the heart is especially sensitive to AC.

## 40. Direct-Current Grid
**Click 1.** A transformer needs a changing flux: $v_2 = N_2\,d\Phi/dt$. In the figure the switch closes at 5 ms and puts 100 V DC on the first winding. While the flux grows, the second winding gives a short pulse and the lamp flashes. Then the flux is constant and $v_2 = 0$, although $v_1$ is still there. The first winding is now almost a short circuit, because only the resistance of its wire limits the current.

Choose AC. The flux never stops changing. With 2 : 1 turns the second winding gives half the voltage all the time. The flux is largest where the voltage is zero, because the voltage is its slope. The curves are calculated for a linear core. The time constant $L/R$ is 8 ms on DC; on AC the resistance is neglected.

**Click 2 and 3.** Without a transformer the generator, the line and the lamp all work at the same low voltage. The current is large, and the loss $I^2 R$ grows with its square. The next slide calculates an example.

**Click 4.** Power electronics can now change DC voltages. High voltage DC is used for very long lines, for sea cables and between grids that do not run in step, because DC needs no charging current and no common frequency.

## 41. Example: A DC Line
This is about the size of a street in the time of Edison: 100 lamps of 0.5 A at 110 V. The current goes out through one wire and comes back through the other, so both resistances count.

**Click 1.** Each wire takes $0.1 \cdot 50 = 5$ V. The source must give $110 + 10 = 120$ V. This is Kirchhoff's voltage law around the loop.

**Click 2.** The lamps get $110 \cdot 50 = 5500$ W. The wires become warm with $I^2R = 2500 \cdot 0.2 = 500$ W. Check with the source: $120 \cdot 50 = 6000$ W.

**Click 3.** The efficiency is the useful power divided by the power of the source. In the figure the height of the bands is to scale.

**Click 4.** Energy is power times time: $5.5 \cdot 5 = 27.5$ kWh and $0.5 \cdot 5 = 2.5$ kWh. The customer pays for the first, the company must also produce the second.

**Click 5.** With the same wires and ten times the distance the resistance is 2 Ω. The loss is $50^2 \cdot 2 = 5$ kW, almost as much as the lamps use, and the source would need 210 V. This is why a DC grid at 110 V could only reach about one or two kilometres from the power station.

## 42. Alternating-Current Grid
For a given power, $I = P/(\sqrt{3}\,V)$: ten times the voltage needs a tenth of the current. The loss $3 I^2 R$ then falls to one hundredth with the same wire. You can also keep the loss and use a wire with one hundredth of the cross-section; the next slide shows this.

The figure sends 10 MW to a city over the same line, 5 Ω per phase, about 27 km of 150 mm² aluminium. At 15.4 kV the current is 375 A and the loss $3 \cdot 375^2 \cdot 5 = 2.1$ MW, so the plant must send 12.1 MW. At 154 kV it is 37.5 A and 21 kW. The bars below compare all four voltages. Double the power of the city: the current doubles, the loss becomes four times as large, and its share of the power doubles.

**Click 4.** A large transformer loses less than 1 % of its power. Two of them, one at each end, cost far less than what the line saves. The figure shows only the loss of the line. The upper limit comes from the insulation: higher voltage needs taller towers and longer insulators.

**Click 5.** Put the current into the loss, and the factor 3 cancels:

$$P_{loss} = 3\left(\frac{P}{\sqrt3\,V}\right)^2 R = \frac{P^2 R}{V^2}$$

Assumptions: unity power factor, and $V$ is the line voltage at the city. The factor $\sqrt 3$ comes with the lecture on three-phase systems.

## 43. Why high voltage? Live
The page sends the power $P$ over a three-phase aluminium line and allows 5 % loss. It then calculates how thick each conductor must be:

$$A = \frac{3 I^2 \rho L}{0.05\,P}, \qquad I = \frac{P}{\sqrt{3}\,V} \quad\Rightarrow\quad A \propto \frac{P L}{V^2}$$

Take 10 MW over 50 km. At 34.5 kV a conductor of 237 mm² is enough. At 0.4 kV it would need 1.76 m², a bar one and a half metres thick. At 154 kV 12 mm² would do.

Now raise the power to 100 MW and find the lowest voltage that still gives a normal conductor of a few hundred mm². Real high voltage lines use thicker wires than this calculation asks for, because of mechanical strength and because a thin wire at high voltage makes corona.

## 44. Alternating-Current Grid
This is the same map as before, now with the reason behind it: a national grid of this size is possible because transformers let each part run at its best voltage. The dense lines around İstanbul and İzmir show the consumers; the long lines from the east bring the hydropower of the Euphrates and Tigris.

## 45. Centralized Grid Control
Someone has to keep generation equal to consumption every second. If consumption is higher, the generators slow down and the frequency falls below 50 Hz; if it is lower, the frequency rises. The operators watch frequency, voltages and line loads on the wall, and tell plants to change their output.

The first reaction is automatic, by the speed governors of the generators. The control room corrects the slower changes and plans the next hours.

## 46. Today's Electric Grid
In the classic grid, power flows one way: from a few large plants over the transmission network to many consumers. The consumers only draw power, and control is in the centre. Planning is simple, but the loss of one big plant or line affects many people.

## 47. Tomorrow's Electric Grid
In the grid of the future many consumers also produce. The house in the drawing has solar panels, a battery, an electric vehicle and a smart meter. Power flows both ways, and thousands of small sources must work together.

This needs power electronics at every connection, and communication and control between them. The links describe two ideas: blockchain for trading energy between neighbours, and machine learning for forecasting and control.

## 48. Any Questions?
The slides stay available at keysan.me/ee361. To test yourself, answer these: What is the difference between kW and kWh? Why does ten times the voltage reduce the line loss to one hundredth? Why does a transformer not work with DC?
