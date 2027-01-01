---
title: "Elektrische Schaltungen"
description: "Elektrische Steuerungen simulieren: Schütze, Taster, Meldeleuchten, Motoren, Zeitrelais und Schutzgeräte an Wechsel- und Gleichspannung."
---

# Elektrische Schaltungen

Circuit Simulator ist für elektrische Steuerungen gemacht, wie sie in jedem Schaltschrank stecken. Sie zeichnen den Schaltplan, schalten ihn ein und bedienen ihn mit der Maus. Schütze ziehen an, Motoren drehen, Meldeleuchten leuchten, Sicherungen und Leitungsschutzschalter lösen aus. An den Farben auf dem Blatt sehen Sie, welche Leitung welches Potenzial führt und wo Strom fließt.

<figure markdown="span">
  ![Ein Stern-Dreieck-Anlauf im Betrieb: Der Motor läuft in Dreieck, die Leitungen sind nach Potenzial eingefärbt](../assets/media/light/stardelta-delta.png){ width="600" }
</figure>

## Was die Domäne Elektrik umfasst

- **Quellen**: Einphasen- und Drehstromnetze (L1, L2, L3, N, PE), eine Gleichspannungsquelle (L+ und M) und ein Netzgerät 230 V AC / 24 V DC.
- **Transformatoren**: Einphasen- und Drehstromtransformator.
- **Befehls- und Schaltgeräte**: Taster, Schalter, Wahl- und Schlüsselschalter, Positionsschalter und Sensoren, Schütze und Relais mit zugeordneten Kontakten, Zeitrelais.
- **Verbraucher**: Meldeleuchten in mehreren Farben, Hupen, Motoren (Einphasen-, Drehstrom- und Gleichstrommotoren) mit Drehzahl und ein Servoantrieb.
- **Passive Bauelemente**: Widerstände, Spulen (Drosseln), Kondensatoren, Stellwiderstände und Potentiometer.
- **Klemmen und Steckdosen**: nummerierte Klemmen und eine Steckdose.
- **Schutz**: Sicherungen, Leitungsschutzschalter, FI-Schutzschalter, Motorschutzrelais und Motorschutzschalter, ihre Hilfskontakte als [Unterbauteile](subparts.md).
- **Messen**: Spannungsmesser, Strommesser, Multimeter, Leistungsmesser, Leistung P/Q/S, Zeiger, das Oszilloskop und das Zeitdiagramm.
- **SPS**: eine CPU und ihre I/O-Baugruppen, siehe [SPS](../plc/index.md).
- **Zerstörung**: Bauteile können durch Überspannung, Überlast oder zu schnelles Schalten [durchbrennen](damage.md).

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

- [Elektrische Bauteile](parts.md): alle Bauteile der Bibliothek, nach Gruppen.
- [Überlast und Zerstörung](damage.md): welche Bauteile kaputtgehen und warum.
- [Die erste Schaltung](../getting-started/first-circuit.md): in wenigen Minuten eine Schaltung zeichnen und starten.
- [Eine Simulation ausführen](../app/running-a-simulation.md): starten, anhalten und im Einzelschritt weiterschalten.
- [Logik an den Steuerstromkreis anbinden](../logic/connecting-logic.md): Elektrik und Digitallogik kombinieren.
