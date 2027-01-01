---
title: "Libraries"
description: "Find parts in the component browser, create your own libraries, move parts between them and keep them up to date."
---

# Libraries

A **library** is a file of parts, blocks, frames and assemblies that you use again in many projects. Draw a special relay once, save it to your library, and every new project can place it.

A project keeps its own copy of every library item it uses. So it opens and looks the same on another PC, even if that PC has other libraries.

## The libraries you have

- **Shipped libraries:** *Electrical basics*, *Logic basics* and *PLC basics*, and the *Built-in frames*. They come with the app and are read-only.
- **Your own libraries:** `.cslib` files in your library folders. *My library* is the usual first one.
- **My frames:** your own drawing frames. See [Custom page frames](page-frames.md).

## Find a part

The library panel shows the libraries of the editor you work in:

- On an Electrical sheet, it is the **Component Browser**.
- In a Part tab, the **Part Library**, with the parts and blocks of your libraries.
- In a Frame tab, the **Frame Library**.
- In a Scene or Assembly tab, the **Assembly Library**.

Press ++slash++ to jump into the filter field at the top (**Find a part**, **Find a frame**, **Find an assembly**). Type a few letters, then drag the part onto the sheet.

![The Part Library](../assets/media/light/library-browser-parts.png)

Each item shows its **Name**, its **Revision** and its **Status**:

| Status | Meaning |
|---|---|
| **Linked** | The project's copy is the same as the library's copy. |
| **Declined** | You chose to keep the project's copy. |
| **Changed on both sides** | The project and the library both changed this item. |

Right-click an item for **Open**, **Show Revisions...**, **Rename...**, **Remove** and **Export Item...**. Rename and Remove only work in a library you can write. **Remove** asks first, and keeps a backup of the item.

## Make your first library

You do not need to prepare anything. Save a part, and the library is made for you:

1. Open the part, frame or assembly you want to keep.
2. In its tab, click **Save to Library...**.
3. If you have no library yet, the list offers **My library (new)**.
4. Write a short change note, for example *first version*, and click **Save**.

The item is now in your library, and every project can use it. The status bar tells you which library got it.

You can also make a library on purpose: **File → New → Library...** or **Tools → Libraries → New Library...**. Choose a name and a place. The app adds the library to your libraries.

## Use a library from someone else

A colleague or a teacher gave you a `.cslib` file? Choose **Tools → Libraries → Add Existing Library...**. The app asks how:

- **Use It Where It Is:** the folder of the file joins your library folders. Changes saved there, for example on a shared drive, reach you.
- **Copy to My Library Folder:** you get your own copy. Later changes to the original do not reach it.

## Keep a project and your libraries in step

When you open a project, the app compares its library items with the libraries on this PC. If something differs, the **Library Sync** window opens.

![The Library Sync window](../assets/media/light/library-sync.png)

You need not do anything: the project brings its own copies and works as it is. **Decide Later** changes nothing.

If you want to decide now, each row offers an action:

| Status | Default action |
|---|---|
| **Same** | nothing to do |
| **Not in your libraries** | **Add to my libraries** |
| **Newer in the project** | **Update my library** |
| **Newer in your library** | **Update the project** |
| **Changed on both sides** | **Decline**, or **Replace mine (a backup is kept)**, or **Keep both** |

**Decline** loses nothing: the project keeps its copy, and your library stays as it is. Click **Apply** to carry out the actions. **What does this mean?** explains the window.

To open this window yourself, choose **Tools → Libraries → Check for Library Updates**.

How a teacher and a class use this step by step: [Sharing a library with a class](library-sharing.md).

## Save to Library, update and make local

In a Part, Frame or Assembly tab, the ribbon has these library buttons:

- **Save to Library...** saves the item with a change note. A changed item gets the next revision.
- **Update from Library** takes the library's newer version.
- **Make Local** cuts the link to the library. The item then belongs to the project alone.
- **Revisions** opens the history of the item.

While an AI change waits for your decision, **Save to Library...** is refused. Accept or reject the AI change first.

## The history of an item

**Revisions** shows every saved revision of an item, newest first, with its change note. The **State** column shows which revision is in this document, in the library and in each backup.

![The Revisions window](../assets/media/light/library-history.png)

- **Compare** shows which fields differ.
- **Restore as New Revision** brings an older revision back as the newest one. Nothing is lost: the replaced state goes to a backup first.

## Tools → Libraries

| Entry | What it does |
|---|---|
| **New Library...** | Makes an empty library where you choose and adds it to your libraries. |
| **Add Existing Library...** | Adds a library file you already have. |
| **Open Library...** | Opens a library in a tab, to look at it or to rename and remove items. |
| **Check for Library Updates** | Opens the **Library Sync** window for the open project. |
| **Export Block to Library...** | Writes a block into a library. See [Blocks](blocks.md). |
| **Manage Folders...** | Opens the settings at the library folders. See [Settings and appearance](settings.md). |

## Related pages

- [Sharing a library with a class](library-sharing.md)
- [Creating custom parts](custom-parts.md)
- [Custom page frames](page-frames.md)
- [Blocks](blocks.md)
