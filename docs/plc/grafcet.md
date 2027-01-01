---
title: "GRAFCET"
description: "Draw a sequence as a GRAFCET chart (IEC 60848) on a PLC program sheet: steps, transitions, actions with qualifiers, branches, AND bars and jumps; receptivities, step variables, how a chart runs, monitoring and checks."
---

# GRAFCET

**GRAFCET** (IEC 60848) draws a sequence as a chart. The machine is in a **step**. A **transition** moves it on to the next step when its condition is true. Each step can switch outputs with **actions**. In Circuit Simulator you draw a chart on a program sheet of a CPU. The CPU runs it in its scan, together with its Ladder, FBD and ST networks.

New to GRAFCET? Start with the tutorial [A pedestrian crossing in GRAFCET](pedestrian-crossing-grafcet.md), then come back here for the details.

<figure markdown="span">
  ![The program sheet PLC A1 of the example Pedestrian crossing (GRAFCET) while the simulation runs: the active steps X2 and X4 have a token, the waiting transitions are amber](../assets/media/light/grafcet-monitor.png){ width="800" }
</figure>

## Before you start

- Circuit Simulator 0.19 or newer.
- A CPU with a program sheet (see [PLC](../features/plc.md#program-sheets-and-networks)).
- Opening, simulating, monitoring and forcing are free. Drawing or changing a chart needs a license with the **PLC** feature. It costs nothing at the moment (price *No charge*), but it needs a license file: **Help › License...** in the app.

## The GRAFCET / ST tab

On a program sheet, the ribbon has the tab **GRAFCET / ST**, after **FBD**. It is hidden while the simulation runs, because you cannot change the program then.

<!-- shot: grafcet-ribbon -->
<figure markdown="span">
  ![The GRAFCET / ST tab: the group GRAFCET with New GRAFCET Chart, Append Step, Loop Back, Alternative Branch, Initial Step, Step, Transition, Action, AND Bar and Jump, and the group ST with New ST Block and Check ST](../assets/media/light/grafcet-ribbon.png){ width="800" }
</figure>

| Button | What it does |
|---|---|
| **New GRAFCET Chart** | Places an initial step, a transition and a step, already linked, below the lowest element of the sheet. The new step is selected. The sheet must belong to a CPU. |
| **Append Step** (++n++) | Continues the sequence below the selected step (a transition and a step) or the selected transition (a step). The new step is selected, so you press ++n++ again for the next one. |
| **Loop Back** | Closes the sequence. Below the selected step it adds a transition and a jump back to the initial step of the chart; below a selected transition, only the jump. |
| **Alternative Branch** | Adds an OR divergence below the selected step: two transitions side by side, each followed by a new step. The chart then takes one branch or the other. |
| **Initial Step**, **Step**, **Transition**, **Jump** | Place one element. |
| **Action** | Places an action with the qualifier N. The small arrow lists all qualifiers: N, S, R, P1, P0, D and L. |
| **AND Bar** | Places an AND bar with 2 branches. The small arrow has the bars with 3 and 4 branches. |
| **New ST Block** | Places a new ST block (`ST1`, `ST2`, ...) below the lowest element of the sheet, selects it and opens the ST Editor, see [Structured Text](../app/structured-text.md). |
| **Check ST** | Checks the text of the ST block in the ST Editor. The findings are marked in the editor, and the status bar gives the count. |

**Append Step**, **Loop Back** and **Alternative Branch** are also in the context menu of a step or a transition.

The **Component Browser** has the same elements in the library **PLC basics**, section **GRAFCET**.

With a GRAFCET element selected, or with the tab **GRAFCET / ST** current, ++f1++ opens this page.

Append Step adds to the end of a sequence. When the selected element already continues below, **Messages** says so. To branch, use **Alternative Branch**; to close the loop, use **Loop Back**.

## Elements

| Element | Drawing | Properties |
|---|---|---|
| **Initial step** | double square with its number | **Step number**. It is active after the start. |
| **Step** | square with its number | **Step number**, 0 to 9999. |
| **Transition** | thick bar across the link, the receptivity on the right | **Receptivity**: the condition that moves the chart on. |
| **Action** | box to the right of a step: the qualifier on the left, the operand on the right, the condition above | **Qualifier**, **Action**, **Assignment condition**, **Time** (for D and L). |
| **AND bar** | double line with 2, 3 or 4 branches | none |
| **Jump** | arrow down with the target number | **Step number**: the number of the step the chart goes on at. |

Each step and transition has an **IN** pin at the top and an **OUT** pin at the bottom. A step has an **ACTION** pin on the right.

A step number must be unique for the CPU, over all its program sheets. When you place a step and its number is already used, it takes the next free number. A step is named `X` and its number: step 3 is `X3`.

Double-click a step to change its number in place, a jump to change its target step, a transition to edit its receptivity. A text that is refused stays in the field, marked red. The tooltip and the status bar give the reason.

## Links

You link the elements with wires, as in Ladder:

| Link | How you draw it |
|---|---|
| **Sequence** | a step's OUT to a transition's IN, and the transition's OUT to the next step's IN |
| **OR divergence** | one step's OUT to the IN of several transitions; the chart takes the branch whose transition clears. **Alternative Branch** draws one for you. |
| **OR convergence** | the OUT of several transitions to one step's IN, or to one jump |
| **AND divergence** | a transition's OUT to the top of an AND bar, and the bottom of the bar to the IN of several steps; all these steps become active together |
| **AND convergence** | the OUT of several steps to the top of an AND bar, and the bottom of the bar to one transition's IN; the transition waits until all these steps are active |
| **Jump** | a transition's OUT to a jump; the chart goes on at the step with the jump's number, also on another program sheet of the same CPU. **Loop Back** draws one back to the initial step. |

A link joins a step to transitions, or transitions to a step. Two steps or two transitions on one wire are an error. Several steps meet one transition only through an AND bar. An AND bar has at most 4 branches.

<figure markdown="span">
  ![The chart of the example Pedestrian crossing (GRAFCET) in edit mode: an OR divergence after the initial step X0, an AND divergence into the car and the pedestrian branch, the AND convergence and the jumps back to step 0](../assets/media/light/grafcet-chart.png){ width="800" }
</figure>

## Receptivities

The **Receptivity** of a transition is a condition, written as in [Structured Text](../app/structured-text.md):

| Receptivity | Clears when |
|---|---|
| `Request AND NOT Night` | the symbol `Request` is 1 and `Night` is 0 |
| `%I0.0` | the input `%I0.0` is 1 |
| `P(Start)` | `Start` goes from 0 to 1 (rising edge) |
| `N(Start)` | `Start` goes from 1 to 0 (falling edge) |
| `3s/X1` | step 1 has been active for 3 s (`500ms/X7` for half a second) |
| `Level > 80.0` | the comparison is true |
| `1` | always |

The field checks your text when you leave it.

- A text that the CPU cannot read is marked red, with the reason as a tooltip, and is not stored.
- An address typed without its `%` (`I0.1 AND NOT Q0.0`) is stored with it (`%I0.1 AND NOT %Q0.0`), and Properties says so.
- A name that is not in the symbol table yet, for example `Train AND Foo`, is stored. **Properties** shows *Foo is not in the symbol table; Run refuses the program until it is.* with the button **Add Foo to Symbol Table**.

While you type, the field suggests the symbols, the free channel addresses and the steps of the CPU.

A transition without a receptivity never clears. The sheet shows `???` where its receptivity belongs, and **Messages** warns about it. Write `1` for a transition that always clears.

## Actions

An action belongs to the step on its left. Move it next to the step: it snaps to the step's ACTION pin and links itself. A second action of the same step snaps to the right of the first one. The snap works only for elements that are not rotated.

The **Action** field holds a BOOL operand: an output (`%Q0.0`), a marker (`%M0.0`) or a symbol of one of them. An action cannot drive an input or a word.

The qualifiers follow IEC 61131-3 (SFC):

| Qualifier | Meaning |
|---|---|
| **N** continuous | The operand is 1 while the step is active. |
| **S** stored set | Sets the operand to 1 when the step becomes active. It stays 1 until an R action, or a Reset coil, resets it. |
| **R** stored reset | Sets the operand to 0 when the step becomes active. |
| **P1** on activation | Runs one ST assignment when the step becomes active, for example `Count := Count + 1`. |
| **P0** on deactivation | Runs one ST assignment when the step becomes inactive. |
| **D** delayed | The operand is 1 once the step has been active for **Time**. |
| **L** limited | The operand is 1 for at most **Time** after the step became active. |

!!! note "IEC 60848 notation"
    In IEC 60848 notation, P1 and P0 are the stored actions on activation (↑) and on deactivation (↓). D and L are continuous actions with a time-dependent assignment condition.

For D and L, the time shows below the action box, for example `T#1s`.

The **Assignment condition** is an optional condition, written like a receptivity. The action acts only while it is true, for example the action `N Pump` with the condition `NOT Full`.

When several active steps of one chart drive the same operand with N, D or L, the operand is 1 if any of them drives it. When no active step drives it, it is 0.

Since 0.21, a Ladder coil, an ST assignment or a second chart that writes the same operand is an error, and the simulation does not start (see [Checks](#checks)). S and R actions and P1 and P0 actions are stored; several steps and a coil may write one operand with them.

## Step variables

Each step gives two operands that you can use everywhere in the program: in Ladder contacts, in FBD, in ST, in receptivities and in conditions.

| Operand | Type | Meaning |
|---|---|---|
| `X3` | BOOL | 1 while step 3 is active |
| `X3.T` | REAL | the time in seconds since step 3 became active; 0 while it is inactive; it counts in whole scan cycles |

Outside the program, add the tag of the CPU: `A1.X3`, `A1.X3.T`. You use these names in the Scope, in scripts, in stimulus files and in tests (see [Signals and measurements](../reference/signals-and-measurements.md)).

When a symbol of the CPU has the name of a step, for example a symbol `X3`, the symbol wins, and **Messages** warns about it.

## How a chart runs

The CPU runs a chart at its place in the network order (page order, top to bottom, left to right), like any other network. A Ladder network after the chart already sees the new steps. Elements that a jump joins, also on another sheet, are one chart.

In each scan, the chart follows the rules of IEC 60848:

1. **Start.** After a cold restart (the start of the simulation, or STOP to RUN), exactly the initial steps are active.
2. **Enabled.** A transition is enabled when all the steps just above it are active.
3. **Clearing.** An enabled transition whose receptivity is true clears: the steps above it become inactive, the steps below it become active.
4. **At the same time.** All transitions that can clear, clear together, also both branches of an OR divergence. So make the receptivities of an OR divergence exclude each other, as the example does with `Request AND NOT Night` and `Night`.
5. **Activation wins.** A step that becomes inactive and active at the same time stays active.
6. **Transient steps.** After a clearing, the chart checks its transitions again in the same scan, until none clears. A step that is active only for such a moment is **unstable**. Its stored actions (S, R, P1, P0) run; its continuous actions (N, D, L) do not.
7. **Stable situation.** The continuous actions follow the steps that are active at the end. Then the next network runs.
8. **Edges.** `P(a)` and `N(a)` are true only in the first check of a scan, so one press of a button cannot clear two transitions one after the other.

When the transitions keep clearing in a loop, for example two transitions with the receptivity `1` in a circle, the chart stops after a number of checks and keeps its steps. **Messages** shows a warning that names the CPU and the steps, for example *PLC A1: the GRAFCET does not reach a stable situation: its transitions keep clearing in a loop. It stops after 3 evolutions in one scan with the steps X1, X2 active.* The CPU keeps running.

## While the simulation runs

While the CPU is in RUN, the program sheet shows what the chart does. In STOP, the elements are drawn plain.

- An **active step** has a light green background and a dot (the token) below its number. A badge on its left shows its time, for example `2.4 s`.
- A **transition** is amber while it is enabled and waits for its receptivity. Green (enabled and receptivity true) shows only in an unstable chart, because a normal transition clears at once.
- A **running action** has a light green background: an N action while its step is active and its condition holds, a D action once its time is over, an L action until its time is over. A stored action (S, R, P1, P0) is shown while its step is active.

Right-click a step and choose **Add A1.X3 to Scope** or **Add A1.X3.T to Scope**. This works while the simulation is stopped too; the lane fills from the next start. A step lane shows the whole run, because the step bits are recorded from the start of the simulation. A step time is recorded from the moment you add it. Since 0.19, PLC lanes are saved with the project. Steps cannot be forced; force the inputs instead (see [Forcing](../features/plc.md#forcing)).

<figure markdown="span">
  ![The context menu of an active step while the simulation runs, with Add A1.X4 to Scope and Add A1.X4.T to Scope](../assets/media/light/grafcet-step-menu.png){ width="500" }
</figure>

Actions and transitions have a menu too:

- An **action** offers its operand as a coil does: **Force %Q0.1 to 1**, **Force %Q0.1 to 0**, **Unforce %Q0.1** (while it is forced) and **Add A1.%Q0.1 to Scope**. With a symbol, Force and Unforce name it with its address, for example **Force Motor (%Q0.0) to 1**. For P1 and P0 the operand is the target of the assignment. A marker (`%M`) cannot be forced; it gets only its Scope entry.
- A **transition** offers the same entries for each operand of its receptivity, in order. A step in it (`X3`) gets only its Scope entry, a step time (`3s/X1`) none.

The Scope entries name each operand in the CPU's notation (tag and address), also when the chart uses a symbol.

<figure markdown="span">
  ![The context menu of the transition Request AND NOT Night while the simulation runs: Force to 1, Force to 0 and Add to Scope for A1.%I0.0 and for A1.%I0.1](../assets/media/light/grafcet-transition-menu.png){ width="500" }
</figure>

## Checks

When the simulation starts, the CPU checks its charts. These errors stop the start:

| Message (short) | What it means |
|---|---|
| *these GRAFCET elements are linked in a way a chart cannot have* | two steps or two transitions on one wire, a missing AND bar, or a transition or jump without a link |
| *the step ... exists more than once* | two steps of the CPU have the same number |
| *the step number ... is not valid* | the number is not a whole number from 0 to 9999 |
| *the jump leads to ..., but no step of this CPU has that number* | the number of a jump names no step |
| *the action ... cannot drive ...* | an N, S, R, D or L action on an input, a word or a step |
| *GRAFCET elements or an ST block share a network with other elements* | the chart touches Ladder or FBD elements |
| *... is written in more than one place* (since 0.21) | the chart and a coil, an ST block or another chart write the same operand; the N, D and L actions of one chart count as one place |

These are warnings; the simulation still starts:

| Message (short) | What it means |
|---|---|
| *this chart has no initial step* | none of its steps is active after the start; replace its first step with an **Initial Step** (Component Browser, group GRAFCET), or start the chart with **New GRAFCET Chart** |
| *no transition leads to the step ... and it is no initial step* | the step never becomes active |
| *this transition has no receptivity* | it never clears |
| *the symbol ... has the name of a step* | the name reads the symbol, not the step |

**Project Settings**, tab **ERC**, lists these warnings as *GRAFCET chart without an initial step*, *GRAFCET step no transition leads to*, *GRAFCET transition without a receptivity* and *PLC symbol named like a GRAFCET step*. There you can set each one to Off, Info, Warning or Error.

**Messages** shows each finding at its element. Double-click the row to go there.

## Files, scripts and the AI assistant

- Projects with charts or ST blocks are saved in file format 8. Version 0.18 and older cannot open them. Older projects open as before.
- In a test, `test.plcStep('A1', 3)` returns 1 while step 3 of `A1` is active. `query.plcProgram` prints a chart as text. `plc.newChart`, `plc.appendStep`, `plc.loopToInitial` and `plc.alternativeBranch` build a chart from a script. See [Test scripts](../app/test-scripts.md), [Automation with scripts](../app/automation-with-scripts.md) and [Script API](../reference/script-api.md).
- On a program sheet, the [AI assistant](../app/ai-assistant.md) starts a chart, appends steps, places actions and writes receptivities. While the project simulates, it reads the active steps. The chat is shared by all sheets of the project; switching tabs keeps it. In an exercise in Tutor mode, it explains a chart but does not change it.

## If something goes wrong

| Symptom | What it means | What to do |
|---|---|---|
| **New GRAFCET Chart** places nothing, and a message says that the sheet belongs to no CPU | The program sheet has no CPU. | Make the program sheet with **New PLC Program Sheet** (CPU context menu or **Insert › Network**). |
| The chart stays in its initial step | The receptivity is false, or the transition is not enabled. | Look for an amber transition: it waits for its receptivity. |
| Both branches of an OR divergence start | Both receptivities were true in the same scan. | Make them exclude each other, for example `a AND NOT b` and `b`. |
| An output stays on after its step | It was set with S. | Reset it with an R action in a later step. |
| The warning *does not reach a stable situation* | Transitions clear in a circle. | Give one of them a real condition, for example a step time. |

## Related pages

- [A pedestrian crossing in GRAFCET](pedestrian-crossing-grafcet.md): the tutorial for this page.
- [Structured Text](../app/structured-text.md): program text in the same CPU.
- [PLC](../features/plc.md): hardware, symbol table, Ladder, FBD, forcing and the I/O list.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): record steps over time.
