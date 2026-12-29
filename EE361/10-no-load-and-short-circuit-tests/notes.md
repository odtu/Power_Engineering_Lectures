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

## 9. Short Circuit Test
Now one winding is shorted and a reduced voltage is applied to the other. The figure feeds the high voltage side: rated current is smaller there, and a few per cent of a high voltage is a convenient value to set.

"Be careful" refers to the source voltage. Start from zero with a variable transformer and raise it slowly while watching the ammeter, until rated current flows.

## 10. Short Circuit Test
The only thing that limits the current is the small series impedance $Z_{eq}$. For the 1000 VA transformer of the example $Z_{eq} = 2.2\ \Omega$. Rated current (4.35 A) needs only 9.6 V, about 4 % of 230 V.

At full rated voltage the current would be $230/2.2 = 105$ A, 24 times the rated value. The copper loss grows with the square of the current, about 580 times, and the forces between the windings grow by the same factor. The videos show the result: the windings burn or break apart unless protection acts first.

## 11. Short Circuit Equivalent Circuit
The applied voltage is only a few per cent of rated. The flux follows the voltage, so the core sees almost no flux: the magnetizing current falls to almost nothing, and the core loss, which depends roughly on $V^2$, falls to a few thousandths of its rated value or less.

The shunt branch can therefore be removed. What remains is $R_1$, $X_{L1}$ and the referred values $X'_{L2}$ and $R'_2$ in series.

## 12. Short Circuit Equivalent Circuit
The wattmeter reads the copper loss, and the ratio of voltage to current gives the magnitude of the impedance:

$$R_{eq} = \frac{P_{sc}}{I_{sc}^2}, \qquad Z_{eq} = \frac{V_{sc}}{I_{sc}}, \qquad X_{eq} = \sqrt{Z_{eq}^2 - R_{eq}^2}$$

The test gives only the sums $R_1 + R'_2$ and $X_{L1} + X'_{L2}$. To split them, measure one winding resistance with direct current; for the reactance the usual assumption is $X_{L1} = X'_{L2}$. All values are referred to the side that was fed.

## 13. Both tests, live
The page computes the full equivalent circuit of the example transformer and shows the three meters.

- Open circuit at 100 % voltage: 0.45 A and 30 W, almost all of it core loss.
- Switch to short circuit and move the voltage to about 4 %: rated current flows, and almost all power is copper loss.
- Raise the voltage in the short circuit test and watch the current pass 24 times rated.

The page also shows how small the neglected part is in each test. This is the reason why each test can ignore one branch.

## 14. Example
This slide is empty because the example is solved on the board. The data come on the next two slides. Before you continue, write down the four formulas you need: $R_c$ from the no-load power, $X_m$ from the rest of the no-load current, $R_{eq}$ from the short-circuit power, and $X_{eq}$ from the short-circuit impedance.

## 15. Example
Click 1 gives the no-load data, measured on the 230 V side.

- $R_c = V_o^2/P_o = 230^2/30 = 1763\ \Omega$
- $I_c = P_o/V_o = 30/230 = 0.130$ A
- $I_m = \sqrt{0.45^2 - 0.130^2} = 0.431$ A
- $X_m = 230/0.431 = 534\ \Omega$

The power factor of this test is $30/(230 \cdot 0.45) = 0.29$. An unloaded transformer takes mostly reactive current.

## 16. Example
The short-circuit data are also measured on the 230 V side.

- $R_{eq} = P_s/I_s^2 = 20.1/6^2 = 0.558\ \Omega$
- $Z_{eq} = V_s/I_s = 13.2/6 = 2.2\ \Omega$
- $X_{eq} = \sqrt{2.2^2 - 0.558^2} = 2.13\ \Omega$

Rated current is $1000/230 = 4.35$ A, so this test ran at 6 A, about 38 % above rated. The impedance does not depend on the current, so the result is the same. In practice you would stay at rated current to keep the windings cool.

## 17. Example
All values are referred to the 230 V side. To move them to the 115 V side, divide by $(230/115)^2 = 4$: for example $R_{eq}$ becomes $0.140\ \Omega$ and $X_{eq}$ becomes $0.532\ \Omega$.

Compare the sizes: $X_m$ is 250 times larger than $X_{eq}$, and $R_c$ is more than 3000 times larger than $R_{eq}$. The shunt branch is large and the series branch is small in every good transformer. If your result shows the opposite, you have mixed the two tests.

## 18. Electrical Safety
Current through the body does the harm, and the body is a resistor: $I = V/R$. Its resistance is mostly in the skin and drops strongly when the skin is wet or damaged. Mains voltage can push far more current through a person than the heart can stand.

The videos show arcs. An arc is hot enough to burn a person who never touches a conductor, so distance and protective clothing matter as much as insulation. Some of the videos are disturbing.

## 19. Electrical Safety
The order on the slide matters. First cut off the electricity, because a person who touches a live conductor may not be able to let go. Never touch the victim before the circuit is dead; otherwise there are two victims. If you cannot switch off, separate the person from the conductor with something dry and insulating.

Then call for help and start first aid at once. If the heart has stopped, every minute without resuscitation lowers the chance of survival.
