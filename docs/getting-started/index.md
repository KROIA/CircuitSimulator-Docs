---
title: "Getting started"
description: "Install Circuit Simulator on Windows, start it for the first time and find your way to a first running circuit."
---

# Getting started

!!! note "About this version"
    These pages describe Circuit Simulator 0.23. The download may still be an older version. Some functions described here then arrive with the next release.

This section takes you from the download to a first running circuit. You need a Windows PC (Windows 10 or 11, 64 bit). Electrical and logic circuits are free; you don't need a license for them.

## Install Circuit Simulator

1. Download the Setup: [Download for Windows (@@LATEST_VERSION@@)](@@DOWNLOAD_URL@@). The file is called `CircuitSim-Setup-<version>.exe`.
2. Run the Setup. It installs Circuit Simulator for you alone in `%LOCALAPPDATA%\Programs\CircuitSimulator\`. An administrator can choose to install it for all users in `Program Files` instead.
3. On the page **Data folder**, choose where your projects and the example projects go. The default is `Documents\CircuitSimulator\`. The **Open** and **Save** dialogs start there, and Circuit Simulator copies the example projects into its subfolder `Examples\`.
4. Choose whether `.csim` project files open with Circuit Simulator, and whether you want a desktop icon. Then finish the Setup.

A newer Setup updates an installed Circuit Simulator in place. The uninstaller (Windows **Settings › Apps**) removes the program and keeps your data folder with your projects.

## Start it for the first time

When Circuit Simulator starts without a project, the **start page** fills the window:

![The start page: Start, Recent, Exercises and Help on the left, the examples by topic on the right](../assets/media/light/start-page.png)

- **New Electrical Project**, **New Logic Project** and **New PLC Project** start an empty project.
- **Open...** and the list of recent files open your own projects.
- The examples on the right are sorted by topic. **Latch (start here)** comes first: a small control circuit you can run right away.
- **Open Exercise...** opens an exercise file from your teacher; **New Exercise** starts one for your students.
- **Getting Started** shows the built-in guide *Your first circuit*. It works without the internet.

Circuit Simulator asks nothing about a license at the start. The AI assistant, PLC, scenes and assemblies, and building exercises need a free license file (**Help › License...**). Everything else needs none.

!!! tip "Help is one key away"
    ++f1++ opens the help for the editor you work in, with a link to the matching page of this site.

## Where to go next

1. [Your first circuit](first-circuit.md): draw, bind and run a self-holding circuit, step by step.
2. [A tour of the window](tour.md): what the menus, the ribbon and the panels are for.
3. [Drawing and editing wires](../app/drawing.md): place parts, draw wires, move and change them.
4. [Examples and saving](examples-and-saving.md): open the examples and save your own projects.

## Related pages

- [Updates](updates.md): how Circuit Simulator tells you about a new version.
- [Features](../features/index.md): what is free and what needs a license.
