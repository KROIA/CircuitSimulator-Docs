---
title: "Ein Rundgang durch das Fenster"
description: "Die Teile des Hauptfensters: Menüleiste, Menüband, Blatt-Tabs, Bauteilbrowser, Eigenschaften, Meldungen und Statusleiste."
---

# Ein Rundgang durch das Fenster

Das Hauptfenster ist in jedem Editor gleich aufgebaut: oben die Menüs und das Menüband, in der Mitte die offenen Dokumente als Tabs, darum herum die Panels und unten die Statusleiste. Diese Seite stellt jeden Teil kurz vor, damit Sie wissen, wo Sie suchen.

## Menüleiste

In der Menüleiste stehen die Befehle, die nicht vom Editor abhängen:

| Menü | Inhalt |
|---|---|
| **Datei** | **Neu ›** (**Projekt**, **SPS-Projekt**, **Bauteil**, **Visualisierung ›** Szenen und Baugruppen, **Bibliothek...**, **Rahmen...**), **Neu in diesem Projekt ›** (ein Blatt, eine Szene oder eine Baugruppe), **Szenendatei zum Projekt hinzufügen...**, **Öffnen**, **Zuletzt geöffnet**, **Beispiel öffnen**, **Speichern**, **Speichern unter**, **Als Vorlage speichern...**, **Schließen**, **Druckvorschau...**, **Drucken...**, **Exportieren...**, **Berichte exportieren...**, **Exportieren als ›** (PDF, SVG, PNG), **Projekteigenschaften**, **Projekteinstellungen**, **Beenden** |
| **Bearbeiten** | **Rückgängig**, **Wiederholen**, **Ausschneiden**, **Kopieren**, **Einfügen**, **Duplizieren**, **Löschen**, **Alles auswählen**, **Suchen**, **Befehlspalette** |
| **Ansicht** | alle Panels zum Ein- und Ausblenden, **Layout dieses Editors zurücksetzen**, **Menüband**, **Statusleiste**, **Vollbild**, der Zoom (**Einpassen**, **Hineinzoomen**, **Herauszoomen**, **Seite einpassen**), **Vorherige Seite** / **Nächste Seite**, **Rechts teilen**, **Unten teilen**, **Zweite Ansicht**, **Tab schließen**, **Tab in eigenes Fenster verschieben**, **Präsentation**, **Signalverknüpfungen zeigen** und das **Farbschema** |
| **Extras** | **Einstellungen**, **Bibliotheken ›**, **Übung ›**, **SPS ›**, **KI-Assistent...**, **Sprache...**; **KI-Einstellungen** und **KI darf ändern**, solange der KI-Assistent eingeschaltet ist |
| **Hilfe** | **Hilfe** (++f1++), **Erste Schritte**, **Tastenkürzel**, **Fehlerbericht erstellen...**, **Rückmeldung senden...**, **Nach Aktualisierungen suchen**, **Lizenz...**, **Über** |

<figure markdown="span">
  ![Das Menü Datei mit dem Untermenü Neu: Projekt, SPS-Projekt, Bauteil, Visualisierung, Bibliothek und Rahmen](../assets/media/light/file-new-menu.png){ width="600" }
</figure>

## Menüband

Das Menüband unter der Menüleiste zeigt die Werkzeuge des Editors, in dem Sie arbeiten. Seine Tabs tragen die Farbe des Editors, und das Feld oben rechts nennt ihn (zum Beispiel *Elektrik*). Auf einem Elektrik-Blatt gibt es diese Tabs:

| Tab | Wofür |
|---|---|
| **Start** | Zwischenablage, Rückgängig, die Werkzeuge **Auswählen** (++v++), **Leitung** (++w++) und **Zuordnen** (++b++), **Drehen** (++r++), **Spiegeln**, **Suchen** und **Anzeige**: **Stromfluss**, **Legende** und die **Vorherige** / **Nächste** Seite |
| **Einfügen** | die zuletzt verwendeten Bauteile, **Bauteil suchen** (++"/"++), Blöcke, Blätter, Netznamen und Zeichenformen |
| **Simulation** | **Simulation starten** (++"Leertaste"++), Pause, Einzelschritt, Geschwindigkeit, Oszilloskop, **Messen** (++p++), **Prüfen › Schaltung** |
| **Werkzeuge** | Bibliotheken, Vorlagen, Busse, Automatisierung, **Ausgabe** (Druckvorschau, Drucken, Export, Berichte) und der KI-Assistent |
| **Übung** | Übungen für Lernende erstellen (siehe [Übungen](../app/exercises.md)) |
| **Block** | nur in einem Block: seine Darstellung, Parameter und Sperre |

Jeder Editor hat einen Tab **Werkzeuge** mit der Gruppe **KI**, auch der Szenen-, der Baugruppen-, der Bauteil- und der Rahmeneditor.

**Ansicht › Menüband** blendet das Menüband aus; die Menüs enthalten trotzdem jeden Befehl. Mit ++"Strg"+"Umschalt"+p++ oder **Bearbeiten › Befehlspalette** finden Sie jeden Befehl über seinen Namen.

## Das Blatt und seine Tabs

In der Mitte stehen die offenen Dokumente als Tabs: die Blätter eines Projekts, Szenen und Baugruppen sowie Dateien mit Bauteilen, Rahmen oder Bibliotheken. Ein Blatt-Tab zeigt die Zeichnung auf ihrem Papier. Das Mausrad zoomt, Ziehen mit der mittleren Maustaste verschiebt die Ansicht, und ++f++ passt das Blatt in die Ansicht ein. Linkes Ziehen auf einer leeren Stelle zieht einen Auswahlrahmen auf. Wer damit lieber verschiebt, schaltet **Extras › Einstellungen › Allgemein › Bearbeiten** › *Linkes Ziehen auf freier Fläche verschiebt die Ansicht* ein.

Ein leeres Blatt zeigt in der Mitte, wie Sie beginnen. Jedes Blatt ist in einem von zwei Modi:

- **Bearbeiten**: Sie platzieren Bauteile, zeichnen Leitungen und ändern sie.
- **Simulation**: Die Schaltung läuft. Taster und Schalter bedienen Sie per Klick, die Leitungen zeigen ihr Potenzial. Die ++"Leertaste"++ wechselt zwischen beiden Modi.

Ein Klick auf eine Seite unter **Seiten** öffnet sie in einem eigenen Tab oder holt den Tab nach vorn, der sie schon zeigt. **Vorherige Seite** und **Nächste Seite** blättern weiter im aktuellen Tab.

Die Mitte lässt sich in Tab-Gruppen teilen (**Ansicht › Rechts teilen**, **Unten teilen**), um zwei Blätter gleichzeitig zu sehen. Mehr dazu unter [Mit mehreren Dokumenten arbeiten](../app/several-documents.md).

## Panels

Die Panels liegen um die Mitte. Jedes können Sie verschieben, als Tabs stapeln oder schließen; das Menü **Ansicht** listet alle auf.

| Panel | Standardplatz | Wofür |
|---|---|---|
| **Bauteilbrowser** | links | die Bauteile zum Platzieren, nach Gruppen; daneben die Tabs **Vorlagen**, **Seiten** und **Projekt** |
| **Eigenschaften** | rechts | BMK, Parameter und Texte des ausgewählten Bauteils |
| **Meldungen** | unten | die Befunde von **Schaltung prüfen** und der Simulation; ein Doppelklick zeigt die Stelle |
| **Oszilloskop** | unten, ausgeblendet | Signale über die Zeit, während die Schaltung läuft |
| **KI-Chat** | rechts, ausgeblendet | der KI-Assistent (braucht eine Lizenz) |

Sind Panels an den falschen Platz geraten, stellt **Ansicht › Layout dieses Editors zurücksetzen** sie wieder her.

## Statusleiste

Die Statusleiste unten sagt, was das aktive Werkzeug mit der Maus tut, wo die Maus im Raster steht, den Zoom, den Modus (*Bearbeiten* oder *Simulation*) und, während die Schaltung läuft, die simulierte Zeit. Rechts zählt sie Warnungen und Fehler; ein Klick öffnet **Meldungen**.

## Verwandte Seiten

- [Ihre erste Schaltung](first-circuit.md): mit diesen Teilen des Fensters eine Schaltung zeichnen und starten.
- [Leitungen zeichnen und bearbeiten](../app/drawing.md): die Werkzeuge des Tabs Start im Detail.
- [Mit mehreren Dokumenten arbeiten](../app/several-documents.md): Tabs, Tab-Gruppen und eigene Fenster.
