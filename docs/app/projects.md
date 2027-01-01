---
title: "Projects, sheets and pages"
description: "Create, open and save projects, add sheets and pages, set project properties and get work back after a crash."
---

# Projects, sheets and pages

A **project** holds your whole job: every sheet, every block, the devices and the parts you used. It is saved as one `.csim` file.

## Start a project

While no project is open, the start page shows the quickest ways in:

- **New Electrical Project** starts with an empty Electrical sheet.
- **New Logic Project** starts with an empty Logic sheet.
- **New PLC Project** starts with a 24 V supply wired to a PLC CPU, an input module and an output module, and a PLC program sheet. It needs the PLC license.
- **Open...** opens a file, and **Recent** lists the files you used last.
- **Examples** opens a finished example, sorted by topic. A good first one is *Latch (start here)*.

![The start page](../assets/media/light/start-page.png)

The same is in the menu: **File → New → Project** (++ctrl+n++), **File → New → PLC Project**, **File → Open** (++ctrl+o++), **File → Open Recent** and **File → Open Example**.

An example opens as an untitled copy. You can change it freely; the original example stays as it is. **Save As** gives your copy a name.

## Open a file from an older version

A project saved by an older version of Circuit Simulator has an older file format. When you open it, the app asks what to do:

![The question about an older file format](../assets/media/light/older-format-dialog.png)

- **Migrate and Save** converts the file to the current format at once. The old file is kept as a backup (`.bak`).
- **Only Load** opens the project without changing the file. When you later save over it, the app asks again.

## Save and close

- **File → Save** (++ctrl+s++) saves the project. A new project asks for a file name the first time.
- **File → Save As** (++ctrl+shift+s++) saves it under a new name. From then on you work in the new file.
- **File → Close** (++ctrl+shift+w++) closes the project. If something is not saved, the app asks first.

**File → Add Scene File to Project...** copies the scene of a `.csscene` file into the project, so the project stays one file.

## Sheets

A project can have many sheets, for example one for the power circuit and one for the control circuit. Every sheet belongs to one **domain**: Electrical, Logic or PLC program.

To add a sheet:

1. Choose **File → New in This Project → Sheet**.
2. Pick **Electrical**, **Logic** or **PLC Program**.
3. The new sheet opens in its own tab, with the ribbon of its domain.

You can also right-click **Sheets** in the **Project** panel and choose **New Sheet**.

To rename a sheet, select it in the **Project** panel and press ++f2++. To change the domain of an empty or fitting sheet, right-click it and choose **Change Domain**. An entry is off when the content of the sheet does not fit the other domain.

## The Project panel

The **Project** panel shows what is in the project:

| Section | What it shows |
|---|---|
| **Sheets** | The sheets of the current block. The current sheet is bold. |
| **Blocks** | Every block, with the number of places it is used. |
| **Parts** | Every part type you placed, with its number of uses. |
| **Devices** | Every device by its tag. Below each device, the parts that belong to it and where they are. |
| **Bus types** | The bus types of the project. |
| **Scenes** | The scenes of the project. |
| **Assemblies** | The assemblies of the project. Only shown when there is one. |
| **Documents** | The files open beside the project, such as a library. Only shown when more than one is open. |

Double-click an entry to open it. A double-click on a device shows the sheet of its first part and points at the part.

Right-click for more: **Open**, **New Sheet**, **New Block**, **New Scene**, **Rename**, **Delete**, **Where Used**, **Lock** or **Unlock**, and **Make Local Copy**.

## Pages

When you print or export, every sheet becomes a **page** on paper. The bill of materials and the wire list follow as extra pages. The **Pages** panel lists all of them in order; a click opens a page in its own tab.

Paper size, the title block and the reports are on their own page: [Documenting a project](documenting-a-project.md).

## Project properties and project settings

- **File → Project Properties** holds the texts of the title block, such as the title, the drawing number and the author: [Fill in the title block](documenting-a-project.md#2-fill-in-the-title-block).
- **File → Project Settings** holds the rules of this project: the symbol standard, the grid, the simulation step, how device tags are shown, the sheet format of new sheets, the zone size and how strict each circuit check is.

Both are saved in the project, so they travel with the file.

## Autosave

While you work, the app saves a copy of every changed project in the background, every 2 minutes by default. It does not touch your own file.

To change the interval, open **Tools → Settings → General → Editing** and set *Autosave interval in minutes*. 0 switches autosave off.

## Get work back after a crash

If the app closed unexpectedly, the next start opens the **Recover Projects** window. It lists every project with changes that were not saved.

<figure markdown="span">
  ![The Recover Projects window with two projects with unsaved changes, one saved as a file and one not saved yet, the columns Project, State, File and Saved, and the buttons Restore, Discard and Later](../assets/media/light/recover-projects.png){ width="640" }
</figure>

The **State** column says which copy you get:

- **Unsaved changes**: your work up to the last autosave.
- **With the AI's unaccepted changes**: including an AI change you had not yet accepted.
- **Before the AI change**: your work before that AI change.

For each project choose:

- **Restore** opens the autosave. Then save, so the work lands in your file.
- **Discard** throws the autosave away.
- **Later** keeps it. The window asks again at the next start.

After the crash you can also send a report: [Reporting a problem](bug-reports.md).

## Related pages

- [Navigation](navigation.md)
- [Working with several documents](several-documents.md)
- [Documenting a project](documenting-a-project.md)
- [Blocks](blocks.md)
