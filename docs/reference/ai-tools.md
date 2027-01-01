---
title: "AI tools"
description: "Every tool the AI assistant can call, with its group, the editors that offer it, and when it asks you first."
---

# AI tools

The AI assistant works through Circuit Simulator's commands, the same ones you use. Each command it may use is a **tool**. The tool name is the command id with `_` instead of `.`: `edit.place` becomes `edit_place`.

This page is for readers who want to know exactly what the assistant can and cannot do. For everyday use, see [Working with the AI assistant](../app/ai-assistant.md).

## Groups and modes

You choose the mode above the chat: **Read only** or **May edit** (the command is **AI May Edit**). The mode decides which groups of tools the assistant gets.

| Group | Changes something | Offered in | What it holds |
|---|---|---|---|
| read | no | Read only and May edit | every query command (`query.*`), `erc.run`, `plc.checkSt`, and the reads of an exercise (`exercise.info`, `exercise.faults`, `answer.info`) |
| point | no | Read only and May edit | `ai.point`, `view.open`, `ai_editorOpen` |
| private | no | Read only and May edit | `query.simulate` (it simulates a copy, not your project) |
| edit | yes, the project | May edit | the editing commands: `edit.*`, `sheet.*`, `block.*`, `bus.*`, `definition.*`, `device.*`, `part.*`, `project.create`, `project.setProperties`, `project.setSettings`, `blueprint.insert`, and the commands of the other editors (`scene.*`, `assembly.*`, `plc.*`, `frame.*`, the exercise authoring commands) |
| sim | yes, your simulation | May edit | `sim.start`, `sim.stop`, `sim.advance`, `sim.input`, `sim.pause`, `sim.step`, `sim.speed`, `sim.setParameter`, `sim.snapshot`, `sim.restore`, `sim.runUntil`, `sim.pauseWhen`, `sim.clearPauseWhen`, `trace.add`, `trace.remove`, `scope.add`, `scope.remove`, `scope.clear`, `scope.alias` |
| library | yes, a library file | May edit | `library.new`, `library.addItem`, `library.removeItem`, `library.renameItem`. These write library files directly, with a backup, and cannot be undone. So they always ask you |
| Scripting | as the mode allows | Read only and May edit | `run_script`, `script_api`, `script_status`, `stop_script`. A script gets the same tools as the mode, as script methods |

### Never offered

Some commands are never tools, whatever the mode:

- Opening, creating and closing files, saving and exporting, printing and the print preview.
- The clipboard, undo and redo, select all, nudging with the arrow keys, and `edit.moveSelection`.
- `sim.replay`, block lock and unlock, `block.setImage`, `bus.types`, and image files in assemblies.
- Your own blueprint files: `blueprint.save`, `blueprint.setProperties`, `blueprint.delete`, `blueprint.renameCategory`, `blueprint.saveBack`.
- `library.restoreItem` and the library sync.
- The commands that start with `dialog.`, `tool.`, `view.` (except `view.open`), `test.`, `symbol.`, `help.`, `insert.` and `ai.` (except `ai.point`).
- In exercises: removing the exercise, exporting the student copy, and the student's own answers (marking faults, hints, Submit).

## Tools of each editor

Each editor tab has its own chat and its own tools. All sheets of a project share one chat. A few tools of each editor are **core** tools: they are always loaded. All others are **deferred**: the model finds them with `find_tools` and calls them with `call_tool`. `find_tools` also names tools of other editors, with the way to reach them.

### Electrical sheet

| Tool | Group | Asks you | What it does |
|---|---|---|---|
| `query_netlist` | read | no | lists parts, devices, nets, buses and open pins ([format](netlist-format.md)) |
| `query_libraryDefinitions` | read | no | lists the library parts that can be placed |
| `query_parts` | read | no | lists the parts on a sheet, with their subparts |
| `query_diagnostics` | read | no | the current messages |
| `query_layout` | read | no | rates the layout of a sheet (overlaps, crossings, bends, wire length, grid) and names the crossing wires |
| `erc_run` | read | no | runs the circuit check |
| `query_simulate` | private | no | simulates a copy of the project with inputs and checks; the run shows on the sheet (see below) |
| `ai_point` | point | no | makes a part pulse or highlights a net |
| `view_open` | point | no | opens a sheet or block |
| `edit_place` | edit | no | places a part, also next to another part |
| `edit_placeCircuit` | edit | no | draws a whole circuit as current paths, also three-phase (see below) |
| `edit_placeOtherSide` | edit | no | places the other side of an interface pair on its sheet |
| `edit_connect` | edit | no | routes a wire between pins or nets ([details](edit-connect.md)) |
| `edit_setTag` | edit | no | sets a device tag |
| `edit_setParameter` | edit | no | sets a parameter |
| `edit_bindDevice` | edit | no | binds a part to a device (an aux contact fills a free subpart) |
| `edit_move` | edit | no | moves elements |
| `edit_delete` | edit | for more than 5 elements, a sheet or the selection | deletes elements |

`scene_link` is also offered on a sheet, as a deferred tool, so a part's signal can be linked to a scene from its sheet.

### Logic sheet

The same as the Electrical sheet, with two changes: `edit_placeLogic` (draws a logic circuit from left to right) replaces `edit_placeCircuit`, and `query_interfacePairs` is added. The Electrical tools are also there, as deferred tools.

### PLC program sheet

- Reads: `query_plcProgram` (the compiled program and the findings of its check), `query_plc`, `query_plcIo`, `query_libraryDefinitions`, `query_diagnostics`, `erc_run`, `query_simulate`.
- Networks and symbols: `plc_newNetwork`, `plc_newProgramSheet`, `plc_addSymbol`, `plc_setSymbol`, `plc_renameSymbol`, `plc_removeSymbol`, `plc_symbolsFromWiring`.
- GRAFCET and ST: `plc_newChart`, `plc_appendStep`, `plc_loopToInitial`, `plc_alternativeBranch`, `plc_addStBlock`, `plc_setStCode`, `plc_checkSt`.
- Drawing: `edit_place`, `edit_addWire`, `edit_setParameter`, `edit_move`, `edit_delete`, `ai_point`, `view_open`.

The Electrical tools are also there, as deferred tools.

### Scene

- `scene_place`, `scene_setPart`, `scene_linkShaft`, `scene_import`.
- `scene_link` links a project signal to a scene input, or a scene output to the action of a part. If the target is already driven by another link, the tool refuses with `link.targetTaken`. With `replace: true` it removes that link in the same undo step.
- `scene_unlink` removes a link, named by its id (`link`) or by the target it drives (`target`).
- Reads: `query_scenes`, `query_links`, `query_sceneState`, `query_projectFiles`.
- The scene's own drawing and flow: `assembly_addShape`, `assembly_transform`, `assembly_removeShapes`, `assembly_setShapeProperty`, `assembly_reorder`, `assembly_group`, `assembly_ungroup`, `assembly_duplicateShapes`, `assembly_addInput`, `assembly_addOutput`, `assembly_setInterface`, `assembly_addFlowNode`, `assembly_connectFlow`, `assembly_removeFlow`, `assembly_setFlowParam`, `query_assembly`.
- `ai_showToAi` shows the model a picture of the scene.

### Assembly

Every assembly tool is a core tool: shapes, groups, order, signals, flow blocks, bindings, joints and their links, anchors, hotspots, plus `assembly_new` (a new assembly in the project), `query_assembly` and `query_assemblyEvaluate`. `ai_showToAi` shows the model a picture of the drawing.

### Part and library tabs

`definition_setSymbol`, `part_setPins`, `part_setBehaviour`, `definition_setParameters`, `definition_setActions`, `definition_setInfo`, `query_definitions`, `query_behaviours`, `query_libraryDefinitions`, and `ai_showToAi` for a picture of the symbol.

### Frame tab

`frame_addElement`, `frame_setElement`, `frame_removeElement`, `frame_addVariable`, `frame_setPaper`, `frame_check`, `query_frame`, and `ai_showToAi` for a picture of the frame.

## Tools of the assistant itself

These tools are not commands. The assistant adds them itself.

| Tool | Group | Asks you | What it does |
|---|---|---|---|
| `find_tools`, `call_tool` | – | no | find a deferred tool and call it |
| `ai_showToAi` | read | no | a picture of the canvas of a part, library, frame, assembly or scene tab, as you see it (zoom included). Longest side 1280 pixels by default |
| `read_user_file` | read | no | reads an image or one page of a PDF. Only a full path that you wrote in the chat |
| `ai_editorOpen` | point | no | opens another editor tab and hands it a task (see below) |

### Handing a task to another tab

`ai_editorOpen` takes `kind` (`scene`, `assembly`, `plc`, `part`, `frame` or `library`), `item` (which one; empty for a new one), `name` (for a new scene or assembly) and `task`.

- A scene, assembly or PLC tab works on the task and sends a report back.
- A part, frame or library tab sends back one result line. It cannot hand its task on.
- A chain of hand-overs is at most 2 deep.
- One chain starts at most 6 hand-overs, until you write in the first chat again.
- A handed task stops when it has used more than 500 000 tokens.

See [AI assistant](../app/ai-assistant.md#10-hand-a-task-to-another-tab).

### Files in the project's folder

| Tool | What it does |
|---|---|
| `query_projectFiles` | lists the `.csim`, `.cslib`, `.csasm`, `.csscene` and `.csframe` files in the project's folder and its subfolders: up to 8 folders deep and up to 500 files |
| `query_projectFile` | reads one of these files, in parts of 60 000 characters (`nextOffset` gives the next part). Refused: paths outside the folder, links, and files over 8 MB |
| `scene_import` | copies a `.csscene` file into the project, with its assemblies, as **File › Add Scene File to Project...** does. Only a file in the project's folder or a path you wrote in the chat |

The assistant can only read these files. See [AI assistant](../app/ai-assistant.md#11-files-of-the-projects-folder).

## Details of some tools

### `edit_placeCircuit`: three-phase paths

- **Path argument `lines`**, for example `["L1", "L2", "L3"]` (optionally with `N`, `PE`): the path is a three-phase bundle. The lines run side by side in one column, 2 grid steps apart.
- **Element argument `poles`**: the pin pairs of a multi-pole part, one per line (default `1-2`, `3-4`, `5-6`). MCB, contactor main contacts, overload relay and motor are placed pole by pole on the lines; a motor's U1 V1 W1 are matched to the lines.
- Several three-phase paths share stacked L1, L2, L3 rails at the top. `query_layout` does not count the crossings of their drops.
- After routing, a pass removes crossings: the shortest wires first, then rip-up and re-route with detours, then a mirror trial. A variant is kept only if crossings drop or, at equal crossings, the wire gets shorter.
- A reference to a subpart's pin pair, for example `F2 95/96`, becomes a placed subpart of F2.

### Other deferred tools

| Tool | Group | Arguments | What it does |
|---|---|---|---|
| `edit_placeSubpart` | edit | `device` (tag), `subpart` (key from `query_parts`), `x`, `y`, `rotation?`, `sheet?` | places an aux contact subpart of a device, links it and gives it its terminal numbers, in one undo step. Refused with `edit.subpartPlaced` (already placed) and `edit.unknownSubpart` (no such subpart). See [Subparts](../electrical/subparts.md) |
| `query_blueprints` | read | – | lists the blueprints: id, name, description, category, kind (`page` or `selection`), format, built-in |
| `blueprint_insert` | edit | `blueprint` (id or name), `at?` (grid point of the top-left corner), `sheet?` | inserts a blueprint; device tags are renumbered, net labels keep their names and join the project's nets; one undo step |
| `sheet_add` | edit | `blueprint?` | adds a sheet; with a blueprint it takes its sheet format, title block fields and content |

`query_libraryDefinitions` without a search, kind or file returns a short list (id, name, kind, category, library). `details: true` adds the description, pins, revision, file and symbol variants. A drawing colour given as `#rrggbb` gets the nearest theme colour, so it stays readable in the dark theme and on paper.

### The AI simulation view

After `query_simulate`, Circuit Simulator shows the run on the sheet. It plays up to 60 snapshots once (start, after each input, at each check, end) in a strip in the AI edit bar (◀ ▶, slider, **Hide**). The AI's changes move to the background, and the simulation colours are on top.

The view goes away on any change, on **Hide**, on **Reject**, or when you start your own simulation. To turn it off, clear **Show the AI's simulation** in the **AI Settings**. What the model receives is the same either way.

## When the assistant asks you

- `edit_delete`: when it deletes more than five elements, a sheet, or the current selection.
- Every other command that deletes something, `project_create`, `sim_start` and `sim_stop`: always.
- `scene_import`: always.
- The library tools: always, and for every single call.
- No question for things the assistant made itself in the pending AI edit.

The question names the command in words. **Show Details...** shows the command id and the arguments. The answers are **Allow**, **Deny** and **Allow for This Conversation**. A library write has no **Allow for This Conversation**.

## In exercises

In an exercise, the teacher chooses in the exercise settings how much help the AI may give the student. What the assistant may do depends on that choice:

| Setting | Tools for the student |
|---|---|
| Off | none; the chat is disabled |
| Tutor | only tools that change nothing. No `sim.measure`, no reading of the student's running simulation (it has the faults), no exercise tools, no hand-over. The assistant explains and guides, but never solves |
| Full | the usual tools of the mode, but no exercise tools (`exercise.*`, `answer.*`) |

The teacher, working on the exercise itself, gets every tool, including the tools that build the exercise. **Preview as Student** counts as the student. See [Exercises](../app/exercises.md).

## Limits

- At most 200 tool calls per prompt, one at a time.
- The input of every call is checked against the tool's arguments before it runs.

## Notation

A part or device by its tag (`K1`, `-K1`) or id (`#17`); a pin as `tag.pin`, as `query_netlist` prints it (`K1.A1`); a signal as `tag.name` (`K1.output`); a net as `@label` (`@L+`); inside a block instance `A1/K1.13`. See [Signals and measurements](signals-and-measurements.md).
