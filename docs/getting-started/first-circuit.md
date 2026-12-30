---
title: "Your first circuit"
description: "Draw a self-holding circuit with two push buttons, a contactor and a lamp, then start the simulation and operate it."
---

# Your first circuit

In about ten minutes you draw a **self-holding circuit**, the classic first control circuit. A Start button switches a contactor on. The contactor keeps itself on through one of its own contacts. A Stop button switches it off again. A lamp shows when the contactor is on.

A **contactor** is a switch that a coil operates: when current flows through the coil, it pulls its contacts closed. The coil and its contacts are separate symbols on the sheet, but they belong to the same device, here `Q1`.

!!! tip "Also in the app, without the internet"
    **Help** → **Getting Started** shows the same steps in a window beside the sheet. To see the finished circuit first, open **File** → **Open Example** → **Getting started** → **Latch (start here)**, press ++space++ and click `S2`.

## Before you start

- Circuit Simulator is installed (see [Getting started](index.md)).

## 1. Start a new project

1. On the start page, click **New Electrical Project**. Or choose **File** → **New** → **Project**.
2. An empty Electrical sheet opens. The middle of the sheet says how to start.

On the sheet, the mouse wheel zooms and a drag with the middle mouse button pans the view. A left drag on empty space draws a selection box. ++f++ fits the sheet into the view.

## 2. Place the parts

The **Component Browser** on the left lists the parts by group. Click a part, then click the sheet to place it, or drag the part onto the sheet. ++"/"++ (**Find Part**) puts the cursor in its search field; everyday words such as *lamp*, *stop* or *24V* find the parts too. ++r++ turns the part while you place it, ++esc++ stops placing.

Place these parts. The exact place doesn't matter.

| Part | Tag | Where | What it does |
|---|---|---|---|
| **DC supply** | `G1` | on the left | 24 V between its pins **L+** and **M** |
| **Pushbutton NC** | `S1` | top middle | Stop: opens while you press it |
| **Pushbutton NO** | `S2` | under `S1` | Start: closes while you press it |
| **Aux contact NO** | – | beside `S2` | becomes the self-holding contact |
| **Contactor / relay coil** | `Q1` | under `S2` | the contactor's coil |
| **Aux contact NO** | – | top right | switches the lamp |
| **Lamp** | `P1` | under the second contact | lights while `Q1` is on |

Each new part gets a **tag**, its name on the sheet, from its tag letter: Q for a contactor, K for a relay or a timer, P for a lamp, S for a push button. The examples use the older letters K for a contactor and H for a lamp; both work the same.

<figure markdown="span">
  ![The parts of the first circuit placed on the sheet, not wired yet](../assets/media/light/first-circuit-placed.png){ width="600" }
</figure>

## 3. Bind the contacts to the coil

An aux contact does nothing until it belongs to a device.

1. Click the coil `Q1`.
2. Press ++b++ (**Bind**). A dashed line follows the mouse.
3. Hold ++shift++ and click both aux contacts, then press ++esc++.

The contacts now read `Q1`, their pins are numbered 13-14 and 23-24, and they switch with the coil. Instead of the bind tool, you can also click a contact and choose `Q1` under **Bound to** in the **Properties** panel.

<figure markdown="span">
  ![The bind tool armed on the coil Q1: the self-holding contact is bound, the dashed line runs to the lamp contact](../assets/media/light/bind-tool.png){ width="600" }
</figure>

## 4. Draw the wires

Press ++w++ (**Wire**). Click a pin to start a wire and click the next pin to finish it. Each click in between adds a corner. ++esc++ leaves the wire tool.

1. **L+** of `G1` to pin **1** of `S1`, and on to pin **23** of the lamp contact.
2. Pin **2** of `S1` to pin **1** of `S2`, and on to pin **13** of the self-holding contact.
3. Pin **2** of `S2` to **A1** of `Q1`. Then pin **14** of the self-holding contact to the same wire.
4. **A2** of `Q1` to **M** of `G1`.
5. Pin **24** of the lamp contact to **X1** of `P1`, and **X2** of `P1` to the wire from **A2** to **M**.

"And on" means a branch: start the next wire on the wire you drew, or end it there. A dot shows the joint. Two wires that only cross are not connected.

<figure markdown="span">
  ![The finished self-holding circuit: G1 on the left, S1 and S2 in the middle with the self-holding contact beside S2, the coil Q1 below, and the lamp P1 on the right behind the second contact of Q1](../assets/media/light/first-circuit-wired.png){ width="600" }
</figure>

## 5. Run it

1. Press ++space++ (**Start Simulation**). The sheet shows the running circuit.
2. Click `S2`. `Q1` picks up and `P1` lights. Let go: `Q1` stays on, because its own contact 13-14 now bridges `S2`. That is the self-holding.
3. Click `S1`. The circuit opens, `Q1` drops out and `P1` goes dark.
4. Press ++space++ again (**Stop Simulation**) to go back to drawing.

<figure markdown="span">
  ![The circuit while it runs: Q1 holds itself, the lamp P1 lights and dots show the current flow](../assets/media/light/first-circuit-running.png){ width="600" }
</figure>

## If something goes wrong

In the ribbon, **Simulation** → **Check** → **Circuit** (*Check Circuit*) lists what is wrong. The **Messages** panel shows each finding; double-click one to see the place.

| What you see | What it means | What to do |
|---|---|---|
| A message says *This contact is not bound to a coil or button* | An aux contact is not bound. | Do step 3 again for that contact. |
| A warning says *No supply* | The circuit has no supply, or `G1` is missing. | Place the **DC supply** from **Sources** and wire it (wires 1 and 4). |
| Nothing happens when you click `S2` | **L+** or **M** of `G1` is not wired, or a wire doesn't end on a pin. | Check wires 1 and 4. |
| `Q1` drops out when you let go of `S2` | The self-holding contact is not parallel to `S2`, or it belongs to another device. | Check wires 2 and 3 and the contact's **Bound to**. |
| `P1` stays dark while `Q1` is on | The lamp contact is not bound to `Q1`, or **X2** is not wired to **M**. | Bind the contact, check wire 5. |

## Related pages

- [A tour of the window](tour.md): what the ribbon, the panels and the status bar are for.
- [Drawing and editing wires](../app/drawing.md): more about placing, wiring and moving parts.
- [Running a simulation](../app/running-a-simulation.md): pause, single steps, speed and the scope.
- [Examples and saving](examples-and-saving.md): the example projects and how to save your own.
