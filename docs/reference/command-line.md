---
title: "Command line"
description: "Run scripts and tests, grade projects and export files with the CircuitSimCli program."
---

# Command line

`CircuitSimCli` is Circuit Simulator without the window. Use it when you want the same job done many times, for example in a batch file: simulate a project and check the results, export the drawings, run the tests, or grade a whole class.

`CircuitSimCli.exe` sits in the program folder, next to `CircuitSim.exe`. Open a command prompt in that folder, or give the full path.

It never changes the project file. Scripts and tests run on a private copy.

## One call per job

Each call does one job. The first switch in this list that is present decides which job runs:

1. `--migrate`: bring older files up to the current format.
2. `--grade`: grade student submissions.
3. `--script`: run a script.
4. `--test`: run tests.
5. `--sheets`: list the sheets.
6. `--netlist`: print the netlist.
7. `--export-report`, `--export-pdf`, `--export-svg`, `--export-png`: export.
8. Without these: simulate the project.

## Simulate a project

```
CircuitSimCli --project latch.csim --stimuli latch.stim.json --time 5 --signals K1.output,M1.on
```

| Switch | What it does |
|---|---|
| `--project <file>` | the project to open. A shipped example is `:/examples/<name>.csim`, e.g. `:/examples/latch.csim` |
| `--stimuli <file>` | a stimulus file: inputs at given times and the values to expect (see below) |
| `--time <s>` | run at least this long, in seconds. The run always reaches the last stimulus and the last expectation |
| `--signals <a,b,...>` | signals printed at the end, as `signal <name> <value>`. The names are written as in [Signals and measurements](signals-and-measurements.md) |
| `--trace <file.csv>` | writes the recorded values of the `--signals` over the whole run: a time column and one column per signal, a row at every change |
| `--export-timing <file.svg \| file.png>` | draws the timing diagram of the `--signals` over the whole run, one lane per signal |

Potentials (`Q1.13`) and pin currents (`Q1.13.i`) are recorded only when you name them in `--signals` together with `--trace` or `--export-timing`.

### The stimulus file

A stimulus file (`*.stim.json`) has two lists. **stimuli** are the inputs, in the order given. **expectations** are the values to check; they are checked in time order.

```json
{
    "stimuli": [
        { "time": 0.1,  "target": "S2.switchManual", "kind": "set", "value": true },
        { "time": 0.15, "target": "S2.switchManual", "kind": "set", "value": false }
    ],
    "expectations": [
        { "time": 0.2, "signal": "K1.output", "value": true },
        { "time": 1.0, "signal": "T1.progress", "value": 0.29, "tolerance": 0.001 }
    ]
}
```

A stimulus has `time` (in s), `target` and `kind`:

| kind | What it does | Other fields |
|---|---|---|
| `set` (the default) | sets a switch or button | `value`: true or false |
| `toggle` | switches it to the other state | – |
| `analog` | sets an analog input | `value`: a number |
| `adjust` | turns an analog input by steps | `steps`: a number |
| `parameter` | changes a parameter of a part while it runs | `key`, `value` |
| `force` | forces a PLC input or output, e.g. `A1.%I0.0` or `A1."Start"` | `value`: true / false, or a number for a word |
| `unforce` | ends the force of one operand, or of every operand with the CPU alone (`A1`) | – |
| `runStop` | switches a PLC CPU, e.g. `A1` | `value`: true for RUN, false for STOP |

Markers (`%M`) cannot be forced.

An expectation has `time` (in s), `signal`, `value` and, for numbers, `tolerance` (default 0).

### What it prints

```
expect 0.200 K1.output true: pass
expect 1.000 T1.progress 0.29: pass
time 5.000
signal K1.output false
signal M1.on false
result pass
```

- `expect <time> <signal> <value>: pass`, or `: FAIL got <value>` with what it found.
- `time <s>`: the time the run reached.
- `signal <name> <value>` for each of the `--signals`.
- `trace <n> signals <rows> rows <file>` and `timing <lanes> lanes <file>` for the written files.
- The findings of the project (errors and warnings), one per line.
- `result pass` or `result fail`.

## Export drawings and reports

```
CircuitSimCli --project latch.csim --export-pdf latch.pdf
CircuitSimCli --project latch.csim --export-report bom bom.csv
```

| Switch | What it does |
|---|---|
| `--export-pdf <file.pdf>` | every sheet into one PDF |
| `--export-svg <file.svg>`, `--export-png <file.png>` | every sheet as SVG or PNG; several sheets give one file per sheet |
| `--reports`, `--no-reports` | with or without the pages of the bill of materials and the wire list at the end (default: with) |
| `--export-report <kind> <file.csv \| file.xlsx>` | a report as a table. `bom` is the bill of materials, `wireList` the wire list, `plcio` the I/O list. `all` writes them all into one Excel workbook (`.xlsx` only) |

It prints `export <kind> <pages> pages <files>` or `report <kind> <rows> rows <file>`, then `result pass` or `result fail`.

## Netlist and sheets

- `--netlist [<file.txt | file.json>]` prints the netlist of the top level. With a file, it writes it there; `.json` gives JSON, any other name the text. [Netlist format](netlist-format.md) explains both.
- `--sheets <file>` lists every sheet of every block with its domain (electrical, logic, ...), as the file opens.

## Run a script

```
CircuitSimCli --project latch.csim --script list-devices.js
```

| Switch | What it does |
|---|---|
| `--script <file.js>` | runs the script on a private copy of the project. Without `--project`, it starts with a new, empty project |
| `--allow-files` | the script may save and export files. Without it, the files group is off |
| `--timeout <s>` | the longest real time the script may run, in seconds. Default 60; 0 means no limit |

It prints the script's output and `result pass` or `result fail`. [Script API](script-api.md) lists what a script can call.

## Run tests

```
CircuitSimCli --project latch.csim --test latch.test.js
CircuitSimCli --project latch.csim --test all
```

`--test` takes one of these:

- a test file (`.test.js`);
- the name of a test saved in the project;
- `all`: every test saved in the project. Each one starts with a line `test <name>`;
- `exercise`: the checks of the project's exercise against its own answer. Use it on a student's copy.

`--timeout <s>` works as for scripts. It prints one line per check (`...: pass` or `...: FAIL ...`), `hints <n> cost <c>` when hints were used, `points <got>/<max>`, and `result pass` or `result fail`. [Test scripts](../app/test-scripts.md) shows how to write tests.

## Grade submissions

```
CircuitSimCli --grade latch-master.csim --submissions hand-in --report grades.xlsx
```

| Switch | What it does |
|---|---|
| `--grade <test.js \| master.csim>` | what to grade with: a test script, or the master of an exercise |
| `--submissions <folder \| pattern>` | the `.csim` files of a folder, or a pattern such as `hand-in/*.csim` |
| `--report <file.xlsx \| file.csv>` | the report. Excel has the sheets **Summary** and **Checks**; CSV has the summary |
| `--report-checks <file.csv>` | also writes the checks table as CSV |
| `--timeout <s>` | the time limit for each submission |
| `--isolate` | grades each submission in its own process, so a crash costs only that submission |

Each submission is graded on its own. A file that does not open, a script error or a timeout scores 0, with the reason. With a master, a copy of another exercise is an error, and a copy whose locked content was changed scores 0 as `tampered`. It prints `grade <file> <points>/<max> <status>` per submission (`pass`, `fail`, `error` or `tampered`), then `graded <n> submissions <report>`. [Grading student solutions](../app/grading-student-solutions.md) explains the report.

## Migrate older files

```
CircuitSimCli --migrate old.csim new.csim
CircuitSimCli --migrate hand-in new-format
```

`--migrate <in> <out>` reads a file and writes it in the current format. Mixed sheets of an older file are split by domain. A folder or a pattern (`hand-in/*.csim`) writes into the `<out>` folder. Writing over the input keeps the old file as `.bak`.

It prints `migrate <in> <out> format <n> <k> split` per file, a `split` line for each new sheet, then `migrated <files> files <sheets> split`.

## Other switches

- `--version` prints the version.
- `--help` prints the list of switches.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | the job passed. For `--grade`: the report was written, whatever the points |
| 1 | the job failed: a check or expectation failed, a file did not open or could not be written, or a switch was wrong |

With `--netlist` and no file, the output is the netlist alone, without a `result` line; the code is 0.

## License

The command line uses the license of this computer, as the app does.

## Related pages

- [Automation with scripts](../app/automation-with-scripts.md)
- [Test scripts](../app/test-scripts.md)
- [Signals and measurements](signals-and-measurements.md)
