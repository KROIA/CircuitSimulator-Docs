---
title: "Building a barrier"
description: "Draw a car park barrier as an assembly: shapes, a pivot, inputs, a flow that turns the arm and colours the lamp, a live test with Simulate, and saving it to a library."
---

# Building a barrier

An **assembly** is a small moving picture of a machine part. In this tutorial you build a car park barrier: an arm that opens from 0° to 90°, a lamp that is red when the barrier is closed and green when it is open, and a label that shows the angle. You draw the shapes, give the assembly two inputs, connect them in the **Flow** panel and test it with **Simulate**. It takes about fifteen minutes.

<figure markdown="span">
  ![An assembly tab: the barrier on the canvas, the Shape Tree on the left, Properties on the right, the Flow panel at the bottom](../assets/media/light/assembly-editor.png){ width="800" }
</figure>

## Before you start

- Circuit Simulator 0.11 or newer.
- Editing an assembly needs a license with the **Visualisation** feature. Without it, the assembly opens view only. Opening and **Simulate** are free.

Lengths are in mm and angles in degrees. The y axis points down.

## 1. Draw the shapes

1. Choose **File › New › Visualisation › Assembly**. A new tab opens with the Assembly editor. Its ribbon has the tabs **Home**, **Insert** and **Arrange**, and a **Tools** tab with the **AI** group (shown while the AI assistant is turned on in the settings).
2. **Insert › Rectangle**: draw the post at the bottom left. In **Properties**, set the **Name** to `Base`.
3. **Insert › Rectangle**: draw a long thin arm to the right of the post. Name it `Arm`.
4. **Insert › Ellipse**: draw a small lamp on the post. Name it `Lamp`.

Each new shape gets a name of its kind, such as `Rectangle1`. Give every shape that moves a clear name: the flow finds shapes by their name. While a tool is active, the status bar says what the next click does.

The **Shape Tree** on the left lists the shapes in drawing order: the first row is drawn at the back. Click a row to select the shape, drag rows to change the order, and double-click a name to rename it.

<figure markdown="span">
  ![The Shape Tree: the barrier's base, the arm, the lamp and the label](../assets/media/light/assembly-shape-tree.png){ width="250" }
</figure>

## 2. Set the pivot of the arm

The arm must turn around its left end, not around its middle. A shape turns around its **pivot**.

1. Click **Select** and select `Arm`. The **gizmo** appears at its pivot.
2. Choose **Home › Pivot** (or hold ++alt++) and drag the square in the centre of the gizmo to the left end of the arm, onto the post. Only the pivot moves; the arm stays where it is.
3. Test it: press ++r++ and move the mouse. The arm turns around the post. Press ++esc++ to cancel.

<figure markdown="span">
  ![The gizmo on the selected arm: move arrows, rotate ring, scale squares and the pivot](../assets/media/light/assembly-gizmo.png){ width="600" }
</figure>

The red and green arrows move along x and y, the orange ring turns, the squares at the arrow tips scale. ++m++, ++r++ and ++s++ move, turn and scale with the keyboard; for example ++m++ ++x++ ++3++ ++0++ ++enter++ moves 30 mm along x.

## 3. Give the assembly its inputs

1. Click an empty spot of the canvas, so that no shape is selected. **Properties** now shows the **Interface**.
2. Click **Add Input**. Set the **Name** to `angle`, the **Unit** to `deg`, **Minimum** 0 and **Maximum** 90.
3. Click **Add Input** again. Set the **Name** to `open` and the **Kind** to **On/off (bool)**.

<figure markdown="span">
  ![The interface in the Properties panel: the inputs angle (deg, 0 to 90) and open (bool), angle selected](../assets/media/light/assembly-interface.png){ width="300" }
</figure>

If Circuit Simulator refuses a change (a name that is already used, an unknown unit, a minimum above the maximum), the reason shows in the status line under the canvas.

## 4. Add a label with the angle

1. **Insert › Text**: draw it under the post (the open arm stands above it). Name it `Label`.
2. In **Properties › Text**, type `{angle} °`. You can also pick `angle` in **Show value**.

The label shows the number only, so write the unit into the text. To change a text later, select it and press ++f2++, or double-click it, and type on the canvas.

## 5. Build the flow

The **Flow** panel at the bottom shows the inputs on the left rail and the outputs and bound shape values on the right rail.

1. Click **+ Input angle** and **+ Input open** to add their blocks.
2. Place a **Map range** block: click it in the palette, then click in the flow. Double-click each parameter and set **inMin** 0, **inMax** 90, **outMin** 0, **outMax** -90 and **unit** `deg`. The arm turns up, so the angle is negative (y points down).
3. Drag a wire from the output of **angle** into the input of **Map range**.
4. Under **Drive a shape property or a joint:** choose `Arm` and **Rotation**. Drag a wire from the output of **Map range** onto the bind slot on the right.
5. Place two **Constant** blocks with the values `#e11d48` (red) and `#10b981` (green), and a **Select** block.
6. Wire **open** into **sel**, green into **a** and red into **b**.
7. Under **Drive a shape property or a joint:** choose `Lamp` and **Fill colour**. Drag a wire from the output of **Select** onto the bind slot.

<figure markdown="span">
  ![The Flow panel of the barrier: angle to Map range to Arm rotation, open to Select (two Constant colours into a and b) to Lamp fill colour](../assets/media/light/assembly-flow.png){ width="800" }
</figure>

Point at a block in the palette to read what it does. Circuit Simulator refuses a wire whose units do not fit, or a wire that makes a loop. After each change the flow runs once with the default inputs and shows the values at the ports. Each change is one undo step.

## 6. Test it with Simulate

1. Click **Home › Simulate**. The stimulus panel opens next to the canvas.
2. Move the **angle** slider: the arm turns and the label shows the angle.
3. Tick **open**: the lamp turns green.

<figure markdown="span">
  ![Simulate: the stimulus panel with the angle slider at 45 ° and the open checkbox ticked; the arm is half open, the lamp is green](../assets/media/light/assembly-simulate.png){ width="800" }
</figure>

While it simulates, the shapes cannot be edited, but the **Flow** panel can. Simulate never changes the document. Click **Simulate** again to stop.

## 7. Save and share

1. Choose **File › Save** and save the assembly as `Barrier.csasm`.
2. To share it, click **Home › Save to Library...**, choose a library and write a **Change note**.

The assembly is now a library item like a part: it has an id, a revision and a history, and the **Library Sync** dialog offers its updates to others (see [Sharing a library with a class](library-sharing.md)). The **Assembly Library** panel lists the assemblies of your libraries.

## If something goes wrong

| Symptom | What it means | What to do |
|---|---|---|
| The arm turns around its middle | The pivot is still in the centre of the arm. | Select `Arm`, choose **Pivot** and drag the centre square to the left end. |
| The arm turns down | **outMax** is 90 instead of -90. | Set **outMax** of **Map range** to -90. |
| A wire is refused | The units do not fit, or the wire makes a loop. | Read the status line under the canvas. |
| No gizmo, the Flow panel shows a banner | No license with the **Visualisation** feature. | You can still view and simulate the assembly. |

## Related pages

- [Libraries](libraries.md): your own libraries.
- [Sharing a library with a class](library-sharing.md): hand out library items and their updates.
- [Working with several documents](several-documents.md): projects, parts, frames and assemblies in one window.
