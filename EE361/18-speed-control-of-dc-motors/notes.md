## 2. Motor = Generator
The machine does not know whether it is a motor or a generator. The direction of the energy depends on the operating point, and the machine can change it at any moment. This lecture uses that fact: braking is nothing but running the motor as a generator.

**The live figure** is the one from the first DC machine lecture. Speed, field and EMF have the same direction on both sides. Only the current is reversed, and with it the torque and the power.

- **Motor:** $E < V$, the current flows in, and $T$ acts with the rotation.
- **Generator:** $E > V$, the current flows out, and $T$ acts against the rotation. For the shaft this torque is a brake.

The first video shows two connected DC motors, one driving the other. In the second one Feynman talks about electric motors and what they do with the forces of nature.

## 3. DC-Machine Equations
The two equations from the last lecture. Voltage belongs to speed, torque belongs to current, and the flux appears in both.

For speed control, solve the first one for speed, with $E_a = V_t - I_aR_a$:

$$\omega_m = \frac{V_t - I_aR_a}{K_a\Phi}$$

Only three quantities can change the speed: the terminal voltage, the resistance in the armature circuit, and the flux.

## 4. DC-Machine Equations
The current is $I_a = (V_t - E_a)/R_a$, so its direction follows from the larger voltage.

The last equation is Newton's law for rotation. The motor torque minus the load torque accelerates the inertia. The electrical side reacts in milliseconds; the speed cannot jump, because it takes time to change the energy $\frac{1}{2}J\omega^2$. So after a sudden change of $V_t$ the current and torque jump first, and the speed follows until $T_{elec} = T_{mech}$ again.

**The curves** are solved for the motor of the last lecture (200 V, $R_a = 0.2\ \Omega$, $K_a\Phi = 1.21$) at half of the rated load torque, with $J = 0.4$ kg·m² and without inductance.

- At $t = 0$ the voltage is lowered from 200 to 180 V. The speed and $E_a$ = 195 V cannot jump, so now $E_a > V_t$. The current jumps from 25 A to $(180-195)/0.2 = -75$ A. The machine generates (shaded) until $E_a$ has fallen below 180 V, after 76 ms.
- At 0.3 s the voltage returns to 200 V. The current jumps to 125 A and accelerates the rotor.
- In both steady states the current is 25 A, because the load torque is the same. Only the speed is different.

## 5. DC Machine Types
All types have the same armature and the same equations. They differ in where the field current comes from. **The live figure** answers three questions for each type: how is the field connected, what happens to the flux when the load current grows, and what happens to the speed?

- **Separately excited:** own supply, $I_f = V_f/R_f$. The flux is constant and can be adjusted. The speed falls only a little.
- **Permanent magnet:** the same curves, but the flux cannot be changed.
- **Shunt:** the field is parallel to the armature, many turns of thin wire, $I_f = V_t/R_f$. The flux is constant if $V_t$ is constant.
- **Series:** the field is in series with the armature, few turns of thick wire, because it carries the full current, $I_f = I_a$. The flux grows with the load.
- **Compound:** both windings on the same poles. The flux grows a little with the load, or falls if the series winding is connected the other way round.

Move the load torque and watch the green poles of the series motor: with little load there is little flux, and the speed runs up. This is why a series motor must never run without load. At high load its flux is above the rated value, so it gives a high torque with less current than the others.

Lower the supply voltage to 100 V. The speed of the separately excited motor falls to about one half. The shunt motor loses flux together with the voltage, so its speed falls much less. This is why a shunt motor is not a good choice for speed control with the armature voltage.

The four machines have the same rated point: 200 V, 50 A, 60 N·m, about 1500 rpm. The curves include the saturation of the iron.

## 6. DC Machine Types
Follow the wires from the terminals.

- **Series-wound:** one path, so the field current equals the armature current.
- **Shunt-wound:** two parallel paths, both at the supply voltage.
- **Compound-wound:** one coil in series and one in parallel. Here the parallel coil is connected directly at the terminals (long shunt).
- **Separately-excited:** four terminals, two circuits that share only the flux.

At constant supply voltage the shunt motor behaves like the separately excited one, because its field current is constant too.

## 7. Series DC Motor
In a series motor $I_f = I_a$. Below saturation the flux is proportional to the current, so $T = K I_a^2$.

**Click 1: AC supply.** When the current reverses, the flux reverses at the same moment. The torque is the product of both, and it keeps its direction: $T \propto i^2(t)$. It pulsates at twice the supply frequency, but its mean is not zero. So the series motor works with DC and AC, and is called a universal motor.

A shunt motor does not work well with AC. Its field winding has a large inductance, so its flux lags the armature current by almost 90°, and the mean torque is nearly zero.

## 8. What is the origin of AC/DC band's name?
A question for a break: what does a rock band have to do with electric machines? The answer is on the next two slides. The flash between the letters is a good hint.

## 9. What is the origin of AC/DC band's name?
A sewing machine. The story that the band tells is that the sister of the Young brothers saw the letters AC/DC on a sewing machine. The letters mean that its motor accepts both kinds of supply, so it has a universal motor.

When these machines were built, some houses had a DC supply and others AC. A motor that worked with both could be sold everywhere.

## 10. What is the origin of AC/DC band's name?
Read the name plate of the motor: it gives a voltage range, a frequency range and "AC-DC". This is a series motor.

It suits a sewing machine: high torque when starting, high speed at light load, and easy speed control with a pedal that changes a series resistance. The low efficiency of the resistor does not matter at this small power.

## 11. Steady State Operating Point
Every curve is the steady state of a motor type at constant voltage. The dashed curve is a load, and each crossing point is an operating point, where $T_{elec} = T_{mech}$.

- **Shunt:** falls a little, because of $I_aR_a$.
- **Cumulatively compound:** the series winding adds flux with load, so the speed falls more.
- **Differentially compound:** the series winding weakens the flux, so the speed can even rise. This tends to be unstable and is rarely used.
- **Series:** very fast at small torque, slow at large torque.

The point is stable if, a little above it, the load asks for more torque than the motor gives.

## 12. Four Quadrant Operation
Torque $M$ is on the horizontal axis, speed $n$ on the vertical axis. Power is their product.

- **I:** both clockwise, motoring forward.
- **II:** still clockwise rotation, but the torque acts against it: braking forward.
- **III:** both anticlockwise, motoring in reverse.
- **IV:** reverse rotation with positive torque: braking in reverse, for example a crane that lowers its load.

In quadrants I and III the machine takes electrical power, in II and IV it returns power from the shaft. A lift with a counterweight uses all four quadrants.

## 13. Generating (or Braking) Mode
Braking needs a torque against the rotation, so the armature current must reverse. In regenerative braking this happens because $E_a > V_t$, and the current flows back to the source:

$$I_a = \frac{V_t - E_a}{R_a} < 0$$

**Click steps:** the source must accept the current. A battery can; a simple diode rectifier cannot. At high speed $E_a$ is above $V_t$ easily; at lower speed you must raise the field current or reduce the voltage at the motor with a converter. Near standstill no energy is left to recover, and a friction brake is needed.

**The figure** has numbers for the example motor, driven a little faster than its no-load speed. $E_a = 210$ V drives 50 A back into the 200 V source. The shaft gives $210\cdot50 = 10.5$ kW, the resistance takes $50^2\cdot0.2 = 0.5$ kW, and the source receives 10 kW. The ratio is $V_t/E_a = 95$ %. At low speed, with a converter in between, the share of the loss is larger.

## 14. 1-Regenerative Braking Case study
A racing car brakes hard many times per lap, and each time its kinetic energy would become heat. An electric machine on the drive train works as a generator during braking, stores energy in a battery, and returns it as a motor during acceleration.

Estimate the energy: a car of 750 kg that brakes from 300 km/h to 100 km/h gives up $\frac{1}{2}\cdot750\,(83.3^2-27.8^2) = 2.3$ MJ. If this takes 3 s, the mean power is about 770 kW. A small machine cannot take all of it, so the friction brakes still do most of the work.

## 15. 2-Dynamic Braking
If the source cannot take the energy, burn it. The motor is disconnected from the supply and connected to a resistor. It works as a generator and turns the kinetic energy into heat.

The picture shows such a resistor bank: coils of resistance wire, open to the air for cooling, with a sensor for overheating. In a lift it is mounted outside the converter. It is simple and robust, but the energy is lost and the resistor must be large enough for the energy of one stop and for the average of many stops.

## 16. 2-Dynamic Braking
The armature terminals $A_1$ and $A_2$ are connected to $R_B$. The field $F_1$, $F_2$ keeps its supply, because without flux there is no induced voltage and no braking.

The rotation has not changed, so $E_a$ has the same polarity as before. But now it is the only source in the loop, and the current leaves the plus brush $A_1$. In motor operation it entered there. So the current is reversed, and so is the torque.

## 17. 2-Dynamic Braking
Kirchhoff's law for the loop gives $I_a = E_a/(R_a + R_b)$. Insert $E_a = K_a\Phi\omega$:

$$T = \frac{(K_a\Phi)^2}{R_a+R_b}\,\omega$$

The torque is proportional to speed, like viscous friction. The speed therefore decays exponentially with the time constant $\tau = J(R_a+R_b)/(K_a\Phi)^2$. It approaches zero but does not reach it quickly, and at standstill there is no torque at all. A small $R_b$ brakes harder; the limit is the current at the beginning.

**Where the exponential comes from.** Without load torque the braking torque is the only one: $J\,d\omega/dt = -\frac{(K_a\Phi)^2}{R_a+R_b}\,\omega$. The slope is proportional to the value itself, and the solution is an exponential with the time constant $\tau$.

**The figure.** Before braking the motor runs at 1500 rpm and 60 N·m. At the switching moment the speed stays and the torque jumps to the left, onto the braking line. Then the point slides down the line to the origin. With 2.1 Ω in the loop the current starts at $190/2.1 = 90$ A and $\tau = 0.57$ s for $J = 0.4$ kg·m². With 4 Ω it starts at 48 A, brakes half as hard, and $\tau$ is 1.1 s.

## 18. 2-Dynamic Braking
A freight train of thousands of tonnes on a long downhill would overheat its friction brakes. In a diesel-electric locomotive the traction motors work as generators, and resistors on the roof turn the energy into heat. Large fans blow air through them; this is the noise in the first video.

Example: 5000 t that go down a 1 % slope at 60 km/h release $mgv\sin\alpha = 5\cdot10^6\cdot9.81\cdot16.7\cdot0.01 = 8.2$ MW.

## 19. 2-Dynamic Braking
Three generations of diesel-electric locomotives. In all of them the diesel engine drives a generator, and electric motors turn the axles, so the electrical system replaces the gearbox.

- **(a)** DC generator and DC motors: simple control, but two commutator machines.
- **(b)** AC generator and rectifier, DC motors: no commutator on the generator. The small strokes on the lines count the conductors: three for AC, two for DC.
- **(c)** AC generator, rectifier, DC link and inverter, AC motors: no brushes at all.

For dynamic braking the motors feed back into the DC line and the braking resistor is connected there, since the diesel engine cannot take the energy.

## 20. 3-Plugging
Plugging means: reverse the supply while the motor is running. Now the supply voltage and $E_a$ act in the same direction, and at the first moment

$$I_a = -\frac{V_t + E_a}{R_a} \approx -\frac{2V_t}{R_a}$$

This is about twice the starting current, so a series resistor is necessary. The braking torque is large and still exists near zero speed. The price is heat: the kinetic energy and additional energy from the supply are both lost.

**Click 1.** The curves are solved for the example motor, plugged from its no-load speed with 4 Ω in the loop and without load torque. The current starts at $-400/4 = -100$ A. When the speed is zero it is still $-200/4 = -50$ A, so the torque does not end there. If the switch stays closed (dashed), the motor starts in reverse.

**Click 2.** Without the resistor the current would be $-400/0.2 = -2000$ A, forty times the rated current.

## 21. Electric Braking
Compare this circuit with the one for dynamic braking. The battery $V$ is now in the loop, with its **minus** side toward $A_1$. Go around the loop: $E_a$ and $V$ add, and

$$I_a = \frac{V + E_a}{R_a + R_B}$$

The current leaves $A_1$ and enters $A_2$, against the motor direction, so the torque brakes. When the speed reaches zero, $E_a = 0$ but $V$ is still there. The current and the torque continue, and the motor starts in reverse. A zero-speed switch must open the circuit at that moment.

## 22. Electric Braking
Both resistors are chosen for the same initial current, so both curves start with the same slope.

- **Coasting:** only friction, very slow.
- **Dynamic braking:** torque proportional to speed. The speed halves in every interval $T_0$: 100, 50, 25, 12.5 %.
- **Plugging:** torque proportional to $1 + \omega/\omega_0$, so half the initial torque remains at standstill. The speed is $\omega/\omega_0 = 2\cdot2^{-t/2T_0} - 1$, which is zero at $t = 2T_0$.

The dashed part shows what happens if nobody opens the switch: the motor runs in reverse.

## 23. Electric Braking: Where Does the Energy Go?
All three methods must remove the same kinetic energy. They differ in where it goes.

**Regenerative:** most of it returns to the supply. The bar is for a converter that brakes with a constant 100 A. The loss is $I^2R_a$ during the braking time of 0.55 s: 1.1 of 5.5 kJ, which is 20 %. Converter losses and friction are not included.

**Dynamic:** all of it becomes heat, in $R_b$ and in $R_a$ in proportion to their resistances.

**Plugging, clicks 1 to 3.** The braking torque is $K_a\Phi I_a = -J\,d\omega/dt$. Integrate from full speed to zero: the charge that flows is $J\omega_0/(K_a\Phi)$, whatever the resistance is. The supply gives this charge at the constant voltage $V_t$. With $V_t = K_a\Phi\,\omega_0$ (start from the no-load speed) its energy is $J\omega_0^2$, twice the kinetic energy. Together with the kinetic energy itself, three times $W$ becomes heat.

The value of the resistor does not appear in the result. A larger $R_B$ makes the stop slower, but the heat is the same. Load torque and friction are neglected; a load that brakes too makes the heat smaller.

**Click 4.** $\frac12\cdot0.4\cdot165.3^2 = 5.5$ kJ. A drive that is plugged once per minute has to get rid of 273 W on average only for this.

## 24. Try it: Braking a DC Motor
The motor brakes when the slide opens. Press "Brake" to repeat it. Start with coasting, then compare the three braking methods with the same load and inertia.

- **Dynamic:** change $R_b$. A small value stops faster, but look at the peak current.
- **Plugging:** the current is the largest, and the resistors burn more energy than the rotor had.
- **Regenerative:** energy returns to the supply.

Open "More" and choose the four quadrants. Follow the operating point: it jumps from quadrant I to II at constant speed, because the current can change quickly and the speed cannot. Then double the inertia: the stopping time doubles.

## 25. Speed Control of DC Motors
Write the speed as a function of the torque:

$$\omega = \frac{V_t}{K_a\Phi} - \frac{R_a}{(K_a\Phi)^2}\,T$$

The first term is the no-load speed, the second is the small drop with load. $V_t$ changes only the first term. The flux changes both. Vary both means: use the voltage up to its rated value and the flux beyond it. A resistor in the armature circuit changes the second term too, but it wastes energy.

**The figure** shows the example motor with a load of 40 N·m. The black line is the rated one. With 120 V the whole line moves down in parallel, and the speed goes from 1527 to 895 rpm. With 70 % of the flux it moves up and becomes twice as steep ($1/0.7^2 = 2.04$), and the speed is 2149 rpm. **Click 4** shows the equation of these lines, derived in the last lecture.

## 26. Try it: Voltage and Field Control
Move $V_a$ first: the line shifts in parallel, so **the armature voltage keeps the slope**. Then reduce the field: the no-load speed rises, and the slope changes with $1/\Phi^2$, so the speed becomes more sensitive to load.

Watch the current while you weaken the field at constant load torque. It must rise, because $T = K_a\Phi I_a$. At high load torque and very weak field, a further reduction can even lower the speed, because the resistive drop takes over.

## 27. Armature Voltage Control
The flux stays at its rated value and the voltage changes from zero up to rated, in both polarities if needed. The no-load speed is proportional to the voltage, so the range is wide and goes down to standstill.

The full flux gives the full torque at every speed: rated current times rated flux. This is the reason why it is the standard method. Voltages above the rated value are not allowed, because of the insulation and the commutator, so another method is needed for higher speeds.

**The figure:** the speed is a straight line over the voltage. At rated torque it is shifted by the drop $I_aR_a = 10$ V. Below 10 V the motor does not turn, because the whole voltage is needed for the current. The lower the speed, the more this drop matters: a change of 1 V is 8 rpm, which is 0.5 % at 1500 rpm but 5 % at 150 rpm. Very slow drives therefore need a speed controller.

## 28. Armature Voltage Control
**Separate excitation:** three parallel lines. A lower voltage moves the line down; the slope $R_a/(K_a\Phi)^2$ stays the same and is small.

**Series motor:** the flux is proportional to the current, so

$$\omega \approx \frac{V}{\sqrt{KT}} - \frac{R}{K}$$

Each voltage gives a curve of this shape, lower for a lower voltage. "Natural" means the characteristic at rated voltage without any control.

## 29. Armature Voltage Control Techniques
Why are the two methods bad? Both reduce the motor voltage by dropping the rest in a component that carries the full current.

Example: a 48 V supply, a motor that needs 24 V and 10 A. The motor gets 240 W, and the resistor or the transistor burns $(48-24)\cdot10 = 240$ W. The efficiency is 50 %. A resistor has a second fault: its drop changes with the current, so the speed depends strongly on the load. We need a device that changes the voltage without losses, and that is a switch.

**The figure** shows this example. The same current flows through both parts, so the efficiency is simply the ratio of the voltages. It does not matter whether the 24 V drop across a resistor or across a transistor: the transistor can be controlled better, but it becomes just as hot.

## 30. Armature Voltage Control Techniques
A switch has almost no loss: when it is closed its voltage is zero, when it is open its current is zero. Close and open it quickly, and the motor sees the average:

$$V_{avg} = D\,V_{bat}$$

With 9 V and 80, 50 and 20 % the averages are 7.2, 4.5 and 1.8 V (dashed). The inertia of the rotor smooths the speed, and the inductance of the winding smooths the current.

The circuit is simplified. A real one needs a diode across the motor: when the switch opens, the current in the inductance must have another path, or the voltage spike destroys the switch.

## 31. Armature Voltage Control Techniques
The same idea with a 12 V supply. The duty cycle sets the equivalent voltage: 25 % gives 3 V, 50 % gives 6 V, 75 % gives 9 V, 100 % gives 12 V.

"Equivalent" is true for the average and for a frequency that is high enough. If the period is much shorter than the electrical time constant $L_a/R_a$, the current is nearly constant and the motor behaves as if it had a DC voltage. If the frequency is too low, the current pulsates, which gives more losses and noise. Frequencies around 20 kHz are common, because we do not hear them.

## 32. PWM: What Does the Current Do?
The motor is not a resistor. Its armature has an inductance, so its current cannot jump, and that is why PWM works so well with motors.

**Left:** when the switch opens, the armature current needs a path. The freewheeling diode gives it one. Without the diode the inductance would raise the voltage until the switch breaks down.

**Click 1, derivation.** Neglect $R_a$, then $E_a = DV_s$. During the on time $DT_s$ the inductance has the voltage $V_s - E_a = V_s(1-D)$, so the current rises by

$$\Delta I = \frac{V_s(1-D)}{L_a}\,D\,T_s$$

It falls by the same amount during the off time. The ripple is largest at $D = 0.5$.

The curves are solved with $R_a = 0.2\ \Omega$ and a mean current of 10 A. They agree with the formula. The mean voltage and the mean current are the same at both frequencies. Only the ripple differs: ten times the frequency gives a tenth of it. A large ripple means more heat in the winding, pulsating torque and noise. A higher frequency means more switching losses in the converter.

The buck converter in a later lecture is the same circuit, with a filter in place of the motor.

## 33. Armature Voltage Control Techniques
Four switches and one supply give both polarities.

- S1 and S4 closed: A is at $+V_{DC}$, B at ground, $V_{AB} = +V_{DC}$.
- S2 and S3 closed: $V_{AB} = -V_{DC}$.
- S3 and S4 closed (or S1 and S2): $V_{AB} = 0$. The motor is short-circuited, and the current circulates.

Never close S1 and S3, or S2 and S4, together: this short-circuits the supply. In a real bridge each switch is a transistor with a parallel diode, and there is a short dead time between opening one and closing the other. Because the current can flow in both directions, the bridge works in all four quadrants.

## 34. H-bridge, live
The switches run in slow motion. The orange dots are the current, and the red switches are closed.

- Start with positive duty and positive torque: quadrant I. During the on time the supply feeds the motor, during the off time the current circulates through S3 and S4.
- Make the load torque negative: the load drives the motor. The current reverses, and during the on time it flows **back into the supply**. The voltage has not changed its sign, only the current has.
- Make the duty negative: S2 and S3 give the opposite polarity and the motor turns backward.

The mean of $v_{AB}$ is the duty times $V_{DC}$. The speed is a little below or above it, by the drop $I_aR_a$.

## 35. Field Current Control
Less field current means less flux, and with $\omega \approx V_t/(K_a\Phi)$ a higher speed. Only the small field current is controlled, so the equipment is small and cheap.

The range is narrow in one direction: the flux cannot be raised much, because the iron saturates. Going down is limited by the armature current that rises for the same torque, by commutation and by the mechanical strength of the rotor.

The dangerous case is a field circuit that opens: the flux falls to its residual value, and an unloaded motor may accelerate until it breaks. Field loss protection must switch off the armature.

**The figure:** the example motor with half of the rated torque. The flux decreases from left to right. With full flux it runs at 1539 rpm and takes 25 A. With half the flux it runs at 3000 rpm, but the same torque needs 50 A, the rated current. Any further weakening overloads the armature (red area). At rated torque there is no room for field weakening at all. This is the reason for the falling torque limit in the operating range diagram.

## 36. Field Current Control
**Separate excitation:** a weaker flux raises the no-load speed with $1/\Phi$ and makes the line steeper with $1/\Phi^2$. With half the flux the no-load speed doubles and the slope is four times larger.

**Series motor:** the field is weakened with a resistor parallel to the field winding, so that only a part of the current makes flux. The curve moves up as well.

"Natural" is the characteristic at rated flux. All other curves lie above it, while with voltage control they lie below. The two methods complement each other.

## 37. Operating Range of Electrical Machines
The limits come from the heating of the armature (rated current) and from the rated voltage.

- **Below base speed:** full flux, voltage control. The torque limit $K_a\Phi I_{rated}$ is constant, and the power grows with speed.
- **Above base speed:** the voltage is at its limit, so the flux is reduced as $1/\omega$. The torque limit falls as $1/\omega$, and the power $V I_{rated}$ is constant.

These are limits, not operating points. The motor can work anywhere below the lines. The same diagram describes the motors of electric cars.

## 38. Operating Range: Audi E-tron
The photo shows an Audi e-tron. The S version in the link has three motors: one at the front axle and two at the rear axle, with the battery between them in the floor. Slide 40 shows this layout.

Several motors share the power. The front motor can rest at light load to save energy, and two rear motors can give the left and right wheel different torques in a corner. Each motor has its own torque and speed limits, like the ones on the previous slide.

## 39. Operating Range: Audi E-tron
The rear drive unit in parts. Two complete motors sit in one housing, back to back. Each has its own **power electronics**, **stator**, **rotor**, **gearbox** and bearings, so each wheel is driven independently.

Count the parts of a machine that you know: the stator with its winding, the rotor on its shaft, the bearing plates. There is no commutator and there are no brushes; the power electronics on top do their work. Coolant flows through housing and rotor, because the continuous power is limited by the temperature.

## 40. Operating Range: Audi E-tron
The drawing shows the three-motor layout from above: one motor at the front axle, two at the rear axle, and the battery between them. The link opens the article on this drive.

Keep the general picture in mind: battery, inverter, motor, gearbox, wheel. The motor is chosen for the torque at the wheels at low speed and for the power at high speed. A single gear ratio is enough, because the field-weakening range of the motor does the work of the other gears.

## 41. Operating Range: Audi E-tron
A real example of the torque and power limits. The grey curves are torque (left axis), the red ones are power (right axis).

Check the corner of the boost curve: $\omega = P/T = 157\,000/355 = 442$ rad/s, which is 4220 rpm. This is the base speed that you read on the chart. Above it the power is nearly constant and the torque falls as $1/\omega$. At the highest speeds even the power falls, because the voltage reserve is used up.

There are two pairs of curves because of heating: 10 s of boost allow more than 60 s of peak operation.

## 42. Equivalent Circuit with Mechanical System
Now the transients matter, so $L$ and $J$ are in the model:

$$v = Ri + L\frac{di}{dt} + e,\qquad J\ddot{\theta} = T - b\dot{\theta}$$

with $e = K\dot{\theta}$ and $T = Ki$. The torque $T$ acts in the direction of the rotation $\theta$, and the friction $b\dot\theta$ acts against it.

Two time constants describe the response: the **electrical** one, $L/R$, says how fast the current and the torque can change. The **mechanical** one, $JR/K^2$, says how fast the speed can change. For a fast robot arm you want both small, so a light and thin rotor.

## 43. Equivalent Circuit with Mechanical System: Block Diagram
The block diagram contains the two differential equations of the last slide, written with $s$ for $d/dt$. Read it from left to right.

1. $V_t - E_a$ is the voltage that is left for the winding. The electrical block turns it into current.
2. The current times $K_a\Phi$ is the torque.
3. Torque minus load torque accelerates the inertia, and the result is the speed.
4. The speed times $K_a\Phi$ is $E_a$, which is subtracted at the input.

The last step is a **negative feedback** inside the machine, without any controller. If the load slows the motor down, $E_a$ falls, the current rises and the torque increases. This is why a DC motor holds its speed quite well by itself.

**Time constants.** $L_a/R_a$ is the time constant of the electrical block alone. For $\tau_m$ neglect inductance and friction: $J\,d\omega/dt = K_a\Phi\,(V_t - K_a\Phi\,\omega)/R_a$, and the factor of $\omega$ gives $\tau_m = JR_a/(K_a\Phi)^2$.

**Click 1.** The example motor gets a step of 20 V at standstill, without load and friction. Without inductance (dashed) the current jumps to 100 A. With 2 mH it reaches its peak of 77 A after 22 ms. The speed starts with a horizontal tangent, because there is no torque at the first moment. After about 200 ms the motor runs at its no-load speed for 20 V, 158 rpm. If $\tau_m$ were smaller than $4\tau_e$, the speed would overshoot.

## 44. Equivalent Circuit with Mechanical System
The complete chain of an electric vehicle, with the variables of each part.

- **Electrical part:** the controller compares the command with the measured currents and rotor angle, and sends gating signals to the power converter. The converter takes energy from the battery and gives the motor its three currents.
- **Mechanical part:** clutch, gearbox, differential, axle shafts and wheels. $G$ is a gear ratio, $\eta$ an efficiency, $J$ an inertia.

The gear ratio transforms the inertia: seen from the motor, the inertia of wheels and vehicle is divided by the square of the total ratio. The result of the chain is the force $F_x$ that moves the car.

## 45. Control Dynamics
- **Inertia:** the torque limits the acceleration, $\dot\omega = T/J$.
- **Motor inductance:** the current needs time to change, $di/dt = (V-E)/L$. A higher supply voltage helps.
- **Measurement:** the control cannot be more precise than its sensor, and noise or delay limits the gain.
- **Processing:** every calculation adds a delay, and delays make a feedback loop unstable.
- **Power electronics:** the switching frequency decides how often the voltage can be corrected, and the rating decides the largest current.

The fast loops are inside the slow ones: current, then speed, then position. Each loop should be several times faster than the one around it.

**The figure** puts the five factors in their places in the loop. Every box adds a delay, a limit or an error. The loop can only be as fast as its slowest part allows, and for most drives this is the inertia. The delays in the grey notes are typical values for a digital drive with a switching frequency of 10 to 20 kHz.
