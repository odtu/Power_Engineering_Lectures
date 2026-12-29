## 2. Synchronous Machines
Phase voltage: $V = 6900/\sqrt3 = 3984$ V. Without losses $P = 3\frac{VE}{X_s}\sin\delta$.

**a)** $E = \frac{700\,000\cdot95}{3\cdot3984\cdot\sin54.4^\circ} = 6843$ V per phase. For the motor $\vec E = \vec V - jX_s\vec I$, and $E$ lags $V$:

$$\vec I = \frac{3984 - 6843\angle{-54.4^\circ}}{j95} = 58.6\angle0^\circ\ \text{A}$$

The power factor is 1. Check: $3\cdot3984\cdot58.6 = 700$ kW.

**b)** The maximum is at $\delta = 90^\circ$: $P_{max} = 3\cdot3984\cdot6843/95 = 861$ kW. Then $\vec I = \frac{3984+j6843}{j95} = 83.4\angle{-30.2^\circ}$ A, power factor 0.864 lagging. Check: $3\cdot3984\cdot83.4\cdot0.864 = 861$ kW.

## 3. Synchronous Machines
**c)** The smallest possible excitation for 1 MW puts the motor exactly at the limit $\delta = 90^\circ$:

$$E_{min} = \frac{10^6\cdot95}{3\cdot3984} = 7949\ \text{V}, \qquad \frac{7949}{6843} = 1.16$$

Without saturation $E$ is proportional to $I_f$, so the field current must rise by at least 16 %. In practice one needs more, because there is no stability margin at $90^\circ$.

**d)** For given power the current is smallest at unity power factor: $I = 700\,000/(3\cdot3984) = 58.6$ A. Then $E = \sqrt{3984^2 + (95\cdot58.6)^2} = 6843$ V per phase, or 11.85 kV line to line. This is the excitation of part a), so the motor already worked at its minimum current.

## 4. Example
$V = 22/\sqrt3 = 12.70$ kV. The synchronous reactance is not given on the slide, so numbers for $E$ and $\delta$ need an assumption.

**a)** $I = \frac{300\cdot10^6}{3\cdot12\,702\cdot0.8} = 9841$ A at $-36.9^\circ$, and $\vec E = \vec V + jX_s\vec I$. If $X_s$ were 1 per unit, that is $22^2/500 = 0.968\ \Omega$: $\vec E = 19.93\angle22.5^\circ$ kV per phase.

**b)** $\sin\delta = \frac{PX_s}{3VE} = \frac{300\cdot10^6\cdot0.968}{3\cdot12\,702\cdot19\,932} = 0.382$, so $\delta = 22.5^\circ$, the same.

**c)** At unity $I = 7873$ A and $\vec E = 12.70+j7.62 = 14.81\angle31.0^\circ$ kV. Less excitation at the same power gives a smaller $E$ and a larger load angle, because $E\sin\delta$ stays constant.

## 5. 2019 Final
**a)** From $n_s = 120f/p$: $p = 120\cdot50/50 = 120$ poles, or 60 pole pairs.

One mechanical turn therefore contains 60 electrical periods. Such a slow machine with many poles is typical for a hydroelectric plant, and salient poles are the natural construction.

## 6. Assume the generator supplies 1.2 MVA at unity power factor.
**d)** With a salient rotor, split the current into two parts: $I_q$ in phase with $E_f$ and $I_d$ perpendicular to it.

$$\vec E_f = \vec V + jX_d\vec I_d + jX_q\vec I_q$$

To find the direction of $E_f$, draw $\vec V + jX_q\vec I_a$. This auxiliary phasor lies on the q axis. Then split $\vec I_a$ and complete the diagram.

The reactances differ because the air gap differs. The d axis goes through the pole centre with a short gap and low reluctance, so $X_d$ is large. The q axis lies between the poles with a long gap, so $X_q$ is smaller. In a cylindrical machine both are nearly equal.

## 7. Assume the generator supplies 1.2 MVA at unity power factor.
**e)** $V = 690/\sqrt3 = 398.4$ V and $I_a = \frac{1.2\cdot10^6}{\sqrt3\cdot690} = 1004$ A in phase with $V$.

- $\tan\delta = \frac{X_qI_a}{V} = \frac{70.3}{398.4}$, so $\delta = 10.0^\circ$.
- $I_d = I_a\sin\delta = 174.5$ A.
- $E_f = V\cos\delta + X_dI_d = 392.3+17.4 = 409.8$ V per phase, or 710 V line to line.

**f)** $\omega_m = 2\pi\cdot50/60 = 5.236$ rad/s. Without losses $T = 1.2\cdot10^6/5.236 = 229$ kNm.

Check: $3\left[\frac{VE_f}{X_d}\sin\delta + \frac{V^2}{2}\left(\frac1{X_q}-\frac1{X_d}\right)\sin2\delta\right] = 1.20$ MW. Usual mistake: using $2\pi\cdot50$ rad/s, the electrical frequency.

## 8. Solutions-1
The official solutions are on ODTUClass. The numerical results for comparison are in the notes of the previous slides. Solve the problems on paper first, always with a phasor diagram: it shows at once whether an angle has the wrong sign.
