---
title: "Unterbauteile (Hilfskontakte von Schutzgeräten)"
description: "Hilfskontakte von Motorschutzrelais, Motorschutzschaltern, FI- und Leitungsschutzschaltern: platzieren, zuordnen und ältere Projekte."
---

# Unterbauteile (Hilfskontakte von Schutzgeräten)

Ein Schutzgerät wie ein Motorschutzrelais oder ein Motorschutzschalter hat Hilfskontakte. Circuit Simulator zeichnet sie als **Unterbauteile**: eigene Kontaktbauteile, die zum Gerät gehören, sein Betriebsmittelkennzeichen (BMK) tragen und mit ihm schalten. Ein Unterbauteil erhält seine Klemmenbezeichnungen selbst und schaltet im selben Simulationsschritt wie das Gerät.

![Die Platzierkette: 95-96 des Motorschutzrelais hängt an der Maus](../assets/media/light/subpart-chain.png)

## Unterbauteile je Gerät

„Angebotene“ Unterbauteile folgen direkt nach dem Platzieren des Geräts (Platzierkette). Alle anderen platzieren Sie mit **Platzieren** im Abschnitt **Unterbauteile** des Panels **Eigenschaften**.

| Gerät | Unterbauteil | Art | Beim Platzieren angeboten |
|---|---|---|---|
| Motorschutzrelais (thermisch) | 95-96 | Öffner | ja |
| | 97-98 | Schliesser | ja |
| Motorschutzschalter | 13-14 | Schliesser | ja |
| | 21-22 | Öffner | nein |
| FI-Schutzschalter (2- und 4-polig) | 21-22 | Öffner | ja |
| | 13-14 | Schliesser | nein |
| Leitungsschutzschalter (1-, 2-, 3-polig und weitere) | 13-14 | Schliesser | nein |
| | 21-22 | Öffner | nein |
| Hauptschalter | 13-14 | Schliesser | nein |
| | 21-22 | Öffner | nein |

**Wann sie schalten:**

- Motorschutzrelais: Beim Auslösen öffnet 95-96 und 97-98 schließt. Nach dem Zurücksetzen gehen beide in die Ruhelage zurück. Ein Klick auf das Relais löst es von Hand aus, der nächste Klick setzt es zurück.
- Motorschutzschalter, FI-Schutzschalter, Leitungsschutzschalter, Hauptschalter: Wird das Gerät eingeschaltet, schließt der Schliesser und der Öffner öffnet. Beim Auslösen gehen beide zurück.

Wann welches Gerät auslöst, steht unter [Schutzgeräte](protection-devices.md).

## Platzieren

- **Platzierkette:** Sobald ein Klick das Gerät platziert hat, hängt das erste angebotene Unterbauteil an der Maus. Ein Klick setzt es ab (ein Rückgängig-Schritt), **Esc** überspringt es, ein **Rechtsklick** beendet die Kette, **R** dreht es. Danach hängt wieder das Gerät an der Maus.
- **Eigenschaften › Unterbauteile:** eine Zeile je Unterbauteil mit seinem Platz (*auf 1.3* oder *nicht platziert*), **Platzieren** (ausgegraut, solange es platziert ist) und **Gehe zu**.
- **Von Hand:** Ein Hilfskontakt aus der Bibliothek, den Sie dem Gerät zuordnen (**Zuordnen**, Taste ++b++, oder **Kontakte zuordnen...**), belegt das erste freie Unterbauteil seiner Art und übernimmt dessen Klemmenbezeichnungen.
- **Löschen:** Ein Unterbauteil löschen Sie wie jedes andere Bauteil; sein Platz wird danach wieder frei.
- **Einfügen:** Ein eingefügter Hilfskontakt behält seinen Platz nur, wenn dieser frei ist. Sonst belegt er den nächsten freien Platz seiner Art.

![Der Abschnitt Unterbauteile im Panel Eigenschaften](../assets/media/light/subparts-properties.png)

## Ältere Projekte

Unterbauteile gibt es seit Version 0.8.0. In älteren Projekten bleibt das Motorschutzrelais mit 95-96 und 97-98 im Symbol gezeichnet (eine ältere Symbolrevision) und simuliert unverändert. **Aus Bibliothek aktualisieren** holt die neue Revision, deren Symbol keine 95-98 mehr enthält: Platzieren Sie die Hilfskontakte mit **Platzieren** und verdrahten Sie sie neu.

## Für Skripte (für Fortgeschrittene)

Diesen Abschnitt brauchen Sie nur, wenn Sie Skripte schreiben oder die Werkzeuge des KI-Assistenten nutzen.

| Befehl | Argumente | Ergebnis |
|---|---|---|
| `edit.placeSubpart` | `device` (BMK), `subpart` (Schlüssel), `x`, `y`, `rotation?`, `sheet?` | platziert das Unterbauteil, ordnet es zu und vergibt seine Klemmen in einem Rückgängig-Schritt; abgelehnt mit `edit.subpartPlaced` (schon platziert) oder `edit.unknownSubpart` (kein solches Unterbauteil) |
| `tool.placeSubpart` | `device`, `subpart` | hängt das Unterbauteil an die Maus (die Schaltfläche **Platzieren**) |
| `query.parts` | – | das Hauptbauteil eines Geräts listet `subparts` [{key, name, active, placed}]; ein platziertes Unterbauteil hat `subpart` |

Die Netzliste gibt ein platziertes Unterbauteil mit ` sub=<key>` aus. Weitere Befehle finden Sie unter [Automatisieren mit Skripten](../app/automation-with-scripts.md).
