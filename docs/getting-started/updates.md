---
title: "Updates"
description: "How Circuit Simulator checks for updates, installs a new version and shows what changed."
---

# Updates

## The check at every start

A few seconds after the window opens, Circuit Simulator checks whether a newer version is published. The check runs in the background and never holds up your work. Without a network connection nothing happens: no message and no dialog. Pre-releases are never offered.

To check by hand, choose **Help › Check for Updates**. The status bar tells you the result.

## The update button

When a newer version exists, a small green download button appears at the top right of the window, right of the ribbon tabs. Its tooltip names the new version and the installed one. A click only opens its menu; nothing is downloaded until you choose an entry:

- **What's new in** *version*...: the changes of every version between yours and the new one, with filters and a search.
- **Download and install** *version*: takes the update (see below).
- **Open the release page**: opens the release in your browser.

## Install an update

With an installed Circuit Simulator, **Download and install** first asks whether to save your changes, as it does when you close it. It then downloads the Setup of the new version and shows the progress. Circuit Simulator checks the download against the published checksum; if it does not match, nothing is installed. Then the Setup starts and Circuit Simulator closes. The Setup updates the installation in place and keeps your settings, your data folder and the examples. When it is done, the new version starts and opens the project you had open, if it was saved to a file.

With a portable folder, Circuit Simulator opens the release page instead. Download the new zip there and unpack it into a new folder.

## Settings

**Tools › Settings › General › Updates**:

- **Check for updates at every start**: on by default.
- **Check now**: checks at once, also when the check at start is off.

## Related pages

- [Getting started](index.md): install Circuit Simulator.
- [Examples and saving](examples-and-saving.md): open the examples and save your projects.
