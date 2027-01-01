---
title: "Digital logic"
description: "Simulate digital logic: gates, flip-flops, counters, timers and IEC function blocks, on their own or driving a control circuit."
---

# Digital logic

The logic domain simulates digital circuits event by event: gates, flip-flops, counters, timers and the IEC 61131-3 function blocks. Each sheet has one domain: **Electrical** or **Logic**. Logic parts go on Logic sheets, electrical parts on Electrical sheets. Interface pairs connect the two, so a logic circuit can read a push button and switch a contactor.

<figure markdown="span">
  ![The traffic-light example running, with the three outputs in the scope](../assets/media/light/logic-traffic-scope.png){ width="600" }
</figure>

## What the logic domain covers

- **Signals**: a bit, an integer or a real number. A bit can also be X (undefined) or Z (open). See [Logic signals and values](signals-and-values.md).
- **Gates**: AND, OR, NAND, NOR with 2 to 8 inputs, XOR and NOT.
- **IEC function blocks**: 32 blocks: TON, TOF, TP, CTU, CTD, SR, RS, R_TRIG, F_TRIG, compare, arithmetic and type conversions. See [IEC function blocks](iec-function-blocks.md).
- **Operating and display**: logic switches and buttons, constants, clock generators, indicators and numeric displays.
- **Interface pairs**: one device with an electrical side on an Electrical sheet and a logic side on a Logic sheet. A digital input brings an electrical signal into logic; a digital output or relay output drives a coil. See [Connecting logic](connecting-logic.md).
- **Older projects**: a project from Circuit Simulator 0.11.0 or older with logic and electrical parts on one sheet is split when it opens. Its bridge parts (the old links between logic and electrical parts) become interface pairs.

## Start here

<div class="grid cards" markdown>

-   :material-electric-switch:{ .lg .middle } **[PLC input to contactor](plc-input-to-contactor.md)**

    ---

    Tutorial: a pushbutton through a digital input, a pulse timer and a contactor coil through a digital output.

-   :material-gate-and:{ .lg .middle } **[Logic circuits](logic-circuits.md)**

    ---

    Place gates, connect them and watch the values change.

-   :material-timer-outline:{ .lg .middle } **[IEC function blocks](iec-function-blocks.md)**

    ---

    Timers, counters and edge detectors as in a PLC.

-   :material-transit-connection-variant:{ .lg .middle } **[Connecting logic](connecting-logic.md)**

    ---

    Interface pairs: let logic read buttons and switch contactors.

-   :material-sine-wave:{ .lg .middle } **[Logic signals and values](signals-and-values.md)**

    ---

    Bits, integers and real numbers, and what X and Z mean.

</div>

## Related pages

- [Logic parts](parts.md): every logic part with its inputs, outputs and parameters.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): record logic signals over time.
- [PLC](../plc/index.md): a PLC CPU with I/O modules and its program in Ladder, FBD, GRAFCET or Structured Text.
