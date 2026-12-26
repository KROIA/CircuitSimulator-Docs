# Media list: screenshots and animations

Every picture of the app on this site is generated. Nothing is taken by hand. The generator is
`DocMediaGenerator.exe`, built from `examples/DocMediaGenerator` in the app repo. It plays each **scene** below in a
fresh main window, once in the light and once in the dark theme. It writes:

```text
<out>\light\<scene>.png | <scene>.gif
<out>\dark\<scene>.png  | <scene>.gif
<out>\manifest.json
```

`tools\make_doc_media.bat <this repo>` (app repo) runs it and copies the files to `docs/assets/media/light/` and
`docs/assets/media/dark/`. Pages always link the **light** file. The build hook `hooks/themed_media.py` adds the dark
twin and lets the theme toggle switch between them (see STYLE.md §7).

Rules for every scene:

- English UI, no personal names, a fixed window size (1280 × 800 unless listed), device pixel ratio 1.
- Same content in both themes. Only the theme changes.
- Animations: 10–12 frames per second, a mouse pointer with a click ripple, and a key caption for each key press.
  The simulation runs on its own clock, one frame's time per frame. The animation loops forever and holds the last
  frame for 1.5 s. Aim for 4 MB or less: crop to the region that matters.
- File names are kebab-case. A scene keeps its name once a page uses it.

## Home page

| Scene | Kind | Size | Shows |
|---|---|---|---|
| `home-hero` | png | 1600 × 900 | The star-delta example while it runs. The motor turns in delta, wires are coloured by potential and current flow is on. Legend visible, no dialogs. |
| `home-demo` | gif | 1280 × 720 crop | About 12 s, from an empty sheet. Place S1 (NO pushbutton), K1 (contactor) and H1 (lamp) from the component browser. Wire them, then press Space. Click S1 so K1 pulls in and H1 lights. Release S1. |
| `home-logic` | gif | 1280 × 720 crop | The traffic-light logic example running, with the scope showing the three outputs. |
| `home-ai` | gif | 1280 × 800 | The AI dock replaying a recorded conversation (no live model): "Build a self-holding contactor circuit". The AI edit preview appears and is accepted, then the circuit runs. |
| `home-documentation` | png | 1280 × 800 | A one-page project on A3 with the page frame, title block, contact mirrors and cross-references. |

## Using the app

| Scene | Kind | Shows |
|---|---|---|
| `main-window` | png | Main window with an example open, all default docks. (ported) |
| `ribbon-home` | png | Ribbon, Home tab. (ported) |
| `nav-pan-zoom` | gif | Wheel zoom on a part, drag empty space to pan, then **Fit**. |
| `nav-sheet-tabs` | png | Several sheets in tabs, the navigator/project tree with sheets and block definitions. |
| `command-palette` | png | Command palette with a search typed. (ported) |
| `keyboard-settings-shortcuts` | png | Settings → keyboard shortcuts. (ported, file name of the old suite) |
| `settings-appearance` | png | Settings → Appearance with the theme choice and the grid style. |
| `project-new` | png | The new-project / new-sheet flow with a blueprint (page frame) choice. |
| `file-open-example` | png | Opening an example. (ported) |
| `component-browser` | png | Component browser. (ported) |
| `properties-panel` | png | Properties panel. (ported) |
| `libraries-component-browser`, `libraries-update` | png | Libraries. (ported) |
| `library-manage` | png | Creating or importing a library and moving a part into it. |
| `symbol-editor`, `symbol-editor-new-part`, `symbol-editor-rules` | png | Symbol editor. (ported) |
| `symbol` | gif | Drawing a new part in the symbol editor. (ported animation) |
| `page-frame-editor` | png | Designing a page frame: frame, zones and title block fields in the blueprint/frame editor. |
| `page-frame-fields` | png | The title block fields filled from the project properties. |
| `blueprints-browser` | png | Component browser, Blueprints group open: Supply 3/N/PE, Control 24 V DC, one own blueprint. |
| `blueprint-save` | png | The Save as Blueprint dialog with name, description, category and icon preview. |
| `grid-lines` | png | A sheet with the grid style Lines. |
| `ai-dock` | png | The AI dock with a replayed conversation, provider and mode visible. |
| `ai-edit-bar` | png | The AI edit bar above a sheet with the preview overlay (added parts in green), latch example. |
| `ai-sim-strip` | png | The AI edit bar with the AI simulation strip over the latch example. |
| `settings-ai` | png | Settings → AI, provider tab (no keys visible). |
| `workspace-tabs`, `workspace-domain-chip`, `workspace-own-window` | png | Several documents (scene `workspace`): the latch example with a part file and a frame file beside it, three document tabs, project in front, Project panel with Documents; the ribbon of the frame tab with the Frame chip and the coloured Frame tab (ribbon only); the part tab in an own window beside the main window, both drawn on a plain background. |
| `frames-editor` | png | A frame file in its frame tab: Frame ribbon tab, Frame Elements panel on the left, the frame, its settings in Properties on the right. |
| `symbol-editor-library` | png | A library file in its library tab (parts by category) and its School contactor in the symbol editor, split to the right. |
| `library-sync`, `library-browser-parts`, `library-history`, `library-browser-frames` | png | Sharing a library (scene `library-sharing`): a student's PC (a temporary library folder with the student's copy of the School library) opens the teacher's lesson. The Library Sync dialog (1080 × 330, German 1220 × 330) with a row of each relation: Contactor project newer, Motor PC newer, Push button diverged (selected), Timer relay missing on this PC, Indicator lamp and the school frame the same. Then Decide Later, and the library dock cropped below its last row: the Part Library (School open, badges Linked, Declined, Diverged; the shipped libraries collapsed); the Item History of the Contactor (820 × 300) with Compare on revision 2; the Frame Library (the school frame linked, My frames, Built-in frames). |
| `assembly-editor`, `assembly-gizmo`, `assembly-shape-tree`, `assembly-interface`, `assembly-flow`, `assembly-simulate` | png | Building a barrier (scene `assembly-editor`; made with DocMediaGenerator at CircuitSimulator 59766a2): the car park barrier in an Assembly tab (1600 × 900) with the Shape Tree, Properties and the Flow panel; the gizmo on the selected arm (978 × 643); the Shape Tree (250 × 309); the interface in Properties with the inputs angle and open (360 × 695); the Flow panel (1600 × 380): angle → Map range → Arm rotation, open → Select with two Constant colours → Lamp fill colour; Simulate (1600 × 663) with the angle slider at 45 ° and open ticked. |
| `scene-tab`, `scene-signal-interface`, `scene-hover`, `scene-link-lines`, `scene-edge-port`, `scene-presentation` | png | Animate a barrier from the schematic and Visualisation (scene `scene-barrier`): the Barrier lesson example. The scene tab Gate with Barrier1 selected, the Project panel with Gate under Scenes, Properties with the input defaults and speed; the Signal interface panel while simulating (K1 left with on linked to scene:Gate/Barrier1.open, Barrier1 right with its links K1.on, R1.position, B1.switch and live values); the hover text of Barrier1 (ports open, speed, angle, isOpen and its three links); Show Links for Barrier1 with the sheet and the scene tab side by side (K1 green, R1 blue, a grey line to B1, the ends glow); the scene tab in its own window right of the main window with edge port ① on both edges; Presentation of Gate with the arm half open. |
| `logic-sheet`, `interface-split`, `workspace-split-tab`, `interface-pair` | png | PLC input to contactor (scene `domain-split`; made with DocMediaGenerator at CircuitSimulator 8c1045f plus the T-495 scene): a new project, Main with G1, S1, the digital input K1, the electrical side of the digital output K2 and the coil Q1; Main – Logic made by Place Other Side with the logic sides of K1 and K2, the TP pulse timer K3 and the numeric display P1. The Logic sheet with the Project panel and the Component Browser (1600 × 900); the split tab Main ▸ Main – Logic with K1 selected on the left and its partner outlined on the right, Properties shows K1 (1600 × 900); the same tab with the Logic half active and K3 selected (1600 × 900); the pair K1, its electrical side and its logic side with their cross-references, side by side (608 × 250). |
| `older-format-dialog` | png | The dialog for a project saved in an older format (scene `older-format-dialog`; from a copy of the format-3 test file v3-mixed-logic-contactor.csim; the folder in the text is replaced by C:\Lessons), with Migrate and Save and Only Load (402 × 216, German 412 × 216). |
| `ai-per-tab` | png | 1600 × 900. The AI Chat beside a part file's tab with that tab's own conversation (fake local server, no live model); chip Part / Symbol. |
| `exercise-teacher`, `exercise-student`, `exercise-grading` | png | Exercises (scenes in `ExerciseScenes.cpp`): a master of the latch exercise built from commands (F1 = wire break on the self-hold wire, two hints, checks for 5 points; task and hint texts in the pass's language). The teacher's master (1600 × 1000) on the Exercise tab with F1's red cross, the Exercise panel scrolled to show the title, the task, Student mode, the fault list and both hints; the student copy while simulating (1600 × 900): an orange mark on the self-hold wire, one hint shown, two measurements, the Measure tool's last reading 24 V DC at the black lead; the Summary sheet of `CircuitSimCli --grade` for two copies (5/5 pass, 1/5 fail with a hint), drawn from the grading result as a table with the sheet tabs Summary and Checks (852 × 110; English headers in both languages as the CLI writes them; Title, Simulated time (s) and Wall ms left out). |
| `scripts-api`, `scripts-macro` (scene `scripts-panel`), `tests-panel`, `settings-scripts`, `ribbon-tools-automation` | png | Scripts. (ported) |

## Simulation (all domains)

| Scene | Kind | Shows |
|---|---|---|
| `simulation-ribbon`, `simulation-flow`, `simulation-probe`, `simulation-tunable`, `simulation-scope` | png | (ported) |
| `simulate`, `scope` | gif | (ported animations) |
| `simulation-controls` | gif | Start, Pause, Single Step, Speed 0.25×, Run Until. |

## Electrical circuits

| Scene | Kind | Shows |
|---|---|---|
| `first-circuit-placed`, `first-circuit-wired`, `first-circuit-running`, `bind-tool` | png | (ported) |
| `place`, `wire`, `bind`, `stardelta`, `blocks`, `labels` | gif | (ported animations) |
| `stardelta-star`, `stardelta-delta`, `stardelta-protection-scope`, `phasors`, `protection-trip`, `ac-measurement` | png | (ported) |
| `parts-pushbutton-contacts`, `parts-linked-contacts`, `parts-lamp-colours`, `parts-new-parts`, `parts-protection` | png | (ported) |
| `subpart-chain` | png | Placing an overload relay: F2 placed, its 95-96 hanging at the mouse, status bar *Esc skips, right click ends*. |
| `subparts-properties` | png | Properties of an overload relay with the Subparts section (one placed with Go to, one not placed with Place). |
| `destruction` | gif | A 24 V lamp on 230 V: it overheats and is destroyed, then the reset. |
| `blocks-nested-example`, `blocks-breadcrumb`, `blocks-create-from-selection`, `blocks-parameters`, `blocks-split-view` | png | (ported) |
| `doc-sheet-frame`, `doc-contact-mirror`, `doc-sheet-properties`, `doc-device-properties`, `doc-renumber`, `doc-labels`, `doc-move-label`, `doc-net-highlight`, `export-dialog`, `export-reports-dialog`, `pdf-bom-page` | png | (ported) |

## Digital logic

| Scene | Kind | Shows |
|---|---|---|
| `logic-component-browser`, `logic-and-gate`, `logic-clock-scope`, `logic-numeric-displays`, `logic-x-z`, `logic-value-badge`, `logic-dark-legend`, `logic-traffic-scope`, `logic-bridges`, `logic-function-blocks` | png | (ported; the file names the old suite wrote) Since 0.12.0 the scenes that draw on a new project set its sheet to Logic first; `logic-bridges` shows the logic contactor in a split tab, the Electrical sheet Main left and Main – Logic right (1600 × 900). |
| `logic` | gif | (ported animation) |

## PLC

| Scene | Kind | Shows |
|---|---|---|
| `plc-hardware`, `plc-cpu-menu`, `plc-program-sheet`, `plc-symbol-table`, `plc-monitor`, `plc-forcing`, `plc-ribbon-simulation`, `plc-scope`, `plc-io-list` | png | PLC feature page, PLC overview and the tutorial Star-delta on a PLC (scenes `plc-hardware`, `plc-program-sheet`, `plc-simulation` and `plc-io-list` in `PlcScenes.cpp`, built on the example plc-stardelta.csim). The sheet Main zoomed on the PLC A1 (CPU, DI 8, DQ 4 relay) with the I/O labels and the wires to S0, S1, Q0, K1, K2, K3, H1 (1600 × 900); the CPU's context menu with New PLC Program highlighted and Symbol Table, cut out with a little of the sheet (432 × 504, German 480 × 504); the program sheet PLC A1 in edit mode with its five networks, the PLC ribbon on the Insert tab, the Component Browser scrolled to the Ladder section and Properties of the contact Start with the Operand completion open on `K` (K1_Line, K2_Star, K3_Delta) (1600 × 900); the Symbol table panel in edit mode with the eight symbols and their comments (1600 × 340; the comments are file data and stay English in German); PLC A1 while simulating in star (Q0 on, S1 pressed, 2 s in): networks A, B (up to the TON) and C conducting green, D dashed, the TON's ET badge, the Symbol table's Monitor column (1600 × 1000, wire-colour legend off); the same view with Stop `%I0.0` forced to 0 from the Symbol table (Force cell `F 0`, the F marker at the contact Stop, K1 dropped, *Forcing active* in the status bar) (1600 × 1000); the ribbon strip of the Simulation tab on PLC A1 with the group PLC: PLC RUN, PLC STOP (1600 × 156); the Scope with the lanes A1.%Q0.1 and A1.%Q0.2 over a 9 s window, star then delta without overlap (1600 × 192); the I/O list page of the PDF export cropped to its table (12 rows: %I0.0..%I0.7, %Q0.0..%Q0.3; 1516 × 323; a print page, the same in both themes). |

## GRAFCET and Structured Text

| Scene | Kind | Shows |
|---|---|---|
| `grafcet-chart`, `grafcet-ribbon`, `grafcet-monitor`, `grafcet-step-menu`, `grafcet-transition-menu`, `grafcet-scope` | png | PLC > GRAFCET, the tutorial A pedestrian crossing in GRAFCET and the PLC feature page (scenes `grafcet-chart` and `grafcet-simulation` in `GrafcetScenes.cpp`, built on the example plc-crossing.csim). The chart of the program sheet PLC A1 in edit mode, the sheet area x 4.25..85, y 7..77 at 16 px per grid unit, stitched from two view grabs (1292 × 1120): the OR divergence after X0, the AND bars of the car and the pedestrian branch, the night branch X7/X8, the jumps; the ribbon strip of the tab GRAFCET / ST: New GRAFCET Chart, Append Step (disabled, nothing selected), Initial Step, Step, Transition, Action, AND Bar, Jump, and the group ST with New ST Block (1600 × 156); the same chart area while simulating, 6.5 s after the request S1: X2 and X4 active with tokens and the badges 3.4 s / 2.4 s, their actions green, the transition 5s/X4 amber (1292 × 1120); the Operate menu of step 4 with Add A1.X4 to Scope highlighted and Add A1.X4.T to Scope, with the step and its badge (541 × 202); the Operate menu of the transition Request AND NOT Night: Force to 1 / to 0 and Add to Scope for A1.%I0.0 (Request) and A1.%I0.1 (Night), Force A1.%I0.1 to 1 highlighted (483 × 255); the Scope with the lanes A1.X2 and A1.X4 over a 14 s window, X4 (5 s) inside X2 (1600 × 220). |
| `st-editor`, `st-block`, `st-editor-monitor` | png | PLC > Structured Text (scenes `st-editor` and `st-simulation` in `GrafcetScenes.cpp`, built on the example plc-tank.csim). The ST editor panel on the block Tank in edit mode, header *Tank (A1)*, lines 16..51, with one error shown for the picture: line 21 reads `Sample1 := Raww;` (red dot at the line number, wavy line; the text is put back, nothing is applied) (1280 × 560); the block Tank on the sheet while simulating with its RUN badge and the first lines of its code, cut out with a margin (672 × 325); the ST editor while simulating with R1 at 15 % (the pump fills, State 1): lines 40..73 with their values, the lines of the CASE branches 0 and 2 grey, the hint line above the code (1280 × 560). The code and its comments are file data and stay English in German. |

## Future domains

Pneumatics, hydraulics and electronics get their scenes when their milestone is planned. Until then the roadmap
page uses no screenshots.
