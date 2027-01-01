---
title: "Control circuit basics"
description: "How Circuit Simulator models contacts, coils, potentials and current flow, and what the colours on the sheet mean."
---

# Control circuit basics

A control circuit switches coils. A push button or a sensor closes a contact, the contact lets current through a contactor coil, and the contactor switches the load: a motor, a lamp, a heater. This page explains the building blocks and how they behave in Circuit Simulator. The shipped example **Latch (start here)** shows all of them in one small circuit.

<figure markdown="span">
  ![A running control circuit: energised wires in colour, current flow dots, a lamp lit](../assets/media/light/simulation-flow.png){ width="600" }
</figure>

## Potentials and wire colours

Every wire carries a potential. While the simulation runs, Circuit Simulator colours each wire by the voltage on it, so you see at a glance where the voltage is.

| Potential | Meaning | Colour |
|---|---|---|
| L1, L2, L3 | the three phases of the mains | brown, black, grey |
| N | neutral conductor | blue |
| PE | protective earth | green and yellow |
| DC + | the positive pole of a DC supply, for example 24 V | red |
| DC 0 V (M) | the 0 V pole of a DC supply | dark blue |

- A wire without voltage is grey.
- An AC wire takes the colour of the phase it is closest to.
- N, PE and M are drawn in full colour only when a voltage is on them, for example after a fault.
- **Simulation › Overlays › Legend** shows these colours in the corner of the sheet.
- **Simulation › Overlays › Current flow** shows moving dots along the wires that carry current. The dots run in the direction of the current.

You can change the colours in **Tools › Settings**, page **Simulation › Simulation colours**.

## NO and NC contacts

A contact has two states: open or closed.

- A **normally open** contact (NO) is open at rest. It closes when it is operated. Use it to start something.
- A **normally closed** contact (NC) is closed at rest. It opens when it is operated. Use it to stop something, because a broken wire then also stops the circuit.

In the library you find both kinds as push buttons, switches, position switches and sensors, and as aux contacts of contactors. While the simulation runs, a click on a push button presses it for as long as you hold the mouse button. **Shift+click** holds it pressed. A click on a switch changes its position.

## Coils and contactors

A contactor has a coil (terminals A1 and A2) and contacts. The contacts carry the same tag as the coil, for example *K1*. They switch when the coil switches.

- The coil pulls in when its voltage reaches 70 % of its rated voltage, and drops out below 50 %.
- Pulling in takes 15 ms, dropping out 10 ms. The contacts follow after that time.
- The rated voltage is 24 V by default. You can choose 12, 24, 48, 110, 230 or 400 V in the **Properties** panel.

To give a coil a contact, place a **Main contacts 3-pole** or an **Aux contact NO** / **Aux contact NC** and bind it to the coil with **Bind** (key ++b++). Under the coil, the contact mirror lists where its contacts are.

A **timer relay** is a coil with a delay. The **Timer on-delay** switches its contacts once it has been energised for the delay. The **Timer off-delay** releases its contacts once it has been de-energised for the delay.

## Latching (self-hold)

A push button springs back when you let go. To keep a contactor on after a short press, an NO contact of the contactor itself is wired in parallel to the start button. Once the coil is on, this contact holds it on. An NC stop button in series breaks the circuit and the contactor drops out.

Try it with the example:

1. Choose **File › Open Example › Getting started › Latch (start here)**. It is a 24 V DC control circuit.
2. Press ++space++ to start the simulation.
3. Click the start button **S2**. The contactor **K1** pulls in and stays on after you let go: its own NO contact holds it. The motor **M1** runs.
4. K1 also starts the timer relay **T1**. After 3 s the lamp **H1** lights.
5. Click the stop button **S1**. K1 drops out, and the motor and the lamp go off.
6. Press ++space++ again to stop the simulation.

## Interlocking

Two contactors that must never be on together, for example for left and right or for star and delta, lock each other out. Each coil gets an NC contact of the other contactor in its circuit. While one is on, its NC contact keeps the other off. The [star-delta starter](star-delta.md) uses this interlock between its star and its delta contactor.

## Related pages

- [Star-delta starter](star-delta.md): latching, interlocking and a timer in one motor starter.
- [Protection devices](protection-devices.md): fuses, breakers and overload relays.
- [Electrical parts](parts.md): every part of the library.
- [Running a simulation](../app/running-a-simulation.md): start, pause and step.
