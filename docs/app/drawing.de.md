---
title: "Leitungen zeichnen und bearbeiten"
description: "Bauteile platzieren, Leitungen und Abzweige zeichnen, Bauteile und Leitungen auswählen, verschieben, drehen und löschen und ein Bauteil auf einem großen Blatt finden."
---

# Leitungen zeichnen und bearbeiten

Diese Seite zeigt, wie Sie einen Schaltplan zeichnen: Bauteile platzieren, Leitungen ziehen und das Gezeichnete ändern. Auf Elektrik- und Logik-Blättern geht das gleich. Wenn das Programm neu für Sie ist, beginnen Sie mit [Ihre erste Schaltung](../getting-started/first-circuit.md).

## Bauteile platzieren

1. Suchen Sie das Bauteil im **Bauteilbrowser** links. Seine Gruppen folgen der Bibliothek, zum Beispiel *Quellen*. Tippen Sie in **Bauteil suchen** oder drücken Sie ++"/"++ (**Bauteil suchen**). Die Suche kennt auch Alltagswörter wie *Lampe*, *Stopp*, *Motor* oder *24V*. Der Tooltip eines Bauteils sagt kurz, was es ist; mit einem Rechtsklick und **Über dieses Bauteil...** lesen Sie den ganzen Text.
2. Klicken Sie das Bauteil an. Es folgt der Maus.
3. Klicken Sie auf das Blatt, um es abzulegen. ++r++ dreht es vor dem Klick um eine Vierteldrehung, ++"Umschalt"+m++ spiegelt es.
4. ++"Esc"++ oder ein Rechtsklick beendet das Platzieren.

Sie können ein Bauteil auch aus dem Bauteilbrowser auf das Blatt ziehen. Der Tab **Einfügen** enthält **Bauteil suchen** und unter **Zuletzt verwendet** die letzten Bauteile. Ein Bauteil, das auf ein Blatt einer anderen Art gehört, etwa ein Logikgatter auf einem Elektrik-Blatt, bietet ein neues Blatt dieser Art an (zum Beispiel **Neues Logik-Blatt**).

Ein Bauteil, das ein Betriebsmittel steuert (eine Spule, ein Taster, eine Leuchte), bekommt sofort sein BMK: `Q1`, `S1`, `P1`. Kontakte beginnen ohne BMK. [Ordnen Sie sie](#kontakte-einer-spule-zuordnen) der Spule oder dem Taster zu, zu dem sie gehören.

## Leitungen zeichnen

1. Drücken Sie ++w++ oder klicken Sie im Tab **Start** auf **Leitung**.
2. Klicken Sie auf einen Anschluss. Die Leitung beginnt dort und folgt der Maus im rechten Winkel.
3. Klicken Sie, um eine Ecke zu setzen. ++"/"++ legt die Ecke auf die andere Seite, solange die Leitung offen ist.
4. Klicken Sie auf einen Anschluss, eine Leitung oder einen Netznamen, um die Leitung dort zu beenden. Ein Doppelklick beendet sie an der Maus, ein Rechtsklick an der letzten Ecke.
5. ++"Esc"++ verwirft die Leitung, die Sie gerade zeichnen. Ein zweites ++"Esc"++ kehrt zum Auswahlwerkzeug zurück.

Punkte rasten zuerst an Anschlüssen ein, dann an Leitungen, dann am Raster. Eine ganze Leitung ist ein Rückgängig-Schritt.

**Abzweige:** Beginnen oder beenden Sie eine Leitung auf einer anderen Leitung. Ein Punkt zeigt die Verbindung. Leitungen, die sich nur kreuzen, sind nicht verbunden: Dort ist kein Punkt.

## Auswählen

| Um auszuwählen | So geht es |
|---|---|
| ein Bauteil oder ein Leitungsstück | anklicken |
| weitere Elemente, oder eines wieder abwählen | ++"Strg"++ + Klick |
| alles innerhalb eines Bereichs | auf freier Fläche von links nach rechts ziehen (mit ++"Umschalt"++ darf das Ziehen auf einem Bauteil beginnen) |
| alles, was ein Bereich berührt | auf freier Fläche von rechts nach links ziehen |
| den Verlauf einer Leitung bis zum nächsten Abzweig | Doppelklick auf die Leitung; ein zweiter Doppelklick wählt das ganze Netz |
| das ganze Netz einer ausgewählten Leitung | ++u++ |
| alles auf dem Blatt | **Bearbeiten** → **Alles auswählen** |

++"Esc"++ hebt die Auswahl auf, ein Klick auf eine leere Stelle ebenfalls.

## Zoomen, verschieben und blättern

- Das Mausrad zoomt, ++f++ passt das Blatt in die Ansicht ein.
- Ziehen mit der mittleren Maustaste verschiebt die Ansicht. Während die Simulation läuft, verschiebt auch linkes Ziehen auf freier Fläche die Ansicht.
- Wer lieber mit der linken Maustaste verschiebt, schaltet **Extras** → **Einstellungen** → **Allgemein** → **Bearbeiten** → *Linkes Ziehen auf freier Fläche verschiebt die Ansicht* ein. Dann zieht ++"Umschalt"++ + Ziehen oder Ziehen mit der rechten Maustaste den Auswahlrahmen auf.
- ++"Bild ab"++ und ++"Bild auf"++ blättern zum nächsten und zum vorigen Blatt.
- Ein Doppelklick auf das Schriftfeld öffnet seine Felder (**Projekteigenschaften**).

## Verschieben, drehen und löschen

- **Verschieben:** Ziehen Sie ein ausgewähltes Bauteil oder eine Leitung. Leitungen an einem Bauteil gehen mit, und ein neues Stück hält eine Leitung an ihrem Anschluss. Halten Sie beim Drücken ++"Alt"++, um nur die Auswahl ohne die angeschlossenen Leitungen zu verschieben. Das Blatt zeigt das Ergebnis, bevor Sie loslassen.
- **Mit der Maus verschieben:** ++m++ (**Mit der Maus verschieben**) lässt die Auswahl der Maus folgen, ohne dass Sie eine Taste halten; ein Klick legt sie ab, ++"Esc"++ oder ein Rechtsklick bricht ab.
- **Eine Ecke oder ein Ende einer Leitung verschieben:** Ziehen Sie das kleine Quadrat an ihrem Ende.
- **Drehen und spiegeln:** ++r++ dreht die Auswahl, ++"Umschalt"+m++ spiegelt sie, auch während Sie sie ziehen.
- **Löschen:** ++"Entf"++ löscht die Auswahl.
- **Rückgängig:** ++"Strg"+z++ nimmt die letzte Änderung zurück, ++"Strg"+y++ stellt sie wieder her.

Kopieren, Einfügen und **Duplizieren** (++"Strg"+d++) stehen im Tab **Start** und im Menü **Bearbeiten**. Eine eingefügte Kopie folgt der Maus, bis Sie klicken.

## Kontakte einer Spule zuordnen

Ein Hilfskontakt oder ein weiterer Kontakt eines Tasters schaltet erst mit seinem Betriebsmittel, wenn er zugeordnet ist.

1. Klicken Sie die Spule (oder den Taster) an.
2. Drücken Sie ++b++ (**Zuordnen**).
3. Klicken Sie den Kontakt an. Halten Sie ++"Umschalt"++, um mehrere Kontakte nacheinander zuzuordnen, und drücken Sie dann ++"Esc"++.

Oder wählen Sie den Kontakt aus und wählen Sie im Panel **Eigenschaften** unter **Zugeordnet zu** das Betriebsmittel.

Um mehrere einzelne Kontakte einem Taster oder Schalter zuzuordnen, klicken Sie ihn mit der rechten Maustaste an und wählen **Kontakte zuordnen...**: Das Werkzeug bleibt aktiv, klicken Sie also einen Kontakt nach dem anderen an. **Zuordnung aufheben** (an einem Kontakt) und **Kontaktzuordnung aufheben** (am Taster oder Schalter) nehmen die Zuordnung wieder weg.

## Ein Bauteil finden

Auf einem großen Blatt findet **Bearbeiten** → **Suchen** (++"Strg"+f++) ein Bauteil nach BMK oder Namen und zeigt es. Ein Rechtsklick auf ein platziertes Bauteil bietet **Bauteil bearbeiten** (Ihr eigenes Bauteil, im Symboleditor) oder, für ein Bauteil aus einer Bibliothek, **In Bibliothek bearbeiten**. **Bearbeiten** → **Befehlspalette** (++"Strg"+"Umschalt"+p++) führt jeden Befehl über seinen Namen aus.

## Wenn etwas nicht klappt

| Was Sie sehen | Was es bedeutet | Was Sie tun |
|---|---|---|
| Kein Punkt, wo sich zwei Leitungen treffen | Sie kreuzen sich nur. | Zeichnen Sie die Leitung neu und beenden Sie sie auf der anderen Leitung. |
| Ein Kontakt schaltet in der Simulation nicht | Er ist keinem Betriebsmittel zugeordnet. | Ordnen Sie ihn zu (siehe oben). |
| Linkes Ziehen zieht einen Rahmen auf, statt die Ansicht zu verschieben | Seit Version 0.22 wählt linkes Ziehen auf freier Fläche aus. | Verschieben Sie mit der mittleren Maustaste, oder schalten Sie die Einstellung ein (siehe oben). |
| Eine Taste wie ++w++ oder ++"Entf"++ zeigt nur eine Meldung | Die Simulation läuft, und das Bearbeiten wartet darauf. | Beenden Sie die Simulation mit der ++"Leertaste"++. |

## Verwandte Seiten

- [Ihre erste Schaltung](../getting-started/first-circuit.md): diese Schritte an einem kleinen, vollständigen Beispiel.
- [Ein Rundgang durch das Fenster](../getting-started/tour.md): wo Menüband, Panels und Statusleiste liegen.
- [Navigation](navigation.md): zoomen, verschieben, blättern und zu einem Bauteil springen.
- [Vorlagen](blueprints.md): einen Teil eines Schaltplans speichern und wieder platzieren.
- [Mit mehreren Dokumenten arbeiten](several-documents.md): Blätter nebeneinander und Tab-Gruppen.
