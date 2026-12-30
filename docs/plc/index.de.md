---
title: "SPS"
description: "Eine SPS simulieren: eine CPU mit I/O-Baugruppen auf dem Elektrik-Blatt, ihr Programm in KOP, FUP, GRAFCET oder Strukturiertem Text, der Zyklus, Beobachten und Forcen."
---

# SPS

Die SPS-Domäne simuliert eine speicherprogrammierbare Steuerung. Die **CPU** und ihre **I/O-Baugruppen** sind Bauteile auf dem Elektrik-Blatt, verdrahtet mit Tastern, Schützen und Leuchtmeldern. Das Programm zeichnen Sie im **Kontaktplan** (KOP), im **Funktionsplan** (FUP) oder als **GRAFCET**, oder Sie schreiben es in **Strukturiertem Text** (ST), auf **Programmblättern**, die zur CPU gehören. Die CPU führt es in einem festen Zyklus aus: Eingänge lesen, Netzwerke ausführen, Ausgänge schreiben.

<figure markdown="span">
  ![Das Programmblatt PLC A1 des Beispiels Stern-Dreieck mit SPS, während der Motor im Stern läuft](../assets/media/light/plc-monitor.png){ width="600" }
</figure>

## Was die SPS-Domäne umfasst

- **Hardware**: CPU 24 V DC, DI 8, DQ 8 (0,5 A), DQ 4 Relais, AI 2 und AQ 2 (0–10 V). Die CPU und ihre Baugruppen sind ein Betriebsmittel mit einem Kennzeichen, zum Beispiel `A1`.
- **Adressen**: `%I0.0`, `%Q0.0`, `%M0.0`, Wörter `%IW64`, Doppelwörter `%MD8`; außerhalb des Programms `A1.%Q0.0` oder `A1."Start"`. Eine ohne `%` getippte Adresse wie `E0.1` wird als `%I0.1` gespeichert.
- **Symboltabelle**: Namen für Adressen, aus der Verdrahtung gefüllt mit **Symbole aus Verdrahtung**.
- **KOP und FUP**: Kontakte, Spulen, Flanken, Zeiten, Zähler, Flipflops, Vergleicher, Rechnen und Skalieren.
- **GRAFCET** (seit 0.19): Abläufe mit Schritten, Transitionen, Aktionen, parallelen Zweigen und Sprüngen; Schrittvariablen `X3` und `X3.T`.
- **Strukturierter Text** (seit 0.19): ST-Bausteine mit IF, CASE und Schleifen, geschrieben im ST-Editor mit Vervollständigung und Live-Werten.
- **Simulation**: Zyklus, RUN/STOP mit Kaltstart, Beobachten, Forcen, SPS-Operanden und Schritte im Oszilloskop.
- **Prüfungen und Berichte**: SPS-Prüfungen beim Start der Simulation, die I/O-Liste im Druck, als PDF, Excel und CSV.

Am schnellsten beginnen Sie mit **Neues SPS-Projekt** auf der Startseite oder **Datei → Neu → SPS-Projekt**: eine CPU mit einer DI 8 und einer DQ 8, bereits versorgt, und ihr Programmblatt offen.

Alle Einzelheiten stehen auf der Funktionsseite [SPS](../features/plc.md).

## Hier beginnen

<div class="grid cards" markdown>

-   :material-ladder:{ .lg .middle } **[Stern-Dreieck mit SPS](star-delta-on-a-plc.md)**

    ---

    Tutorial: der Stern-Dreieck-Anlauf mit einer SPS, ihre Symboltabelle und fünf KOP-Netzwerke; beobachten und forcen.

-   :material-traffic-light:{ .lg .middle } **[Eine Fußgängerampel in GRAFCET](pedestrian-crossing-grafcet.md)**

    ---

    Tutorial: eine Fußgängerampel als ein GRAFCET; die Schritte beobachten, im Oszilloskop aufzeichnen, den Nachtbetrieb forcen.

-   :material-sitemap:{ .lg .middle } **[GRAFCET](grafcet.md)**

    ---

    Schritte, Transitionen, Weiterschaltbedingungen, Aktionen mit Bestimmungszeichen, Parallelbalken, Sprünge und wie ein GRAFCET abläuft.

-   :material-code-braces:{ .lg .middle } **[Strukturierter Text](../app/structured-text.md)**

    ---

    Der ST-Baustein, der ST-Editor, die ST-Sprache dieser Version und das Beispiel Füllstand eines Behälters (ST).

-   :material-memory:{ .lg .middle } **[Funktion SPS](../features/plc.md)**

    ---

    Hardware, Adressen, Symboltabelle, KOP und FUP, Zyklus, Forcen, I/O-Liste und Lizenz.

</div>

## Verwandte Seiten

- [Digitale Logik](../logic/index.md): Logikschaltungen mit Schnittstellenpaaren, ohne Zyklus.
- [Stern-Dreieck-Anlauf](../electrical/star-delta.md): derselbe Anlauf mit einem Zeitrelais.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): SPS-Operanden über die Zeit aufzeichnen.
