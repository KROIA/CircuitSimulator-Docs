---
title: "Connecting pins (edit.connect)"
description: "Connect two pins or nets with an automatically routed wire from the command palette, a script or the AI assistant."
---

# Connecting pins (edit.connect)

`edit.connect` connects two pins or nets with a wire. Circuit Simulator routes the wire by itself.

You can use it in three ways:

- In the command palette: press ++ctrl+shift+p++ and choose **Connect**.
- In a script: `edit.connect({ ... })`.
- Through the AI assistant, which calls it `edit_connect`.

## Arguments

| Argument | Required | Value |
|---|---|---|
| `from` | yes | a pin, a wire or label id, or a net (see below) |
| `to` | yes | the same kinds as `from` |
| `via` | no | waypoints the wire must pass, in order: `[[x, y], ...]` in grid points |
| `sheet` | no | sheet id. Default: the sheet of a pin, wire or label end, else the current sheet |

### How to name an end

| You write | It means |
|---|---|
| `K1.A1` or `K1:A1` | pin A1 of the part with the tag K1 |
| `_1.PE` | a pin of an untagged part, as `query.netlist` names it |
| `port:start` | the port `start` of a block sheet, as `query.netlist` names it |
| `@24V` | the net with the net label 24V |
| `#12` or `12` | the wire or net label with the id 12; it stands for its net |

Names are not case-sensitive. A pin text from [`query.netlist`](netlist-format.md) always works, so you can copy it from there. If a name fits more than one pin, the command refuses it.

## What it does

- The wire is orthogonal (only horizontal and vertical pieces) and lies on the grid.
- It goes around part bodies and does not touch pins of other nets.
- Where a reasonable detour exists, it also goes around tags and parameter texts.
- It may cross other wires. A crossing connects nothing.
- With `via`, the wire runs from `from` to the first waypoint and from the last waypoint to `to`. Between two waypoints it runs straight, or as an L (horizontal first). Each waypoint must be a whole grid point.
- Both ends must be on one sheet. Otherwise the command fails with `edit.connectSheets`. Use a net label or page reference instead.
- If both ends are already on one net, nothing changes. The result then says `alreadyConnected: true`.
- The whole connection is one undo step.

## Result

| Field | Value |
|---|---|
| `wires` | the ids of the new wires |
| `points` | the corner points of the route, in grid points |
| `sheet` | the sheet id |
| `length`, `bends`, `crossings` | length of the route, number of bends, number of wire crossings |

## Example (script)

```js
edit.connect({ from: "S2.2", to: "K1.A1" });
edit.connect({ from: "K1.14", to: "@L+" });
edit.connect({ from: "K1.13", to: "H1.X1", via: [[40, 12]] });
```

## Related

- `edit.place` with `near` and `side` places a part on the first free spot next to another part.
- `edit.placeCircuit` and `edit.placeLogic` place and connect a whole circuit.
- [Netlist format](netlist-format.md) shows the pin texts of a circuit.
- [Script API](script-api.md) explains how scripts call commands.
