## 2. Introduction to Power Processing
A power converter stands between a source and a load and changes the form of the electrical power: its voltage, current or frequency.

The figure shows one example, four switches between a 48 V battery and a load of 4 Ω.

- **Power input and output.** Almost all of the input power reaches the load. The orange arrows show it, here for an efficiency of 96 %.
- **Switching converter.** At every moment two switches are closed. They connect the load to $+48$ V or to $-48$ V. The filter keeps only the average of these pulses.
- **Control input.** This is only a signal. It decides when the switches open and close.

Change the control input and leave everything else as it is. *Constant* gives a positive DC voltage, *Negative* a negative one, *Sine* gives AC. *Size* sets the amplitude. The circuit is the same in all cases.

The semiconductor devices work only fully on or fully off, because in both states they lose very little power. The next lecture shows this with numbers. The switching frequency is drawn very low here, to make the pulses visible.

## 3. Different Source Voltage Characteristics
The source decides the first stage of a converter.

- **DC:** batteries, solar panels, or a DC bus. The voltage is rarely constant. A battery voltage falls as it discharges, and a panel voltage changes with sun and temperature.
- **Single-phase AC:** a supply for the whole world must accept roughly 110 to 240 V and both 50 and 60 Hz.
- **Three-phase AC:** used for higher power, because the power flow is constant and the line current is smaller.

Always design for the range of the source, not for its nominal value.

The two AC plots have the same scale. A supply for 230 V sees a peak of 325 V, a supply for 110 V only 156 V, and the period changes from 20 ms to 16.7 ms.

## 4. Different Requirements at the Output
The load decides the last stage.

- **Regulated DC** feeds electronics: the voltage must stay constant when the load or the input changes.
- **Adjustable DC** feeds battery chargers and DC motors.
- **AC with constant frequency and variable magnitude** suits heaters, dimmers and soft starters.
- **AC with variable frequency and magnitude** feeds AC motors. The speed follows the frequency, and the voltage must change with it to keep the flux constant.

The plots follow the clicks. The first output does not move although the load current steps. The third is a soft start: only the height changes. The fourth is the start of an AC motor: the peak grows in proportion to the frequency, from about a fifth to the full value.

## 5. Control is almost always needed
A converter without control gives an output that moves with the input voltage and the load. Control measures the output and corrects the switching.

- **Voltage regulation** keeps the output at its reference.
- **Overload protection** limits the current within microseconds, because semiconductors have a very small thermal mass.
- **Power quality** means drawing a current close to a sine from the grid.
- **Frequency:** a grid inverter must lock to the grid frequency, while a motor drive must set its own frequency.

## 6. Control is almost always needed
The controller uses two kinds of information.

**Feedback** measures the output and compares it with the reference. It corrects every error, whatever the cause, but only after the error has appeared. **Feedforward** measures the input and corrects before the output changes, but it only knows about the disturbance it measures and depends on a good model.

Good supplies use both. The controller output is the control input of the converter, usually the duty ratio of the switches.

## 7. Classification wrt Switching Characteristics
The question is what turns the switch off.

- **Line-frequency converters:** the grid voltage itself reverses and stops the current. Diodes turn off by themselves, so the switching frequency is 50 or 60 Hz. This is natural commutation.
- **Switching converters:** a transistor is turned off by its gate signal while current flows. This is forced commutation. It allows tens or hundreds of kHz and small filters, but each switching costs energy.
- **Resonant converters:** an LC circuit brings the voltage or the current to zero just before the switching instant, so the switching loss almost disappears.

The plots show the voltage and the current of one switch.

- **Top:** a diode with a resistive load. The current falls to zero together with the grid voltage, and then the diode blocks.
- **Middle:** at each transition the switch has voltage and current at the same time. The orange area is the lost energy. The lecture on basics calculates it.
- **Bottom:** an LC circuit shapes the current into a half sine. The switch closes and opens at zero current, so there is no overlap. The price is a higher peak current for the same average.

The times on the right are typical values.

## 8. Basic Building Blocks
Two letters describe a converter: input form and output form.

- **AC/DC, rectifier:** the subject of the first part of this course.
- **DC/AC, inverter:** motor drives, solar and wind power, uninterruptible supplies.
- **DC/DC:** the core of nearly every power supply.
- **AC/AC:** a cycloconverter makes a lower frequency directly from the grid. Most drives today use rectifier and inverter with a DC link between them instead.

Large systems are chains of these blocks. Look for them in the examples at the end of this lecture.

Each picture shows the input wave, the symbol of the converter, and the output wave before any filter. The rectifier turns the negative half cycles up. The inverter output jumps between two levels, and its local average, the black curve, is a sine. The cycloconverter connects its output to one of three input phases at a time, so that the average follows a slow sine. You can see that a power electronic output is never perfect. A filter or the inductance of the load does the rest.

## 9. What are the desired factors?
Efficiency is output power divided by input power. The curves compare the same AC/DC converter with a silicon and with a silicon carbide MOSFET.

At 73 W the silicon version reaches about 77 % and the SiC version about 83.5 %. The loss is

$$P_{loss} = P_{out}\left(\frac{1}{\eta}-1\right)$$

which gives about 21.7 W and 14.4 W. So 6 points of efficiency remove one third of the heat. This is the useful way to read efficiency: the heat sink and the size of the converter follow the loss, not the efficiency.

## 10. What are the desired factors?
Power density is power divided by volume. A 150 kW drive with 23 kW per litre fills only about 6.5 litres.

Two things make a converter small. A high switching frequency reduces the inductors, capacitors and transformers, because they store energy for a shorter time. A high efficiency reduces the cooling. The two goals fight each other, since every switching action costs energy. Faster devices such as SiC and GaN improve both at once.

## 11. What are the desired factors?
Reliability means the supply keeps working for its whole life, and quality means clean output and input waveforms.

This unit contains two complete AC/DC supplies, a primary and a backup. Diodes connect both outputs to the load. If one supply fails, its diode blocks, so the faulty unit cannot pull down the output and the other one carries the load. The idea is called redundancy. The diodes cost some efficiency because of their voltage drop.

## 12. What are the desired factors?
Both boards do the same job: they turn the AC line into a low DC voltage for a laptop. The original charger on one side contains many more parts than the cheap copy. The extra parts go into filtering, power factor correction, protection, and larger insulation distances between the line side and the user side.

Low cost is always a goal, but a cheap supply often saves on exactly the parts that you do not notice until something fails. Compare products with the same function and safety, not only with the same power rating.

## 13. Applications of Power Electronics
At the lowest end, below 1 W, the converter becomes part of the chip. Portable and wearable devices need several supply voltages from one small battery.

At this power the losses of the control circuit and the leakage currents dominate, because they do not shrink with the load. Inductors made by micro-fabrication allow a converter with a height of a fraction of a millimetre, but it must switch at several MHz since such inductors have a very small inductance.

## 14. Applications of Power Electronics
Around 100 W to 1 kW you find the supplies of computers, televisions, medical and laboratory equipment. A typical unit has a rectifier, power factor correction, an isolated DC/DC converter and an output filter.

The transformer inside works at a high frequency, often 50 to 200 kHz. It provides safety isolation and is far smaller than a 50 Hz transformer of the same power.

## 15. Applications of Power Electronics
Industrial drives feed motors from the grid through a rectifier, a DC link and an inverter. They range from less than a kilowatt to megawatts.

The gain is energy. In a pump or fan the power falls approximately with the cube of the speed. At 80 % speed the power is only $0.8^3 = 0.51$ of the rated value, whereas a throttled valve would waste the difference.

## 16. Applications of Power Electronics
High-voltage DC lines carry bulk power over long distances. No reactive current flows in a DC line, so the cable or line capacitance does not limit the distance, and two grids with different frequency or phase can be connected.

The hall contains the converter valves. No single semiconductor blocks hundreds of kilovolts, so many devices are connected in series and hang from the ceiling, insulated from the ground. High voltage keeps the current and the $I^2R$ loss small.

## 17. You need to consider many aspects
A converter is more than its circuit diagram. The heat must leave the devices, the magnetics must not saturate, the control must be stable, and the product must pass safety and interference tests. The next slide shows the fields involved.

## 18. You need to consider many aspects
The figure shows one motor drive. Each part of it belongs to a field that you study in another course.

Follow the power in the lower row, from left to right:

- **Power systems:** the three-phase grid. The converter must not disturb it.
- **Electromagnetics:** the inductors in the three phases, their core and their stray fields.
- **Circuit theory:** the diode rectifier, the DC capacitor and the inverter with six transistors.
- **Electric machines:** the motor, which is the load.
- **Solid state physics:** the layers inside each transistor. They set its limits.

Then follow the green signals back, from right to left:

- **Signal processing:** the motor current is measured and sampled.
- **Systems and control:** the controller compares it with the wanted value.
- **Electronics:** the gate driver turns the transistors on and off.

**Simulation and computing** tests the whole design before it is built. Thermal and mechanical design belong on this list too.

## 19. Examples
The next slides look inside four products: a phone charger, a laptop, an electric car, and renewable energy plants. For each one, ask which of the four building blocks it contains and in what order.

## 20. Phone Charger
The phone needs a low DC voltage, typically 5 V, from a 230 V AC line. A good answer is this chain:

1. Input filter, so that the switching noise stays out of the grid.
2. Diode bridge with capacitor: AC to about 325 V DC.
3. Isolated DC/DC converter, usually a flyback, with a high-frequency transformer. It gives the isolation that protects the user.
4. Output rectifier and capacitor.
5. Feedback from the output, sent across the isolation barrier.

Why not use a 50 Hz transformer first? It would work, but it would be several times larger and heavier.

## 21. Power Electronics in a Laptop
Start from what the laptop needs. The battery must be charged from the AC line, and the processor, display and drive need different voltages from the battery.

So you need an AC/DC converter in the external adapter and several DC/DC converters inside the case. The processor supply is the hardest one: about 1 V at tens of amperes. The next slide shows one solution.

## 22. Main Blocks (and other PE components)
The charger is a PWM rectifier. It accepts any line voltage from 85 to 265 V and draws a current close to a sine. The lithium battery sits on the DC bus and supplies everything when the line is absent.

- An **inverter** makes AC for the display backlight.
- A **buck converter** lowers the voltage for the processor.
- A **boost converter** raises the voltage for the disk drive.

The dashed lines are control signals. The power management unit decides how the battery is charged and which converters run, so that the battery lasts longer.

## 23. Inside a Laptop Charger
Follow the power through the photograph from the input at the lower right. The AC line passes a fuse, filter capacitors and inductors, then the bridge rectifier. A boost stage corrects the power factor and charges the PFC capacitor. A resonant converter with two drive transistors feeds the transformer, and diodes and filter capacitors on the secondary side form the DC output.

The isolation boundary divides the board. Only the transformer and the optoisolator cross it: one carries power, the other the feedback signal. A designer keeps a clear distance between the two sides for safety.

## 24. Power Electronics in an Electric Car
Before you turn the page, list the converters an electric car needs. Think about the battery and grid, the battery and motor, and the battery and the ordinary 12 V equipment such as lights and controllers.

## 25. Power Electronics in an Electric Car
The car is seen from above, with its front on the left. This concept has one motor with its own inverter at each wheel, which gives independent torque control.

- The **battery** feeds the orange bus. All converters are connected to it.
- Each **inverter** makes three-phase AC with variable frequency and voltage. When the car brakes, the power flows back and the battery is charged.
- The **charger** at the back is a rectifier fed from the three-phase line.
- The **dc-dc converter** feeds the green low-voltage bus for the electronics.

The dotted control bus connects the system controller with every converter. Many real cars use one or two motors instead of four, but the converters are the same.

## 26. Grid Connected PV System
The box on the wall is a string inverter. The cables below it come from the solar panels as DC, and the output goes to the AC grid. Panels are connected in series until the voltage is high enough, often several hundred volts, so that the current and the cable loss stay small.

## 27. Grid Connected PV System
Power flows from the panels through a boost converter and an inverter to the grid.

The boost converter has two jobs: it raises the panel voltage and it holds the panel at the point of maximum power. The *perturb and observe* method changes the operating voltage a little and checks the power. If the power rises, it continues in the same direction; if not, it turns back.

The inverter uses sinusoidal pulse width modulation. The phase-locked loop (PLL) measures the phase angle of the grid, so the injected current is in phase with the grid voltage. The PLL carries a signal only, no power.

## 28. Wind Turbine
A wind turbine should change its speed with the wind to capture the most energy, but the grid frequency is fixed. A generator connected directly to the grid would force an almost constant speed. Power electronics removes this conflict.

## 29. Wind Turbine
The converter has two identical three-phase bridges with a DC capacitor between them. That is why it is called *back-to-back*.

- The **generator side** (left) rectifies the voltage of the permanent magnet generator, whose frequency changes with the wind. It controls the torque and so the speed.
- The **DC capacitor** separates the two sides, so each may have its own frequency and reactive power.
- The **grid side** (right) makes 50 Hz current through a filter inductor and keeps the DC voltage constant.

In each leg, the upper switch signal is $s$ and the lower one is $1-s$. Exactly one of the two is on, since both on would short-circuit the capacitor.

## 30. Back-to-back Converter
Part (a) shows the power path: turbine, gear box, generator, two converters with a DC link, line impedance, grid. The generator side receives a power reference $P_{ref}$ and the grid side a reactive power reference $Q_{ref}$.

Part (b) shows the control. Read one side at a time. A PLL finds the angle of the voltage. Currents are measured and transformed from $abc$ to $\alpha\beta$, where three quantities become two. A proportional-resonant controller PR(s) compares them with the reference, and $G_d(s)$ represents the delay of the modulator. An outer PI controller holds the DC voltage.

Do not try to learn the details now. You will meet each block again in later courses.
