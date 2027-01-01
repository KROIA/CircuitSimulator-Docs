---
title: "A tour of the window"
description: "The parts of the main window: menu bar, ribbon, sheet tabs, component browser, properties, messages and the status bar."
---

# A tour of the window

The main window has the same layout in every editor: the menus and the ribbon at the top, the open documents as tabs in the middle, panels around them and the status bar at the bottom. This page names each part, so you know where to look.

## Menu bar

The menu bar holds the commands that don't depend on the editor:

| Menu | What is in it |
|---|---|
| **File** | **New ›** (**Project**, **PLC Project**, **Part**, **Visualisation ›** scenes and assemblies, **Library...**, **Frame...**), **New in This Project ›** (a sheet, a scene or an assembly), **Add Scene File to Project...**, **Open**, **Open Recent**, **Open Example**, **Save**, **Save As**, **Save as Blueprint...**, **Close**, **Print Preview...**, **Print...**, **Export...**, **Export Reports...**, **Export As ›** (PDF, SVG, PNG), **Project Properties**, **Project Settings**, **Exit** |
| **Edit** | **Undo**, **Redo**, **Cut**, **Copy**, **Paste**, **Duplicate**, **Delete**, **Select All**, **Find**, **Command Palette** |
| **View** | every panel to show or hide, **Reset This Editor's Layout**, **Ribbon**, **Status Bar**, **Full Screen**, the zoom (**Fit**, **Zoom In**, **Zoom Out**, **Fit Page**), **Previous Page** / **Next Page**, **Split Right**, **Split Down**, **Second View**, **Close Tab**, **Move Tab to Own Window**, **Presentation**, **Show Links** and the theme |
| **Tools** | **Settings**, **Libraries ›**, **Exercise ›**, **PLC ›**, **AI Assistant...**, **Language...**; **AI Settings** and **AI May Edit** while the AI assistant is on |
| **Help** | **Help** (++f1++), **Getting Started**, **Keyboard Shortcuts**, **Create Bug Report...**, **Send Feedback...**, **Check for Updates**, **License...**, **About** |

<figure markdown="span">
  ![The File menu open with its submenu New: Project, PLC Project, Part, Visualisation, Library and Frame](../assets/media/light/file-new-menu.png){ width="600" }
</figure>

## Ribbon

The ribbon under the menu bar shows the tools of the editor you work in. Its tabs take the editor's colour, and the chip at the top right names the editor (for example *Electrical*). On an Electrical sheet the tabs are:

| Tab | What you do there |
|---|---|
| **Home** | clipboard, undo, the tools **Select** (++v++), **Wire** (++w++) and **Bind** (++b++), **Rotate** (++r++), **Mirror**, **Find**, and **Display**: **Current flow**, **Legend** and the **Previous** / **Next** page |
| **Insert** | the recently used parts, **Find Part** (++"/"++), blocks, sheets, labels and drawing shapes |
| **Simulation** | **Start Simulation** (++space++), pause, single steps, speed, the scope, **Measure** (++p++), **Check › Circuit** |
| **Tools** | libraries, blueprints, buses, automation, **Output** (print preview, print, export, reports) and the AI assistant |
| **Exercise** | making exercises for students (see [Exercises](../app/exercises.md)) |
| **Block** | only inside a block: its appearance, parameters and lock |

Every editor has a **Tools** tab with the **AI** group, also the scene, assembly, part and frame editors.

**View › Ribbon** hides the ribbon; the menus still have every command. ++ctrl+shift+p++ or **Edit › Command Palette** finds any command by name.

## The sheet and its tabs

The middle shows the open documents as tabs: the sheets of a project, scenes and assemblies, and part, frame or library files. A project's sheet tab shows the drawing on its paper. Zoom with the mouse wheel, pan by dragging with the middle mouse button, and press ++f++ to fit the sheet into the view. A left drag on empty space draws a selection box. If you prefer to pan with it, turn on **Tools › Settings › General › Editing** › *Left drag on empty space pans the view*.

An empty sheet says in its middle how to start. A sheet is in one of two modes:

- **Edit mode**: you place parts, draw wires and change them.
- **Simulation mode**: the circuit runs. You click push buttons and switches to operate them, and the wires show the potentials. ++space++ switches between the two.

A click on a page in **Pages** opens it in its own tab, or brings forward the tab that already shows it. **Previous Page** and **Next Page** still page within the current tab.

You can split the middle into tab groups (**View › Split Right**, **Split Down**) to see two sheets at once. See [Working with several documents](../app/several-documents.md).

## Panels

The panels sit around the middle. Each one can be moved, stacked as tabs or closed; **View** lists them all.

| Panel | Where by default | What it is for |
|---|---|---|
| **Component Browser** | left | the parts to place, by group; with tabs **Blueprints**, **Pages** and **Project** |
| **Properties** | right | the tag, the parameters and the texts of the selected part |
| **Messages** | bottom | the findings of **Check Circuit** and the simulation; double-click one to see the place |
| **Scope** | bottom, hidden | signals over time while the circuit runs |
| **AI Chat** | right, hidden | the AI assistant (needs a license) |

If panels end up in the wrong place, **View › Reset This Editor's Layout** puts them back.

## Status bar

The status bar at the bottom says what the active tool does with the mouse, where the mouse is on the grid, the zoom, the mode (*Edit* or *Simulation*) and, while the circuit runs, the simulated time. On the right it counts the warnings and errors; a click opens **Messages**.

## Related pages

- [Your first circuit](first-circuit.md): use these parts of the window to draw and run a circuit.
- [Drawing and editing wires](../app/drawing.md): the tools of the Home tab in detail.
- [Working with several documents](../app/several-documents.md): tabs, tab groups and own windows.
