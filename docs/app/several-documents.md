---
title: "Working with several documents"
description: "Open a project, a library, a part and a frame in one window, save each on its own, use own windows and one AI conversation per tab."
---

# Working with several documents

In this tutorial you open a project, a library, a part and a frame side by side in one window. You see how the ribbon changes with the tab, save one document without touching the others, move a tab into a window of its own and back, and give each tab its own AI conversation. It takes about ten minutes.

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
4. Choose **File → New → Part**. A new part file opens in its own tab, with the symbol editor.
5. Choose **File → New → Frame**. A new frame file opens in its own tab, with the frame editor.

<figure markdown="span">
  ![A library tab with its parts by category, and one of its parts in the symbol editor beside it](../assets/media/light/symbol-editor-library.png){ width="600" }
</figure>

You can also drag files from the Windows Explorer onto the window: libraries, parts and frames open in new tabs. **File → Open...** with another project replaces the open project; Circuit Simulator asks first if it has unsaved changes.

The **Project** panel lists every open document under **Documents**. Click one to bring its tab to the front.

## 2. Watch the ribbon follow the tab

Each tab belongs to an editor, also called a **domain**. The domain decides which ribbon tabs and panels you see.

1. Click the project tab. The ribbon shows **Home**, **Insert**, **Simulation** and **Tools**. At the top right of the ribbon, the **domain chip** says **Electrical / Logic**.
2. Click the part tab. The ribbon shows **Symbol**, **Rules** and **Part**, and the chip says **Part / Symbol**.
3. Click the frame tab. The ribbon shows **Frame**, the chip says **Frame**, and the **Frame Elements** panel opens on the left.

<figure markdown="span">
  ![The ribbon of a frame tab: the coloured Frame tab and the Frame chip at the top right](../assets/media/light/workspace-domain-chip.png){ width="600" }
</figure>

Each domain has its own colour. The chip, the ribbon tabs of the domain and the text of the document tab use it, so you always see which editor you work in.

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

## 4. Move a tab into its own window and back

1. Right-click the part tab and choose **Open in Own Window**. You can also use **View → Open Tab in Own Window**. The part opens in a window of its own; move it to your second screen if you like.
2. Click into the own window. The ribbon, the domain chip and the **Properties** panel of the main window follow its tab. The own window has no ribbon and no menu bar of its own, and the shortcuts of the main window work in it.
3. Right-click the tab in the own window and choose **Back to Main Window**. The tab goes back to the place it came from. Closing the own window does the same.

<figure markdown="span">
  ![A part tab in its own window beside the main window](../assets/media/light/workspace-own-window.png){ width="600" }
</figure>

An own window stays above the main window, has no button of its own in the Windows taskbar and closes with the main window. The main window always keeps at least one tab.

## 5. Ask the AI in each tab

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

## If something goes wrong

| Message or symptom | What it means | What to do |
|---|---|---|
| *Start Simulation runs only in a project document, not in a library, part or frame.* | The active tab is not the project. | Click a sheet tab of the project, then start the simulation. |
| The frame tab says *(read-only)* and nothing can be changed | It is a built-in frame. | Save it under a new name with **Save As**; the copy can be edited. |
| **Open in Own Window** is greyed out | It is the last tab of the main window. | Open another document first, or move a different tab. |
| The project you opened replaced the old one | The window holds one project. | Save your work before you open another project. Libraries, parts and frames open beside the project instead. |

## Related pages

- [Navigation](navigation.md): zoom, pan and the sheet tabs in the circuit editor.
- [Creating custom components](custom-parts.md): drawing and changing parts in the symbol editor.
- [Custom page frames](page-frames.md): frames, zones and the title block.
- [Working with the AI assistant](ai-assistant.md): providers, read-only and edit mode, accepting changes.
