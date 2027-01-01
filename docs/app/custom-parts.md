---
title: "Creating custom parts"
description: "Create a new part in the symbol editor, give it pins and animation rules, then place and simulate it."
---

# Creating custom parts

In this tutorial you make a part of your own: a buzzer. You choose what it is, draw its symbol, check its pins, make it light up while it sounds, place it on a sheet and simulate it. It takes about ten minutes.

A part you make yourself simulates like a built-in part. You do not write a model: you choose what the part **is** (a load, a coil, a contact, a logic gate, ...), and the part simulates like that one. You only draw the symbol.

## Before you start

- A project with a sheet. **File → Open Example → Getting started → Latch (start here)** is fine, or **File → New → Project**.
- Nothing else. The part stays in the project; you can put it into a library later.

## 1. Create the part

1. Choose **Insert → Part → New Part Definition...** The **New Part** dialog opens.
2. **Name:** type `Buzzer`.
3. **Based on:** open the list and choose **Load**. The list is grouped into **Electrical**, **Logic**, **Sensors and drives** and **PLC**. Below it, a line says what the chosen entry is ("A consumer such as a lamp, horn or heater: it is on while it is powered."). Hover an entry to see its pins.
4. **Category:** keep **Custom (This project)**.
5. Click **OK**.

**OK** stays disabled until you have chosen something under **Based on**. That is on purpose: a part without a behaviour cannot simulate.

The symbol editor opens as a tab, **Symbol: Buzzer**. The part already has two pins, `X1` and `X2`, and a plain box as its symbol. The ribbon of this tab has **Symbol**, **Rules**, **Part** and **Tools** (with the AI assistant, while it is on).

!!! tip "Other ways to a new part"
    - **File → New → Part → Electrical Part** (or **→ Logic Part**) asks the same questions and makes a part file (`.cspart`) in a tab of its own. Its **Based on** list only shows what fits: electrical parts for an electrical part, logic parts for a logic part.
    - The **New Part** button next to the Component Browser's filter field, or **New Part...** in the context menu of the Component Browser or the Project panel.

## 2. Draw the symbol

1. On the **Symbol** ribbon tab, choose **Circle**. Drag from the centre between the two pins outwards: that is the body of the buzzer.
2. Choose **Line** and add a few short lines inside the circle, like sound waves.
3. Press ++esc++ to go back to **Select**.

While the symbol is still empty, a hint below the drawing area says the same: draw the symbol with the tools of the Symbol tab, then add its pins.

The colours in **Stroke** and **Fill** on the **Symbol** page are theme colours, such as **Line colour**, **Body fill** or **Lamp colour**. They make the symbol look right in the dark, the light and the print theme.

## 3. Check the pins

The pins came with **Load**: a load has exactly two. Select a pin to see its **Pin name** and **Terminal designation** on the **Symbol** page, and drag it to move it.

To add a pin, choose **Pin** and click a grid point. A change that does not fit what the part is, such as a third pin on a load, is refused, and the message says why.

## 4. Make it light up

1. With **Select**, click the circle.
2. On the **Rules** page of the Properties panel, click **Add Rule**. The circle now takes the lamp colour while the buzzer is on.
3. In the **Preview** box below, tick the signal `on`: the circle lights up. Clear it again.

## 5. Find the part and place it

Your part is in two places now:

- in the **Component Browser**, group **This project**;
- in the **Project** panel under **Parts**, with the tooltip "Your part, not placed yet."

1. Click the project tab.
2. In the Component Browser, open **This project** and click **Buzzer**.
3. Click on the sheet to place it. It gets the tag `P1` (or the next free `P` number).

## 6. Simulate it

1. Wire the buzzer to the 24 V supply through a pushbutton, or wire it in parallel to the lamp of the example.
2. Start the simulation (++space++).
3. Press the pushbutton. The buzzer turns on and its circle lights up.

## Changing the part later

- **Your own part:** double-click it in the Project panel, or right-click it in the Component Browser or the Project panel and choose **Edit Symbol**. On the sheet, right-click a placed buzzer and choose **Edit Part**. In the Component Browser and the Project panel you can also **Rename...** and **Delete** it; **Delete** works only while the part is not placed.
- **What the part is:** on the **Info** page, **Based on** shows it. You can change it while the part is not placed anywhere. A part without a behaviour (from an older version, for example) says "This part has no behaviour, so it does not simulate." there, and the simulation names it in the Messages panel.
- **A part of your own library:** right-click it in the Component Browser or the Project panel and choose **Edit in Library**. The part opens in the tab of its library. Save the library there, then choose **Update from Library** in the project. The symbol editor of such a part in the project has an **Edit in Library** button as well.
- **A part of the standard library:** it is read-only. Right-click it in the Component Browser and choose **Edit Copy**: the copy goes into your project.
- **Share it with other projects:** right-click it and choose **Save to Library...**

## Closing a new part

When you close the tab of a new part that is not placed yet, Circuit Simulator asks **Keep the new part Buzzer?**. **Keep** leaves it in the project (Component Browser, **This project**); **Remove** takes it out again. Nothing is written to disk yet: the part is saved with the project.

## Next steps

- [Libraries](libraries.md): keep your parts in a library and use them in every project.
- [Working with several documents](several-documents.md): part files, library tabs and the ribbon per tab.
