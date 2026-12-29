## 2. Equivalent Circuit of Induction Motors
This is the complete circuit per phase. On the left are the stator resistance, the leakage reactance and the excitation branch. The ideal transformer in the middle stands for the air gap with the effective turns ratio $a = E_1/E_2$. On the right is the rotor, already converted to stator frequency, with $R_2/s$.

To remove the transformer, refer the rotor to the stator: $R'_2 = a^2R_2$, $X'_2 = a^2X_2$ and $I'_2 = I_2/a$. In a cage rotor you cannot measure $R_2$ or $a$ directly, but you never need them. The tests give the referred values.

## 3. Equivalent Circuit with Referred Rotor
After referring, the rotor hangs directly on the excitation branch. The slip appears in one element only, $R'_2/s$. The circuit gives everything you need for a known slip: the input current, the power factor, the losses and the torque.

The excitation branch is between $X_1$ and $X'_2$ here. For quick calculations you can move it to the terminals, as in the previous lecture. This simplifies $I'_2$ and makes it a few percent too large.

## 4. Power Flow in Induction Motors
Follow the power from the grid into the machine.

- $P_{in} = 3V_1I_1\cos\theta$ with phase values, or $\sqrt{3}V_LI_L\cos\theta$ with line values.
- The stator winding turns $3I_1^2r_1$ into heat.
- The stator core turns $3E_1^2/R_c$ into heat. $E_1$ is only slightly smaller than $V_1$, so $V_1$ is a good approximation. It is exact if the branch is moved to the terminals.

The rotor core loss is neglected, because the rotor frequency is only a few hertz in normal operation.

**The figure** uses the 30 kW motor of the last exercise at 3 % slip. The input is 25.4 kW, 0.59 kW become heat in the stator winding and 0.50 kW in the core. The parallel branch is taken at the terminals, as in that exercise. The loss arrows are drawn three times too wide, otherwise they would be thin lines.

## 5. Power Flow in Induction Motors
What is left after the stator losses crosses the air gap through the rotating field. There is no wire to the rotor. The field transfers the power like a clutch.

The second formula comes from the circuit. Behind the air gap there is only one resistor, $r'_2/s$, so all active power that crosses the gap must be the power in this resistor:

$$P_{ag} = 3I_2'^2\frac{r'_2}{s}$$

Use the first formula if you have measured the input, the second if you know the circuit and the slip. Both must agree, which is a good check of a calculation.

**The figure** adds the result for the same motor. Both formulas give 24.4 kW: $25.45 - 0.59 - 0.50 = 24.35$ kW, and with $I'_2 = 20.2$ A and $r'_2/s = 19.9\ \Omega$ also $3\cdot 20.2^2\cdot 19.9 = 24.35$ kW.

## 6. Power Flow in Induction Motors
The real rotor has only the resistance $r'_2$, so only $3I_2'^2r'_2$ becomes heat. The rest of $r'_2/s$ does not exist as a resistor. It represents the mechanical power:

$$\frac{r'_2}{s} - r'_2 = \frac{1-s}{s}r'_2$$

Check the limits. At $s = 1$ the mechanical part is zero: a locked rotor does no work and all power becomes heat. For $s \to 0$ it becomes very large and little current flows. For negative slip the resistance is negative, which means that the machine delivers power: it is a generator.

## 7. Rotor Side Equivalent Circuit
The figure shows the split. The air-gap power enters from the left. The upper resistor $R_r$ is the real copper of the rotor and makes heat. The lower resistor $R_r(1-s)/s$ is the electrical picture of the shaft.

Both carry the same current, so the power divides like the resistances:

$$P_{cu2} : P_{mech} = s : (1-s)$$

Note the symbols: the figure uses $R_r$, $X_{lr}$, $I_r$ and $E_r$ for what the text calls $r'_2$, $X'_2$, $I'_2$ and the rotor voltage.

## 8. Equivalent Circuit of Induction Motors
Here every loss has its place in the circuit. SCL is the stator copper loss in $R_1$, the core loss is in $R_C$, RCL is the rotor copper loss in $R_2$, and the converted power is in $R_2(1-s)/s$.

The green line below shows the same path in words: $P_{in}$ at the terminals, $P_{AG}$ after the excitation branch, $P_{conv}$ in the last resistor. $P_{out}$ is outside the circuit, because friction and windage are not part of it. $R_2$ and $X_2$ are the referred values.

## 9. Mechanical Power
Divide the two expressions and the current cancels:

$$\frac{P_{cu2}}{P_{ag}} = \frac{3I_2'^2r'_2}{3I_2'^2r'_2/s} = s$$

So the slip is the share of the air-gap power that heats the rotor. A motor with 3 % slip loses 3 % of its air-gap power in the rotor. A motor that starts turns all air-gap power into heat.

The rotor copper loss has to be calculated with the rotor current $I'_2$. The slide shows $I_1$ in this line, which would only be correct if the excitation current were zero.

**The figure** shows this share against the speed. The height of the red area is $s$. A motor that runs at half speed loses half of its air-gap power in the rotor, whatever its size and its load.

## 10. Mechanical Power
What the rotor does not lose as heat becomes mechanical power:

$$P_{mech} = P_{ag} - P_{cu2} = (1-s)P_{ag}$$

Remember the ratio $P_{ag} : P_{cu2} : P_{mech} = 1 : s : (1-s)$. If you know one of the three and the slip, you know all of them.

It also explains why an induction motor should not run at a high slip. At half speed at least half of the air-gap power is lost in the rotor. Lowering the speed by raising the slip is a wasteful method.

**The figure** completes the previous one. The green height is $1 - s$, the same number as the relative speed $n_r/n_s$. At standstill there is torque but no mechanical power. The figure shows shares of $P_{ag}$. The size of $P_{ag}$ itself also changes with the slip.

## 11. Mechanical Power
The gross power $P_{mech}$ is developed by the magnetic forces on the rotor. On the way to the load it loses the rotational losses: bearing friction, the cooling fan and air resistance.

$$P_{net} = P_{mech} - P_{rot}$$

The rating plate of a motor gives the net power at the shaft, not the electrical input. The same distinction holds for the torque: the electromagnetic torque is $P_{mech}/\omega_r$, the shaft torque is $P_{net}/\omega_r$.

**The figure** continues the example from the air gap to the shaft. $P_{cu2} = 0.03\cdot 24.35 = 0.73$ kW, $P_{mech} = 23.6$ kW, and 1.15 kW of friction and windage leave $P_{net} = 22.5$ kW. From the input of 25.4 kW this is an efficiency of 88.3 %.

## 12. Power Flow in Induction Motors
The drawing takes the motor apart to show where each loss happens.

1. $P_{in}$ enters at the terminal box.
2. In the stator, $P_s$ heats the copper and $P_f$ the iron.
3. $P_{ag}$ crosses the gap to the cage.
4. In the rotor, $P_r$ heats the bars and end rings.
5. $P_{mech}$ turns the shaft. $P_v$ covers friction and the fan, and stray-load losses add a small part from leakage fields and harmonics.
6. $P_{out}$ goes to the load.

The stator can pass its heat to the frame and its cooling fins. The rotor heat has to cross the air gap or leave through the shaft, so rotor losses are the more difficult ones to cool.

## 13. Power Flow, live
The values belong to the 30 kW motor from the example. The width of each arrow is its share of the input power.

- At very small slip the motor delivers little power, and the constant losses (core, friction) take a large share.
- The efficiency has its maximum at a slip of a few percent.
- At larger slip the copper losses grow with the square of the current. The grey line $1-s$ is the upper limit of the efficiency. No motor can be better.
- At $s = 1$ all power becomes heat, about 65 kW in this case. A motor that is locked at full voltage burns out quickly.

## 14. Efficiency
$$\eta = \frac{P_{out}}{P_{in}} = \frac{P_{in} - P_{cu1} - P_c - P_{cu2} - P_{rot}}{P_{in}}$$

$P_{out}$ is the net power after the rotational losses. If you use $P_{mech}$ instead, the result is too good.

For a quick check use the limit $\eta < 1 - s$. A motor with 5 % slip cannot reach 95 % efficiency. High efficiency motors therefore run at a very small slip, with copper cages and more active material.

## 15. Where Is the Efficiency Highest?
The efficiency depends on the load. At no load it is zero, because the losses are there and the output is not.

**The model:** core loss and friction hardly change between no load and rated load. The copper losses grow with the square of the current. The load current grows almost in proportion to the output, so $P_{cu} \approx kP_{out}^2$.

**Click 1:** divide the input $P_{out} + P_0 + kP_{out}^2$ by the output. The figure is calculated with the equivalent circuit and not with this approximation.

**Click 2:** set the derivative of $1/\eta$ with respect to $P_{out}$ to zero. The result is the same as for a transformer: the efficiency is highest where the copper losses equal the constant losses.

**Click 3:** the calculated maximum lies at 24 kW, 80 % of the rated power. There the copper losses are 1.53 kW, close to the 1.65 kW of the constant losses. The small difference comes from the approximation.

Practical meaning: the curve is flat between 50 % and 100 % load, but below 25 % it falls quickly. A motor that is much too large for its load wastes energy all the time, and it also has a poor power factor.

## 16. Example
Values from the last exercise, per phase: $V = 415$ V, $r_1 = 0.483\ \Omega$, $r'_2 = 0.596\ \Omega$, $X_1 + X'_2 = 2.718\ \Omega$, $R_c = 1033\ \Omega$, $P_{rot} = 1.15$ kW.

- $r'_2/s = 11.92\ \Omega$, so $I'_2 = 415/\sqrt{(0.483 + 11.92)^2 + 2.718^2} = 32.7$ A
- $P_{ag} = 3\cdot 32.68^2\cdot 11.92 = 38.20$ kW
- $P_{cu2} = 0.05\cdot 38.20 = 1.91$ kW and $P_{mech} = 36.29$ kW
- $P_{out} = 36.29 - 1.15 = 35.14$ kW
- $P_{cu1} = 3\cdot 32.68^2\cdot 0.483 = 1.55$ kW and $P_c = 0.50$ kW
- $P_{in} = 38.20 + 1.55 + 0.50 = 40.25$ kW

$$\eta = \frac{35.14}{40.25} = 87.3\%$$

The output is above the rated 30 kW, so this slip is an overload for the motor. The rated slip is a little smaller.
