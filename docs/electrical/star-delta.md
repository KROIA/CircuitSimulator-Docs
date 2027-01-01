---
title: "Star-delta starter"
description: "Build and run a star-delta motor starter with a timer, then watch the switch-over in the timing diagram."
---

# Star-delta starter

A three-phase motor that is switched straight onto the mains draws a very high starting current. A star-delta starter reduces it. The motor starts in **star**: each winding gets only the phase voltage, 230 V instead of 400 V, and the motor draws a third of the current it would draw in delta. After a few seconds, when the motor has run up, the starter switches it to **delta**, where it runs at full power.

This page walks you through the shipped example **Star-delta**. It takes about ten minutes.

<figure markdown="span">
  ![The star-delta example while the motor runs in delta; the wires are coloured by potential](../assets/media/light/stardelta-delta.png){ width="600" }
</figure>

## Before you start

You should know what NO and NC contacts, coils, latching and interlocking are. See [Control circuit basics](control-circuits.md).

## The devices

| Tag | Part | Job |
|---|---|---|
| Q0 | Motor protection switch 3-pole | switches the motor circuit on and protects the motor; its aux contact 13-14 is placed |
| S1 | Pushbutton NO | start |
| S0 | Pushbutton NC | stop |
| K1 | Contactor / relay coil with main contacts | main contactor; holds itself with its own NO contact |
| K2 | Contactor / relay coil with main contacts | star contactor: joins the ends of the three windings |
| K3 | Contactor / relay coil with main contacts | delta contactor: joins each winding to the next phase |
| T1 | Timer on-delay | switches from star to delta after its delay of 3 s |
| M1 | Motor 3~ Y/Δ (6 terminals) | the motor, at half of its rated load |

The control circuit runs on 24 V DC.

## How the control circuit works

- K1 holds itself, as in the [latch](control-circuits.md#latching-self-hold).
- The coil of K2 is fed through an NC contact of T1 and an NC contact of K3.
- The coil of K3 is fed through an NO contact of T1 and an NC contact of K2.

So K2 and K3 lock each other out: the NC contact of one keeps the other off. The star and the delta contactor are never on at the same time. If they were, they would short the mains.

## Run it

1. Choose **File › Open Example › Electrical › Star-delta**.
2. Press ++space++ to start the simulation.
3. Click **Q0** to switch it on. Like every breaker, it starts switched off.
4. Click the start button **S1**. K1 and K2 pull in, and M1 runs in star. T1 starts its delay.

    <figure markdown="span">
      ![The example running in star, with the scene tab Line beside it](../assets/media/light/stardelta-star.png){ width="600" }
    </figure>

5. After 3 s T1 switches. Its NC contact drops K2 out. The NC contact of K2 closes again, and together with the NO contact of T1 it lets K3 pull in. M1 now runs in delta.
6. Click the stop button **S0**. K1 and K3 drop out, and the motor stops. Q0 stays on.
7. Press ++space++ again to stop the simulation.

The example also has a scene tab, **Line**: the motor's speed drives a conveyor belt there.

## Watch the switch-over

1. Start the simulation and switch on Q0.
2. Right-click K2 and add its state with **Add to Scope**. Do the same for K3.
3. Click S1 and wait until the motor runs in delta.
4. The **Scope** shows K2 going off and K3 going on a moment later. The gap between them is the interlock at work.

See [Scope and timing diagram](../app/scope-and-timing-diagram.md) for more about the Scope.

## Try this

- **Change the delay.** Stop the simulation, select T1 and change **Delay** in the **Properties** panel. A short delay switches to delta before the motor has run up.
- **Watch the current.** Select M1 while the simulation runs. The **Properties** panel shows its live values and its power. Compare the current in star and in delta.

## Related pages

- [Protection devices](protection-devices.md): the motor protection switch and the overload relay.
- [Star-delta on a PLC](../plc/star-delta-on-a-plc.md): the same starter with a PLC program instead of a timer relay.
- [Logic parts](../logic/parts.md): the example **Star-delta with logic timers** does it with logic blocks.
