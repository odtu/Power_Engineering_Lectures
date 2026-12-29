## 2. How to Test a Closed System?
You buy a melon without cutting it: you knock on it and listen. An engineer does the same with a closed system. Apply a known input, measure the output, and compare it with a model.

Impact tests on turbines and modal analysis of structures work this way. A transformer is also a closed box: we cannot see the turns, the leakage paths or the core. We measure voltage, current and power at its terminals and calculate the equivalent circuit from them.

## 3. How to Test a Linear Circuit?
Every linear circuit with two terminals behaves like one voltage source in series with one impedance. Two measurements are enough to find both.

- With the terminals open, no current flows, so there is no drop on the internal impedance and the terminal voltage is $v_{oc} = v_{Th}$.
- With the terminals shorted, only the internal impedance limits the current: $i_{sc} = v_{Th}/R_{Th}$, so $R_{Th} = v_{oc}/i_{sc}$.

The transformer tests use the same two conditions. The difference is that a transformer has no source inside, so we feed it from one side and open or short the other side.

## 4. Procedure for Transformers
Each test makes one part of the equivalent circuit visible and hides the other.

- **Open circuit (no-load) test:** full voltage, almost no current. The magnetizing branch ($R_c$, $X_m$) dominates.
- **Short circuit test:** almost no voltage, full current. The series branch ($R_{eq}$, $X_{eq}$) dominates.

Neither test needs a load. The source supplies only the losses, so a 1 MVA transformer can be tested with a few kilowatts.

In the figure the orange branch is the one that the meters see. With the output open, no current flows in the series branch behind the parallel branch. With the output shorted, the small voltage drives almost no current through $R_c$ and $X_m$. The two circuits use the approximate equivalent circuit, with the parallel branch at the input.

## 5. Open Circuit Test
One winding stays open and the other receives its rated voltage at rated frequency. The voltmeter reads $V_1$, the ammeter reads the no-load current $I_0$, and the wattmeter reads the input power $P_0$.

The figure feeds the low voltage side. This is the usual choice: rated voltage is easier to supply there, and the small no-load current is larger and easier to measure. Take care on the other side, because the open high voltage terminals carry full rated voltage.

The wattmeter has two coils. The current coil is in series with the line, the voltage coil is across the supply.

## 6. Open Circuit Equivalent Circuit
With the secondary open, $I_S = 0$. The secondary resistance and leakage reactance carry no current, so there is no voltage drop on them. All primary current goes through $X_P$ and $R_P$ into the shunt branch: $I_P = I_0$.

$I_0$ splits into two parts. $I_C$ through $R_C$ is in phase with the voltage and represents core loss. $I_M$ through $X_M$ lags by 90° and creates the flux. In a power transformer $I_0$ is only a few per cent of rated current.

## 7. Simplified (Approximate) Equivalent Circuit
Moving the shunt branch to the input terminals makes the calculation simpler. Is this allowed? The no-load current is small and the series impedance is small, so the voltage lost on $R_P + jX_P$ is tiny.

Check it with the transformer in the example at the end: $0.45$ A through about $1.1\ \Omega$ gives $0.5$ V out of 230 V. The voltage across $R_C$ and $X_M$ is therefore the applied voltage with an error of about 0.2 %.

## 8. Simplified (Approximate) Equivalent Circuit
Now only two elements remain, connected in parallel. Three readings give both of them:

$$R_c = \frac{V_1^2}{P_0}, \qquad I_c = \frac{V_1}{R_c}, \qquad I_m = \sqrt{I_0^2 - I_c^2}, \qquad X_m = \frac{V_1}{I_m}$$

Only the resistor uses active power, so the wattmeter reading is the core loss. The common mistake is to write $X_m = V_1/I_0 - R_c$. The elements are in parallel, so the currents add as phasors at 90°, not the impedances.

## 9. Open Circuit Test: From the Readings to the Parameters
The two parallel elements have the same voltage, so we split the current and not the voltage. $I_c$ through the resistor is in phase with $V_1$, $I_m$ through the reactance lags by 90°. The ammeter reads the length of the sum, $I_0$.

- **Click 1:** the wattmeter reads the power in $R_c$, because a reactance takes no active power.
- **Click 2:** the power also gives $I_c$. Pythagoras gives $I_m$.
- **Click 4:** a 10 kVA, 2300/230 V transformer, tested on the 230 V side. $R_c = 230^2/100 = 529\ \Omega$, $I_c = 0.435$ A, $I_m = 1.952$ A and $X_m = 230/1.952 = 118\ \Omega$. The no-load current is 4.6 % of the rated 43.5 A.

The diagram is drawn to scale for this transformer. The angle $\varphi_0$ is 77°, so the power factor at no load is only 0.22. Most of the no-load current is $I_m$: the ammeter mainly shows the magnetizing current, the wattmeter shows only the core loss.

Assumptions: the drop on $R_1 + jX_{L1}$ and the copper loss of $I_0$ are neglected, and the current is treated as a sine wave.

## 10. Open Circuit Test: Why Rated Voltage?
The core loss and the magnetizing current depend on the flux, and the flux depends on voltage divided by frequency. We want their values for normal service, so the test needs rated voltage and rated frequency.

- **Click 1:** the core loss grows roughly with $V^2$. At 110 % voltage it is $1.1^2 = 1.21$ times the rated value.
- **Click 2:** designers choose the rated flux close to the knee of the magnetizing curve, to use the steel well. A little more voltage pushes the core into saturation, and the current rises steeply.
- **Click 3:** $X_m$ is therefore not a constant. Here it falls by about 35 % between 100 % and 110 % voltage.

The curves are computed for the 10 kVA transformer of the previous slide. The model has a sinusoidal flux and a magnetizing curve $i = a\lambda + b\lambda^{13}$ fitted to 2 A at rated voltage. The exact numbers depend on the steel and on the design, the shape does not.

## 11. Short Circuit Test
Now one winding is shorted and a reduced voltage is applied to the other. The figure feeds the high voltage side: rated current is smaller there, and a few per cent of a high voltage is a convenient value to set.

"Be careful" refers to the source voltage. Start from zero with a variable transformer and raise it slowly while watching the ammeter, until rated current flows.

## 12. Short Circuit Test
The only thing that limits the current is the small series impedance $Z_{eq}$. For the 1000 VA transformer of the example $Z_{eq} = 2.2\ \Omega$. Rated current (4.35 A) needs only 9.6 V, about 4 % of 230 V.

At full rated voltage the current would be $230/2.2 = 105$ A, 24 times the rated value. The copper loss grows with the square of the current, about 580 times, and the forces between the windings grow by the same factor. The videos show the result: the windings burn or break apart unless protection acts first.

## 13. Short Circuit Equivalent Circuit
The numbers are for the 10 kVA, 2300/230 V transformer, fed on the 2300 V side. The applied voltage is only 4 % of rated, 92 V. The flux follows the voltage, so the core sees almost no flux. The magnetizing current falls to 8 mA, against 4.35 A in the series branch. The core loss, which depends roughly on $V^2$, falls from 100 W to 0.16 W, against 190 W in the copper.

The parallel branch can therefore be removed. What remains is $R_1$, $X_1$ and the referred values $X'_2$ and $R'_2$ in series, together $R_{eq}$ and $X_{eq}$.

## 14. Short Circuit at Rated Voltage
This is the answer to the question on the previous slide. The series impedance is linear, so the current is proportional to the voltage. If 4 % of the rated voltage drives rated current, then 100 % drives 25 times as much. The nameplate gives $z_{eq}$ (short-circuit impedance) for exactly this reason: it tells you the fault current.

The curve is the solution of $L\,di/dt + Ri = v$ for $z_{eq} = 4\ \%$ and $X_{eq}/R_{eq} = 1.85$, switched at the zero crossing of the voltage. The current cannot jump, so a decaying dc part is added to the steady ac current. It makes the first peak higher, 30 times the rated peak instead of 25. In large transformers $X/R$ is much larger, the dc part decays slowly, and the first peak comes close to twice the steady one.

**Click 3:** the loss goes with the rms value squared, $25^2 = 625$. The force follows the instantaneous current, $30.5^2 \approx 930$ times the rated peak force. The windings must survive this until the breaker opens. The source is assumed to be stiff.

## 15. Short Circuit Equivalent Circuit
Only the series branch is left. A reactance takes no active power, so everything the wattmeter reads is the copper loss in $R_{eq}$. The ratio of voltage to current gives the magnitude of the impedance.

**Click 1.** With these two facts the values follow:

$$R_{eq} = \frac{P_{sc}}{I_{sc}^2}, \qquad Z_{eq} = \frac{V_{sc}}{I_{sc}}, \qquad X_{eq} = \sqrt{Z_{eq}^2 - R_{eq}^2}$$

The test gives only the sums $R_1 + R'_2$ and $X_1 + X'_2$. To split them, measure one winding resistance with direct current; for the reactance the usual assumption is $X_1 = X'_2$. All values are referred to the side that was fed.

## 16. Both tests, live
The page computes the full equivalent circuit of the example transformer and shows the three meters.

- Open circuit at 100 % voltage: 0.45 A and 30 W, almost all of it core loss.
- Switch to short circuit and move the voltage to about 4 %: rated current flows, and almost all power is copper loss.
- Raise the voltage in the short circuit test and watch the current pass 24 times rated.

The page also shows how small the neglected part is in each test. This is the reason why each test can ignore one branch.

## 17. Short Circuit Test: From the Readings to the Parameters
In a series circuit the current is common, so here we split the impedance. The two parts are at a right angle, and Pythagoras gives the third side.

- **Click 1:** the wattmeter gives $R_{eq}$.
- **Click 2:** voltmeter and ammeter give the length $Z_{eq}$ only, without the angle.
- **Click 4:** the 10 kVA, 2300/230 V transformer again, now fed on the 2300 V side with rated current. $R_{eq} = 190/4.35^2 = 10.0\ \Omega$, $Z_{eq} = 92/4.35 = 21.1\ \Omega$, $X_{eq} = 18.6\ \Omega$. The triangle is to scale.

These values belong to the 2300 V side, while $R_c$ and $X_m$ were measured on the 230 V side. Refer one pair before you draw a common circuit: on the 230 V side $R_{eq} = 10.0/100 = 0.10\ \Omega$. Also note the temperature: the test is usually made cold, and $R_{eq}$ of a warm winding is 20 to 30 % higher.

## 18. Which Side to Feed?
Both tests can be made from either side. The powers are the same, 100 W and 190 W. The choice is practical. The winding with many thin turns is the 2300 V side, the one with few thick turns the 230 V side.

**As usual.** The open-circuit test needs rated voltage. 230 V comes from an ordinary supply, and 2 A is easy to measure. But the other side carries its full 2300 V although nothing is connected there. This is the dangerous point of the test. The short-circuit test needs rated current. On the 2300 V side this is 4.35 A at 92 V. The shorting wire on the other side carries 43.5 A. It must be thick and short, because its resistance is measured too.

**The other way round.** The open-circuit test would need a 2300 V supply. The short-circuit test would need 43.5 A at 9.2 V. Test leads of only 10 mΩ take $43.5^2 \cdot 0.01 = 19$ W, and the wattmeter would show 10 % too much.

**Click 1.** The usual choice gives $R_c$ on the 230 V side and $R_{eq}$ on the 2300 V side. Refer them to one side before you draw the circuit. The impedances differ by the factor $(N_1/N_2)^2 = 100$, as the purple values show when you change the side.

## 19. Example
This slide is empty because the example is solved on the board. The data come on the next two slides. Before you continue, write down the four formulas you need: $R_c$ from the no-load power, $X_m$ from the rest of the no-load current, $R_{eq}$ from the short-circuit power, and $X_{eq}$ from the short-circuit impedance.

## 20. Example
Click 1 gives the no-load data, measured on the 230 V side.

- $R_c = V_o^2/P_o = 230^2/30 = 1763\ \Omega$
- $I_c = P_o/V_o = 30/230 = 0.130$ A
- $I_m = \sqrt{0.45^2 - 0.130^2} = 0.431$ A
- $X_m = 230/0.431 = 534\ \Omega$

The power factor of this test is $30/(230 \cdot 0.45) = 0.29$. An unloaded transformer takes mostly reactive current.

## 21. Example
The short-circuit data are also measured on the 230 V side.

- $R_{eq} = P_s/I_s^2 = 20.1/6^2 = 0.558\ \Omega$
- $Z_{eq} = V_s/I_s = 13.2/6 = 2.2\ \Omega$
- $X_{eq} = \sqrt{2.2^2 - 0.558^2} = 2.13\ \Omega$

Rated current is $1000/230 = 4.35$ A, so this test ran at 6 A, about 38 % above rated. The impedance does not depend on the current, so the result is the same. In practice you would stay at rated current to keep the windings cool.

## 22. Example
**Click 1.** The circuit shows where the four values belong. The no-load test gives the two parallel elements, the short-circuit test the two series elements. All values are referred to the 230 V side. To move them to the 115 V side, divide by $(230/115)^2 = 4$: for example $R_{eq}$ becomes $0.140\ \Omega$ and $X_{eq}$ becomes $0.532\ \Omega$.

Compare the sizes: $X_m$ is 250 times larger than $X_{eq}$, and $R_c$ is more than 3000 times larger than $R_{eq}$. The shunt branch is large and the series branch is small in every good transformer. If your result shows the opposite, you have mixed the two tests.

## 23. Electrical Safety
Current through the body does the harm, and the body is a resistor: $I = V/R$. Its resistance is mostly in the skin and drops strongly when the skin is wet or damaged. Mains voltage can push far more current through a person than the heart can stand.

The videos show arcs. An arc is hot enough to burn a person who never touches a conductor, so distance and protective clothing matter as much as insulation. Some of the videos are disturbing.

The figure shows the effect of a 50 Hz current from hand to foot that lasts about a second. The limits are orders of magnitude after IEC 60479; they differ from person to person and depend on time and path. A body resistance of 1 kΩ is a usual value for 230 V, and it gives 230 mA, well inside the dangerous range. Above about 10 mA the muscles cramp and the hand cannot open. This is why a residual current device for the protection of people trips at 30 mA, and within a fraction of a second.

## 24. Electrical Safety
The order on the slide matters. First cut off the electricity, because a person who touches a live conductor may not be able to let go. Never touch the victim before the circuit is dead; otherwise there are two victims. If you cannot switch off, separate the person from the conductor with something dry and insulating.

Then call for help and start first aid at once. If the heart has stopped, every minute without resuscitation lowers the chance of survival.
