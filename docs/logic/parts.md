---
title: "Logic parts"
description: "Every logic part with its inputs, outputs and parameters."
---

# Logic parts

All logic parts are in the library **Logic basics**. On a Logic sheet the **Component Browser** shows them in groups: Interfaces, Function blocks, Gates, and Operating and display. The group Blocks holds the ports for your own blocks. To see the full text of a part, right-click it in the Component Browser and choose **About This Part...**.

Inputs are on the left of a symbol, outputs on the right. A pin without a type note carries a bit.

## Interfaces

An interface pair has an electrical side on an Electrical sheet and a logic side on a Logic sheet. It brings a signal from the electrical circuit into logic, or back. Tag K. See [Connecting logic](connecting-logic.md).

| Part | Electrical pins | Logic pin | Purpose |
|---|---|---|---|
| **Digital input 24 V DC** | I, M | OUT | OUT is 1 from 15 V between I and M, 0 at 5 V or below. In between it keeps its state. It draws about 7 mA (3.3 kΩ). |
| **Digital output 24 V DC** | L+, Q, M | IN | Switches L+ through to Q while IN is 1, one step later. Above its rated current for 10 ms it switches off and reports an overload until IN is 0. |
| **Relay output** | 11, 14 | IN | A relay contact 11-14, closed while IN is 1, with a pull-in and a drop-out delay. |
| **Analog input 0–10 V** | U, M | OUT (Real) | Turns 0 to 10 V into a number. **Value at 0 V** and **Value at 10 V** set the scale. |
| **Analog output 0–10 V** | U, M | IN (Real) | Turns a number into 0 to 10 V, one step later. **Value at 0 V** and **Value at 10 V** set the scale. |

## Function blocks

The IEC 61131-3 blocks. Tag K. [IEC function blocks](iec-function-blocks.md) explains each one.

| Part | Inputs | Outputs | Purpose |
|---|---|---|---|
| **TON on-delay timer** | IN | Q, ET (Real) | Q follows IN after the time PT. |
| **TOF off-delay timer** | IN | Q, ET (Real) | Q stays 1 for PT after IN falls. |
| **TP pulse timer** | IN | Q, ET (Real) | A rising edge at IN gives a pulse of length PT. |
| **CTU up counter** | CU, R | Q, CV (Int) | Counts rising edges up. Q at CV ≥ PV. |
| **CTD down counter** | CD, LD | Q, CV (Int) | Counts rising edges down from PV. Q at CV ≤ 0. |
| **SR flip-flop (set-dominant)** | S1, R | Q1 | Stores a bit. Set wins. |
| **RS flip-flop (reset-dominant)** | S, R1 | Q1 | Stores a bit. Reset wins. |
| **R_TRIG rising edge** | CLK | Q | 1 for one step at a rising edge. |
| **F_TRIG falling edge** | CLK | Q | 1 for one step at a falling edge. |
| **EQ equal**, **NE not equal** | IN1, IN2 | OUT | Compare for equal or not equal. |
| **GT greater than**, **GE greater or equal** | IN1, IN2 | OUT | Compare for greater. |
| **LT less than**, **LE less or equal** | IN1, IN2 | OUT | Compare for less. |
| **ADD addition**, **SUB subtraction** | IN1, IN2 | OUT | Add or subtract. |
| **MUL multiplication**, **DIV division** | IN1, IN2 | OUT | Multiply or divide. |
| **BOOL_TO_INT bit to integer** | IN | OUT (Int) | A bit as 1 or 0. |
| **INT_TO_REAL integer to real** | IN (Int) | OUT (Real) | An Int as a Real. |
| **REAL_TO_INT real to integer** | IN (Real) | OUT (Int) | A Real rounded to an Int. |

Every compare and arithmetic block exists twice: **(integer)** with Int pins and **(real)** with Real pins.

## Gates

Tag K. [Logic circuits](logic-circuits.md) explains the gates.

| Part | Inputs | Output | Purpose |
|---|---|---|---|
| **AND** | IN1 … IN8 (2 to 8) | OUT | 1 when all inputs are 1. |
| **OR** | IN1 … IN8 (2 to 8) | OUT | 1 when one input is 1. |
| **NAND** | IN1 … IN8 (2 to 8) | OUT | 0 when all inputs are 1. |
| **NOR** | IN1 … IN8 (2 to 8) | OUT | 0 when one input is 1. |
| **XOR** | IN1, IN2 | OUT | 1 when exactly one input is 1. |
| **NOT** | IN | OUT | Inverts the input. |

## Operating and display

| Part | Tag | Pins | Purpose |
|---|---|---|---|
| **Logic switch** | S | OUT | A switch you click on and off. **Initial state on** sets its start value. |
| **Logic button** | S | OUT | A button, 1 while you hold it. |
| **Constant** | – | OUT | A fixed bit. **Value** other than 0 gives 1. |
| **Constant (integer)** | – | OUT (Int) | A fixed whole number. |
| **Constant (real)** | – | OUT (Real) | A fixed number with decimals. |
| **Clock generator** | G | OUT | A square wave with **Period** and **Duty cycle**. |
| **Clock generator with enable** | G | EN → OUT | A clock that runs only while EN is 1. At EN = 0 the output is 0; the next enable starts a new period. |
| **Indicator** | P | IN | A lamp that lights at 1, in the **Colour** you pick. |
| **Numeric display** | P | IN (Int) | Shows an integer, with **Decimals** and **Unit**. |
| **Numeric display (real)** | P | IN (Real) | Shows a real number, with **Decimals** and **Unit**. |
| **Incremental encoder** | B | A, B, COUNT (Int) | Turns the **Shaft angle** of a scene's encoder disc into pulses A and B and a count. **Pulses per revolution**, 10 by default. |
| **Light barrier (logic)** | B | OUT | A light barrier as a logic input. Link its action **Beam interrupted** to a light barrier in a scene. **Switching** (dark or light switching), **On delay**, **Off delay**. |

## Blocks

| Part | Tag | Purpose |
|---|---|---|
| **Input port** | – | An input of a block: a pin on the left of the block symbol. |
| **Output port** | – | An output of a block: a pin on the right. |
| **Bidirectional port** | – | A pin at the bottom of the block symbol. |

See [Blocks](../app/blocks.md).

## Related pages

- [Logic circuits](logic-circuits.md): build a circuit with these parts.
- [Logic signals and values](signals-and-values.md): bits, integers, reals, X and Z.
- [Electrical parts](../electrical/parts.md): the parts on Electrical sheets.
- [PLC](../plc/index.md): the PLC blocks in the library PLC basics.
