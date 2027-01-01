---
title: "Signals and measurements"
description: "The signals you can read, record and set, and how measured values are calculated."
---

# Signals and measurements

While a simulation runs, every part has values: a coil is energised or not, a motor turns at some speed, a pin has a potential. To read, record or check such a value, you name it with a short text. This page lists those names.

You use the same names in many places:

- in the Scope (**Add to Scope**);
- in **Pause When**, to pause the simulation at a certain value;
- in test scripts (`value()`, `test.expect`) and in scripts (`query.signal`);
- on the command line (`--signals`, `--trace`, the expectations of a `--stimuli` file);
- in the AI assistant's private simulation.

## Parts and devices

A name starts with the tag of the device, then a dot and the signal name. Upper and lower case do not matter, and a leading `-` is ignored (`-K1` is `K1`).

| You write | It means | Value |
|---|---|---|
| `K1.output` | the coil of K1 is energised | true / false |
| `M1.on` | the motor M1 runs | true / false |
| `M1.rpm` | the shaft speed of M1; negative when it turns the other way | rpm |
| `M1.mode` | the operating state of the motor | a choice |
| `H1.on` | the lamp H1 is lit | true / false |
| `S1.switchManual` | the button S1 is pressed by hand | true / false |
| `K1.13.closed` | the contact with the terminal 13 of K1 is closed | true / false |
| `K1.actuated` | the actuation command of the device K1, for stimuli and tests | true / false |

Which signals a part has depends on the part. A part without a tag is named by its id: `#17.output`.

## Pins and potentials

| You write | It means | Unit |
|---|---|---|
| `Q1.13` or `Q1.13.u` | the potential at terminal 13 of Q1 | V |
| `Q1.13.i` | the current into terminal 13 of Q1 | A |
| `K2.OUT` | the value at the logic pin OUT of K2 | as the signal type |

Potentials, pin currents and measured values are recorded only when you ask for them (for example with **Add to Scope** or `--signals`). Signals and actions are always recorded.

## Measured values of a part

These values are calculated from the voltages and currents at the part's pins.

| You write | Quantity | Unit |
|---|---|---|
| `M1.p` | active power | W |
| `M1.q` | reactive power | var |
| `M1.s` | apparent power | VA |
| `M1.pf` | power factor | – |
| `R1.u` | voltage across the part (only for parts with two pins) | V |
| `M1.i` | the largest current at one of its pins | A |

- `u` is the potential of pin 1 minus the potential of pin 2. With alternating current it is the RMS value.
- `i` is always positive. With alternating current it is the RMS value.
- In AC circuits, see also [AC measurement](../electrical/ac-measurement.md).

## Nets

| You write | It means |
|---|---|
| `@SIG` | the value of the logic net with the net label SIG |
| `@#17` | the net of the wire or net label with the id 17 |

The Scope does not take power nets such as `@24V`. Name a pin on the net instead, for example `Q1.13`.

## Inside a block

Put the path of block instances in front, separated by `/`:

- `A1/K1.on`: the signal `on` of K1 inside the block instance A1.
- `A1/K1.13`: the potential at K1.13 inside A1.
- `A1/@SIG`: the net SIG inside A1.

## PLC operands

A PLC operand starts with the tag of the CPU:

| You write | It means |
|---|---|
| `A1.%Q0.0` | the output Q0.0 of the CPU A1 (an address) |
| `A1."K1_Line"` | the operand with the symbol K1_Line (a symbol, in double quotes) |
| `A1.X3` | step 3 of a GRAFCET chart of A1 is active |
| `A1.X3.T` | how long step 3 has been active, in s |
| `A2/A1.%I0.0` | the input I0.0 of the CPU A1 inside the block instance A2 |

See [PLC](../plc/index.md).

## Scenes

A scene port starts with `scene:`, the scene name, a `/` and the part:

| You write | It means |
|---|---|
| `scene:Gate/Barrier1.isOpen` | the output `isOpen` of the scene part Barrier1 in the scene Gate |
| `scene:Gate/Row1/Barrier1.isOpen` | the same for a part inside the group or part Row1 |
| `scene:Gate.open` | the scene's own signal `open` |

If a part name contains `/` or `.`, use the part's id instead: `scene:Gate/#12.isOpen`. A scene input that no link drives can also be set by a test or a stimulus.

## Values and units

- **true / false:** switches, contacts, coils, lamps, logic bits.
- **Numbers:** with the unit of the signal. Voltages in V, currents in A, times in s, power in W, speeds in rpm.
- **Choices:** a word from a fixed list, for example the state of a motor.

In a check with a number you can give a tolerance, for example `{ signal: "M1.rpm", value: 1450, tolerance: 20 }`.
