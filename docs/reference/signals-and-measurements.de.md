---
title: "Signale und Messwerte"
description: "Die Signale, die Sie lesen, aufzeichnen und setzen können, und wie die Messwerte berechnet werden."
---

# Signale und Messwerte

Während eine Simulation läuft, hat jedes Bauteil Werte: Eine Spule ist angezogen oder nicht, ein Motor dreht mit einer bestimmten Drehzahl, ein Anschluss hat ein Potenzial. Um einen solchen Wert zu lesen, aufzuzeichnen oder zu prüfen, geben Sie ihm einen kurzen Namen. Diese Seite führt diese Namen auf.

Dieselben Namen gelten an vielen Stellen:

- im Oszilloskop (**Zum Oszilloskop hinzufügen**);
- bei **Anhalten bei**, um die Simulation bei einem bestimmten Wert anzuhalten;
- in Testskripten (`value()`, `test.expect`) und in Skripten (`query.signal`);
- auf der Kommandozeile (`--signals`, `--trace`, die Erwartungen einer `--stimuli`-Datei);
- in der privaten Simulation des KI-Assistenten.

## Bauteile und Betriebsmittel

Ein Name beginnt mit dem BMK des Betriebsmittels, dann folgen ein Punkt und der Signalname. Groß- und Kleinschreibung spielt keine Rolle, ein vorangestelltes `-` wird ignoriert (`-K1` ist `K1`). Die Signalnamen sind immer englisch.

| Eingabe | Bedeutung | Wert |
|---|---|---|
| `K1.output` | die Spule von K1 ist angezogen | true / false |
| `M1.on` | der Motor M1 läuft | true / false |
| `M1.rpm` | die Wellendrehzahl von M1; negativ bei umgekehrter Drehrichtung | 1/min |
| `M1.mode` | der Betriebszustand des Motors | eine Auswahl |
| `H1.on` | die Lampe H1 leuchtet | true / false |
| `S1.switchManual` | der Taster S1 wird von Hand betätigt | true / false |
| `K1.13.closed` | der Kontakt mit dem Anschluss 13 von K1 ist geschlossen | true / false |
| `K1.actuated` | der Betätigungsbefehl des Betriebsmittels K1, für Stimuli und Tests | true / false |

Welche Signale ein Bauteil hat, hängt vom Bauteil ab. Ein Bauteil ohne BMK nennen Sie über seine ID: `#17.output`.

## Anschlüsse und Potenziale

| Eingabe | Bedeutung | Einheit |
|---|---|---|
| `Q1.13` oder `Q1.13.u` | das Potenzial am Anschluss 13 von Q1 | V |
| `Q1.13.i` | der Strom in den Anschluss 13 von Q1 | A |
| `K2.OUT` | der Wert am Logikanschluss OUT von K2 | wie der Signaltyp |

Potenziale, Anschlussströme und Messwerte werden nur aufgezeichnet, wenn Sie sie anfordern (zum Beispiel mit **Zum Oszilloskop hinzufügen** oder `--signals`). Signale und Aktionen werden immer aufgezeichnet.

## Messwerte eines Bauteils

Diese Werte werden aus den Spannungen und Strömen an den Anschlüssen des Bauteils berechnet.

| Eingabe | Größe | Einheit |
|---|---|---|
| `M1.p` | Wirkleistung | W |
| `M1.q` | Blindleistung | var |
| `M1.s` | Scheinleistung | VA |
| `M1.pf` | Leistungsfaktor | – |
| `R1.u` | Spannung über dem Bauteil (nur bei Bauteilen mit zwei Anschlüssen) | V |
| `M1.i` | der größte Strom an einem seiner Anschlüsse | A |

- `u` ist das Potenzial von Anschluss 1 minus das Potenzial von Anschluss 2. Bei Wechselstrom ist es der Effektivwert.
- `i` ist immer positiv. Bei Wechselstrom ist es der Effektivwert.
- Zu Wechselstromkreisen siehe auch [Messen im Wechselstromkreis](../electrical/ac-measurement.md).

## Netze

| Eingabe | Bedeutung |
|---|---|
| `@SIG` | der Wert des Logiknetzes mit dem Netznamen SIG |
| `@#17` | das Netz der Leitung oder des Netznamens mit der ID 17 |

Das Oszilloskop nimmt keine Versorgungsnetze wie `@24V` an. Nennen Sie stattdessen einen Anschluss am Netz, zum Beispiel `Q1.13`.

## Innerhalb eines Blocks

Stellen Sie den Pfad der Blockinstanzen voran, getrennt durch `/`:

- `A1/K1.on`: das Signal `on` von K1 in der Blockinstanz A1.
- `A1/K1.13`: das Potenzial an K1.13 in A1.
- `A1/@SIG`: das Netz SIG in A1.

## SPS-Operanden

Ein SPS-Operand beginnt mit dem BMK der CPU:

| Eingabe | Bedeutung |
|---|---|
| `A1.%Q0.0` | der Ausgang Q0.0 der CPU A1 (eine Adresse) |
| `A1."K1_Line"` | der Operand mit dem Symbol K1_Line (ein Symbol, in doppelten Anführungszeichen) |
| `A1.X3` | Schritt 3 einer GRAFCET-Ablaufkette von A1 ist aktiv |
| `A1.X3.T` | wie lange Schritt 3 schon aktiv ist, in s |
| `A2/A1.%I0.0` | der Eingang I0.0 der CPU A1 in der Blockinstanz A2 |

Siehe [SPS](../plc/index.md).

## Szenen

Ein Szenenport beginnt mit `scene:`, dem Szenennamen, einem `/` und dem Teil:

| Eingabe | Bedeutung |
|---|---|
| `scene:Gate/Barrier1.isOpen` | der Ausgang `isOpen` des Szenenteils Barrier1 in der Szene Gate |
| `scene:Gate/Row1/Barrier1.isOpen` | dasselbe für ein Teil innerhalb des Teils Row1 |
| `scene:Gate.open` | das eigene Signal `open` der Szene |

Enthält ein Teilname `/` oder `.`, verwenden Sie stattdessen die ID des Teils: `scene:Gate/#12.isOpen`. Einen Szeneneingang, den keine Verknüpfung ansteuert, können auch ein Test oder ein Stimulus setzen.

## Werte und Einheiten

- **true / false:** Schalter, Kontakte, Spulen, Lampen, Logikbits.
- **Zahlen:** mit der Einheit des Signals. Spannungen in V, Ströme in A, Zeiten in s, Leistungen in W, Drehzahlen in 1/min (`rpm`).
- **Auswahl:** ein Wort aus einer festen Liste, zum Beispiel der Zustand eines Motors.

Bei einer Prüfung mit einer Zahl können Sie eine Toleranz angeben, zum Beispiel `{ signal: "M1.rpm", value: 1450, tolerance: 20 }`.
