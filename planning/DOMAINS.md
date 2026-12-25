# Domain sections

Circuit Simulator is modular: each simulation domain brings its own engine behaviour and parts, but drawing,
projects, libraries, simulation control, scripts and the AI assistant are shared. The site mirrors that:

| Tab | Folder | Contents |
|---|---|---|
| Using the app | `docs/app/` | everything that works the same in every domain |
| Electrical circuits | `docs/electrical/` | domain section |
| Digital logic | `docs/logic/` | domain section |
| PLC (0.18) | `docs/plc/` | domain section (overview and the tutorial Star-delta on a PLC; the feature page `features/plc.md` is the F1 page and holds the concept and reference parts for now) |
| Pneumatics, Hydraulics, Electronics | `docs/pneumatics/`, `docs/hydraulics/`, `docs/electronics/` | created when the domain ships; until then only `roadmap.md` mentions them |

## Layout of a domain section

Every domain section has the same pages, in this order in the nav:

1. `index.md`: **concept** overview. What the domain simulates, one picture, a "What the … domain covers" list,
   a "Start here" card grid (3–4 cards), Related pages.
2. `<concept>.md`: how the domain behaves (for electrical: *Control circuit basics*; for logic: *Logic signals and
   values*; for pneumatics: e.g. *Pressure, flow and cylinders*).
3. Tutorials: one page per task, step by step (STYLE.md §3.2). At least one complete worked example.
4. `parts.md`: **reference** of every part of the domain's library, grouped like the component browser.
5. Optional reference pages that only this domain has (electrical: `subparts.md`).

## When a new domain ships

1. Create `docs/<domain>/` with the pages above (copy the layout of `docs/logic/`).
2. Add the tab to `nav` in `mkdocs.yml` after the last domain tab and before Reference, and its German name to
   `nav_translations`.
3. Home page (`docs/index.md`): in "One simulator, many domains" remove `is-planned` from the domain's card, change
   the badge to `Available` and link the card to `<domain>/index.md`; do the same for its chip under the tagline. Add
   a content tab to "See it in action" if the domain has a strong animation.
4. `roadmap.md`: mark its step `is-done`, move `is-next` to the following release.
5. `planning/MEDIA.md`: add a section with the domain's scenes; the generator gets them in the app repo.
6. Pages in Using the app that list domains (`app/index.md`, `electrical/index.md`, `logic/index.md` intro lines)
   name the new domain where it fits.
7. App repo: the domain's `docs/user/*.md` file gets "Docs site:" hints with the new tab name (`<Tab> → <Page>`).
