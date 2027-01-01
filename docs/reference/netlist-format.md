---
title: "Netlist format"
description: "The text and JSON netlist of a block, from the AI assistant, a script or the command line."
---

# Netlist format

The netlist lists what a circuit is made of: its parts, devices and nets. It says nothing about how the sheets look. So it is a good way to compare two circuits, or to check what is really connected.

You get the netlist in three ways:

- The AI assistant reads it with `query.netlist` before it changes a circuit.
- A script calls `query.netlist({ ... })`. In the command palette the command is called **Netlist**.
- The command line writes the netlist of the main level:

```
CircuitSimCli --project latch.csim --netlist [file]
```

Without a file the netlist goes to the standard output. A file ending in `.json` gets JSON; any other file gets text. See [Command line](command-line.md).

## Options of query.netlist

| Option | Value |
|---|---|
| `block` | which block: a block definition id, its English name, or the tag of a block instance in the current block. Default: the current block |
| `sheet` | a sheet id of that block. Default: every sheet |
| `format` | `text` (default) or `json` |
| `positions` | `true` adds each part's position, rotation and the grid points of its pins. Default: `false` |

## Example

This is the netlist of the example *24 V DC self-holding circuit* (`latch.csim`):

```
netlist 1 block="24 V DC self-holding circuit" root
sheet 1 "Main" format=A4-landscape
part H1 def="Lamp" sheet=1 pins=X1,X2
part K1 def="Contactor / relay coil" sheet=1 pins=A1,A2
part K1 def="Aux contact NO" sheet=1 pins=13,14
part K1 def="Aux contact NO" sheet=1 pins=23,24
part K1 def="Aux contact NO" sheet=1 pins=33,34
part M1 def="Motor DC" sheet=1 pins=A1,A2
part S1 def="Pushbutton NC" sheet=1 pins=1,2
part S2 def="Pushbutton NO" sheet=1 pins=1,2
part T1 def="Timer on-delay" sheet=1 pins=A1,A2
part T1 def="Aux contact NO" sheet=1 pins=17,18
part _1 def="Signal source" sheet=1 pins=1 params=potential=24V
part _2 def="Signal source" sheet=1 pins=1 params=potential=0V
device H1 parts=1
device K1 parts=4
device M1 parts=1
device S1 parts=1
device S2 parts=1
device T1 parts=2
net 1 "24V" _1.1 K1.23 K1.33 S1.1 T1.17
net 2 _2.1 H1.X2 K1.A2 M1.A2 T1.A2
net 3 H1.X1 T1.18
net 4 K1.13 S1.2 S2.1
net 5 K1.14 K1.A1 S2.2
net 6 K1.24 M1.A1
net 7 K1.34 T1.A1
```

How to read it:

- K1 is one device with four parts: the coil and three auxiliary contacts.
- The two supply symbols have no tag. They get the names `_1` and `_2`.
- Net 5 is the self-holding path: S2.2, the contact K1.14 and the coil K1.A1 are on one net.
- Net 1 carries the net label 24V, so its name is in quotes.

## Lines

The text form has one line per entry, in this order.

| Line | Meaning |
|---|---|
| `netlist 1 block="<name>" [root]` | the header: format version 1 and the block name. `root` marks the main level |
| `sheet <n> "<name>" format=<format>` | a sheet of the block, numbered from 1. The format is the sheet format, e.g. `A4-landscape`; `none` is the endless grid |
| `part <ref> def="<name>" sheet=<n> ...` | one placed part (see the fields below). A device with several parts has one line per part |
| `block <ref> def="<name>" sheet=<n> ...` | one block instance, with the same fields as a part |
| `port <ref> def="<name>" sheet=<n> ...` | one port of a block sheet; it has no `pins=` field |
| `device <tag> parts=<n>` | one device and how many parts belong to it |
| `net <n> ["<names>"] [bus="<bus>"] [type=<type>] <pin> <pin> ...` | one net and every pin on it |
| `open <pin>` | a pin that is on no net |

### Fields of a part, block or port line

| Field | Meaning |
|---|---|
| `<ref>` | the tag, e.g. `K1`. A part without a tag gets `_1`, `_2` and so on; a port gets its port name |
| `def="<name>"` | the English name of the library part |
| `sheet=<n>` | the sheet number from the `sheet` lines |
| `at=x,y rot=r [mirrored]` | only with `positions`: the position in grid points, the rotation in degrees (clockwise), and `mirrored` if mirrored |
| `pins=a,b,...` | the pins, by terminal designation, else by pin name |
| `side=<side>` | for a part of an interface pair: the side it shows, e.g. `electrical` or `logic` |
| `contacts=no,nc,...` | the contact kinds of a part with a set of contacts (`no` = NO contact, `nc` = NC contact) |
| `inputs=<n>` | the number of inputs of a part with a variable input count |
| `sub=<slot>` | the slot of a device that this part fills |
| `params=k=v;k=v` | the parameter values, e.g. `potential=24V`. Parameters that do not apply to the part's settings are left out |
| `unbound` | a contact or other follower that is not bound to any device |

In `params`, `true` and `false` are switches, numbers have up to 12 digits, and empty text and text with a space or a `;` are in quotes. A formula is written in braces: `{...}`.

### Nets

- Nets are joined across sheets, net labels and potentials. So one net can span several sheets.
- A net is listed if it has at least two pins, or one pin and a name.
- `"<names>"` lists the net labels on the net, separated by commas.
- `bus="<bus>"` marks a net that runs through a bus.
- `type=<type>` gives the signal type of a logic net, e.g. `bit` or `real`. Electrical nets have no type.
- The nets are numbered in the order of their first pin.

### Pin texts

A pin is written as `<ref>.<pin>`, for example `K1.A1` or `_1.1`. A port is written as `port:<name>`. If the same text comes up twice (for example two parts of one device with the same pin number), the second one gets `~2`, the third `~3`, in the order of the part lines.

[`edit.connect`](edit-connect.md) accepts these texts without the `~` suffix, as long as the text names only one pin.

## JSON form

With `format: "json"` (or a `.json` file on the command line) the same content comes as one JSON object:

| Key | Content |
|---|---|
| `format`, `version` | `"netlist"` and `1` |
| `block`, `root` | the block name, and `true` for the main level |
| `sheets` | a list of `{ number, name, format }` |
| `parts` | a list of `{ kind, ref, definition, name, sheet, pins }`, plus `tag`, `port`, `side`, `variant`, `parameters` and `unbound` when they apply. `kind` is `part`, `block` or `port`; `definition` is the definition id |
| `devices` | a list of `{ tag, parts }` |
| `nets` | a list of `{ number, names, pins }`, plus `bus` and `type` when they apply |
| `open` | the open pins |

With `positions`, each part also has `x`, `y`, `rotation`, `mirrored` and `pinPoints`. `pinPoints` holds the grid point `[x, y]` of each pin, in the order of `pins`.
