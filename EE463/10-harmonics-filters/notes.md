## 2. Harmonics
The rectifiers of the first lectures take a current from the grid that is not a sine wave. The table repeats their total harmonic distortion.

- Single phase with large L: a square wave, $\text{THD} = \sqrt{\pi^2/8 - 1} = 48\%$.
- Three phase with large L: a 120° block, $\sqrt{\pi^2/9 - 1} = 31\%$.
- Single phase with a capacitor: short pulses, often above 100 %.

Harmonic currents transfer no power as long as the voltage is a sine wave, but they add to the rms value, and so to the heat in cables and transformers. They also cause voltage drops across the grid impedance, so everyone connected to the same line gets a distorted voltage.

**The figure** shows one period of each current and its spectrum in percent of the fundamental. The square wave has all odd harmonics with $1/h$: 33, 20, 14 %. In the three-phase block the third, ninth and so on are missing. The pulses of the capacitor filter have a third harmonic that is almost as large as the fundamental. The last case is calculated for 470 µF, 100 Ω and a small grid inductance; without this inductance the pulses are even shorter and the THD higher.

## 3. Delta or Wye Connections
Shift a harmonic of order 3 by 120° of the fundamental and it moves by $3 \cdot 120° = 360°$. So the third harmonics of the three phases are identical in time. The same is true for the orders 9, 15 and so on, the **triplen** harmonics.

**Wye with neutral:** three equal currents meet at the star point and return together, $3I_3$. The neutral of an office building full of single-phase rectifiers can carry more current than a phase, although the loads are balanced.

**Delta:** the three equal currents flow around the triangle. At each corner the current that arrives from one winding continues into the next, so nothing goes into the line. This is one reason why distribution transformers have a delta winding.

## 4. What Type of Filters?
First ask **where** the filter sits and **what frequency** it has to remove. Each row shows the circuit, the waveform before the filter and the one after it. All waveforms are calculated.

- **Rectifier output:** 100 Hz from a 50 Hz single-phase bridge. Low frequency, so L and C are large. Typical filter: L, C or LC.
- **AC side:** harmonics of 50 Hz at fixed frequencies. A trap can be tuned to each of them, or an active filter compensates all. The current from the grid is not perfect, but much closer to a sine.
- **DC/DC input:** pulses at 100 kHz. L and C are small, but the converter itself reacts with the filter, so damping is essential.

The rest of the lecture follows these three rows.

## 5. Filters
A single-phase diode bridge feeds a resistor through a filter. $i_s$ is the current from the source, $i_1$ the current in the upper left diode, $v_L$ the load voltage.

Click 3 asks for the waveforms without a filter. The load sees $v_L = |v_s|$, half sine waves with 100 Hz. The current $i = v_L/R$ has the same shape, $i_1$ is this current in the positive half cycle only, and $i_s = v_s/R$ is a perfect sine wave.

So without a filter the **grid** current is ideal, but the **load** voltage drops to zero 100 times per second. Every filter improves the load voltage; watch what it does to $i_s$.

## 6. Filters
Before you go on, draw $v_L$, $i_1$ and $i_s$ in the three empty axes for an inductor in series with the load. The grey curve is the rectified source voltage.

Two hints: the average voltage across the inductor is zero in steady state, so the average load voltage stays $2V_m/\pi$. And an inductor resists changes of its current, so the current becomes smoother.

## 7. Filters
The grey curve is the rectified source, the blue one the load voltage with the inductor.

The inductor takes the difference between the two. While $|v_s|$ is above $v_L$, the current rises; below, it falls. So $v_L$ is smoother and its peak comes later than the peak of the source.

$i_1$ is the load current during the positive half cycle. $i_s$ is the same current with its sign reversed in each half cycle, so for a large L it becomes a **square wave** with 48 % THD. The jump at $\pi$ happens because the bridge switches the smooth current from one diode pair to the other.

L filter: good for the current stress of the diodes, average output only $0.64\,V_m$.

## 8. Filters
Now draw the same three waveforms for a capacitor in parallel with the load. Hint: the diodes conduct only when the source voltage (grey) is higher than the capacitor voltage. At all other times the capacitor feeds the load alone.

## 9. Filters
The capacitor charges to the peak and then discharges slowly through R, until the next half wave rises above it. The diodes conduct only in the short interval between the dashed lines.

All the energy of a half cycle must arrive in this short time, so $i_1$ and $i_s$ are high, narrow pulses. A larger capacitor gives a smoother voltage, but even shorter and higher pulses.

The current jumps up when the diodes start, because the source voltage is steep there and $i = C\,dv/dt + v/R$. It falls to zero shortly after the peak. In reality the grid inductance rounds the edge.

C filter: output close to the peak $V_m$, but THD above 100 % and stressed diodes.

## 10. Filters
Each filter alone has a weakness: the inductor gives a lower voltage, the capacitor a bad current. In this circuit both are present. The inductor carries the smooth current from the bridge, and the capacitor gives the remaining ripple a path past the load. Draw the three waveforms before you go on.

## 11. Filters
With an LC filter the inductor current is still continuous, so $i_1$ and $i_s$ look like those of the L filter: blocks with some ripple. The ripple current now flows mostly into C instead of R, so $v_L$ is smoother than with L alone.

The drawing uses a moderate capacitor. The filter works when its resonance is far below 100 Hz; near 100 Hz it would make the ripple larger.

For 50 Hz the parts are heavy. That is why most small power supplies use only a capacitor, or replace the whole filter by an active PFC stage.

## 12. Interactive: Rectifier Filter Explorer
Choose the filter and compare the load voltage (top) with the grid current (middle) and its harmonics (bottom).

- **C**, 470 µF, 100 Ω: average 321 V, but 28 A peaks and 157 % THD.
- Increase C: the ripple gets smaller and the THD gets worse.
- **L**: the THD goes towards 48 % and the average voltage falls.
- **LC**: a good voltage with a moderate current, for a large inductor.

Find the smallest L for which the current never reaches zero. Below it, the LC filter behaves like a C filter.

## 13. LC Filter
In an ideal LC filter, L and C form a voltage divider:

$$H(s) = \frac{1/(sC)}{sL + 1/(sC)} = \frac{1}{1+LCs^2}$$

With $s = j\omega$ the denominator is $1 - \omega^2LC$.

- Far below $f_o$: $H = 1$, the DC passes.
- At $f_o$: the denominator is zero, and the gain is infinite.
- Far above: $|H| \approx (f_o/f)^2$, which is 40 dB less for every decade.

Real parts have resistance, so the peak is finite, but it can still be large.

**Click 6** is the design rule. For 40 dB of attenuation at the switching frequency put $f_o$ ten times below it. For 100 kHz this means 10 kHz, for example 10 µH and 25 µF. The dashed line in the graph is this approximation; at $10 f_o$ it is already exact to within 1 %.

## 14. LC Filter with Damping (with the load R)
The load resistor takes energy from the resonance. C and R in parallel form the lower part of the divider, which gives the term $sL/R$.

Compare with the standard form $1 + 2\zeta\,\dfrac{s}{\omega_o} + \dfrac{s^2}{\omega_o^2}$ and you get

$$\zeta = \frac{L}{2R\sqrt{LC}} = \frac{1}{2R}\sqrt{\frac{L}{C}}$$

A small R (heavy load) damps well. At **light load** R is large and the damping disappears. And a switching converter with regulated output is not a resistor at all, as we will see. So do not rely on the load for damping.

**Click 2, the same damping seen in time.** The graph shows the output after the input voltage is switched on. With $\zeta = 0.1$ the voltage shoots 73 % above its final value and rings for many periods. With $\zeta = 0.707$ the overshoot is only 4 %. Without any damping the output would reach twice the input voltage. Keep this in mind for the moment when you plug a live cable into your board.

## 15. Damping Factor
At $f = f_o$ the terms $1$ and $LCs^2$ cancel, and only $2\zeta$ remains: the gain is $1/(2\zeta)$.

- $\zeta = 0.1$: gain 5, which is +14 dB. Noise near $f_o$ is **amplified** five times.
- $\zeta = 0.707$: gain 0.707, −3 dB, and no peak anywhere.
- $\zeta = 1$: gain 0.5, −6 dB.

Above $f_o$ all three curves meet and fall with 40 dB per decade: more damping by the load resistor costs no high frequency attenuation. The curves are drawn for $f_o = 1$ kHz, so at 10 kHz each gives −40 dB.

## 16. The LC Filter in Your Project: The Output
The output filter of your buck is this LC filter. $f_o = \dfrac{1}{2\pi\sqrt{47\mu \cdot 100\mu}} = 2.3$ kHz, about 43 times below 100 kHz.

The ripple is largest at 48 V, where $D = 0.25$. $\Delta i_L = \dfrac{12 \cdot 0.75}{47\mu \cdot 10^5} = 1.9$ A. The load takes the average current, so only this ripple flows through the capacitor (red curve).

- The voltage on **C** (purple) is the integral of the current: $\dfrac{\Delta i_L}{8 f C} = 24$ mV for 100 µF.
- The voltage on the **ESR** (orange) follows the current: $\Delta i_L \cdot ESR$ = 96 mV for 50 mΩ.
- The output ripple (blue) is their sum. The peaks of the two parts are at different times, so the values do not simply add.

The curve on the right shows the ripple against the ESR: 24 mV at 0, 29 mV at 10 mΩ, 96 mV at 50 mΩ and 191 mV at 100 mΩ. For 120 mV the limit is about $120/1.9 = 63$ mΩ. Set C to 470 µF at 50 mΩ: almost nothing changes. Look for the ESR at 100 kHz in the datasheet, not only for the capacitance.

## 17. Your Hardware Project: The Input Side
Now the other end of the converter. A buck needs an input filter, and most project boards have only capacitors there.

The next slides answer the four questions in order. In short: the capacitor supplies the current pulses, the inductor is the supply cable, the two can resonate, and an electrolytic capacitor in parallel with ceramics solves most of it.

## 18. 1. What the Buck Takes from the Supply
Click 1: when Q1 is on, the inductor current of 5 A comes from the supply, through Q1 and L to the load and back.

Click 2: when Q1 is off, the same 5 A circulates through Q2, L and the load. The supply is disconnected and gives nothing.

So the output current is smooth, but the **input current is chopped**. In a boost converter it is the other way round.

## 19. 1. The Input Current Is Chopped
Click 1: with 24 V input and 12 V output, $D = 0.5$. The input current is a square wave between 0 and 5 A with a period of 10 µs.

Click 2: a cable of 1 µH would need $v = L\,di/dt = 1\,\mu\text{H} \cdot 5\,\text{A}/10\,\text{ns} = 500$ V to follow such an edge. That is impossible, so something close to the switches must supply the pulses.

Click 3: the average is $D\,I_o = 2.5$ A. Check with power: $24 \cdot 2.5 = 60$ W equals $12 \cdot 5 = 60$ W.

## 20. The Capacitor Fills the Gaps
Click 1: the cable carries the average of 2.5 A all the time. When Q1 is on, the buck wants 5 A, so C adds 2.5 A. When Q1 is off, the 2.5 A of the cable flows into C.

Click 2: the capacitor current is the input current minus its average. Its rms value is $I_o\sqrt{D(1-D)}$, with a maximum of $I_o/2$ at $D = 0.5$, which is 24 V input. For the 7.5 A of the 90 W bonus it is 3.75 A.

Click 3: the loop C, Q1, Q2 carries the fast edges. This is the same commutation loop as in the snubber lecture. Keep it as small as possible.

## 21. Where Is the Inductor? In the Cable!
Click 1: two wires of 1 m, plus and minus, have about 1 µH together. The value depends on the distance between them; twisted wires have less.

Click 2: cable and input capacitor form a series inductor and parallel capacitor, exactly the LC filter of the earlier slides. It can filter, but it can also resonate.

Click 3: the only damping is the small resistance of wires and contacts, and $\zeta$ is far below 0.7.

## 22. The Filter You Did Not Design
The table shows the resonance of 1 µH with different ceramic capacitors, and the ripple current in the cable.

The first harmonic of the 5 A square wave has a peak of $\dfrac{4}{\pi} \cdot 2.5 = 3.2$ A. The share in the cable is about $\dfrac{3.2}{(f_{sw}/f_o)^2-1}$. For 10 µF: $(100/50)^2 = 4$, so $3.2/3 = 1.1$ A.

With 2.2 µF the resonance is at 107 kHz, next to $f_{sw}$. The filter now amplifies the ripple. **Less** capacitance than planned is dangerous.

Click 1: this happens easily. An X7R part marked 10 µF can have only 4 to 5 µF at 48 V. Read the curve "capacitance against DC voltage".

**The graph** is the same formula for every capacitance, with 20 mΩ of cable resistance. The points are the rows of the table. The purple arrow is the voltage effect: the part that you bought as 10 µF moves to the left, towards the resonance. On the left side of the resonance, with even less capacitance, the filter does not filter at all, because $f_{sw}$ is below $f_o$.

## 23. Effect 1: The Input Voltage Shakes
Click 1: during the on-time C loses the charge $I_o(1-D) \cdot D/f_{sw}$, which gives

$$\Delta V = \frac{I_o D(1-D)}{f_{sw}C} = \frac{5 \cdot 0.25}{10^5 \cdot 10^{-5}} = 1.25 \text{ V}$$

This assumes a constant cable current. In fact the resonance at 50 kHz is not far below 100 kHz, and it raises the ripple to 1.6 V. With 22 µF it is 0.6 V.

Clicks 2 and 3: the controller and the gate driver are supplied from the same node, so they see this ripple too. Part of it passes to the output with the factor D. A fast control loop removes only some of it.

## 24. Effect 2: The Electrolytic Gets Hot
Click 1: an electrolytic of 100 µF alone takes 2.3 A of the 2.5 A. With an ESR of 0.3 Ω the loss is $2.3^2 \cdot 0.3 = 1.6$ W inside a small can. The dashed line shows its rating, 0.8 A.

Click 2: remember the rule of the thermal lecture. Every 10 °C halves the life, so an overloaded capacitor dries out within months.

Click 3: with 10 µF of ceramic in parallel the electrolytic still carries 1.3 A, too much. With 22 µF it carries 0.6 A and is safe. The current takes the path with the lower impedance.

## 25. Effect 3: Low Voltage Limit: High Current
Click 1: the controller keeps 12 V and 5 A at the output, whatever the input does. The input power stays 60 W, so $I_{in} = P/V_{in}$ is a hyperbola.

Click 2: the grey line is a resistor. If its voltage falls, its current falls. For the buck the current **rises**. The converter behaves like a negative resistance for small changes, $r = -V^2/P$. At 24 V this is −9.6 Ω. It feeds energy into a resonance instead of damping it, and an input filter without damping can oscillate.

Click 3: the highest input current is at the lowest voltage: $60/20 = 3$ A, and a little more because of the losses. Choose cables, connector, fuse and the current limit of the supply for this point.

## 26. Effect 3: The Buck Is a Negative Resistor
**Click 1.** Write $I = P/V$ and differentiate: $\dfrac{dI}{dV} = -\dfrac{P}{V^2}$. The inverse is the resistance for small changes. It is smallest, and therefore most dangerous, at the lowest input voltage and full power.

**Click 2.** For small changes the filter with its series resistance $R$ and the converter obey

$$s^2 + s\left(\frac{R}{L} - \frac{1}{C|r|}\right) + \frac{1}{LC}\left(1 - \frac{R}{|r|}\right) = 0$$

The coefficient of $s$ is the damping. The resistance of the coil damps, the converter takes damping away. The oscillation dies out only if the bracket is positive, which is the condition on the slide.

**Click 3 and the graphs.** An inductor of 10 µH is added at the input, and the load steps from 30 to 60 W. Without damping the oscillation at 10.7 kHz grows until the converter switches off or a part fails. With 100 µF and 0.3 Ω in parallel it disappears after one swing.

One restriction: the converter behaves like this only up to the bandwidth of its control loop, here assumed to be faster than 10.7 kHz. The 1 µH of the cable alone resonates at a much higher frequency, where the controller no longer reacts. So this problem comes with a real input inductor.

## 27. Two Kinds of Capacitors
The two types complement each other.

- **Ceramic:** ESR of a few mΩ and very low inductance. It takes the fast ripple current. But its value is small and falls with DC voltage.
- **Electrolytic:** cheap energy storage. It supplies a load step until the bench supply and the cable react, some 10 to 100 µs.

Click 1: its ESR, usually a disadvantage, is what the resonance needs. With $L = 1$ µH and 22 µF ceramic, $\sqrt{L/C} = 0.21$ Ω, and an ESR of 0.3 Ω is close to it. An expensive low-ESR capacitor would damp less.

## 28. Parallel Damped LC Filter
This is the general form of the circuit you just saw. $Z_1$ is the inductor, $Z_2$ the filter capacitor $C$, and $Z_3$ a damping branch, $R_d$ in series with $C_d$.

$R_d$ alone across C would damp the resonance, but it would also burn power from the DC voltage all the time. $C_d$ blocks the DC. At $f_o$, $C_d$ must be nearly a short circuit, so choose $C_d \approx 4C$ or more, and $R_d \approx \sqrt{L/C}$.

$$H = \frac{Z_2 \parallel Z_3}{Z_1 + Z_2 \parallel Z_3}$$

At high frequency C alone does the filtering, so the attenuation is not reduced.

## 29. Parallel Damped LC Filter
Both filters have the same L and C, with $f_o \approx 1.8$ kHz.

The undamped filter has a peak of about 15 dB: a disturbance at 1.8 kHz becomes more than five times larger. With the damping branch the peak is only 3 to 4 dB, at a lower frequency because $C_d$ adds to C.

Above 5 kHz the curves are the same and reach −30 dB at 10 kHz. So parallel damping costs only one extra capacitor, no attenuation. This makes it the most popular choice.

## 30. Parallel Damping: Choose C_d and R_d
The graph shows the highest gain at any frequency for each choice of $R_d$. If $R_d$ is too small, $C_d$ is just more capacitance, and the peak is only moved to a lower frequency. If $R_d$ is too large, the damping branch is not connected. Between the two there is a minimum. The same reasoning applied to the RC snubber.

**Where $1 + 2/n$ comes from.** With $u = f/f_o$ the gain is $\dfrac{1}{|1-(1+n)u^2|}$ for $R_d = 0$ and $\dfrac{1}{|1-u^2|}$ for $R_d = \infty$. The two curves cross where $(1+n)u^2 - 1 = 1 - u^2$, so at $u^2 = \dfrac{2}{2+n}$. At this frequency the gain is $\dfrac{2+n}{n}$ for **every** $R_d$. No choice of $R_d$ can go below it, and the best one has its maximum exactly there.

**Click 2.** The dots mark the best $R_d$: 1.7, 1.2, 0.97 and 0.81 times $\sqrt{L/C}$ for $n$ = 1, 2, 4 and 10. So the simple rule is right for $n = 4$. More than that brings little.

**Click 3.** The electrolytic of the project gives $n = 4.5$ and $R_d = 1.4\sqrt{L/C}$. The curve is flat, so an ESR between 0.1 and 0.4 Ω is fine. At low temperature the ESR of an electrolytic can be several times higher; check the datasheet.

## 31. How Much Ceramic?
Both curves start at the left with almost no ceramic. The dashed lines are the values without any ceramic: 2.3 A in the electrolytic and 2.6 V of ripple. With 22 µF of real ceramic capacitance (green) the electrolytic carries 0.6 A, below its rating of 0.8 A, and the ripple is 0.6 V. With 10 µF it is still overloaded with 1.3 A.

Click 1 explains it by current division at 100 kHz: the ceramic has $\dfrac{1}{2\pi f C} = 0.07$ Ω, the electrolytic 0.3 Ω. The ripple current prefers the smaller impedance. For 4.7 µF the reactance is 0.34 Ω, similar to the ESR, and the electrolytic takes most of the current.

Do not forget the voltage effect: to get 22 µF at 48 V you may need parts with 47 µF printed on them.

## 32. Checklist for Hardware Demo
- **Electrolytic:** connect it with short leads and the right polarity. Check its voltage rating, at least 63 V.
- **Ceramics** close to the switches keep the pulses in a small loop.
- **Cables:** short and twisted, so less inductance.
- **Order:** the output of the supply off, connect, set voltage and current limit, then switch on.
- **Never plug in a live cable.** The empty ceramic capacitor and the cable inductance form an undamped LC circuit. A voltage step of 48 V makes the capacitor swing to almost twice this value, about 90 V. An 80 V MOSFET or a 60 V controller is destroyed before you see anything. The electrolytic with its ESR also reduces this overshoot.

**The graph** is the last point, solved for 1 m of cable (1 µH, 30 mΩ) and 10 µF of ceramic. The voltage reaches 89 V after 10 µs. With the electrolytic of 100 µF and 0.3 Ω in parallel it stays at 54 V. The current also rises to more than 100 A for some microseconds, which burns the contacts of the connector.

## 33. Interactive: Input Capacitor Explorer
This page contains the effects of the previous slides for your own values. The starting view shows the voltage ripple at the input and the currents of both capacitors.

- Start with 10 µF and 100 µF: 1.1 V, and the electrolytic is overloaded with 1.26 A. Increase the **ceramic** until the value turns green.
- Choose **None** for the electrolytic: the ripple grows, because nothing damps the cable.

Under **More** you find other views and your own values:

- **Cable:** without electrolytic, set the ceramic near 2.5 µF. The cable current explodes at resonance.
- **Supply:** the current against the input voltage.
- **Live plug:** the voltage when you connect a live 48 V cable, with and without electrolytic.

## 34. Series Damped LC Filter
Here the damping branch $R_d$, $L_d$ is in parallel with the **inductor**. At low frequency the DC current flows through L, so $R_d$ has no DC loss. At $f_o$ part of the current goes through $R_d$ and the resonance is damped. $L_d$ must be much smaller than L for this.

The disadvantage: at high frequency the branch with $L_d$ takes over. For $L_d = \tfrac{2}{15}L$ the effective inductance falls from L to $L \parallel L_d = 0.12\,L$, so the filter attenuates about 8.5 times (19 dB) less. It is used when a large damping capacitor is not acceptable.

## 35. Multiple Stage Filters
Two smaller LC stages in series: $L_1$ with $C_1$, then $L_2$ with $C_2$. The second inductor has the damping branch.

Each stage gives 40 dB per decade, together 80 dB per decade. For a strong attenuation, two small stages need less total L and C than one large stage. The price is more parts, two resonances, and an interaction: the output impedance of the first stage must be much smaller than the input impedance of the second, otherwise the stages influence each other. Different resonance frequencies help.

## 36. Multiple Stage Filters
Compare the three curves at 10 kHz:

- **Undamped single stage:** −30 dB, but a peak of 15 dB.
- **Series damped:** only about −14 dB. No large peak, but the attenuation starts later.
- **Two-stage:** −67 dB with a peak of about 5 dB.

The slopes tell the order of the filter: 40 dB per decade for one stage, 80 dB per decade for two. If you need 60 dB at the switching frequency, one stage needs $f_o = f_{sw}/32$, two equal stages only $f_{sw}/5.6$.

## 37. Capacitor, Inductor Selection
Reasons for each step:

1. The main capacitor carries the ripple. ESL would make it an inductor above its self-resonance.
2. In the damping branch some ESR is wanted.
3. $n$ equal capacitors in parallel have $1/n$ of the ESR and ESL and share the heat.
4. X7R loses capacitance with DC voltage. A larger package or a higher voltage rating loses less.
5. Ripple current heats the ESR, and heat shortens the life.
6. The winding capacitance of an inductor bypasses it at high frequency. If the core saturates at the peak DC current, the inductance falls and with it the filter effect.

## 38. Capacitor, Inductor Selection: Real Parts
$f_{SRF}$ is the self-resonant frequency. Above it the parasitic element decides, and the part changes its role.

**Left, capacitors.** The impedance first falls with $1/(\omega C)$. Its lowest value is the ESR. Then the inductance of the electrodes and the solder joints takes over.

- The **electrolytic** has ten times the capacitance, but from 5 kHz to 3 MHz it is simply a resistor of 0.3 Ω.
- The **ceramic** goes down to 5 mΩ at 1.3 MHz.
- In **parallel** (dashed) each one helps where it is better: the electrolytic at low frequency, the ceramic above 50 kHz.

Several small ceramics in parallel have less inductance than one large one. The 1.5 nH include the connection on the board. With 10 mm of track it would be 10 nH, and the resonance would fall to 500 kHz.

**Right, inductors.** Neighbouring turns and layers form a small capacitance $C_w$ across the coil. Above 11 MHz the current goes through it, and the inductor no longer blocks. For high frequencies use a second small inductor, a winding in one layer, or a ferrite bead.

So an LC filter that looks perfect on paper lets the 50 MHz ringing pass. This noise has to be stopped at its source, with a small loop or a snubber. The values are typical for a 100 µF can, a 1210 ceramic and a 10 µH power inductor.

## 39. AC Line Filters
Each branch is a series R, L and C, tuned to one harmonic: 5, 7, 11 and 13 of a six-pulse rectifier. At its frequency the reactances of L and C cancel, and the harmonic current flows into the branch instead of into the grid. The small R is the resistance of the coil.

One branch per harmonic would never end, so the last branch is a **high-pass filter**. It has a low impedance for all higher harmonics, 17, 19 and up, and the resistor damps it.

There is no trap for the third harmonic, because a three-phase bridge does not produce it.

## 40. Tuning a Harmonic Trap
At the tuned frequency $\omega L = 1/(\omega C)$, and only the coil resistance remains.

Click 1: for 250 Hz and 100 µF, $L = \dfrac{1}{(2\pi \cdot 250)^2 \cdot 10^{-4}} = 4.05$ mH, rounded 4.1 mH.

Click 2: at 50 Hz the capacitor has 31.8 Ω and the coil only 1.3 Ω, so the trap acts like a capacitor of 30.6 Ω. At 230 V it supplies about 1.7 kvar per phase. This can improve the power factor of a thyristor rectifier, but it is always there, also without load.

Click 3: below its tuning the trap is capacitive and forms a **parallel resonance** with the grid inductance. With age the capacitor loses capacitance and the tuning moves up, so designers start slightly below the harmonic. Otherwise the resonance could move onto the harmonic itself.

**The graph** shows the current divider between the trap and a grid of 1 mH: how much of a harmonic current from the rectifier still reaches the grid.

- At 250 Hz only 7 % is left. The rest flows through the trap.
- At 350 Hz it is 67 %. The trap also helps a little with the 7th, but this harmonic needs its own trap.
- At 224 Hz trap and grid form a parallel resonance, $\dfrac{1}{2\pi\sqrt{(L_5+L_g)\,C_5}}$. A current at this frequency would become about eight times larger.

The dashed line shows the danger. If the capacitor loses 15 % of its value, the parallel resonance moves to 243 Hz. The 5th harmonic is then not removed but amplified by 2.4. A trap that was tuned to about 235 Hz at the start stays on the safe side: after ageing, 22 % of the 5th still reaches the grid. The grid inductance is an assumption; it changes with the time of day and with every new line, so check the whole range.

## 41. Active Filters
The upper left part shows the connection: the active filter is in parallel with the rectifier.

At the node, $i_S = i_R + i_F$. The rectifier takes the block current $i_R$; its angle is delayed by the firing angle. The filter current is

$$i_F = i_S - i_R$$

where $i_S$ is the sine wave we want from the grid, in phase with the voltage. Follow one period: between 0 and 60° the rectifier takes nothing, so the filter takes all of $i_S$. When the block starts, $i_R$ is larger than $i_S$, and the filter gives the difference back.

Over a full period the filter exchanges no average power, so it needs only a storage element and no source.

## 42. Active Filters: Noise Cancelling Headphone for the Grid
A noise cancelling headphone measures the noise and plays its opposite. The active filter measures the load current, calculates the harmonics and injects their opposite, so the grid sees only the sine wave.

Compared with traps:

- It follows changes of load and frequency.
- One device handles many harmonics, and reactive power too.
- It cannot be overloaded by harmonics from the neighbours; it limits its own current.
- But it is a converter with fast switches, so it costs more and has losses. Its power rating is the filter current, here about half of the load current.

## 43. Active Filter, live
The three curves add up at every moment: $i_R + i_F = i_S$. The arrows in the diagram show the momentary currents of one phase.

- **Off:** the grid carries the block current. THD is 31 %.
- **Harmonics only:** $i_S$ becomes a sine wave, but it still lags by the firing angle α. The power factor is $\cos\alpha$.
- **Harmonics and reactive power:** $i_S$ is in phase with the voltage, and the power factor is 1.

Now increase α to 60° in the last mode. The grid current gets smaller, because less real power is needed, but the filter current rises to 88 % of the rectifier current. Reactive power needs a larger filter than harmonics do; harmonics alone need only 30 %.

## 44. Active Filters
This is a possible power circuit of the active filter. It is a **current source** converter: the inductor on the right carries a constant DC current $I$. Six switches connect it to the phases.

Each switch has a series diode, because it must block voltage in both directions while the current flows in one direction only. At any time one upper and one lower switch conduct, so the inductor current always has a path. Opening all switches would destroy the converter by overvoltage.

The converter produces pulses $i_A$ of height $\pm I$. The LC filter at the input removes the switching frequency and leaves the smooth current $i_F$.

## 45. Active Filters
$i_A$ is the pulse current of the converter, $i_F$ its average over each switching period, which is the current the grid sees after the LC filter.

The height of the pulses is fixed at $+I$ or $-I$, so only the **width** can change: the wider the pulse, the larger the average. Where $i_F$ is near its peak the pulses almost touch; where it is near zero they are narrow lines.

Two conditions follow. $I$ must be at least as large as the peak of $i_F$. And the switching frequency must be many times higher than the highest harmonic to be removed.

## 46. EMI: How Does the Noise Leave Your Converter?
Click 1, **differential mode:** the noise current flows out on one wire and back on the other, like the load current. Earth carries nothing.

Click 2, **common mode:** the noise flows in the same direction on both wires and returns through earth. The circuit is closed by stray capacitances, which are not in your schematic.

Click 3: the filters are different because the paths are different. A capacitor between the two lines does nothing for common mode, since both lines have the same noise voltage. Always find out which mode dominates before you add parts.

## 47. Where Does Each One Come From?
**DM** comes from the current pulses of the buck. The part that the input capacitors do not supply flows through the cable.

Click 1: **CM** comes from voltage steps. The switch node jumps between 0 and 48 V. Its copper and the MOSFET tab form a capacitor with the heat sink or the earth.

Click 2: $i = C\,\dfrac{dv}{dt} = 50\,\text{pF} \cdot \dfrac{48\,\text{V}}{10\,\text{ns}} = 0.24$ A at every edge. It lasts only 10 ns, but limits for conducted noise are in the range of µA. In a 400 V converter with the same edge time it would be 2 A.

To reduce it: smaller switch node area, or slower edges.

## 48. Quick Question: What Does the Clamp Show?
A current clamp measures the sum of all currents through its ring, with their signs.

Click 1: the differential currents are $+i$ and $-i$, so the sum is zero, even with the full 5 A load current.

Click 2: the common mode currents have the same direction and add up. The clamp shows $2\,i_{CM}$ if each wire carries $i_{CM}$.

Click 3: around a single wire you see the load current plus both kinds of noise.

So one tool separates the modes. To measure DM alone, pass one wire through the clamp in the reverse direction: the common mode cancels and the differential current counts twice.

## 49. EMI Filters: Two Kinds of Noise
The two halves show the same two wires with two different noises. The dots show the path of the noise current, the bar the part that reaches the grid at 1 MHz.

- **None:** everything reaches the grid. The differential noise comes from the pulsed input current. The common-mode noise comes from the switch node, which jumps and drives current through the stray capacitance to earth.
- **X capacitor:** it connects the two wires and closes the loop for the differential noise. For common mode both wires have the same potential, so no current flows in it.
- **Choke + Y:** the windings of the choke are on one core. Common-mode currents magnetize it in the same direction, so it has 2 mH and blocks them. The Y capacitors lead them back to the source. For the differential current the two fluxes cancel, and only the leakage inductance of 20 µH remains.
- **Both:** a mains filter needs both parts.

Click 1: your input capacitors work like the X capacitor. Click 2: Y capacitors connect the mains to the metal case. At 50 Hz they carry a small current all the time, so safety standards limit it.

The numbers use 100 Ω of grid impedance between the wires and 25 Ω to earth, as in an EMI measurement, and parts of 0.47 µF and 2 × 2.2 nF.

## 50. Filtering DM: The X Capacitor
Clicks 1 and 2: the X capacitor gives the DM noise a short path between L and N. Film capacitors are used because they heal themselves after a small breakdown.

Click 3: X1 and X2 are safety classes for different surge voltages. X2 is the usual one for household equipment. The part on the photo has the marking X2 and 0.47 µF.

Click 4: after you pull the plug, the capacitor can keep the peak of the mains, 325 V, on the pins. A bleed resistor discharges it. With 0.47 µF and 1 MΩ, $\tau = 0.47$ s, so after 1 to 2 s the pins are safe.

## 51. Filtering CM: The Common-Mode Choke
Both lines pass through the same core with equal windings.

Click 1: the load current goes out through one winding and back through the other. The two fluxes are opposite and cancel. The core can be small, because even a large load current does not saturate it.

Click 2: common mode currents flow in the same direction in both windings. The fluxes add and the choke has its full inductance, typically some mH, which blocks the noise.

Click 3: not all flux links both windings. The remaining leakage inductance, about 1 % of the main value, works as a DM inductor for free.

A common mistake is to turn one winding around. Then the load current saturates the core at once.

## 52. What It Looks Like
Three common-mode chokes. The large one has two separate windings on a ring core, one for each line. The distance between them gives the insulation between L and N, and a little leakage inductance.

You can recognise a CM choke by its **four terminals** and two equal windings. A normal inductor has two terminals.

## 53. Filtering CM: The Y Capacitor
Click 1: the noise current comes from the switch node through stray capacitance to earth. The Y capacitor leads it back from earth to the converter, before it can go through the mains.

Clicks 2 and 3: a large value would work better, but the capacitor also sees the 50 Hz mains voltage, $I = 2\pi f C V$.

Click 4: $2\pi \cdot 50 \cdot 2.2 \cdot 10^{-9} \cdot 230 = 0.16$ mA. This is harmless. With 100 nF it is 7.2 mA, which is painful and trips many residual current devices together with other loads.

Because C is limited, the attenuation must come from the inductance of the common-mode choke.

## 54. What If They Fail?
The figure shows what happens if a capacitor becomes a short circuit.

- **Y fails short, earth wire broken:** the line touches the metal case. 230 V drive about 115 mA through a person of 2 kΩ. This can kill, and it is far too little to blow a 10 A fuse.
- **Y fails short, earth wire connected:** the earth wire carries the fault current and the fuse blows.
- **X fails short:** a short between L and N. The fuse blows. The case was never connected to the line, so nobody is hurt, as long as the part does not burn.
- **Healthy:** the Y capacitor on the line carries $2\pi f C V = 0.16$ mA to earth. If the earth wire is broken, this small current flows through the person who touches the case. This is why Y capacitors must be small.

So Y capacitors are built and tested to fail **open**, with thicker insulation. A normal capacitor of the same value works in the same way until the day it fails. The size of an X capacitor is limited by its volume and by the bleed resistor that must empty it.

## 55. The Whole EMI Filter
Follow the filter from the grid on the left to the converter on the right.

- **Fuse:** protects against a short in anything behind it.
- **X capacitor and bleed resistor:** first DM stage.
- **Common-mode choke:** blocks CM; its leakage inductance and the X capacitors form a DM filter.
- **Second X capacitor** on the converter side.
- **Y capacitors** from L and N to PE, next to the converter, so the CM current returns there on a short path.

Click 3: the filter works only if the noise cannot jump over it. If the input cable runs beside the switch node, the noise couples directly into the clean side.

## 56. The Whole EMI Filter: Two LC Filters in One
The same parts look different to the two kinds of noise. Draw the path of the current and keep only what lies in it.

**Differential mode.** The current goes out on L and back on N. In the choke the main flux cancels and only the leakage inductance remains, here 1 % of 2 mH, which is 20 µH. The X capacitor lies between the lines. $f_o = \dfrac{1}{2\pi\sqrt{20\,\text{µH} \cdot 0.47\,\text{µF}}} = 52$ kHz.

**Common mode.** The current flows in the same direction in L and N and returns through earth. Now the choke has its full 2 mH. The two Y capacitors are in parallel, 4.4 nF. $f_o = 54$ kHz.

**Click 1.** The Y capacitors are 100 times smaller than the X capacitor, because of the leakage current. The inductance is 100 times larger to compensate for it. This is possible with a small core only because the load current does not magnetize it.

**The graph:** limits for conducted noise start at 150 kHz. One stage gives 17 dB there and 51 dB at 1 MHz. If this is not enough at 150 kHz, use two stages or lower the corner. The noise is modelled as a current source, which fits its capacitive origin, and the grid as a short circuit. A real filter follows this line only up to a few MHz. Then the self-resonances of its parts take over.

## 57. The Whole EMI Filter
You can also buy the complete filter in a metal can. The circuit diagram is printed on the housing: capacitors, a common-mode choke and the earth connection.

The metal housing shields the parts and must be connected to the chassis over a large area. Mount it where the cable enters the equipment. The rated current is that of the choke at a given ambient temperature.

## 58. Can You Find Them?
From left to right on the board:

- **Fuse:** in the green holder at the upper left, next to the input terminal.
- **X capacitors:** the two red boxes marked Cx, one on each side of the choke.
- **Resistor:** the small blue part marked R, which discharges the X capacitors.
- **Common-mode choke:** the large copper-coloured ring, marked CMC.
- **Y capacitors:** the small parts marked Cy near the output terminal, connected to the earth area GND.

The orange disc near the input is probably a varistor against surges; it is not labelled clearly on the photo. Compare the order of the parts with the diagram three slides earlier.

## 59. In Your Hardware Project?
- Safety capacitors are required on the mains. Your board runs from an isolated bench supply, so they are not needed.
- Click 1: ceramics near the switches reduce DM noise. For CM, keep the capacitance from the switch node to everything else small.
- Click 2: do not make the switch node copper larger than the current needs. If a heat sink is connected to the drain or switch node, it jumps by 48 V at every edge and radiates. Insulate it and connect it to ground.
- Click 3: this test shows how much of the "output noise" is only pickup by your probe.

## 60. Useful Documents
Useful documents for the project: a guide on choosing input and output capacitors for a buck converter, and technical notes on capacitor types and on aluminium electrolytics. The last two links treat the capacitor filter behind a rectifier, with formulas for ripple and peak current.

## 61. Summary
The five points in one line each:

1. Rectifier filters are a compromise between load voltage and grid current.
2. An LC filter needs damping. Without it, it amplifies at $f_o$.
3. Always count the cable. At 100 kHz, 1 µH is already 0.6 Ω.
4. Ceramic for ripple current, electrolytic for energy and damping. Use both.
5. The worst case is different for each part: highest input current at **20 V**, highest capacitor current at **24 V** ($D = 0.5$), highest output ripple at **48 V** (smallest D).

Testing only at 24 V misses two of the three.

## 62. Group Activity (45 min): 20 V to 48 V
Use the formulas of this lecture for the three problems.

- **Input capacitors at 24 V:** the total is $I_o\sqrt{D(1-D)}$. Then divide it between ceramic and electrolytic, and compare with the rating.
- **Output ripple at 48 V:** $\Delta i_L = \dfrac{V_o(1-D)}{L f_{sw}}$, then $\Delta i_L \cdot ESR \le 120$ mV.
- **Cable:** $f_o = \dfrac{1}{2\pi\sqrt{LC}}$ with the real value of the ceramic. Keep it well below $f_{sw}$, at half of it or lower.

Write down the result before you change a part, so you can see which change helped.

## 63. Group Challenge: Cheapest Input Wins
Calculate before you press the button; only three checks are allowed.

- **Resonant ceramic value:** $C = \dfrac{1}{(2\pi f_{sw})^2 L}$. For 100 kHz and 1 µH it is 2.5 µF. Your real value must be much larger.
- **Largest output ESR:** $120\,\text{mV}/\Delta i_L$ at 48 V. For 1.9 A it is about 63 mΩ.
- **Input capacitors:** first the smallest ceramic that brings the electrolytic below its rated current, then check the price of the alternatives.

The cheapest design meets each limit with a small margin. Too much margin costs money, too little fails the check.
