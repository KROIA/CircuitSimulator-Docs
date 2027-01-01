---
title: "Exercises"
description: "Make troubleshooting and build exercises with hidden faults, hand out a student copy, and grade the students' answers on the command line."
---

# Exercises

An **exercise** is a project that a teacher prepares for students. In a **troubleshooting** exercise the circuit is complete, but the teacher has hidden one or more **faults** in it; the students measure, find the faults and mark them. In a **build** exercise the students build or finish the circuit themselves.

The teacher works in the **master** file. It holds the task, the faults, the hints, the checks and the sample solution. The teacher exports a **student copy** and hands it out. The students solve it, save it and hand it back. The teacher grades all copies at once against the master.

Making and changing an exercise needs the **Education** feature of the license. The feature costs nothing at the moment (price *No charge*), but it needs a license file: **Help › License...** in the app. Opening and solving an exercise, measuring, the practice points and grading on the command line need no license. **Grade Submissions...** and **Test Checks** belong to the master and need the Education feature too.

## Make an exercise

1. Open or draw the circuit, for example a latch with a self-hold.
2. On the **Exercise** ribbon tab, click **New Exercise**. A click makes a troubleshooting exercise; the arrow of the button also offers **Build Exercise**. The same entries are in **Tools › Exercise**.
3. The **Exercise** panel opens on the right, beside **Properties**. Fill in the **Title**, the **Task** (markdown) and the settings under **Student mode**.
4. Add the faults, the hints, the checks and the **Sample solution**.
5. Lock what the students may not change, and choose the **Allowed Parts...**.
6. Try it out with **Simulate with Faults** and **Preview as Student**.
7. Save the master, then click **Export for Students...**.

<figure markdown="span">
  ![The teacher's master of the latch exercise: the Exercise tab, the fault marker F1 on the self-hold wire, and the Exercise panel with the task, the settings, the fault list and two hints](../assets/media/light/exercise-teacher.png){ width="600" }
</figure>

A new troubleshooting exercise starts with every sheet locked and no parts to place. A new build exercise starts with nothing locked and all parts allowed. You can switch the **Kind:** in the Exercise panel at any time. When the locks or the allowed parts do not fit the new kind, the app asks: **Unlock and Allow All Parts** for a build exercise, **Lock Sheets and Allow No Parts** for a troubleshooting exercise, or **Keep Them**.

### Faults

Right-click a wire or a part and choose **Add Fault**. The submenu offers only the kinds that fit the element:

| Entry | What the simulation does |
|---|---|
| **Wire Break** | The wire is broken at the segment nearest to the click. |
| **Open Terminal** | The pin under the cursor is not connected. |
| **Open Part** | The part does nothing: a coil does not pull in, a lamp stays dark. |
| **Open Pole** | One pole of a contact, a protection device or a selector never closes. |
| **Welded Pole** | One pole of a contact, a protection device or a selector is always closed. |
| **Stuck at 0** / **Stuck at 1** | A logic output stays at 0 or 1. |

Each fault gets an id (`F1`, `F2`, ...) and shows in the master as a red cross with its id. Only the teacher sees these markers; they are never printed or exported. The faults act from the start of the simulation. The drawing, the circuit check and the **Messages** panel always show the circuit without faults, so they give nothing away.

There is no **Add Fault** on a PLC program sheet: the program runs apart from the wiring, so a fault there would do nothing. Put the fault on the wiring of the I/O module instead, for example a wire break or a welded contact of a sensor.

### Hints, checks and solution

- **Hints:** type the text, set the cost in points and click **Add Hint**. The students open them one at a time; each one costs its points.
- **Checks:** a test script that grades the answer ([Test scripts](test-scripts.md) lists every check). `test.faultFound('F1', { points: 3 })` gives points when the student marked fault `F1`; the right place with the wrong kind gets half the points. `test.measured('K1.13', 'K1.14', { points: 1 })` gives points for a measurement between two points. `test.measurements()` and `test.hintsUsed()` count the measurements and the hints. For a build exercise, press the buttons, wait and check the outputs: **Insert Check › Press, Wait, Expect** adds such lines. A misspelt check is shown with a suggestion, for example *test.signal is no check. Did you mean test.expect?*
- **Sample solution:** the explanation that a practice copy shows after **Submit**.

### Settings

| Setting | Default | What it does |
|---|---|---|
| **Hover probe** | off for troubleshooting | The value tooltip on pins and wires. |
| **Net colours and values** | off for troubleshooting | Net colours, current flow and value badges. |
| **Practice (points after Submit)** | off | The copy keeps the checks; **Submit** shows the points at once. |
| **Show the solution after Submit** | off | A practice copy shows the sample solution after **Submit**. |
| **AI assistant:** | **Tutor** | **Off**, **Tutor** or **Full**. |

### Lock, try out and export

- **Lock for Students** locks the selection, or the current sheet when nothing is selected. Its arrow offers **Lock Current Sheet**, **Lock Selection**, **Lock Everything** and the same for unlocking.
- **Allowed Parts...** sets the parts a student may place: **All parts** or a list.
- **Simulate with Faults** switches the faults on or off for your own simulation, from the next start.
- **Preview as Student** shows the project as the students see it, read-only and without the markers. Click it again to edit.
- **Export for Students...** writes the student copy, by default `<master>-student.csim`. The checks and the solution stay in the master, except in a practice copy. First it lists what may be wrong, for example an empty task, no checks, or in a build exercise all sheets locked, so the students have nowhere to build (**Lock for Students › Unlock Everything**) or no allowed parts; click **Export Anyway** or **Cancel**.
- **Test Checks** runs the checks twice, without changing the exercise: on the **master circuit without an answer** (a troubleshooting exercise should get few or no points here) and on a **sample answer** that marks every fault and logs each measurement the checks ask for (it should get every point). The panel shows one row per check, read as a sentence, for example *Fault F1 found*, *Measured between S1:2 and S2:2* or *K1.output is true at 0.20 s*, with *pass* or *FAIL* and the reason.
- In a **build exercise** the master is the students' start, not the solution. **Test Checks** runs the checks on it (*The students' start (this master), no answer*: it should get few points) and on your solution. Build the solution in a copy of the master and save it, then choose it with **Test Against a Solution File...** (it should get every point).

<figure markdown="span">
  ![Test Checks in the Exercise panel of the latch master: the master circuit without an answer and the sample answer, with one row per check](../assets/media/light/exercise-test-checks.png){ width="600" }
</figure>

!!! warning "Keep the master"
    Grading needs the master. If you change the faults or the locks after you handed out the copies, the earlier copies grade as `tampered`. Export again and hand out the new copy.

## Solve an exercise

Open the teacher's file with **File › Open...**, or with **Open Exercise...** on the start page. A student copy opens in student mode, on its first sheet that is not locked. The **Exercise** panel shows the task (if it is hidden: **View › Exercise**). The **Simulation** ribbon tab has **Measure** (key ++p++) in the group **Measuring**, and **Mark Fault**, **Hint** and **Submit** in the group **Exercise**. A build exercise has no faults to find: its panel shows **Tools** with only **Measure** and the note *Build the circuit the task asks for, test it with Run, then Submit.*

<figure markdown="span">
  ![The student copy of the latch exercise while simulating: a Measure reading at the black lead, an orange mark on a wire, and the Exercise panel with the task, the marks, one hint shown and the measurement list](../assets/media/light/exercise-student.png){ width="600" }
</figure>

The student copy hides the faults, and (unless it is a practice copy) the checks and the solution. In a troubleshooting exercise the hover probe and the net colours are usually off, the **Scope** takes no potentials or currents, and **Properties** shows no voltages or currents. The parts still show their state: a lamp lights, a coil pulls in.

1. Start the simulation.
2. **Measure**: click the red lead, then the black lead (a pin or a wire). The reading in V DC and V AC shows at the black lead and goes into the **Measurements** list. ++esc++ drops the red lead.
3. **Mark Fault**: click the part, wire or pin you think is faulty and choose the kind. The mark shows as an orange flag. Mark it again to change the kind, or choose **Remove Mark**.
4. **Show Next Hint** opens the next hint. Its cost is taken off your points.
5. **Submit** hands in your marks, measurements and hints. You may submit again.
6. **Submit** also saves the file; a copy that was never saved (the example exercise) asks for a file name first. Give the saved file to your teacher. After later changes, save again (++ctrl+s++).

In a practice copy, **Submit** runs the checks at once and shows *Points: x of y.*, and the sample solution if the teacher allows it.

## Grade the answers

### In the app

Open the master and click **Grade Submissions...** (on the **Exercise** tab, in the Exercise panel or in **Tools › Exercise**). Click **Files...** to pick the students' copies, or **Folder...** to grade every `.csim` file of a folder. The grading runs in the background; **Cancel** stops it. The table has one row per file with **Points**, **Max**, **Result**, **Tampered** and a **Note**; expand a row to see its checks. **Export...** writes the grading report as an Excel workbook or a CSV file. Grading changes nothing in the master.

<figure markdown="span">
  ![The Grade Submissions dialog with three graded copies: points, max, result and tampered per file, and the check rows of the expanded copies](../assets/media/light/exercise-grading-dialog.png){ width="600" }
</figure>

### On the command line

Put the saved student copies into one folder and run:

```text
CircuitSimCli --grade <master.csim> --submissions <folder> --report <file.xlsx | file.csv>
```

The master's checks run on each copy, with the copy's faults on. The points are the points of the checks minus the cost of the hints used, at least 0.

<figure markdown="span">
  ![The Summary sheet of a grading report with two student copies: points, score, status pass and fail, and the columns Measurements, Hints and Time (s)](../assets/media/light/exercise-grading.png){ width="600" }
</figure>

| Status | Meaning |
|---|---|
| `pass` | All checks passed. |
| `fail` | At least one check failed. |
| `tampered` | The faults or the locked content differ from the master. 0 points. |
| `error` | The file does not open, it belongs to another exercise, or the script failed. 0 points. |

For an exercise, the **Summary** has three more columns: **Measurements**, **Hints** and **Time (s)** (the working time). `CircuitSimCli --project <copy.csim> --test exercise` runs the checks of a practice copy against its own answer. [Grading student solutions](grading-student-solutions.md) has all the options of `--grade`.

## The AI assistant in exercises

The teacher chooses what the assistant may do in the student copy:

- **Off:** the chat is off.
- **Tutor** (default): it reads and explains, but it does not change the project, measure or mark. It does not solve the task.
- **Full:** it works as in a normal project, but it cannot mark faults, open hints or submit.

The assistant never sees the hidden faults; its own simulation runs without them. In the master, it can help the teacher add faults, hints and checks.

## Not exam security

!!! note "Obfuscation, not encryption"
    The student copy hides the faults, the checks and the solution by scrambling them in the file. This stops a student who opens the file in a text editor, but not a determined user, who can decode it. There is no password. Grading trusts only the master. Use exercises for lessons and practice, not for exams where cheating matters.

## Example: Find the fault: latch

**File › Open Example › Exercises › Find the fault: latch** opens a practice troubleshooting exercise; the start page lists it under **Exercises** too. K1 should stay on after S2 is released, held by its contact K1 13-14. In this copy it drops out.

- The fault: `F1`, a wire break on the self-hold wire from S1 to K1 13.
- Two hints, costing 0.5 and 1 point.
- 4 points: 3 for marking the broken wire as a **Wire Break**, 1 for a measurement across the self-hold.

Start the simulation, press and release S2, measure along the self-hold, mark the broken wire and click **Submit**.

## Exercises on a PLC program

A build exercise can ask for a PLC program. Lock the wiring sheets and leave the PLC program sheet unlocked. The students open their copy on that sheet and write the program **without a PLC license**: in a student copy the unlocked program sheets and the symbol table can be edited. The wiring stays locked. The teacher's master, and any project that is no student copy, still need the **PLC** feature to change a program. **Export for Students...** notes this before it writes the copy.

Write the checks on the PLC's operands or the plant's signals, for example `test.expect('A1.%Q0.0', true, { points: 1 })`, and try them with **Test Against a Solution File...** on a copy with your program.

## If something goes wrong

| Message or symptom | What it means | What to do |
|---|---|---|
| The **Exercise** buttons are greyed | The project is no exercise yet, the file is a student copy, or the license has no Education feature. | Click **New Exercise**; open the master; check the license. |
| *... is locked in this exercise.* | The sheet or element is locked for students. | Nothing: the teacher locked it on purpose. |
| *... is not one of the parts this exercise allows.* | The part is not in **Allowed Parts**. | Use an allowed part. |
| *A fault of the kind ... cannot be put on ...* | The fault does not fit that element, or the element is on a PLC program sheet. | Choose another part or kind; put PLC faults on the wiring of the I/O module. |
| **Test Checks** of a build exercise gets no points | The master is the students' start, not the solution. | Use **Test Against a Solution File...** with a copy that holds your solution. |
| **Measure** shows nothing | The simulation is not running, or the point is not electrical. | Start the simulation; measure on electrical pins and wires. |
| A copy grades as `tampered` | The master changed after the export. | Export again and hand out the new copy. |

## Related pages

- [Test scripts](test-scripts.md): how the checks are written.
- [Grading student solutions](grading-student-solutions.md): grading in the app and on the command line, step by step.
- [AI assistant](ai-assistant.md): modes and settings of the assistant.
- [Sharing a library with a class](library-sharing.md): handing out parts and frames to students.
