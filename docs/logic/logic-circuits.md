---
title: "Logic circuits"
description: "Build logic circuits with logic parts and read their values from the wire colours."
---

# Logic circuits

A logic circuit works with signals that are 1 or 0. Gates combine these signals. Switches and buttons set them, and indicators show them. On this page you build a logic circuit and watch its values while it runs.

<figure markdown="span">
  ![An AND gate on a Logic sheet with two logic switches and an indicator](../assets/media/light/logic-and-gate.png){ width="600" }
</figure>

## Logic sheets

Logic parts go on a Logic sheet. Electrical parts go on an Electrical sheet. The domain chip at the left of the ribbon shows which kind of sheet is active.

To add a Logic sheet, right-click in the **Pages** panel and choose **New Sheet › Logic**. The new sheet opens in its own tab.

The **Component Browser** shows only the parts of the active sheet's domain. On a Logic sheet you see the library **Logic basics**.

<figure markdown="span">
  ![The Component Browser with the logic parts: interfaces, function blocks, gates, operating and display](../assets/media/light/logic-component-browser.png){ width="400" }
</figure>

## Gates

A gate has its inputs on the left (IN1, IN2, ...) and its output OUT on the right.

| Gate | OUT is 1 when ... | Inputs |
|---|---|---|
| AND | all inputs are 1 | 2 to 8 |
| OR | at least one input is 1 | 2 to 8 |
| NAND | not all inputs are 1 | 2 to 8 |
| NOR | no input is 1 | 2 to 8 |
| XOR (=1) | exactly one of the two inputs is 1 | 2 |
| NOT | the input is 0 | 1 |

An open input of AND, OR, NAND or NOR reads 0. An open NOT input gives 1 at the output.

### More or fewer inputs

AND, OR, NAND and NOR can have 2 to 8 inputs. Select the gate, then:

- press ++"+"++ (**Add Contact or Input**) to add an input, or
- press ++"-"++ (**Remove Contact or Input**) to remove one, or
- type the number in the **Inputs** field of the **Properties** panel.

## Operating and display parts

These parts let you set values and see results.

| Part | What it does |
|---|---|
| **Logic switch** | Each click while the simulation runs switches it between 0 and 1. **Initial state on** sets its value at the start. |
| **Logic button** | It is 1 only while you hold the mouse button on it. |
| **Constant** | A fixed value. You can change **Value** while the simulation runs. |
| **Clock generator** | Switches between 1 and 0 on its own, with **Period** and **Duty cycle**. |
| **Indicator** | A lamp for a bit. It lights when its input is 1. **Colour** picks red, green, yellow, white, blue or orange. |
| **Numeric display** | Shows an integer or a real number. |

Every part with its pins is on [Logic parts](parts.md).

## Read the values

While the simulation runs, each logic wire shows its value in colour: green for 1, blue for 0. Wires that carry a number are dashed and show a value badge.

To see what the colours mean, turn on the legend: **Simulation › Overlays › Legend**. The legend shows while the simulation runs.

X (amber) and Z (grey, dashed) mean that the value is not a clean 0 or 1. [Logic signals and values](signals-and-values.md) explains them.

## Example: the logic gates

This example shows all six gates side by side. Each gate gets the same two inputs, so you can compare their answers.

1. Choose **File › Open Example › Logic › Logic gates**.
2. Start the simulation: **Simulation › Start Simulation** (++space++).
3. Look at the indicators. With S1 = 0 and S2 = 0, P3 (NAND), P4 (NOR) and P6 (NOT of S1) light.
4. Click S1. Now P2 (OR), P3 (NAND) and P5 (XOR) light.

    <figure markdown="span">
      ![The Logic gates example in the dark theme with S1 = 1 and S2 = 0: P2, P3 and P5 light; the truth table beside the gates, the legend at the bottom right](../assets/media/light/logic-dark-legend.png){ width="700" }
    </figure>

5. Click S2 as well. Now P1 (AND) and P2 (OR) light.
6. Click S1 again, so only S2 is 1. Compare the indicators with the table above.

K1 to K6 are the gates AND, OR, NAND, NOR, XOR and NOT. P1 to P6 show their outputs.

## Example: a contactor controlled by logic

In a real plant, logic decides when a contactor may switch. This example starts a three-phase motor from logic.

1. Choose **File › Open Example › Logic › Logic-controlled contactor**.
2. Start the simulation.
3. Click the motor protection switch Q0 to switch it on. It starts switched off.
4. Press the start button S1. The contactor Q1 pulls in and the motor M1 runs. Q1 stays on when you let go of S1.
5. Wait. The lamp P1 lights 2 seconds later. An on-delay timer (TON) with a preset of 2 s delays it.
6. Press the stop button S2. Q1 drops out, M1 stops and P1 goes off.
7. Press S1 and S2 at the same time. Q1 stays off. The memory is an RS block, and in an RS block the reset wins.

The timer and the RS block are explained on [IEC function blocks](iec-function-blocks.md). How the logic reaches the contactor is on [Connecting logic](connecting-logic.md).

## Related pages

- [Logic signals and values](signals-and-values.md): 0, 1, X, Z and numbers.
- [IEC function blocks](iec-function-blocks.md): timers, counters, flip-flops and edge detection.
- [Logic parts](parts.md): every logic part with its pins.
- [Connecting logic](connecting-logic.md): interface pairs between logic and electrical parts.
