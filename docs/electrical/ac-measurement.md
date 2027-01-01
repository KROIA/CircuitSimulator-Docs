---
title: "AC measurement, power and phasors"
description: "Measure voltages and currents in AC circuits and read power and phasor values."
---

# AC measurement, power and phasors

In a DC circuit, voltage times current gives the power. In an AC circuit it is not that simple. A coil or a capacitor shifts the current against the voltage. Part of the current then only swings back and forth and does no work. That is why AC power has three values:

- **Active power P** (W) does the work: heat, light, turning a motor.
- **Reactive power Q** (var) swings between the source and the coils or capacitors. A coil takes positive Q, a capacitor negative Q.
- **Apparent power S** (VA) is voltage times current. The wires and the supply must carry it.

The **power factor cos φ** is P divided by S. A resistor has cos φ = 1. A motor typically has less, for example 0.8.

Circuit Simulator shows AC values as RMS values, as a real meter does. The mains runs at 50 Hz.

## Three ways to measure

| Way | What you get | When to use it |
|---|---|---|
| A measuring instrument on the sheet | a voltmeter, ammeter, wattmeter or multimeter shows its reading on its symbol | the reading belongs to the circuit, as on a test bench |
| The **Measure** tool | the voltage between two points you click | a quick check, like with two test leads |
| The **Properties** panel and the **Phasors** panel | live values, P, Q, S and cos φ of a part, and its phasor diagram | to understand what a part does |

All three need a running simulation.

## Measuring instruments

The library group **Measuring instruments** has four instruments, tag P:

- **Voltmeter**: shows the voltage from + to −. It has 10 MΩ inside, so it hardly loads the circuit.
- **Ammeter**: shows the current from + to −. Wire it in series, like a real one.
- **Wattmeter 1~**: the current path I+ to I− goes in series, the voltage path U+ to U− in parallel. It shows the active power P in W.
- **Multimeter**: pins COM, V/Ω and A. Set the **Measuring mode** in the **Properties** panel: V DC, V AC, A, Resistance Ω or Continuity. You can change the mode while the simulation runs.

A voltmeter or ammeter shows the DC value when there is only DC. With an AC part it shows the RMS value. The multimeter in V DC shows only the DC part, in V AC only the AC part.

!!! note "Resistance and continuity"
    Like a real meter, the multimeter measures resistance and continuity only in a circuit without voltage. If there is a voltage on the pins, it shows a dash instead of a value. Continuity means less than 50 Ω. Above 40 MΩ it shows **OL**.

## The Measure tool

1. Start the simulation with ++space++.
2. Choose **Simulation › Measuring › Measure**, or press ++p++.
3. Click the point for the red lead: a pin or a wire.
4. Click the point for the black lead.

The reading shows beside the black lead and in the status bar, for example *230 V AC*. A mixed voltage shows both parts, the DC part and the RMS value of the AC part. Click the red lead again for the next measurement. ++esc++ drops the red lead.

## Power in the Properties panel

While the simulation runs, select a part. The **Properties** panel shows:

- **Live values**: the voltage at each pin.
- **Power**: **Active power P**, **Reactive power Q**, **Apparent power S** and **Power factor cos φ**.

The **Power** group appears for parts that take or deliver power, such as resistors, coils, capacitors, motors, lamps and sources. Contacts, terminals and protection devices have none.

<figure markdown="span">
  ![The AC measurement example with instruments, and the power values of a part in the Properties panel](../assets/media/light/ac-measurement.png){ width="600" }
</figure>

To follow a value over time, right-click the part while the simulation runs and choose **Add to Scope**. See [Scope and timing diagram](../app/scope-and-timing-diagram.md).

## The Phasors panel

A phasor is an arrow for an AC value. Its length is the RMS value, its angle the phase shift. Voltage and current of a resistor point the same way. With a coil the current lags the voltage by up to 90°. With a capacitor it leads.

1. Start the simulation.
2. Choose **Simulation › Measuring › Phasors**. The **Phasors** panel opens.
3. Select a part or a wire.

The panel draws the voltages against the reference (0 V) and the currents of the selected part. A table below lists each phasor with its magnitude and angle. If the part carries no AC, the panel says so.

<figure markdown="span">
  ![The Phasors panel with the phasors of the motor M1](../assets/media/light/phasors.png){ width="600" }
</figure>

To save the diagram as an image, click **Export Phasors** in the **Phasors** panel. You can save it as SVG or PNG. The button is only in the panel, not in the ribbon.

## Try it in the example

The example has a 230 V supply with a circuit breaker F1. The ammeter P1 and the wattmeter P2 measure the total current and power, and the voltmeter P3 the supply voltage. Four switches add one branch each.

1. Choose **File › Open Example › Electrical › AC measurement**.
2. Press ++space++ to start the simulation.
3. Click **F1** to switch on the supply. P3 shows 230 V.
4. Click **S1**. The resistor R1 and the rheostat R2 draw about 1.53 A. P2 shows about 353 W: with a resistor, P equals U × I.
5. Click **S2**. The coil R3 adds reactive power (about 168 var). The current on P1 rises, but the power on P2 rises only a little.
6. Click **S3**. The capacitor C1 adds about −166 var. It cancels most of the coil's reactive power, so the total current on P1 drops again. This is how power factor correction works.
7. Click **S4**. The motor M1 starts. Select it: the **Properties** panel shows about 48 W at cos φ 0.8, and P5 measures its current of about 0.26 A.
8. Point at the rheostat R2 and turn the mouse wheel. This moves its wiper and changes its resistance. Watch P1 and P2 change.
9. Select M1 and open the **Phasors** panel to see how its current lags the voltage.

## Related pages

- [Protection devices](protection-devices.md): the circuit breaker F1.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): values over time.
- [Signals and measurements](../reference/signals-and-measurements.md): the signal names of the instruments.
- [Electrical parts](parts.md): the instruments and passive components of the library.
