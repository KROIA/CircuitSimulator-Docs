---
title: "Glossary"
description: "Short explanations of the electrical and app terms used in this documentation."
---

# Glossary

This page explains the terms used in this documentation and in the app. The terms are grouped by topic and sorted A to Z within each group.

Each entry also gives the German term. The German app and the German pages use exactly that word.

## Circuits and devices

BMK (device tag)
:   The identifier of a device, as in IEC 81346, for example `-Q1` or `-K1`. All functions of one device share it.
    *German:* Betriebsmittelkennzeichen (BMK)

Block
:   A subcircuit you draw once and place several times. The definition holds the shared content. Each placed instance keeps its own parameter values and its own state.
    *German:* Block

Contact mirror
:   The list of a coil's contacts below its symbol. It has one row per contact with sheet, column and terminals, for example `1.5 13-14`.
    *German:* Kontaktspiegel

Contact variant
:   The same pushbutton, switch or position switch with two to four contacts. You choose the variant in the Properties panel.
    *German:* Kontaktvariante

Cross-reference
:   The link between a coil and its contacts, or between page references with the same name. It is shown as `sheet.column`.
    *German:* Querverweis

Device
:   Everything that carries one tag. Its functions, such as the coil and the contacts, are separate symbols. You can place them anywhere, even on different sheets.
    *German:* Betriebsmittel

Linked contacts
:   Separate NO or NC contacts bound to a pushbutton or switch. They switch together with it.
    *German:* verknüpfte Kontakte

NO contact / NC contact
:   A normally open contact closes when it is operated. A normally closed contact opens when it is operated. In a PLC program, the same words name the Ladder contacts.
    *German:* Schliesser / Öffner

Part
:   One element from the library, such as a lamp, a contactor coil or a fuse. It brings its pins, parameters and symbol.
    *German:* Bauteil

Pin
:   A connection point of a part. Wires start and end on pins.
    *German:* Anschluss

Protection device
:   A part that switches off on a fault: circuit breaker, fuse, RCD, motor protection switch or thermal overload relay.
    *German:* Schutzgerät

Selector switch
:   A latching 0-I-II switch. Position I closes 13-14, position II closes 23-24.
    *German:* Wahlschalter

Subpart
:   A part that belongs to a main part, such as an auxiliary contact on a contactor. Placed subparts get the main part's tag and their terminal numbers.
    *German:* Unterbauteil

Terminal strip
:   The device that terminals belong to, for example `X1`. Its terminals are numbered `X1:1`, `X1:2` and so on.
    *German:* Klemmleiste

## Sheets and documents

Bill of materials (BOM)
:   The report that lists every device with its parts.
    *German:* Stückliste

Blueprint
:   A saved piece of schematic, or a whole page, that you can insert again. Inserting it gives the devices new tags.
    *German:* Vorlage

Electrical sheet / Logic sheet
:   Every sheet belongs to one domain and holds only that domain's content. The sheet's domain decides which editor and which ribbon you see.
    *German:* Elektrik-Blatt / Logik-Blatt

Frame
:   The drawing frame of a sheet with zones and a title block.
    *German:* Rahmen

Main level
:   The top level of a project, above all blocks.
    *German:* Hauptebene

Net label
:   A name on a wire. All points with the same name are connected, also on other sheets of the same level.
    *German:* Netzname

Page reference
:   A label that continues a wire on another sheet. It shows where the wire goes on.
    *German:* Unterbrechungspunkt

Potential
:   A label that names a supply line, for example `L1` or `0V`. All potentials with the same name are connected.
    *German:* Potenzial

Rail
:   A horizontal supply line on an electrical sheet, for example `L1` or `24V`. Current paths hang from it.
    *German:* Schiene

Sheet format
:   The paper size of a sheet, A0 to A4 in portrait or landscape, with frame and title block. A sheet can also have no format.
    *German:* Blattformat

Symbol editor
:   The editor in which you draw the symbol of your own part.
    *German:* Symboleditor

Title block
:   The box in the lower right corner of a frame with the project, sheet and revision data.
    *German:* Schriftfeld

Wire list
:   The report with one row per wire: from where to where.
    *German:* Verbindungsliste

## Simulation and measuring

Circuit check (ERC)
:   The electrical rule check. It reports errors, warnings and hints with a link to the place. An ERC finding never blocks the simulation.
    *German:* Schaltungsprüfung (ERC)

Lane
:   One signal row in the Scope: a bar for on and off, a band for states, or a curve for values.
    *German:* Spur

Measurement quantity
:   A value the app works out from the simulation: P, Q, S, cos φ, U or I of a part.
    *German:* Messgröße

Pause When
:   Conditions that pause a run in the step where they come true.
    *German:* Anhalten bei

Phasors
:   The panel that shows AC voltages and currents as arrows.
    *German:* Zeiger

Run Until
:   Runs at the set speed up to a time or a signal condition, then pauses.
    *German:* Ausführen bis

Scope
:   The panel that draws recorded signals over time as a timing diagram. Two cursors measure the time between two points.
    *German:* Oszilloskop

Signal
:   A named value of a part, device, pin or wire, for example `Q1.on` or a voltage. Signals feed the animation, the Scope and tests.
    *German:* Signal

Snapshot
:   A saved simulation state, taken while paused. When you restore it, the run repeats exactly. Snapshots end when the simulation stops and are not saved.
    *German:* Momentaufnahme

Stimulus file
:   A `*.stim.json` file with timed inputs and expected values. The command line and Replay read it.
    *German:* Stimulusdatei

Tunable parameter
:   A parameter you may change while the simulation runs, for example a source voltage or a motor load.
    *German:* im Lauf änderbarer Parameter

## Logic

Delta cycle
:   One round of the logic settle inside a simulation step. After too many rounds the app reports an oscillation.
    *German:* Delta-Zyklus

Interface pair
:   The two sides of one interface part, such as a digital input module: the electrical side on an electrical sheet and the logic side on a logic sheet. Both sides form one device with one tag.
    *German:* Schnittstellenpaar

Logic gate
:   AND, OR, XOR, NOT, NAND or NOR in the rectangular IEC form (`&`, `≥1`, `=1`, `1`).
    *German:* Logikgatter

Signal type
:   The type of a logic pin: `bit` (0 or 1), `int` (whole number) or `real` (decimal number). All pins on one logic net must have the same type.
    *German:* Signaltyp

X / Z
:   Two special logic values. X means undefined, for example when two outputs drive one net against each other. Z means no output drives the net; an input reads Z as 0.
    *German:* undefiniert / hochohmig

## PLC

Address / operand
:   What a program element reads or writes: `%I` input, `%Q` output, `%M` marker, for example `%I0.0` or `%IW64`. Outside the program you write `A1.%Q0.0` or `A1."Start"`.
    *German:* Adresse / Operand

CPU
:   The part that makes a device a PLC. It holds the symbol table and runs the program.
    *German:* CPU

Cold restart
:   The switch from STOP to RUN. Markers, timers, counters and edges start again from zero.
    *German:* Kaltstart

Feedback (FBD)
:   A loop of FBD boxes. The app cuts it at its first box: that input reads the value of the last scan.
    *German:* Rückführung

Force
:   To fix an input or an output to a value, no matter what the wiring or the program says. Markers cannot be forced.
    *German:* forcen (Forcen aufheben = unforce)

I/O list
:   The report with one row per module channel: address, symbol, terminal and the connected device.
    *German:* I/O-Liste

I/O module
:   An input or output module next to the CPU, such as DI 8 or DQ 8. It belongs to the CPU's device.
    *German:* I/O-Baugruppe

Ladder (LAD) / FBD
:   The two graphic program languages. Ladder draws contacts and coils between rails. FBD draws boxes with inputs and outputs.
    *German:* Kontaktplan (KOP) / Funktionsplan (FUP)

Marker
:   A `%M` memory bit or word of the CPU without a terminal.
    *German:* Merker

Monitor
:   The live view of a program sheet while the simulation runs: conducting elements are drawn solid, values appear next to the elements.
    *German:* Beobachten

Network
:   One connected group of program elements. The CPU runs the networks sheet by sheet, from top to bottom.
    *German:* Netzwerk

PLC rail
:   The vertical line on the left and on the right of a Ladder network.
    *German:* Stromschiene

Program sheet
:   A sheet that holds the program of one CPU.
    *German:* Programmblatt

RUN / STOP
:   The state of the CPU. In STOP, all outputs are 0, but the inputs are still read.
    *German:* RUN / STOP

Scan cycle / cycle time
:   The CPU reads the inputs, runs the program and writes the outputs, once per cycle time.
    *German:* SPS-Zyklus / Zykluszeit

Start address
:   The first address of an I/O module, for example 0 for the first DI 8.
    *German:* Anfangsadresse

Symbol table
:   The CPU's list of names for addresses, with type and comment.
    *German:* Symboltabelle

## GRAFCET and Structured Text

Action
:   The box beside a step that says what happens while the step is active. Its qualifier, such as N, S or R, says how.
    *German:* Aktion (Bestimmungszeichen = qualifier)

Alternative branch
:   A point where the sequence goes one of several ways, drawn without a bar.
    *German:* Alternativverzweigung

AND bar
:   The double bar that starts or joins parallel branches.
    *German:* Parallelbalken

Chart
:   One connected GRAFCET sequence of steps and transitions.
    *German:* Ablaufkette

Jump
:   An arrow to a target step, also on another program sheet of the same CPU.
    *German:* Sprung

Receptivity
:   The condition of a transition, for example `Start AND NOT Stop` or `5s/X3`.
    *German:* Weiterschaltbedingung

ST block
:   A block of Structured Text on a program sheet. You edit its code in the ST Editor panel.
    *German:* ST-Baustein

Step / initial step
:   A state of the sequence, drawn as a square. The initial step has a double square and is active after a cold restart.
    *German:* Schritt / Anfangsschritt

Step variable
:   `X3` is 1 while step 3 is active. `X3.T` is the time in seconds since the step became active.
    *German:* Schrittvariable

Structured Text (ST)
:   The IEC 61131-3 text language for PLC programs.
    *German:* Strukturierter Text (ST)

Transition
:   The bar between two steps. It clears when the step before it is active and its receptivity is true.
    *German:* Transition

## Visualisation

Anchor
:   A shape fixed to the canvas at its pivot. A chain of joints starts at an anchor.
    *German:* Anker

Assembly
:   A reusable drawing with shapes, inputs, outputs and a signal flow. You place it on a scene as a scene part.
    *German:* Baugruppe

Flow
:   The block diagram inside an assembly. It turns the inputs into shape movements and outputs.
    *German:* Signalfluss

Joint
:   A point on a shape that turns (revolute) or slides (slider), with a rest value and limits.
    *German:* Gelenk

Pivot
:   The point a shape turns and scales about.
    *German:* Drehpunkt

Presentation
:   A scene shown full screen, read-only. ++esc++ leaves it.
    *German:* Präsentation

Scene
:   A picture of the machine that moves with the circuit: a door, a barrier, a conveyor.
    *German:* Szene

Scene part
:   An assembly placed on a scene.
    *German:* Szenenteil

Shaft link
:   The links between a three-phase motor and a machine on a scene: the speed goes to the machine, the load goes back to the motor.
    *German:* Wellenverbindung

Signal interface
:   The panel in which you link signals. It has three columns: A shows the signals that come in, B the selected part, C the receivers. Drag a signal onto a slot to link it, or drop another signal on it to replace the link. **Open in Window** shows the panel as a pop-out.
    *German:* Signalschnittstelle (columns: Eingehende Signale, Dieses Bauteil, Empfänger)

Signal link
:   A link from a signal of the circuit to a scene input, or from a scene output to an action of a part. A scene output acts one step later.
    *German:* Signalverknüpfung

## Exercises

Build exercise / troubleshooting exercise
:   The two kinds of exercise. In a build exercise the students draw the circuit. In a troubleshooting exercise they find hidden faults in a finished, locked circuit.
    *German:* Aufbauübung / Fehlersuche

Check
:   The grading script of an exercise. It gives the points.
    *German:* Prüfung

Fault
:   A hidden defect in an exercise, such as a wire break or a welded pole. The drawing never shows it.
    *German:* Störung

Fault mark
:   A student's answer that an element is faulty, with the kind of fault.
    *German:* Markierung

Hint
:   A help text of an exercise. Each hint can cost points.
    *German:* Hinweis

Master
:   The teacher's exercise file with faults, checks and solution. Grading runs against it.
    *German:* Master

Student copy
:   The file that **Export for Students** writes. Students open and solve it.
    *German:* Fassung für Lernende

Teacher / student
:   The two roles of an exercise. The master opens as teacher, a student copy as student.
    *German:* Lehrperson / Lernende

Tampered
:   A grading result with 0 points: the student copy does not match the master any more.
    *German:* Manipuliert

## AI assistant

AI edit
:   All changes the AI makes, held together until you accept or reject them. Accept makes one undo step of them.
    *German:* KI-Änderung

Consent
:   The question before the AI deletes something, creates a project or starts or stops the simulation.
    *German:* Zustimmung

Hand-over
:   One tab's chat gives a task to another editor tab, for example to a scene tab. The other tab reports back when it is done.
    *German:* Übergabe

Project folder files
:   The AI may read, but never change, the project files in the saved project's folder and its subfolders.
    *German:* Dateien im Projektordner

Prompt
:   What you write to the AI in the chat.
    *German:* Prompt

Restore point
:   A copy of the project as it was before an AI edit. You find it under Recover Projects.
    *German:* Wiederherstellungspunkt

## Libraries and licenses

Diverged
:   The library copy and the project copy were both changed since they were last equal.
    *German:* Auseinanderentwickelt

Item history
:   The earlier revisions of a library item. You can restore one as a new revision.
    *German:* Elementverlauf

Library sync
:   The check that compares a project's parts with your libraries and offers the newer one.
    *German:* Bibliotheksabgleich

License
:   The file or product key that unlocks the licensed features on this computer.
    *German:* Lizenz

Licensed feature
:   A part of the app that needs a license to edit: AI, Visualisation, PLC and Education. Electrical and Logic are free.
    *German:* lizenzierte Funktion

Licensee
:   The person or organization a license is issued to.
    *German:* Lizenznehmer

Seat
:   One computer activated with a product key. **Release this PC** frees the seat for another computer.
    *German:* Arbeitsplatz

View-only
:   A project that uses a feature you have no license for. You can view, search, export and save it, but not edit it.
    *German:* nur zur Ansicht

## Working in the app

Command
:   A named action of the app, for example `edit.rotate`. Menus, shortcuts, scripts, tests, the AI and the command line all use the same commands.
    *German:* Befehl

Command Palette
:   The search box for all commands, opened with ++ctrl+shift+p++.
    *German:* Befehlspalette

Own window
:   An editor tab moved into a window of its own, without ribbon or menu bar.
    *German:* eigenes Fenster

Panel
:   A window area at the edge of the main window, such as Properties, Messages or the Scope. You can dock it, hide it or open it as a pop-out.
    *German:* Panel

Pop-out
:   A panel in its own window.
    *German:* Pop-out

Ribbon
:   The bar of tabs and buttons at the top of the window. It changes with the editor of the active tab.
    *German:* Menüband

Second View
:   A second view of the same sheet in a new tab group, so you see two places at once.
    *German:* Zweite Ansicht

Tab
:   One open sheet, scene, part or other document in the middle of the window.
    *German:* Tab

Tab group
:   One row of tabs in the middle of the window. **Split Right** and **Split Down** move the current tab into a new group.
    *German:* Gruppe

## Related pages

- [Commands](commands.md)
- [Signals and measurements](signals-and-measurements.md)
- [Keyboard shortcuts](shortcuts.md)
