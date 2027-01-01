---
title: "PLC input to contactor"
description: "Read a pushbutton through a digital input, run a pulse timer on a Logic sheet and switch a contactor coil through a digital output: interface pairs, Place Other Side, the split tab and cross-references."
---

# PLC input to contactor

Electrical parts and logic parts live on separate sheets. An **interface pair** connects them: one device with an electrical side on an Electrical sheet and a logic side on a Logic sheet. In this tutorial a pushbutton S1 reads into the digital input K1, a pulse timer K3 holds the signal for 5 seconds, and the digital output K2 switches the contactor coil Q1. It takes about fifteen minutes.

<figure markdown="span">
  ![The Logic sheet "Main – Logic" with the logic sides of K1 and K2, the pulse timer K3 and the numeric display P1; the domain chip reads Logic](../assets/media/light/logic-sheet.png){ width="800" }
</figure>
<!-- shot: logic-sheet (retake with the Pages panel listing Main and Main – Logic) -->

## Before you start

- Circuit Simulator 0.12 or newer.
- You know how to place parts and draw wires (see [Logic circuits](logic-circuits.md)).

The domain chip at the left of the ribbon shows the domain of the active sheet: **Electrical** or **Logic**. The **Component Browser** lists only the parts of that domain.

## 1. Draw the electrical input

1. Choose **File › New › Project**. The new project has one Electrical sheet, `Main`.
2. From the **Component Browser** place a **DC supply** (G1, 24 V) at the left, a **Pushbutton NO** (S1) to its right, and below S1 the **Digital input 24 V DC** from the category **Interfaces**. It gets the tag K1. This is the electrical side of K1 with the terminals **I** and **M**.
3. Click **Home › Wire** and draw the 24 V rail from **L+** of G1 to the top of S1, the wire from the bottom of S1 to **I** of K1, and the 0 V rail from **M** of G1 to **M** of K1.

## 2. Place the logic side of K1

1. Right-click K1 and choose **Place Other Side**.
2. The project has no Logic sheet yet, so Circuit Simulator makes the sheet `Main – Logic` and places the logic side of K1 there, at the same position. The whole step is one undo step.

Under each side, Circuit Simulator writes where the other side is, for example */2.2* (sheet 2, column 2).

<figure markdown="span">
  ![The interface pair K1: left the electrical side on the Electrical sheet (terminals I and M, cross-reference /2.2), right its logic side on the Logic sheet (output OUT, cross-reference /1.2)](../assets/media/light/interface-pair.png){ width="600" }
</figure>

## 3. Build the logic program

Open the sheet `Main – Logic` in the **Pages** panel. It opens in its own tab, next to `Main`. The domain chip now reads **Logic**, and the **Component Browser** shows the logic parts.

1. From **Interfaces** place the **Digital output 24 V DC** at the right. Place it first, so that it gets the tag K2. This is its logic side with the input **IN**.
2. From **Function blocks** place a **TP pulse timer** between K1 and K2. It gets the tag K3. Its **Preset time PT** is 5 s.
3. From **Operating and display** place a **Numeric display (real)** (P1) below K3 and set its **Unit** to `s`.
4. Wire **OUT** of K1 to **IN** of K3, **Q** of K3 to **IN** of K2, and **ET** of K3 to the input of P1. P1 shows how long the pulse has run.

## 4. Place the electrical side of K2

1. Right-click K2 and choose **Place Other Side**. Circuit Simulator places its electrical side on `Main`, the first Electrical sheet of the project.
2. Click the tab `Main`. Place a **Contactor / relay coil** (Q1) below K2.
3. Wire **L+** of K2 to the 24 V rail, **Q** of K2 to **A1** of Q1, and **M** of K2 and **A2** of Q1 to the 0 V rail.
4. Click **Simulation › Check › Circuit**. The **Messages** panel should show no errors and no warnings. The note *The coil of Q1 switches no contacts.* is fine for this tutorial.

## 5. Edit both halves in the split tab

1. On `Main`, select K1 and choose **Tools › Interface › Edit Interface**. You can also right-click K1 and choose **Edit Interface**, or **Ctrl+double-click** it.
2. A split tab `Main ▸ Main – Logic` opens. It is a third tab, beside the tabs `Main` and `Main – Logic`: the Electrical sheet on the left, the Logic sheet on the right. The partner side of the selected part is outlined in the other half.

<figure markdown="span">
  ![The split tab "Main ▸ Main – Logic": K1 selected on the Electrical sheet on the left, its logic side outlined on the Logic sheet on the right; Properties shows K1](../assets/media/light/interface-split.png){ width="800" }
</figure>

3. Click into the right half. The ribbon, the **Component Browser** and the domain chip follow the half you work in, here **Logic**. Select K3 to see its parameters in **Properties**.

<figure markdown="span">
  ![The split tab with the Logic half active: the pulse timer K3 selected, Properties shows its parameters, the domain chip reads Logic](../assets/media/light/workspace-split-tab.png){ width="800" }
</figure>

4. Press ++esc++ to close the split tab. Only the split tab closes; the tabs `Main` and `Main – Logic` stay open.

## 6. Follow the cross-references

1. On `Main`, double-click the cross-reference */2.2* under K1. Circuit Simulator jumps to the logic side of K1 on `Main – Logic`.
2. Click **Back** (++alt+left++) to return.

## 7. Simulate

1. Click **Simulation › Start Simulation** (++space++).
2. Click S1 on `Main` once. K1 reads 24 V, K3 starts its pulse, and K2 switches Q1 on.
3. Q1 stays on for 5 seconds, also after you let go of S1. On `Main – Logic` P1 counts up to 5 s. Then Q1 drops out.
4. Click **Simulation › Stop Simulation**.

## If something goes wrong

| Symptom | What it means | What to do |
|---|---|---|
| The digital input is not in the **Component Browser** | The active sheet is a Logic sheet, and the browser shows the logic parts. | Open `Main` or search: parts of the other domain show greyed with a hint; clicking one offers **New Electrical Sheet** in the status bar. |
| The timer got the tag K2 | It was placed before the digital output. | Rename it in **Properties**, or undo and place the digital output first. |
| *Interface K2: the electrical side is not placed; its pins are open.* | Only one side of K2 is placed. | Right-click K2 and choose **Place Other Side**. |
| Q1 never pulls in | L+ or M of K2 is not wired. | Check the wires of K2 on `Main` and click **Simulation › Check › Circuit**. |
| Q1 drops out at once | The wire from **Q** of K3 to K2 goes from **ET** instead. | Wire **Q** of K3 to **IN** of K2. |

## Related pages

- [Connecting logic](connecting-logic.md): interface pairs and the other bridge parts.
- [IEC function blocks](iec-function-blocks.md): TP, TON, TOF and the other blocks.
- [Logic parts](parts.md): every logic part with its inputs, outputs and parameters.
- [Running a simulation](../app/running-a-simulation.md): start, stop and speed.
