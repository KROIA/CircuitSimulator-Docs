---
title: "Structured Text"
description: "Write PLC code in Structured Text (IEC 61131-3): the ST block, the ST editor with completion, checks and live values, the ST language of this version, the scan budget and the example Tank level (ST)."
---

# Structured Text

**Structured Text** (ST, IEC 61131-3) is the text language of a PLC. In Circuit Simulator you write it in an **ST block** on a program sheet of a CPU. The CPU runs the block in its scan, together with its Ladder, FBD and GRAFCET networks, so a project always gives the same result.

<figure markdown="span">
  ![The ST editor with the code of the example Tank level (ST): line numbers, colours for keywords, operands and comments, and a red mark at a line with an error](../assets/media/light/st-editor.png){ width="800" }
</figure>

## Before you start

- Circuit Simulator 0.19 or newer.
- A CPU with a program sheet (see [PLC](../features/plc.md#program-sheets-and-networks)).
- Opening, simulating and checking ST code are free. Writing or changing ST code needs a licence with the **PLC** feature. It costs nothing at the moment (price *No charge*), but it needs a licence file: **Help › License...** in the app.

## The ST block

On a program sheet, choose **GRAFCET / ST → New ST Block**: the new block goes below the lowest element of the sheet and is selected, so the ST editor shows it. Or pick the ST block in the library **PLC basics** of the **Component Browser** and click on the sheet. The block has no pins: its code reads and writes the operands of the CPU directly. On the sheet it shows **ST**, its name and the first lines of its code. A new block is named `ST1`, `ST2`, and so on; change the name in **Properties**.

Each ST block is one network of its own. The CPU runs it at its place in the network order (page order, top to bottom, left to right). An ST block must not touch other elements: an ST block in the same network as Ladder, FBD or GRAFCET elements stops the start of the simulation.

<figure markdown="span">
  ![The ST block Tank on the program sheet PLC A1 while the simulation runs: the header with ST, the name and the RUN badge, below it the first lines of the code](../assets/media/light/st-block.png){ width="500" }
</figure>

## The ST editor

The **ST editor** is a panel at the bottom, next to **Messages**. Open it:

- with a double-click on an ST block;
- with **Edit in ST Editor** in **Properties**, when an ST block is selected;
- with **View → ST Editor**.

The editor shows the selected ST block. Its name and CPU are at the top, for example *Tank (A1)*.

### Writing code

- **Colours** mark keywords, types, functions, numbers and times, comments, operands of the CPU and steps.
- **Completion:** type two letters or a `.`, or press ++ctrl+space++. The list has the keywords, the symbols of the CPU, its free channel addresses, its steps, and the local variables and function blocks of the block with their outputs (`DryRun`, `DryRun.Q`, `DryRun.ET`). ++enter++ or ++tab++ takes the entry.
- **Checks:** 0.3 s after you stop typing, the editor checks the code. A wavy line marks the place, red for an error and amber for a warning, and the line number gets a dot. Point at it to read the message. Only the first syntax error is shown. The first finding is also written under the code (*Line 3: ...*, errors first); click it to put the cursor there. **GRAFCET / ST → Check ST** runs the same check at once.
- **Addresses without `%`:** an address typed as `I0.1` is stored as `%I0.1` when the code is applied; the status bar lists what it changed.
- **An empty editor** says how to begin: select or double-click an ST block, or make one with **GRAFCET / ST → New ST Block**.

### Applying code

The code goes into the block when you:

- press ++ctrl+enter++, or click **Apply**;
- leave the editor;
- show another ST block;
- start the simulation.

Each apply is one undo step, so ++ctrl+z++ takes it back.

The editor is read-only, with a note at the top, while the simulation runs, without the **PLC** feature (a student copy of an exercise needs none), while the project is view-only, and for a student when the block or its sheet is locked in the exercise. On a sheet without a CPU you can type, but the code is not checked.

++f1++ in the ST editor, or with an ST block selected on the sheet, opens this page.

## The language

### Declarations

A block can start with one declaration section:

```
VAR
    State : INT := 0;       (* 0 idle, 1 filling, 2 alarm *)
    Level : REAL := 0.0;
    Started : BOOL := FALSE;
    DryRun : TON;
END_VAR
```

- **Local variables** of the types `BOOL`, `INT` and `REAL`, each with a start value. A cold restart (STOP to RUN) sets them back to it.
- **Function blocks** `TON`, `TOF`, `TP`, `CTU`, `CTD`, `CTUD`, `R_TRIG`, `F_TRIG`, `SR` and `RS`. Call an instance with its inputs, `DryRun(IN := State = 1, PT := T#10s);`, and read its outputs, `DryRun.Q` and `DryRun.ET`. An input you leave out keeps its last value.

### Statements

| Statement | Example |
|---|---|
| assignment | `Pump := State = 1;` |
| IF | `IF Level < 20.0 THEN State := 1; ELSIF Ack THEN State := 0; ELSE ... END_IF;` |
| CASE | `CASE State OF 0: ...; 1, 2: ...; 3..5: ...; ELSE ... END_CASE;` |
| FOR | `FOR i := 1 TO 4 BY 1 DO ... END_FOR;` |
| WHILE | `WHILE i < 10 DO ... END_WHILE;` |
| REPEAT | `REPEAT ... UNTIL i >= 10 END_REPEAT;` |
| EXIT | leaves the innermost loop |
| RETURN | ends the block for this scan |
| comment | `// to the end of the line`, `(* ... *)` over several lines |

A CASE tests its labels in order. When a label is covered by an earlier one, the earlier one wins, and the editor warns.

### Expressions

- **Operators**, from the weakest to the strongest: `OR`, `XOR`, `AND` (or `&`), the comparisons `=`, `<>`, `<`, `<=`, `>`, `>=`, then `+` and `-`, then `*`, `/` and `MOD`, then `NOT` and the minus sign. Use parentheses where you are not sure.
- **Functions:** `LIMIT(mn, in, mx)`, `NORM_X(min, value, max)`, `SCALE_X(min, value, max)`, `MIN`, `MAX`, `ABS`, `BOOL_TO_INT`, `INT_TO_REAL`, `REAL_TO_INT`. The arguments are in order, without names.
- **Operands:** symbols (`Pump`, or `"Pump"` in quotes), addresses (`%IW64`, `%Q0.0`, `%M0.0`), GRAFCET steps (`X3` is 1 while step 3 is active, `X3.T` is its time in seconds), local variables and function block outputs.
- **Values:** `TRUE`, `FALSE`, whole numbers, decimal numbers and times (`T#5s`, `T#500ms`). A time is a REAL number of seconds.

### Types

- `INT` is 16 bit. A value that is too large wraps around when it is assigned, as on a real PLC.
- An `INT` may be used where a `REAL` is needed. A `REAL` into an `INT` needs `REAL_TO_INT`, which rounds half away from zero.
- A `BOOL` cannot be used in arithmetic; write `BOOL_TO_INT(x)`.
- Inputs (`%I`) cannot be written.
- A local variable cannot have the name of a symbol, a step, a function or a function block type.
- The ST keywords (`IF`, `CASE`, `VAR` ...) are reserved inside ST only, so your symbol table stays as it is.

### Not in this version

Arrays, structures, strings, the types TIME and DATE, pointers, your own functions and function blocks, ST boxes with pins inside FBD, retentive memory, changes while the CPU runs, breakpoints and single steps. Function block inputs (`DryRun.IN`) cannot be read; only outputs can.

## Loops and the scan budget

A scan runs at most **100 000** ST instructions. A loop that does not end, for example `WHILE TRUE DO END_WHILE;` or a FOR loop with `BY 0`, would hold the scan forever. So the CPU goes to **STOP**: all outputs go to 0, the ST block shows **STOP** in the warning colour, and **Messages** says:

*PLC A1 in STOP: one scan ran more than 100000 instructions (a loop that does not end?), in Tank at line 12. Switch the CPU to STOP and back to RUN to restart it.*

The message names the CPU, the ST block and the line.

Fix the code, then switch the CPU to STOP and back to RUN, or start the simulation again.

## While the simulation runs

- Each line of the ST editor shows its value after the last scan, for example `= 42.5`. A BOOL shows as `TRUE` or `FALSE`. An assignment shows the value it wrote; a line that calls a function block instance, such as `DryRun(IN := ..., PT := T#10s);`, shows the instance's main output (`Q`; `QU` for CTUD, `Q1` for SR and RS), not the last input it set. When the line did not run in the last scan, for example the other branch of an IF, it keeps the value of the scan it last ran in, drawn grey; a line that has not run since the start shows no value.
- The ST block on the sheet shows **RUN** or **STOP** in its top right corner.
- Right-click an operand in the editor. The menu names the operand in the CPU's notation, for example for `Ack`: **Force Ack (%I0.0)** (a bit to the opposite of its value, a word at its value), **Unforce Ack (%I0.0)** and **Add A1.%I0.0 to Scope**. Only inputs and outputs can be forced. **Add ... to Scope** is in the menu while the simulation is stopped too; the lane fills from the next start. Local variables cannot be forced and cannot go to the Scope; their values show only in the editor.

<figure markdown="span">
  ![The ST editor while the simulation runs: each line shows its value; the lines of the branch that did not run are grey](../assets/media/light/st-editor-monitor.png){ width="800" }
</figure>

## Checks

When the simulation starts, the CPU checks every ST block. Each finding names the line and the column. These errors stop the start:

| Message (short) | What it means |
|---|---|
| *... expected, found ...* | a syntax error, for example a missing `;` or `END_IF` |
| *... is an input (%I) and cannot be written* | the code assigns to an input |
| *... is declared twice or is the name of a symbol, step, function or FB type* | a local variable with a name that is taken |
| *... is no data type or function block of ST* | an unknown type in `VAR` |
| *... is ..., but ... is expected here* | the types do not fit, for example a REAL into an INT |
| *... is no symbol of its symbol table, no address and no value* | an unknown name |
| *GRAFCET elements or an ST block share a network with other elements* | the block touches other elements |

A CASE label that an earlier label covers is a warning. The script command `plc.checkSt {cpu: 'A1', code: '...'}` runs the same check without changing anything; it is free.

## The example Tank level (ST)

Choose **File → Open Example → PLC → Tank level (ST)**. The contactor `K1` switches the pump motor `M1`. The PLC `A1` has an input module DI 8, an analog input module AI 2 and a relay output module DQ 4:

| Symbol | Address | Wired to |
|---|---|---|
| `LevelSensor` | `%IW64` | wiper of the potentiometer `R1`, 0 to 10 V = 0 to 100 % |
| `Ack` | `%I0.0` | acknowledge button `S1` |
| `Pump` | `%Q0.0` | coil of the pump contactor `K1` |
| `Alarm` | `%Q0.1` | red alarm lamp `H1` |

The program sheet **PLC A1** has one ST block, `Tank`. It:

1. scales the sensor to percent: `Raw := SCALE_X(0.0, NORM_X(0, LevelSensor, 27648), 100.0);`
2. averages the last 4 values in a FOR loop (there are no arrays, so the values are the locals `Sample1` to `Sample4`);
3. runs a CASE state machine: **0** idle (the pump is off until the level falls below 20 %), **1** filling (until the level is above 80 %), **2** alarm (until `S1` acknowledges);
4. watches the filling with the TON `DryRun`: when the level does not rise by 2 % in 10 s, the state goes to alarm;
5. writes `Pump := State = 1;` and `Alarm := State = 2;`.

Start the simulation and double-click the block. Turn `R1` with the mouse wheel: below 20 % the pump starts, above 80 % it stops, and in between it keeps its state. Start the pump and leave `R1` where it is: after 10 s `H1` lights and the pump stops. Press `S1` to acknowledge.

On the command line, `CircuitSimCli --project :/examples/plc-tank.csim --test :/examples/plc-tank.test.js` runs the shipped test (30 points).

## If something goes wrong

| Symptom | What it means | What to do |
|---|---|---|
| The editor shows *No ST block* | No ST block is selected. | Double-click an ST block on a program sheet. |
| You can't type in the editor | The simulation runs, the licence has no **PLC** feature, the project is view-only, or the block is locked in an exercise. | Read the note at the top of the editor. |
| The code has no marks although it is wrong | The sheet belongs to no CPU, so the code is not checked. | Make the program sheet with **New PLC Program Sheet** in the context menu of the CPU. |
| The CPU goes to STOP and the block shows a STOP badge in the warning colour | A loop did not end (scan budget). | Fix the loop at the line in **Messages**; switch the CPU to STOP and back to RUN. |
| The simulation does not start; **Messages** names the block | A check failed. | Fix the line and column that the message names. |

## Related pages

- [GRAFCET](../plc/grafcet.md): sequences as charts, in the same CPU.
- [PLC](../features/plc.md): the hardware, the symbol table, Ladder, FBD, forcing and the I/O list.
- [Test scripts](test-scripts.md): check a program with a script.
