---
title: "SPS"
description: "Eine SPS simulieren: eine CPU mit I/O-Baugruppen auf dem Elektrik-Blatt, ihr Programm in KOP, FUP, GRAFCET oder Strukturiertem Text, der SPS-Zyklus, Beobachten und Forcen."
---

# SPS

Die SPS-Domäne simuliert eine speicherprogrammierbare Steuerung. Die **CPU** und ihre **I/O-Baugruppen** sind Bauteile auf dem Elektrik-Blatt. Sie verdrahten sie mit Tastern, Schützen und Leuchtmeldern. Das Programm steht auf **Programmblättern**, die zur CPU gehören. Sie zeichnen es im **Kontaktplan** (KOP), im **Funktionsplan** (FUP) oder als GRAFCET-Ablaufkette, oder Sie schreiben es in **Strukturiertem Text** (ST). Die CPU führt das Programm in einem festen SPS-Zyklus aus: Eingänge lesen, Programm ausführen, Ausgänge schreiben.

<figure markdown="span">
  ![Das Programmblatt PLC A1 des Beispiels Stern-Dreieck mit SPS, während der Motor im Stern läuft](../assets/media/light/plc-monitor.png){ width="600" }
</figure>

## Was die SPS-Domäne umfasst

- **Hardware**: CPU 24 V DC, DI 8, DQ 8 (0,5 A), DQ 4 Relais, AI 2 und AQ 2 (0–10 V). Die CPU und ihre Baugruppen sind ein Betriebsmittel mit einem BMK, zum Beispiel `A1`.
- **Adressen**: `%I0.0`, `%Q0.0`, `%M0.0`, Wörter `%IW64`, Doppelwörter `%MD8`. Außerhalb des Programms schreiben Sie `A1.%Q0.0` oder `A1."Start"`. Eine ohne `%` getippte Adresse wie `E0.1` wird als `%I0.1` gespeichert.
- **Symboltabelle**: Namen für Adressen. **Symbole aus Verdrahtung** füllt sie aus der Verdrahtung.
- **KOP und FUP**: Kontakte, Spulen, Flanken, Zeiten, Zähler, Flipflops, Vergleicher, Rechnen und Skalieren.
- **GRAFCET** (seit 0.19): Ablaufketten mit Schritten, Transitionen, Aktionen, Alternativ- und Parallelverzweigungen und Sprüngen; Schrittvariablen `X3` und `X3.T`.
- **Strukturierter Text** (seit 0.19): ST-Bausteine mit IF, CASE und Schleifen, geschrieben im ST-Editor mit Vervollständigung und Live-Werten.
- **Simulation**: SPS-Zyklus, RUN/STOP mit Kaltstart, Beobachten, Forcen, SPS-Operanden und Schritte im Oszilloskop.
- **Prüfungen und Berichte**: SPS-Prüfungen beim Start der Simulation und die I/O-Liste aller Baugruppen.

## Wo Sie die I/O-Liste finden

Die I/O-Liste zeigt jeden Kanal mit Adresse, Symbol, Baugruppe, Klemme und dem, was angeschlossen ist.

- **Datei › Exportieren...** nimmt sie zusammen mit den Blättern in einen Ausdruck oder ein PDF auf.
- **Datei › Berichte exportieren...** speichert sie als Excel-Arbeitsmappe oder CSV-Datei.
- **Extras › SPS › I/O-Liste...** öffnet denselben Export, die I/O-Liste ist dort schon ausgewählt.

## Der Einstieg

Am schnellsten beginnen Sie mit **Neues SPS-Projekt** auf der Startseite oder mit **Datei › Neu › SPS-Projekt**. Sie erhalten eine CPU mit einer DI 8 und einer DQ 8. Die CPU ist bereits versorgt, und ihr Programmblatt ist offen.

Alle Einzelheiten stehen auf der Funktionsseite [SPS](../features/plc.md).

## Hier beginnen

<div class="grid cards" markdown>

-   :material-ladder:{ .lg .middle } **[Stern-Dreieck mit SPS](star-delta-on-a-plc.md)**

    ---

    Tutorial: der Stern-Dreieck-Anlauf mit einer SPS, ihre Symboltabelle und fünf KOP-Netzwerke; beobachten und forcen.

-   :material-traffic-light:{ .lg .middle } **[Eine Fußgängerampel in GRAFCET](pedestrian-crossing-grafcet.md)**

    ---

    Tutorial: eine Fußgängerampel als eine Ablaufkette; die Schritte beobachten, im Oszilloskop aufzeichnen, den Nachtbetrieb forcen.

-   :material-sitemap:{ .lg .middle } **[GRAFCET](grafcet.md)**

    ---

    Schritte, Transitionen, Weiterschaltbedingungen, Aktionen mit Bestimmungszeichen, Verzweigungen, Parallelbalken, Sprünge und wie eine Ablaufkette abläuft.

-   :material-code-braces:{ .lg .middle } **[Strukturierter Text](../app/structured-text.md)**

    ---

    Der ST-Baustein, der ST-Editor, die ST-Sprache dieser Version und das Beispiel Füllstand eines Behälters (ST).

-   :material-memory:{ .lg .middle } **[Funktion SPS](../features/plc.md)**

    ---

    Hardware, Adressen, Symboltabelle, KOP und FUP, SPS-Zyklus, Forcen, I/O-Liste und Lizenz.

</div>

## Verwandte Seiten

- [Digitale Logik](../logic/index.md): Logikschaltungen mit Schnittstellenpaaren, ohne SPS-Zyklus.
- [Stern-Dreieck-Anlauf](../electrical/star-delta.md): derselbe Anlauf mit einem Zeitrelais.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): SPS-Operanden über die Zeit aufzeichnen.
