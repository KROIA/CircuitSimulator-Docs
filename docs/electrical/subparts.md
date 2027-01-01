---
title: "Subparts (aux contacts of protection devices)"
description: "Aux contacts of overload relays, motor protection switches, RCDs and breakers: placing, binding and older projects."
---

# Subparts (aux contacts of protection devices)

A protection device such as an overload relay or a motor protection switch has auxiliary contacts. Circuit Simulator draws them as **subparts**: separate contact parts that belong to the device, carry its tag and switch with it. A subpart gets its terminal numbers by itself and switches in the same simulation step as the device.

![The placement chain: the overload relay's 95-96 at the mouse](../assets/media/light/subpart-chain.png)

## Subparts per device

"Offered" subparts come right after you place the device (placement chain). You place the others with **Place** in the **Subparts** section of the **Properties** panel.

| Device | Subpart | Kind | Offered when placing |
|---|---|---|---|
| Thermal overload relay | 95-96 | NC | yes |
| | 97-98 | NO | yes |
| Motor protection switch | 13-14 | NO | yes |
| | 21-22 | NC | no |
| RCD (2-pole and 4-pole) | 21-22 | NC | yes |
| | 13-14 | NO | no |
| MCB (1-, 2-, 3-pole and others) | 13-14 | NO | no |
| | 21-22 | NC | no |
| Main switch | 13-14 | NO | no |
| | 21-22 | NC | no |

**When they switch:**

- Overload relay: on a trip 95-96 opens and 97-98 closes. After a reset they go back. A click on the relay trips it by hand, the next click resets it.
- Motor protection switch, RCD, MCB, main switch: the NO closes and the NC opens when the device is switched on. On a trip they go back.

See [Protection devices](protection-devices.md) for when each device trips.

## Placing

- **Placement chain:** after a click places the device, the first offered subpart hangs at the mouse. A click places it (one undo step), **Esc** skips it, a **right click** ends the chain, **R** turns it. Afterwards the device is at the mouse again.
- **Properties › Subparts:** one row per subpart with its place (*on 1.3* or *not placed*), **Place** (greyed while placed) and **Go to**.
- **By hand:** an aux contact from the library that you bind to the device (**Bind**, key ++b++, or **Bind Contacts...**) takes the first free subpart of its kind and its terminal numbers.
- **Delete** a subpart like any part; its place is free again.
- **Paste:** a pasted aux contact keeps its place only when it is free; otherwise it takes the next free place of its kind.

![The Subparts section of the Properties panel](../assets/media/light/subparts-properties.png)

## Older projects

Subparts came with version 0.8.0. In projects from before 0.8.0 the overload relay keeps 95-96 and 97-98 drawn inside its symbol (an older symbol revision), and it simulates unchanged. **Update from Library** brings the new revision, whose symbol has no 95-98: place the aux contacts with **Place** and wire them again.

## For scripts (advanced)

You only need this section if you write scripts or use the AI assistant's tools.

| Command | Arguments | Result |
|---|---|---|
| `edit.placeSubpart` | `device` (tag), `subpart` (key), `x`, `y`, `rotation?`, `sheet?` | places, links and fills the subpart in one undo step; refused with `edit.subpartPlaced` (already placed) or `edit.unknownSubpart` (no such subpart) |
| `tool.placeSubpart` | `device`, `subpart` | puts the subpart at the mouse (the **Place** button) |
| `query.parts` | – | a device's main part lists `subparts` [{key, name, active, placed}]; a placed subpart has `subpart` |

The netlist prints a placed subpart with ` sub=<key>`. More commands are in [Automation with scripts](../app/automation-with-scripts.md).
