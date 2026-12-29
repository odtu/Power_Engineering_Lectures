## 2. Assume the rotor is stationary (s=1)
With the rotor at rest nothing moves, and the machine consists of two sets of windings coupled by a common flux. The frequency is the same on both sides, $f_r = f_s$. That is a transformer.

The stator winding is the primary. The rotor bars are the secondary, short-circuited by the end rings. There are two differences to a normal transformer: the flux has to cross an air gap, so the magnetizing current is large (often 20 to 50 % of the rated current instead of a few percent), and the coils are spread over slots, so the effective turns ratio contains winding factors.

## 3. Equivalent Circuit, Rotor Stationary (s=1)
The circuit is drawn per phase, with rotor quantities referred to the stator (marked with a prime).

- $R_1$, $X_1$: stator resistance and leakage reactance
- $X_m$: magnetizing reactance, which carries the current for the rotating flux
- $X'_2$, $R'_2$: rotor leakage reactance and resistance

The dashed line with the arrows marks the view from the stator into the magnetizing branch and the rotor. The core loss resistance is left out here. The secondary is short-circuited, so the current at standstill is limited only by the small series impedances. This explains the large starting current, typically 5 to 8 times rated.

## 4. Assume now the rotor starts rotating (with N_r)
Three things happen as the speed rises:

- The induced voltage is proportional to the relative speed: $E_r = sE_2$.
- A smaller voltage should give a smaller current.
- But the rotor frequency $sf_1$ falls too, so the leakage reactance becomes $sX_2$.

The current is

$$I_2 = \frac{sE_2}{\sqrt{R_2^2 + (sX_2)^2}}$$

As long as $sX_2$ is much larger than $R_2$, the slip cancels and the current stays almost constant. It only falls clearly when $sX_2$ becomes comparable with $R_2$, close to synchronous speed. That is why a starting motor draws a high current during most of the acceleration.

## 5. Stator Side Equivalent Circuit
The stator works at the supply frequency $f_1$ at every speed. $V_1$ is the applied voltage per phase and $E_1$ is the voltage induced by the rotating flux.

The parallel branch has two parts. $I_m$ through $X_m$ creates the flux, and $I_c$ through $R_c$ represents the core loss. Their sum is the excitation current $I_\phi$.

Because of the air gap $X_m$ is much smaller than in a transformer. $I_\phi$ cannot be neglected, and it gives the motor a poor power factor at light load. The rotor will be connected to the terminals on the right.

## 6. Rotor Side Equivalent Circuit
The left circuit is the real rotor. It has the frequency $sf_1$, the voltage $sE_2$, the reactance $sX_2$ and the resistance $R_2$.

Two circuits with different frequencies cannot be connected. The trick is to divide numerator and denominator by $s$:

$$I_2 = \frac{sE_2}{R_2 + jsX_2} = \frac{E_2}{R_2/s + jX_2}$$

The current has the same value, but the voltage and the reactance are now those at standstill and at stator frequency. The whole effect of the speed is in the resistor $R_2/s$. It is 20 times larger than $R_2$ at 5 % slip. The extra part represents the mechanical power, as the next lecture shows.

## 7. Rotor Current vs Speed, live
The slip moves between 1 and 0. The bars show that the induced voltage and the reactance shrink together.

- From standstill to about half speed the red current curve is nearly flat, although the voltage has fallen by half.
- Close to synchronous speed the resistance dominates and the current falls quickly to zero.
- The rotor power factor changes in the opposite way: poor at standstill (0.2 for this motor), near unity at small slip. The torque depends on current times power factor.

The moving dots go back and forth with the rotor frequency. They become slower as the slip decreases.

## 8. Equivalent Circuit with Referred Rotor
The rotor is referred to the stator with the square of the effective turns ratio, exactly as in a transformer. Now stator and rotor are in one circuit per phase.

In this version the parallel branch sits directly at the terminals. This is an approximation that makes the current easy to calculate: $I'_2 = V_1/|R_1 + R'_2/s + j(X_1 + X'_2)|$.

The dashed line is the air gap. The power that crosses it is $P_{ag} = 3I_2'^2R'_2/s$, because no other resistor lies behind it. $R'_2/s$ is drawn as variable because the slip changes with the load.

## 9. Determination of Equivalent Circuit Parameters
For a transformer there are two tests, and each makes a part of the circuit disappear.

- **Open-circuit test:** no load current, so only the parallel branch is measured.
- **Short-circuit test:** a small voltage is enough for rated current, so only the series impedance is measured.

The same idea works here. The load resistor of the induction machine is $R'_2/s$. We make it very large or as small as possible by choosing the speed.

## 10. Determination of Equivalent Circuit Parameters
- **No-load test:** the motor runs without load, $s \approx 0$ and $R'_2/s \to \infty$. The rotor branch is open.
- **Locked-rotor test:** the shaft is blocked, $s = 1$ and $R'_2/s = R'_2$. The rotor branch is almost a short circuit.

In a transformer you open or close a switch. In an induction motor the speed does the switching.

## 11. Locked-Rotor Test
Block the shaft mechanically and raise the voltage slowly from zero until rated current flows. This takes only a small part of the rated voltage. At full voltage the current would be several times the rated value and would overheat the winding within seconds.

A locked motor has no ventilation from its own fan, so the test must be short. Blocking needs a strong clamp, because the motor develops a torque.

Accurate tests use a lower frequency, for example a quarter of the rated one. At 50 Hz the skin effect raises the resistance of the rotor bars above the value at normal slip.

## 12. Locked-Rotor Test
With a small voltage the current through $R_c$ and $X_m$ is very small compared with the rated current in the series branch, so the parallel branch is dropped. With $s = 1$ the rotor resistor is simply $R'_2$.

One series circuit remains: $R_1 + R'_2$ and $X_1 + X'_2$. Three measurements (voltage, current, power) give the two sums. How to split them is the subject of the next slide.

## 13. Locked-Rotor Test
Work per phase.

1. $r_1 + r'_2 = P_{phase}/I_1^2$. All measured power is copper loss.
2. Measure the DC resistance of the stator and add about 10 % for the skin effect. Subtract it to get $r'_2$.
3. $Z_{eq} = V_1/I_1$ and $X_1 + X'_2 = \sqrt{Z_{eq}^2 - (r_1 + r'_2)^2}$.
4. Split the reactance in half. The test cannot separate the two, but in this approximate circuit they are in series and only their sum matters.

For a delta connection use the line voltage and the line current divided by $\sqrt{3}$. For a star connection it is the other way round.

## 14. No-Load Test
Run the motor at rated voltage with nothing on the shaft. The speed is almost synchronous, so $s \approx 0$.

Rated voltage is needed because core loss and magnetizing current depend on the flux, and the flux depends on the voltage. The current is not small, often a third of the rated current. The power factor is very low, because most of this current magnetizes the air gap.

## 15. No-Load Test
At $s \approx 0$ the resistor $R'_2/s$ is very large and no current flows in the rotor branch. In this circuit the parallel branch lies directly at the terminals, so $R_1$ and $X_1$ drop out together with the rotor. What remains is $R_c$ in parallel with $X_m$.

In the exact circuit the excitation current also flows through $R_1$ and $X_1$. The error is small, because $X_1$ is only a few percent of $X_m$.

## 16. No-Load Test
From power and voltage you get $R_c = V_1^2/P_{phase}$. From voltage and current you get $Z_{eq}$, and since admittances add at right angles:

$$\frac{1}{X_m} = \sqrt{\frac{1}{Z_{eq}^2} - \frac{1}{R_c^2}}$$

**Click 1:** the measured power also covers friction and windage, which are not in the circuit. Subtract them first, otherwise $R_c$ becomes too small.

**Click 2:** repeat the test with lower voltages. The speed hardly changes, so friction stays constant while the core loss falls with $V^2$. Plot the power against $V^2$ and extend the line to zero voltage: the value there is the friction and windage loss.

## 17. Example
Delta connection: $V_{ph} = 130$ V, $I_{ph} = 77/\sqrt{3} = 44.46$ A.

- $r_1 + r'_2 = (6400/3)/44.46^2 = 1.079\ \Omega$
- $Z_{eq} = 130/44.46 = 2.924\ \Omega$
- $X_1 + X'_2 = \sqrt{2.924^2 - 1.079^2} = 2.718\ \Omega$, so $X_1 = X'_2 = 1.36\ \Omega$

The resistance between two lines of a delta is one phase in parallel with two in series, $\frac{2}{3}r$. So $r_{1(dc)} = 1.5\cdot 0.293 = 0.440\ \Omega$ and $r_1 = 1.1\cdot 0.440 = 0.483\ \Omega$.

Finally $r'_2 = 1.079 - 0.483 = 0.596\ \Omega$. The usual mistake is to take half of 0.293 Ω, which is correct for a star connection only.

## 18. Example
Phase values: $V_{ph} = 415$ V, $I_{ph} = 22.8/\sqrt{3} = 13.16$ A.

- Core loss: $1650 - 1150 = 500$ W, which is 166.7 W per phase
- $R_c = 415^2/166.7 = 1033\ \Omega$
- $Z_{eq} = 415/13.16 = 31.53\ \Omega$
- $X_m = 1/\sqrt{1/31.53^2 - 1/1033^2} = 31.54\ \Omega$

$X_m$ and $Z_{eq}$ are almost equal, because the current is nearly pure magnetizing current.

The stator copper loss at no load is $3\cdot 13.16^2\cdot 0.483 = 251$ W. The approximate circuit counts it as core loss. If you subtract it as well, $R_c$ becomes about 2070 Ω, while $X_m$ does not change noticeably.
