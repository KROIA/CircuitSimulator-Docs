---
title: "Circuit Simulator"
description: "Draw an electrical control circuit, a logic circuit or a PLC program, then switch it on and operate it live: what Circuit Simulator does, who it is for and where to start."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# Circuit Simulator

<p class="hero-tagline">Draw it. Switch it on. Watch it work.</p>

Draw a schematic, press ++space++ and your circuit comes alive. Push the start button and the contactor pulls in, the motor runs and the lamp lights up. Wire it wrong and the fuse tells you. No sparks, no smoke, no ruined components.

For apprentices and students who learn control circuits, teachers who show and grade them, and technicians who try an idea before they wire the cabinet.

<div class="domain-chips" markdown>
[:material-flash: Electrical circuits](electrical/index.md){ .domain-chip }
[:material-gate-and: Digital logic](logic/index.md){ .domain-chip }
[:material-cog-transfer-outline: PLC](plc/index.md){ .domain-chip }
[:material-weather-windy: Pneumatics](roadmap.md){ .domain-chip .is-planned title="Paused – no version planned yet" }
[:material-water-pump: Hydraulics](roadmap.md){ .domain-chip .is-planned title="Paused – no version planned yet" }
[:material-chip: Electronics](roadmap.md){ .domain-chip .is-planned title="Paused – no version planned yet" }
</div>

<div class="download-buttons" markdown>

[:material-download: Download for Windows<small class="download-version">@@LATEST_VERSION@@</small>](@@DOWNLOAD_URL@@){ .md-button .md-button--primary .download-button }
[:material-rocket-launch: Get started](getting-started/index.md){ .md-button }
[![Buy Me a Coffee](assets/images/shared/buy-me-a-coffee.png){ .coffee-banner .no-zoom }](https://buymeacoffee.com/alexkrieg)

</div>

</div>

!!! note "About this version"
    These pages describe Circuit Simulator 0.23. The download may still be an older version. Some functions described here then arrive with the next release.

<figure markdown="span">
  ![A star-delta starter in Circuit Simulator while it runs: the wires coloured by potential, current flowing, the motor turning](assets/media/light/home-hero.png){ .hero width="800" }
</figure>

## See it in action

=== ":material-pencil-ruler: Draw"

    <figure markdown="span">
      ![From an empty sheet: a push button, a contactor and a lamp are placed and wired, the simulation starts and pressing the button lights the lamp](assets/media/light/home-demo.gif){ width="800" }
    </figure>

    Pick a part, drop it, drag a wire. Wires follow when you move a part, and the bind tool connects pins in one click. [Learn to draw :octicons-arrow-right-24:](app/drawing.md)

=== ":material-play-circle-outline: Simulate"

    <figure markdown="span">
      ![A star-delta starter switches from star to delta while it runs](assets/media/light/stardelta.gif){ width="800" }
    </figure>

    Operate buttons and switches with the mouse while the circuit runs. Pause it, step through it, record a timing diagram. [Run a simulation :octicons-arrow-right-24:](app/running-a-simulation.md)

=== ":material-gate-and: Digital logic"

    <figure markdown="span">
      ![The traffic-light logic example running, with its three outputs drawn in the scope](assets/media/light/home-logic.gif){ width="800" }
    </figure>

    Gates, timers, counters and IEC function blocks on their own sheets, joined to your control circuit by interface parts. [Explore digital logic :octicons-arrow-right-24:](logic/index.md)

=== ":material-cog-transfer-outline: PLC"

    <figure markdown="span">
      ![The program sheet of the example Star-delta on a PLC while the motor runs in star: the conducting contacts and coils are green, the timer shows its elapsed time](assets/media/light/plc-monitor.png){ width="800" }
    </figure>

    Place a PLC with its I/O modules, write the program in Ladder, FBD, GRAFCET or Structured Text, and watch it run. Force inputs and outputs while it runs. [Meet the PLC :octicons-arrow-right-24:](features/plc.md)

=== ":material-movie-open-outline: Scenes"

    <figure markdown="span">
      ![The barrier scene in presentation: the barrier arm half open, moved by the circuit](assets/media/light/scene-presentation.png){ width="800" }
    </figure>

    Draw the machine that your circuit controls, link its moving parts to the circuit's signals, and the barrier opens when the contactor pulls in. Show it full screen in class. [See the visualisation :octicons-arrow-right-24:](features/visualisation.md)

=== ":material-school-outline: Exercises"

    <figure markdown="span">
      ![A student copy of the latch exercise while it runs: a measurement at the lead, a marked wire and the Exercise panel with the task, one hint and the measurements](assets/media/light/exercise-student.png){ width="800" }
    </figure>

    Hide faults in a circuit and let the students find them with the meter, or let them build a circuit to a task. Grade the whole class in one go. [Make an exercise :octicons-arrow-right-24:](app/exercises.md)

=== ":material-robot-outline: AI assistant"

    <figure markdown="span">
      ![The AI assistant builds a self-holding contactor circuit from a prompt; the change is previewed, accepted and the circuit runs](assets/media/light/home-ai.gif){ width="800" }
    </figure>

    Ask about your project or let the assistant build a circuit. You see every change first and decide whether it stays. It is off by default, needs a free license file, and works with local models too. [Meet the assistant :octicons-arrow-right-24:](app/ai-assistant.md)

=== ":material-file-document-multiple-outline: Document"

    <figure markdown="span">
      ![A project page on A3 with the frame, the title block, a contact mirror and cross-references](assets/media/light/home-documentation.png){ width="800" }
    </figure>

    Frames, title blocks, device tags, cross-references, a parts list and a wire list, as a PDF. [Document a project :octicons-arrow-right-24:](app/documenting-a-project.md)

## Built for learning and for real work

<div class="feature-row" markdown>
<div class="feature-text" markdown>

### Operate it live

Click a push button and hold it. Watch the contactor pull in and its contacts change. Wire colours show each potential, moving dots show the current. Measure any wire for its voltage and current.

[Running a simulation :octicons-arrow-right-24:](app/running-a-simulation.md)

</div>
<figure class="feature-media" markdown="span">
  ![A running control circuit: energised wires in colour, current flow dots, a lamp lit](assets/media/light/simulation-flow.png){ width="600" }
</figure>
</div>

<div class="feature-row feature-row--flip" markdown>
<div class="feature-text" markdown>

### Things break, like in real life

Fuses blow, breakers and overload relays trip, an RCD sees the fault current. Put a 24 V lamp on 230 V and it burns out. Find the fault, fix it, reset.

[Protection devices :octicons-arrow-right-24:](electrical/protection-devices.md) · [Overload and damage :octicons-arrow-right-24:](electrical/damage.md)

</div>
<figure class="feature-media" markdown="span">
  ![A running circuit in which a protection device has tripped](assets/media/light/protection-trip.png){ width="600" }
</figure>
</div>

<div class="feature-row" markdown>
<div class="feature-text" markdown>

### Watch the machine move

Put a barrier, a door or a conveyor on a scene and link it to the circuit. While the circuit runs, the machine moves, and its end switches act back on the circuit. Lines show which signal drives which part.

[Visualisation :octicons-arrow-right-24:](features/visualisation.md) · [Animate a barrier :octicons-arrow-right-24:](app/animate-barrier.md)

</div>
<figure class="feature-media" markdown="span">
  ![Show Links for the barrier: lines from K1 and R1 to the barrier and from the barrier to the position switch B1](assets/media/light/scene-link-lines.png){ width="600" }
</figure>
</div>

<div class="feature-row feature-row--flip" markdown>
<div class="feature-text" markdown>

### Exercises and grading

As a teacher, you build an exercise from a circuit: hide faults, add hints, checks and a sample solution. Export a copy for the students. They find the faults or build the circuit, and submit. **Grade Submissions...** grades all copies at once. Test scripts check a circuit automatically, in the app or on the command line.

[Exercises :octicons-arrow-right-24:](app/exercises.md) · [Test scripts :octicons-arrow-right-24:](app/test-scripts.md) · [Grading :octicons-arrow-right-24:](app/grading-student-solutions.md)

</div>
<figure class="feature-media" markdown="span">
  ![The teacher's master of the latch exercise: the Exercise tab, a fault marker on a wire, and the Exercise panel with the task, the faults and two hints](assets/media/light/exercise-teacher.png){ width="600" }
</figure>
</div>

<div class="feature-row" markdown>
<div class="feature-text" markdown>

### Make it your own

Draw new parts in the symbol editor, with pins and animation rules, and simulate them right away. Design your own frame and title block. Save a piece of a schematic as a blueprint and reuse it.

[Creating custom parts :octicons-arrow-right-24:](app/custom-parts.md) · [Custom page frames :octicons-arrow-right-24:](app/page-frames.md)

</div>
<figure class="feature-media" markdown="span">
  ![The symbol editor with a part being drawn: its shapes, pins and animation rules](assets/media/light/symbol-editor.png){ width="600" }
</figure>
</div>

## One simulator, many domains

Each domain has its own parts and its own section in this documentation. Everything else, from drawing to scripts, works the same in all of them.

<div class="grid" markdown>

<div class="card domain-card" markdown>
:material-flash:{ .lg } **[Electrical circuits](electrical/index.md)** <span class="status-badge">Available</span>

AC and DC control circuits: contactors, motors, timers, protection and measurement.
</div>

<div class="card domain-card" markdown>
:material-gate-and:{ .lg } **[Digital logic](logic/index.md)** <span class="status-badge">Available</span>

Gates, flip-flops, counters, timers and IEC 61131-3 function blocks.
</div>

<div class="card domain-card" markdown>
:material-cog-transfer-outline:{ .lg } **[PLC](plc/index.md)** <span class="status-badge">Available</span>

A PLC CPU with I/O modules, programmed in Ladder, FBD, GRAFCET or Structured Text, with monitoring and forcing.
</div>

<div class="card domain-card is-planned" markdown>
:material-weather-windy:{ .lg } **[Pneumatics](roadmap.md)** <span class="status-badge">Paused</span>

ISO 1219 valves and cylinders, displacement-step diagrams, electro-pneumatics. No version planned yet.
</div>

<div class="card domain-card is-planned" markdown>
:material-water-pump:{ .lg } **[Hydraulics](roadmap.md)** <span class="status-badge">Paused</span>

Pumps, valves, cylinders and motors on the same engine as pneumatics. No version planned yet.
</div>

<div class="card domain-card is-planned" markdown>
:material-chip:{ .lg } **[Electronics](roadmap.md)** <span class="status-badge">Paused</span>

Semiconductors and analogue circuits with transient analysis. No version planned yet.
</div>

</div>

## Find your way

<div class="grid cards" markdown>

-   :material-rocket-launch:{ .lg .middle } **I'm new**

    ---

    Install the app and build your first circuit in ten minutes.

    [:octicons-arrow-right-24: Getting started](getting-started/index.md)

-   :material-school:{ .lg .middle } **I want to learn the app**

    ---

    Navigation, projects, libraries, your own parts, simulation, scenes, exercises, AI and scripts.

    [:octicons-arrow-right-24: Using the app](app/index.md)

-   :material-book-open-variant:{ .lg .middle } **I need to look something up**

    ---

    Commands, shortcuts, signals, the script API and the AI tools.

    [:octicons-arrow-right-24: Reference](reference/index.md)

</div>

<p class="hero-meta">Windows 10 or 11, 64-bit · Electrical circuits and digital logic need no license · The AI assistant, PLC programs, scenes and assemblies, and building exercises need a free license file · English and German</p>
