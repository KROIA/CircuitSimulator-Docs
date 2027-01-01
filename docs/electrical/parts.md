---
title: "Electrical parts"
description: "Every part of the electrical library with its pins, parameters and behaviour."
---

# Electrical parts

This page lists the parts of the shipped library **Electrical basics**, grouped as in the **Component Browser**. To find a part quickly, press ++"/"++ (**Find Part**) and type a few letters. For the full text of a part, right-click it in the browser and choose **About This Part...**.

The **Tag** column shows the letter a new part gets, for example Q for a new contactor coil (Q1, Q2, ...). You can change the tag in the **Properties** panel. Parts without a letter take the tag of the part they belong to (a contact takes the tag of its coil), or have no tag at all.

## Sources

| Part | Tag | Purpose |
|---|---|---|
| Mains 1/N/PE 230 V | X | Single-phase mains: L, N and PE, 230 V, 50 Hz. |
| Mains 3/N/PE 400/230 V | X | Three-phase mains: L1, L2, L3, N and PE; 400 V between phases, 230 V to N. |
| DC supply | G | DC supply with L+ and M (0 V). Trips on a short circuit. |
| Power supply 230 V AC / 24 V DC | T | Switch-mode power supply: input L, N, PE; output L+ and M; rated output current 5 A. Above it the voltage drops. |
| Signal source | – | Feeds one potential into its net without a supply part: L1, L2, L3, N, PE, a DC voltage (24V, 12V, 5V, 3.3V, 1.8V), 0V/GND, L+ or M. |
| Earth (PE) | – | Protective earth connection point. |
| Neutral (nail) | – | Feeds N into its net; starts the N rail of a page. |

All potentials share one reference: N, PE, 0V, GND and M are the earthed 0 V. A signal source L1 is therefore the same as the L1 of a mains 3/N/PE.

## Transformers

| Part | Tag | Purpose |
|---|---|---|
| Transformer 1~ | T | Single-phase transformer, for example 230 V to 24 V for a control circuit. |
| Transformer 3~ (Yyn) | T | Three-phase transformer in Yyn connection with a secondary neutral 2N. |

## Switches and pushbuttons

Pushbuttons and position switches are on only while you hold them (click and hold, or Shift+click to keep them held). Switches toggle with each click. Many come with 2, 3 or 4 contacts that switch together.

| Part | Tag | Purpose |
|---|---|---|
| Pushbutton NO, Pushbutton NC | S | Closed (NO) or open (NC) while pressed. Also with 2, 3 or 4 contacts. |
| Switch NO, Switch NC | S | Latching switch; each click toggles it. |
| Rotary switch NO, Rotary switch NC | S | Latching rotary switch. Also with 2, 3 or 4 contacts. |
| Lockable rotary switch NO, Lockable rotary switch NC | S | Latching rotary switch with a lock. |
| Key switch NO, Key switch NC | S | Latching key switch. |
| Key pushbutton NO, Key pushbutton NC | S | Operated only while the key is held turned. |
| Selector switch 0-I-II | S | Three positions; 1-2 closed in I, 3-4 in II. A click moves to the next position. |
| Selector switch H-0-A | S | Hand-off-auto: terminal 1 joins one of the outputs 2, 3 or 4. It starts in the middle position. |
| Main switch 3-pole | Q | Main switch for the power circuit; each click toggles it. |
| Position switch NO, Position switch NC | B | Limit switch, operated while actuated. Also with 2, 3 or 4 contacts. |
| Thermostat NO, Thermostat NC | B | Temperature switch. In the simulation each click toggles it. |
| Safety thermostat NO, Safety thermostat NC | B | Temperature limiter that latches when it trips. Each click toggles it. |
| Flow switch NO, Flow switch NC | B | Switches while the medium flows. Each click toggles it. |
| Motion detector NO, Motion detector NC | B | Switches when it detects motion. Each click toggles it. |
| Light barrier PNP | B | 24 V DC sensor, 3 wires: L+ (1), M (3), output Q (4). Q switches while the beam is interrupted (or while it is free), with an on and off delay. |

## Contactors and relays

| Part | Tag | Purpose |
|---|---|---|
| Contactor / relay coil | Q | Coil A1-A2. The contacts bound to the same device follow it. Rated voltage 24 V by default. |
| Main contacts 3-pole | – | Three main contacts 1-2, 3-4, 5-6 of a contactor; bind them to a coil. |
| Aux contact NO, Aux contact NC | – | Aux contacts; bind them to a coil. |
| Timer on-delay | K | Switches its contacts once it has been energised for the delay. |
| Timer off-delay | K | Releases its contacts once it has been de-energised for the delay. |

To bind a contact to a coil, select it and press ++b++ (**Bind**). See [Control circuit basics](control-circuits.md).

## Protection

| Part | Tag | Purpose |
|---|---|---|
| Fuse gG 1-pole | F | Fuse 1-2. Blows on overload and at once on a short circuit. A click replaces a blown fuse. |
| Fuse switch-disconnector 3-pole | F | Three gG fuse links 1-2, 3-4, 5-6; each blows on its own. Starts switched on. |
| MCB 1-pole, MCB 1+N, MCB 3-pole | F | Circuit breaker, curve B or C. Thermal trip on overload, magnetic trip on a short circuit. Aux contacts 13-14 and 21-22 as subparts. |
| RCD 2-pole (1+N), RCD 4-pole (3+N) | F | Residual current device, 30 mA. Has a Test button action. No overload or short-circuit protection. |
| Motor protection switch 3-pole | Q | Motor protection, trip class 10, magnetic trip at 13 × Ir. One part per setting range, from 0.11–0.16 A to 20–25 A. Aux contacts 13-14 and 21-22 as subparts. |
| Thermal overload relay | F | Overload protection for a motor, trip class 10. The main circuit always conducts. One part per setting range, from 0.11–0.16 A to 34–40 A. |
| Overload relay aux contact NC | – | Contact 95-96 of an overload relay; opens when it trips. |
| Overload relay aux contact NO | – | Contact 97-98 of an overload relay; closes when it trips. |

How each device trips is on [Protection devices](protection-devices.md). The aux contacts are [subparts](subparts.md).

## Loads

| Part | Tag | Purpose |
|---|---|---|
| Lamp | P | Indicator lamp; lights in its colour at its rated voltage. |
| Horn / buzzer | P | Sounds at its rated voltage. |
| Motor DC | M | DC motor, armature A1-A2. |
| Motor 1~ | M | Single-phase AC motor, terminals U1-U2. |
| Motor 3~ (U V W) | M | Three-phase motor; turns in the direction of the phase sequence. At load 1 it draws its rated current. |
| Motor 3~ Y/Δ (6 terminals) | M | Three-phase motor for star-delta starting. In star it draws a third of the current in delta. |
| Servo drive | M | 24 V DC servo: supply L+ and M, setpoint S (0 to 10 V). The arm angle follows the setpoint. Link its angle to a servo arm in a scene. |

## Passive components

| Part | Tag | Purpose |
|---|---|---|
| Resistor | R | Resistor 1-2; the same resistance for DC and AC. |
| Inductor | R | Coil (choke) 1-2. On DC only its winding resistance; on AC the current lags the voltage. |
| Capacitor | C | Capacitor 1-2. Blocks DC; on AC the current leads the voltage. |
| Rheostat | R | Variable resistor 1-2. The position (0 to 100 %) sets the resistance. Turn the mouse wheel over it while simulating. |
| Potentiometer | R | Resistor 1-3 with the wiper 2. The position splits the resistance. |

## Measuring instruments

| Part | Tag | Purpose |
|---|---|---|
| Voltmeter | P | Voltage from + to −, connected in parallel; 10 MΩ. |
| Ammeter | P | Current from + to −, connected in series. |
| Wattmeter 1~ | P | Active power: current path I+ to I−, voltage path U+ to U−. |
| Multimeter | P | COM, V/Ω and A. Modes V DC, V AC, A, resistance and continuity. |

Each instrument shows its reading on the symbol while the simulation runs. See [AC measurement, power and phasors](ac-measurement.md).

## Terminals and sockets

| Part | Tag | Purpose |
|---|---|---|
| Terminal | X | A terminal of a terminal strip. The strip is the device (X1); terminals are numbered as they are placed (X1:1, X1:2, ...). |
| Socket outlet 1/N/PE | X | Connection point for L, N and PE. |

## Blocks

| Part | Tag | Purpose |
|---|---|---|
| Input port | – | An input of a block: a pin on the left of the block symbol. |
| Output port | – | An output of a block: a pin on the right. |
| Bidirectional port | – | A pin at the bottom of the block symbol. |

See [Blocks](../app/blocks.md).

## PLC

| Part | Tag | Purpose |
|---|---|---|
| PLC CPU 24 V DC | A | Runs the PLC program in a scan cycle (10 ms by default) from 19.2 V at L+ to M. A click switches between RUN and STOP. |
| PLC input module DI 8 × 24 V DC | A | 8 digital inputs %I; 1 from 15 V, 0 below 5 V. |
| PLC output module DQ 8 × 24 V DC 0.5 A | A | 8 digital outputs %Q that switch L+; above 0.5 A an output switches off. |
| PLC relay output module DQ 4 × relay | A | 4 relay outputs %Q with potential-free contacts n.11–n.14. |
| PLC analog input module AI 2 × 0–10 V | A | 2 analog inputs %IW, 0 to 27648 for 0 to 10 V. |
| PLC analog output module AQ 2 × 0–10 V | A | 2 analog outputs %QW, 0 to 27648 for 0 to 10 V. |

An I/O module belongs to the device of its CPU (the same tag). See [PLC](../plc/index.md).

## Related pages

- [Control circuit basics](control-circuits.md)
- [Protection devices](protection-devices.md)
- [Logic parts](../logic/parts.md)
