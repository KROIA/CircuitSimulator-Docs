---
title: "Electrical circuits"
description: "Simulate electrical control circuits: contactors, push buttons, lamps, motors, timers and protection devices on AC and DC."
---

# Electrical circuits

Circuit Simulator was built for electrical control circuits, the kind you find in a control cabinet. You draw the schematic, switch it on and operate it with the mouse. Contactors pull in, motors turn, lamps light, fuses and breakers trip. The colours on the sheet show which wire carries which potential and where current flows.

<figure markdown="span">
  ![A star-delta starter while it runs: the motor turns in delta, the wires are coloured by potential](../assets/media/light/stardelta-delta.png){ width="600" }
</figure>

## What the electrical domain covers

- **Sources**: single and three phase mains (L1, L2, L3, N, PE), a DC supply (L+ and M) and a 230 V AC / 24 V DC power supply.
- **Transformers**: single phase and three phase.
- **Control devices**: push buttons, switches, selector and key switches, position switches and sensors, contactors and relays with bound contacts, timer relays.
- **Loads**: lamps in several colours, horns, motors (single phase, three phase and DC) with speed, and a servo drive.
- **Passive components**: resistors, inductors, capacitors, rheostats and potentiometers.
- **Terminals and sockets**: numbered terminals and a socket outlet.
- **Protection**: fuses, circuit breakers, RCDs, overload relays and motor protection switches, with their aux contacts as [subparts](subparts.md).
- **Measurement**: voltmeter, ammeter, multimeter, wattmeter, P/Q/S power, phasors, the scope and the timing diagram.
- **PLC**: a CPU and its I/O modules, see [PLC](../plc/index.md).
- **Damage**: parts can [burn out](damage.md) from overvoltage, overload or switching too fast.

## Start here

<div class="grid cards" markdown>

-   :material-lightbulb-on-outline:{ .lg .middle } **[Control circuit basics](control-circuits.md)**

    ---

    How contacts, coils and potentials behave, and what the colours mean.

-   :material-engine-outline:{ .lg .middle } **[Star-delta starter](star-delta.md)**

    ---

    A complete motor starter with a timer, step by step.

-   :material-shield-alert-outline:{ .lg .middle } **[Protection devices](protection-devices.md)**

    ---

    Fuses, breakers, RCDs and overload relays that trip.

-   :material-sine-wave:{ .lg .middle } **[AC measurement](ac-measurement.md)**

    ---

    Power, power factor and the phasor diagram.

</div>

## Related pages

- [Electrical parts](parts.md): every part of the library, by group.
- [Overload and damage](damage.md): which parts break, and why.
- [Your first circuit](../getting-started/first-circuit.md): draw and run a circuit in a few minutes.
- [Running a simulation](../app/running-a-simulation.md): start, pause and step.
- [Connecting logic to the control circuit](../logic/connecting-logic.md): mix electrical and digital logic.
