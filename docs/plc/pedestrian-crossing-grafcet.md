---
title: "A pedestrian crossing in GRAFCET"
description: "Use the example Pedestrian crossing (GRAFCET): read a GRAFCET chart with an OR divergence, parallel branches and jumps, watch the active steps and their times, record a step in the Scope, force night mode and change a step time."
---

# A pedestrian crossing in GRAFCET

In this tutorial a PLC runs the lights of a pedestrian crossing with one GRAFCET chart. You read the chart, press the request button, and watch the steps become active one after the other. Then you record a step in the Scope, switch on night mode by forcing an input, and change the green time for the pedestrians. You use the shipped example **Pedestrian crossing (GRAFCET)**. It takes about fifteen minutes.

<figure markdown="span">
  ![The program sheet PLC A1 while the pedestrians have green: the active steps X2 and X4 have a token, the waiting transitions are amber](../assets/media/light/grafcet-monitor.png){ width="800" }
</figure>

## Before you start

- Circuit Simulator 0.19 or newer.
- Opening, simulating, monitoring and forcing are free. Changing the chart (step 9) needs a license with the **PLC** feature. It costs nothing at the moment (price *No charge*), but it needs a license file: **Help › License...** in the app.
- It helps to know the PLC basics: see the tutorial [Star-delta on a PLC](star-delta-on-a-plc.md). The elements of a chart are explained on the page [GRAFCET](grafcet.md).

## 1. Open the example

Choose **File › Open Example › PLC › Pedestrian crossing (GRAFCET)**. The project has two sheets:

- **Main**: the PLC `A1`, the buttons and the six lamps;
- **PLC A1**: the program of the CPU `A1`, one GRAFCET chart.

## 2. Look at the hardware

On the sheet **Main**, the PLC `A1` has a **CPU**, an **input module DI 8** and an **output module DQ 8**.

| Symbol | Address | Wired to |
|---|---|---|
| `Request` | `%I0.0` | request button `S1` |
| `Night` | `%I0.1` | night-mode switch `S2` |
| `CarRed` | `%Q0.0` | red car light `H1` |
| `CarAmber` | `%Q0.1` | amber car light `H2` |
| `CarGreen` | `%Q0.2` | green car light `H3` |
| `PedRed` | `%Q0.3` | red pedestrian light `H4` |
| `PedGreen` | `%Q0.4` | green pedestrian light `H5` |
| `Waiting` | `%Q0.5` | white request lamp `H6` ("please wait") |

## 3. Read the chart

Open the sheet **PLC A1** in the **Pages** panel. It opens in its own tab. The chart has 9 steps, 10 transitions and 14 actions. Read it from the top:

1. **Step 0** is the initial step (the double square): cars green, pedestrians red. Two transitions follow, side by side: an **OR divergence**.
2. `Request AND NOT Night` leads to **step 1**: cars amber. The action **S Waiting** lights the request lamp and keeps it on.
3. After `3s/X1` (step 1 has been active for 3 s), an **AND bar** starts two branches at the same time:
    - the car branch, **step 2**: cars red;
    - the pedestrian branch: **step 3** (still red, 1 s for the crossing to clear), **step 4** (pedestrians green for 5 s; **R Waiting** puts the request lamp out) and **step 5** (red again).
4. A second AND bar joins the two branches: its transition waits until steps 2 and 5 are both active. After `2s/X5`, **step 6** shows red and amber to the cars for 1 s. A **jump** leads back to step 0.
5. `Night` leads from step 0 to night mode: **step 7** (amber) and **step 8** (dark) take turns every 0.5 s. After step 8, a second OR divergence decides: `500ms/X8 AND Night` jumps back to step 7, `NOT Night` jumps back to step 0.

In night mode the pedestrian lights are dark; the cars see flashing amber.

<figure markdown="span">
  ![The chart in edit mode: the OR divergence after step 0, the AND bar into the car and the pedestrian branch, the AND bar that joins them, and the jumps back to step 0](../assets/media/light/grafcet-chart.png){ width="800" }
</figure>

The two transitions after step 0 exclude each other: `Request AND NOT Night` and `Night` are never true together. In GRAFCET, all transitions that can clear, clear at the same time. So both branches would start if both were true.

## 4. Make a request

1. Press ++space++ to start the simulation. Step 0 is active: `H3` (cars green) and `H4` (pedestrians red) light.
2. Press `S1`. The request lamp `H6` lights, and the cars get amber.
3. After 3 s, the cars get red. 1 s later, the pedestrians get green, and `H6` goes out.
4. After 5 s, the pedestrians get red. 2 s later, the cars get red and amber for 1 s, then green again.

Cars and pedestrians never get green at the same time: the pedestrian branch has its green step only after the car branch has switched to red.

## 5. Watch the steps

While the sequence runs, look at the sheet **PLC A1**:

- An **active step** has a light green background and a dot (the **token**) below its number. A badge on its left shows how long it has been active, for example `2.4 s`.
- A **transition** is amber while it is enabled, that is, while the step above it is active and it waits for its receptivity.
- An **action** that acts now has a light green background.

During the green time for the pedestrians, two steps are active at once: step 2 in the car branch and step 4 in the pedestrian branch. Step 2 waits at the AND bar until step 5 is active too.

## 6. Record a step in the Scope

1. Right-click step 4 and choose **Add A1.X4 to Scope**. Do the same for step 2 (**Add A1.X2 to Scope**).
2. Press `S1` again.

The Scope shows `A1.X4` (the green time for the pedestrians, 5 s) inside `A1.X2` (the cars red). A step lane shows the whole run, also the time before you added it. **Add A1.X4.T to Scope** records the step time as a number lane.

Save the project: since version 0.19, PLC lanes, steps included, are saved with it.

<figure markdown="span">
  ![The context menu of step 4 while the simulation runs, with Add A1.X4 to Scope and Add A1.X4.T to Scope](../assets/media/light/grafcet-step-menu.png){ width="500" }
</figure>

<figure markdown="span">
  ![The Scope with the lanes A1.X2 and A1.X4: the green time for the pedestrians lies inside the red phase for the cars](../assets/media/light/grafcet-scope.png){ width="800" }
</figure>

## 7. Switch on night mode

Switch `S2` on. When the chart is in step 0, it goes to step 7, and the amber car light flashes. A request with `S1` is now ignored, because `Request AND NOT Night` is false. Switch `S2` off. Within 0.5 s the chart goes back to step 0, because the transition `NOT Night` after step 8 clears.

You can also force the input instead of using the switch. The context menu of a transition offers every operand in its receptivity.

1. On the sheet **PLC A1**, right-click the transition `Request AND NOT Night` after step 0.
2. Choose **Force Night (%I0.1) to 1**. The status bar shows **Forcing active**, and the chart goes to night mode, whatever `S2` says.
3. Right-click the transition again and choose **Unforce Night (%I0.1)** to end the force.

All forces end when you stop the simulation.

<figure markdown="span">
  ![The context menu of the transition Request AND NOT Night while the simulation runs: Force to 1, Force to 0 and Add to Scope for A1.%I0.0 (Request) and for A1.%I0.1 (Night)](../assets/media/light/grafcet-transition-menu.png){ width="500" }
</figure>

The symbol table does the same: right-click the CPU of `A1` on the sheet **Main**, choose **Symbol Table**, and type 1 in the column **Force** of the row `Night`.

Steps themselves cannot be forced: you force the inputs, and the chart follows.

## 8. Switch to STOP and back

On the sheet **PLC A1**, click the switch **Simulation › PLC › PLC RUN/STOP**. The CPU goes to STOP: all outputs go to 0, and all lamps go out. Click the switch again. The CPU makes a **cold restart**, and only the initial step 0 is active.

## 9. Change the green time

This step needs the **PLC** feature. You can only change the chart while the simulation is stopped.

1. Stop the simulation.
2. On the sheet **PLC A1**, select the transition below step 4 (receptivity `5s/X4`).
3. In **Properties**, set **Receptivity** to `8s/X4`. When you leave the field, it checks your text: a text the CPU cannot read is marked red and is not stored. You can also double-click the transition and type the receptivity in place.
4. Start the simulation and press `S1`. The pedestrians now have green for 8 s.

Press ++ctrl+z++ to undo the change.

To add a step at the end of a sequence, select a step and press ++n++ (**Append Step**). Circuit Simulator places a transition and a new step below it, linked, with the next free step number.

## 10. Run the test

On the command line, the shipped stimulus file and test check the whole sequence:

```
CircuitSimCli --project :/examples/plc-crossing.csim --stimuli :/examples/plc-crossing.stim.json
CircuitSimCli --project :/examples/plc-crossing.csim --test :/examples/plc-crossing.test.js
```

The first checks 46 expectations, the second gives 21 points. In a test, `test.plcStep('A1', 4)` returns 1 while step 4 is active. See [Command line](../reference/command-line.md) for all switches.

## If something goes wrong

| Symptom | What it means | What to do |
|---|---|---|
| Nothing happens when you press `S1` | Night mode is on (`S2`, or `Night` is forced), or the chart is not in step 0. | Switch `S2` off; look for **Forcing active** in the status bar and unforce. |
| All lamps are dark | The CPU is in STOP. | Click **PLC RUN/STOP** to switch it to RUN. |
| The simulation does not start; **Messages** names a GRAFCET element | A check failed, for example a jump to a step that does not exist. | Fix the element that the message names; see [GRAFCET](grafcet.md#checks). |
| You can't change a receptivity | The license has no **PLC** feature, or the simulation runs. | Stop the simulation; see [License](../features/plc.md#licence). |
| Version 0.18 does not open the project | The project is saved in file format 8. | Use 0.19 or newer. |

## Related pages

- [GRAFCET](grafcet.md): all elements, qualifiers and rules of a chart.
- [Structured Text](../app/structured-text.md): program text in the same CPU.
- [Star-delta on a PLC](star-delta-on-a-plc.md): the PLC tutorial with Ladder.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): record signals over time.
