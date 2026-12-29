## 2. What we did last semester?
EE463 covered two families of converters. **Line-commutated rectifiers** turn the 50 Hz grid into dc with diodes or thyristors, and the grid voltage itself turns the devices off. **DC/DC converters** use transistors that switch at tens of kilohertz and higher, and the duty ratio sets the output voltage.

EE464 builds on both. The isolated supplies of the next lecture are the buck, boost and buck-boost converters with a transformer inside, and their input is usually a rectifier. Make sure that you can draw the circuits, the inductor voltage and the inductor current of these three converters without help.

## 3. Fundamental Definitions
- **RMS:** $V_{rms}=\sqrt{\frac{1}{T}\int_0^T v^2\,dt}$, the dc value that heats a resistor equally.
- **Distortion factor:** $DF = I_{s1}/I_s$, the share of the fundamental in the rms current.
- **Displacement power factor:** $DPF=\cos\varphi_1$, with $\varphi_1$ the angle between the voltage and the *fundamental* of the current.
- **True power factor:** $PF=P/S=DF\cdot DPF$ for a sinusoidal voltage.
- **THD:** $THD=\sqrt{I_s^2-I_{s1}^2}/I_{s1}$, so $DF=1/\sqrt{1+THD^2}$.

The usual mistake is to write $PF=\cos\varphi$. A diode rectifier has $DPF$ close to 1 and still a poor power factor, because its current is distorted.

**The figure** applies all five to one current: a square wave of a rectifier with a large inductor, 30° late. The dashed curve is its fundamental $i_{s1}$, with the rms value $0.90\,I_s$. The angle $\varphi_1$ is measured between the zero crossings of $v_s$ and of $i_{s1}$. The bars are the rms values of the harmonics, $0.90/n$ for odd $n$.

**Click 6:** $DF=0.90$ and $DPF=\cos30°=0.866$ give $PF=0.78$. The other harmonics together are $\sqrt{1-0.90^2}=0.44$ of $I_s$, so $THD=0.44/0.90=48\%$. A capacitor could correct the angle, but not the 0.90.

## 4. Line Frequency Diode Rectifiers
This block stands for every diode rectifier with a capacitor filter, single-phase or three-phase. The capacitor keeps $v_d$ close to the peak of the ac voltage. The diodes conduct only during the short time in which the ac voltage is higher than $v_d$.

The result is a smooth dc voltage, but a line current $i_s$ made of short, tall pulses. It cannot control the output voltage, and power flows only from the ac side to the dc side. Both limits return later in this course: PFC circuits repair the current, and active rectifiers allow both power directions.

## 5. 3-Phase Half Wave Rectifier
All cathodes are connected, so the diode with the highest phase voltage conducts. As soon as another phase becomes higher, its diode turns on and puts a negative voltage across the first one, which turns off. The output is the upper envelope of the phase voltages:

$$v_o=\max(v_1,v_2,\dots,v_m)$$

With $m$ phases each diode conducts for $360°/m$, and the output has $m$ pulses per period. More phases give a higher average and a smaller ripple.

## 6. 3-Phase Half Wave Rectifier
For three phases each diode conducts for 120°. The changeover points $t_1$, $t_2$, $t_3$ are where two phase voltages cross, 30° after the zero crossing of the phase that takes over. These are the **natural commutation points**; the firing angle of a thyristor rectifier is counted from them.

The output pulsates three times per period, between $\hat V$ at the peak and $\hat V\cos 60°=\hat V/2$ at the crossing points. The load current returns through the neutral wire, so every phase current is a one-directional pulse with a dc component. That saturates transformers, which is one reason why the bridge is preferred.

## 7. 3-Phase Half Wave Rectifier
Average one pulse of 120°, with the time origin at the peak of the phase voltage:

$$V_{dc}=\frac{3}{2\pi}\int_{-\pi/3}^{\pi/3}\sqrt2\,V_{rms}\cos\theta\,d\theta=\frac{3\sqrt6}{2\pi}V_{rms}=1.17\,V_{rms}$$

Here $V_{rms}$ is the *phase* voltage. A 230 V phase voltage gives 269 V. In the general case with $m$ phases, replace $\pi/3$ by $\pi/m$: $V_{dc}=\hat V\,\frac{m}{\pi}\sin\frac{\pi}{m}$.

**The figure:** the thick line is $v_o$, the largest of the three phase voltages. One pulse is a piece of a cosine around its peak, from $-\pi/3$ to $\pi/3$. The dashed rectangle has the same area, and its height is the average, $0.83\,\hat V$. **Click 1** writes this as an integral, **click 2** gives the result with $\int\cos\theta\,d\theta=2\sin\frac{\pi}{3}=\sqrt3$.

## 8. 3-Phase Full Wave (Bridge) Rectifier
The bridge is two half-wave rectifiers in series. The upper group ($D_1$, $D_3$, $D_5$) connects the highest phase to the positive rail. The lower group ($D_4$, $D_6$, $D_2$) connects the lowest phase to the negative rail. The load therefore sees the largest line-to-line voltage.

The diodes are numbered in the order in which they start to conduct, one every 60°. Two diodes always conduct, one from each group and never both of the same leg. $L_s$ is the source inductance; it makes the changeover between two diodes take a finite time.

## 9. 3-Phase Full Wave (Bridge) Rectifier
The upper envelope is $v_{Pn}$, the positive rail measured from the neutral. The lower envelope is $v_{Nn}$, the negative rail. The dc voltage is the vertical distance between them, $v_d=v_{Pn}-v_{Nn}$.

For the current of phase a: with a smooth dc current $I_d$, $i_a=+I_d$ for the 120° in which $v_{an}$ is the highest phase, $-I_d$ for the 120° in which it is the lowest, and zero for the two gaps of 60° between them.

## 10. 3-Phase Full Wave (Bridge) Rectifier
The lower plot shows the distance between the two envelopes. Two groups with three pulses each, shifted by 60°, give **six pulses** per period. Each pulse is a piece of a line-to-line voltage around its peak $\sqrt2V_{LL}$.

The ripple is small: $v_d$ moves between $\sqrt2V_{LL}$ and $\sqrt2V_{LL}\cos30°=0.866\sqrt2V_{LL}$. Area A, from $-\pi/6$ to $\pi/6$, is one full pulse, so it is enough for the average. The lowest ripple frequency is $6\times50=300$ Hz.

## 11. 3-Phase Diode Bridge, live
Move the angle slider or step through the six intervals. Check three things. The conducting upper diode belongs to the highest phase, the lower one to the lowest phase, and only one diode changes at each 60° step.

With $L_s=0$ and a smooth load current the line current has a THD of 31% and contains only the harmonics $6k\pm1$. Then increase $L_s$. The commutation now takes an overlap angle, the average voltage drops by $\frac{3}{\pi}\omega L_sI_d$, and the harmonics become smaller because the edges of the current are no longer vertical.

## 12. 3-Phase Full Wave (Bridge) Rectifier
Average one pulse of 60° around the peak of the line-to-line voltage:

$$V_{dc}=\frac{3}{\pi}\int_{-\pi/6}^{\pi/6}\sqrt2V_{LL}\cos\theta\,d\theta=\frac{3\sqrt2}{\pi}V_{LL}=1.35\,V_{LL}$$

With $V_{LL}=\sqrt3V_{ph}$ this is $\frac{3\sqrt6}{\pi}V_{ph}=2.34V_{ph}$, twice the half-wave value. A 400 V grid gives 540 V. With a large capacitor and light load the output rises towards the peak, $\sqrt2\cdot400=566$ V, so choose the ratings for that value.

**The figure** also answers the question about the current waveforms. With a smooth load current phase a carries $+I_d$ for 120° around its positive peak, $-I_d$ for 120° around its negative peak, and nothing between.

**Click 3:** the current flows during 240° of 360°, so its rms value is $\sqrt{240/360}\,I_d=0.82\,I_d$. The commutation time is neglected here. In reality the source inductance makes the edges of $i_a$ sloped and lowers $V_{dc}$ a little.

## 13. Half-bridge Tyristor Rectifier
This is the three-phase **half-wave** rectifier with thyristors in place of the diodes. A thyristor needs two things to turn on: a positive voltage from anode to cathode, and a gate pulse. Delaying the pulse beyond the natural commutation point delays the changeover.

Until the pulse arrives, the previous phase continues to conduct, although its voltage is no longer the highest. The gate cannot turn a thyristor off. It turns off because the next thyristor puts a reverse voltage across it.

## 14. Half-bridge Tyristor Rectifier
The conduction interval keeps its length of 120° but starts $\alpha$ later, so the limits of the integral shift:

$$V_{dc}(\alpha)=\frac{3}{2\pi}\int_{-\pi/3+\alpha}^{\pi/3+\alpha}\sqrt2V_{ph}\cos\theta\,d\theta=\frac{3\sqrt6}{2\pi}V_{ph}\cos\alpha$$

This holds for continuous load current, for example with a large inductor. With a purely resistive load $v_o$ cannot become negative. The current is then interrupted for $\alpha>30°$ and the formula no longer applies.

**The figure** is drawn for $\alpha=45°$. The angle is counted from the crossing of two phase voltages, not from a zero crossing. Until the pulse comes, $v_o$ follows the old phase and even becomes negative at the end. The orange area minus the small negative part, divided by $2\pi/3$, is the average.

**Click 3:** $269\cdot\cos45°=190$ V. In the lower plot the average passes zero at 90° and becomes negative beyond, which needs a source on the dc side.

## 15. Full-bridge Tyristor Rectifier
The circuit and the numbering are those of the diode bridge. The gate pulses follow in the order $T_1, T_2,\dots,T_6$ with 60° between them, so $T_1$ comes 60° after $T_6$ and 60° before $T_2$.

Two thyristors must conduct at the same time. At start-up neither of them conducts, so each thyristor receives either a pulse longer than 60° or a second pulse 60° after the first. The current source $I_d$ represents a load with a large inductor. The current $I_d$ cannot reverse, because thyristors conduct in one direction only.

## 16. Output Voltage vs. Firing Angle
At $\alpha=0$ the thyristors fire at the natural commutation points and the bridge behaves like the diode bridge. The thick line is $v_d$, the thin ones are the line-to-line voltages, and area A is one 60° pulse.

$$V_d=1.35V_{LL}\cos\alpha$$

For a 400 V grid $V_{d}=540$ V, the highest value that this circuit can give.

## 17. Output Voltage vs. Firing Angle
At $\alpha=30°$ every pulse starts 30° later. The voltage follows the old line-to-line voltage downwards and then jumps up to the next one. The pulse is now a piece of the sine from its peak down to half of the peak.

The average is $540\cos30°=468$ V. The displacement factor of the line current falls by the same $\cos\alpha$, because the current blocks shift with the firing pulses.

## 18. Output Voltage vs. Firing Angle
At $\alpha=60°$ the voltage just reaches zero at the end of each pulse. The average is $540\cos60°=270$ V.

This is a border. Up to 60° the voltage is always positive, and a resistive load gives the same waveform as an inductive one. Beyond 60° the voltage would become negative, which is possible only if an inductive load keeps the current flowing. With a resistor the current stops at zero instead.

## 19. Output Voltage vs. Firing Angle
At $\alpha=90°$ the positive and the negative area of each pulse are equal, so $V_d=0$. The current $I_d$ still flows, but no average power reaches the load.

The energy only moves back and forth between grid and inductor. The grid supplies pure reactive power: the fundamental of the line current lags the voltage by 90°. This is the border between rectifier and inverter operation.

## 20. Output Voltage vs. Firing Angle
At $\alpha=120°$ the average is $540\cos120°=-270$ V. The current keeps its direction, so the power $V_dI_d$ is negative: it flows from the dc side to the grid. This is **inverter operation**.

It needs a source on the dc side that pushes the current, for example a dc machine that brakes with reversed field, or a dc transmission line. A passive load cannot stay in this state.

## 21. Output Voltage vs. Firing Angle
At $\alpha=150°$ the average is $540\cos150°=-468$ V. The waveform is the mirror image of the one at 30°.

Compare the pairs 30° and 150°, 60° and 120°: equal magnitudes and opposite signs. The displacement factor is $\cos\alpha$ in both cases, and the converter takes lagging reactive power from the grid as a rectifier *and* as an inverter.

## 22. Output Voltage vs. Firing Angle
At $\alpha=180°$ the formula gives $-540$ V, the largest negative value. This point exists only on paper.

After a thyristor stops conducting it needs some negative voltage for a time $t_q$ before it can block again. At 180° that time is zero. The old thyristor would start to conduct again, and the dc side would be short-circuited through the bridge. This is a **commutation failure**. Real inverters keep a margin, so $\alpha$ stays below about 150° to 160°.

## 23. Firing Angle, live
The upper plot shows both rails against the neutral, the lower one their difference $v_d$ with its average (dashed). Drag $\alpha$ slowly from 0° to 180° and follow the red point on the cosine curve.

Watch the bridge on the right. The order of the thyristors never changes, only the moment of the changeover does. The current always leaves through the upper rail, also when the shaded area turns red and $V_d$ is negative. At 90° the blue and red areas cancel.

## 24. DC/DC Converters
The three basic converters use the same four parts: one transistor, one diode, one inductor and one capacitor. Only the position of the inductor differs.

- **Buck:** inductor at the output, $V_o<V_d$.
- **Boost:** inductor at the input, $V_o>V_d$.
- **Buck-boost:** inductor between switch and diode, any magnitude, inverted polarity.

One rule solves all of them: in steady state the average voltage of an inductor and the average current of a capacitor are zero.

**The figure** compares the voltage ratios in continuous conduction. The three points at $D=0.5$ are $\frac12$, 2 and 1. The buck line never leaves the region below 1, the boost curve never enters it, and the buck-boost curve crosses it at $D=0.5$. At the same $D$ the boost curve lies exactly 1 above the buck-boost curve, because $\frac{1}{1-D}-\frac{D}{1-D}=1$. The steep part on the right cannot be used in practice: losses pull the real curves down.

## 25. Step-Down (Buck) Converter
**Click 1** gives the schematic. The switch and the diode chop the input into a rectangular voltage $v_{oi}$: it is $V_d$ while the switch is on and 0 while the diode conducts. The $LC$ filter passes the average and removes the switching frequency.

The diode is not optional. When the switch opens, the inductor current must continue, and the diode gives it a path. Without it the voltage across the switch would rise until the switch fails.

## 26. Step-Down (Buck) Converter
While the switch is on, $v_L=V_d-V_o$ is positive and the current rises. While it is off, $v_L=-V_o$ and the current falls. In steady state the current returns to its start value after one period, so area A equals area B:

$$(V_d-V_o)\,t_{on}=V_o\,t_{off}$$

In continuous conduction mode the inductor current never reaches zero. Its average is the load current, because the capacitor carries no average current. CCM ends when $I_o=\Delta i_L/2$.

## 27. Buck Converter, live
With $V_d=24$ V and $D=0.5$ the output is 12 V. Change $D$ and see that areas A and B stay equal. Now increase $R$. The output voltage does not change at first; only the current moves down.

At the boundary (0.6 A for these values) the inductor current touches zero. Beyond it the converter is in DCM: a third interval without current appears and $V_o$ rises above $DV_d$. The current no longer depends on $D$ alone, but on $R$, $L$ and $f_s$ too.

## 28. Step-Down (Buck) Converter
**Click 1:** the equal areas give $(V_d-V_o)D=V_o(1-D)$, so $V_o=DV_d$. The output is the average of the switch-node voltage.

**Click 2:** without losses the input power equals the output power, $V_dI_d=V_oI_o$, so $I_o=I_d/D$. The converter is a dc transformer with the ratio $D$: the voltage goes down, the current goes up. $I_d$ is the *average* input current. The instantaneous one is chopped, which is why a buck converter needs an input capacitor.

**The figure** shows where $I_o=I_d/D$ comes from without using the power. The source current is the part of the inductor current that flows while the switch is on. Its height is $I_o$ and its width $DT_s$, so its average is $DI_o$.

**Click 3:** the input capacitor has to supply the difference between pulse and average. For $D=0.5$ and a small ripple its rms current is $I_o\sqrt{D(1-D)}=2.5$ A.

## 29. Voltage Ripple
The capacitor takes the ripple of the inductor current. The charge above the average is a triangle with the height $\Delta i_L/2$ and the base $T_s/2$:

$$\Delta V_o=\frac{\Delta Q}{C}=\frac{\Delta i_LT_s}{8C},\qquad \Delta i_L=\frac{V_o(1-D)T_s}{L}$$

That is **click 1**, and together they give **click 2**. **Click 3** uses the corner frequency $f_c=\frac{1}{2\pi\sqrt{LC}}$. If $f_c$ is 100 times lower than $f_s$ and $D=0.5$, the ripple is 0.025%. The load does not appear in CCM. In practice the series resistance of the capacitor often adds more ripple than this formula.

**The figure:** while $i_C$ is positive the voltage rises, so $v_o$ has its minimum and maximum at the zero crossings of $i_C$, not at its peaks. The base of the triangle is always $T_s/2$, whatever the duty ratio is, because both slopes are cut in the middle.

## 30. Step-Up (Boost) Converter
The inductor is in series with the source. While the switch is on, the inductor charges from $V_d$, the diode blocks and the capacitor alone feeds the load. While the switch is off, source and inductor in series push current through the diode into the output.

The output can only be higher than the input. If the switch never closes, the diode still connects the output to the source, so $V_o=V_d$. For the same reason a boost converter cannot limit a short circuit at its output.

## 31. Step-Up (Boost) Converter
Switch on: $v_L=V_d$, the current rises. Switch off: $v_L=V_d-V_o$, which is negative because $V_o>V_d$, and the current falls. Again areas A and B are equal.

Look at the two small circuits below the waveforms. The inductor current is the *input* current. It is continuous, which is good for the source. The output receives current only during $t_{off}$, so the capacitor of a boost converter works harder than that of a buck converter.

## 32. Boost Converter, live
With 24 V and $D=0.5$ the output is 48 V. Compare the inductor current with the dashed $I_o$: the average inductor current is $I_o/(1-D)$, twice the load current here.

Raise $D$ towards 0.9. The ideal output rises without limit, but the current rises as well. In a real circuit the losses in the inductor resistance limit the useful ratio to about 4 or 5. Then increase $R$ until the converter enters DCM and see how the voltage climbs at light load.

## 33. Step-Up (Boost) Converter
**Click 1** is the volt-second balance of the inductor: the two areas A in the first curve are equal. **Click 2** solves it: $V_dT_s=V_ot_{off}$, so $V_o=V_d/(1-D)$. **Click 3** follows from equal powers: $I_o=(1-D)I_d$.

**The figure** is drawn for 24 V to 60 V, so $D=0.6$. The voltage $V_d-V_o=-36$ V is 1.5 times as large as $V_d$, because the off time is 1.5 times shorter.

The two currents show click 3. The source sees $i_L$, which never stops. The output gets only the pieces of $i_L$ during $t_{off}$. With a load of 1 A the average of $i_D$ is 1 A and the average of $i_L$ is 2.5 A. The switch must block $V_o$, not $V_d$, and it carries the full input current.

## 34. Buck-Boost Converter
The inductor never connects source and load at the same time. It first takes energy from the source and then passes it to the output. This is the **indirect** energy transfer that the flyback converter uses.

Follow the inductor current: it always flows downwards. When the switch opens, the current returns from the bottom through load and capacitor and up through the diode. Therefore the lower output terminal is positive, and the output polarity is inverted.

## 35. Buck-Boost Converter
Switch on: the source lies directly across the inductor, $v_L=V_s$, and $I_L$ rises linearly. The diode has the reverse voltage $V_s+V_o$ and blocks, so it is left out of the drawing.

The load is separated from the source. The capacitor feeds it: $I_C$ leaves the lower, positive plate and flows up through the load, which slowly discharges the capacitor. The red lines show two separate current loops that do not affect each other.

## 36. Buck-Boost Converter
Switch off: the source is disconnected. The inductor current keeps its direction, downwards, and now closes through the capacitor and the load and back through the diode (drawn as a wire). The inductor voltage reverses to $v_L=-V_o$, so the current falls.

During this time the inductor feeds the load and recharges the capacitor. $I_C$ has turned round compared with the previous slide. Over one period the two charges are equal.

## 37. Buck-Boost Converter, live
With 24 V and $D=0.5$ the magnitude of the output is 24 V. Below $D=0.5$ it is smaller than the input, above it is larger.

Look at the switch voltage: in the off state the switch blocks $V_d+V_o$, more than in the buck or the boost converter. The source gives current only in the on interval, and the load side receives current only in the off interval. Both sides are pulsed, so both need good capacitors.

## 38. Buck-Boost Converter
Volt-second balance: $V_dD=V_o(1-D)$, so $V_o=\frac{D}{1-D}V_d$. The ratio equals that of a buck converter ($D$) followed by a boost converter ($\frac{1}{1-D}$).

**The figure** shows one period of $v_L$ for three duty cycles. The blue area always has the height $V_d$. The red area must have the same size, so $V_o$ adjusts itself. With $D=0.25$ the red area is wide and low: $V_d/3$. With $D=0.75$ it is narrow and high: $3V_d$. Below $D=0.5$ the converter steps down, above it steps up.

$V_o$ is a positive number here, because the circuit already shows + at the lower terminal. Measured against the common input terminal, the output is negative. This formula with an additional turns ratio is the flyback converter of the next lecture.

## 39. DC/DC Converters: Comparison
All three converters get the same job: the same input of 24 V, the same output voltage and the same load. The page shows what the parts must withstand. Conduction is continuous and the parts are ideal ($L=100$ µH, 100 kHz).

**Start, 24 V to 12 V at 2 A.** The buck switch blocks $V_d=24$ V. The buck-boost switch blocks $V_d+V_o=36$ V. The buck inductor feeds the load all the time and carries 2 A on average. The buck-boost inductor feeds the load only during $1-D$, so it carries $I_o/(1-D)=3$ A. The boost converter cannot do this job, its output is never below 24 V.

**The current is coloured** by the part that carries it: red in the switch, green in the diode. The diode blocks the same voltage as the switch.

**The purple bar** is blocking voltage times peak current. It tells how large the switch and the diode must be: 55 VA for the buck, 122 VA for the buck-boost, both for 24 W.

**Move $V_o$ to 48 V.** Now the buck converter is out and the boost converter works. It needs 221 VA, the buck-boost 490 VA. At exactly 24 V buck and boost only pass the voltage through.

So use the buck-boost only if the output must be both below and above the input, or inverted. The same comparison returns with a transformer: the forward converter belongs to the buck, the flyback to the buck-boost.

## 40. EE464
These topologies come next.

- **Ćuk and SEPIC** use two inductors, and all power passes through the coupling capacitor $C_1$ (purple). Both can step up and down. The Ćuk output is inverted like that of the buck-boost, the SEPIC output is not. In the Ćuk converter an inductor stands at the input and at the output, so both currents are smooth.
- **Flyback** is a buck-boost converter with two windings on the inductor. It adds galvanic isolation. The dots are at opposite ends, so the diode blocks while the switch is on.
- **Resonant** converters add $L_r$ and $C_r$. The current becomes a piece of a sine, and the transistors switch at zero voltage or zero current. They lose less energy at high frequency.

