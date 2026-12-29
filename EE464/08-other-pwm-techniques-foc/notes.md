## 2. Hysteresis (Bang-Bang) PWM
In hysteresis control the measured current itself decides when the switch turns on and off. The figure shows a buck converter: the inductor current is sensed ($R_i$) and compared with the control value $V_c$.

The comparator has a hysteresis, a dead band between $V_c^-$ and $V_c^+$. The switch turns off when the current reaches the upper limit and turns on again at the lower limit. There is no carrier and no clock. You built such a controller for a DC converter in the first semester.

## 3. Hysteresis (Bang-Bang) PWM
The rule is the same as in a thermostat. Too high: switch off, the current falls. Too low: switch on, the current rises.

Without the band the switch would change its state infinitely often as soon as the current reaches the reference. The width of the band sets the compromise: a narrow band gives a small ripple and a high switching frequency.

## 4. Hysteresis (Bang-Bang) PWM
Replace the constant reference by a sine wave and add a band of $\pm HB$ around it. The leg applies $+0.5V_d$ until the current reaches the upper limit, then $-0.5V_d$ until it reaches the lower one.

The current stays inside the band and follows the reference without any PI controller. The voltage pulses are a result, not a command. Near the peak of the reference the positive pulses are long and the negative ones short, just as in sinusoidal PWM.

## 5. Hysteresis (Bang-Bang) PWM
For a leg with an inductance $L$ and an average output voltage $u$ the switching frequency is (derived two slides later)

$$f_s=\frac{(V_d/2)^2-u^2}{2\,HB\,L\,V_d}$$

- **Click 1.** $u$ follows a sine wave, so $f_s$ is highest when $u=0$ and lowest near the peak.
- **Click 2.** The harmonics are spread over a wide range, so a filter has no single frequency to block.
- **Click 3.** Side bands appear around the switching frequency and move with the operating point. With a floating neutral the phases also disturb each other, and the error can become twice the band.
- **Click 4.** One comparator per phase, a very fast response, and no knowledge of the load is needed.

**Figure.** The spectrum of the leg voltage for the same output and the same number of switchings, simulated with $V_d=600$ V, $L=20$ mH, a reference of 10 A, a band of ±1 A and a back EMF of 200 V. With a carrier the energy lies in narrow groups at $f_s$ and $2f_s$, and a filter can be designed for the lowest group. With hysteresis control it is spread from about 1.5 kHz upwards. No single line is large, but there is no gap where a filter could be placed safely above its resonance.

## 6. Hysteresis (Bang-Bang) PWM
A full period with the gate signals. When the current touches the upper band, $T_{A+}$ turns off and $T_{A-}$ turns on; at the lower band it is the other way round. The signals are always complementary.

In the positive half period $T_{A+}$ is on most of the time, in the negative half $T_{A-}$. Compare the distance between the pulses near the zero crossing and near the peaks: this is the variation of the switching frequency.

## 7. Hysteresis (Bang-Bang) PWM: Switching Frequency
Enlarge a few switching cycles, so that the reference $i^*$ looks constant. The leg gives $+V_d/2$ or $-V_d/2$. The load needs the average voltage $u$: this is the back EMF plus the drop at the fundamental frequency. The difference lies across $L$, and the current follows a straight line. In each part it crosses the whole band $2HB$.

**Click 1.** Add the two times. The sum of the fractions is $\frac{1}{V_d/2-u}+\frac{1}{V_d/2+u}=\frac{V_d}{(V_d/2)^2-u^2}$. The inverse gives $f_s$.

**Click 2.** With $u=0$ both slopes are equal and the frequency is highest. When $u$ approaches $V_d/2$, the rising slope goes to zero and so does the frequency.

**Click 3.** $600/(8\cdot1\cdot0.02)=3750$ Hz and $(300^2-250^2)/(2\cdot1\cdot0.02\cdot600)=1146$ Hz. The switches and the filter must be designed for the whole range.

The lower graph uses $u=\hat u\sin\omega t$. A smaller $\hat u$ makes the frequency more constant. Two effects are left out. The delay of the comparator and the driver lets the current leave the band a little, which matters for small $L$. In a three-phase load with a floating star point the other two phases also change the voltage across $L$, so the real pattern is less regular.

## 8. Hysteresis control, live
The values: $V_d=600$ V, $L=20$ mH, 50 Hz. The lowest graph shows the frequency of each switching cycle.

- Halve the band: the frequency doubles, because the current crosses half the distance with the same slope.
- Set the back EMF to zero: the switching frequency becomes more constant.
- Raise it to 250 V: near the peak only little voltage is left to raise the current, the slope becomes small and the frequency drops.

With $HB=2$ A and $u=0$ the formula gives $300^2/(2\cdot 2\cdot 0.02\cdot 600)=1875$ Hz, close to the maximum in the graph.

## 9. Field Oriented Control (FOC)
Field oriented control makes an AC motor as easy to control as a DC motor. In a DC motor the commutator keeps the armature current at a right angle to the field. In an AC motor the controller does this with the currents.

The figure shows the idea. The measured stator current is split into $I_d$, along the rotor magnet, and $I_q$, at a right angle to it. Two PI controllers work on these two values. The $I_d$ reference is zero for a PM motor, and the $I_q$ reference comes from the desired torque.

## 10. How to aim to a moving target?
The carrot hangs from a stick on the donkey itself. The donkey walks towards it, and the carrot always stays the same distance ahead.

In the motor the rotor magnet is the donkey and the stator field is the carrot. The rotor turns towards the stator field. If the controller moves the field so that it always stays $90°$ ahead of the rotor, the torque is constant and as large as possible. For this it must know where the rotor is at every instant.

## 11. A Few Useful Mathematical Tools
Two changes of coordinates do the work:

- **Clarke**: three phase quantities become two, on fixed axes $\alpha$ and $\beta$.
- **Park**: the two fixed axes become two axes that turn with the rotor, $d$ and $q$.

After both, a sinusoidal three-phase system in steady state is described by two constant numbers.

## 12. Clarke Transformation
In a star connection without neutral wire the third current is known from the other two, $I_c=-I_a-I_b$. Three numbers carry the information of only two.

The figure shows this in space. Each current has its own axis, and the three values together are one point. The coloured path goes $i_a$ along the red axis, then $i_b$ parallel to the orange axis, then $i_c$ parallel to the blue axis. Because the sum is zero, the point always stays in the purple plane. With balanced currents it moves on a circle.

In a plane two axes are enough. Clarke chooses $\alpha$ along phase $a$ and $\beta$ at $90°$ to it.

Move the slider and look straight down on the plane. The axes $a$, $b$ and $c$ now appear $120°$ apart. This is the usual vector diagram of a three-phase system.

The transformation saves a current sensor and one controller. The name comes from Edith Clarke; the link leads to her biography.

## 13. How do you define the resultant (black) phasor?
Each phase produces a field along its own axis. The axes are $120°$ apart in space, and the currents are $120°$ apart in time. The coloured vectors only grow and shrink on their axes. The black vector is their sum, and it turns with a constant length of 1.5 times the phase amplitude.

To define the black vector we do not need three numbers. Its length and angle are enough, or its two components on the axes $\alpha$ and $\beta$.

## 14. Clarke Transformation
On the left the current vector $\vec i_s$ is projected on the three phase axes; the projections are the phase currents. At this instant $i_a$ is positive, $i_b$ and $i_c$ are negative, so their arrows point against their axes. On the right the same vector has the components $i_\alpha$ and $i_\beta$.

The $\alpha$ axis lies on phase $a$, therefore $i_\alpha=i_a$. For the other axis $i_\beta=(i_a+2i_b)/\sqrt 3$.

**Check:** a length of 1 at $20°$ gives $i_a=0.940$ and $i_b=\cos(20°-120°)=-0.174$. Then $i_\beta=(0.940-0.347)/\sqrt 3=0.342=\sin 20°$.

## 15. Clarke Transformation
The rows of the matrix are the projections of the phase axes: $\cos 0°,\cos 120°,\cos 240°$ in the first row and the sines in the second.

The factor $\frac{2}{3}$ makes the length of the vector equal to the amplitude of the phase current, because the three phases together give $\frac{3}{2}$ of it. With $\sqrt{2/3}$ the power would be preserved in place of the amplitude. Both versions are in use, so check the factor before you use a formula from another book. With the $\frac{2}{3}$ version the power is $p=\frac{3}{2}(v_\alpha i_\alpha+v_\beta i_\beta)$.

## 16. Clarke Transformation: The Factor 2/3
Draw each current along the axis of its phase and add them. In the figure $\omega t=20°$: $i_a=0.940$, $i_b=-0.174$, $i_c=-0.766$. The negative currents point against their axes. The sum has the length 1.5 and the angle 20°.

Why always 1.5: write $\cos x=\frac12(e^{jx}+e^{-jx})$ for the three currents. The three terms that turn forward are in phase and add to $\frac32\hat Ie^{j\omega t}$. The three terms that turn backward are 120° apart and cancel. This holds for a balanced sinusoidal system. With unbalanced currents a backward part remains, and the vector moves on an ellipse.

**Click 1.** The factor $\frac23$ removes the 1.5. The real part of the bracket is the first row of the matrix, the imaginary part the second row.

**Click 2.** The three phases together have 1.5 times the power of the product of two amplitudes, for example $p=3\cdot\frac12\hat V\hat I\cos\varphi$. So the factor $\frac32$ must come back in the power and in the torque. It returns on the slide about the torque.

## 17. Park Transformation
The Park transformation looks at the current vector from a coordinate system that turns with the rotor. The axis $d$ (direct) lies on the rotor flux, the axis $q$ (quadrature) is $90°$ ahead.

Both sides of the figure show the same machine at the same moment.

- **Left, seen from the stator:** the magnet turns, and the current vector $i$ turns with it. Its projections $i_\alpha$ and $i_\beta$ alternate.
- **Right, seen from the rotor:** the magnet and the vector stand still, and the stator turns backwards. The projections $i_d$ and $i_q$ are two constant numbers.

The dots and crosses are the present currents in the three phase windings. The slider changes the angle between the vector and the $d$ axis. At $90°$ only $i_q$ is left.

## 18. Park Transformation in Space
In the film a spaceship has to dock at a station that is spinning. From outside the task looks impossible. The pilot makes his ship spin at the same speed, and from his seat the station stands still. Then docking is an ordinary manoeuvre.

The Park transformation does the same. We sit on the rotor, and a current vector that turns with the rotor becomes a vector at rest.

## 19. Park Transformation
$i_\alpha$ and $i_\beta$ are sinusoidal in steady state. Seen from the rotating rotor frame they are constant.

- **Why constants are better:** a PI controller has no steady-state error for a constant reference, but it always lags behind a sine wave.
- **The price:** the transformation needs the rotor angle $\theta$ at every calculation step, from an encoder or an estimator. The same angle is needed again to come back.

About the first line of the slide: the Park transformation goes from the stationary $\alpha\beta$ frame to the rotating $dq$ frame. The step from the rotating to the stationary frame is the inverse transformation.

**Figure.** The same PI gains control the same R-L load, once with the sinusoidal current $i_\alpha$ and once with $i_q$. The bandwidth is 200 Hz, the output 50 Hz. At 20 ms the reference rises from 10 to 15 A. Above, the current has almost the correct amplitude (97 %) but lags by 14°, also in steady state. The error vector is 24 % of the reference. Below, the error disappears a few milliseconds after each step. The lower case includes the decoupling that is explained with the control of the PMSM.

## 20. Park Transformation
On the left the currents $i_\alpha$ and $i_\beta$ as an observer on the stator sees them: two sine waves with a shift of $90°$. On the right the same currents as an observer on the rotor sees them: two constant values.

Nothing has changed physically. If the torque demand rises, the constant $i_q$ makes a step, while the sine waves on the left would change in amplitude and in phase.

## 21. Park Transformation
The $d$ axis is turned by $\theta$ against $\alpha$. Project the two components on the new axes:

- on $d$: $I_\alpha$ contributes $I_\alpha\cos\theta$ and $I_\beta$ contributes $I_\beta\sin\theta$
- on $q$: $I_\beta$ contributes $I_\beta\cos\theta$ and $I_\alpha$ contributes $-I_\alpha\sin\theta$

**Test:** a vector of the length $I$ along $d$ has $I_\alpha=I\cos\theta$, $I_\beta=I\sin\theta$. The formulas give $I_d=I(\cos^2\theta+\sin^2\theta)=I$ and $I_q=0$, as expected. The length of the vector never changes: $I_d^2+I_q^2=I_\alpha^2+I_\beta^2$.

## 22. Reference Frames
The three systems side by side, with the axes above and the time functions below:

- **abc**: three axes at $120°$, three sine waves
- **αβ**: two fixed axes at $90°$, two sine waves
- **dq**: two axes that turn with the rotor, two constants

The measurement gives the first system, the control works in the last one, and the inverter needs the first or the second again.

## 23. Clarke and Park Transformations
The figure shows the same rotating vector in three descriptions, one below the other.

- **a b c:** the vector is built from the three phase currents along their axes.
- **α β:** it has two components on fixed axes. They still alternate.
- **d q:** the axes turn together with the vector, and its components are flat lines.

The slider "Frame speed" shows what happens if the axes do not turn with the current. At 0 % the frame stands still, and $d$ and $q$ alternate just like $\alpha$ and $\beta$. At 90 % they alternate slowly, with the difference frequency. Only at 100 % are they constant. This is why the transformation needs the angle of the rotor.

## 24. Torque and Flux Control
For a machine with surface magnets the torque is

$$T=\frac{3}{2}\,p\,\lambda_{pm}\,i_q$$

with $p$ pole pairs and the magnet flux linkage $\lambda_{pm}$. Only $i_q$ produces torque.

$i_d$ acts along the rotor flux and changes the flux in the air gap. In a PM machine the magnet already gives the flux, so $i_d=0$ at normal speeds. A negative $i_d$ weakens the field for higher speeds. In an induction motor there is no magnet, so $i_d$ must be positive to create the rotor flux. The pair corresponds to the field current and the armature current of a DC motor.

**Figure.** A rotor with surface magnets and one pole pair. The $d$ axis points out of the north pole, the $q$ axis is 90° ahead. The current vector $i_s$ is split into $i_d$, in line with the magnet, and $i_q$, at a right angle to it. $i_q$ pulls the rotor forward. $i_d$ makes the field of the magnet stronger (positive) or weaker (negative).

## 25. Torque and Flux Control: Machine Model
In the rotating frame the machine becomes two simple DC circuits. Each has a resistance, an inductance and a speed voltage (purple). The speed voltages appear because the frame turns: the derivative of a rotating vector contains $j\omega$ times the vector itself.

- The current of one axis produces a voltage in the other axis. This is the cross-coupling.
- The magnet appears only in the $q$ axis, as the back EMF $\omega\lambda_{pm}$.

The model is for surface magnets, where $L_d=L_q=L$. $\omega$ is the electrical speed, $\omega_m$ the mechanical speed and $p$ the number of pole pairs (in the first line of click 1, $p$ is the power).

**Click 1.** Multiply the voltages by the currents. The two terms with $\omega L$ cancel: $-\omega Li_qi_d+\omega Li_di_q=0$. What is left besides loss and stored energy is the mechanical power.

**Click 2.** Divide by $\omega_m$. The torque is proportional to $i_q$ and does not depend on $i_d$. This is the reason for $i_d^*=0$: any $i_d$ would only add copper loss. At high speed $\omega\lambda_{pm}$ reaches the voltage limit of the inverter. Then a negative $i_d$ reduces the $q$ voltage by $\omega L|i_d|$: this is field weakening.

For a machine with buried magnets $L_d\ne L_q$ and a reluctance torque $\frac32p(L_d-L_q)i_di_q$ is added.

**Click 3.** $1.5\cdot4\cdot0.1\cdot10=6$ Nm.

## 26. Field oriented control, live
The red arrow is the stator current vector, $d$ is the axis of the magnet.

- **Turns with the rotor**, $\delta=90°$: the whole current is $i_q$ and the torque is constant and at its maximum. The phase currents still alternate.
- Move $\delta$ to $45°$: the same copper loss gives only 71 % of the torque. At $0°$ there is no torque at all.
- **Turns 22 % faster**: the angle changes all the time, and the torque alternates with zero average. This is a synchronous motor that has lost its synchronism.

The controller has one task: keep the angle between the current and the magnet constant.

## 27. Inverse Transforms
The controllers deliver the voltage commands $v_d$ and $v_q$, two slowly changing numbers. The inverter cannot use them directly, because its legs need three sinusoidal references in the stationary frame. So we go back in the opposite order: first the inverse Park, then the inverse Clarke transformation.

## 28. Inverse Park Transform
Turn the vector back by $\theta$. The matrix of a rotation is orthogonal, so its inverse is its transpose: only the sign of the sine terms changes.

**Test:** with $I_d=0$ and $I_q=I$ we obtain $I_\alpha=-I\sin\theta$ and $I_\beta=I\cos\theta$. This vector lies $90°$ ahead of the $d$ axis, as it should.

Use the same $\theta$ in both directions. In a digital controller the output appears one or two sampling periods later. At high speed the angle must be corrected for this delay.

**Figure.** The projection on the $\alpha$ axis. $I_d$ contributes $I_d\cos\theta$ to the right. $I_q$ points to the left of the $\beta$ axis and contributes $-I_q\sin\theta$. The black point is the sum $I_\alpha$. For $I_\beta$ project on the vertical axis in the same way: both contributions are positive there.

## 29. Inverse Clarke Transform
Project the vector on the three phase axes. Phase $a$ lies on $\alpha$, so $i_a=i_\alpha$. The axis of $b$ is at $120°$: $\cos 120°=-\frac{1}{2}$ and $\sin 120°=\frac{\sqrt 3}{2}$. The axis of $c$ is at $240°$, where the sine is negative.

The sum of the three lines is zero, as it must be. No factor is needed here, because it was already used in the forward transformation.

## 30. Whole Workflow
The figure is the whole loop with the signals at every point. It is a simulation of a permanent magnet motor. At the middle of each window the torque command $i_q^*$ steps from 4 A to 10 A. The dashed line in the window of $i_d$ and $i_q$ is the command.

Start at the motor and follow the arrows:

1. Measure the phase currents $i_a$, $i_b$, $i_c$.
2. Clarke: three alternating values become two.
3. Park: with the rotor angle $\theta$ the two alternating values become $i_d$ and $i_q$.
4. Two PI controllers compare $i_d$ and $i_q$ with the commands and give $v_d$ and $v_q$.
5. Inverse Park: back to the stationary frame.
6. Inverse Clarke and PWM, or space vector modulation directly from $\alpha\beta$.

Only the purple part works in the rotating frame. There the command is a step, and the PI controller has no error after a short time. Increase the frequency: the curves on the right become faster, those on the left keep their shape. All of this runs in every switching period, typically every 50 to 100 µs.

## 31. Classical Vector Control Diagram
A classical vector control diagram has the same parts in every textbook. Look for these:

- an outer speed loop that gives the torque command $i_q^*$, and a flux or $i_d^*$ command
- two inner current loops with PI controllers
- the inverse transformations and the PWM in front of the inverter
- the current measurement with Clarke and Park in the feedback path
- the angle $\theta$, from a sensor or an estimator, which goes to both Park blocks

The current loops must be several times faster than the speed loop. Then the speed controller can treat the torque as a direct input.

## 32. Vector Control in PMSM
Three loops are nested here. The position controller gives a speed reference, the speed controller gives $i_{q,ref}$, and the current controller gives the voltage $u_q$. The second axis has $i_{d,ref}=0$, because the magnet provides the flux.

The encoder measures the rotor angle $\alpha$. It is used three times: as feedback of the position, after differentiation as the speed, and in both Park transformations. The angle must be the electrical one, the mechanical angle times the number of pole pairs. Note that $\alpha$ is the angle here, while $u_\alpha$ and $i_\alpha$ are components on the $\alpha$ axis.

## 33. Vector Control in PMSM: Current Loop
How to choose the gains of the inner loops. In the machine model the two axes disturb each other through the speed voltages. The controller knows $\omega$, $L$, $\lambda_{pm}$ and the currents, so it can calculate these voltages and add them to its output. For the $d$ axis the added term is $-\omega L\,i_q$. This is called decoupling or feed-forward.

**Click 1.** After that only a resistance and an inductance remain, a first-order system. $v'_q$ is the output of the PI controller alone.

**Click 2.** With $K_i/K_p=R/L$ the zero of the controller cancels the pole of the machine. The open loop is $\omega_c/s$, with a phase margin of 90°. The closed loop is a first-order lag without overshoot.

**Click 3.** The delay of sampling and PWM is about $1.5$ switching periods. It limits the bandwidth to about a tenth of $f_s$. At $f_s=10$ kHz, 500 Hz is a careful choice. The rise time from 10 to 90 % is $2.2/\omega_c$.

**Figure.** A step of $i_q$ to 10 A at an electrical frequency of 200 Hz, simulated with these values. Without decoupling $i_d$ is pushed up to 3.2 A, and $i_q$ needs more than 2 ms to reach 90 %. The integrators correct the error in the end, but slowly, with the time constant $L/R=10$ ms.

Left out: the delay of the digital controller and the voltage limit $V_{DC}/\sqrt3$. With a low DC voltage the limit makes the step slower, and the integrator needs an anti-windup.

## 34. Vector Control in Induction Motors
In an induction motor the rotor flux is not fixed to the rotor. It slips with respect to it, so an encoder alone does not give its angle. Indirect field oriented control calculates the slip from the current references:

$$\omega_{sl}=\frac{R_r}{L_r}\,\frac{i_{qs}^*}{i_{ds}^*},\qquad \theta_e=\int(\omega_r+\omega_{sl})\,dt$$

$\omega_r$ is the electrical rotor speed. $i_{ds}^*=\psi_r^*/L_m$ creates the flux, $i_{qs}^*$ the torque. Neither is zero in normal operation.

The weak point is $R_r$: it rises with the temperature, the calculated angle becomes wrong, and flux and torque are no longer separated.

## 35. Summary
The rider holds the carrot in front of the donkey: the pull $I_Q$ points forward and moves it. $I_D$ points upwards, at a right angle to the motion, and gives no work.

Keep the current vector $90°$ ahead of the rotor flux, and update it as the rotor turns. This is field oriented control in one picture.

## 36. Further Reading
Start with the first link, a short article with animations in which the figures of this lecture appear in motion. The application notes of TI and NXP show how the equations become code for a microcontroller. The last link belongs to the next part, space vector PWM.

Some of these documents may have moved since the slides were written. Their titles are enough to find them again.

## 37. 3-Phase Two-Level Inverter
The complete drive: a six-pulse diode rectifier, the DC link capacitor and the two-level inverter. Here the legs are called W, V and U, from left to right. The motor is drawn as an inductance and a resistance per phase with a common star point.

"Two-level" means that each output terminal can be connected to only two potentials, the positive or the negative rail. The anti-parallel diodes are left out in the drawing. A real inverter cannot work without them.

## 38. 3-Phase Two-Level Inverter
Upper and lower switch of a leg are never closed together and never open together, apart from the dead time. So a leg behaves as a change-over switch with two positions.

Position 1: the top switch is closed and the terminal is at the positive rail. In the figure leg W is in this position. The current $i_w$ flows into the motor and returns through V and U.

## 39. 3-Phase Two-Level Inverter
Position 0: the bottom switch is closed and the terminal is at the negative rail. Here legs V and U are in this position.

Three legs with two positions each give $2^3=8$ combinations. We write them as a binary number in the order W V U. The state of the figure is 100.

## 40. Voltage Vectors
Each of the eight states gives one voltage vector. Six of them have the length $\frac{2}{3}V_{DC}$ and point in directions that are $60°$ apart. The two states 000 and 111 connect all terminals to the same rail and give the zero vector.

The axes are those of the phases: U at $0°$, V at $120°$, W at $240°$. The numbers of the vectors follow the binary code W V U, so around the circle the order is $v_1,v_3,v_2,v_6,v_4,v_5$. Neighbours differ in only one digit. Some books number the vectors around the circle, so check the convention.

## 41. 000 - v_0 (zero vector)
Read the list with the code W V U:

- One leg high (001, 010, 100): the vector points in the direction of this phase, $+U$, $+V$ or $+W$.
- Two legs high (011, 101, 110): it points against the phase that is low, $-W$, $-V$ or $-U$.
- All equal (000, 111): zero.

The length follows from the phase voltages. For 001: $v_u=\frac{2}{3}V_{DC}$, $v_v=v_w=-\frac{1}{3}V_{DC}$, and the Clarke transformation gives $v_\alpha=\frac{2}{3}V_{DC}$, $v_\beta=0$.

**Figure.** The phase voltages in units of $V_{DC}$, drawn along the axes of U, V and W and added tip to tail. A negative voltage points against its axis. For 001 the sum is $\frac23+\frac13=1$ long, and the factor $\frac23$ of the Clarke transformation gives the black vector $v_1$ with the length $\frac23V_{DC}$. For 011 two phases have $+\frac13$ and one has $-\frac23$. The sum has the same length and points to 60°.

## 42. Voltage Vectors: V0
**000.** All three terminals are connected to the negative rail. All line voltages are zero, and so are the phase voltages. The motor currents do not stop. They circulate through the lower switches and diodes and decay slowly. The DC link delivers no current during this time.

## 43. Voltage Vectors: V1
**001.** Only U is at the positive rail. The current flows from the positive rail into phase U and returns through V and W.

V and W are in parallel, and this pair is in series with U. So $v_u=\frac{2}{3}V_{DC}$ and $v_v=v_w=-\frac{1}{3}V_{DC}$. The vector points to $0°$, along the axis of U. The arrows show the currents that this voltage drives in the steady state; with a real inductive load they follow with a delay.

## 44. Voltage Vectors: V2
**010.** Only V is high. $v_v=\frac{2}{3}V_{DC}$, the other two phases have $-\frac{1}{3}V_{DC}$. The vector points along the axis of V, to $120°$.

From $v_1$ to $v_2$ two legs must switch, U and V. A good modulation avoids such steps. The vector between them, $v_3$, needs only one switching from either side.

## 45. Voltage Vectors: V3
**011.** U and V are high, W is low. Now U and V are in parallel and carry $+\frac{1}{3}V_{DC}$ each, while W has $-\frac{2}{3}V_{DC}$. The vector points against the axis of W, to $60°$.

It has the same length as $v_1$ and $v_2$, although two phases are connected to the positive rail.

## 46. Voltage Vectors: V4
**100.** Only W is high. $v_w=\frac{2}{3}V_{DC}$ and $v_u=v_v=-\frac{1}{3}V_{DC}$. The vector points along the axis of W, to $240°$. It is the opposite of $v_3$: every leg has the other position.

## 47. Voltage Vectors: V5
**101.** W and U are high, V is low. $v_v=-\frac{2}{3}V_{DC}$ and $v_u=v_w=\frac{1}{3}V_{DC}$. The vector points against the axis of V, to $300°$. It is the opposite of $v_2$.

## 48. Voltage Vectors: V6
**110.** W and V are high, U is low. $v_u=-\frac{2}{3}V_{DC}$ and $v_v=v_w=\frac{1}{3}V_{DC}$. The vector points to $180°$, the opposite of $v_1$.

With this all six directions are complete. Applied one after the other for $60°$ each, in the order $v_1,v_3,v_2,v_6,v_4,v_5$, they give the six-step inverter.

## 49. Voltage Vectors: V7
**111.** All terminals are at the positive rail. For the motor this is the same as 000: zero voltage, circulating current.

Two different zero states are useful. From any active vector, one of them can be reached with a single switching: 000 from the states with one leg high, 111 from the states with two legs high. The modulator uses both.

## 50. Square Wave Operation
In square wave operation only the six active vectors are used, each for one sixth of the period. The voltage vector does not turn smoothly, it jumps by $60°$ each time.

The motor turns, but the current contains the 5th, 7th, 11th harmonic, and the torque has a ripple with six times the output frequency.

## 51. What about the vectors in between?
For a smooth rotating field we need a vector that points in any direction with any length. The animation shows the target: the fields of the three phases along the air gap and their sum (black). The sum is a sine wave that moves with constant speed and constant amplitude 1.5.

The inverter can only produce six directions. The question is how to obtain the ones in between.

## 52. What about the vectors in between?
The same motion as vectors. The phase vectors change their length on fixed axes; the black resultant turns with a constant length. At the start phase A has its maximum, 1, and the other two have $-0.5$, so the resultant is $1+0.25+0.25=1.5$.

We want the inverter voltage to behave like the black vector.

## 53. What about the vectors in between?
Both views together: the vectors at one instant on the left, the distribution along the air gap on the right. The position of the peak on the right is the angle of the black vector on the left.

The answer to the question of the title is averaging. The motor inductance does not react to single pulses, only to their mean value over a switching period. If we switch quickly between two neighbouring vectors, the motor sees a vector between them.

## 54. Voltage Synthesizing
The wanted vector $v_{ref}$ lies at $38.3°$, between $v_1$ (001) at $0°$ and $v_3$ (011) at $60°$. These two neighbours are used to build it. The percentage gives its length relative to the chosen maximum.

Other vectors would also be possible, but the two neighbours are the shortest way. They keep the voltage steps and the ripple small, and only one leg switches between them.

## 55. Voltage Synthesizing
The volt-seconds of the pulses must equal those of the reference in each period $T_s$. Split $v_{ref}$ along the two neighbours and solve the triangle:

$$\frac{T_1}{T_s}=\frac{\sqrt 3|v_{ref}|}{V_{DC}}\sin(60°-\phi),\qquad \frac{T_3}{T_s}=\frac{\sqrt 3|v_{ref}|}{V_{DC}}\sin\phi$$

The rest of the period is filled with the zero vectors. For $\phi=38.3°$ and $|v_{ref}|=0.913\,V_{DC}/\sqrt 3$: $T_1=0.913\sin 21.7°=33.8\ \%$, $T_3=0.913\sin 38.3°=56.6\ \%$, $T_0=9.7\ \%$.

The dashed arc has the radius $V_{DC}/\sqrt 3$. Inside it $T_0$ is never negative, so the vector can turn a full circle.

## 56. Voltage Synthesizing: Derivation
Where the formulas of the slide before come from. The average of the vector in one period must be $v_{ref}$: $T_sv_{ref}=T_1v_1+T_3v_3$. The zero vectors add nothing.

Look at the height of the tip above the direction of $v_1$. The part $v_1$ has no height, so only $v_3$ counts. It makes an angle of 60° with $v_1$.

**Click 1.** $\frac23\sin60°=\frac{1}{\sqrt3}$, and $T_3$ follows. For $T_1$ measure the height above the direction of $v_3$: the angle is then $60°-\phi$.

**Click 2.** $\sin(60°-\phi)+\sin\phi=2\sin30°\cos(30°-\phi)=\cos(30°-\phi)$. The two times together cannot be longer than $T_s$.

**Click 3.** The worst case is $\phi=30°$, in the middle of the sector, where the cosine is 1. A vector that turns through all angles must respect this limit. It is the circle inside the hexagon. At $\phi=0$ alone $\frac23V_{DC}$ would be possible.

**Click 4.** $540/\sqrt3=312$ V, or 220 V rms. The same number appears again with the third harmonic injection.

## 57. PWM Generation
The vector can also be produced with a carrier.

- **Left:** the reference vector is projected on the axes of the three phases. This gives three control voltages. A negative value points against its axis.
- **Right:** the three control voltages are compared with one triangle. A leg is high while its control voltage is above the triangle, so every crossing switches one leg. The percentages are the shares of the period in which the legs are high.
- **Below:** as the vector turns, the control voltages follow three sine waves.

The vector turns slowly here and two carrier periods fill the picture. In a real inverter there are many carrier periods in one turn, so the control voltages are nearly constant during each of them.

The highest line belongs to the leg that stays high for the longest time. Reduce the length of the vector: the three lines come closer together, and all legs approach 50 %.

## 58. PWM Generation
This is one carrier period of the previous slide in slow motion. The vertical line moves through the period. The digits are the states of the legs in the order W V U, as before.

Start at the peak of the triangle: all legs are low, 000. The line of U is crossed first (001), then V (011), then W (111). In the second half the order is reversed. Only one leg switches at each crossing.

Check the shares for $\phi=46°$ and $|v_{ref}|=V_{DC}/3$, which is 66.7 % of $V_{DC}/2$:

$$T_1=\frac{1}{\sqrt 3}\sin 14°=14\ \%,\qquad T_3=\frac{1}{\sqrt 3}\sin 46°=41.5\ \%$$

The zero time is the rest, 44.5 %. The figure uses pure sine references, so this time is divided unequally: 26.8 % for $v_0$ and 17.7 % for $v_7$. Space vector PWM divides it into equal halves of 22.3 %.

Change the angle: in the next sector $v_1$ is replaced by $v_2$, and the sequence becomes 000, 010, 011, 111.

## 59. PWM Generation
The order $000\to001\to011\to111$ changes one digit at each step, so only one leg switches at a time. In the second half of the period the sequence runs backwards: $111\to011\to001\to000$. The next period can start with 000 again without an extra switching.

- Each leg turns on and off exactly once per period, so the losses are low.
- The pulses are centred in the period, which gives a small current ripple.

In the next sector the active vectors change, for example to 011 and 010, but the rule stays the same.

**Figure.** One complete switching period for the example $\phi=46°$ and $|v_{ref}|=V_{DC}/3$, with equal zero times: $T_1=14\ \%$, $T_3=41.5\ \%$ and $T_0=44.5\ \%$ of $T_s$. Each active time is divided into two halves, the zero time into a quarter at each end and a half in the middle. Every border between two columns is one switching of one leg. Count them: six in one period, two for each leg.

## 60. PWM Generation
The figure shows one switching period in slow motion.

- **Left:** the present state of the three legs. Each leg connects its phase to the upper or to the lower rail.
- **Right:** the pulses of the three legs. The line moves through the period.
- **Middle:** the average of all vectors applied so far. During $v_1$ it moves to the right, during $v_3$ in the direction of $60°$. During the zero vectors $v_0$ and $v_7$ it waits.

At the end of the period the average is exactly at $v_{ref}$. The motor inductance reacts only to this average.

Change the angle: at $60°$, $120°$ and so on one of the two neighbours is replaced by the next one. At exactly $60°$ one vector alone is enough. Reduce the length: the active vectors become shorter and the zero vectors longer. The sequence always starts and ends with $v_0$ and has $v_7$ in the middle, so each leg switches on and off only once.

## 61. Space vector PWM, live
The red vector is the sum of the purple and the orange part. The lengths of these parts are the shares of time of the two neighbours. The graph below shows the references of the three legs over a full output period; the black line is the common part added to all three.

- Choose **Sinusoidal** and move the amplitude above 100 %: the references leave the limits.
- At the same amplitude choose **Third harmonic** or **Space vector**: the references fit again, up to 115 %.
- Compare the zero intervals: with space vector PWM $v_0$ and $v_7$ have the same length.

The added common part changes the leg voltages, but not the voltage between two legs.

## 62. SPWM vs SVPWM
The hexagon joins the tips of the six vectors, at the distance $\frac{2}{3}V_{dc}$. Every point inside can be reached as an average.

- For a sinusoidal output the vector must turn on a circle. The largest circle inside the hexagon has the radius $\frac{2}{3}V_{dc}\cos 30°=\frac{1}{\sqrt 3}V_{dc}=0.577V_{dc}$. Space vector PWM uses it fully.
- Sine PWM reaches only $\frac{1}{2}V_{dc}$, the smaller circle.

The hexagon is the limit of the hardware, the small circle is only a limit of the method. The radius is the peak value of the phase voltage.

## 63. SPWM vs SVPWM
**Click 1.** The two zero vectors are placed symmetrically, so the current ripple is smaller than with sine PWM, mainly at high modulation. At low modulation the difference is small.

**Click 2.** $\frac{1}{\sqrt 3}\big/\frac{1}{2}=1.155$: from the same DC link we get 15 % more output voltage. This is free, because it needs only different numbers in the software. For the same power the motor current is lower by the same factor.

**Figure.** The rms ripple of the current in an inductive load over the fundamental, calculated for the same carrier frequency ($m_f=63$) and relative to SPWM at its limit. Below half of the range both methods are equal. At $\hat V_1=\frac{V_{DC}}{2}$ the ripple of SVPWM is 18 % lower. The red curve ends there, the blue one continues to 1.15.

## 64. SPWM vs SVPWM
In sine PWM the reference of each leg may reach the peak of the carrier, $m_a=1$. The leg voltage, measured from the midpoint of the DC link, then has a fundamental with the peak $\frac{V_{DC}}{2}$. In a balanced load the fundamental of the phase voltage is the same, so

$$\hat V_{p-n}=\frac{V_{DC}}{2}$$

If the sine is raised further, its peaks are cut off and low-order harmonics appear.

## 65. SPWM vs SVPWM
The three-phase diode rectifier gives the average DC voltage

$$V_{DC}=\frac{3\sqrt 2}{\pi}V_{l-l}=1.35\cdot 400=540\ \text{V}$$

This is the value under load with a continuous current. At no load the capacitor charges to the peak of the line voltage, $\sqrt 2\cdot 400=566$ V. The calculation of the next slides uses 540 V.

## 66. SPWM vs SVPWM
$$V_{phase,rms}=\frac{V_{DC}}{2\sqrt 2}=\frac{540}{2.83}=191\ \text{V}$$

The grid has $400/\sqrt 3=231$ V per phase, and a standard motor is built for this value. With sine PWM the motor gets only 83 % of its rated voltage. At rated frequency the flux is then lower by 17 %, and for the same torque the motor needs about 20 % more current. Voltage has been lost between the grid and the motor, although no component is faulty.

## 67. How can you increase the output voltage beyond the DC-link voltage limit?
It looks like magic, but it is allowed. Each leg is limited to $\pm V_{DC}/2$ against the midpoint. The motor does not see the leg voltages, it sees their differences.

So we may add the same voltage to all three legs without changing anything for the motor. If this common voltage is negative when a leg reference has its positive peak, the peak becomes lower and there is room for a larger sine wave. The third harmonic does this.

## 68. Third Harmonic Injection (THIPWM)
**Click 1:** the left side shows the dc link and leg U. The output U is measured against the midpoint $o$. The two rails of the dc link are the dashed limits of the diagram.

The grey curve is the voltage we want. Its peak is 15.5 % higher than $V_{DC}/2$. The leg cannot produce the red part. There the upper switch is closed for 100 % of the time, and more is not possible. The blue curve is what remains.

Reduce the modulation index to 100 %: the sine just touches the rails. This is the limit of a sine reference, $\hat V=V_{DC}/2$.

## 69. Third Harmonic Injection (THIPWM)
The blue curve is the voltage of leg U. It stays inside the rails, although its fundamental, the dashed curve, is 15.5 % higher than $V_{DC}/2$. The top is flat with two small humps. It is

$$v(t)=\hat V_1\sin\omega t+\hat V_3\sin 3\omega t$$

At the peak of the fundamental, $\omega t=90°$, the third harmonic (purple) has its negative peak and pulls the sum down. At $30°$ it lifts the sum up, where there is still room.

Move the slider to 0 %: without the third harmonic the same fundamental leaves the rails.

## 70. Third Harmonic Injection (THIPWM)
The best amplitude of the third harmonic is $\frac{1}{6}$ of the fundamental. The sum then has its maxima where

$$\cos\omega t+\frac{3}{6}\cos 3\omega t=0\ \Rightarrow\ \omega t=60°,\,120°$$

These are the green points. At $\omega t=\pi/3$ the third harmonic is zero, $\sin 180°=0$. Only the fundamental remains, and it must equal the limit:

$$\hat V_1\sin 60°=\frac{V_{DC}}{2}\ \Rightarrow\ \hat V_1=\frac{V_{DC}}{\sqrt 3}=0.577\,V_{DC}$$

The peak-to-peak value of the fundamental is $\frac{2}{\sqrt 3}V_{DC}=\frac{2}{3}\sqrt 3\,V_{DC}$, as written in the figure. It is 15.5 % more than the distance of the rails.

Move the slider: below 115.5 % the green points lie under the rail. Above it they leave the rails, and the index is too high.

## 71. Third Harmonic Injection (THIPWM): Why 1/6?
We look for the third harmonic that makes the peak of the sum as low as possible.

**Click 1.** All curves in the upper graph meet at two points, 60° and 120°, because the third harmonic is zero there. The value is $\sin60°=0.866$. Whatever $k$ we choose, the peak is at least 0.866.

**Click 2.** We reach this bound only if the curve is horizontal at 60°. The derivative is $\cos\omega t+3k\cos3\omega t$. At 60° it is $\frac12-3k$, so $k=\frac16$. With this value the second derivative there is negative, so it is a maximum.

The lower graph shows the peak for all values of $k$. With $k=0$ the peak is 1. For $k>\frac16$ two humps grow at the sides and the peak rises again. The minimum is flat: with $k=\frac14$ the peak is only 2.9 % higher. Some converters use $\frac14$, because the current ripple is then slightly smaller.

**Click 3.** Now let the peak touch the rail. $\frac{2}{\sqrt3}=1.155$ is the gain of 15.5 % over sinusoidal PWM.

## 72. Third Harmonic Injection (THIPWM)
Three times $120°$ is $360°$, so the third harmonics of the three legs are in phase.

- **Upper diagram:** the voltages of the three legs against the midpoint $o$. They stay inside the rails.
- **Middle:** the star point N of the motor. With equal windings its potential is the average of the three legs. The fundamentals cancel in this average, only the third harmonic is left.
- **Lower diagram:** a winding lies between its leg and N. The third harmonic is on both sides and disappears in the difference. The windings see pure sine waves with a peak of $1.155\,V_{DC}/2=312$ V.

The right side shows the potentials of the present moment as heights. The bar N moves up and down with three times the output frequency.

Set the third harmonic to 0 %: the winding voltages do not change, but the legs would have to leave the rails.

Condition: the star point must not be connected. With a neutral wire a third harmonic current would flow.

## 73. Common-Mode Voltage
The winding does not see the common voltage, but the machine as a whole does. The third harmonic is only its slow part. The real waveform is a staircase with the switching frequency.

The figure shows two switching periods of space vector PWM ($\phi=46°$, $|v_{ref}|=V_{DC}/3$). $o$ is the midpoint of the DC link.

**Click 1.** With 000 or 111 all legs have the same potential. With an active vector two legs are on one rail and one is on the other, so the average is $\pm\frac13\cdot\frac{V_{DC}}{2}$.

**Click 2.** One leg moves by $V_{DC}$, so the average moves by a third of it. This happens six times per switching period.

**Click 3.** The star point is not connected, but there are stray capacitances from the winding to the stator iron and through the air gap to the rotor. Each step pushes a short current through them to ground: $2\cdot10^{-9}\cdot180/10^{-7}=3.6$ A. The capacitance and the switching time are typical values for a motor of some kilowatts and an IGBT.

Consequences in practice: radio interference, false trips of residual current devices, and currents through the bearings that damage their surface. Remedies are a shielded motor cable, a common-mode choke, an insulated bearing or a grounding brush. Some PWM methods avoid the zero vectors and keep $v_{cm}$ within $\pm V_{DC}/6$.

## 74. Third Harmonic Injection (THIPWM)
$$V_{phase,rms}=\frac{\hat V_1}{\sqrt 2}=\frac{V_{DC}}{\sqrt 3\sqrt 2}=\frac{540}{2.449}=220\ \text{V}$$

Compared with 191 V this is 15.5 % more. The grid had 231 V, so 95 % of the rated voltage is now available. In the line voltage it is 382 V in place of 331 V.

## 75. Third Harmonic Injection (THIPWM)
The modulation index rises from zero to 115.5 %, where 100 % is a fundamental with the peak $V_{DC}/2$. Touch the slider to set it yourself. The numbers below give the rms value of the phase voltage for $V_{DC}=540$ V.

- **Up to 100 %:** a pure sine reference would also fit between the rails. At 100 % the phase voltage is 191 V.
- **From 100 % to 115.5 %:** only the waveform with the third harmonic fits. Choose "sine only" to see the part that is missing.
- **At 115.5 %:** the humps touch the rails. The phase voltage is 220 V.

Beyond this point overmodulation begins, also with this method. The percentages at the switches show how long each switch is closed in one switching period, at the moment of the dashed line.

## 76. How about SVPWM?
One active vector has the length $\frac{2}{3}V_{DC}$. Two neighbours with 50 % each give the middle of the side of the hexagon:

$$\frac{2}{3}V_{DC}\cos 30°=\frac{1}{\sqrt 3}V_{DC}$$

This is the direction in which the hexagon is closest to its centre, so it limits the circle. At this point no time is left for the zero vectors. The result is the same as with third harmonic injection: 220 V rms for 540 V. The two methods are closely related. Space vector PWM also adds a common voltage, which is nearly a triangle with three times the output frequency.

**Figure.** Half of $v_1$ plus half of $v_3$ gives the black vector to the middle of the side of the hexagon. The angle is 30°, so its length is $\frac23V_{DC}\cos30°$. The dashed circle touches the side at this point. Every other point of the side is farther from the centre.

## 77. How about SVPWM?
Read the triangle in the figure:

- $OL=\frac{2}{3}V_{DC}$ is the length of a basic vector.
- $OM=OL\cos 30°=\frac{1}{\sqrt 3}V_{DC}$ is the radius of the inner circle of the hexagon, the limit of space vector PWM.
- $ON=OM\cos 30°=\frac{1}{2}V_{DC}$ is the projection of $OM$ on the axis of phase $a$, the limit of sine PWM.

Between the outer circle and the hexagon there are still corners. They can be used only with overmodulation, and their extreme is six-step operation with a fundamental of $\frac{2}{\pi}V_{DC}=0.637V_{DC}$.

## 78. SVPWM with a Carrier
Space vector PWM and carrier PWM are the same thing with a different common part. The proof is short.

$v_{max}$ and $v_{min}$ are the largest and the smallest of the three sine references at this instant. The triangle runs between $-V_{DC}/2$ and $+V_{DC}/2$. While it is above all three references, the state is 000. While it is below all three, the state is 111. Because the sides of the triangle are straight, these times are proportional to the distances between the outer references and the limits.

**Click 1.** Space vector PWM divides the zero time equally, so the two distances must be equal.

**Click 2.** Solve for $v_0$. In the figure it is the black curve, nearly a triangle with three times the output frequency and a quarter of the height of the sine references.

The upper graph has references with the peak $V_{DC}/\sqrt3$: they leave the limits by 15 %. The lower graph shows the same references with $v_0$ added: they touch the limits and do not cross them.

**Click 3.** This is how most microcontrollers calculate space vector PWM today. The active times $T_1$ and $T_3$ come out by themselves, because they depend only on the differences between the references.

## 79. Magnitude comparison of SPWM and SVPWM
The rms line voltage is $\sqrt 3/\sqrt 2$ times the peak phase voltage:

- **SPWM:** $\frac{\sqrt 3}{2\sqrt 2}V_{dc}=0.612\,V_{dc}$, 331 V for 540 V
- **SVPWM:** $\frac{1}{\sqrt 2}V_{dc}=0.707\,V_{dc}$, 382 V
- For comparison, **six-step:** $0.78\,V_{dc}$, 421 V, but with 31 % distortion

The result for SVPWM is easy to remember: the peak of the line voltage equals the DC link voltage. More is not possible without distortion, because no line voltage can exceed $V_{dc}$.

**Figure.** The three limits for a drive on a 400 V grid with 540 V in the DC link. SPWM stays 17 % below the motor rating, SVPWM and third harmonic injection only 5 %. The grey bar is six-step operation.
