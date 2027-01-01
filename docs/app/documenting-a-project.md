---
title: "Documenting a project"
description: "Turn a schematic into project documentation with sheets, title blocks, device tags, a BOM and a wire list."
---

# Documenting a project

Circuit Simulator draws your circuit as a real schematic document: sheets on paper with a frame and a title block, device tags after IEC 81346, labels and page references between the sheets, contact mirrors under the coils, a bill of materials (BOM) and a wire list. This page walks you from a working circuit to a printed document.

To see where you are going, open **File → Open Example → Electrical → Star-delta (documentation)**: three A3 sheets (**Power**, **Control**, **Lamps**) with a filled title block, contact mirrors and article data for every device.

## 1. Choose the paper

Every sheet has a **sheet format**: a paper size such as **A4 landscape** or **A3 landscape**, or **None** for an endless sheet without a frame.

- Click an empty spot of the sheet. The **Properties** panel shows the sheet: change its **Sheet format** there, or with the **Sheet format** box next to **New Sheet** on the **Insert** tab.
- **File → Project Settings**, tab **General**, **Sheet format of new sheets**, sets the format that new sheets get.

The frame splits the drawing area into zones: numbered columns and lettered rows. Parts, wires and labels stay inside the frame. **View → Fit Page** (++shift+f++) shows the whole paper.

The **Frame** box in the sheet's Properties chooses the frame: a built-in one, one of your own frames or one from a library. To draw a frame of your own with your company's title block, see [Custom page frames](page-frames.md).

## 2. Fill in the title block

The title block fills itself from the project. Choose **File → Project Properties** and type the **Title**, **Drawing number**, **Revision**, **Company**, **Customer**, **Plant** and **Author**. The date is the date the project was last saved, the page number is counted for you.

In the same dialog, **Title block** chooses the layout: **Compact** (a strip across the bottom of the frame, the default), **ISO 7200** (a block in the bottom right corner) or **None**. **Header strip** adds a strip across the top with a **Logo**.

Each sheet has its own fields too: click an empty spot of the sheet and give it a **Name** (shown on the sheet tab and in the title block), a **Function (=)** and a **Mounting location (+)**, for example `SD1` and `CAB1`. The devices on the sheet take them unless they have their own.

## 3. Split the circuit over sheets

A document usually has a power sheet and a control sheet. Add a sheet with **Insert → New Sheet**. Where a wire continues on another sheet, use labels from the group **Insert → Labels**:

| Label | Use it for |
|---|---|
| **Net Label** | the same net in several places, on any sheet of the block |
| **Page Reference** | a wire that leaves one sheet and goes on on another; next to the flag, Circuit Simulator writes where the partner is, for example `/2.1` |
| **Potential** | a net that runs through the whole project, such as L1, N or PE |

Click the label tool, click a wire or a pin, type the name and press ++enter++. Labels with the same name are connected.

A location is written as **sheet.column**: `2.4` is sheet 2, column 4. Double-click such a location to jump there; **Back** (++alt+left++) returns.

## 4. Contact mirrors and cross-references

Below every coil that switches contacts, Circuit Simulator draws a **contact mirror**: a small table of all contacts of that device with their location and terminals, for example `1.5 13-14`. Next to every contact, it writes where its coil is, for example `/1.3`. You do not have to do anything: they follow when you move parts or add sheets.

- Drag a mirror or a `/1.3` text to move it; **Reset Label Position** in the part's context menu puts it back.
- Click a mirror and press ++del++ to hide it; **Show contact mirror** in the coil's Properties brings it back.

## 5. Device tags

Every device has a **tag**, for example `Q1`. A coil and its contacts share one tag, wherever they are drawn. New parts get tag letters after IEC 81346-2: a contactor **Q**, a timer relay **K**, a lamp **P**, a motor **M**.

- To give the devices tidy numbers, choose **Tools → Devices → Renumber**. Choose the scope (the current sheet or the whole block) and check the preview, for example `Q4 → Q1`. **Renumber** applies all changes in one undo step.
- **Home → Find** (++ctrl+f++) also replaces tags, labels and texts.

Select a part to see its **Device** section in the Properties: **Manufacturer**, **Order number** and **Description** go into the BOM. **Contacts offered** and **Contacts used** show whether the article has enough contacts for what you drew.

## 6. Bill of materials and wire list

Circuit Simulator builds the reports from the schematic, so they always match the drawing:

- the **BOM**: one row per article, with quantity, tags, manufacturer, order number and description;
- the **wire list**: one row per connection, from `-Q1:A1` to `-S1:14`, with the net name and the location;
- in a project with a PLC, the **I/O list**.

When you print or export the document, the reports follow the sheets as extra pages. **File → Export Reports...** writes them as an Excel workbook or as CSV files.

## 7. Print and export

All of this is in the **File** menu, and in the group **Output** of a sheet's **Tools** tab:

- **Print Preview...** shows the pages as they will be printed: the sheets, then the BOM and the wire list, each with its frame and "Page n of N". Page through and zoom in the preview; nothing goes to the printer until you click its printer button.
- **Print...** (++ctrl+p++) prints all pages, a page range or the current page. Each page is printed 1:1 on its paper; a page that does not fit the printer's paper is scaled down.
- **Export...** writes a **PDF document** with all pages, or one **SVG drawing** or **PNG image** per page. **Export As** skips the dialog.

When the export is done, the status bar has **Open** and **Show in Folder**.

## See also

- [Custom page frames](page-frames.md): your own frame and title block on every sheet.
- [Libraries](libraries.md): sharing parts and frames between projects.
