---
title: "Elektrische Schaltungen"
description: "Elektrische Steuerungen simulieren: Schütze, Taster, Leuchtmelder, Motoren, Zeitrelais und Schutzgeräte an Wechsel- und Gleichspannung."
---

# Elektrische Schaltungen

Circuit Simulator ist für elektrische Steuerungen gemacht, wie sie in jedem Schaltschrank stecken. Sie zeichnen den Schaltplan, schalten ihn ein und bedienen ihn mit der Maus. Schütze ziehen an, Motoren drehen, Leuchtmelder leuchten, Sicherungen und Leitungsschutzschalter lösen aus. An den Farben auf dem Blatt sehen Sie, welche Leitung welches Potenzial führt und wo Strom fließt.

<figure markdown="span">
  ![Ein Stern-Dreieck-Anlauf im Betrieb: Der Motor läuft in Dreieck, die Leitungen sind nach Potenzial eingefärbt](../assets/media/light/stardelta-delta.png){ width="600" }
</figure>

## Was die Elektrodomäne umfasst

- **Wechsel- und Gleichspannung**: Einphasen- und Drehstromnetze (L1, L2, L3, N, PE) sowie Gleichspannung (DC+ und M).
- **Befehls- und Schaltgeräte**: Taster, Schalter, Wahl- und Schlüsselschalter, Sensoren, Schütze und Relais mit zugeordneten Kontakten, Zeitrelais.
- **Verbraucher**: Leuchtmelder in mehreren Farben, Motoren (Einphasen-, Drehstrom- und Gleichstrommotoren) mit Drehzahl, Widerstände, Spulen und Kondensatoren.
- **Schutz**: Sicherungen, Leitungsschutzschalter, FI-Schutzschalter, Motorschutzrelais und Motorschutzschalter, ihre Hilfskontakte als [Unterbauteile](subparts.md).
- **Messen**: Spannungsmesser, Strommesser, Leistung P/Q/S, Zeiger, das Oszilloskop und das Zeitdiagramm.
- **Zerstörung**: Bauteile können durch Überspannung, Überhitzung oder zu schnelles Schalten [durchbrennen](damage.md).

## Hier beginnen

<div class="grid cards" markdown>

-   :material-lightbulb-on-outline:{ .lg .middle } **[Grundlagen der Steuerstromkreise](control-circuits.md)**

    ---

    Wie sich Kontakte, Spulen und Potenziale verhalten und was die Farben bedeuten.

-   :material-engine-outline:{ .lg .middle } **[Stern-Dreieck-Anlauf](star-delta.md)**

    ---

    Eine vollständige Motorsteuerung mit Zeitrelais, Schritt für Schritt.

-   :material-shield-alert-outline:{ .lg .middle } **[Schutzgeräte](protection-devices.md)**

    ---

    Sicherungen, Leitungsschutzschalter, FI-Schutzschalter und Motorschutzrelais auslösen lassen.

-   :material-sine-wave:{ .lg .middle } **[Wechselstrommessung](ac-measurement.md)**

    ---

    Leistung, Leistungsfaktor und das Zeigerdiagramm.

</div>

## Verwandte Seiten

- [Elektrische Bauteile](parts.md): alle Bauteile der Bibliothek mit ihren Parametern.
- [Eine Simulation ausführen](../app/running-a-simulation.md): starten, anhalten und im Einzelschritt weiterschalten.
- [Logik an den Steuerstromkreis anbinden](../logic/connecting-logic.md): Elektrik und Digitallogik kombinieren.
