---
title: "Reporting a problem"
description: "Create a bug report with the project and the log, send feedback, and what happens after a crash."
---

# Reporting a problem

When something goes wrong, you can send a report to the developer from inside Circuit Simulator. You need no account and no e-mail program.

Circuit Simulator first builds the report on your computer and shows you every part of it. **Nothing is sent before you click Send.**

## Create a bug report

1. Choose **Help › Create Bug Report...**.
2. The window lists the parts of the report. Below each part you see the exact files and their sizes.
3. Untick every part you do not want to send, for example a confidential project.
4. Under **Description**, write what you did, what happened and what you expected.
5. **E-mail** is optional. Enter it only if you want to be asked about the report.
6. Click **Send**.

<figure markdown="span">
  ![The Create Bug Report window with the Star-delta starter example open: the parts Report information, Open project (schematic) and its libraries, Log files and Settings summary with their files and sizes, the buttons Add Files..., Screenshot and Remove, a description, the empty E-mail field, and Send, Save Zip Only and Cancel](../assets/media/light/bug-report-dialog.png){ width="700" }
</figure>

## What is in the report

| Part | What it contains |
|---|---|
| **Report information** | Always included: the version, the system, your license, the hardware ID of this PC and your description. |
| **Crash report and memory dump** | The report of the last crash. Ticked after a crash. |
| **Open project (schematic) and its libraries** | The project as it is open now, with unsaved changes, and your own libraries its parts come from. |
| **AI chat conversation** | The current chat with the AI assistant and its tool log. Only offered when there is a chat. |
| **Log files** | The last 1 MB of each log file. |
| **Settings summary** | A short summary of your settings, without keys and without folder names. |
| **Your files** | Files you add yourself. They are sent as they are. |

Why the license and the hardware ID? The developer needs them to find your license and the PC it runs on. Your product key is never sent in full.

Logs and crash reports can contain folder names. A folder name may include your Windows user name.

API keys and tokens in your description are replaced by `[redacted]` before the report is saved.

## Add your own files

A photo of the real circuit or a sample project often helps. Three buttons below the list add files:

- **Add Files...** attaches any file.
- **Screenshot** attaches a picture of the main window of Circuit Simulator. Only the main window is in the picture: not the report window, not other programs, not the desktop.
- ++ctrl+v++ attaches an image from the clipboard, for example from the Windows Snipping Tool. In a text field, ++ctrl+v++ still pastes text.

**Remove** takes the selected file out again.

A file may have at most 10 MB. All your files together may have at most 25 MB, and at most 20 files.

**Your files are sent as they are.** Circuit Simulator does not look into them. Attach only what you want to share.

## Send or save

- **Send** saves the report as a zip and uploads it over an encrypted connection. A progress bar shows the upload; **Cancel** stops it. When it arrives, you get a reference number, and the zip is deleted from your computer.
- **Save Zip Only** saves the zip without sending it, for example to attach it to an e-mail.
- **Cancel** closes the window and writes nothing.

If sending fails, for example without a network, the zip is kept. The message tells you where it is, and **Open Folder** shows it. The newest 10 zips are kept.

## After a crash

If Circuit Simulator closed unexpectedly, the next start helps you:

1. First it offers to restore your unsaved work. See [Projects, sheets and pages](projects.md#get-work-back-after-a-crash).
2. Then a message says that the last run closed unexpectedly.
3. **Send Report...** opens the bug report window with the crash report already ticked. You still see everything before you send.
4. **Close** sends nothing.

## Send feedback

You have a wish, an idea or a question? **Help › Send Feedback...** sends it the same way.

- **Category:** General, Feature request, Bug, Change request, Usability, Question, Documentation or AI assistant.
- **Title:** a short summary. Left empty, the first line of the text (up to 80 characters) becomes the title.
- **Text:** your feedback. It is required.
- **E-mail:** optional.

Below, the same list of parts shows what is attached. Only the open project is ticked. Tick the other parts only if they help.

## Privacy in short

- Nothing is sent without your click on **Send**, and only what the list shows.
- Your API keys and your settings file are never part of a report.
- Your e-mail address is only sent when you enter one.

## Related pages

- [Projects, sheets and pages](projects.md)
- [Working with the AI assistant](ai-assistant.md)
