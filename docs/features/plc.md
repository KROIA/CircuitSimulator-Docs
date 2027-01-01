---
title: "PLC"
description: "Simulate a PLC: CPU and I/O modules on the schematic, a symbol table, programs in Ladder (LAD), FBD, GRAFCET and Structured Text, a fixed scan cycle, monitoring and forcing."
---

# PLC

With the **PLC** feature, a programmable logic controller runs your control circuit. You place the CPU and its I/O modules on the Electrical sheet, give the addresses names in the **symbol table**, and draw the program in **Ladder** (LAD) or **FBD** on its own **program sheets**. Since version 0.19 the program can also hold **GRAFCET** charts and **Structured Text** (ST) blocks. When you simulate, the program shows its power flow and values, and you can force inputs and outputs.

<figure markdown="span">
  ![The program sheet PLC A1 of the example Star-delta on a PLC while the motor runs in star: the conducting contacts and coils are green, the TON shows its elapsed time](../assets/media/light/plc-monitor.png){ width="800" }
</figure>

## At a glance

- **PLC hardware**: CPU 24 V DC, digital input module DI 8, transistor output module DQ 8 (0.5 A), relay output module DQ 4, analog modules AI 2 and AQ 2 (0–10 V).
- **Addresses** as on a real PLC: `%I0.0`, `%Q1.7`, `%M0.0`, words `%IW64`, double words `%MD8`.
- **Symbol table** per CPU, filled from the wiring with one click.
- **Ladder (LAD) and FBD**: contacts, coils, set and reset coils, edges, TON, TOF, TP, CTU, CTD, CTUD, SR, RS, compare, math, MOVE, NORM_X and SCALE_X.
- **GRAFCET** (IEC 60848): steps, transitions, actions N, S, R, P1, P0, D and L, OR and AND branches, jumps; the step variables `X3` and `X3.T`.
- **Structured Text** (IEC 61131-3): ST blocks with IF, CASE, FOR, WHILE, REPEAT, timers and counters, and an ST editor with completion and live values.
- **Fixed scan cycle**: read inputs, run the networks, write outputs. Tests and grading always give the same result.
- **Monitoring and forcing** while the simulation runs, RUN/STOP, and PLC operands in the Scope.
- **I/O list** in print, PDF, Excel and CSV.

## The hardware

The PLC parts are in the standard library **Electrical basics**, category **PLC**. Place them on an Electrical sheet and wire them like other parts.

| Part | What it does |
|---|---|
| PLC CPU 24 V DC | Runs the program. Supply L+ and M. It runs only from 19.2 V; below that it is in STOP. Parameter **Cycle time**, 1 to 1000 ms, default 10 ms. LEDs for RUN, STOP and forcing. |
| PLC input module DI 8 × 24 V DC | 8 inputs: 1 from 15 V, 0 below 5 V. |
| PLC output module DQ 8 × 24 V DC 0.5 A | 8 transistor outputs with their own L+ and M. An overload above 0.5 A switches the output off after 10 ms. |
| PLC relay output module DQ 4 × relay | 4 relay contacts (n.11 to n.14). They close 10 ms after the output goes to 1 and open 5 ms after it goes to 0. |
| PLC analog input module AI 2 × 0–10 V | 0 to 10 V reads as 0 to 27648. |
| PLC analog output module AQ 2 × 0–10 V | 0 to 27648 gives 0 to 10 V. |

The CPU and its modules are **one device** with one tag, for example **A1**. A new module joins the only CPU of the block and takes the next free **Start address** (digital from 0, analog from 64). You can change the start address in **Properties**. On the sheet each channel shows its address and symbol, for example `%I0.0 Stop`.

<figure markdown="span">
  ![The Electrical sheet of the example: the PLC A1 with CPU, DI 8 and DQ 4 relay, the I/O labels at the channels](../assets/media/light/plc-hardware.png){ width="800" }
</figure>

Right-click the CPU for **New PLC Program Sheet** and **Symbol Table**.

<figure markdown="span">
  ![The context menu of the CPU A1 with New PLC Program Sheet and Symbol Table](../assets/media/light/plc-cpu-menu.png){ width="400" }
</figure>

## Addresses

| Address | Meaning |
|---|---|
| `%I0.0` | input bit: byte 0, bit 0 |
| `%Q1.7` | output bit: byte 1, bit 7 |
| `%M0.0` | marker bit: memory inside the CPU |
| `%IW64`, `%QW64`, `%MW10` | word (INT); the byte number is even |
| `%MD8` | double word (REAL); the byte number is divisible by 4 |

Bytes go from 0 to 127, bits from 0 to 7. Words and bits of one area overlap: `%MW0` holds `%M0.0` to `%M1.7`. German PLCs write E and A instead of I and Q; Circuit Simulator always writes `%I` and `%Q`. You may type an address without its `%`, for example `I0.1` (in the German user interface also `E0.1`): it is stored as `%I0.1`, and Properties or the status bar says so.

Outside the program (Scope, scripts, stimulus files) you name an operand with the CPU's tag in front: `A1.%Q0.0`, or with a symbol in double quotes: `A1."K1_Line"`.

In the program you can also write `TRUE`, `FALSE`, numbers and times such as `T#5s`, `T#500ms` or `T#1m30s`.

## Symbol table

A symbol gives an address a name, for example `Start` for `%I0.1`. Open the table with **Symbol Table** on the CPU.

<figure markdown="span">
  ![The Symbol table panel of A1 with its eight symbols, addresses, types and comments](../assets/media/light/plc-symbol-table.png){ width="800" }
</figure>

- The columns are **Name**, **Address**, **Type** and **Comment**. The type follows from the address.
- **Add** adds a symbol at the first free marker bit; **Remove** removes the selected ones in one undo step. Elements that still name a removed symbol keep the name, drawn in the warning colour.
- While the table is empty, a note says how to begin.
- **Symbols from Wiring** adds a symbol for every wired channel that has none, named after the device at the other end, for example `K1`.

A symbol name has the letters A to Z, digits and `_`, at most 64 characters. It does not start with a digit. Names and addresses must be unique per CPU. When you rename a symbol, every operand of the program follows.

## Program sheets and networks

Each CPU has one or more **program sheets**. The quickest start is **New PLC Project** on the start page or **File › New › PLC Project**: it places a 24 V DC supply, a CPU, a DI 8 and a DQ 8 with L+ and M already wired, and opens the CPU's program sheet; **Start** puts the CPU in RUN at once. In a project, make a program sheet with **New PLC Program Sheet** in the context menu of the CPU, or with **Insert › Network › New PLC Program Sheet** on a program sheet. On a program sheet the ribbon and the Component Browser switch to the **PLC** domain.

<figure markdown="span">
  ![The program sheet PLC A1 with five Ladder networks and the PLC ribbon with the groups Ladder, Boxes and Network](../assets/media/light/plc-program-sheet.png){ width="800" }
</figure>

A **network** is one group of connected elements. The CPU runs the networks of its program sheets in page order, on each sheet from top to bottom, then left to right. **New Network** places a new left and right rail below the last network.

### Ladder (LAD)

A Ladder network starts at the **left rail**. Contacts in series are AND, contacts in parallel are OR; the coil is at the right. The **Insert** tab has the groups:

- **Ladder**: Left Rail, NO Contact, NC Contact, Coil, Parallel Contact; the arrow of a button lists all its elements: *Right rail* under Left Rail, the edge contacts under NO Contact, *Negated coil*, *Set coil* and *Reset coil* under Coil;
- **Boxes**: TON (TOF, TP), CTU (CTD, CTUD), R_TRIG (F_TRIG), SR (RS);
- **Network**: New Network, New PLC Program Sheet.

**Parallel Contact** makes an OR branch, for example the self-hold of a start button. Select one or more contacts of a rung, then click **Parallel Contact**. Or right-click them and choose **Parallel Contact**. A new NO contact goes below them, wired around them, and is selected, so you type its operand next.

A Ladder network must be made of series and parallel connections. A bridge between two branches stops the start of the simulation, and the Messages panel shows where it is.

### FBD

In FBD you wire boxes: AND, OR, XOR, NOT, compare (EQ, NE, GT, GE, LT, LE), math (ADD, SUB, MUL, DIV, LIMIT), MOVE, NORM_X, SCALE_X, timers and counters. **Read variable** brings an operand into the network, **Write variable** writes a result. The ribbon tab **FBD** has the groups **Bit Logic** (AND, OR, XOR, NOT), **Functions** (compare, math, MOVE, NORM_X, SCALE_X), **Variables** (Read Variable, Write Variable) and **Network** (**Wire**). A search for **FBD** in the Component Browser lists all FBD elements. An FBD network runs in the order of its data flow.

Since 0.21 an FBD network may have a **feedback** loop: boxes that feed each other, or a box that feeds its own input. You need no marker for it. The CPU cuts the loop at its first box (the highest one on the sheet; at the same height the left one). The input of that box that comes from the loop reads the value of the **last** scan. So a loop of ADD 1 and MOVE counts up by one per scan. The Messages panel shows the Info *feedback, read one scan late* at the box and the wires of the loop, and while the simulation runs the input shows a small **feedback** badge. A Ladder network still must not contain such a loop.

<figure markdown="span">
  ![An FBD loop on the program sheet PLC A1 while the simulation runs: MOVE feeds back to the input IN1 of ADD, which shows the feedback badge; the Messages panel shows the Info feedback, read one scan late](../assets/media/light/plc-fbd-feedback.png){ width="800" }
</figure>

### Operands

Each contact, coil and variable has the parameter **Operand** in **Properties**. Type an address or a symbol; the field suggests the symbols of the CPU. A timer's preset time **PT** takes seconds (`5`), `500 ms` or an IEC time such as `T#5s` or `T#1m30s`.

A name that is not in the symbol table yet, for example `Lamp`, is kept. The sheet draws it in the warning colour, and **Properties** shows *Lamp is not in the symbol table; Run refuses the program until it is.* with the button **Add Lamp to Symbol Table**, which adds it as a BOOL marker. Change its address in the symbol table if it is an input or an output.

Double-click an element to edit its operand in place; on a timer the field edits **PT**, on a counter **PV**. The field opens over the operand text and follows the sheet when you zoom or scroll. ++enter++ stores the text, ++esc++ cancels; a click elsewhere closes the field. A text the field refuses stays in it, marked red, with the reason in its tooltip and in the status bar.

Select a contact, coil, variable or GRAFCET action: the other elements on the same sheet that use the same operand get a backdrop and a dashed line from the selected element. A symbol and its address count as the same operand.

<figure markdown="span">
  ![The program sheet PLC A1 with the coil K1_Line selected: the four contacts K1_Line on the same sheet have a backdrop and a dashed line from the coil](../assets/media/light/plc-operand-links.png){ width="800" }
</figure>

### GRAFCET and Structured Text

The tab **GRAFCET / ST** of a program sheet has **New GRAFCET Chart**, **Append Step** (key ++n++), the GRAFCET elements and **New ST Block**. A chart and each ST block are networks of their own; they share a sheet with Ladder and FBD networks, but must not touch them.

<figure markdown="span">
  ![The GRAFCET / ST tab with the groups GRAFCET and ST](../assets/media/light/grafcet-ribbon.png){ width="800" }
</figure>

- [GRAFCET](../plc/grafcet.md): steps, transitions, receptivities, actions, branches, jumps and how a chart runs.
- [Structured Text](../app/structured-text.md): the ST block, the ST editor and the ST language of this version.

## The scan cycle

The CPU works in a fixed **cycle**: it reads all inputs, runs all networks in order, and writes all outputs. The **Cycle time** sets how often. A change at an input reaches an output after at most one cycle time plus one simulation step. The scan takes no time, so a project always gives the same result.

## RUN, STOP and cold restart

The CPU starts in RUN. While the simulation runs, click the CPU on the Electrical sheet, or click the switch **Simulation › PLC › PLC RUN/STOP**. The switch is in the Simulation tab of a program sheet and, while the project has a CPU, of the Electrical sheets. It is pressed while the CPU is on RUN; its tooltip shows the position (*A1 is on RUN. Click to switch it to STOP.*). It switches the CPU of the program sheet shown, else the selected CPU or the only one.

In STOP all outputs are 0; the inputs are still read. A program sheet of a CPU in STOP shows the badge **A1: STOP** at its top right (**A1: STOP - no supply** without enough supply voltage, **A1: STOP - scan time exceeded** after a scan took too long) and draws the whole program grey: nothing conducts. Going from STOP to RUN is a **cold restart**: markers, timers, counters and edges start from 0. A CPU without enough supply voltage stays in STOP even on RUN: the Messages panel shows a warning that says to wire a 24 V DC supply to L+ and M, and the tooltip of the RUN/STOP switch says the same.

<figure markdown="span">
  ![The program sheet PLC A1 with the CPU in STOP: the badge A1: STOP at the top right, and all networks grey](../assets/media/light/plc-stop-badge.png){ width="800" }
</figure>

**Tools › PLC** has the PLC commands in one place: New PLC Program Sheet, New Network, New GRAFCET Chart, New ST Block, Check ST, Symbols from Wiring, PLC RUN/STOP, Unforce All, the Symbol Table and ST Editor panels and **I/O List...**. An entry that cannot run now is greyed; its tooltip says why.

<figure markdown="span">
  ![The Tools › PLC menu](../assets/media/light/plc-tools-menu.png){ width="600" }
</figure>

## Monitoring

While the simulation runs:

- contacts and coils that pass power are solid green with a light background; the others are dashed blue;
- words and real numbers show their value in a badge, for example the elapsed time of a timer;
- the Symbol table has the column **Monitor** with the value of each symbol.

## Forcing

**Forcing** holds an input or output at a value, whatever the circuit or the program does.

- Right-click a contact, coil or variable: **Force Stop (%I0.0) to 0** (or 1), **Unforce Stop (%I0.0)**. An address without a symbol is named alone (**Force %Q0.1 to 1**).
- Or type a value in the **Force** column of the Symbol table, or use its buttons **Force** and **Unforce**.
- **Unforce All** removes every force of the CPU. It is in the context menu, in **Simulation › PLC**, in **Tools › PLC** and below the Symbol table.

A forced input is set before the program runs, a forced output after it. Markers cannot be forced. A forced operand shows an **F**; the status bar shows **Forcing active**, and the force LED of the CPU is on. Click **Forcing active** to open the Symbol table with **Forced Only** on: it lists only the forced symbols, and forced addresses without a symbol below the table. All forces end when the simulation stops. Forcing and RUN/STOP are recorded and replayed like your other operations.

<figure markdown="span">
  ![The input %I0.0 forced to 0: the contact shows the F marker, the status bar shows Forcing active](../assets/media/light/plc-forcing.png){ width="800" }
</figure>

<figure markdown="span">
  ![The Symbol table after a click on Forcing active: Forced Only is on, so it lists only the forced symbols](../assets/media/light/plc-forced-only.png){ width="600" }
</figure>

## Scope

**Add A1.%Q0.1 to Scope** in the context menu, or **Add to Scope** in the Symbol table, records an operand, also while the simulation is stopped (the lane fills from the next start). A bit is a logic lane, a word a number lane. Since version 0.19 these lanes are saved with the project. GRAFCET steps go to the Scope as `A1.X3` and `A1.X3.T`.

<figure markdown="span">
  ![The Scope with the lanes A1.%Q0.1 and A1.%Q0.2: star for 5 s, then delta](../assets/media/light/plc-scope.png){ width="800" }
</figure>

## Checks

These errors stop the start of the simulation: a Ladder network that is not series-parallel, a loop in a Ladder network, an element without an operand, an unknown operand, an FBD connection driven by two outputs, and (since 0.21) an operand that is **written in more than one place**: two coils, a coil and a Write variable, a coil and a GRAFCET action, a coil and an ST block, two ST blocks or two charts. Write it in one place and join the conditions there (parallel contacts for OR); the message names the symbol and its address, for example *Motor (%Q0.0)*. Set and Reset coils may share an operand with each other and with one coil. The N, D and L actions of the steps of one chart are joined by OR and count as one place.

These warnings are listed in **Project Settings**, tab **ERC**, where you can set each to Off, Info, Warning or Error: *PLC program sheet without a CPU*, *PLC operand of the wrong type*, *PLC address without an I/O module*, *PLC I/O modules on the same addresses*, and since 0.19 the GRAFCET and ST warnings *GRAFCET chart without an initial step*, *GRAFCET step no transition leads to*, *GRAFCET transition without a receptivity*, *PLC symbol named like a GRAFCET step* and *ST CASE label covered twice*.

Spare module channels without a wire do not warn as unconnected pins.

The checks of charts and ST blocks are on the pages [GRAFCET](../plc/grafcet.md#checks) and [Structured Text](../app/structured-text.md#checks).

## I/O list

The **I/O list** has one row per module channel: address, symbol, type, comment, module, terminal, connected device and location. Its pages follow the bill of materials and the wire list in print and PDF. **Tools › PLC › I/O List...** opens **File › Export Reports...** with the report **I/O list** chosen (CSV or Excel); **BOM, wire list and I/O list** writes all three into one Excel workbook. On the command line: `CircuitSimCli --project my.csim --export-report plcio io.xlsx`.

<figure markdown="span">
  ![The I/O list of the example with 12 rows](../assets/media/light/plc-io-list.png){ width="800" }
</figure>

## AI assistant

On a program sheet the AI assistant reads the program as text (for example `%Q0.0 := (%I0.1 OR %Q0.0) AND %I0.0`), the symbol table and the I/O list. It adds symbols and networks and places and wires contacts, coils and boxes, all as one AI edit that you accept or reject. It also builds GRAFCET charts and writes ST blocks, and it checks receptivities and ST code before it uses them. In an exercise in **Tutor** mode it explains the program, but does not force or read the live values. See [AI assistant](../app/ai-assistant.md).

## Example

- **File › Open Example › PLC › Star-delta on a PLC**: the star-delta starter with the PLC A1 (DI 8, DQ 4 relay) and five Ladder networks. The tutorial [Star-delta on a PLC](../plc/star-delta-on-a-plc.md) walks through it.
- **File › Open Example › PLC › Pedestrian crossing (GRAFCET)**: a pedestrian crossing as one GRAFCET chart. The tutorial [A pedestrian crossing in GRAFCET](../plc/pedestrian-crossing-grafcet.md) walks through it.
- **File › Open Example › PLC › Tank level (ST)**: a pump control with hysteresis and a dry-run alarm in one ST block (see [Structured Text](../app/structured-text.md#the-example-tank-level-st)).

## License { #licence }

Opening, viewing, simulating, monitoring, forcing, RUN/STOP, tests, grading and checking ST code are free. Editing program sheets (also GRAFCET charts and ST blocks) and the symbol table, and placing PLC hardware, need a license with the **PLC** feature. The feature costs nothing (price *No charge*), but it needs a license file: **Help › License...** in the app. Without it, **New PLC Project** and the PLC element buttons are greyed with the reason as their tooltip. The electrical circuit stays editable, so a project with a PLC never becomes view-only. A student copy of an exercise is the exception: its unlocked program sheets and its symbol table can be edited without the license (see [Exercises](../app/exercises.md#exercises-on-a-plc-program)).

## Related pages

- [PLC overview](../plc/index.md): the PLC domain in short.
- [Star-delta on a PLC](../plc/star-delta-on-a-plc.md): the tutorial.
- [GRAFCET](../plc/grafcet.md) and [Structured Text](../app/structured-text.md): the two other languages.
- [A pedestrian crossing in GRAFCET](../plc/pedestrian-crossing-grafcet.md): the GRAFCET tutorial.
- [Digital logic](../logic/index.md): logic circuits with interface pairs, an alternative to a PLC.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): record signals over time.
