---
title: "PLC"
description: "Simulate a PLC: a CPU with I/O modules on the Electrical sheet, its program in Ladder, FBD, GRAFCET or Structured Text, the scan cycle, monitoring and forcing."
---

# PLC

The PLC domain simulates a programmable logic controller. The **CPU** and its **I/O modules** are parts on the Electrical sheet. You wire them to buttons, contactors and lamps. The program lives on **program sheets** that belong to the CPU. You draw it in **Ladder** (LAD), **FBD** or **GRAFCET**, or you write it in **Structured Text** (ST). The CPU runs it in a fixed scan cycle: read the inputs, run the program, write the outputs.

<figure markdown="span">
  ![The program sheet PLC A1 of the example Star-delta on a PLC while the motor runs in star](../assets/media/light/plc-monitor.png){ width="600" }
</figure>

## What the PLC domain covers

- **Hardware**: CPU 24 V DC, DI 8, DQ 8 (0.5 A), DQ 4 relay, AI 2 and AQ 2 (0–10 V). The CPU and its modules are one device with one tag, for example `A1`.
- **Addresses**: `%I0.0`, `%Q0.0`, `%M0.0`, words `%IW64`, double words `%MD8`. Outside the program you write `A1.%Q0.0` or `A1."Start"`. An address typed without `%`, such as `I0.1`, is stored as `%I0.1`.
- **Symbol table**: names for addresses. **Symbols from Wiring** fills it from the wiring.
- **Ladder and FBD**: contacts, coils, edges, timers, counters, flip-flops, compare, math and scaling.
- **GRAFCET** (since 0.19): sequences with steps, transitions, actions, alternative and parallel branches and jumps; step variables `X3` and `X3.T`.
- **Structured Text** (since 0.19): ST blocks with IF, CASE and loops, written in the ST editor with completion and live values.
- **Simulation**: scan cycle, RUN/STOP with cold restart, monitoring, forcing, PLC operands and steps in the Scope.
- **Checks and reports**: PLC checks when the simulation starts, and the I/O list of every module.

## Where to find the I/O list

The I/O list shows each channel with its address, symbol, module, terminal and what is connected.

- **File › Export...** puts it into a print or a PDF, together with the sheets.
- **File › Export Reports...** saves it as an Excel workbook or a CSV file.
- **Tools › PLC › I/O List...** opens the same export, with the I/O list already chosen.

## Get started

The quickest start is **New PLC Project** on the start page, or **File › New › PLC Project**. You get a CPU with a DI 8 and a DQ 8. The CPU is already supplied, and its program sheet is open.

All details are on the feature page [PLC](../features/plc.md).

## Start here

<div class="grid cards" markdown>

-   :material-ladder:{ .lg .middle } **[Star-delta on a PLC](star-delta-on-a-plc.md)**

    ---

    Tutorial: the star-delta starter with a PLC, its symbol table and five Ladder networks; monitor and force it.

-   :material-traffic-light:{ .lg .middle } **[A pedestrian crossing in GRAFCET](pedestrian-crossing-grafcet.md)**

    ---

    Tutorial: a pedestrian crossing as one GRAFCET chart; watch the steps, record them in the Scope, force night mode.

-   :material-sitemap:{ .lg .middle } **[GRAFCET](grafcet.md)**

    ---

    Steps, transitions, receptivities, actions with qualifiers, branches, AND bars, jumps and how a chart runs.

-   :material-code-braces:{ .lg .middle } **[Structured Text](../app/structured-text.md)**

    ---

    The ST block, the ST editor, the ST language of this version and the example Tank level (ST).

-   :material-memory:{ .lg .middle } **[PLC feature](../features/plc.md)**

    ---

    Hardware, addresses, symbol table, Ladder and FBD, scan cycle, forcing, I/O list and license.

</div>

## Related pages

- [Digital logic](../logic/index.md): logic circuits with interface pairs, without a scan cycle.
- [Star-delta starter](../electrical/star-delta.md): the same starter with a timer relay.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): record PLC operands over time.
