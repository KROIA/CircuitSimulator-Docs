---
title: "Digital logic"
description: "Simulate digital logic: gates, flip-flops, counters, timers and IEC function blocks, on their own or driving a control circuit."
---

# Digital logic

The logic domain simulates digital circuits event by event: gates, flip-flops, counters, timers and the IEC 61131-3 function blocks. Logic parts sit on the same sheets as electrical parts. Bridges connect the two, so a logic circuit can read a push button and switch a contactor.

<figure markdown="span">
  ![The traffic-light example running, with the three outputs in the scope](../assets/media/light/logic-traffic-scope.png){ width="600" }
</figure>

## What the logic domain covers

- **Signals**: a bit, an integer or a real number. A bit can also be X (undefined) or Z (open). See [Logic signals and values](signals-and-values.md).
- **Gates**: AND, OR, NAND, NOR with 2 to 8 inputs, XOR and NOT.
- **IEC function blocks**: 32 blocks: TON, TOF, TP, CTU, CTD, SR, RS, R_TRIG, F_TRIG, compare, arithmetic and type conversions. See [IEC function blocks](iec-function-blocks.md).
- **Operating and display**: logic switches and buttons, constants, clock generators, indicators and numeric displays.
- **Bridges**: an electrical signal into logic, and a logic output that drives a coil. See [Connecting logic](connecting-logic.md).

## Start here

<div class="grid cards" markdown>

-   :material-gate-and:{ .lg .middle } **[Logic circuits](logic-circuits.md)**

    ---

    Place gates, connect them and watch the values change.

-   :material-timer-outline:{ .lg .middle } **[IEC function blocks](iec-function-blocks.md)**

    ---

    Timers, counters and edge detectors as in a PLC.

-   :material-transit-connection-variant:{ .lg .middle } **[Connecting logic](connecting-logic.md)**

    ---

    Let logic read buttons and switch contactors.

</div>

## Related pages

- [Logic parts](parts.md): every logic part with its inputs, outputs and parameters.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): record logic signals over time.
- [Roadmap](../roadmap.md): PLC blocks and GRAFCET are planned.
