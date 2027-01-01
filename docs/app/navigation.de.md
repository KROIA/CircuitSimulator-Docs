---
title: "Navigation"
description: "Sich im Projekt bewegen: zoomen, verschieben, einpassen, Blätter wechseln und zu einem Betriebsmittel, Querverweis oder einer Meldung springen."
---

# Navigation

Ein Projekt hat bald mehr als ein Blatt, und in einem Blatt können Blöcke mit eigenen Blättern stecken. Hier sehen Sie, wie Sie sich schnell darin bewegen.

## Zoomen und verschieben

![Mit dem Mausrad zoomen und mit der mittleren Maustaste verschieben](../assets/media/light/nav-pan-zoom.gif)

- **Zoomen:** Drehen Sie das Mausrad. Das Blatt zoomt um den Mauszeiger. Zeigen Sie also auf die Stelle, die Sie sehen wollen.
- **Zoomen ohne Maus:** **Ansicht → Hineinzoomen** (++"Strg"+plus++) und **Ansicht → Herauszoomen** (++"Strg"+minus++) zoomen um die Mitte der Ansicht.
- **Verschieben:** Halten Sie die mittlere Maustaste gedrückt und ziehen Sie.
- **Mit der linken Maustaste verschieben:** Wer das lieber mag, schaltet in den [Einstellungen](settings.md) *Linkes Ziehen auf freier Fläche verschiebt die Ansicht* ein. Während eine Simulation läuft, verschiebt linkes Ziehen auf freier Fläche immer die Ansicht.
- **Das ganze Blatt sehen:** Drücken Sie ++f++ (**Einpassen**). ++"Umschalt"+f++ (**Seite einpassen**) zeigt die ganze Seite mit ihrem Rahmen.

**Einpassen**, **Seite einpassen**, **Hineinzoomen** und **Herauszoomen** finden Sie auch im Kontextmenü einer freien Stelle des Blatts.

## Blätter und Seiten wechseln

![Blatt-Tabs und das Panel Projekt](../assets/media/light/nav-sheet-tabs.png)

- **Tabs:** Jedes offene Blatt hat einen Tab über der Zeichenfläche. Ein Klick auf den Tab holt das Blatt nach vorn.
- **Panel Seiten:** Es listet alle Seiten des Projekts mit Nummer und Art. Ein Klick auf eine Seite öffnet sie immer in einem eigenen Tab.
- **Nächste und vorherige Seite:** ++"Strg"+"Bild ab"++ und ++"Strg"+"Bild auf"++ blättern im aktuellen Tab um. ++"Pos1"++ und ++"Ende"++ zeigen die erste und die letzte Seite (**Erste Seite**, **Letzte Seite**).
- **Tab schließen:** ++"Strg"+w++ (**Ansicht → Tab schließen**).

Ein Rechtsklick auf eine Seite im Panel **Seiten** bietet mehr: **Öffnen**, **Umbenennen...**, **Löschen**, **Neues Blatt** und **Blatt als Vorlage speichern...**.

## In einen Block hinein und zurück

Ein Block hat innen ein eigenes Blatt. Sie können hinein- und wieder herausgehen.

1. Doppelklicken Sie auf den Block. Sein inneres Blatt öffnet sich im selben Tab.
2. Der Pfad über der Zeichenfläche zeigt alle Ebenen von oben bis dorthin, wo Sie sind. Ein Klick auf einen Teil des Pfads springt auf diese Ebene.
3. Zurück nach oben geht es mit ++"Alt"+"Pfeil oben"++ oder ++"Bild auf"++ (**Eine Ebene nach oben**).
4. Mit der Tastatur in den ausgewählten Block hinein geht es mit ++"Bild ab"++ (**Eine Ebene nach unten**).

Gibt es keine Ebene zum Betreten oder Verlassen, blättern ++"Bild ab"++ und ++"Bild auf"++ stattdessen die Seite um.

Soll das äußere Blatt offen bleiben, klicken Sie mit der rechten Maustaste auf den Block und wählen **In einem neuen Tab öffnen**. Mehr zu Blöcken: [Blöcke](blocks.md).

## Springen und zurückkehren

An vielen Stellen bringt Sie die App an einen anderen Ort im Projekt:

- Doppelklick auf einen Querverweis, zum Beispiel unter einer Spule,
- Doppelklick auf eine Zeile im Panel **Meldungen**,
- Doppelklick auf ein Ergebnis in der Suchleiste oder ++"Eingabe"++ darauf.

Jede Blattansicht merkt sich, wo sie war. **Zurück** (++"Alt"+"Pfeil links"++ oder die Zurück-Taste der Maus) bringt die Ansicht an ihren vorigen Ort, etwa nachdem Sie in einen Block gegangen oder einem Querverweis gefolgt sind. **Vor** (++"Alt"+"Pfeil rechts"++ oder die Vor-Taste der Maus) geht in die andere Richtung.

## Etwas finden

- **Suchen** (++"Strg"+f++) öffnet die Suchleiste. Sie durchsucht BMK, Bezeichnungen, Bauteilnamen und Blattnamen in allen Blöcken.
- **Bauteil suchen** (++slash++) zeigt die Bibliothek und setzt den Cursor in ihr Filterfeld. Tippen Sie ein paar Buchstaben des gesuchten Bauteils.
- **Befehlspalette** (++"Strg"+"Umschalt"+p++) führt jeden Befehl über seinen Namen aus. Mit **@** und einem BMK springen Sie zu diesem Betriebsmittel. Mit **+** und einem Namen setzen Sie ein Bauteil aus der Bibliothek.

![Die Befehlspalette](../assets/media/light/command-palette.png)

## Mehrere Ansichten nebeneinander

Manchmal wollen Sie zwei Blätter gleichzeitig sehen, etwa den Hauptstromkreis eines Motors und seinen Steuerstromkreis. Klicken Sie mit der rechten Maustaste auf einen Tab:

- **Rechts teilen** oder **Unten teilen** verschiebt den Tab in eine neue Gruppe daneben oder darunter.
- **In andere Gruppe verschieben** verschiebt ihn in die andere Gruppe.
- **Tab in eigenes Fenster verschieben** legt ihn in ein eigenes Fenster, etwa für einen zweiten Bildschirm. **Zurück ins Hauptfenster** holt ihn zurück.
- **Andere schließen** schließt alle anderen Tabs der Gruppe.

Sie können einen Tab auch ziehen: an den Rand der Zeichenfläche, um zu teilen, auf eine andere Gruppe, um sich ihr anzuschließen, oder aus dem Hauptfenster heraus, um ihm ein eigenes Fenster zu geben.

**Ansicht → Zweite Ansicht** öffnet dasselbe Blatt ein zweites Mal. So sehen Sie zwei Stellen eines Blatts zugleich.

Mehr zu Tabs, Gruppen und eigenen Fenstern: [Mit mehreren Dokumenten arbeiten](several-documents.md).

## Nur mit der Tastatur

- ++f6++ und ++"Umschalt"+f6++ (**Nächster Bereich**, **Vorheriger Bereich**) bewegen den Tastaturfokus zwischen Menüband, Bibliothek, Blatt, **Eigenschaften** und **Meldungen**.
- ++"Strg"+f1++ verkleinert das Menüband auf seine Symbole und gibt dem Blatt mehr Platz.
- ++f11++ schaltet das Vollbild ein und aus.

Alle Tastenkürzel stehen unter **Einstellungen → Tastenkürzel**. Dort können Sie sie auch ändern: [Einstellungen](settings.md).

## Verwandte Seiten

- [Leitungen zeichnen und bearbeiten](drawing.md)
- [Blöcke](blocks.md)
- [Mit mehreren Dokumenten arbeiten](several-documents.md)
