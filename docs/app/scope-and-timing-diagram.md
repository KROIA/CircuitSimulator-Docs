---
title: "Scope and timing diagram"
description: "Record signals over time with the Scope and read them in the timing diagram."
---

# Scope and timing diagram

A circuit often does the right thing at the wrong time: a timer runs too short, a contactor drops out a moment too early. The **Scope** shows this. It records signals over time and draws them as lanes, one below the other. For on/off signals this is a **timing diagram**, as you know it from a data sheet.

Every signal of the parts is recorded from the start of a run. The Scope shows the ones you choose.

<figure markdown="span">
  ![The Scope panel of the star-delta starter: five lanes K1.output, K2.output, K3.output, T1.output and M1.mode, two cursors and the time between them](../assets/media/light/simulation-scope.png){ width="800" }
</figure>

## Open the Scope

Click **Scope** on the **Simulation** ribbon tab, in the group **Scope**. The **Scope** panel opens at the bottom.

## Add signals

Choose one of these ways. They work in edit mode and while the simulation runs.

- **Right-click a part** on the sheet and choose **Add to Scope**. Pick one signal, or **All Signals**.
- **Right-click a wire** or a net label of a logic net and choose **Add @... to Scope**. The lane is named after the net, for example `@CLK`.
- Click **Add Signal...** in the Scope panel. A list shows every signal of the project. Type in the filter field (for example `M1` or `rpm`), select one or more signals and click **Add**. A signal that is already a lane is greyed.
- In the **Properties** panel while simulating, right-click a row with a pin potential or a measurement and choose **Add to Scope**, or drag the row onto the Scope.
- For a PLC: in the symbol table and in the ST editor, **Add to Scope** adds an operand. This also works while the simulation is stopped; the lane waits for the next run.

<figure markdown="span">
  ![Add Signal... in the Scope panel: the list of the project's signals with the filter field, K1.on and K1.output selected, and the buttons Add and Cancel](../assets/media/light/scope-add-signal.png){ width="800" }
</figure>

The lanes are saved with the project.

## Read the lanes

- **On/off signals** (for example `K1.output`) are bars: high is on, low is off.
- **Choices** (for example `M1.mode` with *star* and *delta*) are bars with the value written in them.
- **Numbers** (for example `M1.rpm` or `M1.current`) are drawn as a curve with a value axis in their unit. The axis scales itself.
- **Logic signals** show 0 and 1 as bars. An unknown value (X) is hatched.

<figure markdown="span">
  ![The Scope of a logic circuit: the clock generator G1 with the lanes G1.EN, G1.OUT and P1.on](../assets/media/light/logic-clock-scope.png){ width="800" }
</figure>

## Time window and zoom

| Control | What it does |
|---|---|
| **Window:** | How much time the diagram shows: 1 s, 5 s, 10 s, 60 s or **All**. |
| **Follow** | The window moves with the latest time. Scrolling turns it off. |
| **Show All** (++ctrl+0++) | Shows the whole recording. |
| ++ctrl++ + mouse wheel | Zooms the time around the mouse. The window list then shows **Custom (...)**. |

## Measure a time with the cursors

1. Click in the diagram: cursor 1 is set.
2. ++shift++ + click: cursor 2 is set.
3. The line above the diagram shows both times, **Δt** and **1/Δt** (the frequency). The table beside the diagram shows each lane's value at both cursors.

Right-click the diagram and choose **Clear Cursors** to remove them.

## Arrange the lanes

- **Up** and **Down** move the selected lane. **Remove** (or ++delete++) removes it.
- Press ++f2++ on a lane, or double-click its name, to give it a name of your own, for example *Main contactor*. An empty name brings the signal name back.
- Right-click a number lane and choose **Set Range of ...** to fix its axis. **Automatic Range** lets it scale itself again. The range is not saved.

## Export

Click **Export Scope** in the panel, or **Export** in the ribbon group **Scope**:

- **SVG** or **PNG** saves the diagram as a picture, for example for a lab report.
- **CSV** saves the values as a table, for example for a spreadsheet.

**Clear Scope** removes all lanes.

On the command line the same works for a whole run, for example with a stimulus file you saved with **Simulation › Recording › Save**:

```text
CircuitSimCli --project latch.csim --stimuli latch.stim.json --signals K1.output,M1.on --export-timing timing.svg --trace trace.csv
```

`--export-timing` writes the timing diagram (SVG or PNG), `--trace` the values as CSV. See [Command line](../reference/command-line.md).

## If something goes wrong

| Symptom | What it means | What to do |
|---|---|---|
| *No signals yet.* in the diagram | The Scope has no lanes. | Right-click a part and choose **Add to Scope**, or click **Add Signal...**. |
| A lane stays flat | The signal did not change, or the simulation has not run yet. | Start the simulation and operate the circuit. |
| **Export Scope** and **Clear Scope** are greyed | The Scope has no lanes. | Add a signal first. |
| The diagram does not move | **Follow** is off. | Tick **Follow**, or click **Show All**. |
| In an exercise, the Scope takes no voltages or currents | The student copy of a troubleshooting exercise hides them. | Use **Measure** instead. |

## Related pages

- [Running a simulation](running-a-simulation.md): start, pause, step, run until.
- [Signals and measurements](../reference/signals-and-measurements.md): the names of all signals.
- [Logic circuits](../logic/logic-circuits.md): logic signals in the timing diagram.
