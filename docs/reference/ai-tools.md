---
title: "AI tools"
description: "Every tool the AI assistant can call, with its arguments, mode and whether it asks you first."
---

# AI tools

The AI assistant works through Circuit Simulator's commands. Each command it may use is a **tool**. The tool name is the command id with `_` instead of `.` (`edit.place` → `edit_place`). The list is built from the command registry (`AiCatalog`).

## Groups and modes

| Group | Read-only | In mode | What it holds |
|---|---|---|---|
| read | yes | read-only and edit | every query command (`query.*`, also `query.blueprints`) and `erc.run` |
| point | yes | read-only and edit | `ai.point`, `view.open` |
| private | yes | read-only and edit | `query.simulate` |
| edit | no (changes the project) | edit | the editing commands (`edit.*`, also `edit.placeSubpart`; `sheet.*`, `block.*`, `bus.*`, `definition.*`, `device.*`, `part.*`, `project.create`, `project.setProperties`, `project.setSettings`, `blueprint.insert`) |
| sim | no (controls your simulation) | edit | `sim.start`, `sim.stop`, `sim.advance`, `sim.input`, `sim.pause`, `sim.step`, `sim.speed`, `sim.setParameter`, `sim.snapshot`, `sim.restore`, `sim.runUntil`, `sim.pauseWhen`, `sim.clearPauseWhen`, `trace.add`, `trace.remove`, `scope.add`, `scope.remove`, `scope.clear`, `scope.alias` |
| Scripting | – | both | `run_script`, `script_api`, `script_status`, `stop_script` (the script follows the mode) |

**Never offered:** file commands (open, new, close, save, export, print), the clipboard, undo and redo, select all, nudges, `sim.replay`, block lock and unlock, `blueprint.save`, `blueprint.setProperties` and `blueprint.delete` (your blueprint files are yours), and the `library.`, `dialog.`, `tool.`, `view.` (except `view.open`), `test.`, `symbol.`, `help.`, `insert.` commands.

## Core tools

These tools are always loaded. All other tools are **deferred**: the model finds them with `find_tools` and calls them with `call_tool`.

| Tool | Group | Changes the project | Asks you | What it does |
|---|---|---|---|---|
| `query_netlist` | read | no | no | lists parts, devices, nets, buses and open pins ([format](netlist-format.md)) |
| `query_libraryDefinitions` | read | no | no | lists the library parts that can be placed |
| `query_parts` | read | no | no | lists the parts on a sheet (with their subparts) |
| `query_diagnostics` | read | no | no | the current messages |
| `query_layout` | read | no | no | rates the layout of a sheet (overlaps, crossings, bends, wire length, grid); names the crossing wires |
| `erc_run` | read | no | no | runs the electrical rule check |
| `query_simulate` | private | no | no | simulates a copy of the project with inputs and checks; the run shows on the sheet (see below) |
| `ai_point` | point | no | no | makes a part pulse or highlights a net |
| `view_open` | point | no | no | opens a sheet or block |
| `edit_place` | edit | yes | no | places a part (also next to another part) |
| `edit_placeCircuit` | edit | yes | no | draws a whole circuit as current paths, also three-phase (see below) |
| `edit_placeLogic` | edit | yes | no | draws a logic circuit from left to right |
| `edit_connect` | edit | yes | no | routes a wire between pins or nets ([details](edit-connect.md)) |
| `edit_setTag` | edit | yes | no | sets a device tag |
| `edit_setParameter` | edit | yes | no | sets a parameter |
| `edit_bindDevice` | edit | yes | no | binds a part to a device (an aux contact fills a free subpart) |
| `edit_move` | edit | yes | no | moves elements |
| `edit_delete` | edit | yes | for more than 5 elements, a sheet or the selection | deletes elements |

## Added in 0.8.0 (deferred tools)

| Tool | Group | Arguments | What it does |
|---|---|---|---|
| `edit_placeSubpart` | edit | `device` (tag), `subpart` (key from `query_parts`), `x`, `y`, `rotation?`, `sheet?` | places an aux contact subpart of a device, links it and gives it its terminal numbers, one undo step. Refused with `edit.subpartPlaced` (already placed) and `edit.unknownSubpart` (no such subpart). See [Subparts](../electrical/subparts.md). |
| `query_blueprints` | read | – | lists the blueprints: id, name, description, category, kind (`page` or `selection`), format, built-in |
| `blueprint_insert` | edit | `blueprint` (id or name), `at?` (grid point of the top-left corner), `sheet?` | inserts a blueprint; device tags are renumbered, net labels keep their names and join the project's nets; one undo step |
| `sheet_add` | edit | new: `blueprint?` | adds a sheet started from a blueprint: its sheet format, title block fields and content |

### `edit_placeCircuit`: three-phase paths

- **Path argument `lines`**, for example `["L1", "L2", "L3"]` (optionally with `N`, `PE`): the path is a three-phase bundle. The lines run side by side in one column, 2 grid steps apart.
- **Element argument `poles`**: the pin pairs of a multi-pole part, one per line (default `1-2`, `3-4`, `5-6`). MCB, contactor main contacts, overload relay and motor are placed pole by pole on the lines; a motor's U1 V1 W1 are matched to the lines.
- Several three-phase paths share stacked L1, L2, L3 rails at the top. `query_layout` does not count the crossings of their drops.
- After routing, a pass removes crossings: the shortest wires first, then rip-up and re-route with detours, then a mirror trial. A variant is kept only if crossings drop or, at equal crossings, the wire gets shorter.
- A reference to a subpart's pin pair, for example `F2 95/96`, becomes a placed subpart of F2.
- Single-line plans are drawn as before.

### The AI simulation view

After `query_simulate`, Circuit Simulator shows the run on the sheet: up to 60 snapshots (start, after each input, at each check, end), played once in a strip in the AI edit bar (◀ ▶, slider, **Hide**). The AI's changes move to the background, the simulation colours are on top. The view goes away on any change, **Hide**, **Reject** or your own simulation. **AI Settings → Show the AI's simulation** turns it off. What the model receives is unchanged.

## Added in 0.21 (editor tabs)

Each editor tab (scene, assembly, part, frame, library, PLC program sheet) loads the tools of its own domain. These are new:

| Tool | Group | Arguments | What it does |
|---|---|---|---|
| `ai_editorOpen` | point | `kind` (`scene`, `assembly`, `plc`, `part`, `frame`, `library`), `item?`, `name?`, `task` | opens the editor tab and hands it a task. A scene, assembly or PLC tab works on it and sends a report back; a part, frame or library tab sends one result line. At most 2 hand-overs deep and 6 per prompt. See [AI assistant](../app/ai-assistant.md#10-hand-a-task-to-another-tab). |
| `assembly_new` | edit | `name` | makes a new assembly in the project (scene and assembly tabs) |
| `scene_import` | edit | `path` | copies a `.csscene` file into the project, with its assemblies, as **File → Add Scene File to Project...** does. Only a file in the project's folder or a path you wrote in the chat. |
| `query_projectFiles` | read | – | lists the item files in the project's folder (parts, frames, libraries, assemblies, scenes) |
| `query_projectFile` | read | `path`, `offset?` | reads one of these files, in parts of 60 000 characters (`nextOffset`). Refused: paths outside the folder, links, files over 8 MB. |

Changed in 0.21: `query_libraryDefinitions` without a search, kind or file returns a short list (id, name, kind, category, library); `details: true` adds the description, pins, revision, file and symbol variants. With a search, kind or file it returns the full entries. `query_plcProgram` returns the compiled program and the findings of its check. A drawing on a sheet whose colour is given as `#rrggbb` gets the nearest theme colour, so it stays readable in the dark theme and on paper.

## When the assistant asks you

- `edit_delete`: when it deletes more than five elements, a sheet, or the current selection.
- Every other command that deletes something, `project_create`, `sim_start` and `sim_stop`: always.
- `scene_import`: always.
- No question for things the assistant added in the pending AI edit.

The answers are **Allow**, **Deny** and **Allow for This Conversation**.

## Notation

A part or device by its tag (`K1`, `-K1`) or id (`#17`); a pin as `tag.pin` (`K1.A1`); a signal as `tag.name` (`K1.output`); a net as `@label` (`@L+`); inside a block instance `A1/K1.13`.
