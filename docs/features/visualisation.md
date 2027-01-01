---
title: "Visualisation"
description: "Assemblies and scenes: moving pictures of machine parts, linked to your circuit with signal links, with link lines, edge ports and a full-screen presentation."
---

# Visualisation

With **Visualisation** your circuit moves a machine on the screen. You draw a machine part as an **assembly**, put it on a **scene**, and **link** signals of the circuit to it. When you simulate, the barrier opens, the door moves, the lamp lights.

<figure markdown="span">
  ![The scene tab Gate of the barrier lesson: the scene part Barrier1 selected, the Project panel with Gate under Scenes, Properties on the right](../assets/media/light/scene-tab.png){ width="800" }
</figure>

## Assemblies

An **assembly** is a small moving picture of a machine part: shapes, inputs and outputs, and a **Flow** that turns the inputs into movement and colour. You test it on its own with **Simulate**. An assembly is a library item like a part. See the tutorial [Building a barrier](../app/assembly-barrier.md).

The scene and assembly editors have the **Shape Tree** panel, which lists the shapes of the picture. Their ribbon's **Tools** tab has the **AI** group; the scene editor also has **Automation** there.

## Scenes and scene parts

A **scene** shows the machine that your circuit controls. Create one with **File › New in This Project › Visualisation › Scene in This Project**; it is listed under **Scenes** in the Project panel. Double-click it there to open its tab. When you open a project with a scene, its first scene opens in a split beside the sheet.

An assembly placed on a scene is a **scene part**, for example `Barrier1` from the assembly `Barrier`. Place it with **Insert › Scene Part**, or drag it from the **Assembly Library** onto the scene. **Insert › Scene Part › From File...**, or dropping a `.csasm` file onto the scene, copies the assembly of that file into the project and places it. In **Properties** you set its input defaults. Double-click a scene part (or choose **Open Assembly**) to open its assembly.

Since 0.21 you can copy scene parts: **Copy** (++ctrl+c++), **Cut** (++ctrl+x++), **Paste** (++ctrl+v++) and **Duplicate** (++ctrl+d++) are in the group **Home › Clipboard** and in the right-click menu. You can paste into the same scene, into another scene or into a scene of another project. The drawing order (**Bring to Front**, **Send to Back** and so on) and **Group** are on the tab **Arrange**.

A scene also has shapes of its own, for example a road or a floor: **Insert › Shapes** (Rectangle, Ellipse, Line, Polygon, Pie) and **Insert › Text and Image**.

A `.csscene` file holds one scene and the assemblies it uses. To use it in your project, choose **File › Add Scene File to Project...**, right-click the Project panel and choose **Add Scene File...**, or drag the file onto the Project panel. The scene and its assemblies are copied into the project; the file stays as it is. **Undo** removes the copy again.

## Signal links

A **signal link** joins one signal of the circuit with one port of the scene:

- a circuit signal drives an input of a scene part, for example `K1.on` → `Barrier1.open`;
- an output of a scene part drives an action in the circuit, for example `Barrier1.isOpen` → position switch `B1.switch`.

Scene signals are written `scene:<Scene>/<part>.<port>`, for example `scene:Gate/Barrier1.open`. This works in Pause When, Run Until, the Scope, scripts, tests and the command line.

The units of both ends must be of the same kind, and values are converted (50 % becomes 0.5). A scene output acts on the circuit **one step later**, so a loop such as motor → door → end switch → motor works without an endless loop.

You make links in the **Signal interface** panel (drag a signal onto a port), or with the AI assistant. **Link to Signal...** and **Link to Scene Port...** open the part's columns in the Signal interface; pick the partner there. You find them on the scene tab under **Insert › Links** and in the right-click menu of a part. The panel shows in the scene editor by default.

### The Signal interface

The **Signal interface** panel has three tabs.

- **Part** shows the selected part in three columns. **A · Signals in** lists the outputs of the parts linked to it. **B · This part** shows its own slots. **C · Receivers** lists the parts its outputs feed.
- **Signals and ports** lists every signal and scene port.
- **All links** lists every signal link and shaft of the project, each with a **×**.

In the **Part** tab, curved lines join the slots. A **→N** badge counts the receivers of an output.

To link, drag a signal onto a slot. While you drag, the slots that fit and the slots with the same name light up. Drop it on a slot that is already linked: the new link replaces the old one in one undo step. The **×** on a slot removes its link.

With the keyboard, select a slot and press ++enter++. Then pick its partner from the list.

**Open in Window** shows the columns in a larger window that follows the selection. While the simulation runs, the columns show live values and are read-only.

<!-- shot: scene-signal-interface -->
<figure markdown="span">
  ![The Signal interface panel, tab Part: the columns A · Signals in, B · This part and C · Receivers for Barrier1, joined by curved lines](../assets/media/light/scene-signal-interface.png){ width="800" }
</figure>

## Link lines and edge ports

While simulating, hold **Ctrl** and click a part on a sheet or a scene part. Lines show its signal links, coloured by value: green is on, grey is off, blue is a number that is not 0. **Esc** hides them. **View › Show Links** does the same for the selected part, also while editing (then the lines are grey).

<figure markdown="span">
  ![Show Links for Barrier1: lines from K1 and R1 to the barrier and from the barrier to B1](../assets/media/light/scene-link-lines.png){ width="800" }
</figure>

When the other end is in another window, the line ends in a numbered **edge port**, for example ①, at the window edge. Click it: the other window comes to the front and the far end flashes.

<figure markdown="span">
  ![The scene tab in its own window: the line from K1 ends in edge port ① and starts again in the other window](../assets/media/light/scene-edge-port.png){ width="800" }
</figure>

Hold the mouse over a part while simulating to see its links and the values of its ports.

<figure markdown="span">
  ![The hover text of Barrier1 with its ports, values and links](../assets/media/light/scene-hover.png){ width="400" }
</figure>

## Presentation

**View › Presentation** shows the scene full screen, for example on a projector: no grid, nothing to edit. **Esc** leaves it.

<figure markdown="span">
  ![Presentation of the scene Gate: the barrier arm half open](../assets/media/light/scene-presentation.png){ width="800" }
</figure>

## License { #licence }

Opening, viewing, simulating and Presentation are free. Editing assemblies and scenes, placing scene parts and making signal links need a license with the **Visualisation** feature. It costs nothing (price *No charge*), but it needs a license file: **Help › License...** in the app.

Without it, the entries under **File › New › Visualisation** are greyed, and their tooltip names the license. Scenes and assemblies open view only, with a bar that says what you can still do and a **License...** button. Their links still run.

## Related pages

- [Building a barrier](../app/assembly-barrier.md): draw the barrier assembly.
- [Animate a barrier from the schematic](../app/animate-barrier.md): link the barrier to a circuit and run it.
