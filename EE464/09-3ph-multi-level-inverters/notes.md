## 2. Effect of Blanking (Dead) Time
The two switches of a leg must never conduct at the same time, because they would short the source $V_d$. A real transistor needs time to turn off, longer than to turn on. The controller therefore turns one off, waits for the blanking time $t_\Delta$, and only then turns the other one on.

During this time both transistors are off, but the load current $i_A$ is inductive and must continue. It takes one of the diodes. For $i_A > 0$ this is $D_{A-}$, for $i_A < 0$ it is $D_{A+}$. The transistor signals no longer decide the output voltage, the direction of the current does.

Large IGBTs need 2 to 3 µs, small MOSFETs well below 1 µs.

## 3. Effect of Blanking (Dead) Time
The upper part shows ideal PWM: $T_{A+}$ is on while $v_{control}$ is above the triangle, and $T_{A-}$ is on for the rest.

The lower part shows the real signals. Every **turn-on** edge is delayed by $t_\Delta$, every turn-off edge stays where it was. Both pulses are therefore shorter than in the ideal case, and twice per period there is an interval with both signals at zero.

The gate driver or the PWM timer of the microcontroller inserts this delay in hardware. Do not leave it to the software.

## 4. Effect of Blanking (Dead) Time
The voltage $v_{AN}$ follows the diode that conducts during the dead time.

- $i_A > 0$: the current flows through $D_{A-}$ and holds $v_{AN}$ at 0. The pulse starts later than it should. The shaded area is **lost**.
- $i_A < 0$: the current flows through $D_{A+}$ and holds $v_{AN}$ at $V_d$. The pulse ends later than it should. The shaded area is **gained**.

The error per period is $\pm t_\Delta V_d$. Averaged over $T_s$ the leg voltage changes by $\pm\frac{t_\Delta}{T_s}V_d$. It has a constant size and depends only on the sign of the current: that is the nonlinearity.

## 5. Effect of Blanking (Dead) Time
**Click 1:** the full bridge has two legs with opposite currents. If leg A loses voltage, leg B gains, and the difference $v_o = v_{AN} - v_{BN}$ changes by twice the error of one leg.

Example: $V_d = 600$ V, $t_\Delta = 2$ µs, $f_s = 10$ kHz. The error is $2 \cdot 0.02 \cdot 600 = 24$ V.

In the diagram the straight line splits into two: the lower one for $i_o > 0$, the upper one for $i_o < 0$. The error always acts **against the current**. It reduces the voltage when voltage and current have the same sign, and increases its magnitude when they have opposite signs. Note also that the error does not shrink with the output voltage, so it matters most at low speed of a motor.

## 6. Effect of Blanking (Dead) Time
The solid curve is the ideal average output voltage, the dashed one the real one. The current lags. As long as it is negative, the actual voltage is higher than the ideal one. When the current is positive, it is lower. The jump occurs at the zero crossing of the **current**, not of the voltage.

The error is a square wave in phase with the current. It contains the 5th, 7th and higher odd harmonics, which distort the motor current and cause torque ripple. The usual correction measures the sign of the current and adds $t_\Delta/T_s$ to the duty cycle, or subtracts it.

## 7. Effect of Blanking (Dead) Time: Current Distortion
The previous slide shows the error as a curve. Here are its numbers.

**Click 1:** the error keeps its size and changes its sign with the current. It is a square wave, and its Fourier series contains all odd harmonics with $1/h$.

**Click 2:** the values do not depend on the output voltage. At 300 V output the error is a few percent, at 30 V it is one half.

**Click 3:** the figure is a simulation of three legs with a star-connected load of 1 Ω and 5 mH at 5 Hz. The fundamental of the current falls from 29.6 to 14.7 A. The multiples of three cancel, since the star point is not connected, but 13 % of 5th and 6 % of 7th harmonic remain. They produce a torque pulsation at six times the output frequency. Near the zero crossing the current stays at zero for a while, because each phase needs more voltage than the error before it can conduct again.

**Click 4:** the controller knows $t_\Delta$ and measures the sign of the current. The weak point is the zero crossing, where noise and ripple make the sign uncertain.

The simulation uses averages over the switching period and no voltage drop of the devices. The drop of IGBT and diode adds a similar error.

## 8. Dead time, live
Watch one switching period and see which device carries the current.

- With the current **out** of the leg, $D_{A-}$ conducts in both dead times. The second one does no harm, because $v_{AN}$ should be zero then anyway. The first one costs voltage.
- With the current **into** the leg, $D_{A+}$ conducts, and the second dead time adds voltage.
- Move the slider: with 6 % dead time the average is 0.54 instead of 0.60 of $V_d$, or 0.66 for the other direction.

The percentage explains the limit for fast switching: 2 µs is 2 % of the period at 10 kHz, but 20 % at 100 kHz.

## 9. Multi-Level Inverters
**Click 1:** typical uses are medium-voltage motor drives, wind turbines, and converters of the transmission grid.

**Click 2:** the switches are connected in series, and each blocks only a part of the dc voltage. You can build a 6 kV converter from devices for 1.7 or 3.3 kV.

**Click 3:** more steps come closer to the sine wave, so less has to be filtered. High-power devices switch at only a few hundred Hz, and every step is valuable.

**Click 4:** the smaller step reduces $dv/dt$. This means less common-mode current, less stress on the motor insulation and less interference.

The figure shows a leg as a selector switch that connects the output to one tap of the dc bus. With $m$ levels the bus is divided into $m-1$ sections, and each step has the height $V_{dc}/(m-1)$. The reference and the carrier frequency are the same in all three cases. The real circuits in this lecture are different ways to build this selector from switches that block only one section.

## 10. Two-Level Inverter Waveform
A two-level leg knows only $+V_{dc}/2$ and $-V_{dc}/2$, measured from the middle of the source. The sine wave exists only in the average of the pulses. In this example the fundamental has the amplitude $0.46\,V_{dc}$, close to the maximum of $0.5\,V_{dc}$ for sinusoidal PWM.

At each instant the difference between the pulse and the sine wave is large, near zero crossing as much as $V_{dc}/2$. This difference is the ripple voltage that the inductance has to absorb. Each switching step has the full height $V_{dc}$, with the corresponding $dv/dt$.

## 11. Multi-Level Inverter Waveforms
Here each device switches only once per half cycle, and the waveform still follows the sine. The steps have a height of $V_{dc}/2$, $V_{dc}/4$ and $V_{dc}/6$.

The total harmonic distortion shows the gain. With the switching angles of the drawing it is 31 % for three levels, 17.6 % for five and 12.2 % for seven levels.

Count the levels including zero and the negative ones. A waveform with $m$ positive steps has $2m + 1$ levels.

## 12. How Many Levels?
Two reasons for more levels, in one picture: better waveform (blue) and lower voltage per device (purple).

**Click 1:** the step height is also the voltage that a switch has to block. In practice the device needs a margin for the overshoot and for cosmic radiation, so it is used at 50 to 65 % of its rating. For a 6 kV bus, 3 kV per device means a rating of 4.5 to 6.5 kV, and 1.5 kV means a rating of 3.3 kV.

**Clicks 2 and 3:** the numbers are for a staircase in which every device switches once per cycle, with the reference halfway between two levels at each step. All harmonics are counted, also the multiples of three that disappear in the line voltage. With a constant amplitude the error is proportional to the step.

**Click 4:** the cost grows with every level: more devices, gate drivers and capacitors, and more effort for balancing. With a smaller bus voltage the decision is different. At 800 V, three levels are chosen for the smaller filter and the faster 600 V devices, not for the blocking voltage.

## 13. H-Bridge Inverters
The H-bridge is the simplest circuit with three levels. $u_3$ is the switching function, with the values $+1$, $0$ and $-1$.

- $+V_{DC}$: $S_1$ and $S_2$ on.
- $-V_{DC}$: $S_3$ and $S_4$ on.
- $0$: both upper switches ($S_1$, $S_3$) or both lower switches ($S_4$, $S_2$) on.

The zero state exists twice. Use both in turn, so the losses are shared equally between the switches. $S_1$ and $S_4$ form one leg and must never be on together, the same is true for $S_3$ and $S_2$.

## 14. H-Bridge Inverters
With unipolar PWM the output switches between 0 and $+V_{DC}$ in the positive half cycle and between 0 and $-V_{DC}$ in the negative one. The dashed line is the reference, and the pulses are widest where it is highest.

Compared with bipolar PWM the voltage step is half as large. The effective switching frequency at the output is twice the frequency of each transistor, since both legs switch at different times. The first harmonics appear around twice the switching frequency and are easier to filter.

## 15. H-Bridges can be connected in series for higher voltages
The outputs of two H-bridges are in series, so $v_o = v_1 + v_2$. Each bridge needs its **own isolated** dc source. If you connected both to the same source, some switch states would short it through the other bridge.

Trace the connection: the right output of the upper bridge goes to the left output of the lower bridge. Each switch blocks only $V_{dc}$, although the output reaches $2V_{dc}$.

All bridges are identical modules, which simplifies production and spare parts. Batteries and photovoltaic panels provide separate sources naturally. In a motor drive you need a transformer with several secondaries.

## 16. What are the voltage levels?
**Click 1:** each bridge gives $+V_{dc}$, 0 or $-V_{dc}$, so the sum has five levels. Bridge 1 turns on at $\alpha_1$, bridge 2 at $\alpha_2$. The harmonic of order $h$ is

$$V_h = \frac{4V_{dc}}{\pi h}\left(\cos h\alpha_1 + \cos h\alpha_2\right)$$

With two angles you can satisfy two conditions. The 5th harmonic disappears when $\alpha_2 = \alpha_1 + 36°$, because $\cos(x + 180°) = -\cos x$. The drawing uses 22.5° and 58.5°, which leaves a fundamental of $1.84\,V_{dc}$.

If you also want to remove the 7th harmonic, only a few fixed pairs remain, for example 5.1° and 30.9° or 20.6° and 56.6°. The fundamental is then fixed as well and must be adjusted with $V_{dc}$.

## 17. What are the voltage levels? Choosing the Angles
This is the method behind the sentence "specific harmonics can be eliminated".

**Click 1:** the waveform is odd and symmetric to $\pi/2$, so only odd sine terms remain and one quarter of the period is enough. The two bridges are in series and their harmonics add.

**Click 2:** two cosines cancel when their angles differ by 180°. For the 5th harmonic $5(\alpha_2 - \alpha_1) = 180°$. The upper waveform of the figure uses $\alpha_1 = 22.5°$, as on the previous slide. The 15th harmonic also disappears, because $15 \cdot 36° = 3 \cdot 180°$.

**Click 3:** with $\alpha_2 = \alpha_1 + 36°$ the second condition becomes $2\cos(7\alpha_1 + 126°)\cos 126° = 0$, so $7\alpha_1 + 126° = 270°$. The lower waveform has neither a 5th nor a 7th harmonic. The next one is the 11th with 5 % of the fundamental.

**Click 4:** each angle can satisfy one condition. With $s$ bridges you can remove $s - 1$ harmonics and still control the fundamental. The grey bars are multiples of three. They are large, but they cancel in the line voltage, so you do not waste an angle on them.

## 18. Five-Series Cascaded H-Bridge Inverters
Each bridge contributes one positive and one negative step, and zero is common to all: $2 \cdot 5 + 1 = 11$ levels, from $-5V_{dc}$ to $+5V_{dc}$.

In general, $s$ bridges per phase give $2s + 1$ levels. A three-phase inverter with 11 levels needs 15 bridges, 60 switches and 15 isolated sources. The count of components grows only linearly with the number of levels. For the clamping diodes of the other topology it grows with the square.

## 19. 11-Level Cascaded H-Bridge Inverters
Each bridge adds one block, and the sum is the staircase. $v_1$ is on for almost the complete half cycle, $v_5$ only around the peak.

All devices switch once per cycle, so the switching loss is minimal. But the bridges do not deliver the same power, since bridge 1 conducts much longer than bridge 5. With batteries, the first one would be empty long before the last. The remedy is to rotate the pulse patterns: after each cycle, or each half cycle, another bridge takes the longest pulse.

## 20. 11-Level Cascaded with Five Separate Sources
The same construction with all details. The dashed curve is the reference $v^*_{a-n}$. The pulses P1 to P5 belong to the five bridges, and their edges are at $\theta_k$ and $\pi - \theta_k$.

A simple way to find the angles is to change to the next level when the reference is in the middle between two levels:

$$\theta_k = \arcsin\frac{k - 0.5}{5}: \quad 5.7°,\ 17.5°,\ 30.0°,\ 44.4°,\ 64.2°$$

This gives a phase voltage THD of 7.6 % without any PWM. With five angles you could also remove the 5th, 7th, 11th and 13th harmonics and still control the fundamental.

## 21. Cascaded H-bridges, live
Change the number of bridges and follow the harmonics.

- 1 bridge: 3 levels, THD 31 %. 3 bridges: 7 levels, 12.2 %. 5 bridges: 11 levels, 7.6 %.
- The spectrum moves to higher orders with more levels, where a small inductance is sufficient.
- Reduce the modulation: at some point the top bridge is no longer needed, the number of levels falls and the THD rises.

At low modulation the staircase is a poor method. Then the bridges need PWM in addition, for example with the shifted carriers shown later. The grey harmonics are multiples of three. They are equal in all three phases and disappear from the line voltage.

## 22. 11-Level Cascaded with Five Separate Sources
The family of the common multilevel inverters. The title of the slide is still the one of the previous slide.

All three circuits make the levels $+E$, 0 and $-E$, and every open switch holds only $E$. The question is where the middle level comes from. Press 0 to see it.

- **Diode-clamped:** the dc source is divided by two capacitors. $S_2$ and $S_3$ are closed, and one of the two clamping diodes connects the output to the midpoint $O$. The direction of the current decides which one.
- **Capacitor-clamped:** a flying capacitor charged to $E$ is added to the lower rail or subtracted from the upper rail. The two states charge and discharge it in turn, so its voltage can be kept constant.
- **Cascaded H-bridge:** both ends of the load are connected to the same rail. For more levels several bridges are connected in series.

The first two families use one common dc source for all phases. The same converter on the other side can feed power back, as in a wind turbine or an elevator. The problem is to keep the capacitor voltages equal. The cascaded inverter needs a separate, isolated source for every bridge.

## 23. Multi-level Inverter Topologies
Three circuits with three levels per leg, and the cascaded bridge with five.

- **(a) DNPC:** two diodes connect the inner nodes to the midpoint O. This is the industrial standard for medium voltage.
- **(b) ANPC:** active switches replace the diodes. The zero state then has several paths, and the losses can be spread over the devices.
- **(c) FC:** a flying capacitor charged to $V_{dc}/2$ is added to or subtracted from the bus voltage. There are two ways to make zero, one charges the capacitor, the other discharges it, so its voltage can be controlled.
- **(d) Cascaded:** two H-bridges with separate sources.

The green parts are the only difference between the first three.

## 24. Diode Clamped Multi-level Inverters
**Click 1:** two capacitors divide $V_{dc}$ into halves. Each leg has four switches in series, and two clamping diodes connect it to the midpoint. A leg can therefore produce $V_{dc}$, $V_{dc}/2$ and 0.

The leg has **three** levels. The name "five-level" counts the output voltage $v_o$ between the two legs: $+V_{dc}$, $+V_{dc}/2$, 0, $-V_{dc}/2$, $-V_{dc}$.

Each switch blocks only $V_{dc}/2$, because the clamping diodes prevent any node from moving further away from the midpoint. Two adjacent switches are always on: $S_1S_2$, $S_2S_3$ or $S_3S_4$. The pairs $S_1$, $S_3$ and $S_2$, $S_4$ are complementary.

## 25. Five-level diode clamped inverter
$S_1$ and $S_2$ are on, and the output is connected to the positive bus: $v_1 = V_{dc}$, measured from the negative rail.

$S_3$ and $S_4$ are off and share $V_{dc}$, half each. The lower clamping diode holds the node between them at the midpoint, so they share the voltage equally. Both clamping diodes carry no load current, which is why they are drawn as open circuits.

This state works for both current directions. If the current flows into the leg, it returns through the diodes parallel to $S_1$ and $S_2$.

## 26. Five voltage-level diode clamped inverter
Now $S_3$ and $S_4$ are on and connect the output to the negative rail: $v_1 = 0$. The upper switches $S_1$ and $S_2$ are off and block $V_{dc}/2$ each.

This is the mirror image of the previous state. Between the two there must always be the middle state. A direct change from $V_{dc}$ to 0 would switch four devices at the same time and give a step of the full $V_{dc}$, and the advantage of three levels would be lost.

## 27. Five voltage-level diode clamped inverter
$S_2$ and $S_3$ are on, and the output is connected to the midpoint: $v_1 = V_{dc}/2$. The path depends on the direction of the current.

- Current **out** of the leg: midpoint, upper clamping diode, $S_2$, output.
- Current **into** the leg: output, $S_3$, lower clamping diode, midpoint.

One path is made of a diode and a transistor in both cases. In this state the load current flows through the midpoint and charges one capacitor and discharges the other. The controller must balance their voltages over time. This is the special problem of the NPC inverter.

## 28. Three-level leg, live
Follow the current through the leg. The voltages are measured from the midpoint O here, so the levels are $+V_{dc}/2$, 0 and $-V_{dc}/2$.

- In PWM mode the leg switches only between two adjacent levels: 0 and $+V_{dc}/2$ in the positive half cycle.
- Select state 0 and wait until the current changes its direction. The gate signals stay the same, but the other clamping diode conducts.
- Select $+V_{dc}/2$ and wait for a current into the leg: the diodes of $S_1$ and $S_2$ conduct and return energy to the source. A larger load angle $\varphi$ makes this time longer.

The inner switches $S_2$ and $S_3$ conduct for a longer time than the outer ones. This unequal loss limits the power of the diode-clamped leg.

## 29. The Problem of the NPC: Neutral Point Balance
The two capacitors define the middle level. Nothing in the circuit keeps them equal.

**Click 1:** $i_O$ flows out of the midpoint into the legs. The sum $v_{C1} + v_{C2} = V_{dc}$ is fixed by the source, so one capacitor charges when the other discharges, and $dv_{C1}/dt = i_O/(2C)$.

**Click 2:** a leg with the reference $m_x$ is connected to the midpoint for the fraction $1 - |m_x|$ of the time. So $i_O = \sum (1-|m_x|)\,i_x$. For three balanced phases the average is zero and a current with three times the output frequency remains. Its amplitude is almost 50 A here, and each capacitor voltage pulsates by ±13 V.

**Click 3:** small differences between devices, gate delays or sensors act like an offset. With $m_0 = 0.01$ the average is $-\frac{6}{\pi} m_0 \hat I\cos\varphi = -1.7$ A. After 120 ms the capacitors differ by about 100 V. One half of the devices then blocks too much voltage, and the output contains even harmonics.

**Click 4:** the same effect is the cure. An offset that is equal in all phases does not change the line voltages, but it shifts the balance. At 120 ms the control is switched on with $m_0$ proportional to the difference. The voltages meet again within about one cycle. In space vector PWM the same is done with the two redundant states of the small vectors.

The effect depends on $\cos\varphi$. With a purely reactive load this method has no influence on the average, and other methods are needed.

Values: $V_{dc} = 800$ V, $C = 2$ mF per half, 100 A peak, $M = 0.9$, $\cos\varphi = 0.9$. The simulation uses averages over the switching period.

## 30. Even Higher Voltage Levels
**Click 1:** three capacitors divide the bus into thirds, and each leg has six switches. A leg produces four levels: 0, $V_{dc}/3$, $2V_{dc}/3$ and $V_{dc}$. The voltage between both legs has $2 \cdot 4 - 1 = 7$ levels.

Three adjacent switches of a leg are always on. Each capacitor node needs one clamping path up and one down, so there are four clamping diodes per leg.

The capacitors are not independent sources, they are charged from the single $V_{dc}$. The two inner nodes carry load current, and keeping their voltages at one and two thirds is difficult with more than three levels.

## 31. Even Higher Voltage Levels
A three-phase inverter with six levels. The bus has five sections, and here a photovoltaic string feeds each one. That solves the balancing problem, and each string can also have its own operating point.

Per leg you count 10 switches and 8 clamping paths. All switches block $V_{dc}$, but the diodes do not. In the upper half $D_1$ blocks $V_{dc}$, $D_2$ blocks $2V_{dc}$, up to $4V_{dc}$ for $D_4$. If you use diodes of equal rating you need $2(1+2+3+4) = 20$ per leg. This number is $(m-1)(m-2)$ and grows with the square of the levels $m$. For this reason diode-clamped inverters with more than three levels are rare.

## 32. Even Higher Voltage Levels
The pattern: a block of five ones moves one place to the right with each step down.

**Click 1:** the leg of phase $a$ is drawn lying on its side, so that every switch stands above its column of the table. On the left is the upper rail $V_5$, on the right the lower rail $V_0$. The output $a$ is in the middle. The leg follows a sine wave in steps, and the green row is the present state.

- Five neighbouring switches are always closed. They always include one of the two switches beside the output.
- At the ends of this closed group are the two clamping diodes of the same tap, for example $V_3$. If the current flows out of the leg, the left diode conducts. If it flows into the leg, the right one conducts.
- For $V_5$ and $V_0$ no clamping diode is needed. The group reaches the rail.

From one level to the next only one switch opens and one closes. The switches form complementary pairs: $S_{a5}$ with $S_{a'5}$, $S_{a4}$ with $S_{a'4}$ and so on.

## 33. Even Higher Voltage Levels
Each leg has the six levels $V_0$ to $V_5$. The line voltage is the difference $V_{ab} = V_{a0} - V_{b0}$. It can take every value from $-5V_{dc}$ to $+5V_{dc}$ in steps of $V_{dc}$, which are $2 \cdot 6 - 1 = 11$ levels.

The general rule: $m$ levels per phase give $2m - 1$ levels in the line voltage. Harmonics that are multiples of three cancel at the same time. The line voltage is always better than the phase voltage, and it is what the motor sees.

## 34. Which Topology? Count the Parts
The table collects the counts from the previous slides, for parts with the same voltage rating $V_{dc}/(m-1)$.

**Click 1:** the number of switches is the same for all three, because the open switches together must always block the full output range. A cascaded inverter has four switches per bridge and $(m-1)/2$ bridges.

**Click 2:** a clamping diode at tap $k$ must block up to $m-2$ sections, so several diodes are connected in series. The sum grows with the square of $m$.

**Click 3:** the innermost flying capacitor holds one section, the next one two sections, and so on. In capacitors of equal rating this is $1 + 2 + \dots + (m-2)$, half the number of the diodes. They must be precharged before the start, and each carries the load current.

**Click 4:** the cascaded inverter needs no clamping parts, but isolated sources: with 5 levels two per phase, six for three phases. The transformer that provides them is the largest part of such a drive.

**Click 5:** the NPC and the flying capacitor also need the bus capacitors, $m-1$ in series, shared by all phases. They are not in the table. For three levels the differences are small and the NPC wins with its single source. Drives with many levels, up to 13.8 kV, use cascaded bridges.

## 35. Alternate PWM Techniques
Sinusoidal PWM for several levels: use one reference and several triangles stacked on top of each other. $N$ levels need $N-1$ carriers, so the four carriers here give five levels.

The output level is the number of carriers below the reference. At each instant the reference is inside only one band, and only the switches of this band operate with the carrier frequency. The others hold their state.

All triangles are in phase here (phase disposition). Alternatively you can shift the carriers in time, by a quarter of a period for four carriers. This suits cascaded bridges and flying capacitors, because all cells then share the work equally.

## 36. N-Level Cascaded H-Bridge Inverters
Five sine periods of 20 ms with a carrier of 3 kHz, so there are 60 carrier periods in one cycle.

Count the steps: 0, 25, 50, 75 and 100 V, and the same negative. These are **nine** levels. This fits the line voltage of an inverter with **five** levels per phase, since $2\cdot5 - 1 = 9$. The phase voltage itself has the levels 0, ±25 and ±50 V.

The pulses have a height of only 25 V, one quarter of the amplitude. The harmonics are around 3 kHz and small, so a small filter is enough.

## 37. Smaller Steps, Smaller Ripple
**Click 1:** the derivation is the one of the buck converter. During $D/f_c$ the voltage across the inductor is $V_{step}(1-D)$, the difference between the upper level and the average.

**Click 2:** $D(1-D)$ has its maximum of 1/4 at $D = 0.5$, that is when the reference is in the middle between two levels.

**Click 3:** the figure shows the ripple alone, without the 50 Hz current, simulated with a triangular carrier and a reference of 85 % amplitude. With two levels the ripple is largest at the zero crossing of the voltage. With three levels it vanishes there, because the reference meets the level 0 exactly. With five levels there is one more such point in every quarter period.

**Click 4:** the largest ripple is proportional to $1/(m-1)$. This saves copper, core and loss in the filter of a solar or motor inverter. The switches gain as well: each transition has only the voltage $V_{step}$, so the switching energy per transition is also smaller.

Assumptions: one leg with a load connected to the midpoint of the bus, a voltage behind $L$ that does not change within a carrier period, and stacked carriers with the same frequency $f_c$.

## 38. Multi-Level SVPWM
In the space vector diagram each switching state of the three phases is one point. A leg with $n$ levels gives $n^3$ states.

- 2 levels: 8 states, 7 different vectors, 6 triangles.
- 3 levels: 27 states, 19 vectors, 24 triangles.
- 5 levels: 125 states, 61 vectors, 96 triangles.

The number of vectors is $3n(n-1) + 1$, the number of triangles $6(n-1)^2$. SVPWM works as before: find the triangle that contains the reference $V_s$ and use its three corners. The smaller the triangle, the closer the corners are to the reference and the smaller the current ripple.

## 39. Multi-level SVPWM
The outer hexagon with 12 points on its border, the inner one with 6, and the origin make 19 vectors. The unit of the axes is the length of one side of a triangle.

- 6 large vectors at the corners, amplitude 2.
- 6 medium vectors in the middle of the outer sides, amplitude $\sqrt3$.
- 6 small vectors, amplitude 1, each with two switching states.
- Zero, with three states.

The two states of a small vector give the same line voltages, but their midpoint currents have opposite signs. The modulator uses this choice to balance the two capacitors.

## 40. Multi-level SVPWM
With five levels each side of the hexagon has four sections and the diagram contains 96 small triangles. The length of the hexagon is now 4 units, for the same dc bus voltage each unit is half as long as with three levels.

A search through all triangles would take too long. In practice you transform the reference to axes at 60°. The integer parts of its coordinates give the triangle at once, and the fractions give the duty cycles.

The redundant states grow as well: the origin has 5 states and the innermost ring 4 for each vector. They are used to balance the capacitors and to save switching operations.

## 41. Multi-level SVPWM
Each point carries its switching state $(a, b, c)$, the level of the three phases from 0 to 5. The colours mark the rings of the hexagon. There are 91 points for $6^3 = 216$ states.

Only the state with at least one zero is printed. You can add the same number to all three phases without changing the line voltages: $(1,0,0)$, $(2,1,1)$, up to $(5,4,4)$ are the same vector. A point in ring $r$ has $6 - r$ states, so the corners have one and the origin has six.

Try it: the position of $(3,1,0)$ is 3 steps along $a$ and 1 step along $b$. Neighbouring points differ by one step in one phase, so one leg switches at a time.

## 42. Further Reading
Start with the survey of topologies, controls and applications: it covers the three families of this lecture in one paper and compares them. The others are introductions with more basic explanations.

While you read, check the table of the slide "Which Topology? Count the Parts" against their numbers, and look for what a table cannot show: how the capacitor voltages are balanced, and how the losses are shared between the devices.
