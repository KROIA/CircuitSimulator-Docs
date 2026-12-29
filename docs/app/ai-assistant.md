---
title: "Working with the AI assistant"
description: "Turn on the optional AI assistant, choose a provider, ask about your project and let it build circuits that you accept or reject."
---

# Working with the AI assistant

Circuit Simulator has an optional AI assistant. You ask it about your project in a chat panel. In edit mode it can also build and change circuits. You always decide whether its changes stay.

The assistant is **off by default**. While it is off, Circuit Simulator makes no connection for it.

## 1. Choose a provider

1. Open **Settings → AI assistant** and tick **Enable the AI assistant**.
2. In the ribbon, open **Tools → AI → AI Settings** (German: *Werkzeuge → KI → KI-Einstellungen*).
3. Choose one of three providers:
   - **Ollama (local models)**: runs on your computer. Install [Ollama](https://ollama.com), then pull a model, for example `ollama pull qwen3`. Choose it in the **Model** list. Circuit Simulator asks Ollama for a large enough context (up to 65,536 tokens). If the model is too slow or does not load, set a smaller **Context limit** on the **Context** tab (at least about 16,000).
   - **Claude subscription (Claude Code login)**: install Claude Code, run `claude` once in a terminal and log in. No key is needed.
   - **OpenAI-compatible server**: LM Studio, llama.cpp, vLLM or a hosted service. Enter the address, the model and, if needed, the API key.
4. Click **Apply**.

**API keys** are stored encrypted for your Windows user in `QtLLM\credentials.json` in the settings folder. They are never stored in the settings file or in a project. The environment variable `OPENAI_API_KEY` wins over the stored key.

## 2. Read-only and edit mode

- **Read-only** (default, German *Nur lesen*): the assistant reads and explains the project, points at parts on the sheet and runs private simulations.
- **Edit Mode** (German *Bearbeitungsmodus*): it also places, connects and changes parts, adds sheets and can control your simulation.

Switch with the **Edit Mode** button in **Tools → AI**.

## 3. Ask a question

Open **AI Chat** (German *KI-Chat*). Ask, for example: *"Why does K1 not stay on after I release S2?"* The assistant reads the netlist and the check messages and answers. When it names a part, it can open the sheet and make the part pulse.

## 4. Let it build a circuit

1. Start a new project and switch to **Edit Mode**.
2. Ask: *"Create a motor self-holding circuit: motor 230 V AC, control 24 V DC."*
3. The assistant places the parts in current paths, connects them, runs the check and tests the circuit with a private simulation.
4. All its changes form one **AI edit** (German *KI-Änderung*). The **AI edit bar** above the sheets counts what was added, changed and removed. On the sheet, added parts are outlined in green, changed ones in blue, removed ones dashed.
5. Click **Show Changes** to visit each change, then **Accept** (*Übernehmen*) or **Reject** (*Verwerfen*).

Accept makes the whole AI edit one undo step. Reject puts the project back exactly as before.

While an AI edit is pending, you cannot edit, undo, simulate or open, close or save files. Accept or reject first.

![The AI edit bar with the overlay](../assets/media/light/ai-edit-bar.png)

## 5. When the assistant asks you

Before the assistant deletes something that was already there, starts a new project, or starts or stops your simulation, it asks: **Allow**, **Deny** or **Allow for This Conversation**. Things it added itself in the pending AI edit it may delete without asking.

## 6. Private simulation

The assistant tests a circuit on a copy of your project. It sets inputs at given times (seconds) and checks values. Your own simulation and undo history are not touched. You can keep working meanwhile.

## 7. Scripts

For repetitive work the assistant may write a short JavaScript script. A script that changes something is shown to you first (**Run** or **Decline**), unless an AI edit is already pending. A script's changes join the AI edit. A script stops when you cancel, clear the conversation, accept or reject the AI edit, or close the project.

## 8. Restore points and crashes

Before each AI edit, Circuit Simulator saves a restore point of your project. If Circuit Simulator crashes, the next start offers **Recover Projects**: the state **Before the AI change** or **With the AI's unaccepted changes**. After that you can send a bug report (**Help → Create Bug Report…**). You see every part of the report before it is sent.

## 9. Privacy: what is sent

With Ollama or a server on `localhost`, nothing leaves your computer. With Claude Code or another computer, Circuit Simulator asks once before the first message. Then it sends:

- your messages and the conversation so far;
- the built-in instructions, your additional instructions and the tool descriptions;
- tool results, which contain project data (tags, parts, parameters, nets, check messages, simulation results);
- the parts of a file in the project's folder that the assistant reads (see section 11), and a picture or PDF page you named in a message.

API keys and other files are never sent.

## 10. Hand a task to another tab

Each tab has its own conversation. Some work belongs to another editor, so the assistant can **hand over** a task to the right tab:

- a part, frame or library tab: the tab does the task and its answer comes back as one line, *Result from "…": …*;
- a **scene** (a new one or one of the project), an **assembly** of the project (a new one, an existing one or an assembly file) or the **PLC program sheet** of a CPU: the tab works on the task and then **reports back** (German *Bericht*). The app goes back to the first tab, its chat shows *Report from "…": …*, and the first tab goes on with its task.

Example: on the PLC program sheet of the pedestrian crossing you ask *"Make a scene with a road, a car light and a pedestrian light that follow the program."* The program sheet hands the scene to a new scene tab. The scene assistant draws the road, hands a custom pedestrian light to a new Assembly tab, places the parts when that tab reports back and links them to the PLC outputs. Then it reports to the program sheet.

The changes of all these tabs are part of the project's AI edit: you accept or reject them once. Each tab keeps its own **Allow for This Conversation**. To keep costs in check, a chain is short: a tab that got a task may hand on once more, a task never goes back to the tab that handed it, one request starts at most 6 hand-overs until you write again, and a handed task that uses more than 500,000 tokens is stopped. In **Read-only** mode the assistant can only hand a task to a tab or item that is already there.

In a scene tab the assistant also draws the scene's own shapes (a road, a floor, labels) and places and links scene parts.

## 11. Files of the project's folder

When the project is saved, the assistant can list and read the project files, libraries, assemblies, scenes and frames (`.csim`, `.cslib`, `.csasm`, `.csscene`, `.csframe`) in the project's folder and its subfolders. It only reads them. It refuses files outside the folder, paths through a link or junction to another folder, and files over 8 MB. To add a scene file to the project it uses **File → Add Scene File to Project...**, and you confirm it.
