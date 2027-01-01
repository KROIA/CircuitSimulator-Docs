---
title: "Test scripts"
description: "Write test scripts that operate a circuit and check its behaviour, and run them in the Tests panel or on the command line."
---

# Test scripts

A **test script** operates your circuit like a person would: it presses buttons, waits and checks what happens. You write it once. After each change to the circuit you run it again and see at once whether the circuit still works. Teachers use the same scripts as the checks of an [exercise](exercises.md).

This page shows the **Tests** panel, a first test for a shipped example, the most used test calls and how to run tests on the command line.

## Open the Tests panel

On the **Tools** ribbon tab, in the **Automation** group, click **Tests**. The **Tests** panel opens at the bottom. **Run All Tests** in the same group runs every test at once.

<figure markdown="span">
  ![The Tests panel with two tests of a latch: the rows Start and stop and P1 after 1 s, with passed and FAILED results and their points](../assets/media/light/tests-panel.png){ width="800" }
</figure>

The panel lists the tests of the project with the columns **Test**, **Result**, **Points** and **Detail**. Its buttons:

- **Run** runs the selected tests.
- **Run All** runs every test in the list.
- **Stop** stops after the running test.
- **Run Visibly** runs the selected test and replays it in your simulation, so you can watch it.
- **Add from Recording...** turns what you switched in the running simulation into a new test.
- **Open...** adds a test script file (`.test.js`) to the list.
- **Remove** removes the selected embedded test from the project, or the file from the list.

A test runs **privately**: your document and your simulation stay as they are. Only **Run Visibly** plays the test in your own simulation; its results then appear in the **Messages** panel.

## Your first test

This test checks the latch of the example Latch: S2 starts the motor, the contactor K1 holds itself, the lamp H1 lights after the timer T1, and S1 stops everything.

1. Open **File › Open Example › Getting started › Latch (start here)**.
2. Write this test in a text editor and save it as `latch.test.js`:

    ```js
    test.name('Latch: start and stop');
    wait(0.05);
    test.expect('K1.output', false, {label: 'K1 off at the start'});
    press('S2.switchManual', 0.1);
    test.expect('K1.output', true, {label: 'S2 starts K1'});
    wait(0.5);
    test.expect('K1.output', true, {label: 'K1 holds itself', points: 2});
    test.expect('M1.on', true, {label: 'M1 runs'});
    waitUntil('H1.on', true, 5, {label: 'H1 lights after T1'});
    press('S1.switchManual', 0.1);
    wait(0.1);
    test.expect('K1.output', false, {label: 'S1 stops K1'});
    ```

3. In the **Tests** panel, click **Open...** and choose `latch.test.js`.
4. Select the test and click **Run**.

Each check gets its own row with **pass** or **FAIL**. **Detail** shows the value the test got. The line under the list adds everything up, for example `1 passed, 0 failed (6/6 points)`. Double-click a result to go to its part.

!!! tip "Find the signal names"
    A signal name is the device tag, a dot and the signal, such as `K1.output` or `S2.switchManual`. Right-click a part and choose **Add to Scope**: the [Scope](scope-and-timing-diagram.md) shows the exact names. [Signals and measurements](../reference/signals-and-measurements.md) lists them all.

## Make a test from a recording

You don't have to type every step. Let the app record what you do:

1. Start the simulation and operate the circuit by hand.
2. On the **Simulation** tab, in the **Recording** group, click **Save as Test Script**. The app writes a `.test.js` with your steps and a check for each lane of the Scope.
3. Open the file in a text editor and delete the checks you don't need.

To keep the test inside the project instead of in a file, click **Add from Recording...** in the **Tests** panel while the simulation runs. The test then shows **Embedded in the project** and is saved with the project.

## The test calls

| Call | What it does |
|---|---|
| `test.name('text')` | Names the test in the list. |
| `press('S2.switchManual', 0.2)` | Presses a button and releases it after 0.2 s (the default). |
| `set('S1.switchManual', true)` | Sets an input and leaves it there. |
| `wait(0.5)` | Lets 0.5 s of simulated time pass. |
| `waitUntil('H1.on', true, 5)` | Waits until the signal has the value, at most 5 s (the default is 10 s). After the time the check fails and the test goes on. A `waitUntil` is worth 0 points unless you give `points`. |
| `test.expect('K1.output', true, {...})` | Checks a signal now. |
| `test.expectNever(...)`, `test.expectAlways(...)` | Check that a signal never or always has a value between `from` and `to` (in s). |
| `test.check('label', condition, {points: 1})` | Checks any condition you write in JavaScript. |
| `value('M1.on')` | Reads a signal, for your own conditions. |
| `now()` | The simulated time in s. |
| `test.timeLimit(30)` | Allows at most 30 s of simulated time. A test that runs past it ends with **error**. |

The options `{label, points, tolerance}` go at the end of a check:

- `label` is the text in the **Test** column.
- `points` is what the check is worth (1 by default, 0 for `waitUntil`).
- `tolerance` allows a small difference for numbers, for example `{tolerance: 0.5}` for a voltage in V.

Exercises have more calls, such as `test.faultFound(...)`, `test.measured(...)` and `test.hintsUsed()`. PLC projects have `test.plcState('A1')` and `test.plcStep('A1', 3)`. The [Script API](../reference/script-api.md) describes every call.

The examples that ship with tests (the logic, barrier, garage, car park and PLC examples) show more patterns.

## Limits

A test stops when it goes over one of these limits:

- 1 MB of script,
- 60 s of real time,
- 200,000 calls,
- 3,600 s of simulated time.

## Run tests on the command line

`CircuitSimCli` runs tests without opening the window, for example in a batch file:

```text
CircuitSimCli --project latch.csim --test latch.test.js
```

Instead of a file you can give the name of an embedded test, `all` for every test, or `exercise` for the checks of an exercise. The console shows one line per check (`pass`, or `FAIL` with the value it got), then `points <got>/<max>` and `result pass` or `result fail`. `--timeout <s>` changes the 60 s limit.

All options are in [Command line](../reference/command-line.md).

## When something goes wrong

| Message or sign | Meaning | What to do |
|---|---|---|
| The result is **error** | The script itself has a mistake, or it named a signal that does not exist. | Read **Detail**. Check the spelling of the device tag and the signal. |
| A `waitUntil` check fails | The signal did not reach the value in time. | Check the circuit, or give a longer time. |
| A number check fails by a tiny amount | The value is close but not exact. | Add `tolerance`, for example `{tolerance: 0.01}`. |
| **Run Visibly** says the test applied no stimuli | The test only checks and never presses or sets anything. | Nothing to watch; use **Run**. |
| The test stops before the end with **error** | It went over a limit, for example the time set with `test.timeLimit()`. | Use shorter waits, or raise the limit. |

## Related

- [Automation with scripts](automation-with-scripts.md): scripts that change the project.
- [Exercises](exercises.md): tests as the checks of an exercise.
- [Grading student solutions](grading-student-solutions.md): run the checks on many files.
- [Script API](../reference/script-api.md): every call and its options.
- [Command line](../reference/command-line.md): every option of `CircuitSimCli`.
