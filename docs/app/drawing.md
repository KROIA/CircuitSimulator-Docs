---
title: "Drawing and editing wires"
description: "Place parts, draw wires and branches, select, move, turn and delete parts and wires, and find a part on a big sheet."
---

# Drawing and editing wires

This page shows how to draw a schematic: placing parts, drawing wires, and changing what you drew. It works the same on Electrical and Logic sheets. If the app is new to you, start with [Your first circuit](../getting-started/first-circuit.md).

## Place parts

1. Find the part in the **Component Browser** on the left. Its groups follow the library, for example *Sources* or *Switches and pushbuttons*. Type into **Filter parts** or press ++"/"++ to search by name.
2. Click the part. It follows the mouse.
3. Click the sheet to place it. ++r++ turns it a quarter turn before you click, ++shift+m++ mirrors it.
4. ++esc++ or a right click stops placing.

You can also drag a part from the Component Browser onto the sheet. The **Insert** tab has the parts by group and **Recently used** for the last ones.

A part that drives a device (a coil, a push button, a lamp) gets its tag right away: `Q1`, `S1`, `P1`. Contacts start without a tag. [Bind them](#bind-contacts-to-a-coil) to the coil or button they belong to.

## Draw wires

1. Press ++w++ or click **Wire** on the **Home** tab.
2. Click a pin. The wire starts there and follows the mouse at right angles.
3. Click to set a corner. ++"/"++ flips the corner to the other side while the wire is open.
4. Click a pin, a wire or a net label to finish the wire there. A double click finishes it at the mouse; a right click finishes it at the last corner.
5. ++esc++ throws away the wire you are drawing. Pressed again, it goes back to the select tool.

Points snap to pins first, then to wires, then to the grid. A whole wire is one undo step.

**Branches:** start or end a wire on another wire. A dot shows the joint. Wires that only cross are not connected: there is no dot.

## Select

| To select | Do this |
|---|---|
| a part or one wire segment | click it |
| more elements, or take one away | ++ctrl++ + click |
| everything inside an area | ++shift++ + drag from left to right (or drag with the right mouse button) |
| everything an area touches | ++shift++ + drag from right to left |
| the run of a wire up to the next joint | double-click the wire; double-click again for the whole net |
| the whole net of a selected wire | ++u++ |
| everything on the sheet | **Edit** → **Select All** |

++esc++ clears the selection. A click on empty space does too.

## Move, turn and delete

- **Move:** drag a selected part or wire. Wires attached to a part follow it, and a new piece keeps a wire on its pin. Hold ++alt++ while you press to move only the selection, without the attached wires. The sheet shows the result before you let go.
- **Move with the mouse:** ++m++ (**Move with Mouse**) lets the selection follow the mouse without holding a button; a click places it, ++esc++ or a right click cancels.
- **Move a wire corner or end:** drag the small square at its end.
- **Turn and mirror:** ++r++ turns the selection, ++shift+m++ mirrors it, also while you drag it.
- **Delete:** ++del++ deletes the selection.
- **Undo:** ++ctrl+z++ undoes the last change, ++ctrl+y++ redoes it.

Copy, paste and **Duplicate** (++ctrl+d++) are on the **Home** tab and in the **Edit** menu. A pasted copy follows the mouse until you click.

## Bind contacts to a coil

An aux contact or a further contact of a push button switches with its device only once it is bound.

1. Click the coil (or the push button).
2. Press ++b++ (**Bind**).
3. Click the contact. Hold ++shift++ to bind several contacts one after the other, then press ++esc++.

Or select the contact and choose the device under **Bound to** in the **Properties** panel.

## Find a part

On a big sheet, **Edit** → **Find** (++ctrl+f++) finds a part by its tag or name and shows it. **Edit** → **Command Palette** (++ctrl+shift+p++) runs any command by its name.

## If something goes wrong

| What you see | What it means | What to do |
|---|---|---|
| No dot where two wires meet | They only cross. | Draw the wire again and end it on the other wire. |
| A contact does not switch in the simulation | It is not bound to a device. | Bind it (see above). |

## Related pages

- [Your first circuit](../getting-started/first-circuit.md): these steps in a small, complete example.
- [A tour of the window](../getting-started/tour.md): where the ribbon, the panels and the status bar are.
- [Blueprints](blueprints.md): save part of a schematic and place it again.
- [Working with several documents](several-documents.md): sheets side by side and tab groups.
