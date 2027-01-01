---
title: "Star-delta on a PLC"
description: "Use the example Star-delta on a PLC: the PLC A1 with DI 8 and DQ 4 relay, its symbol table and five Ladder networks; monitor, force, RUN/STOP and the I/O list."
---

# Star-delta on a PLC

In this tutorial a PLC runs a star-delta starter. You look at the hardware and the symbol table, read the five Ladder networks, and watch the program while the motor starts. Then you force an input, switch the CPU to STOP and change the star time. You use the shipped example **Star-delta on a PLC**. It takes about fifteen minutes.

<figure markdown="span">
  ![The program sheet PLC A1 while the motor runs in star: networks 1 and 3 conduct, the TON shows its elapsed time](../assets/media/light/plc-monitor.png){ width="800" }
</figure>

## Before you start

- Circuit Simulator 0.18 or newer.
- Opening, simulating, monitoring and forcing are free. Changing the program (step 9) needs a license with the **PLC** feature. It costs nothing at the moment (price *No charge*), but it needs a license file: **Help › License...** in the app.
- It helps to know the star-delta starter: see [Star-delta starter](../electrical/star-delta.md).

## 1. Open the example

Choose **File › Open Example › PLC › Star-delta on a PLC**. The project has two sheets:

- **Main**: the main circuit with the motor protection switch `Q0`, the contactors `K1` (line), `K2` (star) and `K3` (delta), the motor `M1`, and the PLC `A1`;
- **PLC A1**: the program of the CPU `A1`.

## 2. Look at the hardware

On the sheet **Main**, the PLC `A1` has three parts: the **CPU**, an **input module DI 8** and a **relay output module DQ 4**. They are one device with the tag `A1`.

| Channel | Address | Wired to |
|---|---|---|
| DI 0 | `%I0.0` | stop button `S0` (NC) |
| DI 1 | `%I0.1` | start button `S1` |
| DI 2 | `%I0.2` | auxiliary contact 13-14 of `Q0` |
| DQ 0 | `%Q0.0` | coil of `K1` |
| DQ 1 | `%Q0.1` | coil of `K2` |
| DQ 2 | `%Q0.2` | coil of `K3` |
| DQ 3 | `%Q0.3` | fault lamp `H1` |

Each channel shows its address and its symbol on the sheet, for example `%I0.0 Stop`.

<figure markdown="span">
  ![The sheet Main: the PLC A1 with CPU, DI 8 and DQ 4 relay; the I/O labels at the channels](../assets/media/light/plc-hardware.png){ width="800" }
</figure>

`S0` is an NC button. Its input `%I0.0` is 1 while nobody presses it. So the program uses an **NO contact** for `Stop`. A broken wire then stops the motor, as it should.

## 3. Open the symbol table

Right-click the CPU of `A1` and choose **Symbol Table**. The panel lists the eight symbols with their address, type and comment:

| Name | Address | Meaning |
|---|---|---|
| `Stop` | `%I0.0` | stop button `S0`, 1 while not pressed |
| `Start` | `%I0.1` | start button `S1` |
| `Q0_On` | `%I0.2` | `Q0` is on; 0 when it is off or tripped |
| `K1_Line` | `%Q0.0` | line contactor `K1` |
| `K2_Star` | `%Q0.1` | star contactor `K2` |
| `K3_Delta` | `%Q0.2` | delta contactor `K3` |
| `H1_Fault` | `%Q0.3` | fault lamp `H1` |
| `StarTimeOver` | `%M0.0` | marker: the star time is over |

<figure markdown="span">
  ![The Symbol Table panel of A1 with the eight symbols](../assets/media/light/plc-symbol-table.png){ width="800" }
</figure>

In your own projects you do not need to type such a table. **Tools › PLC › Symbols from Wiring** fills it for you: it names each wired channel after the device at the other end.

## 4. Read the program

Open the sheet **PLC A1** in the **Pages** panel. It opens in its own tab, and **Main** stays open in its tab. The ribbon switches to the **PLC** domain. The sheet has five Ladder networks; each one starts at the left rail.

1. **Self-holding**: `Start` or `K1_Line` in parallel, then `Stop` and `Q0_On` in series, switch the coil `K1_Line`.
2. **Star time**: while `K1_Line` is on, a **TON** with the preset time 5 s sets the marker `StarTimeOver`.
3. **Star**: `K1_Line` and not `StarTimeOver` and not `K3_Delta` switch `K2_Star`.
4. **Delta**: `K1_Line` and `StarTimeOver` and not `K2_Star` switch `K3_Delta`.
5. **Fault lamp**: `H1_Fault` is on while `Q0_On` is 0.

Networks 3 and 4 hold the **interlock**: `K2_Star` and `K3_Delta` can never be on together.

<figure markdown="span">
  ![The program sheet PLC A1 with the five networks and the PLC ribbon](../assets/media/light/plc-program-sheet.png){ width="800" }
</figure>

## 5. Start the motor

1. Press ++space++ to start the simulation. `Q0` is still off, so network 5 conducts and `H1` lights.
2. Click `Q0` on the sheet **Main** to switch it on. `H1` goes off.
3. Press `S1`. `K1` and `K2` pull in: the motor runs in **star**.
4. On the sheet **PLC A1**, the conducting contacts and coils are green; the others are dashed blue. The TON shows its elapsed time.
5. After 5 s, `K2` drops out and then `K3` pulls in: the motor runs in **delta**.

The **Monitor** column of the symbol table shows the value of each symbol after the last scan.

The CPU scans every 10 ms (its **Cycle time**). A change at an input reaches an output after at most one cycle and one simulation step. The relay contacts and the contactors add their own delays.

## 6. Watch the change-over in the Scope

1. Stop the simulation and start it again.
2. Right-click the coil `K2_Star` and choose **Add A1.%Q0.1 to Scope**. Do the same for `K3_Delta` (**Add A1.%Q0.2 to Scope**).
3. Switch `Q0` on and press `S1`.

The Scope shows `%Q0.1` for 5 s, then `%Q0.2`. The two lanes never overlap. Since version 0.19, PLC lanes are saved with the project.

<figure markdown="span">
  ![The Scope with A1.%Q0.1 and A1.%Q0.2: star for 5 s, then delta](../assets/media/light/plc-scope.png){ width="800" }
</figure>

## 7. Force an input

Forcing lets you test the program without touching the wiring. While the motor runs, right-click the contact `Stop` in network 1 and choose **Force Stop (%I0.0) to 0**.

- The contact shows an **F**, and the status bar shows **Forcing active**.
- The program now sees the stop button as pressed: `K1` drops out and the motor stops.
- Pressing `S1` does nothing while the force holds.

Right-click the contact again and choose **Unforce Stop (%I0.0)**. Now `S1` starts the motor again. All forces also end when you stop the simulation.

<figure markdown="span">
  ![%I0.0 forced to 0: the F marker at the contact Stop, Forcing active in the status bar](../assets/media/light/plc-forcing.png){ width="800" }
</figure>

## 8. Switch to STOP and back

On the sheet **PLC A1**, click the switch **Simulation › PLC › PLC RUN/STOP**. The CPU goes to STOP: all outputs go to 0, and the motor stops. Click the switch again. The CPU goes to RUN and makes a **cold restart**. The self-holding was lost in STOP, so the motor stays off until you press `S1` again.

You can also click the CPU on the sheet **Main** to switch between RUN and STOP.

<figure markdown="span">
  ![The Simulation tab on a program sheet with the group PLC: the switch PLC RUN/STOP and Unforce All](../assets/media/light/plc-ribbon-simulation.png){ width="600" }
</figure>

## 9. Change the star time

This step needs the **PLC** feature. You can only change the program while the simulation is stopped.

1. Stop the simulation.
2. On the sheet **PLC A1**, select the TON in network 2.
3. In **Properties**, set **Preset time PT** to 3 s.
4. Start the simulation, switch `Q0` on and press `S1`. The motor now changes to delta after 3 s.

Press ++ctrl+z++ to undo the change.

## 10. Export the I/O list

The I/O list has one row per channel: address, symbol, type, comment, module, terminal, the connected device and its place. There are three ways to get it:

- **File › Export...** with **Include BOM, wire list and I/O list** adds the I/O list to the print or the PDF, after the bill of materials and the wire list.
- **File › Export Reports...** saves it as an Excel workbook or a CSV file.
- **Tools › PLC › I/O List...** opens the same export with the I/O list already chosen.

On the command line:

```
CircuitSimCli --project :/examples/plc-stardelta.csim --export-report plcio io.csv
```

writes the 12 rows as a CSV file. The shipped test runs the whole sequence, including a blocked rotor that trips `Q0`, and gives 30 points:

```
CircuitSimCli --project :/examples/plc-stardelta.csim --test :/examples/plc-stardelta.test.js
```

See [Command line](../reference/command-line.md) for all switches.

<figure markdown="span">
  ![The I/O list of the example with 12 rows](../assets/media/light/plc-io-list.png){ width="800" }
</figure>

## If something goes wrong

| Symptom | What it means | What to do |
|---|---|---|
| Nothing happens when you press `S1` | `Q0` is off, so `Q0_On` is 0; or an input is still forced. | Switch `Q0` on. Look for **Forcing active** in the status bar and unforce. |
| The CPU stays in STOP | Its supply L+ to M is below 19.2 V, or it was switched to STOP. | Read the warning in the **Messages** panel; click **PLC RUN/STOP** to switch it to RUN. |
| The simulation does not start; the **Messages** panel names a network | The network is not made of series and parallel connections, or an operand is unknown. | Fix the network or the operand that the message names. |
| You can't change the program | The license has no **PLC** feature, or the simulation runs. | Stop the simulation; see [License](../features/plc.md#licence). |
| The Scope lanes are gone after reopening | Version 0.18 kept PLC lanes for the current session only. | Add them again and save; since 0.19 they are saved. |

## Related pages

- [PLC](../features/plc.md): hardware, addresses, Ladder and FBD, forcing and the I/O list in detail.
- [Star-delta starter](../electrical/star-delta.md): the same starter with a timer relay.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): record signals over time.
- [Test scripts](../app/test-scripts.md): check a circuit with a script.
