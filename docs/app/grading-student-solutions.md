---
title: "Grading student solutions"
description: "Grade many student projects at once against your exercise or a test script, in the app or on the command line."
---

# Grading student solutions

When a class hands in its projects, you don't want to open each file by hand. CircuitSimulator runs the same checks on every file and gives you a table with the points. You can grade in the app, with a dialog, or on the command line, for example for a whole course in one go.

You grade against one of two things:

- the **master** of an [exercise](exercises.md): its checks grade each student copy, and the app also notices when a student changed what you locked;
- a **test script** (`.test.js`, see [Test scripts](test-scripts.md)): it grades any project, also one that is no exercise. This works on the command line only.

## Before you hand out the exercise

Try your checks first. A mistake in a check costs every student points.

1. Open the master.
2. On the **Exercise** tab, click **Test Checks**. The checks run on the master without an answer and on a sample answer. The sample answer should get every point.
3. For a build exercise, save your solution in a copy of the master and click **Test Against a Solution File...**. Your solution should get every point.

[Exercises](exercises.md) explains both in detail.

<figure markdown="span">
  ![Test Checks in the Exercise panel of the latch master: the master circuit without an answer and the sample answer, with one row per check](../assets/media/light/exercise-test-checks.png){ width="600" }
</figure>

## Grade in the app

Grading belongs to the master, so it needs the **Education** feature of the license. It changes nothing in the master.

1. Collect the students' saved copies, for example in one folder.
2. Open the master of the exercise. Save it first if it has changes: the files are graded against the master as it is open.
3. Click **Grade Submissions...**. You find it on the **Exercise** tab in the group **Grading**, in the **Exercise** panel, and in **Tools › Exercise**.
4. Click **Files...** to pick single copies, or **Folder...** to grade every `.csim` file of a folder.

The grading runs in the background. A bar shows how many files are done. **Cancel** stops after the file being graded.

<figure markdown="span">
  ![The Grade Submissions dialog with three graded copies: points, max, result and tampered per file, and the check rows of the expanded copies](../assets/media/light/exercise-grading-dialog.png){ width="600" }
</figure>

### Read the table

The table has one row per file:

| Column | What it shows |
|---|---|
| **File** | The student's file. |
| **Points** | The points of the checks, minus the cost of the hints the student used, at least 0. |
| **Max** | The most points the exercise can give. |
| **Result** | **pass** when every check passed, **fail** when one failed, **error** when the file could not be graded. |
| **Tampered** | **yes** when the locked content or the faults differ from the master. The file then gets 0 points. |
| **Note** | Why a file got 0 points, for example the reason for an error. |

Expand a row to see each check of that file with **pass** or **FAIL**. The line under the table adds it up, for example *3 files graded: 2 passed, 1 not passed, 0 tampered.*

### Export the report

Click **Export...** and choose the file type:

- **Excel workbook (.xlsx)**: the sheet **Summary** with one row per file, and the sheet **Checks** with every check of every file.
- **CSV file (.csv)**: the summary only, for a spreadsheet or your school system.

<figure markdown="span">
  ![The Summary sheet of a grading report with two student copies: points, score, status pass and fail, and the columns Measurements, Hints and Time (s)](../assets/media/light/exercise-grading.png){ width="600" }
</figure>

For an exercise, the summary also has the columns **Measurements**, **Hints** and **Time (s)** (the student's working time).

## Grade on the command line

`CircuitSimCli` grades without opening the window. It needs no license.

```text
CircuitSimCli --grade latch-master.csim --submissions hand-in --report grades.xlsx
```

- `--grade` names the master (`.csim`) or a test script (`.test.js`).
- `--submissions` names a folder (every `.csim` file in it) or a pattern such as `hand-in/*.csim`.
- `--report` names the report: `.xlsx` with the sheets Summary and Checks, or `.csv` with the summary. The command line always writes the sheet names, columns and texts in English.

More options:

| Option | What it does |
|---|---|
| `--report-checks <file.csv>` | Also writes the checks table as a CSV file. |
| `--timeout <s>` | The longest time one file may take. A file that takes longer gets 0 points with the reason. |
| `--isolate` | Grades each file in its own process. If a file makes the program crash, only that file gets 0 points and the grading goes on. |

The console prints one line per file, then a total:

```text
grade anna.csim 4/4 pass
grade ben.csim 1/4 fail
graded 2 submissions grades.xlsx
```

Each line names the file only. The exit code is 0 once the report is written, also when files failed. 1 means the grading could not run, for example because the master does not open or the folder holds no `.csim` files.

Each file is graded on its own, with its own faults on. With a master, a copy of another exercise is an **error**, and a changed locked content is **tampered** (0 points).

To try a single practice copy against its own checks, run `CircuitSimCli --project <copy.csim> --test exercise`.

All options are in [Command line](../reference/command-line.md).

## The results

| Result | Meaning | Points |
|---|---|---|
| `pass` | Every check passed. | The points of the checks, minus hint costs. |
| `fail` | At least one check failed. | The points of the checks that passed, minus hint costs. |
| `tampered` | The faults or the locked content differ from the master. | 0 |
| `error` | The file does not open, it belongs to another exercise, the script failed, or the time ran out. | 0 |

## When something goes wrong

| Message or sign | Meaning | What to do |
|---|---|---|
| *Open the master of the exercise to grade the students' files.* | The open project is a student copy or no exercise. | Open your master. |
| *The exercise has no checks yet: write them in the Exercise panel's Checks field first.* | There is nothing to grade with. | Write the checks, then click **Test Checks**. |
| *… holds no project files (\*.csim).* | The folder you chose has no student copies. | Choose the folder with the `.csim` files. |
| A file is **error** | The file does not open, or it is a copy of a different exercise. | Read the **Note**. Ask the student for the right file. |
| Every file gets few points | A check is wrong or too strict. | Run **Test Checks** and **Test Against a Solution File...** on the master. |
| On the command line one file stops the run | The program crashed on that file. | Add `--isolate`. |

## Related

- [Exercises](exercises.md): make an exercise, lock it and hand it out.
- [Test scripts](test-scripts.md): write the checks.
- [Command line](../reference/command-line.md): every option of `CircuitSimCli`.
