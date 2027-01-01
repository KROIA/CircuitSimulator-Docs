---
title: "Examples and saving"
description: "Open the example projects, save your own projects as .csim files and get work back from an autosave."
---

# Examples and saving

## Open an example

Circuit Simulator ships with example projects. You find them in two places:

- on the **start page** (shown while no project is open), on the right, sorted by topic; a click opens one;
- in the menu **File › Open Example**, with one submenu per topic: **Getting started**, **Electrical**, **Logic**, **PLC**, **Scenes and machines** and **Exercises**.

![File › Open Example with its topic submenus](../assets/media/light/file-open-example.png)

Start with **Latch (start here)**. The note *Start here: how it works* on its sheet says what to press and what happens. Press ++space++ to start the simulation and click the buttons.

An example opens as a new, untitled project. You can change it as much as you like: the example itself stays as it is. To keep your version, save it under your own name.

## Save and open your projects

- **File › Save** (++ctrl+s++) saves the document of the active tab. The first time, it asks for a name and a folder.
- **File › Save As** saves it under a new name.
- **File › Open...** (or **Open...** on the start page) opens a project, a library, a part, a frame, an assembly or a scene file.
- **File › Open Recent** and the list on the start page show the files you opened last.

A project is one `.csim` file with all its sheets. The **Open** and **Save** dialogs start in your data folder, by default `Documents\CircuitSimulator\`. You can change it in **Tools › Settings › General › Data folder**.

## Autosave and recovery

Circuit Simulator saves a copy of your unsaved changes every 2 minutes. The interval is in **Tools › Settings › General › Editing** (*Autosave interval in minutes (0 = off)*). The autosave never overwrites your own file.

If Circuit Simulator was not closed properly, the next start shows **Recover Projects** with the projects that had unsaved changes:

- **Restore** opens the selected project from its autosave. Save it to keep the changes.
- **Discard** deletes the selected autosaves.
- **Later** keeps them; they are offered again at the next start.

## Related pages

- [Your first circuit](first-circuit.md): draw your own circuit.
- [Updates](updates.md): how Circuit Simulator tells you about a new version.
