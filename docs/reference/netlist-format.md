---
title: "Netlist format"
description: "The text and JSON netlist of a block, from the AI assistant or the command line."
---

# Netlist format

The netlist lists the parts, devices and nets of a block. The AI assistant reads it with `query.netlist`. You get the same text on the command line:

```
CircuitSimCli --project latch.csim --netlist [file]
```

Without a file it is written to the standard output. A file ending in `.json` gets JSON; any other file gets text.

`query.netlist` takes the options `block`, `sheet`, `format` (`text` or `json`) and `positions`.

## Example (text)

```
netlist 1 block="24 V DC self-holding circuit" root
sheet 1 "Main" format=none
part G1 def="DC supply" sheet=1 pins=L+,M
part K1 def="Contactor / relay coil" sheet=1 pins=A1,A2
part K1 def="Aux contact NO" sheet=1 pins=13,14
part S1 def="Pushbutton NC" sheet=1 pins=1,2
part S2 def="Pushbutton NO" sheet=1 pins=1,2
device G1 parts=1
device K1 parts=4
net 1 G1.L+ K1.23 K1.33 S1.1 T1.17
net 4 K1.13 S1.2 S2.1
net 5 K1.14 K1.A1 S2.2
```

(shortened)

## Lines

| Line | Meaning |
|---|---|
| `netlist <version> block="<name>" [root]` | header: format version and the block; `root` for the main level |
| `sheet <n> "<name>" format=<format>` | a sheet of the block; `format=none` is the endless grid |
| `part <tag> def="<part>" sheet=<n> pins=<pin>,…` | one placed part: its device tag, library part, sheet and pins. A device with several parts (coil and contacts) has one line per part |
| `device <tag> parts=<n>` | one device and how many parts belong to it |
| `net <n> <tag.pin> …` | one net and every pin on it. Nets are joined across sheets, net labels and potentials |

Other lines can appear when the block has them: buses, open pins (pins on no net) and block instances. With `positions`, parts carry their position on the sheet.

Pins are written as `tag.pin`, the same notation the assistant uses in its tools.
