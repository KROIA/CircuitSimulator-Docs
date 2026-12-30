---
title: "Animate a barrier from the schematic"
description: "Use the Barrier lesson example: a scene with the barrier, signal links from contactor K1 and potentiometer R1, the end switch back to B1, link lines, edge ports and a full-screen presentation."
---

# Animate a barrier from the schematic

In this tutorial a contactor in the schematic opens a barrier on a **scene**. The barrier's end switch reports back to the circuit and lights a lamp. You use the shipped example **Barrier lesson**. It takes about ten minutes.

<figure markdown="span">
  ![The scene tab Gate: the scene part Barrier1 selected, the Project panel with Gate under Scenes, Properties with the input defaults](../assets/media/light/scene-tab.png){ width="800" }
</figure>

## Before you start

- Circuit Simulator 0.14 or newer.
- Opening, simulating and Presentation are free. Placing scene parts and making signal links needs a licence with the **Visualisation** feature.
- The barrier is the assembly from [Building a barrier](assembly-barrier.md). You don't have to build it first: the example contains it.

## 1. Open the example

Choose **File → Open Example → Barrier lesson**. The project has:

- a circuit with contactor `K1`, potentiometer `R1`, position switch `B1` and lamp `H1`;
- the assembly `Barrier`;
- the scene `Gate`, listed under **Scenes** in the Project panel.

## 2. Open the scene tab

The project opens with its first scene, `Gate`, in a split beside the sheet. To open it again, double-click **Gate** under **Scenes** in the Project panel (or select it and press **Enter**); the **Pages** panel lists the scenes too. The scene tab has its own colour. Its ribbon has the tabs **Home**, **Insert** and **Arrange**: **Insert** has **Scene Part**, the **Links** group with **Link to Signal...** and **Link Shaft...**, and the groups **Shapes** and **Text and Image** for drawings of the scene's own; **Arrange** groups shapes and changes their order. The **Scene Hierarchy** lists the scene parts.

## 3. Place the barrier

The example already has the scene part `Barrier1`. To place one more:

1. Click **Insert → Scene Part** and choose **Barrier**, or drag **Barrier** from the **Assembly Library** onto the scene. An assembly file of your own goes in with **Scene Part → From File...** or by dropping the `.csasm` file onto the scene: it is copied into the project.
2. The new scene part is selected and gets a name, for example `Barrier2`. Rename it in **Properties**.
3. Move it with the gizmo or the key **M**.

You can also select `Barrier1` and press ++ctrl+d++ (**Duplicate**), or copy it with ++ctrl+c++ and paste it with ++ctrl+v++, also into another scene.

**Properties** shows the inputs of the part, for example `speed`. The value you type is used when nothing drives the input. Press **Ctrl+Z** to remove the extra part again. A double-click on a scene part (or **Open Assembly** in its context menu) opens its assembly.

## 4. Link the signals

Select `K1` on the sheet. The **Signal interface** panel at the bottom shows its signals. The example has these signal links:

| From | To | Meaning |
|---|---|---|
| `K1.on` | `Barrier1.open` | the contactor opens the barrier |
| `R1.position` (in %, so 0 to 1) | `Barrier1.speed` | the potentiometer sets the speed |
| `Barrier1.isOpen` | `B1.switch` | the end switch of the barrier drives the position switch |

Written as text, the barrier input is `scene:Gate/Barrier1.open`.

To make a link yourself:

- drag a signal in the **Signal interface** panel onto a port of the scene part, or
- select the scene part and click **Insert → Link to Signal...**, or right-click it and choose **Link to Signal...**, or
- right-click `K1` on the sheet and choose **Link to Scene Port...**.

The signals whose unit fits come first, and the filter field finds one by name; if the list is empty, it says why. The units of both ends must be of the same kind. The **Signal interface** panel lists all signal links of the project; click **×** on a link to remove it. Each link is one undo step. When you delete a linked scene part, the status bar says which links now lead nowhere; **Undo** brings the part back.

<figure markdown="span">
  ![The Signal interface panel: the signals of K1 and the ports of Barrier1 with their links and live values](../assets/media/light/scene-signal-interface.png){ width="800" }
</figure>

## 5. Run the simulation

1. Press **Space** to start the simulation.
2. Switch `K1` on: the barrier arm opens in the scene tab.
3. Turn `R1` to change the speed.
4. When the arm is fully open, `isOpen` switches `B1`, and `B1` lights `H1`.

`B1` switches **one step later**: in each step the circuit runs first, then the scene. The step is so short that you don't see the delay.

Hold the mouse over `Barrier1` to see the values of its ports and its links.

<figure markdown="span">
  ![The hover text of Barrier1: its ports open, speed, angle and isOpen with their values, and its three links](../assets/media/light/scene-hover.png){ width="400" }
</figure>

## 6. Show the link lines

While the simulation runs, hold **Ctrl** and click `Barrier1` (or `K1` on the sheet). Lines show its signal links: green is on, grey is off, blue is a number that is not 0. The parts at the other ends glow. **Esc** hides the lines. While you edit, select a part and choose **View → Show Links**: the links show as grey lines.

<figure markdown="span">
  ![Show Links for Barrier1: the sheet and the scene tab side by side, lines from K1 and R1 to the barrier, a line from the barrier to B1](../assets/media/light/scene-link-lines.png){ width="800" }
</figure>

Now open the scene tab in its own window: **View → Open Tab in Own Window**. A line to the other window ends at the window edge in a numbered **edge port**, for example ①. Click it: the other window comes to the front and the far end flashes.

<figure markdown="span">
  ![The scene tab in its own window: the line from K1 ends in edge port ① and starts again at ① in the other window](../assets/media/light/scene-edge-port.png){ width="800" }
</figure>

## 7. Show it with Presentation

Click **Presentation** in the scene tab, or **View → Presentation**. The scene fills the screen, for example on a projector, while the circuit keeps running. **Esc** leaves it.

<figure markdown="span">
  ![Presentation of the scene Gate while the project simulates: the barrier arm half open](../assets/media/light/scene-presentation.png){ width="800" }
</figure>

## If something goes wrong

| Symptom | What it means | What to do |
|---|---|---|
| A link is refused | The units of the two ends are of different kinds. | Pick a signal of the same kind (angle, ratio, yes/no). |
| You can't move the scene part | The simulation is running. | Stop the simulation first. |
| The part is a dashed placeholder | Its assembly is missing. | Read the warning in the Messages panel. |
| No link lines on the sheet | The simulation does not run on the whole project. | Start the simulation from the project. |

## Related pages

- [Building a barrier](assembly-barrier.md): draw the barrier assembly.
- [Visualisation](../features/visualisation.md): scenes, signal links and Presentation in short.
- [Running a simulation](running-a-simulation.md): start, pause, step, run until.
