---
title: "Commands"
description: "Every command of the app with its name, its id and its default shortcut."
---

# Commands

Every button and menu entry of Circuit Simulator runs a command. Each command has a **name** (what the button says) and an **id** (what scripts and the AI use).

You need the names and ids when you:

- look for a command in the **Command Palette** (++ctrl+shift+p++): type a part of its name;
- give a command a key: **Tools › Settings**, page **Shortcuts**;
- call a command from a script: `edit.rotate({ ... })`, see [Script API](script-api.md).

Keys in brackets are the default shortcuts. The `query.*` commands only read; they have no button and are used by scripts and the AI.

## Files and documents

| Id | Name | What it does |
|---|---|---|
| `file.new` | New (++ctrl+n++) | starts a new, untitled document: a project, or a library, part, frame, assembly or scene |
| `project.create` | New Project | starts a new project with one empty sheet, on paper or on an endless grid |
| `file.open` | Open (++ctrl+o++) | opens a project, library, part, frame, assembly or scene file |
| `file.save` | Save (++ctrl+s++) | saves the project |
| `file.saveAs` | Save As (++ctrl+shift+s++) | saves the project under a new name |
| `file.close` | Close (++ctrl+shift+w++) | closes the project |
| `document.activate` | Activate Document | shows the tab of an open document and makes it the active one |
| `document.close` | Close Document | closes an open document; asks about unsaved changes first |
| `file.print` | Print... (++ctrl+p++) | prints all pages, a page range or the shown sheet at 1:1 |
| `file.printPreview` | Print Preview... | shows the pages as they will print |
| `dialog.export` | Export... | exports PDF, SVG or PNG of all pages or the shown sheet |
| `file.exportPdf` | Export PDF | writes the sheets as a PDF at 1:1, with frame and title block |
| `file.exportSvg` | Export SVG | writes the shown sheet, or every sheet, as SVG |
| `file.exportPng` | Export PNG | writes the shown sheet, or every sheet, as PNG |
| `dialog.exportReports` | Export Reports... | exports the bill of materials, the wire list and the I/O list |
| `report.export` | Export Report | writes one report as CSV or Excel |
| `dialog.projectProperties` | Project Properties | opens the project properties: title block, title, drawing number, company and more |
| `project.setProperties` | Project Properties | sets the project's title, author and title-block fields |
| `dialog.projectSettings` | Project Settings | opens the project settings |
| `project.setSettings` | Project Settings | sets project settings |
| `file.updateDefinitions` | Update Definitions from Library | replaces the project's definitions by those of a library project with the same id |
| `app.exit` | Exit | closes the window and quits; asks about unsaved changes first |

## Editing

| Id | Name | What it does |
|---|---|---|
| `edit.undo` | Undo (++ctrl+z++) | undoes the last edit |
| `edit.redo` | Redo (++ctrl+y++) | redoes the last undone edit |
| `edit.cut` | Cut (++ctrl+x++) | copies the selection, then deletes it |
| `edit.copy` | Copy (++ctrl+c++) | copies parts, wires, labels and graphics |
| `edit.copyImage` | Copy as Image | copies the selection, or the whole sheet, as an image (PNG and SVG) |
| `edit.paste` | Paste (++ctrl+v++) | pastes with new ids; a used tag gets the next free number |
| `edit.duplicate` | Duplicate (++ctrl+d++) | copies the selection 2 grid steps to the right and down |
| `edit.delete` | Delete (++del++) | deletes sheets, parts, wires, labels, graphics or devices |
| `edit.selectAll` | Select All (++ctrl+a++) | selects everything on the current sheet |
| `edit.move` | Move | moves the selection by a grid offset; attached wire ends follow |
| `edit.moveSelection` | Move with Mouse (++m++) | moves the selection with the mouse until a click places it |
| `edit.nudgeLeft`, `edit.nudgeRight`, `edit.nudgeUp`, `edit.nudgeDown` | Move Left, Move Right, Move Up, Move Down (++ctrl+arrow-left++ and so on) | moves the selection one grid step |
| `edit.rotate` | Rotate (++r++) | turns the selection clockwise by a quarter turn |
| `edit.mirror` | Mirror (++shift+m++) | mirrors the selection left to right |
| `view.find` | Find (++ctrl+f++) | opens the find bar: tags, names and texts in all blocks |
| `edit.replace` | Replace Text | replaces text in tags, labels and text graphics of all blocks |
| `edit.addGraphic` | Add Graphic | draws a line, rectangle, circle, arc, text or image without electrical meaning |
| `edit.setGraphic` | Change Graphic | changes the drawing of a sheet graphic |
| `edit.setGraphicOrder` | Graphic Order | brings graphics to the front or sends them to the back |

## Wires and labels

| Id | Name | What it does |
|---|---|---|
| `edit.addWire` | Add Wire | draws a wire through grid points |
| `edit.connect` | Connect | connects two pins or nets with a routed wire; see [Connecting pins](edit-connect.md) |
| `edit.addRail` | Add Rail | draws a horizontal rail with its supply symbol and net label |
| `edit.reroute` | Reroute Wires | routes crossing wires again; a change is kept only when the layout gets better |
| `edit.moveWireVertex` | Move Wire Corner | moves one corner or end of a wire |
| `edit.selectConnection` | Select Net (++u++) | selects every wire of a net on its sheet |
| `edit.placeLabel` | Place Label | places a net label, page reference or potential |
| `edit.renameLabel` | Rename Label | renames a label; it joins the nets of the new name |
| `edit.setLabel` | Set Label | changes the kind or the rotation of a label |

## Parts and devices

| Id | Name | What it does |
|---|---|---|
| `edit.place` | Place Part | places a part at a grid point |
| `tool.place`, `insert.part` | Place Part, Insert Part | places parts with the mouse |
| `tool.placeSubpart` | Place Subpart | places a subpart of a device, e.g. an aux contact of a breaker |
| `edit.placeCircuit` | Place Circuit | places a circuit as current paths on the column grid, with wires and rails |
| `edit.placeLogic` | Place Logic | places a logic circuit with its signal flowing left to right, with wires |
| `edit.setTag` | Rename Device | gives a device a new tag |
| `edit.bindDevice` | Bind to Device | binds a part to a device |
| `edit.unbind` | Unbind | unbinds contacts from their device |
| `edit.unlinkContacts` | Unbind Contacts | unbinds the separate contacts of a pushbutton or switch |
| `edit.setParameter` | Set Parameter | sets a parameter of parts |
| `edit.addContact` | Add Contact or Input (++"+"++) | adds a contact to pushbuttons and switches, or an input to logic gates |
| `edit.removeContact` | Remove Contact or Input (++"−"++) | removes the last contact or input |
| `edit.setContacts` | Set Contacts | sets the number of contacts of pushbuttons and switches |
| `edit.setContactTypes` | Set Contact Types | sets each contact to NO or NC |
| `edit.setInputs` | Set Inputs | sets the number of inputs of logic gates (2 to 8) |
| `edit.setSymbolVariant` | Set Symbol Variant | draws a part with another symbol; the circuit stays |
| `edit.setPartLabel` | Set Part Label | sets the own text label of parts |
| `edit.setInstanceText` | Set Text Placement | moves, turns, hides or rewords a text of a part |
| `edit.setSettingRange` | Set Setting Range | sets the setting range of motor protection switches and overload relays |
| `edit.setActionBinding` | Set Action Binding | sets how an action of a part is operated |
| `edit.setAnalogValue` | Set Start Value | sets the value an analog action starts with |
| `edit.setStrip` | Set Terminal Strip | moves terminals to a terminal strip |
| `edit.setTerminal` | Set Terminal Designation | overrides the terminal designation of a pin |
| `device.renumber`, `dialog.renumber` | Renumber Devices, Renumber | renumbers the tags in reading order |
| `device.setArticle` | Set Article Data | sets manufacturer, order number and description |
| `device.setAspects` | Set Device Aspects | sets the function (=) and location (+) of a device |

## Tools

| Id | Name | What it does |
|---|---|---|
| `tool.select` | Select (++v++) | selects and moves parts and wires |
| `tool.wire` | Wire (++w++) | draws wires |
| `tool.bind` | Bind (++b++) | binds a contact to the device of its coil or button |
| `tool.linkContacts` | Bind Contacts... | binds several separate contacts to a pushbutton or switch |
| `tool.measure` | Measure (++p++) | measures the voltage between two points of the running circuit |
| `tool.markFault` | Mark Fault | marks the part, wire or pin you think is faulty (exercise) |
| `tool.insertBlueprint` | Insert Blueprint | lets a blueprint float with the mouse until a click places it |

## Blocks, sheets and definitions

| Id | Name | What it does |
|---|---|---|
| `sheet.add` | New Sheet | adds a sheet, empty or from a blueprint |
| `sheet.rename` | Rename Sheet | renames a sheet |
| `sheet.delete` | Delete Sheet | deletes a sheet; the last one stays |
| `sheet.setDomain` | Set Sheet Domain | sets whether a sheet is electrical or logic |
| `sheet.setFormat` | Set Sheet Format | sets the paper: none, or A0 to A4 |
| `sheet.setFields` | Set Sheet Fields | sets function, location, circuit and title-block fields of a sheet |
| `sheet.setFrame` | Set Sheet Frame | sets the frame of a paper sheet |
| `view.open` | Open Block | opens a block at a sheet |
| `block.new` | New Block | creates a block with one sheet |
| `block.fromSelection` | Create Block from Selection | moves the selection into a new block |
| `block.dissolve` | Dissolve Block | replaces a block by its content |
| `block.rename` | Rename Block | renames a block |
| `block.lock`, `block.unlock` | Lock, Unlock | protects a block's content, or makes it readable again |
| `dialog.blockAppearance`, `block.setAppearance` | Appearance, Block Appearance | how a placed block looks: size, title, image, pins |
| `block.setImage` | Block Image | shows an image on the block |
| `dialog.blockParameters`, `block.setParameters` | Parameters, Block Parameters | the parameters of a block |
| `block.removeParameterValue` | Remove Parameter Value | removes a value a part keeps for a parameter that no longer exists |
| `edit.placeOtherSide` | Place Other Side | places the other side of an interface pair on a sheet of the other domain |
| `view.editInterface` | Edit Interface | opens both sides of an interface pair in one tab |
| `definition.delete` | Delete Definition | removes a part or block definition that is placed nowhere |
| `definition.setInfo` | Definition Info | name, description, category and tag letter of a definition |
| `definition.setParameters` | Definition Parameters | the parameters of a part or block |
| `definition.setActions` | Part Actions | the actions of a part |
| `definition.setSymbol` | Set Symbol | the symbol of a part or block for one standard |
| `bus.define`, `bus.edit`, `bus.delete` | Define Bus Type, Edit Bus Type, Delete Bus Type | bus types with their members |
| `bus.types` | Bus Types | shows the bus types in the Project panel |

## Blueprints

| Id | Name | What it does |
|---|---|---|
| `blueprint.save`, `dialog.saveBlueprint` | Save as Blueprint, Save as Blueprint... | saves the selection or the sheet as a blueprint |
| `dialog.saveSheetBlueprint` | Save Sheet as Blueprint... | saves the sheet with its format and fields |
| `blueprint.insert` | Insert Blueprint | inserts a blueprint into a sheet |
| `blueprint.edit` | Edit Blueprint | opens a blueprint on a page to edit it |
| `blueprint.saveBack` | Save to Blueprint | writes the page back into its blueprint |
| `blueprint.closeEdit` | Close Blueprint Page | ends the editing; the blueprint does not change |
| `blueprint.setProperties` | Blueprint Properties | name, description, category and icon |
| `blueprint.renameCategory` | Rename Blueprint Category | renames a category |
| `blueprint.delete` | Delete Blueprint | deletes a blueprint |

## Frames

| Id | Name | What it does |
|---|---|---|
| `frame.load` | Load Frame | fills a new frame document with one of your frames or a built-in frame |
| `frame.addElement`, `frame.setElement`, `frame.removeElement` | Add Frame Element, Change Frame Element, Remove Frame Element | lines, shapes, logos, texts and fields of the frame |
| `frame.addVariable`, `frame.setVariable`, `frame.renameVariable`, `frame.removeVariable` | Add Frame Property, Change Frame Property, Rename Frame Property, Remove Frame Property | the properties a sheet with this frame can fill in |
| `frame.setPaper` | Set Frame Paper | zones, header bands, areas and contact mirror line |
| `frame.set` | Change Frame | replaces the whole frame at once |
| `frame.check` | Check Frame | lists what the frame misses |
| `frame.rename` | Rename Frame | renames the frame |
| `frame.save` | Save Frame | saves the frame into your frames |
| `frame.makeLocal` | Make Local | detaches the frame from its library |
| `sheet.useFrame` | Use Frame on Sheets | puts a frame on many sheets in one step |

## Libraries

| Id | Name | What it does |
|---|---|---|
| `dialog.newLibrary`, `library.new` | New Library... | creates an empty library file |
| `dialog.addLibrary` | Add Existing Library... | adds a library file, e.g. a colleague's, to your libraries |
| `library.open` | Open Library... | opens a library in a tab to edit its parts |
| `library.openInNewWindow` | Open in Second CircuitSim Instance | opens a library in a second program window |
| `library.export` | Export Block to Library... | adds a block with what it uses to a library |
| `library.exportItem` | Export as Item File | writes a part, assembly, scene or frame to its own file |
| `library.addItem` | Add to Library | adds an item to a library |
| `library.removeItem` | Remove from Library | removes an item; a backup is kept |
| `library.renameItem` | Rename Library Item | renames an item; its id stays |
| `library.restoreItem` | Restore as New Revision | brings back a backed-up state as the next revision |
| `library.update` | Update from Library | takes the newer revision of library definitions |
| `library.sync` | Sync with Libraries | compares the project with the libraries |
| `dialog.updateFromLibrary` | Check for Library Updates | asks what to do with each changed library item |
| `definition.makeLocal` | Make Local Copy | replaces a library definition by an editable copy |
| `item.saveToLibrary` | Save to Library... | saves the part, frame or assembly of this editor into a library |
| `item.updateFromLibrary` | Update from Library | takes the library's newer version |
| `item.makeLocal` | Make Local | detaches the item of this editor from its library |
| `view.itemHistory` | Revisions | shows the saved revisions of a library item |

## Part editor

| Id | Name | What it does |
|---|---|---|
| `dialog.newPart`, `part.new` | New Part..., New Part | creates a new part |
| `part.setBehaviour` | Set Behaviour | sets what a part is |
| `part.setPins` | Set Pins | replaces the pins of a part |
| `view.symbolEditor` | Edit Symbol | opens the symbol editor of a part or block |
| `symbol.discard` | Discard Symbol Changes | drops the unsaved changes of the symbol editor |
| `symbol.restartPreview` | Restart Preview | starts the rule preview over |

## Simulation

| Id | Name | What it does |
|---|---|---|
| `erc.run` | Check Circuit | checks the circuit and lists the findings |
| `sim.start` | Start Simulation (++space++) | checks the project and starts the simulation |
| `sim.stop` | Stop Simulation (++space++) | stops the simulation |
| `sim.pause` | Pause (++ctrl+space++) | pauses, or runs on |
| `sim.step` | Single Step (++f10++) | while paused: one step |
| `sim.speed` | Simulation Speed | sets how fast the simulation runs; 0 is as fast as possible |
| `sim.advance` | Advance Simulation | runs as fast as possible by a time, or until a signal has a value |
| `dialog.runUntil`, `sim.runUntil` | Run Until | runs until a time or a signal value, then pauses |
| `sim.pauseWhen` | Pause When | pauses when a signal gets a value, or when a protection trips |
| `sim.clearPauseWhen` | Clear Pause When | removes Pause When conditions |
| `sim.input` | Operate Action | operates an action of a part, e.g. `S1.switchManual` |
| `sim.setParameter` | Change Parameter While Running | changes a parameter while the simulation runs |
| `sim.snapshot` | Take Snapshot | while paused: keeps the state under a name (up to 20) |
| `sim.restore` | Restore Snapshot | while paused: goes back to a snapshot |
| `sim.replay` | Replay | plays a stimulus file and checks its expectations |
| `sim.saveRecording` | Save Recording | saves the inputs of the run as a stimulus file or a test script |
| `dialog.saveTestScript` | Save as Test Script | saves the recording as a test with checks of the Scope lanes |
| `trace.add`, `trace.remove` | Add Trace, Remove Trace | records a potential, pin current or measurement, or stops it |
| `trace.exportCsv` | Export Traces | writes recorded values as CSV |
| `trace.exportTiming` | Export Timing Diagram | writes recorded values as a timing diagram (SVG, PNG) |
| `scope.add` | Add to Scope | adds a signal to the Scope panel |
| `scope.remove` | Remove from Scope | removes a lane |
| `scope.alias` | Rename Scope Lane | gives a lane its own name |
| `scope.clear` | Clear Scope | removes every lane and both cursors |
| `scope.export` | Export Scope | writes the Scope as a timing diagram or a table |
| `phasor.export` | Export Phasors | writes the phasor diagram as an image (in the Phasors panel) |

## PLC

| Id | Name | What it does |
|---|---|---|
| `plc.newProgramSheet` | New PLC Program Sheet | adds a program sheet for a CPU |
| `plc.newNetwork` | New Network | adds a network to a program sheet |
| `plc.parallelContact` | Parallel Contact | adds a NO contact parallel to contacts of a rung, e.g. a self-hold |
| `plc.newChart` | New GRAFCET Chart | adds a GRAFCET chart: initial step, transition, step |
| `plc.appendStep` | Append Step (++n++) | continues the chart below a step or a transition |
| `plc.loopToInitial` | Loop Back to Initial Step | closes the chart with a jump to the initial step |
| `plc.alternativeBranch` | Alternative Branch | adds two transitions side by side, each with a new step |
| `plc.addStBlock` | New ST Block | adds a Structured Text block |
| `plc.setStCode` | Set ST Code | sets the text of an ST block |
| `plc.checkSt` | Check ST | checks Structured Text without changing anything |
| `plc.addSymbol`, `plc.setSymbol`, `plc.removeSymbol` | Add PLC Symbol, Change PLC Symbol, Remove PLC Symbol | the symbol table of a CPU |
| `plc.renameSymbol` | Rename PLC Symbol | renames a symbol and every operand that uses it |
| `plc.symbolsFromWiring` | Symbols from Wiring | adds a symbol for every wired I/O channel, named after the device |
| `plc.runSwitch` | PLC RUN/STOP | switches the CPU between RUN and STOP |
| `plc.run`, `plc.stop` | PLC RUN, PLC STOP | sets the run switch of a CPU |
| `plc.force` | Force PLC Operand | forces an input or output to a value |
| `plc.unforce` | Unforce PLC Operand | ends the force of one operand |
| `plc.unforceAll` | Unforce All | ends every force of a CPU |

## Assemblies

| Id | Name | What it does |
|---|---|---|
| `assembly.new` | New Assembly in This Project | adds a new assembly to the project |
| `assembly.addShape`, `assembly.removeShapes` | Add Shape, Remove Shapes | shapes of the assembly |
| `assembly.addImage` | Add Image | embeds a PNG, JPEG or SVG image as a shape |
| `assembly.setShapeProperty` | Set Shape Property | name, position, rotation, scale, pivot, style, visibility |
| `assembly.transform` | Transform Shapes | moves, turns or scales shapes in one step |
| `assembly.copyShapes`, `assembly.pasteShapes`, `assembly.duplicateShapes` | Copy Shapes, Paste Shapes, Duplicate Shapes | copies shapes with their children |
| `assembly.group`, `assembly.ungroup` | Group, Ungroup | puts shapes into a group, or dissolves it |
| `assembly.reparent` | Move into Group | moves shapes into a group or to the top level |
| `assembly.reorder` | Change Drawing Order | to the front, to the back, or one step |
| `assembly.addInput`, `assembly.addOutput` | Add Input, Add Output | adds a signal to the interface |
| `assembly.setInterface` | Change Signal | name, direction, unit, range or default of a signal |
| `assembly.addFlowNode` | Add Flow Block | adds a block to the signal flow |
| `assembly.connectFlow` | Connect Flow Blocks | wires an output of a flow block to an input |
| `assembly.setFlowParam` | Set Flow Block Parameters | the parameters of a flow block |
| `assembly.removeFlow` | Remove Flow | removes flow blocks and wires |
| `assembly.bindProperty` | Bind Shape Property | drives a property of a shape by a signal |
| `assembly.bindLabel` | Bind Label | shows signal values in a label |
| `assembly.setHotspot` | Set Input Hotspot | makes a shape a push button or switch for an input |
| `assembly.addJoint`, `assembly.setJoint`, `assembly.removeJoint` | Add Joint, Change Joint, Remove Joint | joints of a shape |
| `assembly.linkJoint`, `assembly.unlinkJoint` | Link Joints, Unlink Joint | hangs a shape on a joint of another one, or frees it |
| `assembly.bindJoint` | Bind Joint | drives a joint by a signal |
| `assembly.anchor` | Anchor Shape | fixes a shape to the canvas |

## Scenes

| Id | Name | What it does |
|---|---|---|
| `scene.new` | New Scene | adds an empty scene to the project |
| `scene.import` | Add Scene File to Project... | copies a scene file into the project |
| `scene.place` | Place Scene Part | places an assembly as a scene part |
| `scene.placeFile` | Place Assembly File | copies an assembly file into the project and places it |
| `scene.setPart` | Scene Part Inputs | the values a scene part's inputs take while nothing drives them |
| `scene.link` | Link to Scene | links a signal to a scene input, or a scene output to a part's action; `replace: true` replaces an existing link |
| `scene.unlink` | Remove Scene Link | removes a link, by its id or by the target it drives |
| `scene.linkShaft`, `scene.unlinkShaft` | Link Shaft, Remove Shaft | couples a motor and a machine with a shaft, or removes it |
| `view.showLinks` | Show Links | shows the links of the selected part as lines |
| `view.presentation` | Presentation | shows a scene full screen without editing; ++esc++ leaves |

The **Signal interface** panel (`view.panel.signalInterface`) shows all links in three columns. Its **Open in Window** button is a button of the panel, not a command.

## Exercises

| Id | Name | What it does |
|---|---|---|
| `exercise.create` | New Exercise | turns the project into a troubleshooting or a build exercise |
| `exercise.remove` | Remove Exercise | turns the exercise back into a plain project |
| `exercise.setText` | Edit Exercise Text | title and task text |
| `exercise.setSettings` | Edit Exercise Settings | kind, allowed parts, probe, overlays, AI, practice, solution |
| `exercise.setPalette` | Edit Allowed Parts | the parts a student may place |
| `exercise.addFault`, `exercise.removeFault` | Add Fault, Remove Fault | hidden faults |
| `exercise.setFaultNote` | Edit Fault Note | the teacher's note on a fault |
| `exercise.addHint`, `exercise.setHint`, `exercise.moveHint`, `exercise.removeHint` | Add Hint, Edit Hint, Move Hint, Remove Hint | hints and what they cost |
| `exercise.setChecks` | Edit Exercise Checks | the test script that grades the answer |
| `exercise.setSolution` | Set Sample Solution | the explanation shown after Submit |
| `exercise.lock`, `exercise.unlock` | Lock for Students, Unlock for Students | sheets or elements a student cannot change |
| `exercise.testChecks` | Test Checks | runs the checks on the master and a sample answer |
| `exercise.exportStudent` | Export for Students | writes the copy for the students |
| `exercise.gradeSubmissions` | Grade Submissions | grades the students' files and exports the report |
| `view.previewAsStudent` | Preview as Student | shows the exercise as the students see it |
| `view.simulateWithFaults` | Simulate with Faults | whether the teacher's simulation uses the hidden faults |
| `answer.markFault`, `answer.unmarkFault` | Mark Fault, Remove Fault Mark | the student's fault marks |
| `answer.hint` | Hint | shows the next hint; it costs its points |
| `answer.submit` | Submit | hands in the answer |

## Tests

| Id | Name | What it does |
|---|---|---|
| `test.add`, `test.remove` | Add Test, Remove Test | tests saved in the project |
| `test.list` | List Tests | lists the tests |
| `test.run` | Run Test | runs one test on a private copy |
| `test.runAll` | Run All Tests | runs every test of the project |

## AI assistant

| Id | Name | What it does |
|---|---|---|
| `view.panel.chat` | AI Chat | shows or hides the AI chat |
| `ai.mode` | AI May Edit | switches between Read only and May edit |
| `ai.accept` | Accept AI Edit | keeps the AI's change as one undo step |
| `ai.reject` | Reject AI Edit | drops the AI's change |
| `ai.restore` | Restore Rejected AI Edit | brings back the change rejected last |
| `ai.showToAi` | Show to the AI | puts the selection into the chat input; nothing is sent. In the Messages panel: **Ask the AI About This Message** |
| `ai.point` | Point At | the AI shows you a sheet, a part or a net |
| `dialog.aiSettings` | AI Settings | provider, address, model and API key |

## View and tabs

| Id | Name | What it does |
|---|---|---|
| `view.fit` | Fit (++f++) | fits the drawing into the window |
| `view.fitPage` | Fit Page (++shift+f++) | fits the whole page |
| `view.zoomIn`, `view.zoomOut` | Zoom In, Zoom Out (++ctrl+"+"++, ++ctrl+"−"++) | zooms about the centre |
| `view.highlightNet` | Highlight Net (++h++) | highlights a net |
| `view.toggleFlow` | Current flow (++c++) | shows or hides the current-flow dots while simulating |
| `view.toggleLegend` | Legend | shows or hides the net colour legend while simulating |
| `view.theme` | Theme | follows the system, or light, or dark |
| `view.searchParts` | Find Part (++"/"++) | goes to the search field of the library |
| `view.commandPalette` | Command Palette (++ctrl+shift+p++) | runs a command by its name; `@` jumps to a tag, `+` places a library part |
| `view.up`, `view.down` | Up One Level, Down One Level (++alt+arrow-up++, ++page-down++) | out of a block, or into one |
| `view.back`, `view.forward` | Back, Forward (++alt+arrow-left++, ++alt+arrow-right++) | the previous or next place |
| `view.previousPage`, `view.nextPage` | Previous Page, Next Page (++ctrl+page-up++, ++ctrl+page-down++) | turns the pages |
| `view.firstPage`, `view.lastPage` | First Page, Last Page (++home++, ++end++) | the first or last page |
| `view.openInNewTab` | Open in New Tab | opens a block in a tab of its own |
| `view.closeTab` | Close Tab (++ctrl+w++) | closes the current tab |
| `view.split`, `view.splitDown` | Split Right, Split Down | moves the tab into a new tab group right of or below its group |
| `view.secondView` | Second View | opens the sheet a second time in a new tab group |
| `view.splitInTab` | Split in Tab | shows two sheets side by side in one tab |
| `view.tearOff` | Move Tab to Own Window | moves the tab into a window of its own |
| `view.dockBack` | Back to Main Window | puts the tab back into the main window |
| `view.nextPanel`, `view.previousPanel` | Next Pane, Previous Pane (++f6++, ++shift+f6++) | moves the focus: ribbon, browser, sheet, Properties, Messages |
| `view.ribbon` | Ribbon (++ctrl+f1++) | shows the ribbon with labels, or as icons only |
| `view.statusBar` | Status Bar | shows or hides the status bar |
| `view.fullScreen` | Full Screen (++f11++) | the window on the whole screen |
| `view.resetLayout` | Reset This Editor's Layout | puts the panels of this editor back where they were |

### Panels

Each panel has a command `view.panel.<name>` that shows or hides it:

| Id | Panel |
|---|---|
| `view.panel.project` | Project |
| `view.panel.pages` | Pages |
| `view.panel.blueprints` | Blueprints |
| `view.panel.scope` | Scope |
| `view.panel.phasor` | Phasors |
| `view.panel.scripts` | Scripts |
| `view.panel.tests` | Tests |
| `view.panel.signalInterface` | Signal interface |
| `view.panel.plcSymbols` | Symbol Table |
| `view.panel.plcSt` | ST Editor |
| `view.panel.exercise` | Exercise |
| `view.panel.chat` | AI Chat |
| `view.panel.shapeTree` | Shape Tree (Assembly and Scene editors) |
| `view.panel.flowEditor` | Flow (Assembly editor) |
| `view.panel.frameElements` | Frame Elements (Frame editor) |
| `view.panel.symbolShapes`, `view.panel.rulePreview` | Symbol Shapes, Rule Preview (symbol editor) |

## Help and settings

| Id | Name | What it does |
|---|---|---|
| `help.show` | Help (++f1++) | opens the help for the current editor |
| `help.gettingStarted` | Getting Started | the built-in guide "Your first circuit", also without the internet |
| `help.shortcuts` | Keyboard Shortcuts | opens the settings at the shortcuts |
| `dialog.settings` | Settings | general, appearance, language and shortcuts |
| `dialog.license` | License... | the license file, online activation and licensed features |
| `help.checkUpdates` | Check for Updates | looks for a newer version now |
| `help.bugReport` | Create Bug Report... | sends a bug report after you checked its contents |
| `help.feedback` | Send Feedback... | sends a wish, a question or an idea |
| `help.terms` | License Agreement and Terms... | the license agreement, terms of use and privacy notice |
| `help.about` | About | the version and the licenses |

## Reading commands

These commands change nothing. Scripts and the AI use them to read the project.

| Id | What it returns |
|---|---|
| `query.project` | the project's id, format, properties and settings |
| `query.definitions` | the definitions of the project and how often they are placed |
| `query.sheets` | the sheets of a block with format, domain, frame and fields |
| `query.parts` | the parts of the current block with position, pins and tag |
| `query.devices` | the devices of the current block |
| `query.parameters` | the parameters of a part with their values |
| `query.whereUsed` | where a definition is placed |
| `query.crossReferences` | coils, contact mirrors and page references of a block |
| `query.find` | a text search in all blocks |
| `query.netlist` | the netlist; see [Netlist format](netlist-format.md) |
| `query.layout` | how readable a sheet is: overlaps, crossings, bends, a score from 0 to 100 and hints |
| `query.interfacePairs` | the interface pairs between electrical and logic sheets |
| `query.bom`, `query.wireList`, `query.plcIo` | the bill of materials, the wire list, the I/O list |
| `query.diagnostics` | the findings of the check, and while simulating the log |
| `query.signal` | the value of a signal now |
| `query.trace` | the recorded changes of a signal |
| `query.power` | P, Q, S and cos φ of a part, or of all parts |
| `query.speed` | the set and the reached speed |
| `query.snapshots` | the snapshots of the run |
| `query.pauseWhen` | the Pause When conditions |
| `query.replay` | the results of a replay |
| `query.simulate` | simulates a private copy, without touching your simulation |
| `query.plc`, `query.plcProgram` | the state of the running CPUs, and the compiled program |
| `query.assembly`, `query.assemblyEvaluate` | an assembly, and what its signal flow gives for set inputs |
| `query.scenes`, `query.sceneState`, `query.links` | the scenes, the live state of a scene, the links |
| `query.frame` | the frame of the frame document |
| `query.behaviours` | the behaviours a part can be built on |
| `query.blueprints` | the blueprints |
| `query.libraryDefinitions` | what the libraries offer |
| `query.outdatedDefinitions`, `query.librarySync`, `query.itemHistory` | newer library revisions, sync findings, the history of an item |
| `query.projectFiles`, `query.projectFile` | the files in the project's folder, and one of them |
| `exercise.info`, `exercise.faults`, `answer.info` | the exercise, its faults (teacher only), the student's answer |
