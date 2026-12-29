## 2. Background Information Reading Material
Start with *Vector Control for Dummies* and *Space Vector PWM* from switchcraft.org: many figures of this lecture come from there. The TI application note is a good second text with the equations and the structure of the software. The NXP manual shows a complete sensorless design. While you read, watch the definitions: texts differ in the factor of the Clarke transformation (2/3 or $\sqrt{2/3}$) and in the axis from which the angle is counted.

## 3. Three Phase AC
Each coloured curve is the MMF of one phase along the air gap at one instant, the horizontal axis is the position. A phase winding always has its maximum at the same place, so each coloured wave only swells, shrinks and changes sign. It stands still in space.

The black curve is the sum. It keeps its height, 1.5 times the amplitude of one phase, and it travels along the air gap. For the phase order a, b, c:

$$\cos\omega t\cos\theta+\cos(\omega t-120^\circ)\cos(\theta-120^\circ)+\cos(\omega t+120^\circ)\cos(\theta+120^\circ) = \tfrac32\cos(\omega t-\theta)$$

## 4. Three Phase AC: Rotating MMF
A sinusoidal wave in space can be drawn as one arrow. Its direction is the place of the maximum and its length is the amplitude. This is a space vector. Do not confuse it with a phasor, which describes a variation in time.

Each phase gives an arrow along its own axis, at 0°, 120° and 240°, whose length changes with the current of the phase. The vector sum has constant length 1.5 and turns with the angular frequency of the currents. One rotating vector contains the whole information about three alternating currents. This is the basis of field oriented control.

## 5. Three Phase AC: Rotating MMF
Both views together: vectors on the left, distributions along the air gap on the right. The black vector points to the angle at which the black curve has its maximum. When the vector turns by 30°, the wave moves by 30°.

Take one instant and check it. If the current of phase a is at its positive peak, the others are at $-\frac12$. The arrow of a has length 1. The arrows of b and c point against their own axes and each adds $\frac12\cos60^\circ = \frac14$ in the direction of a. The sum is $1+\frac14+\frac14 = 1.5$.

## 6. Fundamental Idea of all AC Machines
The picture shows a donkey that follows a carrot held in front of it on a stick. The rider moves with the donkey, so the carrot always keeps its distance and the donkey keeps going.

The rotor is the donkey and the stator field is the carrot. The rotor field tries to align with the stator field:

$$T = k\,\phi_r\,I_s\sin\delta$$

At $\delta = 0$ there is no torque, the carrot is reached. At 180° there is none either. The pull is strongest at 90°. Field oriented control measures the rotor position and moves the stator field with it, so that the angle remains 90° at every speed and load. With V/f control the carrot moves at a fixed speed, and the angle adjusts itself to the load.

## 7. Current vector and torque, live
The rotor turns with its d axis on the north pole. The red arrow is the current vector.

- Change $\delta$ and read the torque: 100 percent at 90°, 50 percent at 30° and at 150°, zero at 0° and 180°.
- Watch the right side. The three phase currents alternate, but $i_d$ and $i_q$ are constant while the current vector turns with the rotor. Only $i_q$ appears in the torque.
- Let the current turn faster than the rotor. Now $\delta$ changes all the time and the torque alternates with zero average.

## 8. Some Useful Mathematical Tools
Controlling three alternating currents directly is inconvenient. The references are sine waves, a PI controller always lags behind them, and the three currents depend on each other.

- The **Clarke** transformation describes the three currents by a vector with two components. The number of variables falls from three to two.
- The **Park** transformation looks at this vector from a frame that turns with the rotor field. The alternating quantities become constant.

After both steps the ac machine looks like a dc machine to the controller. Nothing changes in the machine itself, only the point of view.

## 9. Clarke Transformation
Three axes at 120° in a plane are more than necessary, because every vector in a plane has only two independent components. The $\alpha$ axis is placed on the axis of phase a, the $\beta$ axis 90° ahead of it.

**Click 1:** in a motor without neutral wire the sum of the currents is zero. The third current contains nothing new: $I_c = -(I_a+I_b)$. At the dashed line the sensors measure $-3.1$ A and 9.8 A, so the third current must be $-6.7$ A. A drive therefore needs only two current sensors. If a neutral wire is connected, the sum can differ from zero, and a third variable, the zero sequence component, must be added.

## 10. Clarke Transformation
On the left the three currents are drawn along their own axes, one after the other. At this instant $i_c$ is negative, so its arrow points away from the c axis. The sum is 1.5 times longer than the peak value of a phase current. The factor $\frac23$ corrects this, so that the vector $\vec i_s$ has the amplitude of the phase currents.

On the right the same vector is described by two components. For balanced currents

$$i_\alpha = i_a,\qquad i_\beta = \frac{i_a+2i_b}{\sqrt3}$$

The original picture is no longer available; this figure replaces it.

## 11. Clarke Transformation
Each row is a projection. The first row projects the three axes on $\alpha$: $\cos0^\circ = 1$, $\cos120^\circ = -\frac12$, $\cos240^\circ = -\frac12$. The second row projects them on $\beta$: $0$, $\frac{\sqrt3}{2}$, $-\frac{\sqrt3}{2}$.

Test with a peak in phase a: $i_a = 10$, $i_b = i_c = -5$. Then $i_\alpha = \frac23(10+2.5+2.5) = 10$ and $i_\beta = 0$. The amplitude is preserved.

The factor $\frac23$ keeps amplitudes. The power must then be calculated with $P = \frac32(v_\alpha i_\alpha+v_\beta i_\beta)$. With the factor $\sqrt{2/3}$ the power has no factor $\frac32$, but the amplitudes change. Never mix the two in one calculation.

## 12. Clarke Transformation: derivation
Each phase current acts along its own axis. The figure shows the three axes as arrows of length one. Their shadows on the two new axes are the numbers of the matrix on the previous slide.

The factor $\frac23$ keeps the amplitude. Take a balanced current $I_a = \hat I\cos\omega t$, $I_b = \hat I\cos(\omega t-120^\circ)$ and so on. The first bracket is then $\hat I\cos\omega t\,(1+\frac14+\frac14) = \frac32\hat I\cos\omega t$, and $\frac23$ of it is $I_a$.

**Click 1:** without neutral wire the third current follows from the other two. The two brackets become $\frac32I_a$ and $\frac{\sqrt3}{2}(I_a+2I_b)$. A processor needs only two measured currents, one addition and one multiplication.

**Click 2:** $\cos40^\circ = 0.766$, $\cos(-80^\circ) = 0.174$, $\cos(-200^\circ) = -0.940$. The result has the length $\sqrt{7.66^2+6.43^2} = 10$ A and the angle 40°, as expected.

## 13. Park Transformation
- **Click 1:** the $\alpha\beta$ frame is fixed to the stator, so the current vector still turns in it and its components alternate. Now attach the axes to the rotor field.
- **Click 2:** vector and axes turn with the same speed. Seen from these axes the vector stands still and has two constant components. A PI controller brings the error of a constant signal to zero, which it cannot do for a sine wave.
- **Click 3:** the way back needs the same angle. The rotor position is therefore used twice, for the transformation of the measured currents and for the inverse transformation of the voltages. An error in the angle spoils both.

## 14. Park Transformation
On the left the two components in the stationary frame: sine waves with 90° between them. On the right the same current in the rotating frame: two constant values, $i_q$ for the torque and $i_d$ for the flux.

The frequency has disappeared from the picture. It has not been lost, it is contained in the angle $\theta$ of the frame. A change of the torque appears on the right as a step of $i_q$, while on the left amplitude and phase of both waves change.

Note the order of the waves on the left: the $\beta$ component reaches its peak a quarter period before $\alpha$. With the usual axes this belongs to a vector that turns clockwise. For the positive direction $\alpha$ comes first.

## 15. Park Transformation
**Click 1 and 2:** the formulas are the projections of $I_\alpha$ and $I_\beta$ on two axes that are turned by $\theta$. **Click 3** shows them: $d$ lies at the angle $\theta$ from $\alpha$, $q$ is 90° ahead of $d$.

Check with simple cases. For $\theta = 0$ you get $I_d = I_\alpha$ and $I_q = I_\beta$, the frames coincide. For $\theta = 90^\circ$ you get $I_d = I_\beta$ and $I_q = -I_\alpha$.

If the current vector has the amplitude $\hat I$ and turns with the frame, $I_\alpha = \hat I\cos(\theta+\delta)$ and $I_\beta = \hat I\sin(\theta+\delta)$. Inserted into the formulas this gives $I_d = \hat I\cos\delta$ and $I_q = \hat I\sin\delta$, two constants.

## 16. Park Transformation: derivation
The two coloured pieces on the $d$ axis are the shadows of $I_\alpha$ and $I_\beta$. The first has the length $I_\alpha\cos\theta$. The angle between $\beta$ and $d$ is $90^\circ-\theta$, so the second has the length $I_\beta\sin\theta$. Together they give $I_d$. The projections on the $q$ axis give $I_q$ in the same way, with a negative shadow of $I_\alpha$.

**Click 1:** the current vector has the angle $\theta+\delta$ from the $\alpha$ axis.

**Click 2:** use $\cos(\theta+\delta)\cos\theta+\sin(\theta+\delta)\sin\theta = \cos\delta$. The angle $\theta$ cancels, so both components are constant as long as the vector keeps its distance $\delta$ from the $d$ axis.

**Click 3:** the result is only as good as the measured angle. Suppose that the controller works with an angle that is 10° too large and holds its own $I_d$ at zero. The real current then has the $d$ component $-\hat I\sin10^\circ = -0.17\,\hat I$, and the $q$ component is $0.985\,\hat I$. The torque loses only 1.5 %, but the flux is changed. With 4 pole pairs 10 electrical degrees are 2.5 mechanical degrees.

## 17. Reference Frames
The three descriptions of the same current side by side, with the axes above and the signals below:

- three sine waves shifted by 120° on three fixed axes,
- two sine waves shifted by 90° on two fixed axes, with $I_\alpha = I_a$,
- two constant values on two turning axes.

The length of the vector is the same in all three: $\hat I = \sqrt{I_\alpha^2+I_\beta^2} = \sqrt{I_d^2+I_q^2}$. This is a useful test for a control program. If the lengths differ, a factor or a sign in the transformation is wrong.

## 18. Clarke and Park Transformations
The animation shows the same vector three times. In the upper row it is composed of the three phase values, in the middle row of $\alpha$ and $\beta$, and in the lower row of $d$ and $q$.

Compare the last two rows. The vector turns in both. In the middle row its shadows on the fixed axes swing up and down. In the lower row the axes turn together with the vector, so the shadows keep their length and the curves are straight lines.

## 19. Clarke and Park transformations, live
- Press *a b c*, *α β* and *d q* to see the same vector composed in three ways.
- Move the angle between the current and the d axis. $i_d$ and $i_q$ change, but they stay constant in time. At 90° all of the current is $i_q$.
- Set the frame speed to 0. The frame stands still, and $d$ and $q$ alternate just like $\alpha$ and $\beta$.
- Set it to 90 or 110 percent. The components alternate slowly, with the difference between current frequency and frame speed. In a real drive such a slow oscillation of $i_d$ and $i_q$ is a sign that the angle does not follow the rotor.

## 20. Torque and Flux Control
The frame is aligned with the rotor flux, so the two components have separate meanings.

- **$I_d$** lies along the flux and changes its size, like the field current of a dc motor.
- **$I_q$** is perpendicular to the flux and produces torque, like the armature current:

$$T = \frac32\,p\,\lambda\,I_q$$

In a motor with surface magnets the flux already exists. Then $I_d = 0$ is the normal reference, and a negative $I_d$ is used only for field weakening at high speed. In an induction motor the flux must be produced by $I_d$. It follows slowly, with the rotor time constant, so $I_d$ is kept constant and the torque is changed through $I_q$, which acts immediately.

The chart is calculated for an induction motor with a rotor time constant of 0.2 s. At 0.3 s $I_q$ is doubled: the torque doubles at once, and the flux does not change. At 1.1 s $I_d$ is reduced to 60 %: the flux and with it the torque follow slowly, $T_r\,d\psi_r/dt + \psi_r = L_mI_d$. The current loops are assumed to be ideal. With a magnet motor the flux has no such delay, because most of it comes from the magnets.

## 21. Inverse Transforms
The controllers calculate in the $dq$ frame and their results are two constant voltages $V_d$ and $V_q$. The inverter has three legs and needs three alternating references. So the way must be gone back: first inverse Park, from the turning to the fixed axes, then inverse Clarke, from two axes to three phases.

The inverse Park transformation creates the sine waves. The amplitude comes from $V_d$ and $V_q$, the frequency and phase come from the measured angle $\theta$. This is why no oscillator is needed in the drive.

## 22. Inverse Park Transform
The inverse rotation is the same matrix with the opposite sign of the angle. Since $\cos(-\theta) = \cos\theta$ and $\sin(-\theta) = -\sin\theta$, only the signs of the sine terms change.

Check by inserting: $I_\alpha = I_d\cos\theta-I_q\sin\theta$ with $I_d = I_\alpha\cos\theta+I_\beta\sin\theta$ and $I_q = I_\beta\cos\theta-I_\alpha\sin\theta$ gives $I_\alpha(\cos^2\theta+\sin^2\theta) = I_\alpha$.

Example: $I_d = 0$, $I_q = 10$ A. Then $I_\alpha = -10\sin\theta$ and $I_\beta = 10\cos\theta$. The current vector is always 90° ahead of the rotor.

The chart continues the example. At 50 ms $I_q$ goes from 5 to 10 A: the amplitude of both waves doubles. From 50 to 90 ms the motor accelerates from 25 to 60 Hz: the ramp of $\theta$ becomes steeper, and the frequency of the waves follows without any other command. The current is always given by the two constants and the angle.

## 23. Inverse Clarke Transform
Each phase value is the projection of the vector on the axis of this phase. Phase a lies on $\alpha$, so $i_a = i_\alpha$. The b axis is at 120°, with $\cos120^\circ = -\frac12$ and $\sin120^\circ = \frac{\sqrt3}{2}$. The c axis is at 240°, where the sine changes its sign.

The three results always add up to zero, as they must: $1-\frac12-\frac12 = 0$ for $\alpha$ and $\frac{\sqrt3}{2}-\frac{\sqrt3}{2} = 0$ for $\beta$.

No factor $\frac23$ appears here. It belongs to the forward transformation with constant amplitude.

## 24. Whole Workflow
The whole control loop of a synchronous motor with magnets, with the signals at every point. Each coloured column is one way to look at the same quantities.

**Lower row, from right to left.** The sensors measure three alternating currents. Clarke makes two alternating currents out of them, on fixed axes. Park uses the rotor angle $\theta$ and turns the axes with the rotor. The result is two constant values, $i_d$ and $i_q$.

**Left side.** Two PI controllers compare them with the references $i_q^*$ and $i_d^*$. The reference $i_d^*$ is zero, because the magnets already give the flux. The outputs are two constant voltages $v_d$ and $v_q$.

**Upper row, from left to right.** Inverse Park and inverse Clarke turn them into three alternating voltages. The modulation makes the pulses for the inverter.

After four seconds the torque reference makes a step. In the left column one constant changes. In the right column the amplitudes of all sine waves change. The current vector in the motor becomes longer and stays 90° ahead of the north pole.

Change the motor speed: the sine waves become faster, but the left column still shows constants. $v_q$ grows with the speed, because of the back emf. This is why simple PI controllers are enough.

The motion is slowed down. In a drive the whole chain is calculated once in every switching period, typically every 50 to 200 µs, and the currents follow in some milliseconds.

## 25. Classical Vector Control Diagram
Two identical loops. Red is the flux axis, blue the torque axis. In each one the measured current is subtracted from the reference, and a PI controller gives the voltage. The integral part removes the steady error completely, since the signals are constant.

The lower path is the measurement: two phase currents, Clarke, Park. The upper path is the action: inverse Park, space vector PWM, inverter. The angle $\theta$ enters both Park blocks.

The two axes are not fully independent. In the machine equations a term $\omega L_qi_q$ appears in the d axis, and $\omega L_di_d$ with the back-emf in the q axis. Good drives calculate these terms and add them to the PI outputs. This is called decoupling.

## 26. Voltage Equations in the dq Frame
The current controller needs a model of the motor in the frame in which it works.

The stator equation is Ohm's law and Faraday's law for the vector of the three phases. The flux vector $\vec\lambda$ is written as the vector seen from the rotor, turned by the angle $\theta$.

**Click 1:** the product rule gives two terms, one for the change of the flux and one for the rotation, since $d(e^{j\theta})/dt = j\omega e^{j\theta}$. Multiply the whole equation by $e^{-j\theta}$.

**Click 2:** split it into real part (d) and imaginary part (q). The factor $j$ turns by 90°, so the flux of one axis appears in the voltage of the other axis, with $\lambda_d = L_di_d+\lambda$ and $\lambda_q = L_qi_q$. Here $\omega$ is the electrical speed and $\lambda$ the flux linkage of the magnets. The two circuits show the same equations. Each axis is a simple R-L circuit with a voltage source that depends on the other axis.

**Click 3:** the numbers belong to the traction motor of the lecture on synchronous motor drives. The coupling voltage is 40 times larger than the resistive drop. In steady state it decides almost the whole voltage.

For an induction motor the form is the same, with the leakage inductance in place of $L_d$ and $L_q$ in the dynamic term.

## 27. Current Controller Design
The coupling voltages are known, because speed and currents are measured. The controller adds them to its output, and they cancel the sources in the motor. What remains in each axis is $L\,di/dt+Ri = v$, a first order system.

**Click 1:** write the controller as $K_p\,(s+K_i/K_p)/s$ and the motor as $\frac1L\cdot1/(s+R/L)$. If the zero of the controller is placed on the pole of the motor, both cancel.

**Click 2:** an integrator $\omega_c/s$ with $\omega_c = K_p/L$ is left. The closed loop is then a first order lag with the time constant $1/\omega_c$ and without overshoot. The d axis uses the same formulas with $L_d$.

**Click 3:** the bandwidth cannot be chosen freely. Sampling, calculation and PWM delay the voltage by about 1.5 switching periods. With $\omega_c = 2\pi\cdot500$ rad/s and a delay of 150 µs the phase margin falls from 90° to $90^\circ-27^\circ = 63^\circ$. One tenth to one twentieth of the switching frequency is the usual choice.

If the voltage reaches the limit of the inverter, the integrator must be stopped (anti-windup).

## 28. Current Controller: Step Response
Both charts use the gains of the previous slide, a sampling frequency of 10 kHz and a delay of one sample. The motor is the model in the dq frame with $L_d = 0.3$ mH, $L_q = 0.8$ mH and 20 mΩ.

**Without decoupling** the voltage $\omega L_qi_q$ of 40 V appears suddenly in the d axis. $i_d$ rises to 40 A, although its reference is zero. The integrator has to build up the 40 V, and it is slow, because $K_i$ is small: the error disappears with the time constant $L/R$ of the motor, 15 ms in the d axis and 40 ms in the q axis.

**With decoupling** a disturbance of 14 A remains for less than 1 ms. It comes from the delay: the added voltage belongs to the current of the last sample. The small overshoot of $i_q$ has the same cause.

The time constant $1/\omega_c = 0.32$ ms is the same in both cases. In a real drive the inductances are not known exactly, and they fall with saturation, so the cancellation is never perfect.

## 29. Vector Control in PMSM
Three loops are nested. The inner current loops are the fastest. Around them lies the speed loop, whose output is the torque current $i_{qref}$, and outside the position loop, whose output is the speed reference. Each outer loop must be clearly slower than the one inside, roughly by a factor of 5 to 10.

$i_{dref} = 0$: the magnets provide the flux, so every ampere is used for torque.

One absolute encoder supplies the whole system. Its angle $\alpha$ closes the position loop, its derivative closes the speed loop, and it is used in both Park blocks. For the Park blocks the mechanical angle must be multiplied by the number of pole pairs, and the zero of the encoder must be aligned with the d axis. A wrong offset is the classical error at commissioning.

## 30. Vector Control in Induction Motors
The structure is the same, with one difficulty: the rotor flux turns faster than the rotor, by the slip frequency. The rotor position alone does not give the angle of the frame.

The indirect method calculates the slip from the current references:

$$\omega_{sl} = \frac{R_r}{L_r}\,\frac{L_m\,i_q^*}{\psi_r^*},\qquad \theta_e = \int(p\,\omega_r+\omega_{sl})\,dt$$

The flux needs current too: $i_d^* = \psi_r^*/L_m$. The torque reference gives $i_q^*$.

The weak point is the rotor resistance. It rises by up to about 50 percent when the rotor becomes hot. The calculated slip is then wrong, the frame leaves the flux axis, and torque and flux influence each other.

The original picture is no longer available. This figure shows the usual indirect scheme.

## 31. Vector Control in Induction Motors: Slip
This is the origin of the slip block in the previous diagram. The rotor bars are short-circuited, so the rotor voltage is zero. In the frame that turns with the rotor flux, the bars move backward with the slip frequency $\omega_{sl}$.

**First line:** the $d$ axis lies on the rotor flux by definition, so the flux of the $q$ axis is zero. The voltage equation of this axis then has no derivative. The second equation says that the rotor current cancels the flux of $i_q$: $i_{rq} = -\frac{L_m}{L_r}i_q$.

**Click 1:** in the $d$ axis $T_r\,d\psi_r/dt+\psi_r = L_mi_d$. With constant $i_d$ the rotor current of this axis is zero, and the flux is $L_mi_d$.

**Click 2:** insert $i_{rq}$ into the first equation and solve for $\omega_{sl}$.

**Click 3:** the motor is the 7.5 kW example of the lecture on induction motor drives, with $L_r = 148$ mH and $R_r = 0.7\ \Omega$. The result agrees with its rated slip of about 1.7 Hz.

In the figure the angle of the flux is the sum of the measured rotor angle, multiplied by the number of pole pairs, and the integral of the calculated slip. An error in $\omega_{sl}$ does not add up for ever. The flux settles at the position that belongs to the applied slip, but this position is not the $d$ axis of the controller.

## 32. Vector Control in Induction Motors: Wrong Rotor Resistance
The current controller forces the amplitude of the current, and the drive forces the slip frequency. The motor itself decides where its flux lies.

**Click 1:** in the real motor $\omega_{sl} = \frac{R_r}{L_r}\frac{i_q}{i_d}$ with the real components. The drive applied $\omega_{sl} = \frac{\hat R_r}{L_r}\frac{i_q^*}{i_d^*}$. Both must be equal. The amplitude is given, $i_d^2+i_q^2 = i_d^{*2}+i_q^{*2}$, so the two real components are known.

**Click 2:** the chart uses $i_q^*/i_d^* = 2.2$. Aluminium or copper gains about 4 % resistance per 10 K, so 120 K more give about 50 %. The slip is then too small, more of the current lies along the flux, and the motor is overexcited. The torque follows from $T \propto \psi_ri_q$.

These numbers hold for a linear core. A real one saturates, so the flux rises less and the magnetising current heats the motor. If the assumed value is too large, the opposite happens: flux and torque are too small.

**Click 3:** the error cannot be seen from the currents, because the controller holds them at their references. The speed controller hides it as well by asking for a different torque current. Better drives observe the voltage and correct $\hat R_r$.

## 33. SVPWM
The inverter can produce only eight switching patterns: six active vectors $U_1$ to $U_6$ at the corners of a hexagon, and two zero vectors $U_7$, $U_8$ in the centre. The reference vector lies somewhere between them.

**Click 2:** within each switching period the inverter uses the two neighbours of the reference for a part of the time and a zero vector for the rest. On average the motor sees the reference. In the figure the reference is in sector 3, so $U_3$ and $U_4$ are used, and the dashed lines show the two parts.

Watch the names. Here the vectors are numbered in the order of their angle. From the next slides on the number is the binary value of the switching state, so $v_1$, $v_3$, $v_2$, $v_6$, $v_4$, $v_5$ follow each other.

## 34. Two-Level Inverter
The circuit from left to right: mains, six-pulse diode rectifier, dc link capacitor, inverter with six transistors, motor. The motor is shown as three branches with inductance and resistance that meet at the star point.

The legs are drawn in the order W, V, U. This order is also used in the binary numbers: the first digit belongs to W, the last to U. A digit 1 means that the upper transistor is on and the terminal is connected to the positive rail.

The transistors are drawn without antiparallel diodes. In a real inverter each one has a diode, otherwise the inductive motor current would have no path when a transistor turns off.

## 35. Voltage Vectors
Each leg has two allowed states, so three legs give $2^3 = 8$ combinations. The states with both transistors of a leg **closed** are forbidden, because they short-circuit the dc link.

Each combination gives a voltage vector. With 001 only terminal U is at the positive rail. The vector points along the axis of phase U, at 0°. With 010 it points along V, at 120°, with 100 along W, at 240°. With two terminals high the vector is the sum of two axes: 011 lies between U and V, at 60°.

With 000 and 111 all terminals have the same potential. The line voltages are zero, and so is the vector. All active vectors have the same length, $\frac23V_{DC}$ with the amplitude-preserving Clarke factor.

## 36. For example: V_4: 100
W is connected to the positive rail, V and U to the negative rail. The current $i_w$ flows from the capacitor into the motor through W, divides at the star point, and returns through V and U.

The impedance of one branch is in series with two in parallel. The voltage divides as $\frac23$ to $\frac13$: $v_W = +\frac23V_{DC}$, $v_U = v_V = -\frac13V_{DC}$. The vector points along the axis of W, at 240°.

The switches show the voltage state. The direction of the real current in a running motor depends on the load angle, and a part of the current may flow through the diodes.

## 37. For example: V_5: 101
W and U are at the positive rail, V at the negative rail. The currents $i_w$ and $i_u$ enter the motor and return together as $i_v$ through leg V.

Now two branches in parallel are in series with one: $v_U = v_W = +\frac13V_{DC}$, $v_V = -\frac23V_{DC}$. The vector points opposite to the axis of V, at $120^\circ+180^\circ = 300^\circ$. It has the same length as $V_4$.

Compare 101 with its complement 010. All switches are reversed, and so is the vector.

The original picture is no longer available; this one follows the style of the previous slide.

## 38. Voltage Vectors
The table can be derived without calculation. One digit equal to 1: the vector points in the positive direction of this phase. Two digits equal to 1: it points in the negative direction of the phase whose digit is 0. All digits equal: zero vector.

Ordered by angle the sequence is 001, 011, 010, 110, 100, 101. Neighbours differ in exactly one digit, so the change to the next vector needs the switching of only one leg. If you apply these six vectors one after the other for equal times, the result is the six-step square wave operation.

The chart shows the three phase voltages in units of $V_{DC}$ for this sequence. Follow phase U: it has $+\frac23$ in state 001, where it is alone at the positive rail, $\frac13$ where it shares the rail with another phase, and the negative values in the complementary states. The three values add up to zero in every column. The result is the staircase of the six-step inverter.

## 39. Switching states and voltage vectors, live
The page steps through the states. Compare the current path with the hexagon. Move the slider to stop at one state and to go from one to the next.

- The coloured arrows are the three phase voltages on their own axes, scaled by $\frac23$. Their sum is the black vector. A negative voltage gives an arrow against the axis.
- Check a state on paper before you select it. For 110: W and V high, U low, so $v_U = -\frac23V_{DC}$ and the vector points to 180°.
- Select 000 and then 111. No current is driven by the source, although the terminals are at different rails in the two cases. The difference is the potential of the star point, which jumps by $V_{DC}$.

## 40. Voltage Synthesizing
The wanted voltage $v_{ref}$ has an angle of 38.3°. No switching state gives this direction. It lies in the first sector, between $v_1$ at 0° and $v_3$ at 60°, so these two neighbours are used.

The percentage describes the length. The largest vector that can be produced at every angle is the radius of the circle inside the hexagon, 0.866 of the length of a basic vector. A length of 91.3 percent is possible if it refers to this circle. Referred to a basic vector it would lie outside the hexagon at this angle, where the limit is about 87.5 percent. The figure draws the circle through the tips, so read it as a sketch of the direction.

## 41. Voltage Synthesizing
The average over one switching period $T$ must equal the reference:

$$\vec v_{ref} = \frac{T_1}{T}\vec v_1+\frac{T_3}{T}\vec v_3$$

The parallelogram gives the two parts. With the sine rule, and with $m$ as the length relative to a basic vector and $\varphi$ as the angle in the sector:

$$\frac{T_1}{T} = \frac{m\sin(60^\circ-\varphi)}{\sin60^\circ},\qquad \frac{T_3}{T} = \frac{m\sin\varphi}{\sin60^\circ}$$

For $\varphi = 38.3^\circ$ and $m = 0.913\cdot0.866 = 0.791$ the results are 33.8 percent for $v_1$ and 56.6 percent for $v_3$. The remaining 9.7 percent are zero vectors. If the sum of the two exceeds 100 percent, the reference lies outside the hexagon.

The original picture is no longer available; this figure shows the same decomposition.

## 42. Voltage Synthesizing: derivation
The parallelogram of the previous slide is drawn as a triangle: go along $v_1$, then parallel to $v_3$. $m$ is the length of the reference relative to a basic vector.

**Click 1:** $v_1$ and $v_3$ include 60°, so the angle inside the triangle at the corner is 120°. The angle at the origin is $\varphi$ and it lies opposite to the part of $v_3$. The third angle is $60^\circ-\varphi$ and lies opposite to the part of $v_1$.

**Click 2:** $1/\sin120^\circ = 2/\sqrt3$. Check: at $\varphi = 0$ only $v_1$ is used, with $T_1/T = m$. At $\varphi = 60^\circ$ only $v_3$.

**Click 3:** the numbers belong to the reference vector of the previous figures. The rest of the period, $T_0 = T-T_1-T_3$, is filled with zero vectors.

**Click 4:** the sum is $\frac{2m}{\sqrt3}\cos(30^\circ-\varphi)$. It is largest in the middle of the sector, at $\varphi = 30^\circ$, and there it reaches the full period at $m = \frac{\sqrt3}{2}$. This is the circle inside the hexagon.

## 43. PWM Generation
The left side shows the reference as a vector and as the sum of three phase components. The right side shows how the times are made in practice: three control voltages are compared with one triangular carrier, as in sinusoidal PWM.

The vertical dashed lines mark the crossings. Between two crossings one switching state is active. The control voltages are constant during one carrier period, because the reference moves only little in this short time.

So space vector modulation and carrier modulation are two descriptions of the same process. The difference is only in the shape of the control voltages and in how the zero time is divided.

## 44. PWM Generation
The numbers belong to a reference at 46°. During half a carrier period the states follow each other as 000, 001, 011, 111, with 26.84, 14, 41.5 and 17.66 percent of the time. The sum is 100 percent.

The bars show the three legs. U is on longest, then V, then W. The state 001 is the interval in which only U is on, 011 the interval in which U and V are on.

The ratio of the two active times gives the direction, their sum gives the length. In the second half of the period the sequence is passed in reverse order, so the pulses are symmetrical about the middle. Symmetrical pulses have fewer harmonics.

## 45. PWM Generation
The order of the vectors within a period is free, since only the average counts. This order is chosen for the switching losses. From 000 to 001 only leg U switches, from 001 to 011 only V, from 011 to 111 only W. On the way back the same happens in reverse.

Each leg therefore switches on once and off once per period, and it is possible to go to the next period without any extra switching, because each half ends with the zero vector with which the next one begins.

Two zero vectors exist, and this makes the sequence possible: 000 is one step away from vectors with a single 1, and 111 from vectors with two. In every sector the vector with a single 1 comes first after 000.

The figure shows the sequence over one full period. Each dashed line is one switching action, and there are six of them, two for each leg. The zero time $T_0$ is divided: one half in the middle as 111, one quarter at each end as 000. All pulses are symmetrical about the middle. The zero times are drawn longer than in the example, so that the states can be read.

## 46. PWM Generation
The animation runs through a whole turn of the reference vector. Watch three things.

- When the vector passes one of the lines of the hexagon, the sector changes and one of the two active vectors is exchanged. At this moment the other one is used for the whole active time.
- The width of the pulses follows the angle. The leg with the highest control voltage is on longest.
- The two circuits at the bottom show the two active states with their share of the active time.

The upper circle gives the phase components, the lower one the decomposition into basic vectors. Both describe the same reference.

## 47. Space vector PWM, live
- With *Space vector* the zero time is divided equally between $v_0$ and $v_7$. The leg references get a flattened top and can reach 115 percent of $V_{DC}/2$ as phase amplitude.
- Switch to *Sinusoidal* and raise the amplitude above 100 percent. The reference leaves the carrier range and is cut. The same length was possible with space vector modulation.
- *Third harmonic* reaches the same limit with a different shape.
- Compare the three methods at 90 percent. The times of the two active vectors are identical, only the division of the zero time differs. The motor therefore gets the same average voltage.

## 48. Multi Level SVPWM
More levels give more vectors. In the figure each leg has five levels, 0 to 4, so there are $5^3 = 125$ states. Many of them give the same vector: only 61 different points remain, the corners of the small triangles.

The reference vector is composed of the three corners of the small triangle in which it lies. These corners are close, so the voltage steps and the current ripple are small.

The figure shows a method for finding the triangle without a large table. The hexagon is reduced step by step: a smaller hexagon is placed around the reference, its centre is subtracted, and the problem returns to a simple two-level hexagon ($V_{ref}'$ in $H_3$). The redundant states, for example 000, 111 up to 444 in the centre, are used to balance the capacitors.

## 49. Voltage Limits
The hexagon contains all average vectors that the inverter can make. A sinusoidal output needs a circle, and the largest circle inside the hexagon touches the middle of its sides. Its radius is $\cos30^\circ = 0.866$ of the basic vector.

Now the numbers, with care for the scale. With the amplitude-preserving transformation a basic vector has the length $\frac23V_{DC}$. The largest phase amplitude is therefore

$$\hat V_{ph} = \frac23\cos30^\circ\,V_{DC} = \frac{V_{DC}}{\sqrt3} = 0.577\,V_{DC}$$

and the line voltage has the amplitude $V_{DC}$, or $V_{DC}/\sqrt2 = 0.707\,V_{DC}$ rms. Sinusoidal PWM reaches only $0.612\,V_{DC}$. The formula on the slide uses $V_{DC}$ as the length of a vector and gives $0.612\,V_{DC}$, which is the limit of sinusoidal PWM. For space vector PWM use $0.707\,V_{DC}$. With $V_{DC} = 540$ V this is 382 V against 330 V.

## 50. Voltage Limits: SVPWM against Sinusoidal PWM
The formula of the previous slide uses $V_{DC}$ as the length of a basic vector. With the amplitude-preserving Clarke transformation this length is $\frac23V_{DC}$, and the drawing uses this scale, so every radius is directly a phase amplitude.

- **Sinusoidal PWM:** each leg can only follow a sine between the rails, so the amplitude is at most $V_{DC}/2$. The blue circle leaves a gap to the hexagon.
- **Click 1:** the largest circle in the hexagon touches the middle of the sides. The distance from the centre to a side is $\cos30^\circ$ of the distance to a corner.
- **Click 2:** the ratio of both circles is $2/\sqrt3$.
- **Click 3:** multiply the amplitude by $\sqrt3/\sqrt2$ for the rms line voltage. In six-step operation the vector jumps from corner to corner. Its fundamental has the amplitude $\frac{2}{\pi}V_{DC}$, outside the circle, and the price is low order harmonics.

540 V is the dc voltage of a diode bridge on a 400 V mains. With space vector PWM a 400 V motor gets 95 % of its rated voltage. Dead time and device drops reduce this value a little further.

## 51. Third Harmonic Injection
The output of leg U can move only between the two rails, so a sine wave has at most the peak-to-peak value $V_{DC}$ (red). The dashed curve is the voltage that we would like to have. Its peaks lie outside the rails and would be cut.

The line voltage is not yet at its limit at this point. With sinusoidal legs its amplitude is $\sqrt3\cdot\frac{V_{DC}}{2} = 0.866\,V_{DC}$, although the inverter could give $V_{DC}$ between two terminals. 13 percent of the dc voltage remain unused.

## 52. Third Harmonic Injection
The leg voltage does not have to be a sine. Only the line voltages act on the motor. Here the top of the wave is flattened: the curve touches the rail at two points in each half period and dips slightly between them. It uses the full dc voltage without being cut, and its fundamental is larger than that of a sine with the same peak.

The motor current remains sinusoidal, because the added component is the same in all three legs and does not appear between the terminals.

## 53. Third Harmonic Injection
The flattened curve (blue, dashed) is the sum of a larger sine (black) and a third harmonic (red). Near its maximum the sine is reduced, since the third harmonic is negative there.

With one sixth of the fundamental as amplitude,

$$v = m\left(\sin\theta+\tfrac16\sin3\theta\right)$$

the maximum is at $\theta = 60^\circ$, where $\sin3\theta = 0$. Its value is $0.866\,m$. So $m$ may rise to $1/0.866 = 1.155$ before the rail is reached. The peak-to-peak value of the fundamental is then $\frac{2}{\sqrt3}V_{DC} = 1.155\,V_{DC}$, which is the $\frac23\sqrt3V_{DC}$ in the figure. The gain is 15.5 percent, the same as with space vector PWM.

## 54. Third Harmonic Injection
All three phases together. The solid curves are the wanted sine waves, the dashed ones the leg references that stay within the rails. The black curve is the added third harmonic. It is the same for all phases, because a shift of 120° in the fundamental is a shift of $3\cdot120^\circ = 360^\circ$ in the third harmonic.

In the line voltage it cancels: $v_{UV} = v_U-v_V$. It appears only as a movement of the star point against the middle of the dc link. This is harmless as long as the star point is not connected. With a neutral wire the third harmonic would drive a current.

Space vector PWM with equal zero times adds a similar signal automatically. Its shape is triangular, and the limit is the same.

## 55. Third Harmonic Injection: Why One Sixth?
How much third harmonic lowers the peak most? Too little leaves the peak in the middle, too much creates two new peaks at the sides. The upper chart shows three cases, the lower one the peak for every share.

**Click 1:** the derivative is $\cos\theta+3k\cos3\theta = 0$. With $\cos3\theta = 4\cos^3\theta-3\cos\theta$ one solution is $\cos\theta = 0$, the middle of the half wave. The other is $\cos^2\theta = \frac{9k-1}{12k}$, and it exists for $k > \frac19$. The slide gives it as $\sin^2\theta$.

**Click 2:** write $\sin3\theta = 3\sin\theta-4\sin^3\theta$. Then $v/m = \sin\theta\,[1+3k-4k\sin^2\theta]$. At the peak $1+3k = 12k\sin^2\theta$, the bracket is $8k\sin^2\theta$, and the peak is $8k\sin^3\theta$.

**Click 3:** the logarithm is easier to differentiate: $-\frac{1}{2k}+\frac{9}{2(1+3k)} = 0$, hence $1+3k = 9k$. With $k=\frac16$ the peaks lie at $\sin^2\theta = \frac34$, that is at 60° and 120°, and the value is $\frac43\left(\frac34\right)^{3/2} = \frac{\sqrt3}{2}$.

**Click 4:** the reference may be raised by this factor before it reaches the rails. No other signal that is equal in all three legs can give more, because at this point the line voltage already uses the whole $V_{DC}$. A share of $\frac14$ gives less voltage (factor 1.12) but slightly smaller current harmonics, and it is also used.
