---
title: "Protection devices"
description: "Use fuses, circuit breakers and motor protection, and see what happens when they trip."
---

# Protection devices

Protection devices switch a circuit off before the wires or the load get damaged. An **overload** is a current a little above the rating for a long time: it heats the wires and the motor slowly. A **short circuit** is a very high current at once. A **residual current** is current that leaks to earth, for example through a person. Each device in the library reacts to some of these, in the way its real counterpart does.

The shipped example **Protective devices** has a fuse, a circuit breaker, an RCD and an overload relay. It takes about fifteen minutes to try everything on this page.

<figure markdown="span">
  ![A running circuit in which a protection device has tripped](../assets/media/light/protection-trip.png){ width="600" }
</figure>

## What each device does

| Device | Tag | Overload | Short circuit | Residual current | After a trip |
|---|---|---|---|---|---|
| Fuse gG 1-pole | F | blows: 2 × In after about 17 s, 5 × In after about 2 s | blows at once | – | a click replaces it |
| Fuse switch-disconnector 3-pole | F | each link blows on its own | blows at once | – | a click replaces the blown links |
| MCB 1-pole, 1+N, 3-pole | F | trips: 2 × In after about 60 s | trips at once from 5 × In (curve B) or 10 × In (curve C) | – | a click switches it on again |
| RCD 2-pole (1+N), 4-pole (3+N) | F | – | – | trips when 30 mA or more flows for 20 ms | a click switches it on again |
| Motor protection switch 3-pole | Q | trips to trip class 10: 7.2 × Ir after about 6 s | trips at once from 13 × Ir | – | a click switches it on again, once it has cooled |
| Thermal overload relay | F | trips to trip class 10: 7.2 × Ir after about 6 s | – (no protection) | – | a click resets it |

The thermal release works like a real bimetal. It heats up with the square of the current and cools down with the same time constant. At or below 1.13 times its setting (1.5 times for a fuse), it never trips. Because it keeps its heat, a second overload soon after the first trips faster.

## Switching on and off

- A circuit breaker, a motor protection switch and an RCD start switched **off**. A click switches them on or off.
- While a device is still hot from a thermal trip, it refuses to switch on again. Wait a moment and click again.
- They are trip-free: switched on into a fault, they trip again at once.
- A fuse and a fuse switch-disconnector start inserted. A click on a blown fuse replaces it. Otherwise a click removes or inserts it, so you can isolate a circuit.
- A supply (mains or DC supply) has its own short-circuit protection: it trips above 50 A after 10 ms. A click on the tripped supply resets it.

Every trip writes a line in the **Messages** panel, for example *Tripped by the thermal release (overload): … A at a setting of … A.* with the measured current and the setting. The message names the cause: the thermal release, the magnetic release, the residual current, or a blown fuse.

## The overload relay

The thermal overload relay protects a motor against overload, not against a short circuit. Its main circuit (1-2, 3-4, 5-6) always conducts. When it trips, it only switches its aux contacts:

- **95-96** (NC) opens. Wire it into the coil circuit of the motor contactor, so the contactor drops out.
- **97-98** (NO) closes. Wire it to a fault lamp.

The aux contacts are [subparts](subparts.md): they are offered right after you place the relay.

A click on the relay trips it by hand, like its test button. The next click resets it, even while it is still hot. In the **Properties** panel, section **Actions**, you can give **Trip / reset** a key. In a star-delta starter the relay sits in the winding circuit and is set to 0.58 times the motor's rated current.

!!! warning "Wire 95-96"
    If 95-96 is not in the coil circuit, the contactor stays on after a trip and the motor keeps drawing the overload current. The relay then heats further and can be [destroyed](damage.md).

## The RCD test button

An RCD has a **Test button** action. It draws twice the rated residual current and so trips the RCD. To use it, select the RCD and give **Test button** a key in the **Properties** panel, section **Actions**. Press that key while the simulation runs to check that the RCD works.

## Settings

Select a device and set it in the **Properties** panel:

- MCB: **Rated current In** and **Tripping curve** (B or C).
- Motor protection switch and overload relay: **Current setting Ir** within the range of the part. Each range is its own part in the library, for example *Motor protection switch 3-pole (1.1–1.6 A)*.
- RCD: **Rated residual current IΔn**, 30 mA by default.

## Try it in the example

1. Choose **File › Open Example › Electrical › Protective devices**.
2. Press ++space++ to start the simulation.
3. Click the RCD **F3** and the circuit breaker **F4** to switch them on. Then click **S2** to switch on the lamp **E1**.
4. Click the start button **S1**. The contactor **Q1** pulls in and the motor **M1** runs.
5. **Overload:** select M1 and set **Load (share of the rated load)** to 1.5 in the **Properties** panel. The current rises. After about three minutes of simulated time the overload relay **F2** trips: Q1 drops out and the fault lamp **P1** lights. Use **Speed** in the **Run** group to get there faster.
6. **Short circuit:** click **S3**. The circuit breaker F4 trips at once through its magnetic release, and E1 goes out. The RCD F3 stays on. Click F4 to switch it on again.
7. **RCD test:** give the **Test button** of F3 a key (see above) and press it. F3 trips, and E1 goes out. Click F3 to switch it on again.
8. **Residual current:** click **S4**. Current leaks to earth, and F3 trips again.
9. Press ++space++ to stop the simulation.

## Related pages

- [Subparts](subparts.md): the aux contacts of the protection devices.
- [Overload and damage](damage.md): what happens when protection is missing.
- [Star-delta starter](star-delta.md): a motor protection switch in a motor starter.
- [Electrical parts](parts.md): every protection device of the library.
