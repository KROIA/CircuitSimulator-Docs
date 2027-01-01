---
title: "Settings and appearance"
description: "Change the theme, the grid, the language, the keyboard shortcuts and the other settings of Circuit Simulator."
---

# Settings and appearance

The settings belong to you, not to a project. They stay the same for every project you open on this PC.

Rules that belong to one project, such as its grid or symbol standard, are in **File → Project Settings** instead: [Projects, sheets and pages](projects.md#project-properties-and-project-settings).

## Open the settings

1. Choose **Tools → Settings**.
2. On the left is a tree of pages. Click a page to see its settings.
3. Looking for one setting? Type a word into the filter field at the top.
4. Click **Save** to keep your changes, or **Cancel** to drop them.

**Reset group** puts the settings of the page you see back to their defaults. If you close the window with changes, it asks: *Save the changed settings?*

![The settings window with the Shortcuts page](../assets/media/light/keyboard-settings-shortcuts.png)

## General

- **Editing:** how many undo steps the app keeps (*0 = unlimited*), the autosave interval in minutes (*0 = off*) and *Left drag on empty space pans the view*. With that switch on, ++shift++ + drag or a right drag draws the selection box.
- **Data folder:** where your projects and the examples are kept. Empty means the default folder.
- **Language:** English or German. The new language shows after the next start. **Tools → Language...** opens this page directly.
- **Updates:** whether the app looks for a new version at every start. **Check now** looks at once.
- **Scripts** and **License** have pages of their own. See [Automation with scripts](automation-with-scripts.md) and [Features](../features/index.md).

## Appearance

![The Appearance pages](../assets/media/light/settings-appearance.png)

- **Interface:** the theme (**System**, **Light** or **Dark**) and the size of the interface (100 to 200 %, after the next start). For a quick switch of the theme, use **View → Theme**.
- **Grid:** dots or lines, and whether the grid is part of an export.
- **Wires:** the line width of wires and pins.
- **Wire styles:** colour, width and pattern of bit, integer and real signal wires.
- **Contact mirrors:** the size of the contact mirrors below the coils. A change applies to the open project and to new projects.
- **Frames:** the drawing frames of each sheet format. See [Custom page frames](page-frames.md).

## Simulation

- **General:** whether parts driven beyond their ratings break, as a real part would. Also: whether AC signals pulse while simulating, and the coloured border around the canvas while a simulation runs.
- **Simulation colours:** the colour and line width of each named signal while simulating.

## Shortcuts

Every command with a key is listed here, sorted by area: File, Edit, View, Window, Navigation, Tools, Parts and more.

- The **Shortcuts** page itself lists every shortcut in one table: **Command**, **Shortcut** and **Page**. Double-click a row to go to its page.
- **Clashes** below lists keys that two commands share. Give one of them another key.
- To change a key, click its field and press the new keys. The **X** next to the field clears it.

**Help → Keyboard Shortcuts** opens this page too.

## Libraries

**Library folders** lists the folders where the app looks for your libraries. **Tools → Libraries → Manage Folders...** opens this page. See [Libraries](libraries.md).

## AI assistant

Here you switch the AI assistant on, choose whether it may only read or may edit, and set the limits of one request. **Provider settings...** sets up the connection to the AI provider.

![The AI assistant settings](../assets/media/light/settings-ai.png)

The easiest way in is **Tools → AI Assistant...**: the first time, it guides you through the setup. See [Working with the AI assistant](ai-assistant.md).

Some pages belong to a licensed feature. Without the license, they are shown but cannot be changed.

## Related pages

- [Navigation](navigation.md)
- [Working with the AI assistant](ai-assistant.md)
- [Libraries](libraries.md)
