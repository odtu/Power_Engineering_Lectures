## 2. Electric Plugs & Sockets
A household socket has two power contacts and a protective earth, so it gives a **single phase**: line and neutral. The picture is type F, used in Turkey and in much of Europe, for 16 A and 230 V, about 3.7 kW.

The earth clips touch before the pins do. The plug is not polarised: you can turn it around, so an appliance may not assume which pin is the line. The link explains why some countries chose other voltages and 60 Hz: history, not physics.

## 3. Electric Plugs & Sockets
Every country built its first networks before there was an international standard, and a plug is hard to change once millions of houses use it. The shapes differ, but the job is the same: line, neutral and, in most types, earth.

An adapter changes only the shape. It does not change the voltage or the frequency, so read the label of the appliance before you use it abroad.

## 4. Electric Plugs & Sockets
The cartoon is about how standards multiply: an attempt to replace fourteen competing standards creates the fifteenth. The plug types of the previous slide are the best example. The charging connectors for electric vehicles, a few slides later, repeat the story.

## 5. Introduction to Three Phase
This plug has five pins: three lines, neutral and earth. It is a three-phase plug. The red colour stands for the 400 V level; blue plugs of the same family are for 230 V single phase.

Three-phase power appears wherever single phase is too weak. With 32 A at 400 V the connection can deliver $\sqrt3 \cdot 400 \cdot 32 = 22$ kW, against 3.7 kW from a household socket.

## 6. Introduction to Three Phase
The pins are L1, L2, L3, neutral and earth. The earth pin is thicker and longer, so it connects first and separates last. The plug fits in only one position.

Order matters: if L1 and L2 are exchanged, a three-phase motor turns the other way. The arrows use the old wire colours, red, yellow and blue for the lines and black for the neutral; the next slides compare them with the new ones. The neutral is needed when single-phase loads are also connected. A motor alone does not need it, so four-pin versions exist.

## 7. Industrial Electric Plugs
IEC 60309 makes a wrong connection mechanically impossible. The colour gives the voltage, the diameter grows with the current, and the position of the earth pin relative to the key is different for each voltage. "6h" means that the earth pin is at six o'clock.

From left to right: three pins for one phase with 16 A, four pins for three phases without neutral, five pins with neutral for 16 A, and five pins for 32 A.

## 8. Expired 3-Phase Color Code (Before 2011)
This is the old code: red, yellow and blue for the three lines, black for the neutral, green-and-yellow for earth. You still find it in older buildings.

The danger is the overlap with the new code. **Black** was the neutral and is now a line. **Blue** was a line and is now the neutral. Never trust the colour in an old installation; measure first.

## 9. New 3-Phase Color Code (Since 2011)
The code in use now: brown, black and grey for the lines L1, L2 and L3, blue for the neutral, green-and-yellow for the protective earth. A single-phase cable has brown, blue and green-and-yellow.

Green-and-yellow is never used for anything but the protective conductor. In an installation where old and new cables meet, both ends must be marked.

## 10. Electric Vehicle Chargers
The upper row is for AC charging, the lower for DC. Read the pins.

- **Type 1** has two power contacts and earth: single phase only. **Type 2**, used in Europe, has L1, L2, L3, neutral and earth: three phases. Both have two small signal pins, one that detects the plug and one that tells the car the allowed current.
- With AC the charger, a rectifier, is **inside the car**, so its size limits the power.
- With DC the rectifier is in the station and feeds the battery directly. CCS adds two large DC pins below the AC connector.

The Tesla connector uses the same two large pins for AC and DC.

## 11. CCS: Combined Charging System
CCS joins AC and DC charging in one socket on the car. The upper part is the normal AC connector: Type 2 in Europe, Type 1 in North America. The two large contacts below carry the direct current for fast charging.

During DC charging the AC line pins are not used, but earth and the two signal pins are. The car and the station talk through these pins, and the station gives the voltage and current that the battery asks for.

## 12. Introduction to Three Phase
Ports, ships and offshore plants need plugs for megawatts. The connector is a machine by itself: it needs a crane or a guiding frame, seals against sea water, and contacts for the three phases. The number to look for is always three, or a multiple of it.

## 13. Introduction to Three Phase
Here the two halves are joined. A connection like this links a cable from the shore with a generator or a platform at sea. Water must stay out for many years, so the contacts are sealed and often filled with an insulating fluid.

## 14. Introduction to Three Phase
Count the conductors on a tower: three, or six when it carries two circuits, one on each side. The thin wires at the top are not phases. They are earth wires that catch lightning.

There is no neutral conductor. In a balanced system its current would be zero, as we will see in a moment.

## 15. Introduction to Three Phase
The three conductors hang on long insulator strings, one for each phase. The length of a string tells you the voltage: more discs mean more kilovolts. The distances between the phases also grow with the voltage, because the air is the insulation there.

The lines are made of aluminium around a steel core: aluminium conducts, steel carries the weight.

## 16. WHY 3 PHASE? (but not 2 or 5?)
Three is the smallest number of phases with all the good properties together: constant total power, currents that add up to zero, and a rotating field.

- **One phase:** the power pulsates, and there is no rotating field.
- **Two phases, 90° apart:** power is constant and the field rotates, but the currents do not add up to zero. The return wire carries $\sqrt2$ times the phase current.
- **Five or more:** everything works, but each phase needs its own wire, breaker and winding, and the gain is small.

## 17. WHY 3 PHASE? (but not 2 or 5?)
Three equal sinusoids, each 120° after the one before. Phase 1 peaks at 90°, phase 2 at 210°, phase 3 at 330°.

Take any vertical line and add the three values: the sum is zero. At 90°, for example, $1 - 0.5 - 0.5 = 0$. At 120° the values are 0.87, 0 and $-0.87$. So at every instant the current of one phase returns through the other two.

## 18. WHY 3-PHASE?
The figure compares lines with one, two, three and five phases. All carry the same power over the same distance with the same loss, and the largest voltage between two wires is the same.

**Click 1.** Copper. With one phase two thick wires are needed. With three phases three thinner ones are enough, 75 % of the material. More phases do not help: with five the neighbouring wires are closer in voltage, and 90 % is needed. The next slide derives the 75 %.

**Click 2.** The power of one phase pulsates between zero and a maximum at 100 Hz. With two or more phases that are shifted equally, the pulsations cancel and the total is constant: for three phases $p(t) = 3VI\cos\theta$. A motor therefore has a smooth torque. The graph is drawn for a resistive load.

**Click 3.** Coils placed around a machine and fed with shifted currents make a magnetic field that rotates. One phase cannot do this. It is the basis of all large AC machines.

So three is the smallest number with all advantages: constant power, a rotating field and the least copper. Two phases also give constant power and a rotating field, but they need four wires and save no copper.

## 19. WHY 3-PHASE? Less Conductor Material
The comparison is only fair if both lines do the same job: the same power $P$, the same voltage $V$ between the wires, the same length and the same loss.

**Click 1.** The three-phase line has $P = \sqrt3\,V I_3$, so its current is smaller by $\sqrt3$. The factor $\sqrt3$ is explained later in this lecture.

**Click 2.** The loss is $I^2 R$ for each wire, two wires on the left side of the equation, three on the right. With $I_3^2 = I_1^2/3$ the factor 3 cancels. Equal loss then needs only half the cross-section.

**Click 3.** Three wires with half the area are $1.5A$, against $2A$ for the single phase. The circles have areas in the right proportion. Three quarters of the copper do the same work.

Assumptions: power factor 1 for both, or the same power factor, and no neutral wire in the balanced three-phase line. Compared with three separate single-phase circuits at the phase voltage the saving is larger: three of the six wires disappear, with the same wire size, and the loss is also halved.

## 20. Rotating MMF, live
The ring is the stator of a machine with three coils, $a$-$a'$, $b$-$b'$ and $c$-$c'$. A dot means current out of the page, a cross current into it. Each coil makes an MMF along its own axis only, and it changes sign with the current.

The black arrow is the sum of the three. Its length stays at $\tfrac32$ of the maximum of one phase, and it turns once per period. Nothing moves mechanically, yet the field rotates.

Change the phase order from a b c to a c b. The field turns the other way, which is how you reverse a motor. EE362 explains the mathematics.

## 21. Voltages & Currents
The voltages have the same amplitude and frequency. $V_b$ reaches its peak a third of a period after $V_a$, and $V_c$ another third later. $2\pi/3$ of $\omega t$ is 120°, and at 50 Hz that is 6.67 ms.

$-4\pi/3$ is the same angle as $+2\pi/3$, so you may also say that $V_c$ leads $V_a$ by 120°.

Look at any vertical line in the graph: the three values add up to zero. At the peak of $V_a$ the other two are both at $-V_{max}/2$.

$V_{max}$ belongs to the time function. The phasor of $V_a$ has the length $V_{max}/\sqrt2$, the purple line. For the grid these are 325 V and 230 V.

## 22. Voltages & Currents
The three phasors have equal lengths and are 120° apart. They rotate anticlockwise together. Stand at one point and watch them pass: $a$, then $b$, then $c$. That is the positive sequence.

A common mistake is to draw $V_b$ at $+120°$. It lags $V_a$, so it lies at $-120°$. With $V_{an} = 230\angle0°$ V, $V_{bn} = 230\angle{-120°}$ V and $V_{cn} = 230\angle{+120°}$ V.

## 23. 3 Phase Phasors
The three arrows turn together, and the height of each tip draws its curve on the right. The arrow U1 starts at the top, so its curve starts at its maximum. The black and red dots mark the present values.

Stop it in your mind at any moment and add the three heights: the sum is always zero. The arrows never change their angle to each other, so a single still picture of them, the phasor diagram, holds all the information.

## 24. Explore: 3-Phase Waveforms, Phasors & Power
Start with the balanced load. The three phase powers in the lower graph pulsate, and the green total is a straight line. Then try:

- Reduce the load of phase a. The total power starts to pulsate, and a neutral current appears.
- Change the angle $\theta$. The total stays constant, only its value changes.
- Change between star and delta. With the same impedances, delta takes three times the power, 38.4 kW instead of 12.8 kW.
- Under More: show the line voltages in the phasor diagram. They are longer by $\sqrt 3$ and turned by 30°. Or change the sequence to acb and see which phasor follows which.

## 25. Why Is the Total Power Constant?
$V$ and $I$ are the RMS values of one phase. The voltages are the sines of the earlier slide, so $p_a = 2VI\sin\omega t\,\sin(\omega t - \theta)$, and $2\sin a\sin b = \cos(a-b) - \cos(a+b)$ gives the first line. In the last lecture the voltage was a cosine; there the sign of the second term is plus. The average is the same.

**Click 1.** In phase b both the voltage and the current are delayed by 120°. The sum of the two angles is therefore delayed by 240°, in phase c by 480°.

**Click 2.** 480° is the same angle as 120°. So the three cosines of double frequency are also a balanced set, only in the opposite order, and they add up to zero. You can see the order in the graph: $p_b$ peaks before $p_a$.

**Click 4.** Each phase swings between $-0.46$ and 4.14 kW around 1.84 kW. The sum is a straight line at $3 \cdot 230 \cdot 10 \cdot 0.8 = 5.52$ kW. It never goes below zero, although each single phase returns energy for a short time.

For a motor, constant power at constant speed means constant torque. A single-phase motor has a torque that pulsates at 100 Hz, and you can hear it. The result needs a balanced system and sinusoidal waveforms.

## 26. Balanced 3-Phase System
Balanced means equal amplitudes and exactly 120° between the phases, in voltages and in load impedances. Three such phasors placed tip to tail form a closed triangle, so their sum is zero:

$$1 + 1\angle{-120°} + 1\angle{120°} = 1 - \tfrac12 - \tfrac12 = 0$$

**Click 1.** No current flows in the neutral, so it can be thin or absent. In buildings, with many single-phase loads, the balance is never perfect and the neutral stays.

**Click 2.** Exchanging two wires turns abc into acb. In the figure all arrows turn anticlockwise; on the left $b$ passes after $a$, on the right $c$ does. This is the standard way to reverse a motor. Exchanging all three in a circle changes nothing.

## 27. Why the neutral can be left out, live
Start with three separate circuits. The dots are the current: they swing forth and back, and each return wire carries the full current. The black curve on the right is the sum of the three. It is zero at every instant.

Now join the returns into one wire. The dots in it stand still. Remove it, and nothing changes: three wires do the work of six, with half the loss.

Then set the load of phase a to 40 %. With the common return, the neutral carries 60 % of the rated current, and all loads keep their voltage. Without the neutral the currents must still add up to zero, so the star point moves: phase a gets 125 % of its voltage and the others 90 %. This is why a broken neutral in a building destroys appliances.

## 28. How to measure voltage & currents?
The generator on the left and the load on the right are both connected in star. The dots show the current in the three lines. They do not all move the same way: at each moment the current that goes out in one or two lines comes back in the others. No return wire is needed.

The drawing shows where you can measure: the voltage between two lines, the voltage from a line to the star point, and the current in a line.

## 29. How to measure voltage & currents?
Read the arrows carefully: the head is the point with the **first** index, the $+$ side. $v_{an}$, $v_{bn}$ and $v_{cn}$ go from the neutral to a line: these are the **phase** voltages. $v_{ab}$, $v_{bc}$ and $v_{ac}$ connect two lines: these are the **line** voltages.

In a star connection the line current $i_a$ is the same as the current in the source $v_a$ and in the load $Z$. The dashed line joins the two star points. In a balanced system both have the same potential, so it makes no difference whether a wire is there.

The usual triple is $v_{ab}, v_{bc}, v_{ca}$. The drawing has $v_{ac}$, which is $-v_{ca}$.

## 30. How to measure voltage & currents?
Go from $b$ to $a$ through the neutral and add the voltages: $V_{ab} = V_{an} - V_{bn}$. The indices help, because the $n$ in the middle drops out.

**Click 1.** Put in the numbers:

$$V\angle0° - V\angle{-120°} = V\left(1 + \tfrac12 + j\tfrac{\sqrt3}{2}\right) = \sqrt3\,V\angle30°$$

The line voltage is $\sqrt3$ times larger and leads by 30°. The other two follow with $-120°$ and $+120°$. For the sequence acb the angle would be $-30°$.

## 31. Where do √3 and 30° come from?
The line voltage is measured between two wires: $V_{ab} = V_{an} - V_{bn}$. To subtract $V_{bn}$, turn it around and put it at the tip of $V_{an}$. The black arrow closes the triangle.

The triangle has two sides of length $V$ with 120° between them. The other two angles are therefore 30° each. The dashed line cuts it into two equal halves. Half of $V_{ab}$ is $V\cos 30° = \tfrac{\sqrt3}{2}V$, so $|V_{ab}| = \sqrt3\,V$: 230 V give 398 V. The angle at the origin is the phase shift, 30°.

The waveforms show the same thing in time. The two grey bars at the cursor have the same length: the distance between $v_{an}$ and $v_{bn}$ is the value of $v_{ab}$. The peak of $v_{ab}$ comes 30°, or 1.67 ms, before that of $v_{an}$.

Choose $\Delta$. The same triangle appears for the currents: the line current is the difference of two phase currents, $\sqrt3$ times larger, and it lags by 30°. Under More you can show all three lines, or the sequence acb. With acb the shift changes its sign.

## 32. What is the Grid Voltage Level?
220 V alone does not say what is meant. By custom it is an RMS value, and for homes it is line to neutral.

**Click 2.** The peak is $220\sqrt2 = 311$ V. **Click 3.** Between two lines there are $220\sqrt3 = 381$ V, which everybody called 380 V.

The two factors have nothing to do with each other: $\sqrt2$ goes from RMS to peak of a sinusoid, $\sqrt3$ goes from phase to line voltage.

## 33. What is the Grid Voltage Level?
230 V is the nominal value. With $\pm10$ % the allowed range is 207 to 253 V. The green band in the figure shows it. The old 220 V and the old 240 V are both inside. So the change needed almost no work on the networks: the transformers stayed as they were, only the name of the voltage changed.

**Click 1.** A grid is synchronous when all its generators run with the same frequency and are locked in phase. Turkey's connection with the European system means that a disturbance in one place is shared by all, and that power can be traded across the border.

## 34. What is the Grid Voltage Level?
Four numbers describe the same socket and its three-phase network:

- 230 V RMS, line to neutral
- $230\sqrt2 = 325$ V peak, line to neutral
- $230\sqrt3 = 398 \approx 400$ V RMS, line to line
- $400\sqrt2 = 566$ V peak, line to line

For three-phase equipment the nameplate gives the **line to line** value. "400 V" on a motor therefore means 400 V between the lines.

The graph shows all four numbers. The line voltage is larger by $\sqrt3$ and peaks 30°, or 1.67 ms, earlier. Calculated from exactly 230 V it has 398 V RMS and 563 V peak; with the rounded 400 V you get 566 V. The insulation between two lines must carry the green peak, not the blue one.

## 35. Star/Wye (Y) & Delta (Delta) Connections
The same three windings can be joined in two ways. **Star:** one end of each goes to a common point, the neutral, and the other ends are the lines R, Y, B. **Delta:** the end of each winding goes to the start of the next, and the lines leave from the three corners.

Delta has no neutral point. R, Y, B are the names from the old colours red, yellow and blue; elsewhere you find a, b, c or L1, L2, L3 or U, V, W.

## 36. Wye(or Star) Connection (Y)
Follow the current from source $V_1$ to the load: it passes the line and one impedance $Z_Y$, so the line current is the phase current. The voltage between two lines spans two phases, which gives $\sqrt3$ and 30°.

Both star points are earthed here, so both have the same potential.

Example: a 400 V system with $Z_Y = 10\ \Omega$ per phase has 231 V on each impedance, and a line current of 23.1 A. A common mistake is to divide 400 V by 10 Ω.

## 37. Delta Connection (Delta)
In delta each winding lies directly between two lines, so it gets the full line voltage. At each corner two phase currents meet, and the line current is their difference. The same geometry as before gives the factor $\sqrt3$; for the sequence abc the line current **lags** the phase current by 30°.

The right drawing repeats the star for comparison: there the voltage has the factor $\sqrt3$ and the current is the same.

Example: 400 V and $Z_\Delta = 30\ \Omega$ give 13.3 A in each branch and 23.1 A in the lines. The line currents are the same as for $Z_Y = 10\ \Omega$ in star.

## 38. Power Relations
Three phases give three times the power of one. To use line values, replace the phase values. **Click 3** shows two loads that take the same current from the same line.

- **Star.** An impedance lies between a line and the star point, so it gets $V_{LL}/\sqrt3 = 231$ V. The line current has no other way than through it: 10 A.
- **Delta.** An impedance lies between two lines, so it gets the full 400 V. At the corner the line current splits into two phase currents. Each is $I_{line}/\sqrt3 = 5.77$ A.

One value has the $\sqrt3$ in the voltage, the other in the current. The product is the same: $3/\sqrt3 = \sqrt3$. So the second formula is right for both. It is the practical one, because line values can be measured without opening the machine. Here $\sqrt3 \cdot 400 \cdot 10 = 6.93$ kVA.

The two loads are not made of the same impedances. For the same line current the delta needs impedances three times as large, 69.3 Ω instead of 23.1 Ω.

## 39. Power Relations
$\theta$ is the angle of the load impedance, the angle between the voltage **across** one phase and the current **through** it. In a star the line voltage is turned by another 30°. If you measure the angle between $V_{ab}$ and $I_a$ and put it into the formula, the result is wrong. The figure shows a star load with PF 0.8: $\theta = 36.9°$, but from $V_{ab}$ to $I_a$ there are 66.9°. The cosine of that angle is 0.39 instead of 0.8, so the power would come out at half its value.

The reactive power is $Q = \sqrt3\,V_{LL} I_{line}\sin\theta$. Example: a motor at 400 V takes 10 A with a power factor of 0.8 lagging. Then $P = 6.93 \cdot 0.8 = 5.54$ kW and $Q = 4.16$ kvar.

## 40. Impedance Transformation
The two circuits are equivalent when they behave the same between any two terminals. For three equal impedances, compare the resistance between N₁ and N₂ with N₃ open:

- Star: $2Z_Y$.
- Delta: $Z_\Delta$ parallel to $2Z_\Delta$, which is $\tfrac23 Z_\Delta$.

Set them equal: $Z_\Delta = 3Z_Y$. For unequal values the general rule for the star is the product of the two neighbours divided by the sum, for example $R_1 = R_b R_c/(R_a + R_b + R_c)$.

A result of this: the same three impedances take three times the power in delta. Star-delta starting of motors uses it.

## 41. Impedance Transformation: Derivation
Two circuits are equivalent when nobody can tell them apart from the terminals. For three equal impedances one measurement is enough, because all pairs of terminals look the same.

**Click 1.** In the star the current passes two impedances. The third one hangs at an open terminal and carries nothing. In the delta the red impedance is in parallel with the two blue ones in series. Set both results equal and the factor 3 follows.

**Click 2.** This is a different question: the impedances stay the same and only the connection changes. In delta each one gets the full line voltage, in star only $1/\sqrt3$ of it. Power goes with the square of the voltage, so the ratio is 3.

**Click 3.** Star: $400^2/10 = 16$ kW in total, 23.1 A in the lines. Delta: $3 \cdot 400^2/10 = 48$ kW, 69.3 A in the lines. The line current also has the ratio 3. Star-delta starting of motors uses this: start in star with a third of the line current, then change to delta. The torque is also only a third during the start.

## 42. Per-Phase Analysis (balanced systems)
In a balanced system the three phases do the same thing, only shifted in time. It is enough to solve one.

Example: 400 V, a delta load with $Z_\Delta = 24 + j18\ \Omega$.

1. $Z_Y = 8 + j6 = 10\angle36.9°\ \Omega$.
2. $V_{an} = 400/\sqrt3 = 231\angle0°$ V, so $I_a = 23.1\angle{-36.9°}$ A.
3. $I_b = 23.1\angle{-156.9°}$ A and $I_c = 23.1\angle83.1°$ A.
4. $P = 3 \cdot 23.1^2 \cdot 8 = 12.8$ kW.

Check with line values: $\sqrt3 \cdot 400 \cdot 23.1 \cdot 0.8 = 12.8$ kW. The two star points may be joined in the drawing even if there is no wire. The method does not work for unbalanced loads.

The figure follows the example. The delta becomes a star with a third of the impedance. The marked branch of the star with its source from line to neutral is the circuit that you solve.

## 43. Short Line Model
The three conductors carry equal currents, 120° apart. As in the per-phase analysis we take one conductor and the neutral. No current flows in the neutral, so it has no voltage drop. This is why only one $R$ and one $X$ appear, not two as in the DC line with its return wire.

**Click 1.** The current heats the metal: that is $R$. It also makes a magnetic field around the conductor. The field alternates and induces a voltage along the wire: that is $X = \omega L$. The value of $L$ depends on the distance between the conductors, and it contains the effect of the other two phases.

**Click 2.** The conductor and the earth form a capacitor. Its current is small on a short line. Longer lines need a model with capacitors at the ends.

**Click 3.** This is Kirchhoff's voltage law. $\mathbf V_S$ and $\mathbf V_R$ are line-to-neutral voltages. $S$ stands for the sending end, $R$ for the receiving end; do not mix it up with the resistance.

**Click 4.** The values per kilometre are typical for a medium voltage overhead line. Multiply by the length. The next slides use this line.

## 44. Voltage Drop of a Line
Start with $\mathbf V_R$ on the horizontal axis. The current lags by $\theta$. The drop $R\mathbf I$ is parallel to the current, and $jX\mathbf I$ is turned by 90° forward from it. Their sum leads from $\mathbf V_R$ to $\mathbf V_S$. The drops are drawn much larger than in a real line.

**Click 1.** We want the difference of the two lengths. The circle carries the length of $\mathbf V_S$ to the horizontal axis. It meets the axis almost below the tip of $\mathbf V_S$, so the horizontal parts of the two drops are a good approximation. They are the two purple arrows.

**Click 2.** Replace $I\cos\theta$ by $P/V_R$ and $I\sin\theta$ by $Q/V_R$. All values belong to one phase. You may also put in the three-phase $P$ and $Q$ and the line-to-line voltage. Then the result is the line-to-line drop.

**Click 3.** $R$ is multiplied by $P$, and $X$ by $Q$. An overhead line of 400 kV has an $X$ about ten times as large as its $R$, so its voltage is controlled with reactive power. In a low voltage cable $R$ is larger than $X$, and there $P$ decides. For a leading load $Q$ is negative, and the voltage at the end can be higher than at the source.

## 45. Voltage Regulation: Example
**Click 1.** The power is the three-phase power and 34.5 kV is a line-to-line voltage, so the formula with $\sqrt3$ gives the line current.

**Click 2.** From here on everything is per phase. $\cos\theta = 0.8$ and $\sin\theta = 0.6$. The two parts of the drop are 0.67 kV from $R$ and 0.88 kV from $X$.

**Click 3.** The exact value contains the part at a right angle too:

$$|V_S| = \sqrt{(19.92 + 1.55)^2 + 0.67^2} = 21.48\ \text{kV}$$

The approximation was wrong by only 10 V. Multiply by $\sqrt3$ to get 37.2 kV.

**Click 4.** Voltage regulation compares the voltage at the load without and with the load, while the source stays the same. Without a load there is no current and no drop, so the load end has $V_S$: $(37.2 - 34.5)/34.5 = 7.8\ \%$. Small is good. The same definition is used for transformers.

**Click 5.** $3 \cdot 209.2^2 \cdot 4 = 525$ kW, and $\eta = 10/10.525 = 95\ \%$.

The figure shows the line voltage along the 20 km. The purple case has a capacitor of 7.5 Mvar at the load, $Q = P\tan\theta = 10 \cdot 0.75$. The line then carries only 167 A. The source needs 35.7 kV, the regulation is 3.5 % and the loss 336 kW.

## 46. Voltage Regulation, live
The page starts with the worked example. The source is held at 37.2 kV. The load of 10 MW with PF 0.8 lagging gets 34.5 kV. The phasors are cut on the left and enlarged, because the drop is small compared with the voltage.

- **Load.** Move it from 0 to 15 MW. The voltage at the load falls, and the loss grows with the square of the current.
- **PF.** At PF 1 the arrow $jX\mathbf I$ stands almost at a right angle to $\mathbf V_R$ and hardly changes its length. The drop comes from $R$ alone. With a leading load the drop is almost zero.
- **Capacitor.** Go back to 0.8 lagging and add 7.5 Mvar. The capacitor delivers the reactive power beside the load, so it does not flow through the line. The current falls from 209 A to 160 A, the loss from 525 kW to 307 kW, and the regulation from 7.8 % to 2.8 %.

Now set the load to zero with the capacitor still connected. The voltage is higher than at the source. Capacitors are therefore switched with the load.

The numbers with the capacitor differ a little from the last slide. There the load voltage was given, here the source voltage is given. In both cases $\%VR = (|V_S| - |V_R|)/|V_R|$. The green band is an example of an allowed range.

## 47. Examples
Solve the three problems yourself before you look at the solutions. Use the same order each time: draw one phase, change delta to star, mark all values as line or phase, use RMS values, calculate the current, then the powers. At the end check that $P^2 + Q^2 = S^2$.
