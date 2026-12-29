## 2. Thermal Design in Power Electronics
Click 1 asks why heat matters. A converter turns a few percent of its power into heat. That heat must leave through the surface, and the size of the surface decides the size of the converter.

Click 2 gives the usual measure, **power density** in kW per litre. The bars compare three laptop chargers of nearly the same power: 312 g, 193 g and 145 g. The lightest one delivers 0.45 W per gram, twice as much as the heaviest. It can only be this small because it loses less: a smaller box has less surface, so the same loss would make it hotter. Efficiency and thermal design together set the power density.

## 3. Survivability
Every semiconductor has a **maximum junction temperature** $T_{j,max}$ in its datasheet, typically 150 °C or 175 °C for silicon. The junction is the active region inside the chip, not the case you can touch.

Above the limit the leakage current grows, the voltage blocking capability is no longer guaranteed, and solder and bond wires age quickly. A device can fail in milliseconds. The case may still feel only warm, because there is a thermal resistance between junction and case. Calculate $T_j$; do not judge it with your finger.

## 4. Expected Life
The electrolyte in an aluminium electrolytic capacitor slowly evaporates through the seal, and heat speeds this up. The rule of thumb: life halves for every 10 °C of extra temperature.

$$L = L_0 \cdot 2^{(T_0 - T)/10}$$

Example: a capacitor rated for 2000 h at 105 °C lasts about $2000 \cdot 2^{4} = 32\,000$ h at 65 °C, which is 3.7 years of continuous operation. In the graph each line is a different rated life; move down in temperature and the life grows quickly.

The lesson: even if the transistor survives, a hot capacitor next to it decides the life of the product. Keep electrolytics away from heat sinks.

## 5. Copper Losses propto Resistance
Resistance rises with temperature, so the loss $I^2R$ rises too, and this heats the part further. The two problems cannot be solved separately.

- **Copper:** 100 °C more gives $1 + 0.00386 \cdot 100 = 1.39$, so 39 % more resistance and 39 % more loss at the same current.
- **MOSFET:** $R_{DS(on)}$ at 125 °C is 1.5 to 2 times the 25 °C value on the front page of the datasheet. Always use the hot value.

**Does the loop converge?** Yes, as long as one extra degree creates less extra heat than the cooling can remove for one degree: $\dfrac{dP}{dT} \cdot R_{th} < 1$. If not, the temperature runs away until the part fails. In practice you iterate: guess $T_j$, find the loss, calculate $T_j$ again. Three or four rounds are usually enough.

**The graph** compares the two. Copper follows the straight line of the formula. The MOSFET rises faster, because the electrons in hot silicon are slowed down more by the vibrating crystal. The curve is $(T/T_{25})^{2.3}$ with absolute temperatures, a typical fit for silicon MOSFETs.

## 6. Does the Loop Converge?
The red curve is the loss of a MOSFET with 50 mΩ at 25 °C and a constant 20 A. The blue line is the heat that the cooling carries away at each junction temperature. Its slope is $1/R_{th}$, and it starts at the ambient temperature.

**Where they cross,** the temperature is steady. To the left the device makes more heat than the cooling removes and warms up. To the right it cools down.

**Click 2, the condition.** Assume a disturbance of $\delta T$. The loss rises by $\dfrac{dP}{dT}\,\delta T$, and this extra loss heats the junction by $R_{th}\,\dfrac{dP}{dT}\,\delta T$. If that is less than $\delta T$, the disturbance dies out. In the graph it means that the blue line is steeper than the red curve. At 86 °C the product is 0.30.

**Click 3.** Calculated with the 25 °C resistance the loss would be 20 W and $T_j = 70$ °C. The real point is 86 °C with 31 W. The iteration 25, 70, 81, 85, 86 °C gets there in four rounds.

With 3 K/W the grey line stays below the red curve, so there is no operating point and the device destroys itself. In this example the crossing disappears at 2.9 K/W, while 150 °C is already reached at 2.5 K/W. The two limits are close together, so a design near the temperature limit has little margin against runaway. The current is assumed constant, and switching loss is left out.

## 7. Methods for Thermal Analysis
There are four ways to find a temperature, from the hardest to the easiest.

- **Experimental:** build it and measure with thermocouples or a thermal camera. Most reliable, but late and expensive.
- **CFD:** solves the air flow and the heat together. Needed when the flow is complicated.
- **FEA:** solves heat conduction in solids. You supply the convection coefficient at the surfaces.
- **Lumped parameters:** a network of a few thermal resistances. You can do it by hand.

This lecture uses the lumped model. It gives a good first answer in minutes, and it tells you which part of the path limits you.

## 8. Thermal CFD
CFD divides the space into many small cells and solves mass, momentum and energy balance in each of them. The lines are the paths of the air, the colours are temperature. Hot air rises above the heat sink, and cold air is drawn in from the sides between the fins.

You learn things that a single thermal resistance hides: which fins get no fresh air and where the flow separates. The price is computing time and careful meshing. Use it to refine a design, not to start one.

## 9. Thermal FEA
Finite element analysis solves heat conduction in the solid parts, here a circuit board with its components. The scale on the right gives the temperature. The large red component is the main heat source, and it warms its neighbours through the copper and the board.

"No air-flow" is the difference from CFD: the movement of the air is not calculated. You enter a heat transfer coefficient at the surfaces instead, so the result is only as good as that number.

## 10. Thermal Lumped Parameter Network
Four devices sit on one heat sink. Each device has its own resistances from die to case ($R_{jc}$) and through the thermal interface material ($R_{cs}$). The heat sink to ambient resistance $R_{sa}$ is **shared**: the heat of all four devices flows through it.

$$T_s = T_a + R_{sa}\,(P_1+P_2+P_3+P_4)$$

A common mistake is to calculate each device with its own power only. If one device loses more, all the others get hotter too. The model also assumes that the heat sink has one uniform temperature, which is good for a thick base and poor for a thin, large one.

## 11. Basics of Heat Transfer
The fire shows the three ways heat travels.

- **Conduction:** through a solid, without movement of material. The metal rod gets hot at the other end.
- **Convection:** carried by a moving fluid. Hot air rises and warms the hands above the fire.
- **Radiation:** electromagnetic waves. The hands at the side get warm although the hot air goes up; no medium is needed.

In a converter, conduction brings the heat from the chip to the heat sink surface. Convection and radiation then take it to the surroundings.

## 12. Lumped Thermal Network
Heat flow follows the same equations as electric current, so you can use everything you know about circuits.

| Thermal | Electrical |
|---|---|
| temperature $T$ (K) | voltage |
| heat flow $P$ (W) | current |
| $R_{th}$ (K/W) | resistance |
| $C_{th}$ (J/K) | capacitance |

$\Delta T = P\,R_{th}$ is Ohm's law. The loss is a **current source**, because the device produces its loss whatever the temperature is (to first order). The ambient is a voltage source, usually drawn as the reference node.

One difference: the "current" here is already a power. Never multiply $T$ and $P$ to get power.

**The figure** shows the smallest possible model. The body receives the heat $P$, stores some of it in its mass, and gives the rest to the ambient. Below is the same as a circuit. The balance at the node is Kirchhoff's current law:

$$P = C_{th}\,\frac{dT}{dt} + \frac{T - T_a}{R_{th}}$$

In steady state $dT/dt = 0$ and only the resistance remains.

## 13. Thermal Conductivity
Pour hot tea into a steel cup and you cannot hold it. The metal wall is thin and conducts well, so its outside is almost as hot as the tea. The thermal resistance of the wall is tiny, and all the temperature difference appears between the wall and your hand.

## 14. Thermal Conductivity
The same tea in a foam cup is easy to hold. Foam is mostly trapped air, which conducts heat very badly. Nearly the whole temperature difference drops across the wall, so the outside stays cool and the tea stays warm.

A heat sink should behave like the metal cup, a house wall like the foam cup.

## 15. Thermal Resistance
This is the basic element of the thermal network. A heat flow $P$ in watts passes from the hot side to the cold side and causes a temperature difference:

$$T_{winding} - T_{ambient} = P \cdot R_{th}$$

The unit is °C/W or K/W; for a difference both are the same. Example: a winding with 10 W of loss and $R_{th} = 5$ K/W runs 50 K above ambient. At 40 °C ambient it reaches 90 °C.

## 16. Thermal Resistance
The formula is the same as for a wire, $R = \dfrac{l}{\sigma A}$, with the electrical conductivity replaced by the thermal conductivity $k$ in W/(m·K).

- $l$ is the length **in the direction of the heat flow**, for a pad its thickness.
- $A$ is the area the heat passes through.

Example: a 0.1 mm insulating sheet with $k = 0.5$ W/(m·K) under a package of 2.5 cm² has $R = \dfrac{10^{-4}}{0.5 \cdot 2.5 \cdot 10^{-4}} = 0.8$ K/W. A 1 cm aluminium path of the same area has only 0.2 K/W, although it is 100 times longer. Thin layers of poor material matter more than thick metal.

**Click 2, where the formula comes from.** Fourier's law says that the heat flow per area is $k$ times the temperature gradient. In a bar with insulated sides the same $P$ passes through every cross-section, so the gradient is constant and equals $(T_2-T_1)/l$. Divide the temperature difference by $P$ and you get $R = l/(kA)$.

## 17. Thermal Conductivity of Some Materials
Guess each value before you click. Non-metals conduct heat mainly by vibrations of their atoms, so ordered, dense materials conduct better.

- Ice conducts almost four times better than liquid water, because the molecules sit in a crystal.
- Wood and asbestos contain a lot of trapped air and insulate well.
- Still air has only about 0.026 W/(m·K), far below everything in this list. That is why a thin air gap under a package is so harmful.

The last click also shows all values on a logarithmic scale, with still air for comparison. Each vertical line is a factor of 10.

## 18. Thermal Conductivity of Metals
In metals the free electrons carry the heat as well as the current, so good electrical conductors are good thermal conductors.

- **Copper** is twice as good as aluminium, but about three times heavier and more expensive. Heat sinks are therefore mostly aluminium, sometimes with a copper base that spreads the heat.
- **Iron** conducts five times worse than copper. A steel screw or case is a poor heat path.
- **Epoxy** (0.35) is about 1000 times worse than copper. The plastic body of a package blocks heat; the way out is through its metal tab. FR4 circuit board is similar, so boards use copper planes and vias.

The chart of the last click puts both lists together: this slide in orange, the previous one in blue. From copper to still air it is a factor of 15 000. In a thermal path the poor layers decide, as the slide after next shows.

## 19. Conduction Heat Loss
This is Ohm's law for heat. The temperature difference drives the heat flow, and the thermal resistance limits it.

Turned around it answers two design questions. How much can I dissipate for an allowed temperature rise? $P = \Delta T / R$. How hot does it get for a given loss? $\Delta T = P R$. With $\Delta T = 100$ K and $R = 2$ K/W you can remove 50 W.

**The figure:** inside the bar the temperature falls along a straight line. Its slope is $-P/(kA)$: more heat, a poorer material or a smaller area make it steeper. Over the length $l$ this adds up to $\Delta T = P\,l/(kA) = P R$.

## 20. Conduction: Layers in Series
The cut shows what lies between the chip of a TO-247 and the heat sink. The thicknesses are not to scale. The numbers follow from $R = l/(kA)$ for a chip of 40 mm² and a package area of 2.5 cm²:

| Layer | $k$ in W/(m·K) | $R$ in K/W |
|---|---|---|
| silicon, 0.12 mm | 110 (hot) | 0.03 |
| solder, 0.05 mm | 50 | 0.03 |
| copper, 2 mm | 390 | 0.08 |
| grease, 0.05 mm | 2 | 0.10 |
| mica, 0.1 mm | 0.5 | 0.80 |

**Heat spreads.** In the copper the heat flows outwards as well as down. The usual estimate is an angle of 45°, so a square of edge $a$ grows to $a + 2l$. This gives $R = \dfrac{l}{k\,a\,(a+2l)}$, about 40 % less than without spreading. The thick copper is there for this reason: it offers the poor layers below a larger area.

**Click 1:** the thinnest layers matter most, because their material is poor. The copper is 20 times thicker than the mica and has a tenth of its resistance.

The first three layers add up to 0.13 K/W. A datasheet gives more, for example 0.32 K/W for the IGBT of the design exercise, because it guarantees a maximum that includes voids in the solder and tolerances. The table also assumes that the heat reaches the whole package area in grease and mica, which is optimistic.

## 21. Convection
At the surface of the heat sink the solid meets a fluid. A thin layer of fluid sticks to the surface and conducts the heat; then the moving fluid carries it away and brings fresh, cool fluid. Faster flow makes the sticking layer thinner, so more heat passes.

Convection is usually the largest resistance of the whole path, which is why heat sinks have so much surface.

**The figure** is the exact solution for laminar flow along a flat plate. The blue arrows are the air speed. At the surface it is zero; far away it is $v$. The red shade is the temperature. The dashed line is the edge of the slow layer. The layer grows with the square root of the distance, so the front edge of a fin is cooled best and the far end worst. This is one reason why several short fins cool better than one long fin.

## 22. Convection
The result depends on the shape, the direction, the speed and the temperature of the fluid, so there is no simple exact formula. Engineers use measured correlations or simulation.

- **Natural convection:** the hot air expands, becomes lighter and rises by itself. Silent and reliable, but weak. It needs vertical channels.
- **Forced convection:** a fan or pump moves the fluid. Several times to ten times better, but it adds noise, power, dust and a part that can fail.

**Left in the figure:** cool air enters at the bottom and leaves warm at the top, driven only by its buoyancy. The fins must stand vertically. **Right:** the fan pushes the air through the channels, so the direction of gravity does not matter.

## 23. Types of Flow
- **Laminar flow:** the layers of fluid slide over each other without mixing. Heat has to cross them by conduction, which is slow in air.
- **Turbulent flow:** eddies mix the fluid. Hot fluid leaves the wall and cold fluid reaches it, so the heat transfer improves.

Turbulence costs more pressure, so the fan works harder. Some heat sinks have cut or wavy fins to disturb the flow on purpose. The **Reynolds number**, the ratio of inertia to friction, tells which kind of flow you get.

**The figure** shows the flow between two fins. Laminar flow in a narrow channel has a parabolic velocity profile. In turbulent flow the eddies exchange fast and slow air, so the mean velocity is nearly the same everywhere, and it changes only in a very thin layer at the wall. Heat has to cross only this thin layer by conduction.

Between fins the flow is usually laminar. With 2 m/s and a gap of 5 mm the hydraulic diameter is 10 mm, and $Re = \dfrac{2 \cdot 0.01}{1.6 \cdot 10^{-5}} = 1250$. Turbulence starts at about 2300.

## 24. Turbulence
The photo shows an offshore wind farm on a humid day. Behind each rotor the pressure drops, the moist air condenses, and the fog makes the wake visible. The turbines further back stand in slow, turbulent air and produce less.

The same thing happens on your board: a part behind a tall component or behind another heat sink stands in its wake. Turbulence is easy to see here, and still very hard to calculate.

## 25. Heisenberg
A short joke before the next quote. The man in the picture is the character Walter White from the series Breaking Bad, who uses the name Heisenberg. The physicist follows on the next slide.

## 26. Heisenberg
Werner Heisenberg was one of the creators of quantum mechanics and is known for the uncertainty principle. Less known: his doctoral work was about the stability of fluid flow, so he knew the turbulence problem well. This is why the next quote is given to him.

## 27. Heisenberg: "I would ask God two questions;
The quote is often told about Heisenberg, though nobody has a reliable source for it. The point is serious: turbulence follows from known equations, but it has no general solution.

For us this means that convection coefficients come from experiments, simulations and rules of thumb. Expect an error of 20 to 30 % in a hand calculation and leave margin for it.

## 28. Convection Thermal Resistance
Newton's law of cooling says $P = h A \,(T_{surface} - T_{fluid})$. Comparing with $\Delta T = P R$ gives

$$R_c = \frac{1}{hA}$$

Only two things reduce it: more **area** (fins) or a larger **h** (fan, liquid, turbulence).

Example: a flat plate of 10 cm × 10 cm, cooled on one side with $h = 7$ W/(m²·K), has $R_c = \dfrac{1}{7 \cdot 0.01} = 14$ K/W. With 5 W it is already 71 K above ambient. This is why a heat sink needs fins.

**The figure** compares this plate with the same plate carrying 10 fins of 30 mm height. Each fin adds two faces of $0.03 \cdot 0.1$ m², together 0.06 m². The area is 7 times larger and the resistance falls from 14 to 2 K/W. This assumes the same $h$ and the same temperature everywhere on the fins. The slide about fin height checks the second assumption.

## 29. h: Convection Heat Transfer Coefficient
$h$ is not a material constant. It describes a situation: surface, fluid, geometry and flow speed together.

The figure shows a fluid that flows along a warm plate. At the wall the fluid stands still, and the layer above it is slow (dashed line). Heat must be conducted through this layer, so a thin warm layer gives a large $h$.

- **Reynolds number:** $Re = vL/\nu$, from speed, length and viscosity. It tells how thin the slow layer is, and whether the flow is laminar or turbulent.
- **Prandtl number:** a property of the fluid. It compares the slow layer with the warm layer. In air both are equal, in oil the warm layer is much thinner.
- **Nusselt number:** convection compared with pure conduction, $Nu = \dfrac{hL}{k}$. For laminar flow $Nu = 0.664\sqrt{Re}\,\sqrt[3]{Pr}$, and then $h = Nu\,k/L$.

Start values: 2 m/s of air along 100 mm gives $h=17$ W/(m²·K). Increase the speed four times: $h$ doubles. Change to water: $h$ is about 200 times larger.

## 30. h: A First Estimate
This is the simplest useful correlation, for air that flows along a flat plate or a fin.

- **Reynolds number:** speed times length divided by the kinematic viscosity, $\nu = 1.6 \cdot 10^{-5}$ m²/s for warm air. Below about $5 \cdot 10^5$ the layer on a plate is laminar.
- **Click 1, Nusselt number:** the factor 0.664 is the mean value over the length $L$, from the exact solution of the boundary layer. For air $Pr = 0.71$.
- **Click 2:** insert $k = 0.026$ W/(m·K): $0.664 \cdot 0.026 \cdot 0.89 / \sqrt{1.6 \cdot 10^{-5}} = 3.9$.

Two results to remember. Twice the air speed gives only $\sqrt2 = 1.41$ times the cooling. And short surfaces have a higher $h$ than long ones, because the slow layer has less length to grow.

**Click 3:** $Re = 2 \cdot 0.1/1.6 \cdot 10^{-5} = 12\,500$ and $h = 3.9\sqrt{20} = 17$. The grey band is natural convection, so a slow fan already doubles the cooling. Below about 0.5 m/s the formula loses its meaning, because natural convection takes over. In narrow channels between fins the two layers meet, and $h$ is different.

## 31. Rules of Thumb
Use these ranges to find out if an idea is possible at all.

- Natural convection in air: 5 to 10 W/(m²·K)
- Forced air: 10 to 300
- Forced liquid: 50 to 20 000

The liquid value also has the unit W/(m²·K); the "L" on the slide should be a K.

Example: remove 100 W with a 60 K rise. You need $hA = 100/60 = 1.67$ W/K. With $h = 7$ that is 0.24 m² of fin surface, about four A4 sheets. With a fan and $h = 50$ it is 0.033 m², about half an A4 sheet.

## 32. How High Should a Fin Be?
More fin area helps only as long as the heat reaches it.

**Where $m$ comes from.** Take a thin slice of the fin with the length $dx$ and the width 1. Conduction brings heat in and carries it on; both faces lose $2h\,\Delta T\,dx$ to the air:

$$k\,t\,\frac{d^2\Delta T}{dx^2} = 2h\,\Delta T$$

The solution with an insulated tip is $\Delta T(x) = \Delta T_{base}\,\dfrac{\cosh m(H-x)}{\cosh mH}$, with $m^2 = 2h/(kt)$. This is the upper graph.

**The efficiency** $\eta$ compares the real heat with that of a fin that has the base temperature everywhere. Integrate $\Delta T(x)$ over the height and you get $\tanh(mH)/(mH)$, the lower graph.

**Numbers** for $k = 200$ W/(m·K) and $t = 1$ mm: with $h = 7$, $m = 8.4$ 1/m and a 30 mm fin has 98 %. With a fan and $h = 50$, $m = 22$ 1/m and the same fin has 87 %, a 100 mm fin only 44 %. So heat sinks for fans have shorter or thicker fins. At $H = 1/m$ the efficiency is 76 %.

## 33. Radiation
A radiant heater warms the people and the floor below it, not the air. The hot tube emits infrared radiation and the reflector above sends it down. This works in large halls and outdoors, where hot air would simply escape.

Radiation needs no medium and grows with the fourth power of the absolute temperature, so a very hot surface radiates strongly.

## 34. Radiant Heaters
The patio heater uses the same idea. The burner heats a metal screen until it glows, and the round reflector sends the radiation down to the people. The cold wind takes away the warm air, but not the radiation. Move behind another person and you feel cold at once: radiation travels in straight lines and can be shaded.

## 35. Reflective Blankets
The rescue blanket works the other way round. A shiny metal film has a very low emissivity, so it radiates very little heat to the cold surroundings, and it reflects the body's own radiation back. It also stops the wind, which reduces convection.

For a heat sink we want the opposite: a surface that radiates well.

## 36. Radiation Heat Loss (Black body radiation)
Every surface emits radiation and absorbs radiation from its surroundings. The difference is the net heat flow per area:

$$q_R = \sigma\,\epsilon\,F\,(T_1^4 - T_2^4)$$

- $\epsilon$ is 1 for an ideal black body, and small for polished metal.
- $F$ is the share of the radiation that really reaches the colder surroundings. Between two fins it is small.
- Temperatures must be in **kelvin**. Using °C here is the usual mistake.

Example: 80 °C is 353 K and 25 °C is 298 K. A black surface gives $5.67 \cdot 10^{-8}\,(353^4 - 298^4) = 433$ W/m².

**The figure** shows this example for a black surface. The hot surface emits 880 W/m², but it also receives 447 W/m² from the room. Only the difference cools it. Multiply it by $\epsilon F$ for a real surface.

## 37. Radiation Heat Transfer
The fourth power does not fit into a linear network. So we divide the heat flow by the temperature difference and get an equivalent coefficient $h_R$, which can be added to the convection coefficient:

$$R_{surface} = \frac{1}{(h_c + h_R)\,A}$$

$h_R$ itself depends on temperature, so calculate it for the expected surface temperature and correct it once. The slide writes the Stefan-Boltzmann constant as $\rho$ here; it is the same constant as $\sigma$ on the previous slide.

**The figure:** the red curve is the radiated heat for $\epsilon = 0.86$. $h_R$ is the slope of the dashed line from the origin to the operating point: $373/55 = 6.8$ W/(m²·K). For a surface only 20 K above ambient it is 5.7, for 100 K it is 8.4.

**Click 4, a short form.** Factor the difference of the fourth powers: $T_1^4 - T_2^4 = (T_1 - T_2)(T_1+T_2)(T_1^2+T_2^2)$. The first factor cancels. For two temperatures that are not far apart, the rest is about $2T_m \cdot 2T_m^2 = 4T_m^3$. With $T_m = 325.5$ K this gives 6.7 instead of 6.8.

## 38. Emissivity of Materials
Most heat sinks are black because they are **anodized**. The process grows a layer of aluminium oxide on the surface, and this layer raises the emissivity from about 0.05 to more than 0.8. The black dye is mostly for appearance: at these temperatures the radiation is infrared, and natural anodized aluminium radiates almost as well as black.

The parts on the photo are small clip-on heat sinks for transistor packages in natural convection, where radiation matters.

## 39. Emissivity of Materials
Both heat sinks in the picture have the same size and the same temperature, 80 °C in a room at 25 °C. The black anodized one radiates 373 W/m², the polished one only 22 W/m². The arrows show this difference.

With a fan, $h_c$ may be 50 W/(m²·K) or more, and the 6 to 7 W/(m²·K) from radiation hardly matters. In natural convection $h_c$ is only 5 to 10, so radiation is of the same size. Use anodized heat sinks when there is no fan.

The values hold for a surface that sees only the room. Neighbouring fins see mostly each other, so a finned heat sink gains less.

## 40. Radiation vs Natural Convection: Numbers
Check the numbers with $h_R = \epsilon\,\sigma\,(T_1^4-T_2^4)/(T_1-T_2)$, with 353 K and 298 K:

- $\epsilon = 0.86$: $h_R = 0.86 \cdot 433/55 = 6.8$ W/(m²·K)
- $\epsilon = 0.05$: $h_R = 0.05 \cdot 433/55 = 0.4$ W/(m²·K)

Against $h_c = 5$ to 10, the black surface gives off 40 to 58 % of its heat by radiation. This holds for a surface with a free view. Neighbouring fins radiate mostly to each other, so only the outer envelope counts, and the share of a real finned heat sink is smaller.

**The bars** add the two coefficients for weak ($h_c = 5$) and good ($h_c = 10$) natural convection. The percentage is the share of radiation. For the polished surface it is only 4 to 7 %.

## 41. Interactive: Heat Sink Explorer
Design an aluminium heat sink and watch $R_{sa}$.

- Increase the **number of fins**. The area grows, but the gaps become narrow and the air cannot flow. $R_{sa}$ has a minimum; for the starting values it is at 13 fins.
- Switch to **Fan**. The best fin count goes up, because the fan pushes air through narrow gaps, and radiation hardly matters any more.
- Under **More**, change **Black anodized** to **Polished** and see how much radiation contributed. The dashed curve shows the heat sink without any radiation.

The page is a first-cut tool with about ±25 % accuracy. The green target of 1.45 K/W belongs to the design exercise later in this lecture.

## 42. Size vs Thermal Performance
An elephant is big, so it produces a lot of heat, but it has little skin compared with its volume. The large, thin ears add area. Blood flows through them, loses heat to the air and returns cooler. Flapping the ears is forced convection.

A heat sink does exactly this: a fluid or metal brings the heat to a large thin surface.

## 43. Who’ll Freeze First? A Puzzle About Size and Staying Warm
Two mice, one small and one large, stand in the cold rain. Both are warm inside. Which one freezes first? Think about how much heat each one has stored, and how much surface it loses it through. The next slides build up the answer.

## 44. Who’ll Freeze First? A Puzzle About Size and Staying Warm
To make the calculation easy, replace the mouse by a cube. The exact shape does not matter: any body that grows with the same proportions follows the same rule. Physicists do this often, and engineers should too.

## 45. Who’ll Freeze First? A Puzzle About Size and Staying Warm
The small cube has side 1, the large one side 2.

| | small | large |
|---|---|---|
| Surface | $6 \cdot 1^2 = 6$ | $6 \cdot 2^2 = 24$ |
| Volume | $1^3 = 1$ | $2^3 = 8$ |
| Surface per volume | 6 | 3 |

The large cube has 4 times the surface but 8 times the volume.

## 46. Who’ll Freeze First? A Puzzle About Size and Staying Warm
Eight small cubes fit into the large one. Each small cube shows six faces to the cold when it stands alone. Inside the large cube only three of its six faces are on the outside.

So the small mouse loses heat twice as fast per gram, and it **freezes first**. Small animals must eat a lot for their size to keep warm. The link leads to the full story about size and metabolism.

## 47. (Heat propto Volume, but Heat Dissipation propto Area)
Heat is produced in the volume, $\propto k^3$, and leaves through the surface, $\propto k^2$. The ratio is the square-cube law. For animals it means that small ones have a problem with cold and big ones with heat, hence the ears.

For machines and converters the same law says: a bigger device of the same design runs hotter.

## 48. What Does It Mean for Power Electronics?
Click 1: scale everything by $k$ at the same loss density. The loss grows with $k^3$, the cooling surface with $k^2$, so $\Delta T \propto k$. Twice the size means twice the temperature rise.

Click 2: this seems to favour small converters. But we make converters small in order to put **more power into less volume**. The loss stays and the surface shrinks, so the heat per area goes up.

Click 3: the best solution is less loss. For 10 kW output:

- 98 %: $10\,000/0.98 - 10\,000 = 204$ W
- 99 %: $10\,000/0.99 - 10\,000 = 101$ W

One percent more efficiency halves the heat sink.

**The graph** shows both cases of the slide. Blue: the same loss density, so $\Delta T \propto k^3/k^2 = k$. Red: the same loss in watts in a smaller box, so $\Delta T \propto 1/k^2$. This is the usual case in design. Half the edge length, which is an eighth of the volume, gives four times the temperature rise. Both curves assume the same $h$.

## 49. Thermal Design in Power Electronics
This is the procedure for the exam and for your project.

1. Choose the devices.
2. Calculate conduction and switching loss.
3. Read $R_{jc}$ from the datasheet, and choose the interface for $R_{cs}$.
4. Calculate the largest allowed $R_{sa}$ for your $T_{j}$ limit and the highest ambient temperature.
5. Pick a heat sink with a smaller $R_{sa}$, with or without a fan.
6. Calculate $T_j$ again. The losses change with temperature, so repeat until the values settle.

The figure does step 6 for a MOSFET of 50 mΩ at 20 A. Round 1 uses the resistance at 25 °C: 20 W, which gives 70 °C. At 70 °C the loss is 28 W, which gives 81 °C. After four rounds the values stay at 86 °C and 30 W. In the graph this is the point where the loss curve meets the cooling line.

Increase $R_{sa}$ to 3 K/W: the two lines do not meet any more, and every round is hotter than the one before. This is thermal runaway. Then go back further, to another heat sink or another device.

## 50. Typical Thermal Circuit
The left side shows a cut through a screw-mounted package, the right side its thermal circuit.

The heat goes from the **die** into the metal case, through the **mica insulator** into the heat sink, and to the air. The metal case is usually connected to the collector or drain, so mica and the shoulder washer keep the screw and heat sink insulated from it.

$$T_J = T_A + P_D\,(\theta_{JC} + \theta_{CS} + \theta_{SA})$$

$\theta$ and $R_{th}$ mean the same. $P_D$ is a current source feeding the junction, and the ambient is the ground node. Each temperature on the left of the network is a real point you can find in the cut.

## 51. Typical Thermal Circuit
The arrows connect each node of the network with its place in the assembly. The hottest point is the die, the last node is the ambient air.

Here the heat sink is split in two resistances: conduction **through** the metal and convection from its surface **to** the ambient. Heat sink datasheets give both together as one value $R_{sa}$. The first part is small for a thick aluminium base, but it matters when a small chip sits on a large, thin plate.

## 52. Typical Thermal Circuit
For changes in time, add heat capacities. Each part stores heat: $C_{th} = m\,c$, mass times specific heat.

Click 1: in steady state the capacitors carry no heat flow and can be left out.

With $\tau = R_{th}C_{th}$ the network has very different speeds: the chip reacts within about a millisecond, the case within a second or so, a large heat sink within many minutes. A short overload therefore heats only the chip. The heat sink does not help, because the heat has not reached it yet. This is why tiny components can fail during a pulse even if their average loss is small.

## 53. Typical Thermal Circuit: Time Constants
The graph is the solution of the circuit on the previous slide for a loss of 50 W that starts at $t = 0$. The time axis is logarithmic and covers seven decades.

**Heat capacity.** One kilogram of aluminium needs 900 J for each degree. A heat sink of 200 g therefore stores 180 J/K. A chip has a few milligrams to tens of milligrams of silicon, so it stores about ten thousand times less.

**Click 3** solves $P = C_{th}\,\dfrac{d\Delta T}{dt} + \dfrac{\Delta T}{R_{th}}$, the same equation as for charging an RC circuit. After one $\tau$ the temperature has 63 % of its final value, after $5\tau$ it is steady. For this heat sink that takes more than 20 minutes, so wait before you read the thermometer in the laboratory.

**Read the red curve in steps.** The first rise is the chip and the copper below it. Between about 1 and 10 s there is a shelf: everything up to the case is steady, but the heat sink is still cold. Then the heat sink warms up and carries the junction with it.

Values: 0.32 K/W from junction to case in three stages (as in the live page later), 0.2 K/W interface, 1.45 K/W and 180 J/K for the heat sink.

## 54. Thermal resistances in series, like a voltage divider
All the heat passes through the three resistances one after the other, so the temperature rises add up. As in a voltage divider, the largest resistance takes the largest share.

- $R_{jc}$: fixed by the device you buy.
- $R_{cs}$: depends on your assembly. Grease gives about 0.1 to 0.2 K/W for a TO-247, an insulating pad much more.
- $R_{sa}$: your design freedom.

Click 2 solves for the heat sink. If the result is negative, no heat sink in the world is enough.

Design for 125 to 150 °C. Datasheet values, losses and air flow are uncertain, and a cooler junction lives longer.

**The staircase** is an example with 50 W and $0.3 + 0.2 + 1.5 = 2.0$ K/W. The total rise is 100 K, and the heat sink takes three quarters of it, because it has three quarters of the resistance. Start at the ambient temperature and climb from right to left.

## 55. Design Exercise
The picture shows an open TO-247 with two chips on one copper base. Open the datasheet of the STGW40H120DF2 and look for the three values with a question mark before you continue.

- **Package:** TO-247 with three leads, IGBT and freewheeling diode in one case.
- **Junction to case:** in the table "Thermal data", 0.32 K/W for the IGBT and 1.3 K/W for the diode. The diode chip is smaller, so its value is higher.
- **Junction to ambient:** 50 K/W. This is for the package alone in free air.

Get used to this table. It is on one of the first pages of every power device datasheet.

## 56. Quick Question
Without a heat sink, all the heat must leave through the small package surface:

$$P = \frac{175 - 25}{50} = 3 \text{ W}$$

This is for the absolute maximum temperature. For $T_j = 125$ °C and 40 °C ambient only 1.7 W remains. A device that can switch kilowatts can dissipate about 2 W on its own.

Our 55 W would need $R_{ja} = 150/55 = 2.7$ K/W, almost 20 times less than the bare package offers. A heat sink is necessary.

## 57. Design Exercise
The drawing shows two chips in one package. Each chip has its own loss, $i \cdot v_{CE}$ for the IGBT and $i \cdot v_F$ for the diode, and its own thermal impedance to the case. From the case on, they share one path through interface and heat sink.

So the two heat flows add up in $Z_{CH}$ and $Z_{HA}$, and each chip heats the other through the common case. If you forget the diode you underestimate the case temperature, and you may miss the hotter of the two chips.

## 58. Design Exercise: Numbers
Work from the junctions inwards.

Click 1 gives the losses and the target. Click 2: both losses pass through the interface, so $T_c - T_s = 55 \cdot 0.2 = 11$ K.

Click 3: each chip sets its own limit for the common case temperature:

- IGBT: $150 - 40 \cdot 0.32 = 137.2$ °C
- Diode: $150 - 15 \cdot 1.3 = 130.5$ °C

The case must satisfy both, so take the **lower** one. The diode has less than half of the loss, but four times the thermal resistance, and it sets the limit.

**The circuit** shows why the two chips cannot be calculated separately. Each has its own resistance to the case, but $R_{cs}$ and $R_{sa}$ carry the sum of both losses.

## 59. Design Exercise: Heat Sink
Continue outwards from the case.

$$T_s \le 130.5 - 55 \cdot 0.2 = 119.5 \text{ °C}, \qquad R_{sa} \le \frac{119.5 - 40}{55} = 1.45 \text{ K/W}$$

Click 2 checks the other chip: $T_j = 130.5 + 12.8 = 143$ °C, below 150 °C.

Click 3: a mica sheet raises $R_{cs}$ to 0.8 K/W. Then $T_s \le 130.5 - 44 = 86.5$ °C and $R_{sa} \le 46.5/55 = 0.85$ K/W. The heat sink has to be about 1.7 times better. The alternative is to leave the heat sink at the collector potential, and insulate the heat sink from the housing.

The circuit now carries the result: 40 °C at the bottom, then up by $55 \cdot 1.45 = 79.5$ K, by 11 K, and by 12.8 K or 19.5 K into the two chips. The diode reaches exactly 150 °C.

## 60. Interactive: Thermal Network Explorer
The page draws the network as a staircase: the height of each node is its temperature, each step is $P \cdot R$. It starts with the design exercise, so you should find 143 °C and 150 °C again.

Try this:

- Change **Grease** to **Mica**: the step at $R_{cs}$ becomes four times higher, and both chips are too hot. Lower $R_{sa}$ until they are at 150 °C again. You need about 0.85 K/W.
- Choose **No heat sink**: the package alone can only dissipate 2.7 W at 40 °C.
- Under **More**, set the ambient to 70 °C. How much smaller must $R_{sa}$ be?
- Put a second device on the same sink. The step at the heat sink doubles.
- Switch on "IGBT loss rises with $T_j$" and increase $R_{sa}$ until the temperature runs away.

## 61. Choose a Heatsink
Heat sinks for small boards are short aluminium extrusions with a flat side for the package and pins or screws for the board. Check these points when you choose one:

- $R_{sa}$ at **your** power and air flow
- a flat area large enough for the package
- mounting: screw or clip
- orientation: fins vertical for natural convection
- height, and the distance to live parts, because the metal may carry the drain potential

The links lead to calculators and mounting guides.

## 62. Choose a Heatsink
A TO-247 needs a contact face of at least 16 mm × 21 mm and a way to press it on. Many heat sinks on the photo use a spring clip. A clip presses on the middle of the package, right above the chip, and it holds its force for years. A screw presses at one end.

The link shows a heat sink made for this package. Read its datasheet for the next slide.

## 63. Choose a Heatsink
Two numbers decide.

- **$R_{sa}$ in natural convection.** It is given for a certain temperature rise, often about 75 K. At a smaller rise the convection is weaker and the resistance higher.
- **$R_{sa}$ against air speed.** The curve falls steeply at first and then flattens. Going from 0 to 2 m/s helps a lot, from 4 to 6 m/s only a little.

Compare them with your requirement, for example 1.45 K/W. If a small heat sink needs 5 m/s to reach it, take a larger one: a quiet and slow fan lives longer.

## 64. Choose a Heatsink: Worked Example
A heat sink datasheet has these two graphs: the temperature rise against the loss in natural convection, and the thermal resistance against the air speed.

**Left graph.** Go up from 55 W. The curve must pass below the black point, 79.5 K. For A it is far above; at 55 W it would be almost 190 K. B reaches 72 K, which is $72/55 = 1.3$ K/W. The curves are bent: at 20 W, B has 1.6 K/W, because a cooler heat sink drives less air. So never read $R_{sa}$ at another loss than your own.

**Right graph.** The curve must be below the dashed line. A needs 5.3 m/s between its fins, which means a loud fan. B is below the line at any speed. With 1 m/s it has 0.9 K/W and would leave room for the mica insulator of the design exercise, which needs 0.85 K/W, at slightly more speed.

The two heat sinks are calculated examples and not products: aluminium, fins of 1.5 mm, 7 fins for A and 11 for B, black anodized, vertical, 40 °C ambient. Usual correlations for channels between plates are used, with radiation from the outer surfaces in the left graph and without it in the right one. Expect an error of about 20 %. The real datasheet decides.

## 65. How to
The three questions of every thermal design:

- **Losses:** conduction loss from the current and $V_{CE(sat)}$ or $R_{DS(on)}$, plus switching loss $\left(E_{on}+E_{off}\right) f_{sw}$, all at the hot temperature.
- **Junction temperature:** ambient plus $P$ times the sum of the resistances. Add the ripple from $Z_{th}$ for pulsed loads.
- **Maximum limit:** turn the formula around. For a given heat sink, $P_{max} = \dfrac{T_{j,max} - T_a}{R_{jc}+R_{cs}+R_{sa}}$, and from this the largest current.

## 66. Tips & Things to consider
A thermal camera shows the surface temperature of a working board. The bright areas are the hot spots. Heat spreads from them through the copper to parts that produce no heat themselves.

So the "ambient" of a component is the air and copper next to it, not the room. Temperature sensors, electrolytic capacitors and references should not stand beside a hot chip.

One warning about cameras: shiny metal has low emissivity and looks cold even when it is hot. Put a piece of matt tape or paint on it before you measure.

## 67. Tips & Things to consider
The air flows from the lower left to the upper right.

**Good:** the tall capacitor and the inductor stand beside the heat sink, and the heat sink gets fresh, fast air.

**Poor:** the capacitor stands directly in front of the heat sink. It blocks the flow, and the heat sink stands in its wake. The capacitor or inductor may also warm the air before it arrives.

Place the parts with the highest loss where the fresh air enters, and keep tall parts out of their air path.

## 68. Tips & Things to consider
The curves show the temperatures of several points under a repeated load. Each load pulse gives a peak, and the whole pattern climbs until it settles after several cycles.

A steady-state calculation with the average loss gives only the final mean value and misses the peaks. The peaks are large for parts with a small heat capacity, such as the chip or a thin wire. Start-up, short circuits, motor acceleration and the 50 Hz variation of the loss in an inverter are typical cases. Use the transient thermal impedance $Z_{th}(t)$ from the datasheet.

## 69. Transient Thermal Impedance
$Z_{th}(t)$ is the temperature rise of the junction above the case, for 1 W, at the time $t$ after the loss has started. It is the step response of the thermal network. After about 1 s all heat capacities are full and $Z_{th}$ has reached $R_{th}$.

**Click 1.** During 1 ms the heat has hardly left the chip, and its heat capacity limits the temperature. The device survives a pulse of a power that would destroy it in continuous operation. Look at the slope: ten times shorter means almost ten times cooler in this range.

**Click 2.** For a pulse train read the curve of your duty cycle. If it is missing, use the approximation. The first term is the mean value of the temperature. The second is the ripple of one pulse on top of it. For very short pulses only $D\,R_{th}$ remains, the flat part at the left. For long pulses each pulse reaches the full $R_{th}$.

Check with the live page that follows: 400 W, $D = 0.25$ and a period of 0.1 s mean $t_p = 25$ ms and $Z_{th}(t_p) = 0.17$. The approximation gives $0.08 + 0.75 \cdot 0.17 = 0.21$ K/W, the exact value is 0.19. It is a little too high, so it is on the safe side.

The curves are calculated for the network of the live page: 0.08, 0.14 and 0.10 K/W with 0.015, 0.15 and 1.4 J/K, the case at constant temperature.

## 70. Pulsed Loss and Junction Temperature, live
The network on the left has three heat capacities: the chip, the copper under it, and the lead frame. The case is held at 80 °C. The numbers are typical of a TO-247 device, with a total resistance of 0.32 K/W.

- Start with 400 W, 25 % and 0.1 s. The average loss is 100 W, so the average is $80 + 100 \cdot 0.32 = 112$ °C. The peak is 157 °C.
- Choose **1 ms**. The heat capacity of the chip smooths the pulses, and the peak is only 115 °C.
- Choose **1 s**. The chip now follows each pulse almost to the value for permanent load, $80 + 400 \cdot 0.32 = 208$ °C, far above the limit.

The average loss is the same in all three cases. The **length of the pulse** decides. The value $Z_{th} = (T_{j,peak} - T_c)/P$ below the graph is what the datasheet curves give for each pulse length and duty cycle.

## 71. Tips & Things to consider
Two equal heat sinks in the same air stream.

**Good:** side by side across the flow. Both receive cool air.

**Poor:** one behind the other. The second one gets air that the first has already heated and slowed down. Its devices run hotter although the heat sinks are identical.

If you have no other choice, put the device with the larger loss in front, or shift the fins of the second heat sink against the first. The heating of the air is easy to estimate: 100 W warms 10 litres per second by about 8 K.

## 72. Tips & Things to consider
In natural convection the warm air has to rise between the fins.

**Good:** vertical fins form chimneys. Cool air enters at the bottom and leaves at the top.

**Poor:** horizontal fins trap the warm air. The air cannot rise through the metal, so the inner fin surfaces do almost nothing.

The same heat sink can lose a large part of its performance when it is mounted the wrong way. Check also that the housing has openings below and above.

## 73. Tips & Things to consider
Datasheet examples use 25 °C, but your product may stand in the sun or in a closed cabinet. Click 2 gives the usual temperature classes: commercial up to 70 °C, industrial up to 85 °C, military up to 125 °C.

Example with $T_j = 125$ °C and a total of 2 K/W:

- 25 °C ambient: 50 W
- 70 °C ambient: 27.5 W
- 85 °C ambient: 20 W

The same hardware can only handle 40 % of the loss in the industrial range. Remember that the ambient inside the box is hotter than outside.

**The graph** is the line $P = (125 - T_a)/2$. It reaches zero at 125 °C: this design cannot be used in the military range at all, because there is no temperature difference left to drive the heat out. It needs devices for a higher $T_j$, or liquid cooling with a colder reference.

## 74. Tips & Things to consider
Two metal surfaces look flat, but under the microscope they are rough. When you press them together they touch only at a few peaks. The rest is filled with air, which conducts about 8000 times worse than aluminium.

On the drawing, $\sigma_{asp}$ is the average height of the roughness and $m_{asp}$ the average slope of the peaks. The rougher the surfaces and the lower the pressure, the larger the contact resistance.

## 75. Tips & Things to consider
A thermal interface material (TIM) replaces the air in the gaps. It conducts perhaps 1 to 5 W/(m·K), which is poor compared with metal but about 100 times better than air.

Numbers for a TO-247 with 2.5 cm² contact and a 50 µm gap: with air $\dfrac{50 \cdot 10^{-6}}{0.026 \cdot 2.5 \cdot 10^{-4}} = 7.7$ K/W; with grease of 2 W/(m·K) it is 0.1 K/W. At 55 W this is the difference between 420 K and 5.5 K.

## 76. Tips & Things to consider
- **Grease and putty:** the lowest resistance, because they fill the gaps in a very thin layer. Messy, and they can dry out or be pumped out by thermal cycling. They do not insulate.
- **Pads, some of them adhesive:** clean and quick, and many insulate electrically. Thicker, so the resistance is higher.
- **Epoxy and potting compounds:** hold the part and conduct heat at the same time, but you cannot remove them.
- Others are phase change materials, mica or ceramic sheets with grease, and graphite foils.

Decide first if you need electrical insulation, then compare the K/W for your package.

**The bars** give $R = t/(kA)$ for 2.5 cm². The assumed conductivities are 2 W/(m·K) for grease, 1.5 for the pad, 0.5 for mica, 25 for alumina with grease on both sides, 1 for the epoxy and 0.026 for air. Green materials insulate electrically. The best insulator here is a ceramic plate: thick, but its conductivity is 50 times that of mica. The air gap is what you get without any material, if the surfaces are 0.05 mm apart.

## 77. Tips & Things to consider
**Too little paste.** The paste fills only the valleys of the lower surface. Air remains above it, and the heat still has to cross the air pockets or squeeze through the few contact points. Temperature and hot spots depend on luck.

## 78. Tips & Things to consider
**The right amount.** The paste fills the valleys completely, and the peaks of the two metals still touch. Most of the heat crosses directly from metal to metal, the rest through a very thin film of paste.

In practice: spread a thin, even film, press the part down and move it a little. A small amount should come out around the edges.

## 79. Tips & Things to consider
**Too much paste.** The two surfaces float on a thick layer and do not touch anywhere. Now all the heat must pass through the paste, which conducts about 100 times worse than aluminium.

The resistance grows with the thickness: a 0.3 mm layer of 2 W/(m·K) paste under a TO-247 has 0.6 K/W instead of 0.1 K/W. At 55 W that costs 27 K. The paste is there to replace air, not metal.

## 80. Tips & Things to consider
The screw presses only on the tab at one end of the package. If you tighten it too much, the tab bends and the other end lifts, just where the chip sits. A wedge of air appears below the chip, and $R_{cs}$ rises sharply. The chip or the plastic can also crack.

- Use the torque from the datasheet and a torque screwdriver.
- Use the washer to spread the force.
- Drill the hole without a burr or a large countersink.
- Or use a clip, which presses above the chip.

## 81. Tips & Things to consider
The photo shows an audio amplifier with a row of transistors on each long heat sink. The heat sink is not one uniform temperature: the devices in the middle have warm neighbours on both sides, those at the ends have only one. With a fan, the devices far from the inlet get warmer air.

This is dangerous for parallel devices. The hottest IGBT or bipolar transistor may take more current and get even hotter. Spread the devices evenly, use a thick base, and check the **hottest** device, not the average.

## 82. Useful Readings
These application notes cover the same procedure with real devices. Start with the first two for the resistance network. The Semikron note explains power modules, where several chips share one base plate. The MOSFET note treats transient impedance and pulse operation. The last one explains how to read heat sink data.

## 83. Useful Readings (cont.)
More practical reading: how to mount a heat sink, two parts of a worked thermal example, an overview of interface materials and a selection guide. Read the mounting guide before you assemble your project, and the selection guide when you choose the heat sink.
