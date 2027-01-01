---
title: "Custom page frames"
description: "Design your own page frame and title block, fill its fields from the project and use it on every sheet."
---

# Custom page frames

Every sheet sits in a **frame**: the border with the zones (columns 1, 2, 3 ... and rows A, B, C ...), the **title block** and, if you like, a header strip. Circuit Simulator ships ready-made frames for every paper format. In this tutorial you draw a frame of your own, with your company name in the title block, and put it on all sheets of a project. It takes about fifteen minutes.

## Before you start

- A project with a few sheets. **File → Open Example → Electrical → Star-delta** is fine; its sheets are A3 landscape.
- Look at the sheet format of your sheets: click an empty spot of a sheet. The **Properties** panel shows its **Sheet format**, for example **A3 landscape**. A frame fits only the sheets of its own format.

## 1. Start a new frame

1. Choose **File → New → Frame...**. The **New Frame** dialog opens.
2. **Name:** type `My company A3`. This is the name the sheets' **Frame** box lists it under.
3. **Sheet format:** choose the format of your sheets, for example **A3 landscape**. The dialog suggests the format of the sheet you are looking at.
4. Click **OK**.

The frame opens in a tab of its own, **My company A3 (A3 landscape)**. The ribbon shows the **Frame** tab, the left side the **Frame Elements** panel. The **Frame** box at the top of the Properties shows the name and the format; type a new name there to rename the frame.

## 2. Add the zones

A sheet needs columns and rows, so that a place on it can be named ("page 3, column 4"). Page references and contact mirrors use them.

1. In the **Paper** group, click **Add column band**. Set its **Count**, for example `10`, and its **Start index** `1`.
2. Click **Add row band** and set its **Count** to `6`: the rows are A to F.

Below the canvas, the **checklist** shows what the frame still lacks. While it shows an error (for example "Header columns are missing"), the frame cannot be saved or put on sheets. Point at a button that is off: its tooltip tells you why.

## 3. Draw the title block

1. Choose **Rectangle** and drag a box in the bottom right corner: that is the title block.
2. Choose **Line** to divide it into fields.
3. Choose **Text label** and click into a field. In the **Selection** box on the right, type the text, for example your company name.
4. For a field that changes from sheet to sheet, type a **variable** in curly braces instead: `{TITLE}` shows the project title, `{SHEET_NAME}` the name of the sheet, `{PAGE}` the page, `{DATE}` the date the project was saved, `{DRAWING_NUMBER}` the drawing number.

The built-in variables take their values from **File → Project Properties** and from the sheet. For a field of your own, such as an order number, click **Add property** in the **Fields** group and give it a **Variable** (capital letters and `_`, for example `ORDER`) and a **Name**. Each sheet with this frame then has the field in its Properties, and the label `{ORDER}` on the frame shows its value.

!!! tip "Contact mirror line"
    Choose **Contact mirror line** and draw it across the drawing area above the title block. The contact mirrors of the coils hang from this line, so they never run into the title block.

## 4. Put the frame on the sheets

1. On the **Frame** tab, group **File**, click **Use on Sheets...**. The frame is saved into **My frames** first, so every project can use it.
2. The **Use Frame on Sheets** dialog opens. Keep **All A3 landscape sheets** to make it the project's frame, or choose **Only the sheets ticked below** and tick the sheets.
3. Click **OK**.

The sheets show your frame now. All of them change in one undo step: **Undo** on a sheet brings the old frames back. Sheets of another format keep their frames; the dialog tells you how many there are.

When all sheets of a format have your frame, it is the **project's frame** for that format: a sheet you add later (**New Sheet**) gets it too.

## 5. Check the print

Choose **File → Print Preview...** to see the pages as they will be printed, with your frame and the title block filled in. Close the preview: nothing goes to the printer unless you click the printer button in it.

## Change the frame later

- Open it again with **Tools → Settings**, page **Frames**: select it and click **Edit...**. When you **Save** it, Circuit Simulator asks whether the sheets of the open project should get the changed frame.
- One sheet can take another frame: click an empty spot of the sheet and choose one in its **Frame** box in the Properties. The box lists the built-in frames, your frames and the frames of your open libraries.
- To share a frame, **Save As** writes it as a frame file (`.csframe`), and **Save to Library...** on the **Library** tab puts it into a library.
- A built-in frame opens read-only. **Copy to My Frames** makes your own copy that you can change.

The project keeps its own copy of every frame its sheets use. When you send the project to someone, the sheets look the same on their computer.

## See also

- [Documenting a project](documenting-a-project.md): sheets, title block fields, device tags, BOM and wire list, printing and export.
