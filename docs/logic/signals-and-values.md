---
title: "Logic signals and values"
description: "The values a logic signal can carry, 0, 1, X and Z, numbers, and how they show on the sheet and in the scope."
---

# Logic signals and values

Every logic wire carries one signal. Most signals are a bit: 1 or 0. Some carry a number, for example a counter value or a measured temperature. This page explains the signal types, the two special values X and Z, and how to read them on the sheet and in the scope.

## Signal types

Every logic pin has a type. A wire joins pins of the same type.

| Type | Values | Used for |
|---|---|---|
| **Bit** | 1 or 0 | switches, gates, timers, indicators |
| **Int** | whole numbers, 32 bit | counter values (CV), integer arithmetic |
| **Real** | numbers with decimals | analog values, real arithmetic |

An Int wraps around when it passes the 32-bit limit, as in a PLC.

To change the type, use a conversion block: **BOOL_TO_INT**, **INT_TO_REAL** or **REAL_TO_INT**. See [IEC function blocks](iec-function-blocks.md).

If pins of different types meet on one net, the circuit check reports in the **Messages** panel:
*Different signal types on one logic net: … (…) and … (…).*

## The special values X and Z

Not every net has a clean value. Circuit Simulator shows two special values.

| Value | Meaning | What a block reads |
|---|---|---|
| **Z** | No output drives the net, for example at an open input. | 0 |
| **X** | The value is undefined: two outputs drive different values, a division by zero, or an X passed on from an input. | Compare and arithmetic blocks pass X on. Gates pass it on too, unless another input decides: a 0 at an AND gives 0, a 1 at an OR gives 1. Timers, counters and flip-flops read X as 0. |

<figure markdown="span">
  ![X and Z on a Logic sheet: a DIV block divides 7 by 0, so its output and the display P1 show X; the NOT gate K2 has an open input; the Messages panel lists the warnings](../assets/media/light/logic-x-z.png){ width="700" }
</figure>

### The messages

The circuit check runs when the simulation starts. You can also run it with **Simulation › Check › Circuit**. It finds:

- *A logic net is driven by more than one output: … and ….*
- *Logic input …: no output drives its net.*

While the simulation runs, these messages can appear:

- *Logic conflict: the outputs drive … and …; the net is undefined (X).*
- *Division by zero: … / 0. The output of the DIV block is undefined (X) while the divisor is 0.*

An open input is only a warning. It reads 0, and often that is what you want.

## Read the values on the sheet

While the simulation runs, the wire colour shows the value:

| Colour | Value |
|---|---|
| green | 1 |
| blue | 0 |
| purple | Int or Real |
| amber | X |
| grey, dashed | Z |

Int wires are dashed. Real wires are dash-dotted. Both carry a value badge with the current number.

<figure markdown="span">
  ![Two number wires: an integer constant 42 on a dashed wire with the badge 42, a real constant 3.14159 on a dash-dotted wire with the badge 3.142](../assets/media/light/logic-value-badge.png){ width="600" }
</figure>

The legend explains the colours: **Simulation › Overlays › Legend**. Its first row shows the logic colours.

## Show numbers

A **Numeric display** shows a number on the sheet. There is one for integers and one for reals.

- **Decimals** sets how many digits follow the decimal point.
- **Unit** adds a unit after the number, for example V or °C.
- An undefined value shows as X.

<figure markdown="span">
  ![An integer constant 42 on the numeric display P1 and a real constant 3.14159 on the numeric display P2, which shows 3.14 V](../assets/media/light/logic-numeric-displays.png){ width="700" }
</figure>

To set a fixed number, use **Constant (integer)** or **Constant (real)**. You can change **Value** while the simulation runs.

## Numbers from and to the electrical side

Analog interface pairs turn a voltage into a number and back:

- **Analog input 0–10 V** measures the voltage between U and M and gives a Real at OUT. **Value at 0 V** and **Value at 10 V** set the scale, for example 0 and 100 for a sensor that gives 0 to 10 V for 0 to 100 °C. Voltages outside 0 to 10 V are clamped.
- **Analog output 0–10 V** turns the Real at IN back into a voltage between U and M, with the same two scale values. The voltage is clamped to 0 to 10 V.

Digital inputs and outputs turn 24 V into a bit and back. See [Connecting logic](connecting-logic.md).

## Signals in the scope

The scope draws a signal over time. A bit shows as a line that jumps between 0 and 1.

To add a signal while the simulation runs:

- right-click a logic wire and choose **Add … to Scope**, or
- right-click a part and pick one of its pins, for example `K1.OUT`.

<figure markdown="span">
  ![A clock generator G1 with the enable EN from the logic switch S1; the scope shows G1.EN, the square wave G1.OUT and the lamp P1.on](../assets/media/light/logic-clock-scope.png){ width="700" }
</figure>

## Related pages

- [Logic circuits](logic-circuits.md): gates, switches and indicators.
- [IEC function blocks](iec-function-blocks.md): timers, counters, compare and arithmetic blocks.
- [Logic parts](parts.md): every logic part with its pins.
- [Scope and timing diagram](../app/scope-and-timing-diagram.md): record signals over time.
