---
title: "Navigation"
description: "Move around a project: zoom, pan, fit, switch sheets and jump to a device, a cross-reference or a message."
---

# Navigation

A project soon has more than one sheet, and a sheet can hold blocks with their own sheets. This page shows how you move through all of it quickly.

## Zoom and pan

![Zoom with the mouse wheel and pan with the middle button](../assets/media/light/nav-pan-zoom.gif)

- **Zoom:** turn the mouse wheel. The sheet zooms around the mouse pointer, so point at the spot you want to see.
- **Zoom without a mouse:** **View → Zoom In** (++ctrl+plus++) and **View → Zoom Out** (++ctrl+minus++) zoom around the middle of the view.
- **Pan:** hold the middle mouse button and drag.
- **Pan with the left button:** if you prefer this, turn on *Left drag on empty space pans the view* in the [settings](settings.md). While a simulation runs, a left drag on empty space always pans.
- **See the whole sheet:** press ++f++ (**Fit**). ++shift+f++ (**Fit Page**) fits the whole page with its frame.

The right-click menu on an empty spot of the sheet has **Fit**, **Fit Page**, **Zoom In** and **Zoom Out** too.

## Switch sheets and pages

![Sheet tabs and the Project panel](../assets/media/light/nav-sheet-tabs.png)

- **Tabs:** every open sheet has a tab above the canvas. Click a tab to bring its sheet to the front.
- **Pages panel:** it lists every page of the project with its number and kind. A click on a page always opens it in its own tab.
- **Next and previous page:** ++ctrl+page-down++ and ++ctrl+page-up++ turn the page inside the current tab. ++home++ and ++end++ show the first and the last page (**First Page**, **Last Page**).
- **Close a tab:** ++ctrl+w++ (**View → Close Tab**).

Right-click a page in the **Pages** panel for more: **Open**, **Rename...**, **Delete**, **New Sheet** and **Save Sheet as Blueprint...**.

## Go into a block and back

A block has its own sheet inside. You can step down into it and back up.

1. Double-click the block. Its inner sheet opens in the same tab.
2. The path above the canvas shows every level from the top down to where you are. Click any part of the path to jump to that level.
3. To go back up, press ++alt+up++ or ++page-up++ (**Up One Level**).
4. To go down into the selected block with the keyboard, press ++page-down++ (**Down One Level**).

If there is no level to enter or leave, ++page-down++ and ++page-up++ turn the page instead.

To keep the outer sheet open, right-click the block and choose **Open in New Tab**. More on blocks: [Blocks](blocks.md).

## Jump and come back

Many places in the app take you to another spot in the project:

- double-click a cross-reference location, for example below a coil,
- double-click a row in the **Messages** panel,
- double-click a result in the find bar, or press ++enter++ on it.

Each sheet view remembers where it was. **Back** (++alt+left++ or the mouse back button) takes the view to its previous place, for example after you went into a block or followed a cross-reference. **Forward** (++alt+right++ or the mouse forward button) goes the other way.

## Find things

- **Find** (++ctrl+f++) opens the find bar. It searches device tags, notations, part names and sheet names in all blocks.
- **Find Part** (++slash++) shows the library and puts the cursor in its filter field. Type a few letters of the part you need.
- **Command Palette** (++ctrl+shift+p++) runs any command by its name. Type **@** and a tag to jump to that device. Type **+** and a name to place a part from the library.

![The command palette](../assets/media/light/command-palette.png)

## Several views side by side

Sometimes you want to see two sheets at once, for example a motor circuit and its control circuit. Right-click a tab:

- **Split Right** or **Split Down** moves the tab into a new group beside or below.
- **Move to Other Group** moves it into the other group.
- **Move Tab to Own Window** puts it into a window of its own, for a second screen. **Back to Main Window** brings it home.
- **Close Others** closes every other tab of the group.

You can also drag a tab: onto the edge of the canvas to split, onto another group to join it, or out of the main window to give it its own window.

**View → Second View** opens the same sheet a second time, so you can look at two places of one sheet.

More on tabs, groups and own windows: [Working with several documents](several-documents.md).

## Use the keyboard only

- ++f6++ and ++shift+f6++ (**Next Pane**, **Previous Pane**) move the keyboard focus between the ribbon, the library, the sheet, **Properties** and **Messages**.
- ++ctrl+f1++ shrinks the ribbon to its icons and gives the sheet more room.
- ++f11++ switches full screen on and off.

Every shortcut is listed in **Settings → Shortcuts**. You can change them there: [Settings](settings.md).

## Related pages

- [Drawing and editing wires](drawing.md)
- [Blocks](blocks.md)
- [Working with several documents](several-documents.md)
