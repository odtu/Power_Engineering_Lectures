## 2. What is an Inductor?
**Click 1.** An inductor is a coil made to store energy in its magnetic field. The shapes differ, toroids, E-cores, open rods, but all have the same parts: a copper winding and, in most cases, a magnetic core that guides the flux.

The core material tells you the use. Iron laminations belong to 50 Hz, grey or black ferrite and coloured powder toroids to high frequencies.

## 3. Relation between Magnetic and Electric Circuits
Faraday's law links the two sides: the voltage of a coil is $N\,d\Phi/dt$.

**Click 1.** The flux depends on the current, so use the chain rule: change of flux in time = change of flux per ampere × change of current in time.

**Click 2.** The first factor, $N\,d\Phi/di$, contains only the core and the winding. Give it the name $L$, and the magnetic circuit disappears behind the well-known $V_L = L\,di/dt$. This assumes that the core does not move. If it does, $L$ changes in time and a further term appears, which is the basis of electromechanical energy conversion.

**The animation** shows the way through the core, with 50 Hz in slow motion. A source sends the current $i$ through the coil. The $N$ turns make the MMF $\mathcal{F}=Ni$ (Ampere), the core turns it into the flux $\Phi=\mathcal{F}/\mathcal{R}$, and the change of the flux gives the voltage (Faraday). The blue line on the flux curve is its slope: when it is steep, $v_L$ is large, and at the peak of the flux $v_L$ is zero.

The purple line is the shortcut $L=N^2/\mathcal{R}$. It gives the same voltage without the core. The turns count twice, once for the MMF and once for the voltage, so twice the $N$ gives four times the voltage. A larger gap gives less flux and a smaller $L$.

Switch the current to the triangle: the slope is constant, so the voltage is a square wave. The iron is taken as ideal, only the gap has reluctance (area 10 cm², no fringing).

## 4. Inductance
$L$ says how much flux linkage one ampere creates. The unit is the henry: 1 H = 1 Wb/A = 1 Vs/A.

For a linear core the $\lambda$-$i$ curve is a straight line, and $\lambda/i$ and $d\lambda/di$ are the same number. For a core that saturates they differ. The derivative in the formula, the slope, is the one that decides the voltage at a small change of current.

**The figure** is the core of the last lectures, without a gap, with 200 turns. The linear core has 1.0 H everywhere. For the core that saturates look at 1 A. The line from the origin gives $\lambda/i = 0.56$ H. The tangent gives $d\lambda/di = 0.21$ H. A small ripple on top of 1 A sees only the 0.21 H.

## 5. Inductance
Both cores are the same, and the same current $i$ flows in both coils. Only the number of turns is different. Think before you go on. A tempting answer is "twice as much". But the turns act twice.

They make the flux, and they also collect it. Try to say what happens to the flux on the right, and then how many turns this flux passes through. The next slide gives the answer.

## 6. In linear systems (e.g. air-cored inductor)
In a linear system the derivative may be replaced by the ratio, $L = N\Phi/I$.

**Click 1.** The flux comes from the magnetic circuit, $\Phi = NI/\mathcal{R}$.

**Click 2.** Put it in, the current cancels, and

$$L = \frac{N^2}{\mathcal{R}}$$

**The figure** shows why $N$ is squared. With $2N$ turns the same current makes twice the MMF, so there are four flux lines instead of two. Each of them passes through $2N$ turns instead of $N$. The flux linkage is $2N \cdot 2\Phi$, four times as large, and $L$ becomes $4L$.

The current must cancel: the inductance of a linear coil is a property of its geometry and material. If your result for $L$ still contains $I$, either the core saturates or you have made a mistake.

## 7. Inductance
With $\mathcal{R} = l/(\mu A)$ you see all the design choices: turns, permeability, area and length.

If there is an air gap, use the sum of the reluctances. With $\mathcal{R}_g \gg \mathcal{R}_c$ the result is $L \approx N^2\mu_0 A/g$, and the iron no longer appears in the formula. This is an advantage: the value does not change with temperature, saturation or the batch of the steel.

## 8. Inductance: With an Air Gap
**Click 1.** $\mathcal{R}_c = l/(\mu_0\mu_r A)$ and $\mathcal{R}_g = g/(\mu_0A)$ are in series, since the same flux passes through both. Fringing is neglected. The term $l/\mu_r$ is the length of an air gap that would have the same reluctance as the whole core.

**Click 2.** If the gap is much longer than this, the iron drops out.

**The figure** shows why designers like that. The permeability of iron is not well known: it changes with the batch, the temperature and the working point. Without a gap, cores with $\mu_r$ of 2000, 4000 and 8000 have 0.50, 1.0 and 2.0 H. With 1 mm they have 0.101, 0.112 and 0.118 H. A factor of four has become a difference of 18 %.

**Click 3.** $0.5/4000 = 0.125$ mm. The price of the gap is a nine times smaller inductance, so more turns are needed for the same value. In return the core saturates at a nine times larger current.

## 9. Try it: Double the turns
The page starts with 10 turns and a 3 mm gap. With the core of the last lectures, $\mathcal{R}_c + \mathcal{R}_g \approx 995\,000$ A/Wb, so $L = 10^2/995\,000 = 0.10$ mH.

Set 20 turns: $L$ becomes 0.40 mH, four times as much. At the same current the flux only doubles.

Then close the gap with 10 turns. The inductance jumps to 2.5 mH, but the core now reaches saturation at a much smaller current. Try it with the saturating iron.

## 10. Example
The toroid is the textbook inductor. The winding covers the whole ring, so almost no flux leaves the core, and the path length is known exactly: $l = 2\pi r$ with the mean radius $r$.

$$L = \frac{\mu N^2 A}{2\pi r}$$

Example: $N = 50$, $\mu_r = 60$ (powder core), $A = 1$ cm², $r = 2$ cm. Then $L = 60\cdot4\pi10^{-7}\cdot2500\cdot10^{-4}/0.1257 = 0.15$ mH. The low permeability of such cores is intentional, as you will see in the lecture on magnetic energy.

## 11. Mutual Inductance
Put a second coil near the first. A part of the flux of coil 1 passes through coil 2. If the current in coil 1 changes, this flux changes, and a voltage appears in coil 2, although no wire connects the two.

**The animation** shows two equal rings in air, 20 cm in diameter, with 100 turns each. The field lines are calculated. The dark green lines pass through both coils, the light ones miss coil 2. Follow the time cursor: the blue line on the current is its slope, and this slope times $M$ is the voltage on the meter. At the peak of the current there is the largest flux, but the voltage is zero.

- **Triangle:** the slope is constant between the corners, so the voltage is a square wave.
- **DC, switched:** a voltage appears only at switching on and off. While the current stays constant, there is flux in coil 2 but no voltage.
- **Distance:** at 5 cm, 27 % of the flux reaches coil 2 and $M = 1.1$ mH. Move the coils apart, and $M$ and the voltage fall quickly.

The dots mark the terminals that belong together. A current that rises into the dot of coil 1 makes the dot of coil 2 positive.

## 12. Mutual Inductance
Coil 1 carries $I_1$ and makes the field $\vec{B}_1$. Most lines close near coil 1. Some go up through coil 2: this is the flux $\Phi_{21}$, read "in 2 caused by 1". The flux linkage of coil 2 is $N_2\Phi_{21}$, and

$$M = \frac{N_2\Phi_{21}}{I_1}, \qquad V_2 = M\frac{dI_1}{dt}$$

$M$ has the unit henry, as $L$. It is the same in both directions: one ampere in coil 1 links as much flux with coil 2 as one ampere in coil 2 links with coil 1. Bring the coils closer, align their axes or add a core, and $M$ grows.

## 13. Mutual Inductance
$k$ tells how much of the flux is shared, between 0 and 1. It cannot exceed 1, since coil 2 cannot catch more flux than coil 1 makes.

If all flux is shared, $L_1 = N_1^2/\mathcal{R}$, $L_2 = N_2^2/\mathcal{R}$ and $M = N_1N_2/\mathcal{R}$, so $M = \sqrt{L_1L_2}$ and $k = 1$.

Example: $L_1 = 10$ mH, $L_2 = 10$ mH and $M = 8$ mH give $k = 0.8$. Power transformers reach more than 0.99. The coils of a wireless charger, separated by an air gap, have much less, and the electronics must make up for it.

**The curve** is calculated for two equal rings on one axis, 20 cm in diameter, each a bundle of wires 1 cm thick. At a distance of 2 cm only half of the flux is shared, at one radius (10 cm) 12 %, at one diameter 3 %. The number of turns does not matter for $k$. The blue line stands for two coils on a closed iron core, here 0.99.

## 14. Example
The example is solved on the board. A good one to try alone: two coils with $N_1 = 100$ and $N_2 = 50$ on one core with $\mathcal{R} = 10^5$ A/Wb and no leakage.

$$L_1 = \frac{100^2}{10^5} = 0.1\ \text{H}, \quad L_2 = \frac{50^2}{10^5} = 25\ \text{mH}, \quad M = \frac{100\cdot50}{10^5} = 50\ \text{mH}$$

Check: $\sqrt{0.1\cdot0.025} = 0.05$ H, so $k = 1$. If $I_1$ rises by 10 A per second, $V_2 = 0.05\cdot10 = 0.5$ V.

## 15. Example
On a circuit board coils sit close together, and their fields may meet.

**Click 1.** In series both coils carry the same current $i$. Each has its own voltage and the one induced by the other, so

$$L_{eq} = L_1 + L_2 \pm 2M$$

**Click 2.** The plus sign holds if the fluxes support each other (series aiding, the current enters both dots), the minus sign if they oppose. With $L_1 = L_2 = 10$ mH and $M = 8$ mH you get 36 mH or 4 mH. The factor 2 is often forgotten: the mutual voltage appears in both coils. Placing coils at right angles makes $M$ almost zero.

## 16. Example: Why 2M?
The voltage of a coil has one part from its own current, $L\,di/dt$, and one part from the current in the other coil, $M\,di/dt$. In series both currents are the same $i$.

**The sign** follows from the dots. A current that enters the dot of one coil induces a voltage with the plus at the dot of the other. In the upper circuit both parts have the same direction, in the lower one they oppose.

**Clicks 1 and 2.** Add the two coils and compare with $v = L_{eq}\,di/dt$. $M$ appears once in each coil, so it counts twice.

**Click 3.** The opposing connection can never give a negative inductance, because $M \le \sqrt{L_1L_2} \le (L_1+L_2)/2$. With $k = 1$ and equal coils the result is zero: all flux cancels. Measure both connections and you get $M = (L_{aid}-L_{opp})/4$.

## 17. Try it: Positive or Negative Mutual Coupling
The two coils sit on one core and are connected in series aiding, with $L_1 = L_2 = 10$ mH and $k = 0.8$. The total is 36 mH. Choose "series opposing", and it falls to 4 mH: the blue common flux almost disappears.

Set $k$ to 0 and the connection no longer matters, the result is 20 mH. Watch the energy bars as well. The term $M i_1 i_2$ is positive or negative, but the total energy is never negative, for any $k$ up to 1.

Practical use: if you do not know the dots of a transformer, connect two windings in series and measure. The larger inductance is the aiding case.

## 18. Why we use twisted pair cables?
UTP means unshielded twisted pair, STP shielded twisted pair. In both, the two wires of a signal circuit are twisted around each other. Twisting costs more copper and work, so there must be a good reason: the mutual inductance to other circuits nearby. The next slide explains it.

## 19. Why we use twisted pair cables?
The current in the power cable makes an alternating field. The two wires of the signal cable form a loop, and the field would induce a noise voltage in it.

Twist the pair, and the long loop becomes a chain of small ones. The field has the same direction in all of them, so the induced voltage has the same sense in each loop. But the wires change places at every crossing. Follow the blue wire: in one loop the voltage pushes to the right, in the next to the left. The contributions cancel in pairs.

It also works the other way. A twisted pair sends out little field itself. For high-current AC wiring the same trick reduces the inductance.

## 20. Mutual Inductance
**Click 1.** Build up the currents one after the other. First $i_1$ with $i_2 = 0$: energy $\frac12L_1i_1^2$. Then raise $i_2$ while $i_1$ stays constant: coil 2 takes $\frac12L_2i_2^2$, and it induces a voltage in coil 1 against which the source of $i_1$ delivers $Mi_1i_2$.

If one current enters a dot and the other leaves a dot, the last term is negative.

**Click 2.** The matrix form is the same expression. It is shorter for three or more coils, and we will use it for machines, where the torque comes from the change of $M$ with the rotor angle.

**The figure** carries this out with $L_1 = L_2 = 10$ mH and $M = 8$ mH. First $i_1$ rises to 2 A: 20 mJ. Then $i_2$ rises to 1 A: its own energy is 5 mJ, and the mutual term adds 16 mJ. The total is 41 mJ. With one current reversed it would be $20 + 5 - 16 = 9$ mJ.

## 21. AC Excitation
**Click 1.** A sinusoidal voltage forces a sinusoidal flux. With $\Phi = \Phi_{max}\sin\omega t$ the voltage is $e = N\omega\Phi_{max}\cos\omega t$, a quarter period ahead of the flux. Its rms value is the formula to remember:

$$E = \frac{2\pi}{\sqrt2} f N \Phi_{max} = 4.44\,f N \Phi_{max}$$

**Click 2.** In a linear core the current is proportional to the flux, so it is a sine in phase with $\Phi$ and 90° behind $e$. That is the behaviour of an ideal inductor. (The curves start where $e = 0$; the origin of the time axis is a free choice.)

Notice the order: the voltage determines the flux, and the flux determines the current.

## 22. AC Excitation: Voltage and Flux
This is Faraday's law with a sine in it, and the most used formula in transformer design.

**Clicks 1 to 3.** The derivative brings out $\omega = 2\pi f$. The rms value is the peak divided by $\sqrt2$, and $2\pi/\sqrt2 = 4.44$.

**Click 4.** $230/(4.44\cdot50\cdot300) = 3.45$ mWb. Choose the flux density the steel can carry, 1.4 T, and the cross-section of the core follows: 24.7 cm². Neither the current nor the load appears in this calculation. The winding resistance is neglected, so $E$ equals the terminal voltage.

**The figure** shows the same thing as an area. During the positive half-wave the flux goes from $-\Phi_{max}$ to $+\Phi_{max}$. The area under the voltage is therefore $2N\Phi_{max}$, for every waveform. For a square wave the same argument gives $4.00\,f N\Phi_{max}$, a formula you will need in power electronics.

Read it also as a warning: if the voltage rises or the frequency falls, the area grows, and the core may saturate.

## 23. AC Excitation Non-linear B-H material
Read the picture in three steps. The flux (green) is a sine, because the voltage is one. Take its value at point 1 and carry it horizontally to the characteristic of the core, point 2. From there go down to read the current, point 3. The purple points show the same construction at an earlier moment.

As long as the flux stays on the steep part, the current is small, and nearly a sine (grey). With 25 % more voltage the flux peak is 25 % higher and passes the knee. There a little more flux needs a lot more current, and sharp peaks appear: about 5 times higher in this example.

Over-excitation happens when the voltage is too high or the frequency too low, since $\Phi_{max} \propto V/f$. A transformer built for 60 Hz has 20 % more flux at 50 Hz and the same voltage.

## 24. Try it: Linear vs. Saturating Core
Start with the linear core at 230 V, 50 Hz and 300 turns. The flux follows from the 4.44 formula, $\Phi_{max} = 230/(4.44\cdot50\cdot300) = 3.45$ mWb, and with 2500 mm² the peak is 1.38 T.

Now change to the saturating core. The flux curve does not change at all, because the voltage has not changed. Only the current becomes peaked, and odd harmonics appear.

Then raise the voltage by 20 % or lower the frequency to 40 Hz. The current peaks grow far more than 20 %.

## 25. Variation of inductance with current
Left: $B$ against $H$, or with other scales $\lambda$ against $i$. Its slope is the inductance. In the linear region the slope is constant and large, after the knee it becomes small.

Right: the same fact drawn as inductance against DC current, as you find it in the data sheet of a power inductor. The curve is calculated from the slope of the left curve for a core with a small air gap. The dashed line is the largest current at which the maker still guarantees a certain value, here 30 % less than without current.

The danger is easy to see. In a converter the current ripple is $\Delta i = V\Delta t/L$. When $L$ collapses, the ripple grows, the peak goes further into saturation, and the switch may be destroyed.

## 26. AC Excitation
The same three curves as before, now for iron that saturates. $e$ and $\Phi$ are still sines. The current has a narrow peak at the moment of maximum flux, because there the iron needs much more $H$.

The current is still symmetrical in the two half cycles, so it contains only odd harmonics: 50, 150, 250 Hz and so on. The third is the largest. In three-phase transformers it needs special care, and it is one reason for delta windings.

This drawing has saturation but no hysteresis. The current is therefore still in phase with the flux, and no power is lost.

## 27. Excitation Current
With hysteresis and eddy currents the core takes real power, so the current must have a part in phase with the voltage:

- $i_c$, the core-loss component, with $P_{core} = V I_c$.
- $i_m$, the magnetizing component, 90° behind the voltage. It makes the flux and takes no average power.

As phasors $I_e = \sqrt{I_c^2 + I_m^2}$. Because $i_m$ is not a sine when the iron saturates, the phasor means its fundamental wave.

Example: a transformer at 230 V takes 0.5 A and 30 W without load. $I_c = 30/230 = 0.13$ A and $I_m = \sqrt{0.5^2-0.13^2} = 0.48$ A. The magnetizing part dominates. In the equivalent circuit the two parts become $R_c$ and $X_m$ in parallel.

**The figure** shows this transformer. The orange $i_c$ is in phase with the voltage. The violet $i_m$ has its narrow peaks where the voltage crosses zero, that is at the peak of the flux. The red sum is no longer symmetrical about its peak, which is the typical shape on the oscilloscope. The peak is 0.95 A, almost twice the rms value; for a sine it would be 1.41 times. The shape of $i_m$ is a model of the saturation (a flux term plus its seventh power), scaled to 0.48 A rms, and $i_c$ is taken as a sine.

## 28. Try it: Core-loss and Magnetizing Current
The page now uses the model with hysteresis. The point moves around the B-H loop, and the total current is split into $i_c$ and $i_m$. The peak of the total current no longer coincides with the peak of the flux; the current is a little earlier.

Change the frequency and the voltage together, so that $V/f$ stays constant. The loop keeps its size, but it is run through more often, so the power rises. Then switch back to the linear model: the loop closes to a line and $i_c$ disappears.
## 29. Three-Phase Inductors
A three-phase inductor has one winding on each of three limbs, and an air gap in every limb. It is used as a line reactor in front of rectifiers and motor drives, and in filters.

**All three phases.** Follow the green arrows. The three currents add up to zero at every moment, so the three fluxes do the same. What goes up in one limb comes down in the other two. A single-phase inductor needs a return path for its flux. Here every limb is the return path of the others, and one core with three limbs replaces three complete cores.

**Phase a only.** Now the flux of limb a has to return through limbs b and c, half in each. It passes through their windings downwards. The mutual inductance is therefore negative: $L_s = 3.02$ mH and $M = -1.51$ mH for a gap of 2 mm. In limb a there is only two thirds of the flux that balanced currents would give.

**Air gap.** Twice the gap means twice the reluctance, half the flux and half the inductance. The iron is taken as ideal, so only the gap counts.

## 30. Three-Phase Inductors: Inductance per Phase
**The figure** is the magnetic circuit of the core. Every limb has its MMF $Ni$ and the reluctance of its gap, $\mathcal{R}_g = g/(\mu_0A)$. The yokes are ideal iron, so each of them is one node. $\mathcal{F}$ is the magnetic potential between the two yokes.

The fluxes must add up to zero in the yoke, $\sum (Ni_k - \mathcal{F})/\mathcal{R}_g = 0$. This gives $\mathcal{F}$ as the mean of the three MMFs.

**Click 1.** Put $\mathcal{F}$ into the flux linkage of phase a and sort by currents. The factor of $i_a$ is the self inductance $L_s$, the factor of the other two is the mutual inductance $M$. It is negative because the flux of one limb returns through the others.

**Click 2.** With balanced currents $\mathcal{F} = 0$. The two other currents together are $-i_a$, and phase a behaves like a single inductor $L_s - M$. Because $M$ is negative, this is more than $L_s$: $\frac23 + \frac13 = 1$. One phase is enough for the calculation, with $N^2/\mathcal{R}_g$ as if the other limbs were not there.

**Click 3.** $\mathcal{R}_g = 0.002/(4\pi\cdot10^{-7}\cdot 0.002) = 796$ kA/Wb and $L = 60^2/796\,000 = 4.52$ mH. The flux density $B = \mu_0 N \hat{i}/g = 0.75$ T is far below saturation.

If the same current flows in all three phases, $\lambda_a = (L_s + 2M)\,i = 0$. This core has almost no inductance for a common-mode current, only leakage. A common-mode choke needs a closed return path.
