---
title: "Sharing a library with a class"
description: "A teacher makes a library and a project; the students open the project, answer the Library Sync dialog and get the teacher's updates, also on read-only school PCs."
---

# Sharing a library with a class

In this tutorial a teacher makes a library with the parts and frames of a course and hands out a project that uses them. The students open the project, and Circuit Simulator brings the teacher's items onto their PCs with the **Library Sync** dialog. Later the teacher changes a part, and the students get the new version. You also see what happens when a student changed a teacher's part, and how it works on school PCs where the library folder is read-only. It takes about fifteen minutes.

<figure markdown="span">
  ![The Library Sync dialog with one row of each kind: newer in the project, newer in your library, changed on both sides, not in your libraries and the same](../assets/media/light/library-sync.png){ width="600" }
</figure>

## Before you start

- **Teacher:** Circuit Simulator and a few parts or a frame of your own (see [Creating custom parts](custom-parts.md) and [Custom page frames](page-frames.md)).
- **Students:** Circuit Simulator. They do not need the library file: each project carries a copy of every library item it uses.

Every library item (a part, a block, a frame or an assembly) has a fixed **id**, a **revision** that counts its saved changes, and a **history** of its earlier states. With them, Circuit Simulator knows which copy of an item is newer, also when you rename it. It never compares items by name.

## 1. Teacher: make the library

1. Choose **Tools → Libraries → New Library...** and save the file, for example `School.cslib`. Circuit Simulator adds its folder to your library folders.
2. Open a part of yours, so it shows in a **Part** tab. On the **Part** ribbon tab, in the **Library** group, click **Save to Library...**.
3. Choose your new library, write a **Change note** (for example *First version*) and click **Save**. The part goes into the library with every part and frame it uses, and the status bar names the library and its file.

    No library yet? **New Library...** in the same dialog makes one and selects it. When none of your libraries can be written, the list offers **My library (new)**: **Save** then creates `My library.cslib` in your library folder.
4. For a frame: open it in its **Frame** tab, then use **Save to Library...** on the frame editor's **Library** ribbon tab.

The library panel shows your library with its items. In a **Part** tab this panel is the **Part Library**, in a **Frame** tab the **Frame Library**. Read-only libraries are greyed out in **Save to Library...**, and the row says why; the shipped libraries are always read-only.

## 2. Teacher: make the project and hand it out

1. Make the project of the lesson and place the parts of your library on its sheets. Use your frame on the pages.
2. Save the project and hand the `.csim` file out, for example on the school network or in your learning platform.

The project keeps a copy of each library item it uses. So it opens and looks the same on every PC, also on a PC that has none of your libraries.

## 3. Student: open the project

1. Choose **File → Open...** and open the teacher's project.
2. Circuit Simulator compares each library item of the project with the libraries on this PC. If something differs, the **Library Sync** dialog opens.

The dialog lists the items by library, with **Item**, **Kind**, the revision in the **Project** and on **This PC**, the **Status**, the **Action** and the **Change notes** of the newer side. **What does this mean?** opens the help page about libraries.

| Status | What it means | Default action | Other choice |
|---|---|---|---|
| **Not in your libraries** | The student does not have the item yet. | **Add to my libraries** | **Decline** |
| **Newer in the project** | The teacher's project has a newer version. | **Update my library** | **Decline** |
| **Newer in your library** | The student already has a newer version. | **Update the project** | **Decline** |
| **Changed on both sides** | Both sides changed the item. | **Decline** | **Replace mine (a backup is kept)**, **Keep both** |
| **Same** | Both copies are the same. | **Linked** | — |

3. Check the actions and click **Apply**. The project changes are one undo step. Imported items go to `Imported.cslib` in the student's first library folder that can be written.

**Decide Later** changes nothing: the project uses its own copies, and the dialog asks again the next time the project opens. **Decline** loses nothing either: the project keeps its copy, the library stays as it is, and Circuit Simulator does not ask again until the library offers a different version.

You can open the dialog yourself at any time with **Tools → Libraries → Check for Library Updates**.

## 4. Teacher: change a part, students update

1. The teacher changes a part and saves it again with **Save to Library...** and a **Change note**, for example *Coil voltage 24 V DC*. The part gets the next revision.
2. The teacher saves the next lesson's project with the new part.
3. A student opens that project. The part shows as **Newer in the project**, the change note in **Change notes**, and the action is **Update my library**. **Apply** writes the new version into the student's library.

To take the teacher's updates without a question from now on, a student selects a row of the teacher's library and clicks **Always Update from This Library** once. Circuit Simulator remembers this per library. Updates only go to the newer version; there is never a downgrade.

**Apply to All from This Library** uses the chosen action for every item of the same library.

## 5. When a student changed a teacher's part

There is no lock: a student may change a part of the teacher's library. When the teacher changes the same part too, neither copy is an earlier state of the other. The part is **Changed on both sides**, and the dialog offers:

- **Decline** (the default): the project keeps the teacher's copy, the student's library keeps the student's.
- **Replace mine (a backup is kept)**: the teacher's copy replaces the student's in the library. The student's version goes to a backup first, in the folder `.backup` next to the library file.
- **Keep both**: the teacher's copy gets a new id and stays in the project, beside the student's version in the library.

## 6. Read-only school PCs

On a managed PC the library folder may be read-only. Circuit Simulator never writes a read-only library or folder. It does not even test it by writing.

- Imports and updates go to `Imported.cslib` in the first library folder that the student can write.
- If there is no such folder, Circuit Simulator makes the folder `Libraries` in the student's user data folder and adds it to the library folders.
- In the dialog, **Update my library** then reads **Copy into my library "Imported"**, and **Replace mine (a backup is kept)** is not offered.

So the students can work with the teacher's projects even when the IT department installed the course library read-only. Set the library folders with **Tools → Libraries → Manage Folders...**.

## 7. See the state in the library panel

The **Part Library** and the **Frame Library** panels show each item with its **Name**, **Revision** and **Status**:

| Status | Meaning |
|---|---|
| **Linked** | The project's copy is the same as the library's copy. |
| **Declined** | You chose to keep the project's copy. |
| **Changed on both sides** | Both the project and the library changed this item. |

<figure markdown="span">
  ![The Part Library with the school library open: items with their revision and the status Linked, Declined and Changed on both sides](../assets/media/light/library-browser-parts.png){ width="400" }
</figure>

<figure markdown="span">
  ![The Frame Library: the school frame linked, then My frames and the Built-in frames](../assets/media/light/library-browser-frames.png){ width="400" }
</figure>

Right-click an item and choose **Show Revisions...** to open the **Revisions** dialog. It lists the revisions, newest first, with **Revision**, **Fingerprint** (a short code of the content: equal fingerprints mean equal revisions), **Change note** and **State**: which revision **This document**, the **Library** and each **Backup** holds. **Compare** shows in which fields a revision differs. **Restore as New Revision** writes a backup back into the library as the next revision.

<figure markdown="span">
  ![The revisions of the Contactor: revision 3 in this document, revision 2 in the library, compared](../assets/media/light/library-history.png){ width="600" }
</figure>

## If something goes wrong

| Message or symptom | What it means | What to do |
|---|---|---|
| The dialog opens every time the project opens | The student chose **Decide Later**. | Choose an action and click **Apply**, or **Decline** the item. |
| A student's library is not updated | The library is read-only, or the student declined that version. | Look for the item in `Imported.cslib`. A declined item is asked again when the library offers another version. |
| The library is greyed out in **Save to Library...** | The library is read-only (a shipped library, or a read-only file or folder); the row says which. | Click **New Library...** in the dialog, or choose **My library (new)**. |
| A student's own changes are gone after **Replace mine (a backup is kept)** | The teacher's version replaced them. | Open **Show Revisions...** and use **Restore as New Revision** on the backup. |

## Related pages

- [Libraries](libraries.md): the Component Browser, your own libraries and the item history.
- [Creating custom parts](custom-parts.md): drawing parts in the symbol editor.
- [Custom page frames](page-frames.md): frames, zones and the title block.
- [Working with several documents](several-documents.md): projects, libraries, parts and frames in one window.
