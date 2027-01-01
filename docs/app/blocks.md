---
title: "Blocks"
description: "Group parts into hierarchical blocks with ports, parameters and buses, and reuse them from libraries."
---

# Blocks

A **block** is a piece of circuit with its own sheets, packed into one symbol. You draw it once and place it as often as you like. Each placed copy is an **instance** of the block, with the tag letter A: A1, A2 and so on.

A block can place other blocks inside. So a circuit can have several levels, like a machine with its subassemblies.

Example: a *Delayed light* block holds a timer relay, a contact and a lamp. You place it twice, as A1 and A2, and give each its own delay.

To see this in action, open **File → Open Example → Electrical → Nested blocks**: two delayed lights, each a block with a nested timer stage.

![The example Nested blocks](../assets/media/light/blocks-nested-example.png)

## Make a block

### A new, empty block

1. Right-click **Blocks** in the **Project** panel and choose **New Block**. You can also use **Insert → Block → New Block**.
2. Give the block a name. In the **Project** panel you can rename it any time with ++f2++.
3. The block opens with an empty sheet. Draw its circuit as usual.
4. Add ports for the connections to the outside (see below).

### A block from a piece of your circuit

Your sheet has grown, and one part of it belongs together? Turn it into a block.

1. Select the parts and wires that should go into the block.
2. Right-click one of them and choose **Create Block from Selection**.

The selection is replaced by one instance of the new block. The circuit stays electrically the same: each net that leaves the selection becomes a port of the block, and the devices inside keep their tags.

![Create Block from Selection](../assets/media/light/blocks-create-from-selection.png)

The command is refused, with a message in the **Messages** panel, when the selection lies on more than one sheet, contains a port, or holds only some parts of a device. A device always moves with all its parts.

### Dissolve a block

Right-click an instance and choose **Dissolve Block**. Its content comes back onto the sheet, and each port becomes a wire to the outside. The block itself stays in the project, so other instances keep working.

## Ports: the connections to the outside

A block connects to the rest of the circuit through **ports**. Every port you place inside the block becomes a **pin** on its symbol.

Place a port from **Insert → Block**:

| Button | Pin on the symbol |
|---|---|
| **Input** | left side |
| **Output** | right side |
| **Bidirectional** | bottom side |

Select a port and give it a **Name** in the **Properties** panel, for example `L+` or `IN`. The name shows next to the pin.

Inside the block, a wire to the port works like a wire to the pin outside. Port and pin are the same point of the circuit.

## Go into a block and back

- **Double-click** an instance to go into it. This works while editing and while simulating.
- While editing, a change inside an instance changes the block itself, and so every instance.
- **Up One Level** (++page-up++, ++alt+up++ or ++esc++) goes back out. ++esc++ first cancels what you are doing and clears the selection; the next ++esc++ goes up.
- **Down One Level** (++page-down++) goes into the selected instance.
- Right-click an instance and choose **Open in New Tab** to keep the outer sheet open as well.

The path at the top left of the view shows where you are. Click a level in the path to jump there.

![The path inside a nested block](../assets/media/light/blocks-breadcrumb.png)

While the simulation runs, every instance has its own state. Go into A1 in one view and into A2 in a second view to watch both side by side. More in [Navigation](navigation.md).

![Two instances side by side](../assets/media/light/blocks-split-view.png)

## The Block tab

While you are inside a block and editing, the ribbon has a **Block** tab:

- **Appearance** opens the look of the block in its own tab: move the pins along the sides, change the size, the title, the description and an image.
- **Parameters** opens the parameter table of the block.
- **Lock** locks the block (see below).

## Parameters

A block can have its own **parameters**, for example a delay that each instance sets for itself.

1. Go into the block and choose **Block → Parameters**.
2. Click **Add Parameter**. Give it a key, for example `delay`, a label, a type, a unit and a default value.
3. Click **OK**.

![The parameter table of a block](../assets/media/light/blocks-parameters.png)

Now select an instance. Its parameters show in the **Properties** panel, and each instance keeps its own value. An empty value means the default.

### Formulas

A value that starts with `=` is a formula. Inside the *Delayed light* block, the timer delay could be `=delay*2`. In A1 with `delay` = 1, the relay waits 2 s; in A2 with `delay` = 3, it waits 6 s.

Formulas know `+ - * /`, parentheses, SI prefixes such as `4.7k` or `100m`, and the parameter keys of the block the part sits in.

### Orphaned values

If a block no longer has a parameter, the instances keep their old value for it. The **Properties** panel lists these under **Orphaned values** with a **Remove** button.

## Buses

A **bus** groups several conductors into one thick wire, for example L1, L2, L3 and N.

1. In the **Project** panel, right-click **Bus types** and choose **New Bus Type...**.
2. Name it and add its conductors with **Add Member**.
3. To give a block a bus pin, set the port's **Bus type** to that name.

For each bus type, the library offers a fan-out part. It breaks the bus out into its single conductors. **Edit Bus Type...** changes a bus type later; one that is still used cannot be deleted.

## Find where a block is used

In the **Project** panel, every block lists the places where it is used, for example *A1/A3*. Double-click a place to open that instance. **Where Used** in the right-click menu unfolds this list.

## Locked blocks

A **locked** block can be placed, simulated and exported, but nobody can look inside or change it. Its pins, name and parameters stay visible. This is useful for a teacher, or to hand out a finished subassembly.

- Lock a block while it is open: **Block → Lock**.
- Unlock it in the **Project** panel: right-click the block and choose **Unlock**.
- The **Project** panel shows a lock icon on locked blocks.

## Blocks from a library

A block placed from a library is **read-only** in your project. You can place it as often as you like, but not change it. To change it anyway, right-click it in the **Project** panel and choose **Make Local Copy**. Your copy is no longer linked to the library.

**Tools → Libraries → Export Block to Library...** writes a block of yours into a library, so other projects can use it. More in [Libraries](libraries.md).

## Related pages

- [Navigation](navigation.md)
- [Projects, sheets and pages](projects.md)
- [Libraries](libraries.md)
