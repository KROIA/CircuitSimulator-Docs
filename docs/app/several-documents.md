---
title: "Working with several documents"
description: "Open a project, a library, a part and a frame in one window, save each on its own, use own windows and one AI conversation per tab."
---

# Working with several documents

In this tutorial you open a project, a library, a part and a frame side by side in one window. You see how the ribbon changes with the tab, save one document without touching the others, put tabs side by side, move a tab into a window of its own and back, and give each tab its own AI conversation. It takes about ten minutes.

Each open file is a **document**. Each document has its own tab, its own undo history and its own **Save**.

<figure markdown="span">
  ![The main window with a project tab, a part tab and a frame tab, the domain chip at the top right](../assets/media/light/workspace-tabs.png){ width="600" }
</figure>

## Before you start

- A library file (`.cslib`) with a few parts, if you have one. Without one, skip steps 2 and 3: the rest works the same.
- For the last step: the AI assistant switched on (see [Working with the AI assistant](ai-assistant.md)).

These files open as documents:

| File | Extension | Opens in |
|---|---|---|
| Project | `.csim` | the circuit editor with its sheets |
| Library | `.cslib` | a library tab with its parts, grouped by category |
| Part | `.cspart` | the symbol editor |
| Frame | `.csframe` | the frame editor |

The window always holds one project. Libraries, parts and frames open beside it.

## 1. Open a project, a library, a part and a frame

1. Choose **File → Open Example** and open **24 V DC self-holding circuit**. The project opens in the first tab.
2. Choose **File → Open...** and open your library file. It opens in a new tab beside the project, with its parts grouped by category.
3. In the library tab, double-click a part (or select it and press ++enter++). Its symbol editor opens in another tab.
4. Choose **File → New → Part → Electrical Part**. The **New Part** dialog asks what the part is (**Based on**, for example **Load**); click **OK**. A new part file opens in its own tab, with the symbol editor (see [Creating custom components](custom-parts.md)).
5. Choose **File → New → Frame**. A new frame file opens in its own tab, with the frame editor.

<figure markdown="span">
  ![A library tab with its parts by category, and one of its parts in the symbol editor beside it](../assets/media/light/symbol-editor-library.png){ width="600" }
</figure>

**File → New** groups its entries by area: **Project**; **Part** (**Electrical Part**, **Logic Part**); **Visualisation** (**Assembly**, **Scene File (.csscene)...**); **Library**; **Frame**. The pins you add to an electrical part are electrical, those of a logic part are logic signals.

<figure markdown="span">
  ![The File menu with File → New open: Project, Part, Visualisation with Assembly and Scene File (.csscene)..., Library and Frame](../assets/media/light/file-new-menu.png){ width="600" }
</figure>

You can also drag files from the Windows Explorer onto the window: libraries, parts and frames open in new tabs. **File → Open...** with another project replaces the open project; Circuit Simulator asks first if it has unsaved changes.

The **Project** panel lists every open document under **Documents**. Click one to bring its tab to the front.

## 2. Watch the ribbon follow the tab

Each tab belongs to an editor, also called a **domain**. The domain decides which ribbon tabs and panels you see.

1. Click the project tab. The ribbon shows **Home**, **Insert**, **Simulation** and **Tools**. At the top right of the ribbon, the **domain chip** says **Electrical** (on a Logic sheet: **Logic**).
2. Click the part tab. The ribbon shows **Symbol**, **Rules** and **Part**, and the chip says **Part / Symbol**.
3. Click the frame tab. The ribbon shows **Frame**, the chip says **Frame**, and the **Frame Elements** panel opens on the left.

<figure markdown="span">
  ![The ribbon of a frame tab: the coloured Frame tab and the Frame chip at the top right](../assets/media/light/workspace-domain-chip.png){ width="600" }
</figure>

Each domain has its own colour. The chip, the ribbon tabs of the domain and the text of the document tab use it, so you always see which editor you work in.

Each tab keeps its ribbon tab. Open **Insert** in the project tab, click the part tab, then the project tab again: the ribbon shows **Insert** again. A new tab starts on the first ribbon tab of its domain. Switching tabs does not rebuild the **Component Browser** either: each domain keeps its list, its filter and its scroll position.

Each domain also keeps its own panels. Hide a panel in the frame editor and the circuit editor keeps it. **View → Reset This Editor's Layout** puts the panels of the active editor back. The **Properties** panel and the **AI Chat** belong to every domain and show what belongs to the active tab.

<figure markdown="span">
  ![A frame tab: the Frame ribbon tab, the Frame Elements panel on the left, the frame in the middle and its settings on the right](../assets/media/light/frames-editor.png){ width="600" }
</figure>

## 3. Save each document on its own

1. Click the part tab and draw a line with **Line** on the **Symbol** tab. A `*` appears on the part tab only.
2. Click the project tab. Its **Undo** is still greyed out: undo and redo work only on the document of the active tab.
3. Click the part tab again and press ++ctrl+s++. Circuit Simulator asks for a file name, because the part is new. The `*` goes; the project is not saved with it.

**File → Save** always saves the document of the active tab, and **File → Save As** saves it under a new name. A part you opened from a library is saved with the library, and a part of the project with the project.

When you close a tab, Circuit Simulator asks about that document's unsaved changes. When you close the window, it asks about every document with unsaved changes.

## 4. Put tabs side by side

The tabs of the main window sit in **tab groups**. You can show two tabs side by side, or one above the other:

1. Right-click the part tab and choose **Split Right**. The part tab moves into a new group right of the project. **Split Down** puts it below instead. You can also use **View → Split Right** and **View → Split Down** for the current tab. These are off for the only tab of a group.
2. Right-click a sheet tab of the project and choose **Second View** (or **View → Second View**). A second view of the same sheet opens in a new group right of it; the first view stays. Each view has its own place, zoom and selection.
3. Drag a tab out of its tab bar. A highlighted area shows where it goes:
    - near the left, right, top or bottom edge of a group: a new group on that side;
    - on another group's tab bar, or in the middle of another group: the tab joins that group;
    - outside the Circuit Simulator windows: the tab goes into an own window at that place.

    Release the mouse button to drop it, or press ++esc++ to cancel. Within its own tab bar, dragging only changes the order of the tabs.

<figure markdown="span">
  ![A sheet tab dragged onto the lower half of the right group, which holds a second view of the sheet Main: the highlighted area shows the new group the tab will get](../assets/media/light/workspace-tab-groups.png){ width="800" }
</figure>

**Move to Other Group** in the tab's right-click menu moves it to the next group. A group whose last tab goes away closes, and the others take its space.

## 5. Move a tab into its own window and back

1. Right-click the part tab and choose **Move Tab to Own Window**. You can also use **View → Move Tab to Own Window**, or drag the tab out of the window. The part opens in a window of its own; move it to your second screen if you like.
2. Click into the own window. The ribbon, the domain chip and the **Properties** panel of the main window follow its tab. The own window has no ribbon and no menu bar of its own, and the shortcuts of the main window work in it.
3. Right-click the tab in the own window and choose **Back to Main Window**. The tab goes back to the place it came from. Closing the own window does the same.

<figure markdown="span">
  ![A part tab in its own window beside the main window](../assets/media/light/workspace-own-window.png){ width="600" }
</figure>

An own window stays above the main window, has no button of its own in the Windows taskbar and closes with the main window. The main window always keeps at least one tab.

## 6. Ask the AI in each tab

1. Click the project tab, open the **AI Chat** and ask something about the circuit, for example *How does K1 hold itself?*
2. Click the part tab. The chat is empty: this tab has a conversation of its own. Ask *What does this part do?*
3. Click the project tab again. Its earlier conversation is back.

<figure markdown="span">
  ![The AI Chat beside a part tab with the part's own conversation, the domain chip Part / Symbol](../assets/media/light/ai-per-tab.png){ width="600" }
</figure>

The assistant knows the editor of the tab. In a part tab it works on the part's symbol, pins and texts; in a frame tab on the frame; in the project tab on the circuit. All tabs use the provider of the **AI Settings**.

- While an answer is still coming, the chat waits before it switches and shows *Answering in* and the name of the tab.
- Switching the tab, or closing a document, stops the assistant's scripts.
- **Allow for This Conversation** counts only for the conversation of that tab.
- When you choose another provider, the conversations of the other tabs are cleared.

The assistant can also hand a task to another tab, for example a new part, a scene or an assembly. The other tab works on it in its own conversation; a scene, assembly or PLC tab then reports back to the first tab. See [Working with the AI assistant](ai-assistant.md).

## If something goes wrong

| Message or symptom | What it means | What to do |
|---|---|---|
| *Start Simulation runs only in a project document, not in a library, part or frame.* | The active tab is not the project. | Click a sheet tab of the project, then start the simulation. |
| The frame tab says *(read-only)* and nothing can be changed | It is a built-in frame. | Save it under a new name with **Save As**; the copy can be edited. |
| **Move Tab to Own Window** is greyed out | It is the last tab of the main window. | Open another document first, or move a different tab. |
| **Split Right** and **Split Down** are greyed out | The tab is the only tab of its group. | Use **Second View** for a second view of a sheet, or open another tab in the group first. |
| The project you opened replaced the old one | The window holds one project. | Save your work before you open another project. Libraries, parts and frames open beside the project instead. |

## Related pages

- [Navigation](navigation.md): zoom, pan and the sheet tabs in the circuit editor.
- [Creating custom components](custom-parts.md): drawing and changing parts in the symbol editor.
- [Custom page frames](page-frames.md): frames, zones and the title block.
- [Working with the AI assistant](ai-assistant.md): guided setup, providers, Read only or May edit, accepting changes.
