## 2. Review
The starting point of this lecture. The figure shows where the letters of the formula are in the machine: the flux of one pole, the speed of the rotor, and the conductors between the two brushes, which add their voltages. The number of conductors and their connection are hidden in $K_a$.

The induced voltage is the average between the brushes, after the commutator has rectified the coil voltages. "Flux per pole" is an average too: the total flux that one pole sends through the air gap, not the local flux density.

Until now the flux was a given constant. From here on it depends on the field current, and the machine types differ in how they supply this current.

## 3. Equivalent Circuit of a DC Motor
The armature and the field are two circuits that are coupled by the flux.

- $V_a > E_a$: the current flows into the armature. Motor.
- $E_a > V_a$: the current flows out. Generator.

For generator problems it is easier to reverse the current arrow and write $V_t = E_a - I_aR_a$, with a positive $I_a$ for the delivered current. Choose one convention at the start of a problem and keep it.

## 4. Torque Relation
Equate the converted power on both sides, $T\omega = E_aI_a$, insert $E_a = K_a\omega\Phi_{pp}$ and cancel the speed. The result is $T = K_a\Phi_{pp}I_a$.

This is the torque that acts on the rotor conductors. The torque at the shaft of a motor is smaller by the friction and core loss torque. In a generator the prime mover must supply more than this torque.

## 5. DC-Machine Equations
**The figure** shows a motor with $R_a=0.2$ Ω in steady state. At 200 V and 60 Nm it takes 50 A and turns with 1500 rpm. The same factor $K\Phi=1.21$ is the slope of both lines: 1.21 V for each rad/s and 1.21 Nm for each ampere.

- **Raise the load torque.** The current rises in proportion. The drop $I_aR_a$ grows, so $E_a$ and the speed fall a little.
- **Raise the supply voltage.** The current does not change, because the torque does not change. $E_a$ and the speed rise.
- **Reduce the flux.** Both lines become flatter. The motor needs more current for the same torque and must turn faster for the same voltage.

The power is the same on both sides: $E_aI_a=T\omega$.

These two equations hold for all DC machine types. For each type you add one relation that tells where the flux comes from:

- separately excited: $I_f = V_f/R_f$
- shunt: $I_f = V_t/R_f$
- series: $I_f = I_a$

Together with the voltage equation of the armature this is enough to find every characteristic in this lecture.

## 6. Power Flow in a DC Motor
The width of the band is the power. The example is a shunt motor, whose field is fed from the same terminals.

- Input $P_{in} = V_tI_t$ with $I_t = I_a + I_f$.
- Field copper loss $V_tI_f$, then armature copper loss $I_a^2R_a$.
- What remains is $E_aI_a = T\omega_m$, the converted power.
- Friction, windage and core loss, then the output at the shaft.

**Click 1, the generator:** read it from right to left. The shaft supplies $T_{sh}\omega_m$. Subtract the rotational loss first and get $E_aI_a$. Then subtract $I_a^2R_a$ and the field loss, and the rest is the electrical output. The losses always point out of the machine; only the main flow turns around.

## 7. Efficiency
For a motor the output is mechanical and the input electrical. The losses are the field and armature copper losses, core loss, friction and windage.

$V_tI_a$ is the input of the armature only. If the field is supplied from the same source, use the total current: $V_t(I_a + I_f)$. For a separate field add $V_fI_f$ to the input.

The efficiency is low at light load, because the constant losses dominate, and highest where the variable loss $I_a^2R_a$ equals the constant losses.

**The curves** belong to the 10 kW shunt motor of the example at the end of this lecture: 200 V, $R_a = 0.24\ \Omega$, 5 A of field current, 250 W of friction. The constant losses are $1000 + 250 = 1250$ W.

**Click 3, why this point?** The loss per watt of input is roughly $\frac{P_{constant}}{V_tI_a} + \frac{I_aR_a}{V_t}$. The first part falls with the current, the second one grows, and their sum is smallest where they are equal. That gives $I_a = \sqrt{1250/0.24} = 72$ A. The exact maximum is a little earlier, at 67 A, because the input also contains the constant field power. The maximum is very flat: 83.5 % at the rated 54.9 A, 83.8 % at the peak.

## 8. Efficiency
For a generator the output is electrical and the input is the shaft power. The second form is the practical one: the electrical output is easy to measure, the shaft torque is not. So you determine the losses and add them.

Example: a generator delivers 10 kW with 1.2 kW of losses. The shaft must supply 11.2 kW, and $\eta = 10/11.2 = 89.3$ %.

Do not subtract the losses from the electrical output. For a generator they come on top of it.

**The figure** is the answer to the question on the power flow slide. It shows this example for a shunt generator, with powers in kW: rotational loss 0.3, armature copper 0.5, field copper 0.4. The rotational loss is now the **first** to be subtracted, because the power enters at the shaft. $E_aI_a = 10.9$ kW is again the point where mechanical power becomes electrical power. The widths of the losses are enlarged.

## 9. DC Machine Types
The armature (red) is the same in all four; only the connection of the field winding (orange) differs. As a result the flux depends on something else in each case: on the armature current in the series machine, on the terminal voltage in the shunt machine, on both in the compound machine, and on nothing but its own supply in the separately excited one.

Between field current and flux there is still the saturation of the iron. That is the subject of the magnetization characteristic.

## 10. DC Machine Types
Learn to recognise the types by counting paths and terminals.

- **Series:** one path. Field of few turns and thick wire, very small resistance.
- **Shunt:** two paths in parallel. Field of many turns of thin wire, large resistance.
- **Compound:** a series and a shunt field on the same poles.
- **Separately excited:** four terminals.

The two field windings give about the same ampere-turns. The series winding does it with a large current and few turns, the shunt winding with a small current and many turns.

## 11. Separately Excited DC Machines
With its own supply, the field current does not depend on the armature current or on the terminal voltage. That makes this type the easiest to calculate and the best to control: $V_a$ sets the speed below base speed and $I_f$ sets it above.

The disadvantage is the second source. For a generator it means that something else must supply the field first. The shunt generator solves this problem by feeding itself.

## 12. Magnetization Characteristics
**Click 1.** This curve is measured at constant speed (here 1200 rpm) without load. $E_a$ is proportional to the flux, so its shape is that of the B-H curve of the iron.

- **A:** about 14 V without field current, from the remanent flux of the iron.
- **B to C:** nearly linear, the air gap decides.
- **C to D:** saturation. More field current gives little more voltage.

Machines are designed to work near the knee, to use the iron well. At another speed multiply every voltage with $n/1200$. The field current axis stays the same.

## 13. Magnetization Characteristics
In the linear part the flux is proportional to the field current, $\phi = K_fI_f$. Then both equations contain the product of two currents or of current and speed:

$$E_a = K_aK_f\,\omega_mI_f,\qquad T = K_aK_f\,I_aI_f$$

The torque has the form $i_1i_2\,dM/d\theta$ from the lecture on multiply excited systems, with $K_aK_f$ in place of $dM/d\theta$. Above the knee these formulas give too much flux. Use the measured curve there.

**The figure** compares the measured curve of the last slide with the linear formula. Up to 1 A the two agree within a few volts. At 2 A the formula gives 400 V, but the machine has only 267 V. The torque per ampere is too high by the same factor of 1.5. Near zero the formula fails too, because it leaves out the remanent flux, which alone gives 14 V.

## 14. We have a motor running at constant speed under constant load.
**Click 1: the load increases suddenly.** Follow the chain:

1. The load torque is larger than the motor torque, so the rotor slows down.
2. $E_a = K_a\Phi\omega$ falls.
3. $I_a = (V_t - E_a)/R_a$ rises, and so does the torque.
4. The speed settles where the torques are equal again.

The motor finds the new operating point by itself, without a controller. Example: $V_t = 200$ V, $R_a = 0.2\ \Omega$. If the torque doubles and the current goes from 25 to 50 A, $E_a$ falls from 195 to 190 V, so the speed drops by only 2.6 %.

**Click 2** shows the chain as curves, for the example motor of this course (200 V, 0.2 Ω, $K_a\Phi = 1.21$, $J = 0.4$ kg·m²). At $t = 0$ the load torque doubles from 30 to 60 N·m. The gap between the dashed line and the motor torque is what slows the rotor. As $E_a$ falls from 195 to 190 V, the current rises from 25 to 50 A and closes the gap. All curves have the time constant $JR_a/(K_a\Phi)^2 = 55$ ms. The inductance is neglected.

## 15. Load change, live
Increase the load torque and watch the four quantities of the last slide: speed falls slightly, $E_a$ falls, $I_a$ rises, and the power taken from the supply rises.

Then increase $R_a$ (button *More*) and repeat. The speed now falls much more for the same torque, because the slope of the line is proportional to $R_a$. At last choose the driven shaft (also under *More*): the current becomes negative, and the machine is a generator, which prepares the next question.

## 16. Speed Regulation
Speed regulation says how much the speed falls from no load to full load, relative to the full-load speed. A small value means a "stiff" motor.

For a motor with constant flux the speeds are proportional to the induced voltages, and at no load $E_a \approx V_t$. So

$$\frac{\omega_0-\omega_{rated}}{\omega_{rated}} \approx \frac{I_aR_a}{V_t - I_aR_a}$$

With 200 V and a drop of 12 V this is $12/188 = 6.4$ %. The definition has the same form as the voltage regulation of a transformer: no load minus full load, divided by full load.

**Click 2.** With constant flux the speed is proportional to $E_a$. Without load $E_a = V_t$, at full load $E_a = V_t - I_aR_a$, so the speeds can be replaced by voltages. For the example motor $I_aR_a = 50\cdot0.2 = 10$ V. The result is the same as from the speeds in the figure: $(1579-1500)/1500 = 5.3$ %. A small armature resistance means a small speed regulation. Note that the speed axis does not start at zero.

## 17. Now let's operate as a generator
An engine drives the machine, and the field has its own supply. Now the machine is the source, and the current leaves at the + terminal.

**Click 1.** Move the load current. The speed is constant, so $E_a$ is constant as long as the flux is. More armature current gives a larger drop:

$$V_t = E_a - I_aR_a$$

so the terminal voltage falls. There is a second effect: armature reaction reduces the flux and with it $E_a$ (green line).

The numbers: 230 V without load. At 50 A the weaker field takes 5 V and the resistance $50\cdot0.2=10$ V, so 215 V remain. The voltage axis of the figure starts at 160 V.

Reduce the engine speed: $E_a$ is proportional to the speed, so the whole curve moves down.

The two conditions "constant mechanical power" and "constant speed" cannot both hold when the electrical load changes. The torque $K_a\Phi I_a$ grows with the current, from 0 to 72 Nm at 50 A, so the engine must supply more power to keep the speed. Read the slide as: a speed governor holds the speed.

## 18. Separately Excited DC Generator
The terminal voltage of a generator over its load current, at constant speed and field current. Without load it equals $E_a$ (dashed line). With load two effects reduce it.

- $I_aR_a$: a straight line, exactly proportional to the current.
- Armature reaction: less flux. It grows faster than the current, because it comes from saturation, so the curve bends down.

The curve is much flatter than that of a shunt generator, since the field current does not depend on the terminal voltage.

## 19. Voltage Regulation
Voltage regulation compares the terminal voltage without load to the one at full load, at the same speed and field setting. A small value is good for the consumer, because the voltage changes little when others switch on and off.

Example: 230 V at no load and 215 V at full load give $(230-215)/215 = 7.0$ %. The divisor is the full-load value. Dividing by the no-load voltage is a common mistake.

**The figure** shows the example. The curve bends down because of armature reaction. In this example 10 V are lost in $R_a$ and 5 V by the weaker flux. The voltage axis does not start at zero.

## 20. Armature Reaction
The armature winding is a coil too, and its current makes its own field. Its axis is perpendicular to the main field, along the brush axis.

Under each pole this field adds on one side and subtracts on the other. For the N pole of the next figure the flux density increases in the upper half and decreases in the lower half. At the S pole it is the other way round. So the distribution is not uniform any more: the flux crowds at one pole tip.

If the iron were linear, the gain and the loss would be equal and the total flux would not change.

**The figure** looks at the N pole and draws the flux density along the height of its face. The main field is uniform. The armature field grows from the middle to the tips, because a line that is further out encloses more armature conductors. It has one direction in the upper half and the other in the lower half. The sum is large at the upper tip and small at the lower tip.

The red area is lost by saturation: the iron of the upper tip cannot carry the additional flux. In this example the armature field is half of the main field at the tips, and the flux per pole falls by 5 %. The saturation curve is an assumption with a realistic shape. For the opposite current direction upper and lower are exchanged.

## 21. Armature Reaction
**The figure** shows the field with a large armature current. The main field goes to the right, the armature field goes down, and the sum is tilted. The magnetic neutral axis, where a conductor sees no flux, turns away from the middle between the poles. In a generator it moves with the rotation, here clockwise.

The brushes are turned to the new neutral axis, so that the coils change their current where their voltage is zero. Otherwise the brushes spark.

Why does the total flux fall? The crowded pole tip saturates and gains less than the other tip loses. Shifted brushes also give the armature a component directly against the main field. The formula with $N_fI_f - N_aI_a$ describes this in a simple way; only a fraction of the armature ampere-turns acts against the field. Large machines use interpoles and compensating windings instead of moving the brushes.

The next slide shows how the tilt grows with the current.

## 22. Armature reaction, live
The field on the left is a computed one. Raise the armature current and watch the lines tilt and crowd.

- The conductors move, but the commutator keeps all currents on the left side in one direction and on the right side in the other. So the armature field stands still in space.
- On the right, grey is the field winding, purple the armature, green the sum. The red area is the flux lost by saturation at the crowded pole tips.
- Change from generator to motor at the same rotation: the current reverses, and the neutral axis moves **against** the rotation.

At zero current the neutral axis is exactly between the poles.

## 23. Armature Reaction: Interpoles and Compensating Winding
Shifting the brushes helps only for one load and one direction of the current. Larger machines remove the cause.

The figure shows a motor that turns anticlockwise. Its armature conductors carry current into the page on the left and out of the page on the right. By the right-hand rule their field points **down**.

**Click 1, interpoles.** They stand exactly where the brushes switch the coils. Their field points up. It is made a little stronger than the armature field at this place, and the rest induces a voltage in the switched coil that helps its current to reverse. So the brushes do not spark. In a motor the interpole has the polarity of the main pole that the conductors have just left: at the top they come from S, so the interpole is S.

**Click 2, compensating winding.** The green conductors lie in slots of the pole faces. Compare each with the red conductor beside it: the signs are opposite. The two fields cancel under the pole, and the flux density there stays uniform.

**Click 3.** Both windings carry $I_a$ itself. The correction grows with the load and reverses with the current, without any control. Interpoles are found in most machines above about 1 kW. The compensating winding is expensive and used only in large machines or in drives with fast and heavy load changes, such as rolling mills.

## 24. Shunt Wound DC Machine
In the shunt machine the field winding is parallel to the armature, so it sees the terminal voltage: $V_f = V_t$ and $I_f = V_t/R_f$.

The currents add at the node. For a motor $I_t = I_a + I_f$. For a generator the armature supplies both: $I_a = I_L + I_f$. The field current is small, usually a few per cent of the rated current.

At constant supply voltage the flux is constant, and the machine behaves like a separately excited one.

## 25. Shunt Motor
With a constant $V_t$ the field current is constant, so only the small drop $I_aR_a$ changes the speed. From no load to full load it falls by 5 to 15 %. This suits machine tools, fans and pumps, where the speed should not depend much on the load.

Armature reaction weakens the flux slightly at high load, which raises the speed and makes the curve even flatter.

Never open the field circuit while the motor runs. The flux falls to the residual value, and a lightly loaded motor accelerates to a dangerous speed.

## 26. Shunt DC Generator
**Yes**, if the iron has some remanent flux.

1. The rotor turns, and the residual flux gives a small voltage $E_{ar}$.
2. It drives a field current $I_{f1} = E_{ar}/R_f$.
3. This current gives the higher voltage $E_{a1}$ on the magnetization curve, and this gives $I_{f2}$.

The staircase climbs between curve and line until they cross at **P**. There the voltage is just enough for its own field current. In reality it is a smooth process: the distance between curve and line is the voltage $L_f\,di_f/dt$ that increases the current. Saturation is necessary. Without it, there would be no stable point.

## 27. Shunt DC Generator
The slope of the field line is the field resistance $R_f$.

- $R_{f1}$, $R_{f2}$: the lines cross the curve high up, and the generator builds up to $V_{t1}$ or $V_{t2}$.
- $R_{f3}$: the line touches the straight part of the curve. This is the **critical resistance**, and the voltage is not defined well.
- $R_{f4}$: the crossing point is near the origin, and only the small $V_{t4}$ appears.

If a shunt generator does not build up, there are four things to check: residual flux, polarity of the field connection, field resistance, and speed. A lower speed lowers the whole curve, so for each resistance there is also a critical speed.

## 28. Voltage build-up, live
Let it run once with 100 %. The rise is slow at first, then fast, then slow again, exactly like the distance between the curve and the line (green arrow).

- Raise the field resistance above the critical value: the voltage stays near the residual value.
- Go back to 100 % and lower the speed: the curve sinks, and below some speed there is no build-up either.
- Reverse the field connection: the first small current makes a flux against the residual one, and the voltage goes down instead of up. In practice you exchange the two field wires.

## 29. Shunt DC Generator
The terminal voltage of a shunt generator has a third reason to fall. Click 1 shows the curve.

- Armature resistance drop $I_aR_a$.
- Armature reaction.
- **Lower field current:** the lower $V_t$ reduces $I_f = V_t/R_f$, so the flux falls, which reduces $V_t$ again.

The third effect gets stronger with load, and the current reaches a maximum. If you reduce the load resistance further, both voltage **and** current fall. At a short circuit there is no field voltage, and only the residual flux drives a current. So a shunt generator protects itself in a slow short circuit, but a sudden one still gives a large current at first.

## 30. Series Wound DC Machine
In the series machine the load current flows through the armature and the field winding: $I_f = I_a = I_L$. The field winding has few turns of thick wire, because its resistance adds to the loss: the total is $R_a + R_f$.

As a generator it needs a closed load circuit to build up a voltage at all. Without load there is no field current, and only the small residual voltage appears.

## 31. Series Wound DC Machine
If the supply is AC, the current reverses every half period, in the armature and in the field at the same time. Try the right-hand rule: reverse $I$ **and** $B$, and the force $I\,\vec{l}\times\vec{B}$ is unchanged. The torque is proportional to $i^2$, so it pulsates but never reverses.

The motor runs, with some differences to DC. The windings now have a reactance that reduces the voltage and the power factor, the poles must be laminated because of eddy currents, and commutation is harder. The next slide shows it in motion.

## 32. Universal motor, live
Watch one conductor under the left pole. When its current changes from cross to dot, the pole changes from N to S at the same moment, and the red force arrow still points in the same direction.

Compare the curves: the torque has twice the frequency of the current. Its mean is half its peak.

Now choose the permanent magnet. The flux is constant, so the torque reverses with the current. The mean is zero, and the rotor only shakes. This is why a toy motor with magnets does not run on AC. With DC, both motors run.

## 33. Universal Motor
A hand drill is the typical use. You can see the stator with its two field coils, the commutator end and the gearbox.

The universal motor runs at 10 000 rpm and more. Power is torque times speed, so a fast motor is small and light for its power, and the gearbox brings the speed down. The disadvantages are noise, brush wear and moderate efficiency. In tools that run only a few minutes this is acceptable; cordless tools often use brushless motors instead.

## 34. What is the origin of AC/DC band's name?
A joke with a serious point. The letters on the band's logo describe exactly the motor of the last slides. Where did they find them? See the next two slides.

## 35. What is the origin of AC/DC band's name?
On a sewing machine. According to the band, the sister of the two guitarists saw the letters there. A sewing machine needs a motor that starts with high torque, reaches a high speed and can be controlled with a foot pedal. A series motor does all of this.

## 36. What is the origin of AC/DC band's name?
The name plate gives voltage, frequency range and AC-DC: a universal motor. The wide frequency range is possible because the motor has no rotating field, so its speed does not depend on the frequency. An induction motor would turn at different speeds at 50 and 60 Hz.

## 37. Series Wound DC Motor
The equations of the series motor, with the current through both resistances:

$$V_t = E_a + (R_a + R_f)I_a,\qquad E_a = K_a\omega_m\phi,\qquad \phi = K_sI_a$$

Insert the flux into the torque equation: $T_e = K_aK_sI_a^2$. Now solve for the speed:

$$\omega_m = \frac{V_t}{\sqrt{K_aK_s\,T_e}} - \frac{R_a+R_f}{K_aK_s}$$

The first term decides the shape: speed falls with the square root of the torque. The linear flux relation holds only below saturation.

## 38. Series Wound DC Motor: Speed-Torque Derivation
The three equations of the last slide give the whole characteristic.

**Clicks 1 and 2.** Replace the flux in $E_a = K_a\omega_m\phi$ by $K_sI_a$. Then divide the voltage equation by $K_aK_sI_a$ and insert the current from the torque equation. In a shunt motor the torque appears in a small correction term. Here it stands under the main term, so the speed depends strongly on the load.

**The figure** compares two motors with the same rated point: 200 V, 50 A, 1500 rpm. The series motor has $R_a + R_f = 0.3\ \Omega$. From $E_a = 185$ V follows $K_aK_s = 185/(157.1\cdot50) = 0.0236$ and a rated torque of 58.9 N·m.

**Click 3.** The torque grows with $I_a^2$, so twice the torque needs only $\sqrt2$ times the current. The speed falls to 1025 rpm. The motor takes less power from the supply for a heavy load, which is good for a train that starts on a slope.

**Click 4.** With 1 % of the torque the current is 5 A. The flux is a tenth, and the speed would be ten times higher. The rotor breaks long before. This is the calculation behind the warning on the next slide.

The formula assumes linear iron. Above rated current the iron saturates, and the real torque is lower than $K_aK_sI_a^2$.

## 39. Series DC Motor
At low speed the torque is very large, at high speed it is small. Without saturation the torque falls with the square of the speed, $T \propto V_t^2/\omega^2$. Under a heavy load the motor slows down, so the power it takes rises much less than the torque.

Follow the curve to the right: if the load torque goes to zero, the speed grows without limit. No load means a small current, hence little flux, and a rotor with little flux must turn very fast to induce $E_a \approx V_t$. The rotor can burst from centrifugal force. So a series motor is always coupled firmly to its load, never with a belt that could slip off. Small universal motors survive because their own friction is a load.

## 40. Series DC Motor
Three views of the same motor.

- **Torque over current:** a parabola at first, $T_a \propto I_a^2$. When the iron saturates, the flux is constant and the curve becomes a straight line. The shaft torque $T_{sh}$ is smaller by the friction and core loss torque.
- **Speed over current:** about $1/I_a$, because the flux is proportional to $I_a$.
- **Speed over torque:** the curve for choosing the motor.

Compare with a shunt motor: twice the torque needs twice the current there. The series motor needs only $\sqrt{2} = 1.41$ times.

## 41. Series DC Motor
Traction is the classical use. A train needs its highest torque to start and a small torque at full speed, and that is the natural curve of the series motor. The load is always there, because the motor is geared to the axle. Cranes and hoists need the same high starting torque.

Two series motors that drive two axles also share the load well, since their speed changes strongly with torque. Modern trains use three-phase motors with inverters, which are programmed to a similar torque curve.

## 42. Series DC Generator
In a series generator the flux depends on the load current. Without load there is almost no voltage. With increasing load the voltage rises, until saturation and the resistive drop make it fall again. A consumer who wants a constant voltage cannot use this.

The rising part has special uses, for example as a booster in series with a long line, where the additional voltage compensates the drop of the line. The effect is also used in compound machines, on the next slide.

**The right figure** shows this characteristic at constant speed. $E_a$ is the magnetization curve, because the load current is also the field current. The terminal voltage is lower by $I_a(R_a+R_f)$. It rises from the remanent value to a maximum and then falls.

## 43. Compound DC Machines
Both windings sit on the same poles, so their ampere-turns add: $N_{sh}I_{sh} \pm N_{se}I_{se}$.

- **Cumulative** (plus): the flux grows with load. As a motor it has a high starting torque and still a finite no-load speed, thanks to the shunt field.
- **Differential** (minus): the flux falls with load. As a motor this may become unstable.

The figure shows the long shunt: the shunt field lies directly across the output, parallel to the armature **and** the series field together. In the short shunt it is connected across the armature only.

## 44. Compound DC Generators
The voltage of a shunt generator falls with load. A series winding adds flux with load and compensates the drop. The number of its turns decides the result.

- **Flat-compounded:** the voltage at full load equals the no-load voltage. The regulation is zero at this point; between them the voltage is slightly higher.
- **Over-compounded:** the voltage rises with load, to cover the drop of a long line.
- **Under-compounded:** falls a little.
- **Differentially compounded:** falls quickly and limits the current, which was useful for welding.

## 45. Example
Write down what is given before you start: shunt motor, rated shaft power 10 kW, 200 V, field resistance 40 Ω, constant friction loss 250 W. The load power depends on the speed: $P_l = 3.9\cdot10^{-3}n^2$ with $n$ in rpm.

A shunt field sees the full supply voltage, so one number follows at once: $I_f = 200/40 = 5$ A.

## 46. Example
At steady state the motor's shaft power equals the load power:

$$3.9\cdot10^{-3}\,n^2 = 10\,000 \;\Rightarrow\; n = \sqrt{2.564\cdot10^6} = 1601\ \text{rpm}$$

That is all: the load curve alone gives the speed when the power is known. In rad/s it is $\omega = 167.7$, and the shaft torque is $10\,000/167.7 = 59.6$ N·m.

## 47. Example
1. $I_f = 5$ A, so the table gives $E_a = 175$ V **at 1500 rpm**.
2. Correct for the speed: $E_a = 175\cdot1601/1500 = 186.8$ V.
3. The converted power covers output and friction: $P_{em} = 10\,000 + 250 = 10\,250$ W.
4. $I_a = P_{em}/E_a = 10\,250/186.8 = 54.9$ A.
5. $R_a = (V_t - E_a)/I_a = (200 - 186.8)/54.9 = 0.24\ \Omega$.

The two common mistakes are to forget the speed correction and to forget the 250 W.

## 48. Example
The terminals supply armature and field:

$$I_t = I_a + I_f = 54.9 + 5 = 59.9\ \text{A}$$

Input: $P_{in} = 200\cdot59.9 = 11\,973$ W. Efficiency: $10\,000/11\,973 = 83.5$ %.

Check with the losses: field $200\cdot5 = 1000$ W, armature $54.9^2\cdot0.24 = 723$ W, friction 250 W. The sum is 1973 W, which is exactly the difference of input and output.

## 49. Summary
One pair of equations, four field connections. Choose a connection below the figure. The other three curves stay in grey for comparison.

**As motor,** all four are matched at the rated point: 200 V, 50 A, 1500 rpm. **As generator,** they turn at constant speed and give 230 V without load, except the series machine.

- **Separately excited:** full control, needs a second supply.
- **Shunt:** nearly constant speed. As a motor on a constant voltage it has the same curve as the separately excited one, because the field current is constant too. As a generator its field current falls with $V_t$, so the voltage falls more.
- **Series:** high starting torque, dangerous without load, runs on AC. As a generator it has no field without load current.
- **Compound:** a mixture that you can design, for example for constant voltage. The shunt field limits the speed without load.

"Compound" means the cumulative connection here.

To solve any problem: draw the circuit, write where the field current comes from, take $E_a$ from the magnetization curve and correct it for speed, then use the power balance.

