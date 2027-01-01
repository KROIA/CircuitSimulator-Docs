---
title: "Script API"
description: "The objects and functions you can use in macros and test scripts."
---

# Script API

Scripts are written in JavaScript. A script can call every command of the app that a script may use, plus a few helpers for tests. This page lists how to call them and what they return.

For a first script, see [Automation with scripts](../app/automation-with-scripts.md). For a first test, see [Test scripts](../app/test-scripts.md).

## Calling a command

Every command is a method with the command's id as its name. It takes **one object** with the arguments:

```js
edit.setTag({ device: "K1", tag: "K2" });
sim.input({ target: "S1.switchManual", value: true });
const parts = query.parts();
```

- Arguments you leave out get their default value.
- The **API** tab of the **Scripts** panel lists every method with its arguments. [Commands](commands.md) lists the commands by area.
- Parts, pins, nets and signals are named as in [Signals and measurements](signals-and-measurements.md).

### What a method returns

| The command returns | The script gets |
|---|---|
| true / false, a number, a text | the same |
| a list or a record | a JavaScript array or object |
| a point | `[x, y]` |
| an id | its text |
| nothing | `null` |

### When a command fails

A failed command throws an error. Its text is the message of the command, for example an unknown tag. The script stops at that line, unless you catch the error:

```js
try {
    edit.setTag({ device: "K99", tag: "K9" });
} catch (e) {
    log("Could not set the tag: " + e);
}
```

### Writing output

`log(text)` writes a line to the output. `print()` and `console.log()` do the same.

## Method groups

The methods come in four groups. Test scripts and the command line switch a whole group off; in the app you switch single methods on or off.

| Group | What it holds |
|---|---|
| read | every command that only reads (`query.*` and others) |
| edit | every other command: the commands that change the project, also those of scenes, assemblies, PLC programs and frames (`scene.*`, `assembly.*`, `plc.*`, `frame.*`), and the view commands |
| sim | `sim.*` and `trace.*`: the simulation |
| files | commands that save or export (`file.save`, `file.saveAs`, `file.exportPdf`, `report.export`, `trace.exportCsv`, `sim.saveRecording`, `library.export`, `scope.export`, `phasor.export` and the like), changes to your own blueprint files, and the library writes `library.new`, `library.addItem`, `library.removeItem`, `library.renameItem` |

- In the app, the **Methods** tab of **Tools › Settings**, page **General › Scripts**, lists the methods by group; each one can be switched on or off. Dialogs, the help and `test.run` are always off in the **Scripts** panel.
- In test scripts, the files group is always off.
- On the command line, the files group is off unless you add `--allow-files`.

A script that calls a method of a group that is off is refused before it runs.

## Test helpers

A test script has these extra functions. They take their arguments in order; the options go in an object at the end.

| Call | Returns | What it does |
|---|---|---|
| `test.name(text)` | – | the name of the test in the list |
| `test.expect(signal, value, {tolerance, points, label})` | true if passed | checks the value of a signal now |
| `test.check(label, condition, {points})` | true if passed | checks any condition you compute yourself |
| `test.expectNever(signal, value, {from, to, tolerance, points, label})` | true if passed | the signal never had this value between `from` and `to` (in s) |
| `test.expectAlways(signal, value, {from, to, tolerance, points, label})` | true if passed | the signal always had this value between `from` and `to` (in s) |
| `test.timeLimit(seconds)` | the new limit | lowers the simulated time the test may reach |
| `press(target, seconds)` | the time | presses a button, waits `seconds` (default 0.2) and releases it |
| `set(target, value)` | – | sets an input: true / false for a switch, a number for an analog input |
| `wait(seconds)` | the time | lets simulated time pass |
| `waitUntil(signal, value, timeout, {tolerance, points, label})` | true if reached | runs until the signal has the value, at most `timeout` s (default 10). If the time runs out, this check fails and the script goes on |
| `value(signal)` | the value | reads a signal now |
| `now()` | the time in s | the simulated time; 0 before the simulation starts |
| `test.plcState(cpu)` | `"RUN"` or `"STOP"` | the state of a PLC CPU, e.g. `test.plcState("A1")` |
| `test.plcStep(cpu, step)` | 1 or 0 | whether step X`step` of a GRAFCET chart is active, e.g. `test.plcStep("A1", 3)` |

Notes:

- `from` defaults to 0, `to` to now. A `to` in the future lets the simulation run up to it first.
- `test.expectNever` and `test.expectAlways` read the recording. A potential or pin current must be recorded first, with `trace.add({ signal: "Q1.13" })`.
- `points` defaults to 1, for `waitUntil` to 0.
- Most helpers start the simulation when it is not running yet.

### Checks of an exercise

The checks of an [exercise](../app/exercises.md) also have these functions. They read the student's answer as it was when the check started.

| Call | Returns | What it does |
|---|---|---|
| `test.faultFound(id, {points, kind, label})` | the points given | the student marked the fault `id` at the right place. With `kind: true` (the default), the marked kind must match too; a mark of another kind gets half the points. `kind: false` gives full points for the right place alone |
| `test.measured(from, to, {points, label})` | true if passed | the student measured between these two points, in either order. A point is a pin, a net or a wire id |
| `test.measurements()` | a number | how many measurements the student made |
| `test.hintsUsed()` | a number | how many hints the student opened |
| `exercise.answer()` | an object | the whole answer: `marks`, `measurements`, `hintsUsed`, `hintCost`, `elapsedMs`, `submitted` |

The result of `test.faultFound` names only the fault id, never its place or kind. The cost of the used hints is taken off the points.

## Tests inside the project

These commands manage the tests that are saved in the project:

| Command | What it does |
|---|---|
| `test.add({ name, code })` | adds a test, or replaces the code of the test with that name |
| `test.remove({ name })` | removes a test |
| `test.list()` | lists the tests: `[{ name, code }]` |
| `test.run({ name })`, `test.run({ code })`, `test.run({ file })` | runs one test privately and returns its result |
| `test.runAll()` | runs every test of the project |

`test.run` and `test.runAll` do not work inside a test.

## Example: a test with a check of your own

```js
test.name("Motor runs up");
press("S2.switchManual");
wait(2);
test.expect("M1.rpm", 1450, { tolerance: 50, label: "full speed after 2 s" });
const power = value("M1.p");
test.check("power below 2 kW", power < 2000, { points: 1 });
```

## Limits

A script run stops when it goes over one of its limits: the size of the script, the real time, the number of calls, or the simulated time. See [Test scripts](../app/test-scripts.md#limits) for the values.
