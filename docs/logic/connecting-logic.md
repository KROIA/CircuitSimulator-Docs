---
title: "Connecting logic to the control circuit"
description: "Connect logic to the electrical circuit with interface pairs: one device, an electrical side and a logic side."
---

# Connecting logic to the control circuit

Each sheet has one domain: **Electrical** or **Logic**. Logic and the electrical circuit are on different sheets. They meet in **interface parts**: the digital input and output 24 V DC, the relay output, and the analog input and output 0–10 V. You find them in the category **Interfaces** of the **Component Browser**.

For a step-by-step example, see the tutorial [PLC input to contactor](plc-input-to-contactor.md).

## One device, two sides

An interface part is one device with two sides:

- the **electrical side**, with the electrical terminals (for example I and M of a digital input, 11 and 14 of a relay output). It goes on an Electrical sheet.
- the **logic side**, with the one logic pin (OUT of an input, IN of an output). It goes on a Logic sheet.

The two sides together are an **interface pair**. They share one tag (for example *K1*), one set of parameters and one entry in the bill of materials. In the simulation they work as one part. A change of a parameter on one side changes the pair.

<figure markdown="span">
  ![The interface pair K1: left the electrical side on the Electrical sheet (terminals I and M, cross-reference /2.2), right the logic side on the Logic sheet (output OUT, cross-reference /1.2)](../assets/media/light/interface-pair.png){ width="600" }
</figure>

## Place Other Side

1. Place the interface part on a sheet. You get the side for that sheet's domain.
2. Right-click the part and choose **Place Other Side**. Circuit Simulator places the other side, bound to the same device:
    - on the other half of a split tab, when that half shows a sheet of the other domain;
    - else on the first sheet of the other domain in the block;
    - else on a new sheet *<sheet> – Logic*, which Circuit Simulator makes for you.

The whole step is one undo step. **Place Other Side** is off when both sides are placed already.

## Edit Interface (split tab)

To see both sides at once, select a side and choose **Tools › Interface › Edit Interface**, or right-click it and choose **Edit Interface**, or **Ctrl+double-click** it.

A split tab opens as a tab of its own, beside the tabs of the two sheets: the Electrical sheet on the left, the Logic sheet on the right. Each half is a normal sheet. The ribbon follows the half you work in. The partner of the selected side is marked with a dashed outline in the other half. Press ++esc++ or close the tab to go back. This closes only the split tab; the sheet tabs stay open.

## Cross-references

Under each side, Circuit Simulator writes where the other side is, for example */2.3* (sheet 2, column 3). Double-click it to jump to the other side; **Back** (++alt+left++) brings you back.

## Unpaired sides

A side without its partner still works in the editor, but **Simulation › Check › Circuit** reports it in the **Messages** panel: a warning when the other side is not placed, an error when a side is placed twice.

## Older projects

Projects from Circuit Simulator 0.11.0 or older can have logic and electrical parts on one sheet, joined by bridge parts. Such a sheet is split when the project opens: the sheet keeps its electrical content, a new sheet *<sheet> – Logic* gets the logic content, and each bridge becomes an interface pair with the same tag. The circuit simulates as before. Old content that you paste is split the same way.

## German terms

| English | German |
|---|---|
| domain | Domäne |
| Electrical / Logic | Elektrik / Logik |
| Logic sheet | Logik-Blatt |
| interface pair | Schnittstellenpaar |
| side | Seite |
| Place Other Side | Andere Seite platzieren |
| Edit Interface | Schnittstelle bearbeiten |
