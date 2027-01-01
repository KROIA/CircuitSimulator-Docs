---
title: "IEC function blocks"
description: "Use IEC function blocks such as timers, counters and edge detection in a logic circuit."
---

# IEC function blocks

A function block is a small, ready-made program with inputs and outputs. The standard IEC 61131-3 defines the common ones: timers, counters, flip-flops and edge detectors. Every PLC has them. In Circuit Simulator they are logic parts, so you can try them on a Logic sheet before you program a PLC.

The function blocks are in the **Component Browser**, library **Logic basics**, group **Function blocks**. Every block gets the tag K.

<figure markdown="span">
  ![The Component Browser with the group Function blocks open: TON, TOF, TP, CTU, CTD, SR, RS, R_TRIG, F_TRIG and the compare blocks](../assets/media/light/logic-function-blocks.png){ width="300" }
</figure>

## Timers: TON, TOF, TP

A timer delays a signal or makes a pulse of a fixed length. All three have the input IN, the output Q and the output ET (elapsed time, a Real in seconds).

| Block | What Q does |
|---|---|
| **TON on-delay timer** | Q becomes 1 when IN has been 1 for PT. Q returns to 0 with IN. ET counts up to PT. |
| **TOF off-delay timer** | Q is 1 while IN is 1. Q returns to 0 when IN has been 0 for PT. ET is the time since IN fell. |
| **TP pulse timer** | A rising edge at IN makes Q 1 for exactly PT. Edges during the pulse are ignored. ET counts during the pulse, then stays at PT until IN is 0. |

The parameter **Preset time PT** sets the time, 5 s by default. You can change it while the simulation runs. Times are counted in whole simulation steps. An X at IN reads 0.

When to use which:

- **TON**: something may only happen after a wait, for example the change from star to delta.
- **TOF**: something must run on for a while, for example a fan after the heater stops.
- **TP**: a short press must give a signal of a fixed length.

## Counters: CTU, CTD

A counter counts rising edges. Its count CV is an Int.

| Block | Inputs | What it does |
|---|---|---|
| **CTU up counter** | CU, R | Each rising edge at CU adds 1 to CV. R sets CV to 0 and wins over CU. Q is 1 while CV ≥ PV. |
| **CTD down counter** | CD, LD | Each rising edge at CD takes 1 from CV. LD loads PV into CV and wins over CD. Q is 1 while CV ≤ 0, so Q is also 1 at the start. |

The parameter **Preset value PV** sets the target, 5 by default. You can change it while the simulation runs.

A counter counts edges, not time. A switch held closed counts once.

## Flip-flops: SR, RS

A flip-flop stores one bit. It remembers a short press, like a latching circuit with a contactor.

| Block | Inputs | With both inputs at 1 |
|---|---|---|
| **SR flip-flop (set-dominant)** | S1 sets, R resets | Q1 is 1: set wins |
| **RS flip-flop (reset-dominant)** | S sets, R1 resets | Q1 is 0: reset wins |

The 1 in the pin name shows which input wins. **Initial state Q1** sets Q1 at the start. An X at an input reads 0.

For a start/stop circuit, use the RS flip-flop. Then stop always wins, as in a safe control circuit.

## Edge detection: R_TRIG, F_TRIG

An edge detector gives a 1 for exactly one simulation step.

- **R_TRIG rising edge**: Q is 1 for one step when CLK changes from 0 to 1.
- **F_TRIG falling edge**: Q is 1 for one step when CLK changes from 1 to 0.

A CLK that is 1 at the start counts as a rising edge.

## Compare blocks

Compare blocks compare IN1 with IN2. OUT is a bit.

| Block | OUT is 1 while |
|---|---|
| **EQ** | IN1 = IN2 |
| **NE** | IN1 ≠ IN2 |
| **GT** | IN1 > IN2 |
| **GE** | IN1 ≥ IN2 |
| **LT** | IN1 < IN2 |
| **LE** | IN1 ≤ IN2 |

Each block exists for integers and for reals, for example **GT greater than (integer)** and **GT greater than (real)**. The real EQ and NE have a **Tolerance**: a difference up to the tolerance counts as equal. An X at an input gives X at OUT.

## Arithmetic blocks

Arithmetic blocks compute OUT from IN1 and IN2.

| Block | OUT |
|---|---|
| **ADD** | IN1 + IN2 |
| **SUB** | IN1 − IN2 |
| **MUL** | IN1 × IN2 |
| **DIV** | IN1 ÷ IN2 |

Each exists for integers and for reals. Integers wrap around at 32 bit, as in a PLC. The integer DIV cuts off the decimals towards zero: 7 ÷ 2 = 3, −7 ÷ 2 = −3.

A division by zero gives X at OUT, and the **Messages** panel reports:
*Division by zero: … / 0. The output of the DIV block is undefined (X) while the divisor is 0.*
A real result that is not a finite number also gives X. An X at an input gives X at OUT.

## Type conversion

| Block | What it does |
|---|---|
| **BOOL_TO_INT bit to integer** | Gives the bit as the Int 1 or 0. |
| **INT_TO_REAL integer to real** | Gives the Int as a Real. |
| **REAL_TO_INT real to integer** | Rounds to the nearest Int. Halves round away from zero: 2.5 gives 3, −2.5 gives −3. A value outside the 32-bit range gives X. |

## Blocks only in the PLC

A PLC program has some more blocks: **CTUD** (up-down counter), **MOVE**, **SCALE_X**, **NORM_X** and **LIMIT**. They are in the library **PLC basics** and work only in a PLC program. See [PLC](../plc/index.md).

## Try the examples

### Counter

1. Choose **File › Open Example › Logic › Counter**.
2. Start the simulation.
3. Click the position switch B1 five times. The up counter K3 counts each click. At CV = 5 the lamp P1 lights.
4. Click B1 again. CV goes on to 6. P1 stays on, because CV ≥ PV.
5. Press S1. CV returns to 0 and P1 goes off.

### Star-delta with logic timers

1. Choose **File › Open Example › Logic › Star-delta with logic timers**.
2. Start the simulation and click the motor protection switch Q0 to switch it on.
3. Press S1. The motor starts in star. The RS flip-flop K7 holds the run.
4. After 3 s the on-delay timer K8 changes over: the star contactor K2 drops out, then the delta contactor K3 pulls in.
5. Press S0. Everything switches off.

### Traffic light

This example uses all three timers and shows their ET in the scope.

1. Choose **File › Open Example › Logic › Traffic light**.
2. Start the simulation and switch on S1. S1 enables the clock generator G1 with a period of 10 s.
3. Watch the lights: red for 4 s, then red and yellow for 1 s, green for 3 s, yellow for 2 s, then red again.

The on-delay timer K3 (4 s) adds yellow to the end of red. The pulse timer K4 gives 3 s of green. The on-delay timer K5 (3 s) then switches yellow on.

<figure markdown="span">
  ![The Traffic light example running: the scope shows G1.OUT, the lamps P1 to P3 and the elapsed times K3.ET, K4.ET and K5.ET](../assets/media/light/logic-traffic-scope.png){ width="700" }
</figure>

## Related pages

- [Logic circuits](logic-circuits.md): gates, switches and indicators.
- [Logic signals and values](signals-and-values.md): bits, integers, reals, X and Z.
- [Logic parts](parts.md): every logic part with its pins.
- [PLC](../plc/index.md): the same blocks in a PLC program.
