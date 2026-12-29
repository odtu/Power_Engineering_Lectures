## 2. Linear Motion
Newton's law describes every linear motion: the force that is left over accelerates the mass.

**Click 2.** We write $u$ for the speed, because $v$ is already the voltage. The motor force $f_{elec}$ acts forwards, the load force $f_{mech}$ against it. If both are equal, the speed is constant, not zero. This is a usual mistake: a constant speed needs a force only to overcome the load.

**Click 3.** The kinetic energy grows with the square of the speed. A car of 1500 kg at 100 km/h (27.8 m/s) stores $\frac12\cdot1500\cdot27.8^2=579$ kJ. A regenerative brake can recover a large part of it.

## 3. Rotational Motion
Rotation follows the same law with other names: force becomes torque, mass becomes moment of inertia, speed becomes angular speed.

**Click 2.** This equation of motion is the most important one of the course:
$$T_{elec}-T_{mech}=J\frac{d\omega}{dt}$$

It answers most questions about a drive. How long does the start take? With a constant torque difference, $t=J\omega/(T_{elec}-T_{mech})$. Example: $J=0.1$ kg·m², 157 rad/s and 20 N·m of extra torque give 0.79 s.

**Click 3.** Always insert $\omega$ in rad/s, both here and in $P=T\omega$.

## 4. Moment of Inertia
The moment of inertia tells how difficult it is to change a rotation: $J=\int r^2\,dm$. Its unit follows from the integral: kg·m².

The distance counts twice. A mass at twice the radius contributes four times as much.

The rope walker uses this. The long pole has most of its mass far from his body, so his total inertia is large. When he starts to tilt, a small torque from gravity turns him only slowly, and he has time to correct it.

## 5. Importance of Inertia in Drive Systems
Inertia can help or disturb.

- An old one-cylinder diesel engine gives one power stroke in two turns. The **flywheel** takes energy during the stroke and gives it back during the rest, so the speed stays nearly constant: $\Delta W=J\,\omega\,\Delta\omega$. A larger $J$ gives a smaller speed ripple.
- For a servo drive a large $J$ is a **disadvantage**. The acceleration $T/J$ becomes small and the drive reacts slowly.
- When the drive stops, the stored energy $\frac12J\omega^2$ must go somewhere: into a resistor (dynamic braking), or back to the grid or battery (regeneration).

## 6. What is the most common shape in electric motors?
Almost all rotors are cylinders, because the air gap must be the same all around.

**Click 3.** Divide the cylinder into thin tubes with the radius $r$ and the thickness $dr$. Each has the mass $\rho\,2\pi rL\,dr$:
$$J=\int_0^R r^2\,\rho\,2\pi rL\,dr=\rho\frac{\pi}{2}R^4L$$

**Click 4.** With $M=\rho\pi R^2L$ this becomes $\frac12MR^2$.

A steel rotor with $R=5$ cm and $L=15$ cm has $M=9.2$ kg and $J=0.0116$ kg·m². Double the radius and $J$ grows by a factor of 16, while the torque grows only by 4. Fast servo motors are therefore long and thin.

## 7. Rotational Inertia of Different Shapes
All formulas have the form $J=k\,M\,R^2$ (or $L^2$). The factor $k$ tells where the mass is.

- **Thin ring**: all the mass is at the radius $R$, so $k=1$, the largest possible value.
- **Solid cylinder**: $k=\frac12$, because much of the mass is near the axis.
- **Solid sphere**: $k=\frac25$. **Hollow shell**: $k=\frac23$.
- **Rod**: $\frac{1}{12}ML^2$ about the centre, but $\frac13ML^2$ about the end, four times as much.

The two rods show that $J$ belongs to a body *and* an axis. The parallel-axis theorem connects them: $J=J_{centre}+Md^2=\frac{1}{12}ML^2+M\left(\frac L2\right)^2=\frac13ML^2$.

## 8. Comparison of Different Shapes
All bodies start together, but they do not arrive together. The potential energy $Mgh$ is divided between the forward motion and the rotation:
$$Mgh=\tfrac12Mv^2+\tfrac12J\omega^2 \quad\Rightarrow\quad a=\frac{g\sin\theta}{1+k}$$

Mass and radius cancel; only the factor $k$ of the previous slide counts. The order at the bottom is:

1. the sliding cube without friction ($k=0$),
2. the solid sphere ($k=0.4$),
3. the solid cylinder ($k=0.5$),
4. the hollow sphere ($k=0.67$),
5. the ring ($k=1$).

The ring is the slowest because half of its energy goes into the rotation.

## 9. Analogy between mechanical & electrical systems
Mechanical and electrical systems follow the same differential equations, so each mechanical element has an electrical partner. There are two ways to choose the partners.

- **Mobility analogy**: force ↔ current, speed ↔ voltage. The damper is a resistor, the spring an inductor, the mass a capacitor.
- **Impedance analogy**: force ↔ voltage, speed ↔ current. The damper is a resistor, the spring a capacitor, the mass an inductor.

The arrows in the drawings show which quantity goes *through* the element and which lies *across* it. The mobility analogy keeps the shape of the system: parts that move with the same speed become elements at the same node. The equivalent circuit of the motor shaft uses it. Never mix the two.

## 10. Analogy between mechanical & electrical systems
The left system has a mass with a spring and a damper, the right one is a series RLC circuit. The equations have the same form.

$$F=M\frac{d^2x}{dt^2}+B\frac{dx}{dt}+Kx\qquad V=L\frac{di}{dt}+Ri+\frac1C\int i\,dt$$

Replace $dx/dt$ by the speed and compare term by term: $F\leftrightarrow V$, $M\leftrightarrow L$, $B\leftrightarrow R$, $K\leftrightarrow 1/C$. This is the impedance analogy of the previous table.

All results for the RLC circuit can be used at once. The resonance $\omega_0=\dfrac{1}{\sqrt{LC}}$ becomes $\omega_0=\sqrt{\dfrac{K}{M}}$.

## 11. Motor with Load Inertia
Motor and load are two rotating masses, connected by a shaft. The motor develops $T_{em}$ in the direction of rotation, the load torque $T_L$ acts against it, and the shaft transmits $T_{shaft}$.

If the shaft is **rigid**, both sides have the same speed and
$$T_{em}-T_L=(J_m+J_L)\frac{d\omega}{dt}$$

A real shaft is **elastic**. It twists by an angle proportional to its torque: $T_{shaft}=K(\theta_m-\theta_L)$. Then $\omega_m$ and $\omega_L$ can differ for short times, and the system can oscillate. The next slide gives the circuit for this case.

## 12. Motor with Shaft: Equivalent Circuit
Here torque is the current and speed is the voltage (mobility analogy). Follow the path of the motor torque: a part accelerates the motor and flows into $J_m$, the rest, $T_{sh}$, goes through the shaft.

The nodes give the equations of motion:
$$T_{em}=J_m\frac{d\omega_m}{dt}+T_{sh}\qquad T_{sh}=J_\ell\frac{d\omega_\ell}{dt}+B\omega_\ell+T_\ell$$

and the inductor $1/K$ gives the shaft: $\omega_m-\omega_\ell=\dfrac1K\dfrac{dT_{sh}}{dt}$.

The circuit is a π-section low-pass filter. Fast torque pulsations of the motor do not reach the load; slow changes pass. Near the resonance of $J_m$, $1/K$ and $J_\ell$ the filter amplifies instead. A stiff shaft (large $K$) is a small inductance and moves the resonance to a higher frequency.

## 13. Reading Materials
These pages repeat the analogies and the models of simple mechanical systems. The first and the fourth explain the analogies, the second and the fifth build first-order models step by step, and the last measures the dynamics of a real motor. Use them if the equivalent circuit of the previous slide is not clear.

## 14. Dynamics of Mechanical Systems: Resonance
A system with a mass and a spring has a natural frequency. If the exciting force has the same frequency, it adds energy in every cycle, and the amplitude grows until the friction takes away as much as the force brings in.

- Far **below** resonance the spring decides: the amplitude is nearly constant.
- **At** resonance only the damping limits the amplitude.
- Far **above** resonance the mass decides: it cannot follow, and the amplitude falls.

In drives, the excitation comes from the torque ripple of the motor, from an unbalanced rotor or from the load. A variable-speed drive passes through many frequencies, so it may have to skip certain speeds.

## 15. Torsional resonance of a shaft, live
Two inertias on an elastic shaft, the model of slide 12. The motor torque has a ripple with an adjustable frequency. The angles are magnified and the motion is slowed down.

The natural frequency is
$$f_0=\frac{1}{2\pi}\sqrt{K\left(\frac{1}{J_m}+\frac{1}{J_L}\right)}$$
With the first settings: $\frac{1}{2\pi}\sqrt{1000\,(10+5)}=19.5$ Hz.

**Try it**

- Start at a low frequency: both discs swing together, and the shaft hardly twists.
- Move to 19.5 Hz: the discs swing **against** each other. The shaft torque becomes many times larger than the ripple. Shafts and couplings break in this way.
- Go to 50 Hz: the load stands almost still. The motor inertia absorbs the ripple.
- Make the shaft stiffer: the resonance moves to the right. A factor of 4 in $K$ doubles $f_0$.

## 16. Resonant Modes
A body with distributed mass and stiffness, such as a beam or a shaft, has not one natural frequency but many. Each has its own **mode shape**: the first mode bends in one arc, the second has a point in the middle that stands still, and so on.

Watch for these still points (nodes) in the videos. A force at a node cannot excite that mode, and a sensor at a node cannot see it. In a motor the stator can also vibrate in such modes; that is the hum you hear.

## 17. Frictional Forces: Damping
A damper produces a force against the motion and proportional to the speed, $F=Bv$. It takes the power $Fv=Bv^2$, just as a resistor takes $Ri^2$.

The picture shows a mass that is released and swings back to rest. Three cases exist:

- **Underdamped**: it overshoots and oscillates, as here.
- **Critically damped**: the fastest return without overshoot, $B=2\sqrt{KM}$.
- **Overdamped**: a slow return.

A shock absorber should be close to the critical case. With a worn one the car keeps bouncing. Tall buildings use the same idea against wind and earthquakes.

## 18. Dynamic Equations: Ideal Spring
The spring force grows with the displacement from the rest position $x_0$ and pulls back towards it. A spring stores energy, $W=\frac12k(x-x_0)^2$, and returns all of it.

The mass and the spring exchange their energy: at the end points all of it is in the spring, in the middle all of it is in the motion. Without friction this continues for ever, with $\omega_0=\sqrt{k/M}$.

The comparison with the inductor belongs to the mobility analogy: $v=\dfrac1k\dfrac{df}{dt}$ has the same form as $v=L\dfrac{di}{dt}$. A shaft is a spring for rotation: $T=K(\theta_1-\theta_2)$.

## 19. Frictional Forces: Coulomb friction
Coulomb friction appears where dry surfaces slide on each other. Its size depends on the pressing force, $F=\mu N$, but not on the speed. Only its sign follows the direction of motion: it always acts against it.

$$F=F_C\,\text{sign}(v)$$

The jump at zero speed makes it nonlinear. No resistor behaves like this; the electrical partner would be a voltage drop that is constant and changes sign, like two antiparallel diodes. The power loss is $F_Cv$, proportional to the speed.

## 20. Frictional Forces: Viscous friction (Damping)
Viscous friction comes from a fluid between the surfaces, for example the oil film in a bearing. The layers of the fluid slide over each other, and the force is proportional to the speed: $T=B\omega$, with $B$ in N·m·s/rad.

This is the linear friction of the equations, and the partner of an ohmic resistor. The slope of the line is $B$. The loss grows with the square of the speed: $P=B\omega^2$. At zero speed there is no viscous friction at all.

## 21. Frictional Forces: Static friction
The friction of a real bearing has three parts, $T_F=T_S+T_C+T_B$:

- **Stiction** $T_S$: the surfaces stick together at rest. A higher torque is needed to start the motion than to keep it.
- **Coulomb friction** $T_C$: the constant distance between the solid and the dashed line at higher speed.
- **Viscous friction** $T_B=B\omega$: the dashed line.

Between zero and low speed the curve *falls*, because the oil film builds up and separates the surfaces. A falling curve is dangerous for slow positioning. The body sticks, the force builds up, it jumps, and it sticks again. This stick-slip makes a door squeak and a slow axis jerk.

## 22. Frictional Forces: Coulomb + Viscous
Most calculations use this simple model: a constant part that changes its sign, plus a part proportional to the speed.
$$T_F=T_C\,\text{sign}(\omega)+B\omega$$

The figure has no peak at zero speed, so the stiction is neglected here. The model has only two parameters. You can measure them: run the motor without load at several constant speeds and note the torque. The points form a straight line; its slope is $B$ and its value at zero is $T_C$.

In a simulation the jump at zero speed causes trouble, because the sign changes in every step. The Simulink block solves this.

## 23. Dynamic Equations: Mechanical Side
All parts together: the motor force must accelerate the mass, overcome the friction, stretch the spring and move the external load.
$$f_{mech}=M\frac{d^2x}{dt^2}+B\frac{dx}{dt}+k(x-x_0)+f_{external}$$

(The second derivative is $d^2x/dt^2$; the slide has the 2 in the wrong place.)

Read it as a list of forces, each with its own character: $M$ reacts to acceleration, $B$ to speed, $k$ to position. For a rotating system replace $M$, $x$ and $f$ by $J$, $\theta$ and $T$. Which terms are important depends on the machine: a fan has no spring, a valve actuator has a strong one.

## 24. Windage Torque
A rotor also moves air. At high speed the flow is turbulent and the force grows with the square of the speed.

**Click 1.** $T\propto\omega^2$. **Click 2.** The power is $P=T\omega\propto\omega^3$.

Twice the speed needs eight times the power for the windage. It is small in a normal motor, but in a turbogenerator at 3000 rpm it is an important loss. This is one reason to fill large generators with hydrogen: it has less than one tenth of the density of air, and the windage falls with the density.

## 25. Example: Drag Force in a Car
The drag force of a car depends on the air density $\rho$, the front area $A$, the shape $C_D$ and the square of the speed. Calculate both cars at 100 km/h (27.8 m/s) with $\rho=1.2$ kg/m³:

- Vehicle A, $A=3$ m², $C_D=0.6$: $F=833$ N, $P=Fv=23.1$ kW.
- Vehicle B, $A=3$ m², $C_D=0.35$: $F=486$ N, $P=13.5$ kW.

The better shape saves 42 % of this power. The chart on the left shows how the average $C_D$ of cars fell from about 0.8 in 1920 to 0.3 and less.

Because $P\propto v^3$, driving at 130 instead of 100 km/h needs 2.2 times the power against the air. This is the main reason why the range of an electric car falls on the motorway.

## 26. Drag Coefficient
Look at the numbers before you trust your eyes. The sports car with the sharp edges has $C_D=0.42$, more than both station wagons, at 0.39 and 0.32. Its wing presses the car to the road, and this costs drag.

What counts is the rear end. If the air can close smoothly behind the car, little turbulence remains.

For the force you need the product $C_DA$. A low car with a poor $C_D$ can still have a small force, because its front area is small.

## 27. Drag Coefficient Comparison
All shapes have the same front area; only the form differs.

- **Sharp front, flat back** (cube 1.05, short cylinder 1.15): the air separates at the edges and leaves a large turbulent wake with low pressure, which pulls the body back.
- **Sphere** 0.47 and **half-sphere** 0.42: the round front helps, but the wake remains.
- **Streamlined body** 0.04: the long tail lets the air close again. Its drag is 25 times smaller than that of the cube.

So the tail matters more than the nose. The half-body on the ground has 0.09, and this is close to the ideal for a car.

## 28. Coupling Mechanisms: Direct Coupling
A coupling connects the shaft of the motor with the shaft of the load. This one is rigid in the direction of rotation and transmits a high torque: two hubs sit on the shaft ends, and bolts hold the two halves together.

A stiff coupling moves the torsional resonance to a high frequency, which is good for control. It needs good alignment. If the shafts are not in one line, the coupling bends them in every turn and the bearings suffer. Types with gear teeth inside the sleeve accept a small misalignment.

## 29. Coupling Mechanisms: Direct Coupling
The two metal hubs have jaws that reach into each other, and a plastic or rubber star (blue) sits between them. The star transmits the torque by pressure.

The elastic star accepts small errors of alignment, damps vibrations and absorbs shocks. It also makes the connection softer, so the resonance frequency falls. If the star breaks, the metal jaws still touch and transmit the torque. This is useful for a hoist, where the load must not fall.

## 30. Coupling Mechanisms: Direct Coupling
A spiral cut turns a solid piece of metal into a spring that is flexible in bending but still fairly stiff in torsion. It accepts misalignment and has no play, because it is one piece.

This makes it a good choice for encoders and small servo motors, where the measured angle must be exact. The torque is limited, since the thin spiral would break under a high load.

## 31. Coupling Mechanisms
A motor is small when it runs fast, but most loads turn slowly. The gearbox connects both. With the ratio $N=\omega_{in}/\omega_{out}$ and no losses:
$$T_{out}=N\,T_{in}\qquad P_{out}=P_{in}$$

The inertia of the load appears at the motor divided by $N^2$. The kinetic energy shows why: $\frac12J_L\omega_{out}^2=\frac12\dfrac{J_L}{N^2}\omega_{in}^2$. It works like the impedance on the other side of a transformer.

A real gearbox loses a few percent per stage and has some play between the teeth (backlash).

## 32. Gear ratio and load inertia, live
Which gear ratio accelerates a load fastest? The motor torque reaches the load as $NT$, but the motor must also accelerate itself, and its inertia appears at the load as $N^2J_m$:
$$\alpha_L=\frac{N\,T}{N^2J_m+J_L}$$

- **Small $N$**: the torque at the load is too small.
- **Large $N$**: the motor turns very fast and uses most of its torque for its own rotor.
- **Best**: $N=\sqrt{J_L/J_m}$. Then the reflected load inertia $J_L/N^2$ equals $J_m$. This is *inertia matching*.

With the first settings the best ratio is 7.1 and the acceleration rises from 9.3 to 17.7 rad/s². The maximum is flat, so a ratio between 5 and 10 is nearly as good. This holds for pure acceleration; with a load torque the best ratio is larger.

## 33. Coupling Mechanisms
The pinion is the small gear on the shaft, the rack is the straight toothed bar. The pinion with the radius $r$ turns rotation into linear motion:
$$v=\omega r\qquad F=\frac{T}{r}$$

A mass $M$ on the rack appears at the shaft as the inertia $J=Mr^2$, because $\frac12Mv^2=\frac12Mr^2\omega^2$. A small pinion gives a high force and a small reflected inertia, but a low speed.

Examples are machine tools with a long stroke and the steering of a car. For short, exact movements a ball screw is common.

## 34. Coupling Mechanisms
A belt connects two pulleys with the radii $r_1$ and $r_2$. The belt speed is the same on both, so $\omega_1r_1=\omega_2r_2$, and the ratio is $N=r_2/r_1$.

The V-shape presses the belt into the groove and increases the friction, and several belts side by side transmit more power. Belts are cheap, quiet, need no oil and bridge a distance between the shafts. If the load blocks, the belt slips and protects the motor.

The disadvantages: a small slip in normal operation, wear, and a permanent radial force on the bearings because of the belt tension. A toothed belt has no slip.

## 35. Coupling Issues
Three mechanical problems damage drives:

- **Misalignment**: the shafts are not in one line. The coupling bends them in every turn, which produces vibration at one and two times the speed, and wears the bearings.
- **Unbalance**: the centre of mass is not on the axis. The force $m\,e\,\omega^2$ rotates with the shaft and grows with the square of the speed. Rotors are balanced by adding or removing small weights.
- **Critical speed**: the rotation frequency meets the bending resonance of the rotor. Large machines pass through it quickly during the start and never stay there.

Vibration sensors detect all three early, often by the frequency at which they appear.

## 36. Load Types: Centrifugal Loads (Pump, Fan...)
Pumps and fans move a fluid, and the torque grows with the square of the speed, the power with the cube. This load is the best argument for a variable-speed drive.

Suppose a pump must deliver only 80 % of its flow. The old way runs the motor at full speed and closes a valve. With a drive, the speed falls to 80 % and the power to $0.8^3=51\,\%$.

The starting torque is low, so the start is easy. Take care above the rated speed: at 110 % speed the pump needs $1.1^3=1.33$ times the power, and the motor is overloaded. (The constants $k$ in the two formulas are the same number if $T=k\omega^2$.)

## 37. Constant Power Loads
A winder must pull the paper with constant tension $F$ at a constant speed $v$. So $P=Fv$ is constant.

While the roll grows, its radius $r$ increases. The motor must turn more slowly, $\omega=v/r$, and needs more torque, $T=Fr$. Hence
$$T=\frac{P}{\omega}$$

If the full roll has five times the radius of the empty core, the motor needs a speed range of 1:5 and five times the torque at the lowest speed. It must be sized for the highest torque *and* the highest speed, although both never appear together. Machine tool spindles behave in the same way.

## 38. Constant Torque Loads
A piston compressor works against a nearly constant pressure, so the average torque does not depend on the speed, and the power is proportional to the speed.

Within one turn the torque changes strongly: high during compression, low during suction. The large pulley is also a flywheel and smooths the speed.

Compare this load with a pump. At half speed the pump needs one eighth of the power, the compressor one half. A constant-torque load also demands full torque at zero speed, so the motor needs full current while its fan hardly turns. At low speed it needs separate cooling.

## 39. Constant Torque Loads: Conveyors
A conveyor belt carries a mass at constant speed. The torque comes from friction in the rollers and, on a slope, from the weight. It does not depend on the speed.

At the start two effects add: the static friction is higher than the sliding friction, and the belt with all its load must accelerate. The start can need about twice the running torque. An induction motor connected directly to the grid gives a sudden jerk; a drive raises the speed slowly and keeps the belt from slipping.

## 40. Constant Torque Loads: Crane Hoists
The rope carries the weight at all times, even at standstill, so the main part of the load torque is constant:
$$T_{load}=B\,\omega+T_{mech}\qquad T_{mech}=m\,g\,r$$

Example: 800 kg on a drum with $r=0.5$ m needs $800\times9.81\times0.5=3.9$ kN·m just to hold the load.

The weight pulls in the same direction whether the load goes up or down. When it goes down, the weight drives the motor, and the motor must brake it. The drive therefore needs both signs of speed and both signs of torque: four quadrants. A mechanical brake holds the load when the power fails.

## 41. Constant Torque Loads: Crane Hoists
The product $P=T\omega$ tells whether the machine is a motor or a generator.

- **Quadrant 1**, hoisting: speed and torque upwards. $P>0$, motor.
- **Quadrant 2**: the load still moves up, but the torque acts downwards to stop it. $P<0$, braking.
- **Quadrant 3**, power lowering: the motor pushes downwards, needed when the hook is empty or a counterweight is heavier. $P>0$, motor.
- **Quadrant 4**, overhauling: the load moves down, the torque still acts upwards to hold it. $P<0$, braking.

In quadrants 2 and 4 the energy flows from the load to the drive. The converter must send it back to the grid or burn it in a resistor. A simple diode rectifier at the input cannot return it.

## 42. Four-quadrant hoist, live
The hoist repeats one cycle: up, stop, down, stop. The black point is the operating point; the green or orange area marks the quadrant, and the curves on the right show speed, torque and power.

- With 800 kg the torque stays positive: the point changes only between quadrant 1 (up) and 4 (down). Lowering returns energy.
- Reduce the load to 100 kg. Now the acceleration needs more torque than the weight, the torque changes its sign, and the point visits all four quadrants.
- Add a counterweight of 500 kg to a load of 500 kg, as in an elevator. Only acceleration and friction remain, and the power is much smaller.
- A shorter acceleration time increases the torque peaks: $T=mgr+J\,\dfrac{d\omega}{dt}+B\omega$.
