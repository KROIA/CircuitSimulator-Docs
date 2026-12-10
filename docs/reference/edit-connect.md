---
title: "edit.connect"
description: "Connect two pins or nets with an automatically routed wire from the command palette, a script or the AI assistant."
---

# edit.connect

`edit.connect` connects two pins or nets with a wire that Circuit Simulator routes by itself. You can run it from the command palette (Ctrl+Shift+P, **Connect**), from a script, or the AI assistant uses it as `edit_connect`.

## Arguments

| Argument | Required | Value |
|---|---|---|
| `from` | yes | a pin (`K1.A1` or `K1:A1`), a wire or label id, or a net (`@L+`) |
| `to` | yes | the same kinds as `from` |
| `sheet` | no | sheet id. Default: the sheet of a pin or element, else the current sheet |

## What it does

- The wire is orthogonal (only horizontal and vertical pieces) and lies on the grid.
- It goes around part bodies and does not touch pins of other nets.
- Where a reasonable detour exists, it also goes around tags and parameter texts.
- It may cross other wires. A crossing connects nothing.
- Both ends must be on one sheet. Otherwise the command fails with `edit.connectSheets`; use a net label or page reference.
- The whole connection is one undo step.
- The result lists the ids of the new wires.

## Example (script)

```js
edit.connect({ from: "S2.2", to: "K1.A1" });
edit.connect({ from: "K1.14", to: "@L+" });
```

## Related

`edit.place` with `near` and `side` places a part on the first free spot next to another part. `edit.placeCircuit` and `edit.placeLogic` place and connect a whole circuit.
