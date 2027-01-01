---
title: "Drawing and editing wires"
description: "Place parts, draw wires and branches, select, move, turn and delete parts and wires, and find a part on a big sheet."
---

# Drawing and editing wires

This page shows how to draw a schematic: placing parts, drawing wires, and changing what you drew. It works the same on Electrical and Logic sheets. If the app is new to you, start with [Your first circuit](../getting-started/first-circuit.md).

## Place parts

1. Find the part in the **Component Browser** on the left. Its groups follow the library, for example *Sources* or *Switches and pushbuttons*. Type into **Find a part** or press ++"/"++ (**Find Part**). The search knows everyday words too, such as *lamp*, *stop*, *motor* or *24V*. A part's tooltip says in short what it is; right-click it and choose **About This Part...** for the full text.
2. Click the part. It follows the mouse.
3. Click the sheet to place it. ++r++ turns it a quarter turn before you click, ++shift+m++ mirrors it.
4. ++esc++ or a right click stops placing.

You can also drag a part from the Component Browser onto the sheet. The **Insert** tab has **Find Part** and **Recently used** for the last ones. A part that belongs on a sheet of another kind, such as a logic gate on an Electrical sheet, offers a new sheet of that kind (for example **New Logic Sheet**).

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
| everything inside an area | drag over empty space from left to right (with ++shift++ the drag may start on a part) |
| everything an area touches | drag over empty space from right to left |
| the run of a wire up to the next joint | double-click the wire; double-click again for the whole net |
| the whole net of a selected wire | ++u++ |
| everything on the sheet | **Edit** → **Select All** |

++esc++ clears the selection. A click on empty space does too.

## Zoom, pan and turn pages

- The mouse wheel zooms, ++f++ fits the sheet into the view.
- A drag with the middle mouse button pans the view. While the simulation runs, a left drag on empty space pans too.
- If you prefer to pan with the left mouse button, turn on **Tools** → **Settings** → **General** → **Editing** → *Left drag on empty space pans the view*. Then ++shift++ + drag or a drag with the right mouse button draws the selection box.
- ++page-down++ and ++page-up++ turn to the next and the previous sheet.
- A double-click on the title block opens its fields (**Project Properties**).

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

To bind several separate contacts to one push button or switch, right-click it and choose **Bind Contacts...**: the tool stays armed, so click each contact in turn. **Unbind** (on a contact) and **Unbind Contacts** (on the push button or switch) take the binding away again.

## Find a part

On a big sheet, **Edit** → **Find** (++ctrl+f++) finds a part by its tag or name and shows it. Right-click a placed part for **Edit Part** (your own part, in the symbol editor) or, for a part from a library, **Edit in Library**. **Edit** → **Command Palette** (++ctrl+shift+p++) runs any command by its name.

## If something goes wrong

| What you see | What it means | What to do |
|---|---|---|
| No dot where two wires meet | They only cross. | Draw the wire again and end it on the other wire. |
| A contact does not switch in the simulation | It is not bound to a device. | Bind it (see above). |
| A left drag draws a box instead of moving the view | Since version 0.22 a left drag on empty space selects. | Pan with the middle mouse button, or turn on the setting (see above). |
| A key such as ++w++ or ++del++ only shows a message | The simulation runs, and editing waits for it. | Stop the simulation with ++space++. |

## Related pages

- [Your first circuit](../getting-started/first-circuit.md): these steps in a small, complete example.
- [A tour of the window](../getting-started/tour.md): where the ribbon, the panels and the status bar are.
- [Navigation](navigation.md): zoom, pan, turn pages and jump to a part.
- [Blueprints](blueprints.md): save part of a schematic and place it again.
- [Working with several documents](several-documents.md): sheets side by side and tab groups.
