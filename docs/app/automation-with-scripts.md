---
title: "Automation with scripts"
description: "Automate repeated work with macros in the Scripts panel and run any command by name."
---

# Automation with scripts

Some work is the same every time: renaming many parts, setting one value on every lamp, checking a list of devices. A **script** does it for you. It is a short program in JavaScript that calls the same commands as the ribbon. This page shows the **Scripts** panel, a first script on a shipped example, and how to run a script on the command line.

To run a single command without a script, use the **Command Palette** (see the end of this page).

## Open the Scripts panel

Click **Scripts** on the **Tools** ribbon tab, in the group **Automation**. The **Scripts** panel opens at the bottom.

<figure markdown="span">
  ![The Tools ribbon tab with the group Automation: Scripts, Tests and Run All Tests](../assets/media/light/ribbon-tools-automation.png){ width="800" }
</figure>

The panel has:

- the editor, where you type the script;
- **Arguments (JSON):** for values you hand to the script;
- the tabs **Output** (what the script writes), **Calls** (the commands it called) and **API** (all commands with their arguments);
- the list **Methods a script can call:** on the right. A double-click inserts a method into the script;
- the buttons **Check**, **Run**, **Dry run**, **Debug**, **Step**, **Next call**, **Continue** and **Stop** at the bottom;
- **Open...**, **Save** and **Save As...** at the top, for script files (`.js`).

<figure markdown="span">
  ![The Scripts panel with a script that colours every indicator red, its output and the list of methods a script can call](../assets/media/light/scripts-macro.png){ width="800" }
</figure>

## Your first script

This script lists the devices of the latch example with their part names.

1. Open **File › Open Example › Getting started › Latch (start here)**.
2. Open the **Scripts** panel.
3. Type this script into the editor:

    ```js
    // List every part that has a device tag.
    const parts = query.parts();
    for (const part of parts)
        if (part.tag)
            log(part.tag + '  ' + part.name);
    ```

4. Click **Check**. It finds typing mistakes and unknown methods without running the script.
5. Click **Run**. The **Output** tab shows one line per part, for example `S2  Pushbutton NO` or `K1  Contactor / relay coil`. `part.name` is always the English name of the part. A device with several parts, such as K1 with its coil and its aux contacts, shows once per part.

`log()` writes a line to **Output**. `print()` and `console.log()` do the same.

### What happens when a script runs

- **Run** changes the project. All changes of one run are **one undo step**: ++ctrl+z++ takes the whole run back.
- **Dry run** runs the script, but methods that change something are only recorded, not called. The **Calls** tab shows what the script would do. Use it to try a script first.
- **Debug** stops before the first line. **Step** runs one line, **Next call** runs on to the next method call, **Continue** runs on to the next breakpoint, **Stop** ends the run.
- When a command fails, the script stops and **Output** says why.

### What a script can do

Each command of the app is a method named by its id, for example `query.parts()` or `sim.input()`. The methods fall into four groups: **read** (only reads), **edit** (changes the project), **sim** (the simulation) and **files** (saves and exports); see [Script API](../reference/script-api.md#method-groups). The **API** tab lists them all with their arguments. A script in the **Scripts** panel cannot run tests, open dialogs or open the help.

Which methods scripts may use is set on the **Methods** tab of **Tools › Settings**, page **General › Scripts**. The tab lists the methods by group, each with its own switch. This page is in English also in the German interface.

## Run a script on the command line

`CircuitSimCli` runs a script without opening the window, for example in a batch job:

```text
CircuitSimCli --project latch.csim --script list-devices.js
```

- The script works on a private copy of the project. The file on disk does not change.
- The console shows what the script writes with `log()`, then `result pass` or `result fail`.
- Commands that read or write files are off. Add `--allow-files` to allow them.
- A script stops after 60 s. `--timeout <s>` sets another limit; `--timeout 0` means no limit.

See [Command line](../reference/command-line.md) for all options.

## Run a command by name: the Command Palette

The **Command Palette** finds any command by its name, so you don't have to look for its button.

1. Press ++ctrl+shift+p++, or click **Command Palette** on the **Home** tab, in the group **Find**.
2. Type a part of the name, for example `test`.
3. Choose the command with the arrow keys and press ++enter++.

<figure markdown="span">
  ![The Command Palette with the text test: the commands Tests, Run Test, Run All Tests and others](../assets/media/light/command-palette.png){ width="800" }
</figure>

## If something goes wrong

| Message or symptom | What it means | What to do |
|---|---|---|
| **Check** reports an error | The script has a typing mistake, or calls a method that does not exist. | Fix the line it names. Look the method up in **Methods a script can call:** or the **API** tab. |
| The script stops with a command's message | A command refused its arguments, for example a tag that does not exist. | Read the message in **Output**; fix the argument. |
| A method is missing from the list | Scripts may not use it. | Check the **Methods** tab of **Tools › Settings**, page **General › Scripts**. |
| On the command line: a file command is refused | File access is off by default. | Add `--allow-files`. |
| On the command line: the script is stopped | It ran longer than 60 s. | Add `--timeout <s>` with a larger value. |

## Related pages

- [Test scripts](test-scripts.md): scripts that operate a circuit and check its behaviour.
- [Script API](../reference/script-api.md): all methods and their arguments.
- [Command line](../reference/command-line.md): all options of `CircuitSimCli`.
