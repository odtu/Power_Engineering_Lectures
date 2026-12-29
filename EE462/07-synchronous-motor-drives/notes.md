## 2. A Not Very Short Review
The link leads to the EE362 lectures. For this chapter you need three things from them: the rotating field of a three-phase winding, the equivalent circuit and phasor diagram of the synchronous machine, and the torque as a function of the load angle. The next slides repeat them with the symbols used for drives.

## 3. Equivalent Circuit
One phase of a non-salient synchronous motor. The current $\mathbf{I}_a$ enters the terminal, so motor operation is positive.

- $\mathbf{E}_{fa}$ is induced by the rotor field (magnets or field winding) and is proportional to the speed.
- $L_a$ represents the flux that the stator currents send across the air gap. Its voltage is $\mathbf{E}_{sa} = j\omega L_a\mathbf{I}_a$.
- $\mathbf{E}_{ag,a} = \mathbf{E}_{fa}+\mathbf{E}_{sa}$ is the voltage induced by the total air-gap flux.
- $L_{ls}$ and $R_s$ are the leakage inductance and the resistance of the winding.

The synchronous inductance is $L_s = L_{ls}+L_a$. In a drive the frequency $\omega$ is a variable, so $\mathbf{E}_{fa}$ and all reactances grow with the speed.

## 4. Phasor Diagrams
Read the diagram in two halves. The green phasors are fluxes: the rotor flux $\phi_{fa}$ and the stator flux $\phi_{sa}$, which is in phase with $\mathbf{I}_a$, add up to the air-gap flux $\phi_{ag,a}$. The blue phasors are voltages. Each flux induces a voltage 90° ahead of itself, because $e = d\lambda/dt$. The voltage triangle is therefore the flux triangle turned by 90° and scaled by $\omega$.

The angle $\delta$ lies between the rotor flux and the stator flux and decides the torque:

$$T_{em} = k\,\phi_f\,I_s\sin\delta$$

$\mathbf{I}_a$ leads $\mathbf{E}_{fa}$ by $\delta-90^\circ$. In this example $\delta$ is larger than 90°, so a part of the stator flux opposes the rotor flux and weakens the field.

## 5. Phasor Diagrams
This diagram continues from the air gap to the terminals. Add the drop on $R_s$ and $L_{ls}$ to $\mathbf{E}_{ag,a}$ and you get the terminal voltage $\mathbf{V}_a$, which the inverter must deliver.

Two angles are marked. $\theta_p$ lies between $\mathbf{I}_a$ and the air-gap voltage, $\theta_a$ between $\mathbf{I}_a$ and the terminal voltage, so $\cos\theta_a$ is the power factor at the terminals. The unnamed small angle is the position of $\mathbf{E}_{ag,a}$ from the reference $\mathbf{E}_{fa}$.

The electromagnetic power is $3E_{fa}I_a\cos(\delta-90^\circ)$. The leakage drop does not contribute to it.

## 6. Maximum Torque
With $T_{em} = k\,\phi_f I_s\sin\delta$ the torque for a given current is largest at $\delta = 90^\circ$. Then $\mathbf{I}_a$ is in phase with $\mathbf{E}_{fa}$, and the power per phase is simply $E_{fa}I_a$. All of the current produces torque, so the copper loss for a given torque is a minimum.

The word load angle has a different use for generators. There the voltage is fixed, and $\delta$ between $\mathbf{V}$ and $\mathbf{E}_f$ must stay well below 90° because of stability. Here the current is controlled and the angle is held by the inverter. Nothing can fall out of step, so 90° is a normal operating point.

The air-gap flux is larger than the rotor flux. The terminal power factor is lagging.

## 7. Maximum Torque: derivation
The power that is converted is the product of the induced voltage and the current in phase with it. In the phasor diagram the angle between them is $\delta-90^\circ$, and $\cos(\delta-90^\circ) = \sin\delta$.

**Click 1:** the induced voltage is proportional to rotor flux and speed. The speed cancels when the power is divided by $\omega_m$. The torque does not depend on the speed, only on flux, current and angle.

**Click 2:** read the result the other way round. If the load asks for a certain torque, the current must be $I_a \propto 1/\sin\delta$, and the copper loss grows with its square.

**Click 3:** $1/\sin^2 60^\circ = 1.33$. Near 90° the curve is flat: an error of 5° costs less than 1 %. At 30° the loss is four times as large. The machine is non-salient here. At the end of the lecture a rotor with saliency moves the best angle beyond 90°.

## 8. Can you notice the similarity to DC Motor?
Rotor flux and stator flux stand at right angles. In a dc motor the commutator holds the armature MMF at right angles to the field, whatever the speed. There $E = k\phi\omega$ and $T = k\phi I$.

Here the same two equations hold: $E_{fa} \propto \phi_f\,\omega$ and $T \propto \phi_f I_s$. The torque is proportional to the current, and the field is not influenced by it as long as $\delta = 90^\circ$. An ac machine controlled this way behaves like a separately excited dc motor without brushes. The rest of the lecture explains how the angle is held.

## 9. Sinusoidal Synchronous Motor Drives
PMAC stands for permanent magnet ac motor with sinusoidal back-emf. The power processing unit is a rectifier and an inverter. The controller receives the wanted torque or speed and the measured rotor position $\theta_m(t)$.

The position is essential. The currents must be sinusoidal functions of the rotor angle, not of time, so that the stator field turns with the rotor and stays 90° ahead. If the load brakes the rotor, the frequency of the currents falls with it. Such a machine cannot lose synchronism, and the word self-controlled is used for it. An induction motor with V/f control does not need this information, because the slip adjusts itself.

## 10. Sinusoidal Synchronous Motor Drives
From left to right: the speed error passes the speed regulator, which gives the torque reference $T_{em}^*$. The next block computes the current references from the torque and the rotor angle $\theta$. The equation numbers belong to the textbook from which the figure was taken. In essence, with $\delta = 90^\circ$:

$$\hat I_s^* = \frac{T_{em}^*}{k_T},\qquad i_a^* = \hat I_s^*\cos(\theta + 90^\circ)$$

and phases b and c follow 120° later and earlier.

Only two references are computed. The third is $i_c^* = -(i_a^*+i_b^*)$, since the three currents of a motor without neutral wire add up to zero. The current-regulated inverter then forces the real currents to follow, within a tolerance.

## 11. Current Regulated VSI
Phase A of the inverter is one leg. When $T_{A+}$ is on, terminal A is connected to $+V_d$ and the current rises. When $T_{A-}$ is on it falls. The rule is simple: allow the current to move inside a band around the reference and switch whenever it touches the border.

- Upper border reached: turn on $T_{A-}$, so $v_{AN} = 0$.
- Lower border reached: turn on $T_{A+}$, so $v_{AN} = V_d$.

The current is a zigzag inside the band and the pulses follow automatically, no carrier is needed. The pulses are wide near the positive peak, where the back-emf is high and the current rises slowly but falls quickly.

## 12. Current Regulated VSI
The block diagram of the same idea for one phase. The measured current is subtracted from the reference, and the error $i_\varepsilon$ enters a comparator with hysteresis. The output of the comparator is the gate signal. The dashed lines are the identical signals of phases B and C.

Hysteresis is necessary. A comparator without it would switch infinitely fast, because the error crosses zero after every switching action. The width of the band is a compromise: a narrow band gives a clean current and a high switching frequency.

The measuring point is a current sensor in the output line. Two sensors are enough for three phases.

## 13. Current Regulated VSI
The whole chain in one figure. The torque reference is divided by the torque constant $k_T$ and gives the current amplitude $\hat I_s^*$. The second block multiplies it by the sine of the rotor position and creates the three references. Each phase has its own hysteresis comparator, whose output $q_A(t)$ moves the switch of the leg.

The two tasks are separated. The amplitude decides the torque, the position sensor decides the phase. The angle between stator and rotor field stays at 90° for every torque and speed, up to the speed at which the back-emf approaches the available voltage. Above it the inverter cannot force the current any more.

## 14. Hysteresis current control, live
The upper chart shows reference, band and actual current, the middle one the leg voltage, the lower one the switching frequency of each cycle.

- Halve the band: the ripple halves and the frequency about doubles.
- Look at the frequency within one period. It is not constant. It is highest where the back-emf is near zero, because then the voltage across the inductance is $V_d/2$ in both directions, and lowest near the peak of the back-emf.
- Raise the back-emf. The rise of the current near the peak becomes slow, since little voltage is left for the inductance.

The variable switching frequency is the main weakness of the method: losses and noise are hard to predict. Many drives therefore use PI current controllers with a fixed carrier.

## 15. Similarities between a DC motor and Synchronous Machines
The field poles stand still, so $\phi_f$ points from the N pole to the S pole and does not move. The armature turns, but the commutator changes the connections of the coils so that the current pattern in space also stands still. The conductors on the left always carry current into the page and those on the right out of the page. Their flux $\phi_a$ points downwards, 90° from $\phi_f$.

Check the torque: under the N pole the field points to the right and the current into the page. The force $\mathbf{i}\times\mathbf{B}$ points down on the left side and up on the right side, so the rotor turns anticlockwise. The commutator is a mechanical position sensor and a mechanical inverter in one part.

## 16. Similarities between a DC motor and Synchronous Machines
Now the arrangement is turned inside out. The magnet is on the rotor and its field $\vec B_r$ turns with the speed $\omega_m$. The winding is on the stator, and the inverter feeds it so that $\vec i_s$ turns with the same speed, 90° ahead of the magnet.

An observer who sits on the rotor sees both vectors standing still, exactly like in the dc motor. The rotor field tries to align with $\vec i_s$, which runs away at the same speed, and so the torque is constant.

Advantages over the dc motor: no brushes to wear, no sparks, the copper losses arise in the stator where cooling is easy, and higher speed is possible. The price is an inverter and a position sensor.

## 17. The stator field leads the magnet, live
- Leave *turns with the rotor* and move $\delta$. At 90° the torque is maximum. At 0° or 180° the current only strengthens or weakens the flux, and the torque is zero.
- The phase currents alternate all the time, while $i_d$ and $i_q$, their components seen from the rotor, stay constant. The torque depends on $i_q$ only.
- Choose *turns 22 % faster*. The angle runs through all values, the torque alternates and its average is zero. This is what happens when a synchronous motor is connected directly to a 50 Hz mains at standstill, and why it cannot start by itself.

## 18. Speed Sensors
All three sensors measure position; the speed is its derivative. A sinusoidal machine needs the angle continuously, with an error of about a degree or less, so it uses a resolver or an encoder. A BLDC motor with trapezoidal back-emf only needs to know in which of six sectors the rotor is, and three Hall switches are enough.

There are also sensorless drives. They calculate the rotor position from the measured currents and voltages, mostly through the back-emf. This works well at medium and high speed. At standstill the back-emf is zero and other methods are needed.

## 19. Resolver
A resolver is a small transformer whose coupling depends on the rotor angle. Two stator windings stand at right angles. In the connection of the figure they are fed with $\cos\phi$ and $\sin\phi$, where $\phi = \omega t$ is the phase of the excitation. The rotor winding sees the combination and delivers $\sin(\phi-\theta)$: the rotor angle $\theta$ appears as a phase shift. A second, rotary transformer brings the signal out, so there are no brushes.

The opposite connection is also common. The rotor is excited with a carrier of a few kHz, and the stator windings give $\sin\theta$ and $\cos\theta$ as amplitudes. A converter circuit calculates $\theta = \arctan(\sin\theta/\cos\theta)$.

The ratio of two signals is insensitive to temperature and supply voltage. The angle is absolute, known immediately after power-up.

## 20. Resolver
The resolver consists only of laminated steel and copper windings, like the motor itself. It tolerates heat, vibration, oil and dust, and it is often mounted directly on the motor shaft inside the housing. This is why traction motors and aircraft actuators use it. The electronics for excitation and conversion are in the drive, connected by a shielded cable. This is also its cost: the signals are analogue and need a special converter.

## 21. Resolver: Signals
This is the connection used in most drives: the rotor is excited and the two stator windings are measured. In the previous drawing the stator was excited. The information is the same.

**Click 1:** the coupling between the rotor winding and each stator winding changes with $\sin\theta$ and $\cos\theta$. The dashed lines are these envelopes. At 180° the envelope of $u_1$ changes its sign: the carrier inside it is inverted against the excitation. The electronics therefore sample at the peak of the excitation and keep the sign.

**Click 2:** the quotient gives the angle, and the signs of both signals give the quadrant (function atan2). Amplitude and transformation ratio cancel.

**Click 3:** if one amplitude is larger by the fraction $\varepsilon$, the angle error is $\frac{\varepsilon}{2}\sin2\theta$. For 1 % this is 0.005 rad = 0.29°, twice per revolution. In a motor with $p$ pole pairs the electrical error is $p$ times larger, so real converters calibrate gain and offset. The figure shows only 24 periods of the carrier per revolution so that they can be seen.

## 22. Encoder
A disc with slots turns between a light source and a light sensor. The sensor counts light pulses. A disc with 1024 slots gives 1024 pulses per revolution.

One track cannot show the direction. An incremental encoder therefore has two tracks, A and B, shifted by a quarter of a period. If A leads, the shaft turns one way, if B leads, the other way. Counting all four edges multiplies the resolution by four: 4096 steps, or 0.088° per step. A third track Z gives one index pulse per revolution, so the zero position is known only after the first index.

An absolute encoder has many tracks and delivers a digital code for each position, without a reference run.

## 23. Encoder
The photo shows a rotary encoder. The shaft of the encoder is coupled to the motor with a flexible coupling, because a small misalignment would load its bearings and produce a position error once per revolution. The disc is delicate, so the seal against dust and oil matters. The cable carries the digital signals A, B, Z, usually in differential form against interference.

## 24. Encoder: Direction and Resolution
In the left half the shaft turns forward and A rises before B. At the dashed line it reverses, and from then on B rises before A. The counter looks at the level of the other track at every edge and counts up or down. Z appears once per revolution. The figure uses only a few slots.

**Click 1:** one slot gives four edges, two on A and two on B. With 1024 slots the step is $360^\circ/4096 = 0.088^\circ$.

**Click 2:** the speed is the number of counts in one sampling period. One count more or less is a jump of $60/(4096\cdot0.001) = 14.6$ rpm with $T_s = 1$ ms. At 3000 rpm this does not matter. At 30 rpm there are only two counts per sample, and the speed signal is useless without a filter. For low speed one therefore measures the time between two edges instead of counting edges.

## 25. Hall Effect Sensor
The photo shows a Hall sensor chip. In a small BLDC motor, for example a cooling fan, such a chip sits beside the coils.

A Hall element is a thin semiconductor plate with a current through it. A magnetic field perpendicular to the plate pushes the carriers to one side and produces a voltage proportional to $I\cdot B$. With a comparator in the same chip the output becomes digital: high in front of a north pole, low in front of a south pole.

The sensor detects the rotor magnets directly, so no additional disc is needed. A three-phase BLDC motor uses three of them, shifted by 120 electrical degrees.

## 26. Hall Effect Sensor: Principle
The current $I$ flows along a thin plate, the field $B$ passes through it. The force $q\,\mathbf v\times\mathbf B$ pushes the moving charges to the side until the electric field of the collected charge balances it: $V_H/w = vB$, where $w$ is the width of the plate. With $I = nqv\,wt$ the width cancels and $V_H = IB/(nqt)$.

**Click 1:** a thin plate and a small carrier density $n$ give a large voltage. That is why the element is a semiconductor and not copper, which has about $10^{29}$ carriers per cubic metre. The result is still only some millivolts.

**Click 2:** the chip contains an amplifier and a comparator. The output turns on at +12 mT and off at −12 mT in this example. The hysteresis avoids several pulses during one zero crossing, and it shifts each edge by a few degrees: $\arcsin(12/60) = 11.5^\circ$ for a field with a 60 mT peak. The shift is in the same direction for every edge when the motor turns in one direction, and it reverses with the direction of rotation.

## 27. Position Sensor Comparison
Three sensors on the same shaft. The shaft stands at 70° when the drive is switched on, then it turns twice. The grey line in the lowest plots is the real angle, the purple line is the angle that the controller knows.

- **Resolver.** The rotor coil carries an alternating current of some kilohertz. The two stator coils give voltages with the amplitudes $\sin\theta$ and $\cos\theta$. Their ratio gives the angle at once, also at standstill. There are no electronics in the sensor, so heat, vibration and dirt do little harm. It needs an excitation and a converter circuit.
- **Incremental encoder.** Light passes the slots of the disc. The tracks A and B are shifted by a quarter of a slot, and the controller counts all four edges. It counts only changes. After switching on it starts from zero, here with an error of 70°, until the index pulse Z comes for the first time. Real discs have some thousand slots, so the steps are not visible. An absolute encoder reads a code and has no such error.
- **Hall sensors.** Each switch gives 1 while the north pole is above it. Three switches give six different codes, one for each sector of 60°. The controller knows the sector at once, but the angle inside it only with an error of up to 30°.

Change the number of slots: the steps of the encoder are $360°/4N$. The Hall sensors always have six steps per electrical period.

Choose from the needs of the drive. Six-step commutation needs only the sector, so Hall sensors are enough. Sinusoidal currents need a continuous angle: a resolver for rough conditions, an encoder for the highest resolution. The original table of this slide is no longer available. Individual products may differ from these general properties.

## 28. Brushless DC Motors (BLDC)
The picture shows an outrunner. The stator with the wound teeth is inside, and the bell with the permanent magnets turns around it. The large radius of the air gap gives high torque for the size, and the magnets are pressed against the ring by the centrifugal force. Such motors drive fans, model aircraft and washing machines.

Each tooth carries its own short coil. This concentrated winding is cheap and has small end windings, and it gives a back-emf that is flat on top rather than sinusoidal.

The name can mislead: the machine is a permanent magnet synchronous motor. Only together with its electronic commutator does it behave like a dc motor.

## 29. Difference between BLDC and PMSM?
The construction is almost the same: magnets on the rotor, a three-phase winding on the stator. The difference is the shape of the voltage that the turning magnets induce.

Concentrated windings and magnets of constant thickness give a trapezoid with a flat top of about 120°. Distributed windings and shaped magnets give a sine. The shape decides how the motor must be fed, since constant torque needs $e_ai_a+e_bi_b+e_ci_c$ to be constant.

## 30. Difference between BLDC and PMSM?
**BLDC:** the current is a constant block while the back-emf is flat. At every moment two phases conduct, each with $e = E$ and $i = I$, so the power is $2EI$ and the torque $2EI/\omega$.

**PMSM:** the current is a sine in phase with the back-emf. Each phase alone gives a pulsating power $\hat E\hat I\sin^2$, but the sum of three phases shifted by 120° is constant: $\frac32\hat E\hat I$.

Mixing the two is possible but not ideal. A sinusoidal machine fed with blocks has a torque ripple of about 13 percent, because the top of the sine is not flat over 60°.

## 31. PMSM
- **Click 1 and 2:** three phases conduct at all times and the stator field turns smoothly with the rotor.
- **Click 3:** a sinusoidal current with a sinusoidal back-emf gives a torque without ripple. This is the choice for servo drives, elevators and electric cars.
- **Click 4:** without low order harmonics the additional iron losses are smaller.
- **Click 5:** to shape three sines the inverter must modulate all three legs all the time. In six-step operation one leg always rests. In addition the sinusoidal drive needs a precise position sensor and more computing.

The circle is the path of the stator flux: it turns smoothly. The lower chart shows $e\,i$ of each phase, $\hat E\hat I\sin^2$ shifted by 120°. Each one pulsates between zero and its peak, and the sum is constant, $\frac32\hat E\hat I$.

## 32. BLDC
- **Click 1:** the dc link current flows through two phases in series, so one current sensor in the dc link is enough.
- **Click 2:** the stator field does not turn, it jumps by 60° six times per electrical period. The angle to the rotor field varies between 120° and 60°, with an average of 90°.
- **Click 3:** at each jump the current must move from one phase to the next. The inductance makes this take time, and the torque has a short dip.
- **Click 4:** the edges of the current contain many harmonics, which heat the iron.
- **Click 5:** only one or two switches are modulated at a time, so switching losses are low.

The method is simple and robust, and it suits fans, pumps and tools.

The figure is the counterpart of the previous slide. The stator flux has only six positions. In the lower chart two phases always contribute a constant $E\,I$ each, so the sum is $2EI$. The six dips are calculated for the 48 V motor of the slide "BLDC Commutation: Torque Ripple", at a speed where the back-emf is 18 V.

## 33. BLDC Motors
The next slides show the operation of the BLDC motor in detail: first the currents and the back-emf, then the signals of the Hall sensors, and finally the inverter that connects the phases. While you read them, remember the goal: in each sixth of a period feed those two phases whose back-emf is flat, one with positive and one with negative current.

## 34. BLDC Commutation sequence
The dashed lines are the back-emfs, the solid lines the currents. Each current flows during the flat part of its back-emf: from 30° to 150° positive, from 210° to 330° negative. In every interval of 60° one phase is positive, one negative, and one is off.

The current rises gradually after it is switched on, because the inductance limits $di/dt$. In the middle of each block there is a small notch. At this moment the other two phases commutate, and the dc link current is disturbed.

The torque is the sum of the products $e\cdot i$ divided by the speed. It is constant except for a dip at each commutation, six per electrical period.

## 35. BLDC Commutation sequence
Here the angle is counted from the beginning of the flat top of phase A, so the axis is shifted by 30° against the previous slide. Each Hall signal is high for 180°, and the three signals are shifted by 120°. Together they give six different codes, one for each 60°:

| Hall A B C | Phase with $+I$ | Phase with $-I$ |
|---|---|---|
| 101 | A | B |
| 100 | A | C |
| 110 | B | C |
| 010 | B | A |
| 011 | C | A |
| 001 | C | B |

The controller needs only this table. The codes 000 and 111 cannot occur, so they indicate a broken sensor or wire. Only one signal changes at each step. For the opposite direction of rotation exchange the plus and minus columns.

## 36. BLDC Inverter
Six MOSFETs form the usual three-phase bridge. The red arrows show one step: M1 connects phase A to the positive rail, the current flows through phases A and B in series and returns through M4 to the negative rail. The third leg is off.

- **Full compare unit:** the PWM hardware of the microcontroller. It produces the gate signals and controls the average voltage through the duty cycle.
- **Shunt resistor and ADC:** the return current passes through one small resistor, whose voltage is measured. One measurement is enough, since the same current flows in both phases.
- **CAPT or GPIO:** the inputs for the Hall sensors. The capture unit also stores the time of each edge, which gives the speed.

## 37. Six-step commutation, live
The red arrow is the stator field, the black one the rotor field. Follow the current from the battery through the upper switch, two phases and the lower switch.

- Slow the motor down and watch the jump of the stator field at each change of the Hall code. The green angle falls from 120° to 60° and jumps back to 120°.
- One phase has no current at any time. Its back-emf passes through zero in the middle of this interval, and sensorless drives use this zero crossing in place of the Hall sensors.
- Shift the commutation. With 25° delay the average torque falls to about 91 percent, and the lowest value to 59 percent, although the current is unchanged. The position of the Hall sensors must therefore be adjusted carefully.

The page assumes that the current changes instantly, so it does not show the commutation dips.

## 38. BLDC Commutation: Torque Ripple
Before the commutation the current $I$ flows in through A and out through C. The upper switch of A opens and the upper switch of B closes. The current of A cannot stop at once and continues through the lower diode, so terminal A is at 0.

All back-emfs are on their flat top: $e_a = e_b = E$, $e_c = -E$. The sum of the currents is zero, so the star point has the voltage $v_n = \frac13(V_d - E)$. Then $L\,di_a/dt = 0 - E - v_n = -\frac13(V_d+2E)$, and $i_a$ reaches zero after $t_f$.

**Click 1:** for phase C the same way gives $L\,di_c/dt = 0 + E - v_n = \frac13(4E-V_d)$. The torque is $E(i_a+i_b-i_c)/\omega_m$. Since $i_a+i_b = -i_c$, only the return current counts.

**Click 2:** multiply the slope of $i_c$ by $t_f$. The sign depends on the speed. For $4E < V_d$ the return current would rise, and the PWM can keep it constant. For $4E > V_d$ the torque falls and full voltage cannot prevent it. The worst case is $E = V_d/2$: the dip is 50 %.

**Click 3:** here $4E = 72$ V. After $t_f$ the two conducting phases need about 95 µs to bring the current back. The resistance, the diode drop and the slope of the back-emf are neglected, and the inverter gives full voltage until the current is restored.

## 39. Large Synchronous Motor Drives
A load commutated inverter (LCI) consists of two thyristor bridges and an inductor. The line converter is a controlled rectifier that sets the current $I_d$. The inductor keeps it smooth. The load inverter distributes it to the motor phases in blocks of 120°.

Thyristors are the devices for the highest power, and they are robust and cheap per kVA. They cannot be turned off by the gate, so they need help. In this circuit the back-emf of the synchronous motor provides it, without additional commutation circuits. An induction motor cannot do this, since it has no field of its own and always takes a lagging current.

Typical applications are large compressors, blowers and pumped storage plants, where the LCI starts the machine.

## 40. Large Synchronous Motor Drives
Each phase current is a block: $+I_d$ for 120°, zero for 60°, $-I_d$ for 120°, zero for 60°. At every instant one phase carries $+I_d$ and another one $-I_d$.

Compare $i_a$ with the phase voltage $v_{an}$. The centre of the current block is at 30° and the peak of the voltage at 90°, so the current leads the voltage by 60° in this example. A leading current is required for the commutation, as the next slide explains.

The torque pulsates at six times the motor frequency, because blocks of current meet a sinusoidal voltage.

## 41. Load Commutated Inverter
**Leading power factor:** at the first dashed line the thyristor of phase b is fired while phase a conducts. At that moment $v_{bn} < v_{an}$. The current prefers the phase with the lower potential and moves from a to b during the overlap. Afterwards thyristor a is under reverse voltage until the two curves cross, and in this time it recovers its blocking ability. The advance angle $\beta$ must be larger than the overlap plus the recovery time. Firing before the crossing means that the current leads the voltage. The motor must be overexcited to supply it.

At standstill there is no back-emf. Below roughly 5 to 10 percent of the speed the line converter therefore interrupts $I_d$ at every commutation.

**Harmonics:** a block of 120° contains the orders 5, 7, 11, 13 with amplitudes $1/n$, so the 5th has 20 percent of the fundamental.

The original picture is no longer available; this figure was made for the two statements of the slide.

## 42. Cycloconverters
A cycloconverter makes a low frequency directly from the mains, without a dc link. Each motor phase has its own converter with two antiparallel three-phase thyristor bridges: one for the positive and one for the negative current. The circuit in the figure therefore has $3\times2\times6 = 36$ thyristors. The transformers separate the three converters, so that their outputs can be connected at one side.

The output voltage is assembled from pieces of the mains voltage. This works only if the output frequency is well below the mains frequency, usually up to about 40 percent. The natural use is slow and large: ore mills, ship propulsion, cement kilns.

## 43. Cycloconverters
The single-phase version contains the principle. Two full thyristor bridges share one load. The positive converter can deliver only positive load current, since its thyristors conduct towards the upper rail. The negative converter can take only the opposite direction.

For positive output current fire the pairs $P_1P_2$ and $P_3P_4$ in turn, so both half waves of $v_s$ appear as positive pulses. For negative current fire $N_1N_2$ and $N_3N_4$.

Never let both converters conduct at the same time. They would short-circuit the source. The drive waits until the load current is zero before it changes from one converter to the other, or it uses an inductor between them.

The original picture is no longer available; this circuit follows the usual textbook form.

## 44. Cycloconverters
With firing angle zero the bridges act like diode rectifiers. The positive converter works for two input periods and gives four positive pulses, then the negative one gives four negative pulses. One period of the output lasts four periods of the input:

$$f_o = \frac{f_s}{4} = 12.5\ \text{Hz at 50 Hz}$$

The dashed line has the frequency of the output fundamental. The output frequency is always reached by counting half waves in this simple scheme, so only certain values are possible. The waveform is rough and full of low harmonics. The next slide improves it with the firing angle.

The original picture is no longer available.

## 45. Cycloconverters
The dashed steps show the average voltage of each pulse.

- **Zero firing angle:** each pulse has the average $\frac{2}{\pi}V_m = 0.64V_m$. The output is a square wave in the average.
- **60°:** with a resistive load the average falls to $\frac{1+\cos60^\circ}{\pi}V_m = 0.48V_m$. The amplitude can be controlled, and so constant V/f is possible.
- **Varying angle:** small angle in the middle of the half period, large angle at the ends. The averages follow a sine more closely, and the low order harmonics become smaller.

Amplitude, frequency and shape are all set by the firing angles alone.

## 46. Three Phase Cycloconverters
With a three-phase input there are more pieces to choose from. The converter is a three-pulse rectifier whose firing angle changes slowly. At $\alpha = 0^\circ$ it gives its maximum average voltage, at $\alpha = 90^\circ$ zero.

Follow the thick line from M to Y. It jumps from one phase to the next at each firing instant. At the beginning and the end the angle is near 90° and the average is near zero; in the middle, around S and T, the angle is small and the average is high. The dashed line is the mean output voltage, half a period of the wanted sine.

The mean voltage follows $V = V_{max}\cos\alpha$, so a sinusoidal output needs $\alpha(t) = \arccos(m\sin\omega_ot)$.

## 47. Three Phase Cycloconverters
The load current lags the voltage, and its sign decides which converter works: converter 1 for positive current, converter 2 for negative.

The product of voltage and current decides the mode. When both have the same sign the converter rectifies, power flows to the motor. When they have opposite signs it inverts, and energy of the load returns to the mains. All four combinations occur in each period, so braking is possible without extra parts.

**Pros:** one conversion stage, natural commutation with robust thyristors, regeneration in all four quadrants, good torque at very low speed.

**Cons:** low maximum frequency, many thyristors (36 for a three-phase output with six-pulse bridges), poor lagging power factor even at full load, and input harmonics that change with the output frequency and are hard to filter.

## 48. Operating Limits of Synchronous Machines
The capability chart of a generator: active power upwards, reactive power to the sides, both relative to the rated kVA. The operating point must stay inside the allowed area.

- **Outer circle:** constant apparent power, the limit of the stator current and its heating.
- **Right side, lagging power factor:** the machine delivers reactive power and needs a high field current. The limit is the heating of the rotor winding.
- **Left side, leading power factor:** the field is weak, so the maximum torque is small and the machine comes near the stability limit. The end parts of the core also become hot.

The dashed line at 0.8 per unit is the power limit of the engine. According to the caption green is the normal range, yellow is abnormal but not damaging, and red causes damage or misoperation. A diesel generator set with capacitive load moves to the left side, a common practical problem.

## 49. Synchronous Reluctance Motors
**Click 1:** the rotor contains no magnets and no winding, only steel with air barriers. Flux passes easily along the steel paths, the d axis, and with difficulty across the barriers, the q axis. The rotor turns so that the easy axis follows the stator field. The torque is purely reluctance torque:

$$T = \frac32\,p\,(L_d-L_q)\,i_di_q$$

For a given current it is largest at $\gamma = 45^\circ$, if saturation is neglected. A synchronous torque in the narrow sense, produced by a rotor field, does not exist here.

Compared with an induction motor there are no rotor copper losses. Compared with a magnet motor it is cheaper, but it needs more current, because the current must also produce the flux. The power factor is therefore low. **Click 2** leads to the theory of the salient pole machine. Small magnets in the barriers give the magnet-assisted type.

The original picture is no longer available.

## 50. Magnet and Reluctance Torque
The question of the previous slide has a combined answer: a rotor with buried magnets produces both kinds of torque.

The first formula holds for every ac machine: flux of one axis times current of the other. $\lambda$ is the flux linkage of the magnets, $p$ is the number of pole pairs, and the currents are amplitudes.

**Click 1:** insert the flux linkages. The first term is the magnet torque, the second one is the reluctance torque, the same as in the synchronous reluctance machine with $\lambda = 0$.

**The rotors:** a magnet has almost the permeability of air. With surface magnets the air gap is effectively the same in all directions, so $L_d \approx L_q$ and the second term vanishes. Buried magnets block the flux of the d axis, while the q axis finds iron. Then $L_d < L_q$, opposite to the reluctance machine, whose d axis is by convention the easy one.

**Click 2:** with $L_d - L_q$ negative, $i_d$ must be negative as well. With the angle $\delta$ from the d axis, $i_d = \hat I\cos\delta$ and $i_q = \hat I\sin\delta$, the two parts are $\frac32p\lambda\hat I\sin\delta$ and $\frac34p(L_d-L_q)\hat I^2\sin2\delta$. The example is a traction motor with $p=4$, $\lambda = 0.08$ Wb, $L_d = 0.3$ mH, $L_q = 0.8$ mH and 200 A. At 90° the torque is 96 Nm. At 122° it is 135 Nm with the same current, 81 Nm from the magnets and 54 Nm from the reluctance. The drawings show four poles for clarity.

## 51. Maximum Torque per Ampere (MTPA)
Every current vector with the same length has the same copper loss. The task is to find the one with the largest torque. In the current plane these vectors form a circle, and the curves of constant torque are hyperbolas. The best point is where the circle just touches a hyperbola, point A.

**Click 1:** insert $i_q$ into $T/(\frac32p) = i_q\,[\lambda - (L_q-L_d)i_d]$, take the derivative with respect to $i_d$ and multiply by $i_q$. The quadratic equation has two solutions, and the negative one is the maximum of the motor torque.

Check the limits. For $L_q \to L_d$ the solution goes to $i_d = 0$, $\delta = 90^\circ$. For $\lambda = 0$ it is $i_d = -\hat I/\sqrt2$, that is 45° from the axis as in the reluctance machine.

**Click 2 and 3:** the numbers belong to the motor of the previous slide. The red curve connects the best points of all currents. It starts along the q axis, because at small current the reluctance torque, which grows with $\hat I^2$, is still small.

In a real motor the iron of the q axis saturates, so $L_q$ falls with the current. Drives therefore use a table that was measured or calculated by finite elements, and not this formula.

## 52. Voltage Limit and Field Weakening
The inverter has two limits. The current limit is the blue circle. The voltage limit follows from the flux linkage: at steady state and without resistance the amplitude of the voltage is $\omega$ times the amplitude of the flux linkage. The curves of equal voltage are ellipses around the point $i_d = -\lambda/L_d$, where the current cancels the flux of the magnets. Here $\omega$ is the electrical angular frequency.

**Click 1:** at point A the flux linkage is $\sqrt{0.048^2+0.135^2} = 0.143$ Wb. With $V_{dc} = 400$ V and space vector PWM the largest phase amplitude is $400/\sqrt3 = 231$ V. Up to the base speed the motor can stay at A and deliver 135 Nm.

**Click 2:** at higher speed A lies outside the ellipse. The operating point moves along the current circle from A to B. The negative $i_d$ weakens the flux, as the smaller field current does in a dc motor. At three times the base speed 56 Nm are left. The power rises from 54 kW at A to almost 70 kW and then stays nearly constant.

Two warnings from practice. The current needed for field weakening flows also without load. And if the inverter switches off at high speed, the magnets still induce the full voltage: at point B 387 V phase amplitude, which charges the dc link through the diodes. A strong negative $i_d$ in a hot motor can also demagnetise the magnets.
