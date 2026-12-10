# Style guide: Circuit Simulator documentation

This guide applies to every page under `docs/`. It lives in `planning/`, outside `docs/`, so it is never part of the site.

## 1. Who reads what

Every page is written for exactly one kind of reading. The nav tab tells you which:

| Tab | Reader | Knows | Wants |
|---|---|---|---|
| Home, Getting started | New user: student, teacher, electrician, hobbyist | Windows, maybe some electrical basics | to install the app and get a first circuit running |
| Using the app | User who learns a feature every domain shares (navigation, drawing, projects, libraries, custom parts, page frames, simulation, AI, scripts) | the basics of the app | to do one thing, step by step |
| Electrical circuits, Digital logic (later Pneumatics, Hydraulics, PLC, Electronics) | User who works in one domain | the app | how the domain behaves, its tutorials and its parts |
| Reference | User who looks something up | the app | one fact: a signal, a command, a script function, an AI tool |
| Roadmap | Anyone | | what comes next |

A domain section always has the same layout (`planning/DOMAINS.md`): an overview (`<domain>/index.md`), concept and tutorial pages, then the parts reference (`<domain>/parts.md`). Anything that works the same in every domain belongs in Using the app, not in a domain section.

If a topic matters to two tabs, write two pages and link them. Example: [Running a simulation](../docs/app/running-a-simulation.md) shows how to use **Pause When**; [Commands](../docs/reference/commands.md) lists the command and its shortcut.

The page names follow the hints in the app's own docs (`CircuitSimulator/docs/user/*.md`, lines starting with "Docs site:"). The app points readers to them, so don't rename a page or a section those hints name without telling the user.

## 2. Tone

- **Plain language.** Write for a reader whose first language may not be English. Prefer everyday words: "use" not "utilise", "about" not "approximately".
- **Second person.** "You draw a wire", not "the user draws a wire" or "one can draw".
- **Short sentences.** One idea per sentence. Aim for 15 words, rarely above 25.
- **Active voice.** "The app saves the file", not "the file is saved".
- **Lead with the task or the answer.** The first paragraph says what the page is for. Background comes after.
- **Explain jargon on first use**, or link to the [Glossary](../docs/reference/glossary.md). Electrical terms (contactor, NO contact, PE) too: not every reader is an electrician.
- **No internal history.** No task IDs (T-123, D-074), no "since version X fixed Y", no developer reasoning. A version is mentioned only when the reader must act on it.
- Contractions are fine ("don't", "you're").
- Use a real minus sign "−" in formulas, "×" for multiplication, "Ω" for ohm, and "→" for menu paths.

## 3. Page types and templates

Pick one type per page. If a page needs two, split it or use this order: concept first, then steps, then reference.

### 3.1 Concept

Explains what something is and how it behaves. No steps.

```markdown
---
title: "<Thing>"
description: "<One sentence: what the reader learns.>"
---

# <Thing>

<What it is and why it matters, 2-4 sentences.>

## How it works
<Short paragraphs, a diagram if it helps.>

## What this means for you
<Consequences in practice, as a list.>

## Related pages
- [..](..): <why to go there>
```

### 3.2 Tutorial (how-to)

Gets the reader from A to B. Numbered steps, one action each.

```markdown
---
title: "<Verb phrase or feature, e.g. "Running a simulation">"
description: "<One sentence.>"
---

# <Title>

<Goal in one or two sentences.>

## Before you start
- <What the reader needs, e.g. an example project to open.>

## Steps
1. <One action.> <Result, if not obvious.>
2. ...

## If something goes wrong
| Message | What it means | What to do |
|---|---|---|

## Related pages
```

### 3.3 Reference

Lists every item of one kind: parts, signals, commands, script functions, command-line options.

```markdown
---
title: "<Kind>"
description: "<Every ... with ...>"
---

# <Kind>

<What is listed, where it shows up in the app, 2-4 sentences.>

## <Group>
| Name | Default | Range | What it does |
|---|---|---|---|
| **<GUI name>** | `<value>` | <range> | <one sentence> |

## Related pages
```

### 3.4 Troubleshooting

One problem per section, written as the symptom the reader sees.

```markdown
## <Symptom, e.g. "The lamp stays dark">

**Cause:** <one or two sentences>

**Fix:**
1. <step>
```

Short troubleshooting lists can be a table (Message | What it means | What to do) at the end of a tutorial instead.

## 4. Names, parameters and keys

- **GUI names exactly as the app shows them** (English text in `core/translations/CircuitSimulator_en.ts`, else the source string in the code), in bold: **Start / Stop Simulation**, **Run Until**, **Pause When**. Copy the casing, units and punctuation.
- **Messages** the app shows go in italics: *Simulation (paused at condition: Q0 tripped)*. Replace `%1` with a capital letter or a word (N, <device>).
- **Keys** with `pymdownx.keys`: ++space++, ++ctrl+space++, ++f10++.
- **Device tags, signal names, script code, file names and values** go in code: `Q1`, `Q1.output`, `true`, `project.csim`.
- **Potentials** as the app writes them: L1, L2, L3, N, PE, DC+, M.
- Part names as the library shows them. Don't invent short forms.
- App name: **Circuit Simulator** (two words) in text. `CircuitSim.exe` and `CircuitSimCli.exe` only as program file names.

When the old docs and the code disagree, the code wins. Check default values in the code.

## 5. Admonitions

Use the Material syntax. Keep them rare: at most three per page.

| Type | Use for | Example |
|---|---|---|
| `!!! note` | Extra information that is easy to miss | Stop discards the live state |
| `!!! tip` | A shortcut or better way | Run a command by name with the command palette |
| `!!! warning` | Something that loses work or surprises the reader | Uninstalling keeps the data folder |
| `!!! danger` | Loss that can't be undone | Overwriting a project without an autosave |
| `!!! info "Not written yet"` | Stub pages only | |

Don't use `!!! example`, `!!! question` or collapsible boxes (`???`) unless the content is genuinely optional (a long script may go in `??? example`).

## 6. Scripts, commands and file paths

- **Script code** in a fenced block with its language and, if it is a whole file, a title. Show complete, working scripts. Use `...` only outside the block.
- **Command lines** in a `text` block. Arguments in angle brackets for required, square brackets for optional: `CircuitSimCli <project> [--test <script>]`.
- **File paths** in inline code, Windows style as the reader sees them: `%LOCALAPPDATA%\Programs\CircuitSimulator`, `<data folder>\Examples`. End folders with `\`.
- **Menu paths** with arrows: **Simulation** → **Run Until**.
- **Formulas** in a `text` block, with words, not code variable names.

## 7. Images and animations

- **Every picture of the app is generated**, never taken by hand. The app repo's `DocMediaGenerator` (`examples/DocMediaGenerator`) plays each scene of [MEDIA.md](MEDIA.md) once in the light and once in the dark theme. `tools\make_doc_media.bat <this repo>` (app repo) copies the results to `docs/assets/media/light/` and `docs/assets/media/dark/`. Screenshots are PNG, animations are GIF. To change a picture, change its scene and run the generator again. To add one, add a row to MEDIA.md first, then the scene.
- **Pages link only the light file:** `../assets/media/light/<name>.png`. The build hook `hooks/themed_media.py` adds the dark twin, and the theme toggle switches between them. The hook also replaces a light file that doesn't exist yet with the placeholder and a caption *Image missing: media/<name>*. So a page can link its final picture before the generator has made it. Search the built site for "Image missing" to list the open ones.
- Other pictures (diagrams, the site's own graphics) go in `docs/assets/images/shared/`. They have no dark twin, so draw them to work on both backgrounds.
- New file names are kebab-case and say what they show: `scope-two-signals.png`.
- Every image is a centred figure with a width and a real alt text (what the image shows, for readers who can't see it):

  ```markdown
  <figure markdown="span">
    ![The Scope with the coil current and the contact state of K1](../assets/media/light/scope-two-signals.png){ width="600" }
  </figure>
  ```

- **Width 600** by default. Small pictures 350. Part icons 100. Every image except width 350 and 100 is stretched to the full text width by `extra.css`; the width on the page is only the fallback. A screenshot that would blur when stretched gets `{ .own-size width="<its pixel width>" }`.
- Screenshots get a soft shadow from `extra.css` (not SVG diagrams, not width 100 icons); don't add one by hand.
- **Motion:** GIF animations from the generator may go on any page, at most two per page, each next to the step it shows. The home page shows them in content tabs. Script-driven motion is limited to the home page (`assets/javascripts/home-fx.js`) and the circuit in the top bar (`assets/javascripts/header-circuit.js`: a contactor self-hold circuit the visitor can operate by holding S0 and S1; it plays a demo on its own). Both respect reduced motion.
- The site's look comes from the app itself (`extra.css`, "App look"): the navy of the app icon for the header and table heads, the app's selection blue for links and primary buttons, its highlight orange for hover, its own background and panel colours in dark mode, square frames for cards, the 20 px drawing grid behind the pages, the live circuit in the top bar and a wire under each h2. The colours come from `core/src/render/Theme.cpp`; take new ones from there too. The top-bar circuit is generated by `planning/header/make_header.py` from the app's own symbol shapes (library) and wire, flow and glow rules; never draw it by hand. Text stays Roboto everywhere.
- All images can be clicked to zoom (glightbox). Add `{ .no-zoom }` for tiny icons.
- Scenes: English app language, no personal names in title blocks or file paths. The theme comes from the generator run, so a page never asks for a theme in its picture.

## 8. Links

- **Relative links to `.md` files**, never to the built `.html` or to GitHub: `[Blocks](../app/blocks.md)`. The build checks them (`mkdocs build --strict`).
- **Link to a section** with its anchor: `[Pause When](running-a-simulation.md#pause-when)`. The anchor is the heading in lower case, spaces as `-`, punctuation dropped.
- Link text says where the link goes. Never "click here" or "this page".
- Each page ends with a **Related pages** list of 2-4 links, each with a few words on why.
- External links (GitHub releases, the source code) only on the Home and Installing pages. The Buy Me a Coffee banner is on the Home page only. The Privacy page links the privacy policies of GitHub, GoatCounter and Tally.
- The Privacy page (`privacy.md`) is not in the nav: the footer links it (`copyright` in `mkdocs.yml`). When the site starts sending data to a new service (a script, a font, an embed, visitor statistics, a feedback form), add it there. Visitor statistics (GoatCounter) and the feedback form (Tally) come from `assets/javascripts/feedback.js`.

## 9. Front matter

Every page starts with:

```yaml
---
title: "Running a simulation"   # shown in the nav and the browser tab
description: "One sentence."    # shown in search results and link previews
---
```

- Always put both values in double quotes. A colon in an unquoted value breaks the YAML. The build stops with an error when that happens (`hooks/check_front_matter.py`).
- `title` matches the page's `# Heading`.
- `description` is one sentence, under 160 characters.
- Optional: `hide: [toc]` on short pages, `hide: [navigation]` on the home page.
- Optional: `tags: ["Fuse", "Breaker"]` = search keywords for words a reader types but the page doesn't use often. Use them sparingly: only on the page that answers the word.

## 10. Translations

- English first. The app ships English and German, so German follows later.
- English pages are `page.md`. A German page is `page.de.md` in the same folder (mkdocs-static-i18n, suffix layout). Images are shared. Never restructure folders for translation.
- `de` has `build: false` in `mkdocs.yml` until the first translations exist; then set it to `true`.
- Missing German pages fall back to English automatically. Nav titles are translated under the `de` language's `nav_translations`.
- German GUI names come from `core/translations/CircuitSimulator_de.ts`.
- Write English with translation in mind: short sentences, no idioms, no puns, GUI names in bold so the translator can swap them.

## 11. What never goes on the site

- Development and test tools: GuiTests, CoreTests, test suites and classes, the media generator, profiling presets, build and release steps.
- Task and decision IDs (T-123, D-074), changelog history, internal class names.
- Real personal names, server names or IP addresses.
