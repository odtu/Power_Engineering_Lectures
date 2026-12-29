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
**Click 1.** Three separate single-phase circuits need six wires. Joined in a balanced system they need three, for the same power. Compared with one single-phase line of the same voltage between the wires and the same loss, three phases need 75 % of the conductor material.

**Click 2.** The power of one phase pulsates between zero and a maximum at 100 Hz. The three pulsations are 120° apart and cancel, so the total is constant: $p(t) = 3VI\cos\theta$. A three-phase motor therefore has a smooth torque.

**Click 3.** Three coils placed 120° apart make a magnetic field that rotates. This is the basis of all large AC machines.

## 19. Rotating MMF, live
The ring is the stator of a machine with three coils, $a$-$a'$, $b$-$b'$ and $c$-$c'$. A dot means current out of the page, a cross current into it. Each coil makes an MMF along its own axis only, and it changes sign with the current.

The black arrow is the sum of the three. Its length stays at $\tfrac32$ of the maximum of one phase, and it turns once per period. Nothing moves mechanically, yet the field rotates.

Change the phase order from a b c to a c b. The field turns the other way, which is how you reverse a motor. EE362 explains the mathematics.

## 20. Voltages & Currents
The voltages have the same amplitude and frequency. $V_b$ reaches its peak a third of a period after $V_a$, and $V_c$ another third later. At 50 Hz a third of a period is 6.67 ms.

$-4\pi/3$ is the same angle as $+2\pi/3$, so you may also say that $V_c$ leads $V_a$ by 120°.

$V_{max}$ belongs to the time function. The phasor of $V_a$ has the length $V_{max}/\sqrt2$.

## 21. Voltages & Currents
The three phasors have equal lengths and are 120° apart. They rotate anticlockwise together. Stand at one point and watch them pass: $a$, then $b$, then $c$. That is the positive sequence.

A common mistake is to draw $V_b$ at $+120°$. It lags $V_a$, so it lies at $-120°$. With $V_{an} = 230\angle0°$ V, $V_{bn} = 230\angle{-120°}$ V and $V_{cn} = 230\angle{+120°}$ V.

## 22. 3 Phase Phasors
The three arrows turn together, and the height of each tip draws its curve on the right. The arrow U1 starts at the top, so its curve starts at its maximum. The black and red dots mark the present values.

Stop it in your mind at any moment and add the three heights: the sum is always zero. The arrows never change their angle to each other, so a single still picture of them, the phasor diagram, holds all the information.

## 23. Explore: 3-Phase Waveforms, Phasors & Power
Start with the balanced load. The three phase powers in the lower graph pulsate, and the green total is a straight line. Then try:

- Reduce the load of phase a. The total power starts to pulsate, and a neutral current appears.
- Turn on the line voltages. They are longer by $\sqrt 3$ and turned by 30°.
- Change between star and delta. With the same impedances, delta takes three times the power.
- Change the sequence to acb and see which phasor follows which.

## 24. Balanced 3-Phase System
Balanced means equal amplitudes and exactly 120° between the phases, in voltages and in load impedances. Three such phasors placed tip to tail form a closed triangle, so their sum is zero:

$$1 + 1\angle{-120°} + 1\angle{120°} = 1 - \tfrac12 - \tfrac12 = 0$$

**Click 1.** No current flows in the neutral, so it can be thin or absent. In buildings, with many single-phase loads, the balance is never perfect and the neutral stays.

**Click 2.** Exchanging two wires turns abc into acb. This is the standard way to reverse a motor. Exchanging all three in a circle changes nothing.

## 25. Why the neutral can be left out, live
Start with three separate circuits. The dots are the current: they swing forth and back, and each return wire carries the full current. The black curve on the right is the sum of the three. It is zero at every instant.

Now join the returns into one wire. The dots in it stand still. Remove it, and nothing changes: three wires do the work of six, with half the loss.

Then set the load of phase a to 40 %. With the common return, the neutral carries 60 % of the rated current, and all loads keep their voltage. Without the neutral the currents must still add up to zero, so the star point moves: phase a gets 125 % of its voltage and the others 90 %. This is why a broken neutral in a building destroys appliances.

## 26. How to measure voltage & currents?
The generator on the left and the load on the right are both connected in star. The dots show the current in the three lines. They do not all move the same way: at each moment the current that goes out in one or two lines comes back in the others. No return wire is needed.

The drawing shows where you can measure: the voltage between two lines, the voltage from a line to the star point, and the current in a line.

## 27. How to measure voltage & currents?
Read the arrows carefully: the head is the point with the **first** index, the $+$ side. $v_{an}$, $v_{bn}$ and $v_{cn}$ go from the neutral to a line: these are the **phase** voltages. $v_{ab}$, $v_{bc}$ and $v_{ac}$ connect two lines: these are the **line** voltages.

In a star connection the line current $i_a$ is the same as the current in the source $v_a$ and in the load $Z$. The dashed line joins the two star points. In a balanced system both have the same potential, so it makes no difference whether a wire is there.

The usual triple is $v_{ab}, v_{bc}, v_{ca}$. The drawing has $v_{ac}$, which is $-v_{ca}$.

## 28. How to measure voltage & currents?
Go from $b$ to $a$ through the neutral and add the voltages: $V_{ab} = V_{an} - V_{bn}$. The indices help, because the $n$ in the middle drops out.

**Click 1.** Put in the numbers:

$$V\angle0° - V\angle{-120°} = V\left(1 + \tfrac12 + j\tfrac{\sqrt3}{2}\right) = \sqrt3\,V\angle30°$$

The line voltage is $\sqrt3$ times larger and leads by 30°. The other two follow with $-120°$ and $+120°$. For the sequence acb the angle would be $-30°$.

## 29. Where do √3 and 30° come from?
Go through the steps with the buttons. First come the three phase voltages. Then $V_{bn}$ is reversed to get $-V_{bn}$, and added to $V_{an}$. The two arrows have equal length with 60° between them. Half of the sum is the height of an equilateral triangle, $\tfrac{\sqrt3}{2}V$, so the sum is $\sqrt3\,V$, and it lies in the middle, at 30°.

The waveforms show the same thing in time: $v_{ab}$ peaks 30°, or 1.67 ms, earlier than $v_{an}$. The $\Delta$ mode does the same for the currents.

## 30. What is the Grid Voltage Level?
220 V alone does not say what is meant. By custom it is an RMS value, and for homes it is line to neutral.

**Click 2.** The peak is $220\sqrt2 = 311$ V. **Click 3.** Between two lines there are $220\sqrt3 = 381$ V, which everybody called 380 V.

The two factors have nothing to do with each other: $\sqrt2$ goes from RMS to peak of a sinusoid, $\sqrt3$ goes from phase to line voltage.

## 31. What is the Grid Voltage Level?
230 V is the nominal value. With $\pm10$ % the allowed range is 207 to 253 V, and it includes the old 220 V as well as the old 240 V. So the change needed almost no work on the networks.

A grid is synchronous when all its generators run with the same frequency and are locked in phase. Turkey's connection with the European system means that a disturbance in one place is shared by all, and that power can be traded across the border.

## 32. What is the Grid Voltage Level?
Four numbers describe the same socket and its three-phase network:

- 230 V RMS, line to neutral
- $230\sqrt2 = 325$ V peak, line to neutral
- $230\sqrt3 = 398 \approx 400$ V RMS, line to line
- $400\sqrt2 = 566$ V peak, line to line

For three-phase equipment the nameplate gives the **line to line** value. "400 V" on a motor therefore means 400 V between the lines.

## 33. Star/Wye (Y) & Delta (Delta) Connections
The same three windings can be joined in two ways. **Star:** one end of each goes to a common point, the neutral, and the other ends are the lines R, Y, B. **Delta:** the end of each winding goes to the start of the next, and the lines leave from the three corners.

Delta has no neutral point. R, Y, B are the names from the old colours red, yellow and blue; elsewhere you find a, b, c or L1, L2, L3 or U, V, W.

## 34. Wye(or Star) Connection (Y)
Follow the current from source $V_1$ to the load: it passes the line and one impedance $Z_Y$, so the line current is the phase current. The voltage between two lines spans two phases, which gives $\sqrt3$ and 30°.

Both star points are earthed here, so both have the same potential.

Example: a 400 V system with $Z_Y = 10\ \Omega$ per phase has 231 V on each impedance, and a line current of 23.1 A. A common mistake is to divide 400 V by 10 Ω.

## 35. Delta Connection (Delta)
In delta each winding lies directly between two lines, so it gets the full line voltage. At each corner two phase currents meet, and the line current is their difference. The same geometry as before gives the factor $\sqrt3$; for the sequence abc the line current **lags** the phase current by 30°.

The right drawing repeats the star for comparison: there the voltage has the factor $\sqrt3$ and the current is the same.

Example: 400 V and $Z_\Delta = 30\ \Omega$ give 13.3 A in each branch and 23.1 A in the lines. The line currents are the same as for $Z_Y = 10\ \Omega$ in star.

## 36. Power Relations
Three phases give three times the power of one. To use line values, replace the phase values.

- Star: $V_{phase} = V_{LL}/\sqrt3$ and $I_{phase} = I_{line}$.
- Delta: $V_{phase} = V_{LL}$ and $I_{phase} = I_{line}/\sqrt3$.

Both give $3/\sqrt3 = \sqrt3$, so the second formula is right for both. It is the practical one, because line values can be measured without opening the machine. Example: 400 V and 10 A give $\sqrt3 \cdot 400 \cdot 10 = 6.93$ kVA.

## 37. Power Relations
$\theta$ is the angle of the load impedance, the angle between the voltage **across** one phase and the current **through** it. In a star the line voltage is turned by another 30°. If you measure the angle between $V_{ab}$ and $I_a$ and put it into the formula, the result is wrong.

The reactive power is $Q = \sqrt3\,V_{LL} I_{line}\sin\theta$. Example: a motor at 400 V takes 10 A with a power factor of 0.8 lagging. Then $P = 6.93 \cdot 0.8 = 5.54$ kW and $Q = 4.16$ kvar.

## 38. Impedance Transformation
The two circuits are equivalent when they behave the same between any two terminals. For three equal impedances, compare the resistance between N₁ and N₂ with N₃ open:

- Star: $2Z_Y$.
- Delta: $Z_\Delta$ parallel to $2Z_\Delta$, which is $\tfrac23 Z_\Delta$.

Set them equal: $Z_\Delta = 3Z_Y$. For unequal values the general rule for the star is the product of the two neighbours divided by the sum, for example $R_1 = R_b R_c/(R_a + R_b + R_c)$.

A result of this: the same three impedances take three times the power in delta. Star-delta starting of motors uses it.

## 39. Per-Phase Analysis (balanced systems)
In a balanced system the three phases do the same thing, only shifted in time. It is enough to solve one.

Example: 400 V, a delta load with $Z_\Delta = 24 + j18\ \Omega$.

1. $Z_Y = 8 + j6 = 10\angle36.9°\ \Omega$.
2. $V_{an} = 400/\sqrt3 = 231\angle0°$ V, so $I_a = 23.1\angle{-36.9°}$ A.
3. $I_b = 23.1\angle{-156.9°}$ A and $I_c = 23.1\angle83.1°$ A.
4. $P = 3 \cdot 23.1^2 \cdot 8 = 12.8$ kW.

Check with line values: $\sqrt3 \cdot 400 \cdot 23.1 \cdot 0.8 = 12.8$ kW. The two star points may be joined in the drawing even if there is no wire. The method does not work for unbalanced loads.

## 40. Examples
Solve the three problems yourself before you look at the solutions. Use the same order each time: draw one phase, change delta to star, mark all values as line or phase, use RMS values, calculate the current, then the powers. At the end check that $P^2 + Q^2 = S^2$.
