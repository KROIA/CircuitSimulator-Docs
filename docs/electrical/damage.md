---
title: "Overload and damage"
description: "Parts can be destroyed by overvoltage, overheating or switching too fast: what triggers it and how to reset them."
---

# Overload and damage

A real part has ratings: a coil for 24 V, a lamp for 230 V, a motor for a rated current. If you drive it beyond them, it gets hot and finally breaks. Circuit Simulator does the same. A wrong supply voltage or a missing overload contact then shows up as a burnt part, not only as a wrong number.

## What can break

| Part | Breaks from |
|---|---|
| Coils of relays, contactors and timer relays | overvoltage, switching too often |
| Lamps, horns, DC and single-phase motors | overvoltage |
| Three-phase motors | overvoltage on the winding |
| Thermal overload relays | a current far above their trip level |

Contacts, switches and the other protection devices never break.

## The rules

**Overvoltage.** Up to 1 % above the rated voltage is within tolerance. Above that the part heats up. The more the voltage is too high, the faster it heats: at 10 % too much it breaks after about 20 s, at 5 % after about 40 s. Above 10 % too much it breaks at once. When the voltage goes back to normal, the part cools down again. A motor with overvoltage also runs faster than its rated speed.

**Overload relay.** A relay that has tripped but whose contact 95-96 is not wired keeps carrying the overload. It heats further and breaks at three times its trip level. See [Protection devices](protection-devices.md#the-overload-relay).

**Switching too often.** A coil whose armature changes more than ten times in one second starts to heat. After ten seconds of this it breaks. If it switches slower again, it cools down. This happens, for example, when a contactor drops out through its own contact and pulls in again at once.

## How damage looks

- A part that heats up glows orange. The glow turns red and pulses as it gets hotter.
- A destroyed part is burnt black. It bursts and smokes for about a minute.
- A line in the **Messages** panel names the cause, for example *Destroyed: overvoltage … %.*, *Destroyed: overload, … A at a setting of … A.* or *Destroyed: switched too often (… switchings in one second).*

A destroyed part acts as an open circuit. Its signals are off: a destroyed coil no longer switches its contacts, a destroyed lamp stays dark.

## Repairing parts

- **Start a new run:** stop the simulation and start it again. Every new run starts without damage.
- **Switch damage off:** choose **Tools › Settings › Simulation › General** and clear **Destroy components driven beyond their ratings** in the group **Components**. All destroyed parts are repaired at once, and no part breaks any more.

Damage is switched on by default. Damage is never saved with the project.

## Try it

1. Choose **File › Open Example › Getting started › Latch (start here)**.
2. Select the coil **K1**. In the **Properties** panel set **Rated voltage** to 12 V. The circuit still runs on 24 V.
3. Press ++space++ to start the simulation.
4. Click the start button **S2**. K1 gets twice its rated voltage and burns at once. The **Messages** panel shows *Destroyed: overvoltage 100 %.*
5. Stop the simulation. Set **Rated voltage** back to 24 V and start again: everything works.

## Related pages

- [Protection devices](protection-devices.md): fuses, circuit breakers and overload relays.
- [Control circuit basics](control-circuits.md): coils, contacts and the rated voltage.
- [Settings and appearance](../app/settings.md): the simulation settings.
