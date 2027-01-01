---
title: "Running a simulation"
description: "Start and stop the simulation, control its speed, operate the parts, measure, pause on conditions and save snapshots."
---

# Running a simulation

A simulation brings your drawing to life. Pushbuttons can be pressed, coils pull in, motors turn and lamps light. This page shows how to start and stop a run, how to operate the parts, and what to do when a part trips or burns out.

All controls are on the **Simulation** ribbon tab.

<figure markdown="span">
  ![The Simulation ribbon tab with the groups Run, Recording, Snapshots, Scope, Measuring, Check and Overlays](../assets/media/light/simulation-ribbon.png){ width="800" }
</figure>

## Start and stop

1. Open a project, for example **File › Open Example › Getting started › Latch (start here)**.
2. Press ++space++, or click **Start** in the group **Run**. The status bar now says *Simulation* and shows the simulated time.
3. To change the drawing again, press ++space++ once more, or click **Stop**.

**Stop** ends the run. Every part goes back to its state at the start. Nothing of the run is saved in the project.

### The circuit check runs with every start

Each start checks the circuit first. If the check finds problems, the simulation still starts. The status bar then says how many, for example *3 circuit check findings; see Messages.* Click **Show Messages** to open the **Messages** panel with the list.

<figure markdown="span">
  ![The simulation started with circuit check findings: the status bar says 3 circuit check findings; see Messages. with the button Show Messages, and the Messages panel lists two warnings and one error](../assets/media/light/run-findings.png){ width="800" }
</figure>

A warning does not stop the run, but the circuit may not work as you expect. An error in a program (for example a PLC program) keeps the project in edit mode; the **Messages** panel says where it is.

To check without starting, click **Circuit** in the group **Check** (**Check Circuit**).

## Pause, single step and speed

Sometimes things happen too fast to follow. Slow the run down, or stop it for a moment:

| Control | What it does |
|---|---|
| **Pause** (++ctrl+space++) | Freezes the run. Click it again to go on. |
| **Single Step** (++f10++) | While paused: runs one step, then pauses again. |
| **Speed** | Sets the speed: from 0.01× (slow motion) through 1× (real time) to 10×, or **As fast as possible**. |

## Operate the parts

While the simulation runs, the mouse operates the parts instead of editing them:

- **Click** a pushbutton to press it. It springs back when you let go.
- ++shift++ + **click** holds a pushbutton pressed until you click it again.
- **Click** a switch or a selector to switch it.
- Turn a potentiometer with the **mouse wheel** over its symbol.
- **Right-click** a part to see all its actions by name, for example the test button of an RCD.
- **Drag** empty space to move the view.

A part can also have its own keys. Select it in edit mode and add a key under **Actions** in the **Properties** panel.

### Change values while running

Some values can be changed during the run, for example the load of a motor, a supply voltage or the current setting of a motor protection switch. Select the part and change the value in **Properties**. The change applies to this run only; the project stays as it was.

<figure markdown="span">
  ![The Properties panel of motor M1 while the simulation runs](../assets/media/light/simulation-tunable.png){ width="800" }
</figure>

## Measure

**Measure** works like a multimeter with two leads. It is in the group **Measuring**, key ++p++.

1. Start the simulation.
2. Press ++p++, then click the red lead on a pin or a wire.
3. Click the black lead on a second pin or wire. The reading in V DC and V AC shows at the black lead.
4. Click the next red lead for the next measurement. ++esc++ drops the red lead; ++esc++ again leaves the tool.

**Phasors** in the same group opens a panel with the voltages and currents of the selected part as arrows. See [AC measurement, power and phasors](../electrical/ac-measurement.md).

## Stop at the right moment

### Run Until

**Run Until** runs the simulation and pauses it by itself:

- **Until the time**: enter the time, for example 3 s.
- **Until a signal has a value**: choose a **Signal:**, a **Value:** and, for numbers, a **Tolerance:**.

Click **Run**. The simulation pauses when the condition is reached.

### Pause When

**Pause When** works like a breakpoint. It keeps a list of conditions. The run pauses on the step where one of them comes true.

1. Click the arrow of **Pause When**.
2. Choose **On a protection trip**, or **Add Condition...** for a signal and a value (for example `K1.output` = `true`).
3. Start the simulation. When it pauses, the status bar names the condition.

The list belongs to the project and stays for the next runs. **Clear All** empties it.

## Snapshots

A snapshot keeps the state of the run, so you can try something and go back.

1. Pause the simulation.
2. Click **Take** in the group **Snapshots** (**Take Snapshot**).
3. Go on and try something.
4. Pause again and click **Restore** (**Restore Snapshot**). The run goes back to the state of the snapshot.

A run keeps up to 20 snapshots. **Stop** discards them.

## Record and replay

The group **Recording** keeps what you switched during a run:

- **Save** writes it as a stimulus file (`.stim.json`).
- **Replay** plays a stimulus file from the start of a run.
- **Save as Test Script** turns it into a test. See [Test scripts](test-scripts.md).

## Protection devices and damage

MCBs, fuses, RCDs, motor protection switches and thermal overload relays trip as real ones do. MCBs, motor protection switches and RCDs start switched off: click them to switch them on. The **Messages** panel says which release tripped and at what current. See [Protection devices](../electrical/protection-devices.md).

Parts driven beyond their ratings break, as real ones do. A lamp, a motor or a coil at more than 10 % over its rated voltage burns out at once. A burnt part is drawn burnt and acts as an open circuit. The **Messages** panel lists it as an error. When you stop the simulation, every part is whole again.

You can switch this off: **Tools › Settings**, page **Simulation › General**, section **Components**, option **Destroy components driven beyond their ratings**. See [Overload and damage](../electrical/damage.md).

## A PLC in the project

When the project has a PLC CPU, the **Simulation** tab also has a group **PLC**. **PLC RUN/STOP** switches the CPU between RUN and STOP, like the switch on a real CPU. **Unforce All** removes every forced value. A CPU without a 24 V DC supply on L+ and M stays in STOP, and its badge says *STOP - no supply*. See [PLC](../features/plc.md).

## What is locked while running

While the simulation runs, the drawing cannot be changed. The **Insert** tab is hidden. An edit key (for example ++delete++, or ++w++ for **Wire**) only shows this note in the status bar: *... is not available while the simulation runs: stop the simulation first (Space).* Press ++space++ to stop, then edit.

## If something goes wrong

| Message or symptom | What it means | What to do |
|---|---|---|
| *No supply: nothing feeds this circuit, so ... and the other loads can never switch on.* | The circuit has no mains, DC supply, power supply or signal source. | Place a supply from **Sources** in the **Component Browser** and wire it to the circuit. |
| Nothing happens when you click a part | The simulation is not running, or the part has no action. | Press ++space++. Right-click the part to see its actions. |
| A contact never switches | The contact is not bound to a coil or a button. | Stop the simulation, select the contact, press ++b++ (**Bind**) and click the coil. |
| *... is not available while the simulation runs* | You tried to edit during the run. | Press ++space++ to stop, then edit. |
| An MCB or a motor protection switch does not switch on again | It tripped on overload and is still hot. | Wait until it has cooled down, then click it. |
| A lamp or a motor shows smoke and stays off | It burnt out: too much voltage. | Stop the simulation, check the voltage, start again. |
| The PLC stays in STOP | The CPU has no 24 V DC supply. | Wire a 24 V DC supply to the pins L+ and M of the CPU. |

## Related pages

- [Scope and timing diagram](scope-and-timing-diagram.md): record signals over time.
- [Test scripts](test-scripts.md): check a circuit's behaviour automatically.
- [Protection devices](../electrical/protection-devices.md): how MCBs, fuses and RCDs trip.
- [Your first circuit](../getting-started/first-circuit.md): draw and run a latch step by step.
