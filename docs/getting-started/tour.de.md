---
title: "Ein Rundgang durch das Fenster"
description: "Die Bereiche des Hauptfensters: Menüleiste, Menüband, Blatt-Reiter, Bauteilbrowser, Eigenschaften, Meldungen und Statusleiste."
---

# Ein Rundgang durch das Fenster

Das Hauptfenster ist in jedem Editor gleich aufgebaut: oben die Menüs und das Menüband, in der Mitte die offenen Dokumente als Reiter, darum herum die Bereiche und unten die Statusleiste. Diese Seite stellt jeden Teil kurz vor, damit Sie wissen, wo Sie suchen.

## Menüleiste

In der Menüleiste stehen die Befehle, die nicht vom Editor abhängen:

| Menü | Inhalt |
|---|---|
| **Datei** | **Neu** (Projekt, Bauteil, Bibliothek, ...), **Öffnen**, **Zuletzt geöffnet**, **Beispiel öffnen**, **Speichern**, **Druckvorschau...**, **Drucken...**, **Exportieren...**, **Berichte exportieren...**, **Projekteigenschaften** |
| **Bearbeiten** | **Rückgängig**, **Wiederholen**, Ausschneiden, Kopieren, Einfügen, **Duplizieren**, Löschen, alles auswählen, **Suchen**, **Befehlspalette** |
| **Ansicht** | Zoom (**Einpassen**), Seiten, Reiter teilen, das **Farbschema**, alle Bereiche zum Ein- und Ausblenden und **Anordnung dieses Editors zurücksetzen** |
| **Extras** | **Einstellungen**, **Bibliotheken**, **Übung**, **SPS**, **KI-Assistent...** und die Werkzeuge des Editors |
| **Hilfe** | **Hilfe** (++f1++), **Erste Schritte**, **Tastenkürzel**, Fehlerberichte und Feedback, **Lizenz...**, **Über** |

<figure markdown="span">
  ![Das Menü Datei mit dem Untermenü Neu: Projekt, Bauteil, Visualisierung, Bibliothek und Rahmen](../assets/media/light/file-new-menu.png){ width="600" }
</figure>

## Menüband

Das Menüband unter der Menüleiste zeigt die Werkzeuge des Editors, in dem Sie arbeiten. Seine Reiter tragen die Farbe des Editors, und das Feld oben rechts nennt ihn (zum Beispiel *Elektrik*). Auf einem Elektrik-Blatt gibt es diese Reiter:

| Reiter | Wofür |
|---|---|
| **Start** | Zwischenablage, Rückgängig, die Werkzeuge **Auswählen** (++v++), **Leitung** (++w++) und **Zuordnen** (++b++), **Drehen** (++r++), **Spiegeln**, **Suchen** und **Anzeige**: **Stromfluss**, **Legende** und die **Vorherige** / **Nächste** Seite |
| **Einfügen** | die zuletzt verwendeten Bauteile, **Bauteil suchen** (++"/"++), Blöcke, Blätter, Netznamen und Zeichenformen |
| **Simulation** | **Simulation starten** (++"Leertaste"++), Pause, Einzelschritt, Geschwindigkeit, Oszilloskop, **Messen** (++p++), **Prüfen** → **Schaltung** |
| **Werkzeuge** | Bibliotheken, Vorlagen, Busse, Automatisierung, **Ausgabe** (Druckvorschau, Drucken, Export, Berichte) und der KI-Assistent |
| **Übung** | Übungen für Lernende erstellen (siehe [Übungen](../app/exercises.md)) |
| **Block** | nur in einem Block: seine Darstellung, Parameter und Sperre |

**Ansicht** → **Menüband** blendet das Menüband aus; die Menüs enthalten trotzdem jeden Befehl. Mit ++"Strg"+"Umschalt"+p++ oder **Bearbeiten** → **Befehlspalette** finden Sie jeden Befehl über seinen Namen.

## Das Blatt und seine Reiter

In der Mitte stehen die offenen Dokumente als Reiter: die Blätter eines Projekts und Dateien mit Bauteilen, Rahmen oder Bibliotheken. Ein Blatt-Reiter zeigt die Zeichnung auf ihrem Papier. Das Mausrad zoomt, Ziehen mit der mittleren Maustaste verschiebt die Ansicht, und ++f++ passt das Blatt in die Ansicht ein. Linkes Ziehen auf einer leeren Stelle zieht einen Auswahlrahmen auf; wer damit lieber verschiebt, schaltet **Extras** → **Einstellungen** → **Allgemein** → **Bearbeiten** → *Linkes Ziehen auf freier Fläche verschiebt die Ansicht* ein.

Ein leeres Blatt zeigt in der Mitte, wie Sie beginnen. Jedes Blatt ist in einem von zwei Modi:

- **Bearbeiten**: Sie platzieren Bauteile, zeichnen Leitungen und ändern sie.
- **Simulation**: Die Schaltung läuft. Taster und Schalter bedienen Sie per Klick, die Leitungen zeigen ihr Potenzial. Die ++"Leertaste"++ wechselt zwischen beiden Modi.

Die Mitte lässt sich in Reitergruppen teilen (**Ansicht** → **Rechts teilen**, **Unten teilen**), um zwei Blätter gleichzeitig zu sehen. Mehr dazu unter [Mit mehreren Dokumenten arbeiten](../app/several-documents.md).

## Bereiche

Die Bereiche liegen um die Mitte. Jeden können Sie verschieben, als Reiter stapeln oder schliessen; das Menü **Ansicht** listet alle auf.

| Bereich | Standardplatz | Wofür |
|---|---|---|
| **Bauteilbrowser** | links | die Bauteile zum Platzieren, nach Gruppen; daneben die Reiter **Vorlagen**, **Seiten** und **Projekt** |
| **Eigenschaften** | rechts | BMK, Parameter und Texte des ausgewählten Bauteils |
| **Meldungen** | unten | die Befunde von **Schaltung prüfen** und der Simulation; ein Doppelklick zeigt die Stelle |
| **Oszilloskop** | unten, ausgeblendet | Signale über die Zeit, während die Schaltung läuft |
| **KI-Chat** | rechts, ausgeblendet | der KI-Assistent (braucht eine Lizenz) |

Sind Bereiche an den falschen Platz geraten, stellt **Ansicht** → **Anordnung dieses Editors zurücksetzen** sie wieder her.

## Statusleiste

Die Statusleiste unten sagt, was das aktive Werkzeug mit der Maus tut, wo die Maus im Raster steht, den Zoom, den Modus (*Bearbeiten* oder *Simulation*) und, während die Schaltung läuft, die simulierte Zeit. Rechts zählt sie Warnungen und Fehler; ein Klick öffnet **Meldungen**.

## Verwandte Seiten

- [Die erste Schaltung](first-circuit.md): mit diesen Teilen des Fensters eine Schaltung zeichnen und starten.
- [Leitungen zeichnen und bearbeiten](../app/drawing.md): die Werkzeuge des Reiters Start im Detail.
- [Mit mehreren Dokumenten arbeiten](../app/several-documents.md): Reiter, Reitergruppen und eigene Fenster.
