---
title: "SPS"
description: "Eine SPS simulieren: eine CPU mit E/A-Baugruppen auf dem Elektrik-Blatt, ihr Programm in KOP oder FUP, der Zyklus, Beobachten und Forcen."
---

# SPS

Die SPS-Domäne simuliert eine speicherprogrammierbare Steuerung. Die **CPU** und ihre **E/A-Baugruppen** sind Bauteile auf dem Elektrik-Blatt, verdrahtet mit Tastern, Schützen und Leuchtmeldern. Das Programm zeichnen Sie im **Kontaktplan** (KOP) oder im **Funktionsplan** (FUP) auf **Programmblättern**, die zur CPU gehören. Die CPU führt es in einem festen Zyklus aus: Eingänge lesen, Netzwerke ausführen, Ausgänge schreiben.

<figure markdown="span">
  ![Das Programmblatt PLC A1 des Beispiels Stern-Dreieck mit SPS, während der Motor im Stern läuft](../assets/media/light/plc-monitor.png){ width="600" }
</figure>

## Was die SPS-Domäne umfasst

- **Hardware**: CPU 24 V DC, DI 8, DQ 8 (0,5 A), DQ 4 Relais, AI 2 und AQ 2 (0–10 V). Die CPU und ihre Baugruppen sind ein Betriebsmittel mit einem Kennzeichen, zum Beispiel `A1`.
- **Adressen**: `%I0.0`, `%Q0.0`, `%M0.0`, Wörter `%IW64`, Doppelwörter `%MD8`; außerhalb des Programms `A1.%Q0.0` oder `A1."Start"`.
- **Symboltabelle**: Namen für Adressen, aus der Verdrahtung gefüllt mit **Symbole aus Verdrahtung**.
- **KOP und FUP**: Kontakte, Spulen, Flanken, Zeiten, Zähler, Flipflops, Vergleicher, Rechnen und Skalieren.
- **Simulation**: Zyklus, RUN/STOP mit Kaltstart, Beobachten, Forcen, SPS-Operanden im Oszilloskop.
- **Prüfungen und Berichte**: SPS-Prüfungen beim Start der Simulation, die E/A-Liste im Druck, als PDF, Excel und CSV.

Alle Einzelheiten stehen auf der Funktionsseite [SPS](../features/plc.md).

## Hier beginnen

<div class="grid cards" markdown>

-   :material-ladder:{ .lg .middle } **[Stern-Dreieck mit SPS](star-delta-on-a-plc.md)**

    ---

    Tutorial: der Stern-Dreieck-Anlauf mit einer SPS, ihre Symboltabelle und fünf KOP-Netzwerke; beobachten und forcen.

-   :material-memory:{ .lg .middle } **[Funktion SPS](../features/plc.md)**

    ---

    Hardware, Adressen, Symboltabelle, KOP und FUP, Zyklus, Forcen, E/A-Liste und Lizenz.

</div>

## Verwandte Seiten

- [Digitale Logik](../logic/index.md): Logikschaltungen mit Schnittstellenpaaren, ohne Zyklus.
- [Stern-Dreieck-Anlauf](../electrical/star-delta.md): derselbe Anlauf mit einem Zeitrelais.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): SPS-Operanden über die Zeit aufzeichnen.
