## 2. Induction Motors
The induction motor needs no electrical connection to its rotor. A changing magnetic field induces voltages in the rotor conductors, currents flow because the conductors are short-circuited, and these currents feel a force in the same field.

Lenz's law gives the direction: the induced currents oppose their cause. The cause is the relative motion between field and conductor, so the force tries to remove this relative motion. The conductor is dragged along with the field.

When you watch the video, ask in every scene: what moves relative to what, and in which direction is the drag?

## 3. Operation Principle: Lenz Law and Eddy Currents
The disk starts to turn in the same direction as the magnet, without touching it. Aluminium is not magnetic, so there is no attraction. The moving field induces eddy currents in the disk, and the force on these currents pulls the disk along.

The disk always turns more slowly than the magnet. If both had the same speed, the disk would see a constant field, there would be no induced voltage, no current and no force. This speed difference is the slip, the key quantity of this lecture.

## 4. How to obtain the same effect without any moving parts?
Nobody wants to turn a magnet by hand. Three coils placed $120°$ apart and fed with three-phase currents produce a rotating field while all coils stand still. A conducting can or cylinder placed in the middle starts to turn.

The can works because it is a closed conducting shell, like the cage of a real motor. The torque is small, because the magnetic path is mostly air. A real motor adds laminated iron to the stator and rotor and leaves only a short air gap.

## 5. Induction Motors
Nikola Tesla and Galileo Ferraris developed the idea of the rotating field independently in the 1880s. The figure is from one of Tesla's patents. It shows a machine with several coils in the stator, fed by alternating currents with different phases.

The rotating field solved a large problem of that time. Alternating current was good for transmission, because transformers could change its voltage, but there was no practical motor for it. The links tell the story of the priority dispute.

## 6. Rotating MMFs
The three phase windings are displaced by $120°$ in space and their currents by $120°$ in time. The three pulsating waves add up to one wave of constant amplitude, $\frac{3}{2}F_{max}$, that travels around the gap.

Read the formula like this: the maximum is where $\theta - \omega t = 0$, so its position $\theta = \omega t$ moves with the constant speed $\omega$. The angle $\theta$ is an electrical angle. In the graph the three phase waves have changing heights, but the sum keeps its height and only shifts.

## 7. Rotating MMF, live
Each coloured arrow stays on the axis of its own phase and only changes its length and sign. The dark arrow is their sum. Its length stays constant while it turns.

Show only the sum to see the rotating magnet that the rotor feels. Then change the phase order from $abc$ to $acb$. The field turns the other way. This is how you reverse a three-phase induction motor: swap any two of the three supply wires.

## 8. Induction Motors
The reasons for the success of this machine:

- **Robust:** the rotor is a solid block of steel laminations and bars. There is no insulation or winding that can fail in the cage type.
- **No brushes, no field supply:** the rotor current is induced. Only the bearings wear out.
- **No magnets:** steel, copper and aluminium only, so it is cheap and does not lose its magnetism when it gets hot.

It also starts directly from the grid. The disadvantages are the losses in the rotor, a lagging power factor, and a speed that depends on the supply frequency.

## 9. 90 % of the motors used in industry are induction motors
Pumps, fans, compressors and conveyors run at an almost constant speed for thousands of hours per year. The induction motor fits this task: cheap, robust and connected directly to the grid. The figure of 90 % is a common estimate.

With a power electronic inverter the speed can be controlled as well, and the motor became suitable for cars. An induction motor without current has no magnetic drag, unlike a permanent magnet motor. That is useful when a car has two motors and one of them only rolls along.

## 10. Induction Motor: Stator Side
The stator is the same as in a synchronous machine: a laminated core with slots, and a three-phase winding spread over many slots. Its only task is to create a rotating field with a nearly sinusoidal shape in space.

- **Distributed:** several slots per pole and phase make the MMF more sinusoidal.
- **Double-layer:** each slot holds two coil sides, which allows short-pitched coils that reduce harmonics.

The number of poles is decided by the winding. It fixes the speed of the field. All the difference between a synchronous and an induction machine is in the rotor.

## 11. Induction Motor: Rotor Side
The wound rotor has a three-phase winding with the same number of poles as the stator. It is usually connected in star, and its three ends go to slip rings. Brushes connect them to the outside.

During starting, external resistors are connected to the rings. They limit the current and raise the starting torque. In normal operation the rings are short-circuited. Wind turbines use the same type with a converter at the slip rings (doubly fed induction generator).

The price is a more expensive machine with brushes that need maintenance.

## 12. Induction Motor: Rotor Side
The squirrel cage consists of bars in the rotor slots, short-circuited at both ends by rings. In small and medium motors the cage is made by casting aluminium directly into the slots. Large motors often use copper bars.

The bars need almost no insulation against the core, because the voltages are very low and the aluminium resistance is much lower than that of the path through the laminations. The cage has no fixed number of poles. It adapts itself to the pole number of the stator field.

## 13. Induction Motors
The name comes from the shape. The rotor winding without the iron looks like the exercise wheel of a squirrel: two rings connected by many bars.

In a real rotor you do not see the cage, because the spaces between the bars are filled with steel laminations. The steel carries the flux and transmits the torque to the shaft. The bars are slightly skewed. This reduces noise and torque ripple, because a bar does not pass a stator slot over its whole length at once.

## 14. Squirrel Cage Rotor: Short-circuited bars
Two ways to build the cage:

- **(a) Copper bars** are pushed into the slots and brazed or welded to the end rings. The resistance is lower, so the efficiency is higher. It costs more.
- **(b) Cast aluminium** is pressed into the slots in liquid form. Bars, end rings and fan blades become one piece in a single step.

The currents flow along a bar, through a section of the end ring and back through bars about one pole pitch away. The resistance of the end rings therefore belongs to the rotor resistance $r_2$.

## 15. Squirrel Cage Rotor: Short-circuited bars
The parts from left to right: single laminations, the complete rotor on its shaft with bearings, and a cage with the steel removed.

The laminations are thin and insulated from each other to reduce eddy currents in the core. Each has a ring of slots near its edge. Stacked with a small twist, the slots form the skewed channels that are filled with aluminium. In this rotor the bars are closed inside the steel, so only the end rings with the fan blades are visible in the finished part.

## 16. Some Definitions
- **Synchronous speed:** the speed of the rotating stator field. The supply frequency and the number of poles fix it, not the load.
- **Electrical speed:** $\omega_e = 2\pi f_s$, for 50 Hz it is 314 rad/s.
- **Mechanical speed:** the field moves over one pole pair in one period, so a machine with $p$ poles has $\omega_m = \omega_e/(p/2)$, or $n_s = 120f_s/p$ in rpm.

At 50 Hz: 2 poles 3000 rpm, 4 poles 1500 rpm, 6 poles 1000 rpm, 8 poles 750 rpm. A mistake to avoid: here $p$ is the number of poles and not of pole pairs.

**The figure** compares two windings on the same supply. The field moves by one pole pair per period. With two poles this is a full turn, with four poles only half a turn. In both cases a point on the rotor sees one north and one south pole per period, if the rotor stands still.

## 17. Slip
Slip is the speed difference between the field and the rotor, divided by the speed of the field. Use mechanical speeds for both or electrical speeds for both. The ratio is the same.

Example: a four-pole motor at 50 Hz turns at 1455 rpm. $s = (1500 - 1455)/1500 = 0.03$, or 3 %.

The reference is always the synchronous speed and not the rotor speed.

**The figure** shows this example after one second. The field has made 25 turns and the rotor 24.25. The rotor is 0.75 turns behind, which is 3 % of 25. After four seconds the field has overtaken the rotor three times.

## 18. Slip
Two limits to remember:

- $s = 1$: the rotor stands still, at the moment of starting or with a locked rotor.
- $s = 0$: the rotor turns with the field, an ideal state without load and friction.

The normal motor range is between 0 and 1, and at rated load the slip is a few percent. Two other ranges exist. A negative slip means that the rotor is driven faster than the field and the machine is a generator. A slip above 1 means that the rotor turns against the field, which is braking.

**The figure** puts slip and speed on one axis for a four-pole machine. The scales run in opposite directions: more speed means less slip. The rated point lies very close to synchronous speed.

## 19. omega_r = (1-s) omega_s
This is the definition of slip, solved for the rotor speed. From $s = (n_s - n_r)/n_s$ follows $n_r = n_s - sn_s = (1-s)n_s$.

Think of $n_s$ as divided into two parts: the rotor turns with $(1-s)n_s$, and the field passes the rotor bars with the remaining $sn_s$. The first part belongs to the mechanical power, the second to the induced voltage and the rotor losses. You will meet the factors $s$ and $1-s$ again in the power flow.

**The figure** shows these two parts for 1500 rpm and 3 % slip.

## 20. Frequency of the induced rotor currents: f_r
The rotor sees the field only through relative motion. The frequency in the rotor is the number of pole pairs that pass a bar per second.

- **Standing still (Click 2):** the field passes the bars with full speed, so $f_r = f_s$. The machine is a transformer with a short-circuited secondary and an air gap.
- **At synchronous speed (Click 4):** field and rotor move together. The flux through each rotor loop is constant, nothing is induced and $f_r = 0$.

## 21. Frequency of the induced rotor currents: f_r
The relative speed is $n_s - n_r = sn_s$. The frequency of the rotor is therefore

$$f_r = \frac{p(n_s - n_r)}{120} = s f_s$$

At 50 Hz and 3 % slip the rotor currents have only 1.5 Hz. That is why the core loss in the rotor iron is very small in normal operation.

**Click 2:** at $s = 0$ there is no induced voltage, so no rotor current and no torque.

The rotor currents also create a field. It turns with $sn_s$ relative to the rotor. The rotor itself turns with $(1-s)n_s$, so together the rotor field turns with $n_s$. Both fields move together, and the torque is steady at any speed.

**The figure** shows the induced voltage in one rotor phase at $s = 1$, $0.3$ and $0.1$. The frequency and the amplitude fall together, because both are proportional to the speed with which the field passes the bars. At rated slip the voltage would be too small to see in this scale.

## 22. How Fast Does the Rotor Field Turn?
Two fields can only produce a steady torque if the angle between them is constant. In a synchronous machine the rotor field is fixed to the rotor, so the rotor has to turn with $n_s$. In an induction machine the rotor field moves over the rotor and closes the gap by itself.

**Click 1:** the currents in the bars are a polyphase system with the frequency $f_r = sf_s$. They create a rotating field with the speed $120f_r/p$ relative to the rotor.

**Clicks 2 and 3:** add the speed of the rotor. The slip cancels.

**Numbers** for four poles and 50 Hz: at $s = 0.03$ the rotor turns with 1455 rpm, and its field moves over it with 45 rpm. At standstill the rotor field does all the work: 1500 rpm on a rotor that does not turn.

This explains why the induction motor starts by itself, and the synchronous motor on a fixed frequency does not.

## 23. Slip and Rotor Currents, live
The green arrow is the rotating flux, the black mark shows the rotor turning. A dot is a current out of the page, a cross into it, and the size shows the strength.

- Watch the field overtake the rotor. The current pattern turns with the field and not with the rotor.
- Set $s = 1$: the rotor stands still and both frequencies are equal.
- Set a small slip: the bar current has a low frequency, and its maximum is close to the axis of the flux, where the torque is effective. At large slip the current lags because of the rotor reactance, and strong currents give little torque.
- Set $s = 0$: all currents vanish. With negative slip they reverse.
- Choose **the rotor** as viewpoint: the field now turns slowly with the slip speed.

## 24. Force on One Rotor Bar
The figure shows the machine rolled out flat. The green field moves to the right with $v_s$, and the rotor follows more slowly. A dot is a current out of the page, a cross a current into the page.

**Click 1:** seen from the bar, the field moves with $v_s - v_r = sv_s$. The induced voltage is $Blv$ with this relative speed.

**Click 2:** the cage is a closed circuit, so a current flows. At small slip the rotor frequency is only a few hertz and the reactance can be neglected.

**Click 3:** below the north pole the current flows out of the page, below the south pole into it. Field and current change their sign together, so the force points to the right everywhere: in the direction of the field. This is Lenz's law, the rotor tries to follow. The force is proportional to the slip and vanishes at $s = 0$, which leads to the next slide.

**Click 4:** the values are typical for a four-pole motor of about 10 kW with a rotor radius of 75 mm: $v_s = 157\cdot 0.075 = 11.8$ m/s. $e = 0.8\cdot 0.15\cdot 0.03\cdot 11.8 = 42$ mV. $R_{bar}$ includes the share of the end rings. These are peak values below the middle of a pole. The average over a sine is half of it. With 40 bars and 25 N each the torque is $40\cdot 25\cdot 0.075 = 76$ Nm.

A few hundredths of a volt drive hundreds of amperes. That is why the bars need no insulation. In a real motor most of the force acts on the iron teeth and not on the bar in its slot, but the sum is the same.

## 25. Induction motors can't run at synchronous speed
A torque needs a current in the rotor bars. The current needs an induced voltage, and the voltage needs relative motion between field and bars. So the rotor must be a little slower than the field.

**The figure** is the 15 kW, 4-pole motor. The picture turns with the field, so the poles stand still and the rotor moves backwards with the slip speed. This is real time. One bar is yellow to make the motion visible. The green arrows are the flux in the air gap, the dots and crosses the currents in the bars.

- **Load 98 N·m** (rated torque): the rotor falls behind by 42 revolutions per minute. The currents are large.
- **Load 2 N·m** (only friction): the speed is 1499.2 rpm. The rotor falls behind very slowly, but it does not stop falling behind.
- **Held at 1500 rpm:** the bars stand still in the field. There is no voltage, no current and no torque. The load torque has nothing against it and slows the rotor down.

**Click 1.** The word asynchronous describes the rotor speed. The magnetic fields of the stator and the rotor always turn synchronously with each other.

## 26. Exercise
**a)** Electrical synchronous speed: $\omega_e = 2\pi\cdot 50 = 314.2$ rad/s.

**b)** Mechanical synchronous speed: $n_s = 120\cdot 50/6 = 1000$ rpm (104.7 rad/s).

**c)** Rotor speed: $n_r = (1 - 0.05)\cdot 1000 = 950$ rpm.

**d)** Rotor frequency: $f_r = 0.05\cdot 50 = 2.5$ Hz.

Check d) with the relative speed: the field passes the rotor with 50 rpm. With 3 pole pairs this is $50\cdot 3/60 = 2.5$ pole pairs per second.
