## 2. Review: Losses in Magnetic Circuits
The loop shows $B$ lagging behind $H$. Its area is the energy that one cubic metre of iron loses in one cycle. The power is this area times the frequency, so hysteresis loss is proportional to $f$ at constant peak flux density.

For a transformer choose a steel with a narrow loop, that is with a small coercivity (point c close to the origin).

## 3. Losses in Magnetic Circuits
The induction hob uses the second kind of loss. A coil below the glass carries a current of some tens of kilohertz. Its field induces eddy currents in the bottom of the pan, and the pan heats itself. The ice on the same surface stays frozen, because ice does not conduct.

The induced voltage is proportional to $f$, and the loss to the voltage squared: $P_e \propto f^2B^2$. In a transformer the same effect heats the core, where nobody wants it.

## 4. Eddy Current Losses
Sometimes the loss is the purpose.

**Click 1.** An elliptical trainer turns a metal disc or a flywheel past magnets. The motion induces currents in the metal, and by Lenz's law they brake it. To change the resistance, the machine moves the magnets closer or further away, or changes the current of an electromagnet. Nothing touches, so nothing wears out. All the work of the user ends up as heat in the disc.

## 5. Eddy Current Losses
Two pendulums swing through the gap of a magnet.

**Click 1.** In (a) the plate is solid. When it enters the field, large current loops form, and the force on them brakes the plate, so it stops after a short way. In (b) the plate has slots. They cut the paths of the current, only small loops remain, and the plate swings through almost freely with the velocity $\mathbf{v}$.

The current in (a) turns so that its own field opposes the field of the magnet while the plate enters. When it leaves, the current reverses. The force is against the motion both times. This is the hint for the core: cut the path of the current.

## 6. Eddy Current Losses
**Click 1.** All three blocks are a piece of the same core. The flux runs along the block and comes out of the front face. While $B$ rises, the eddy current flows clockwise and opposes the change.

In the solid core one large loop encloses much flux and has a wide path. Cut the core into sheets that are insulated from each other, and each loop encloses less flux in a narrow path.

Count it for $n$ sheets. The flux and the voltage per loop fall to $1/n$. The path is about as long as before, but $n$ times narrower, so its resistance is $n$ times higher. The power per sheet is $V^2/R$, that is $1/n^3$, and there are $n$ sheets: in total $1/n^2$. The bars show this: 3 sheets leave 11 % of the loss, 12 sheets 0.7 %.

The sheets lie parallel to the flux. Sheets across the flux would be useless for the current and would add many small gaps.

## 7. Laminated core, live
The core has a section of 40 × 40 mm. The blue symbols show the flux through the page, the red points the moving charge.

- While $B$ comes out of the page and grows, the current turns clockwise, against the change. At the peak of $B$ the current is zero.
- Use 2 sheets: the loss falls to 41 %. With 4 sheets it is 12.5 %, with 10 sheets 2.2 %. For thin sheets it follows $1/n^2$; for a solid block it is a little better than the formula, since the loops must also close at the ends.
- Double the frequency: the loss is four times as large.

The calculation neglects the skin effect, so the numbers for the thick blocks are only a comparison. Real sheets have 0.23 to 0.35 mm, more than 100 of them in this core.

## 8. Practical Transformers
What the ideal model left out:

- **Click 1.** Losses in the copper, which depend on the load current, and in the core, which depend on the voltage.
- **Click 2.** Leakage flux: some lines link only one winding.
- **Click 3.** Magnetizing current: a real core needs some MMF.
- **Click 4.** Hysteresis: the loop costs energy and distorts the current.

Each of these becomes one element in the equivalent circuit. Remember which ones carry the load current: these belong in series. The others depend on the flux, thus on the voltage, and belong in parallel.

Each click adds its picture: the constant core loss with the copper loss on top, the violet lines that link only one winding, the peaked current of an iron core at a sinusoidal voltage, and the loop.

## 9. Realistic Equivalent Circuit of a Transformer
**Click 1.** The transformer is on the left, its circuit on the right. One colour means the same effect in both. The black part in the middle of the circuit is still the ideal transformer. Around it are the imperfections.

- **Orange, $R_P$ and $R_S$:** the copper of the windings has a resistance and gets hot.
- **Purple, $X_P$ and $X_S$:** a part of the flux closes through the air around one winding only. It does not reach the other winding and acts like a coil in series.
- **Brown, $R_C$:** the iron gets hot by hysteresis and eddy currents.
- **Green, $X_M$:** the core needs a current to carry the main flux.

**Move the load.** The series elements $R$ and $X$ carry the load current. Their loss and their voltage drop grow with the load. The parallel elements $R_C$ and $X_M$ see the voltage, which hardly changes. They carry the no-load current whether or not a load is connected.

The elements $R_C$ and $X_M$ connect to the induced voltage behind $R_P$ and $X_P$, not to $V_P$, because the core sees the induced voltage. The numbers are for 2300/230 V and 11.5 kVA with a load at 0.8 lagging. The values of the secondary are referred to the 2300 V side.

## 10. Winding Resistances: (R_1, R_2) or (R_p, R_s)
The windings are long copper wires, so they have a resistance $R = \rho l/A$ and lose $I^2R$.

**Click 1.** In a step-down transformer the primary is larger. It has more turns, so a longer wire, and it carries less current, so a thinner wire. Both increase the resistance. With equal copper losses on both sides, $I_1^2R_1 = I_2^2R_2$, so $R_1 = a^2R_2$. For $a = 10$ the primary resistance is about 100 times the secondary one. Referred to the same side the two are about equal.

**Click 2.** Copper loss follows the square of the load. At half load it is a quarter.

**Click 3.** An overload of 20 % means 44 % more heat in the copper. The insulation ages faster, the oil may boil and burn.

## 11. Winding Resistances: Which One Is Larger?
The answer to the question of the last slide: in a step-down transformer $R_1$ is larger, by the factor $a^2$.

**The figure** is a section through both windings for $a = 10$. The total copper area is the same on both sides, only divided differently.

**Click 1.** Assume the same current density and the same length per turn in both windings. The primary wire is $a$ times longer, and it is $a$ times thinner in area, because it carries $a$ times less current.

**Click 2.** Two factors of $a$ give $a^2$. This is also the factor for referring an impedance, so $R_2'$ is equal to $R_1$. Without any data, a good first guess is that each side has half of $R_{eq}$. The same guess is usual for the leakage reactances.

**Click 3.** A transformer for 1 kVA. Both windings lose about the same power, 11 W, although one resistance is 100 times the other. In a real design the outer winding has longer turns, so the two values differ a little.

## 12. Leakage Flux
**Click 1.** The blue lines are the main flux, which links both windings. The green lines leave the core and close through the air next to their own winding. They link only one of the coils, so they do not take part in the transformer action.

This flux induces a voltage in its own winding, proportional to the current of this winding. That is the behaviour of an inductor in series, $X_{leakage} = \omega L_{leakage}$. Most of the path is air. The reluctance is therefore constant, the leakage inductance is linear, and it does not saturate.

Leakage causes a voltage drop, but it is not only bad: it limits the current in a short circuit.

## 13. How to minimize leakage flux?
**Click 1.** The best transformer is not the one with a coil on each limb, as in the drawing of the last slide. In practice the windings lie on top of each other around the same limb. The photo is cut open and shows it: the laminated core in the middle, the primary with many turns next to it, the secondary with few turns outside.

The leakage flux runs in the space between and inside the windings. A thinner space means less leakage. One can go further and divide the windings into sections, primary, secondary, primary, but each boundary needs insulation, which costs space and money.

## 14. How to minimize leakage flux?: Two Arrangements
Both cores and both pairs of windings are the same, and so are the ampere-turns. The two windings carry equal and opposite MMFs, as in a short circuit, so the main flux is zero and only the leakage flux remains. The number of lines between two points is a measure of the flux, on the same scale in both pictures.

On the left each winding sits on its own limb. The two MMFs push the flux out of the core, and it returns through all the air around. On the right the windings lie on top of each other. Only the narrow space between them sees both MMFs unbalanced, so only there the field is strong.

The leakage inductance, calculated from the energy of the field, falls to 19 %. The field is solved in two dimensions, for a very deep core. The exact number depends on the dimensions, but the ratio is typical.

## 15. Leakage Reactance: From the Dimensions
The figure shows one side of the window with the two windings on top of each other. $h$ is the height of the windings, $b_1$ and $b_2$ their thickness and $s$ the insulation between them. The core has $\mu \to \infty$, so all the MMF is used in the window.

**Click 1.** Take a path that goes up through the window at the position $x$ and returns in the iron. The enclosed current grows through the first winding, is constant in the space $s$, and falls back to zero in the second, since $N_1I_1 = N_2I_2$ with opposite sign.

**Click 2.** The energy of this field is the energy of the leakage inductance, with everything referred to the primary. The volume is $l_{turn}\,h$ times the thickness. In the space $s$ the field is constant. In the windings $H$ is a triangle, and the mean of its square is one third.

**Click 3.** Compare the two sides and multiply by $2\pi f$. $X_{eq}$ is the total leakage reactance $X_1 + X_2'$. The formula gives only the sum. The division between the windings is an assumption, usually one half each.

**Click 4.** $L = 4\pi10^{-7}\cdot300^2\cdot\frac{0.3}{0.06}\cdot8.67\ \text{mm} = 4.9$ mH, so $X = 1.54$ Ω. The rated impedance is $230^2/1000 = 52.9$ Ω.

Read the design rules from the formula: tall and thin windings, little space between them, few turns. High voltage needs a large $s$, which is why large transformers have more leakage, 10 % and above. The formula assumes straight field lines. Real lines bend at the ends, and the true value is some percent smaller.

## 16. Magnetizing Flux
**Click 1.** The main flux needs an MMF, $N_1i_m = \Phi\mathcal{R}$, because the permeability of the iron is large but not infinite. The current $i_m$ flows also without a load.

Seen from the source the unloaded transformer is a coil on a core with $L_m = N_1^2/\mathcal{R}$, so $X_m = \omega L_m$ in parallel. A good core has a small $\mathcal{R}$, a large $X_m$ and a small magnetizing current, a few percent of the rated current or less.

$X_m$ is large and nonlinear, the leakage reactance small and linear. Do not exchange them: $X_m$ is parallel, $X_{leakage}$ in series.

## 17. Core Losses
Hysteresis loss is the loop area times volume times frequency. In normal operation both the voltage and the frequency of the grid are constant, so the flux and the loop are constant too. The loss is the same at no load and at full load, day and night.

This matters for a distribution transformer, which is connected all year but fully loaded for a few hours a day. A core with low loss saves more energy there than a little more copper.

## 18. Core Losses
A metal sheet moves to the right under the north pole of a magnet. The field points down. Under the pole the induced voltage $\vec v\times\vec B$ drives current towards the back of the sheet, and it returns on both sides, so two loops form.

The loops follow Lenz's law. On the left, where the sheet enters, the flux grows, and the green arrow of the eddy field points up, against $B$. On the right, where it leaves, the flux falls, and the eddy field points down to keep it. Both make a force against the motion.

In the core of a transformer nothing moves, but $B$ changes in time and drives the same currents. With the voltage squared the loss is proportional to $f^2$.

## 19. How to minimize eddy current loss?
**Click 1.** The photo shows a core made of thin steel strip. The strip is bent into nested loops, so that the flux always runs along the sheet and never has to cross from one to the next. Each layer has a very thin insulating coating.

Electrical steel contains a few percent of silicon, which raises its resistivity. More would be better for the losses, but it makes the sheet too brittle to roll and cut.

## 20. How to minimize eddy current loss?
There are two ways to put iron and copper together.

- **Core type:** the iron is one ring, and the windings sit on both limbs. The same flux $\Phi$ runs through the whole ring.
- **Shell type:** the windings sit on the centre limb, and the iron surrounds them. The flux of the centre limb divides into $\Phi/2$ on each side, so the outer limbs need only half the width.

In both, each winding block contains a high-voltage (HV) and a low-voltage (LV) part side by side, to keep the leakage small.

On the right you see how a stack is made: single stamped sheets, an E-shaped and an I-shaped part, are put together layer by layer.

## 21. Excitation Current
The excitation current is what flows at no load. It has two parts, 90° apart:

$$I_e = \sqrt{I_c^2 + I_m^2}$$

$I_c$ is in phase with the voltage and covers the hysteresis and eddy losses. $I_m$ is 90° behind and makes the flux.

Example: a 230 V transformer takes 0.40 A and 23 W at no load. $I_c = 23/230 = 0.10$ A, $I_m = \sqrt{0.40^2-0.10^2} = 0.39$ A. Then $R_c = 230/0.10 = 2300$ Ω and $X_m = 230/0.387 = 594$ Ω. The no-load test of the next lecture does exactly this.

**The figure** shows the two branches and, with **click 1**, the phasors of the example to scale. The current lags the voltage by 76°, so the power factor at no load is only 0.25. A lightly loaded transformer draws mostly reactive power.

## 22. Inrush Current
You switch on an unloaded transformer, and sometimes the fuse blows. The transformer is not defective.

**Click 1.** The flux is the integral of the voltage. In the steady state it swings between $-\Phi_{max}$ and $+\Phi_{max}$. But at the moment of switching the flux cannot jump; it starts at what is left in the core. If $v = 0$ at that moment, the whole positive half-wave pushes the flux in one direction.

**Click 2.** After half a period the flux wants to reach twice the normal peak, plus the residual flux. Cores are designed close to saturation, so this is far beyond the knee.

**Click 3.** The simulation is a 230 V, 1 kVA transformer: 300 turns, 25 cm², $B_{max} = 1.38$ T, a residual flux density of 0.6 T, and 1.5 Ω for the winding and the line. The iron saturates at about 1.6 T; the winding in air keeps an inductance of 2.3 mH. The voltage drop over the resistance keeps the flux density at 2.2 T instead of the ideal 3.4 T. The current still reaches 159 A. The rated peak is 6.1 A.

The current flows in one direction only, in short pulses. Its drop over the resistance is therefore not balanced, and it pulls the flux back to the middle. After 100 ms the peaks are down to 5 A. Large transformers have relatively less resistance, and there it takes seconds.

The green curve is the other extreme: switched at the peak of the voltage, without residual flux. The flux starts at the right point of its sine, and nothing happens.

**Remedies:** a slow fuse, a series resistor that is bridged after a moment, or switching at the voltage peak. Protection relays recognize the inrush by its second harmonic.

## 23. Realistic Equivalent Circuit of a Transformer
Go through the series part.

- $V_p$, $I_p$ are measured at the primary terminals, $V_s$, $I_s$ at the secondary.
- **Click 1.** $R_p$ and $R_s$ are the resistances of the two windings. They are the place of the copper loss.
- **Click 2.** $X_p$ and $X_s$ stand for the leakage flux of each winding. They take no real power.

Kirchhoff's law on the primary: $V_p = E_p + I_p(R_p + jX_p)$, on the secondary: $E_s = V_s + I_s(R_s + jX_s)$. So under a normal inductive load $V_s$ is a little less than the turns ratio promises.

## 24. Realistic Equivalent Circuit of a Transformer
The parallel part and the ideal transformer.

- $R_c$ does not exist as a component. It is a resistor chosen so that $E_p^2/R_c$ equals the core loss.
- **Click 1.** $X_m$ represents the current needed to magnetize the core. The integral $\oint H\,dl$ is the MMF, and in real iron it is not zero.
- **Click 2.** $E_p$ and $E_s$ are the voltages induced by the common flux. Only between these two does the exact ratio $E_p/E_s = N_p/N_s$ hold. Between the terminals it is an approximation.

And $I_p$ is the sum of two currents: $I_0$ for the core and $I_s/a$ for the load.

## 25. There are a few ways to make analyze easier
The full circuit has two loops coupled by an ideal transformer. That is not difficult, but it is long for hand calculation.

**Click 1.** The first step costs no accuracy at all: move the secondary impedances through the ideal transformer to the primary side. The two steps after that are approximations, and we should know each time what we neglect.

## 26. Transfer Secondary Parameters to the Primary Side
An impedance on the secondary looks $(N_p/N_s)^2$ times as large from the primary. After the move $R_s$ and $X_s$ stand on the left of the ideal transformer. The voltages and currents at all terminals are the same as before.

Why the square? Going to the primary, the voltage is multiplied by $a$ and the current divided by $a$, so their ratio is multiplied by $a^2$. Example: $R_s = 0.02$ Ω with $a = 10$ becomes 2 Ω.

## 27. Transfer Secondary Parameters to the Primary Side
Now nothing stands between the ideal transformer and the terminals. So we can remove it and write the referred values instead:

$$V_s' = \frac{N_p}{N_s}V_s, \qquad I_s' = \frac{N_s}{N_p}I_s$$

The load must be moved too: $Z_L' = a^2Z_L$. What remains is an ordinary circuit. At the end go back to the real values, $V_s = V_s'/a$ and $I_s = aI_s'$. To forget this last step is a common mistake.

## 28. Simplification#2
**Click 1.** The parallel branch sits in the middle of the series elements, and this makes the circuit a T with two loops. If we could move it to the left end, $R_p$, $X_p$ and the secondary elements would be directly in series.

Is this allowed? Look at what the branch sees now, $E_p$, and what it would see at the terminals, $V_p$. The next slide answers.

## 29. Simplification#2
The branch is now connected directly to the source. Its current is calculated with $V_p$ instead of $E_p$. The difference is the drop over $R_p$ and $X_p$, a few percent of the voltage at full load.

The second error is that $I_0$ no longer flows through $R_p$ and $X_p$. Since $I_0$ is a few percent of the rated current, a few percent of a small drop is lost. For power transformers the total error is negligible. For very small transformers, where $I_0$ is large, keep the exact circuit.

The gain: $I_0$ depends only on the source voltage and can be calculated separately from the load current.

## 30. Simplification
**Click 1.** Both steps together: the secondary elements are referred to the primary, and the parallel branch is at the source. Four elements are now in one line and carry the same current $I_s'$. Resistances may be added to resistances and reactances to reactances.

## 31. Combine Primary and Secondary Series Impedances
$$R_{eq} = R_1 + a^2R_2, \qquad X_{eq} = X_1 + a^2X_2$$

Example with $a = 10$: $R_1 = 2$ Ω, $X_1 = 6$ Ω, $R_2 = 0.02$ Ω, $X_2 = 0.06$ Ω give $R_{eq} = 4$ Ω and $X_{eq} = 12$ Ω.

With a load current of 5 A on the primary side the copper loss is $5^2\cdot4 = 100$ W, all in one term. The short-circuit test measures exactly these two values, and it cannot separate the primary part from the secondary part. This circuit is the one you will use most.

## 32. Even More Simplification
**Click 1.** If only the voltage drop under load is of interest, leave out the parallel branch. $I_c + I_m$ is small compared with the rated current, so $I_p \approx I_s'$.

Then the transformer is a series impedance, and

$$V_p = V_s' + I_s'(R_{eq} + jX_{eq})$$

Do not use this circuit for the efficiency or at light load. There the core loss is an important part of the total, and at no load the circuit would predict zero input power.

## 33. How Good Are the Simplifications?
The same transformer is calculated with four circuits: $R_1 = 2$ Ω, $X_1 = 6$ Ω, $R_2 = 0.02$ Ω, $X_2 = 0.06$ Ω, $a = 10$, $R_c = 66$ kΩ (80 W of core loss) and $X_m = 15.3$ kΩ (3 % magnetizing current). On the 2300 V side $R_2$ and $X_2$ become 2 Ω and 6 Ω. The start values are full load, 11.5 kVA at 230 V, with a power factor of 0.8 lagging.

Choose the circuit with the buttons. The large picture shows which part moves or disappears, and the parts that make heat glow. The bars compare all four circuits. The dashed line is the exact value, and red numbers are clearly wrong.

**Branch moved.** The voltage changes by 0.1 V and the losses by less than one watt. For a power transformer you may always do it. Now $R_{eq}$ and $X_{eq}$ can be written as one pair.

**No branch.** The voltage is still right, but the 80 W of the core are missing. The calculated efficiency is 98.9 % instead of 98.0 %. Reduce the load: the core loss stays, so the error of the efficiency grows.

**Only $X_{eq}$.** The voltage drop is a third smaller, 3.6 V instead of 5.2 V, and there are no losses at all. This transformer is too small for the last step: its $X_{eq}/R_{eq}$ is only 3. The next slides show where the step is allowed.

**Power factor.** With a leading load the voltage drop becomes negative: the secondary voltage is higher than 230 V.

The rule: choose the circuit by the question. Voltage under load needs $R_{eq}$ and $X_{eq}$, efficiency needs the core loss as well.

## 34. For Large Transformers (>100 kVA)
In large units the copper resistance is a small part of the impedance. The loss per kVA falls with size, while the leakage reactance per kVA stays about the same or grows, since higher voltages need more space between the windings.

**Click 1.** So $R_{eq}$ is several times smaller than $X_{eq}$, and in $Z = \sqrt{R^2+X^2}$ it hardly counts. With $X/R = 10$, neglecting $R$ changes $|Z|$ by 0.5 %.

The 100 kVA are a rough limit. The efficiency of a unit of this size is near 99 %, and only much larger ones reach 99.5 % and more.

## 35. For Large Transformers (>100 kVA)
One reactance is all that remains. This is the model of a transformer in studies of the power grid, for load flow and short-circuit currents.

Example: a reactance of 0.10 per unit. If the secondary terminals are short-circuited at rated voltage, the current is $1/0.10 = 10$ times the rated value. And the active power that passes through follows $P = V_1V_2'\sin\delta/X_{eq}$, a formula you will meet again with synchronous machines.

The model cannot say anything about losses. For heating and efficiency take $R_{eq}$ and $R_c$ back.
