---
title: "Blueprints: reuse pieces of a schematic"
description: "Save a piece of a schematic as a blueprint and insert it again in any project."
---

# Blueprints: reuse pieces of a schematic

In this tutorial you start a page from the built-in 3-phase supply, draw a small control circuit, save it as your own blueprint and insert it again. It takes about ten minutes.

A **blueprint** (German *Vorlage*) is a saved piece of a schematic (**Part of a sheet**) or a whole page with its sheet format and title block fields (**Whole page**).

![The Blueprints group in the component browser](../assets/media/light/blueprints-browser.png)

## 1. Start a page from the supply blueprint

1. Create a new project (**File → New → Project**).
2. In the component browser, open the group **Blueprints**. The category **Supply** holds the two built-in blueprints: **Supply 3/N/PE** and **Control 24 V DC**.
3. Right-click **Supply 3/N/PE** and choose **Insert as New Page**.

A new A3 landscape page opens. L1, L2 and L3 run along the top, N and PE along the bottom. They are signal sources with net labels.

## 2. Add the control supply

1. Go back to the first sheet.
2. Click **Control 24 V DC** in the Blueprints group. The blueprint hangs at the mouse.
3. Press **R** to turn it if you like, then click on the sheet. **Esc** cancels.

You now have L+ at the top and M at the bottom of the control part. Because the net labels keep their names, every `L+` in the project is the same net.

## 3. Draw something and save it

1. Between L+ and M, draw a start/stop circuit: an NC pushbutton S1, an NO pushbutton S2, a contactor coil K1 and its holding contact.
2. Select the circuit (not the rails).
3. Right-click the selection and choose **Save as Blueprint...**.
4. Fill in the dialog:
   - **Name**: `Self-holding K1`
   - **Description**: `Start/stop with holding contact`
   - **Category**: `Control`
   - **Icon**: keep the drawn icon, or **Choose** your own PNG or SVG.
5. Click **OK**.

![The Save as Blueprint dialog](../assets/media/light/blueprint-save.png)

The new tile appears in the Blueprints group under **Control**.

To save a whole sheet, right-click its sheet tab or its row in the **Pages** panel and choose **Save Sheet as Blueprint...**.

## 4. Insert it again

Click your tile and place it next to the first circuit. Look at the tags: the copy has **S3**, **S4** and **K2**, because S1, S2 and K1 are taken. Device tags are always renumbered on insert; net labels and potentials keep their names.

Each insert is one undo step. **Ctrl+Z** takes it back.

## 5. Change or delete your blueprint

Right-click the tile:

- **Properties...** changes name, description, category and icon.
- **Delete...** removes it after a question. This cannot be undone.
- **Show in Folder** opens the folder with the file.

The built-in blueprints are read-only; they cannot be changed or deleted.

## Where the files are

Each of your blueprints is one `*.csim` file in the folder `Blueprints` of your data folder (next to Circuit Simulator in the portable version). Copy a file to another computer's `Blueprints` folder to share it. Blueprints are not stored in projects.

## With the AI assistant

When it may edit, the AI assistant can list the blueprints and use them. Ask for example: *"Start a new page with the 3-phase supply and draw a direct-on-line motor starter on it."*

See also: [Reference → AI tools](../reference/ai-tools.md).
