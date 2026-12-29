## 2. Induction Machine Exercises
Click 1: at no load an induction motor runs just below synchronous speed, because only friction must be covered.

Click 2, **a)**: the synchronous speeds at 50 Hz are $6000/p$: 3000, 1500, 1000, 750, 600 rpm. The first value above 745 rpm is 750 rpm, so $p = 6000/750 = 8$ poles. The slip at no load is $5/750 = 0.67\ \%$.

Usual mistake: calculating $6000/745 = 8.05$ and rounding without a check. The number of poles must be an even integer, and in motor operation $n_s$ must be above the measured speed.

## 3. Induction Machine Exercises
Translate each observation into a statement about the torque curve.

- Click 1: the motor starts only if the load torque at standstill is not larger than the motor torque at $s=1$. So the starting torque is 236 Nm.
- Click 2: the speed falls while the load rises, and beyond 600 rpm the motor stalls. So the maximum torque occurs at 600 rpm. Its slip is $s_m = (750-600)/750 = 0.2$.

These two facts are enough to find the two unknown parameters.

## 4. Induction Machine Exercises
The data in useful form: $n_s=750$ rpm, $\omega_s = 2\pi\cdot750/60 = 78.54$ rad/s, $V_{ph} = 380/\sqrt3 = 219.4$ V.

With $R_1=0$ and the magnetising current neglected, the torque is

$$T = \frac{3V_{ph}^2}{\omega_s}\,\frac{R_2'/s}{(R_2'/s)^2 + X^2}$$

The maximum is where $R_2'/s_m = X$, so $R_2' = 0.2X$. The starting torque follows with $s=1$.

## 5. b-c) Calculate the referred rotor resistance and total leakage reactance (stator+rotor)?
**b, c)** With $R_2'=0.2X$ or $X = 5R_2'$, the starting torque is $\frac{3V_{ph}^2}{\omega_s}\frac{1}{26R_2'} = 236$ Nm. So $R_2' = \frac{380^2}{78.54\cdot26\cdot236} = 0.30\ \Omega$ and $X = 1.50\ \Omega$. The maximum torque is 614 Nm.

**d)** Click 1: $s = (750-712.5)/750 = 0.05$, $R_2'/s = 5.99\ \Omega$, $I_2' = \frac{219.4}{\sqrt{5.99^2+1.50^2}} = 35.5$ A.

- Air-gap power: $3I_2'^2R_2'/s = 22.68$ kW
- Rotor copper loss: $sP_{ag} = 1.13$ kW
- Internal mechanical power: $(1-s)P_{ag} = 21.54$ kW
- Net output: $21.54-1.52 = 20.03$ kW

**e)** Click 2: stator copper and core losses are neglected, so the input equals the air-gap power: $\eta = 20.03/22.68 = 88.3\ \%$.

## 6. Induction Machine Exercises: Solution
Show this slide after the students have solved the problem.

- Click 1: the slip of the maximum is $s_m = 0.2$. The maximum of the function lies where resistance and reactance are equal.
- Click 2: at start $s=1$, and with $X = 5R_2'$ the fraction becomes $1/(26R_2')$. With $3V_{ph}^2 = 380^2$ and $\omega_s = 78.54$ rad/s this gives $R_2' = 0.30\ \Omega$.
- Click 3: the curve is calculated from these two values. It passes through both observations: 236 Nm at standstill, and the maximum of 614 Nm at 600 rpm. If the load rises above 614 Nm, the motor leaves the stable part and stalls.
- Click 4: at 712.5 rpm the torque in the air gap is $22\,680/78.54 = 289$ Nm. The motor works at less than half of its maximum torque. The detailed calculation is in the notes of the previous slide.

The motor starts with any load torque below 236 Nm. A load that needs 289 Nm at standstill cannot be started directly, although the motor can drive it at 712.5 rpm.

Stator resistance and magnetizing current are neglected, as in the exercise.

## 7. Solutions
The linked file contains the solutions of the instructor. The results in the notes of the previous slide use the exact slip of the maximum torque and neglect the magnetising branch. Small differences come from rounding.

## 8. Exercise-2
The synchronous speed is $120\cdot60/6 = 1200$ rpm, $\omega_s = 125.7$ rad/s. The rotor turns at $0.97\cdot1200 = 1164$ rpm.

- Load torque: $67.4\cdot0.97^3 = 61.5$ Nm
- Click 1: electromagnetic torque $T_e = 61.5+6.1 = 67.6$ Nm
- Air-gap power: $P_g = T_e\omega_s = 67.6\cdot125.7 = 8.50$ kW
- Rotor copper loss: $P_{cu2} = sP_g = 0.03\cdot8.50 = 255$ W

The output is $61.5\cdot121.9 = 7.50$ kW, about 10 hp, so the motor runs at its rated load.

Usual mistake: using the rotor speed in the air-gap power. $P_g$ always goes with the synchronous speed, because the torque acts on a field that turns with $\omega_s$.

## 9. Exercise-3
Input: $P_{in} = \sqrt3\cdot480\cdot60\cdot0.85 = 42.4$ kW. Subtract the losses in the order of the power flow.

- Air-gap power: $42.4-2.0-1.8 = 38.6$ kW
- Converted power: $38.6-0.7 = 37.9$ kW
- Output: $37.9-0.6 = 37.3$ kW, which is 50 hp
- Efficiency: $37.3/42.4 = 88.0\ \%$

Slip: $s = P_{cu2}/P_{ag} = 0.7/38.6 = 1.81\ \%$. Torque and speed also need the frequency and the number of poles, which are not given. For 60 Hz and 4 poles, as an assumption: $n = 1800\cdot(1-0.0181) = 1767$ rpm and $T = 37\,300/185.1 = 201.5$ Nm at the shaft.

## 10. Exercise-3: Solution
The flow goes from left to right, and each loss leaves the main stream at its place in the machine.

- Stator: 2.0 kW copper loss and 1.8 kW core loss. What remains crosses the air gap: 38.6 kW.
- Rotor: 0.7 kW copper loss, and 37.9 kW are converted into mechanical power. Friction and windage take 0.6 kW. The shaft gets 37.3 kW or 50 hp.

Click 1: the efficiency. Click 2: the slip follows from the two rotor powers alone, because $P_{cu2} = sP_{ag}$.

Torque and speed need the frequency and the number of poles, which the exercise does not give. The notes of the previous slide continue with 60 Hz and 4 poles as an assumption. The main stream is to scale. The arrows of the losses are drawn three times wider.
