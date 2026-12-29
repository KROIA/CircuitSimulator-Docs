---
title: "Leitungen zeichnen und bearbeiten"
description: "Bauteile platzieren, Leitungen und Abzweige zeichnen, Bauteile und Leitungen auswählen, verschieben, drehen und löschen und ein Bauteil auf einem grossen Blatt finden."
---

# Leitungen zeichnen und bearbeiten

Diese Seite zeigt, wie Sie einen Schaltplan zeichnen: Bauteile platzieren, Leitungen ziehen und das Gezeichnete ändern. Auf Elektro- und Logikblättern geht das gleich. Wenn das Programm neu für Sie ist, beginnen Sie mit [Ihre erste Schaltung](../getting-started/first-circuit.md).

## Bauteile platzieren

1. Suchen Sie das Bauteil im **Bauteilbrowser** links. Seine Gruppen folgen der Bibliothek, zum Beispiel *Quellen*. Tippen Sie in **Bauteile filtern** oder drücken Sie ++"/"++, um nach dem Namen zu suchen.
2. Klicken Sie das Bauteil an. Es folgt der Maus.
3. Klicken Sie auf das Blatt, um es abzulegen. ++r++ dreht es vor dem Klick um eine Vierteldrehung, ++"Umschalt"+m++ spiegelt es.
4. ++"Esc"++ oder ein Rechtsklick beendet das Platzieren.

Sie können ein Bauteil auch aus dem Bauteilbrowser auf das Blatt ziehen. Der Reiter **Einfügen** enthält die Bauteile nach Gruppen und unter **Zuletzt verwendet** die letzten.

Ein Bauteil, das ein Betriebsmittel steuert (eine Spule, ein Taster, eine Leuchte), bekommt sofort sein Kennzeichen: `Q1`, `S1`, `P1`. Kontakte beginnen ohne Kennzeichen. [Ordnen Sie sie](#kontakte-einer-spule-zuordnen) der Spule oder dem Taster zu, zu dem sie gehören.

## Leitungen zeichnen

1. Drücken Sie ++w++ oder klicken Sie im Reiter **Start** auf **Leitung**.
2. Klicken Sie auf einen Anschluss. Die Leitung beginnt dort und folgt der Maus im rechten Winkel.
3. Klicken Sie, um eine Ecke zu setzen. ++"/"++ legt die Ecke auf die andere Seite, solange die Leitung offen ist.
4. Klicken Sie auf einen Anschluss, eine Leitung oder eine Netzmarke, um die Leitung dort zu beenden. Ein Doppelklick beendet sie an der Maus, ein Rechtsklick an der letzten Ecke.
5. ++"Esc"++ verwirft die Leitung, die Sie gerade zeichnen. Ein zweites ++"Esc"++ kehrt zum Auswahlwerkzeug zurück.

Punkte rasten zuerst an Anschlüssen ein, dann an Leitungen, dann am Raster. Eine ganze Leitung ist ein Rückgängig-Schritt.

**Abzweige:** Beginnen oder beenden Sie eine Leitung auf einer anderen Leitung. Ein Punkt zeigt die Verbindung. Leitungen, die sich nur kreuzen, sind nicht verbunden: Dort ist kein Punkt.

## Auswählen

| Um auszuwählen | So geht es |
|---|---|
| ein Bauteil oder ein Leitungsstück | anklicken |
| weitere Elemente, oder eines wieder abwählen | ++"Strg"++ + Klick |
| alles innerhalb eines Bereichs | ++"Umschalt"++ + Ziehen von links nach rechts (oder mit der rechten Maustaste ziehen) |
| alles, was ein Bereich berührt | ++"Umschalt"++ + Ziehen von rechts nach links |
| den Verlauf einer Leitung bis zum nächsten Abzweig | Doppelklick auf die Leitung; ein zweiter Doppelklick wählt das ganze Netz |
| das ganze Netz einer ausgewählten Leitung | ++u++ |
| alles auf dem Blatt | **Bearbeiten** → **Alles auswählen** |

++"Esc"++ hebt die Auswahl auf, ein Klick auf eine leere Stelle ebenfalls.

## Verschieben, drehen und löschen

- **Verschieben:** Ziehen Sie ein ausgewähltes Bauteil oder eine Leitung. Leitungen an einem Bauteil gehen mit, und ein neues Stück hält eine Leitung an ihrem Anschluss. Halten Sie beim Drücken ++"Alt"++, um nur die Auswahl ohne die angeschlossenen Leitungen zu verschieben. Das Blatt zeigt das Ergebnis, bevor Sie loslassen.
- **Mit der Maus verschieben:** ++m++ (**Mit der Maus verschieben**) lässt die Auswahl der Maus folgen, ohne dass Sie eine Taste halten; ein Klick legt sie ab, ++"Esc"++ oder ein Rechtsklick bricht ab.
- **Eine Ecke oder ein Ende einer Leitung verschieben:** Ziehen Sie das kleine Quadrat an ihrem Ende.
- **Drehen und spiegeln:** ++r++ dreht die Auswahl, ++"Umschalt"+m++ spiegelt sie, auch während Sie sie ziehen.
- **Löschen:** ++"Entf"++ löscht die Auswahl.
- **Rückgängig:** ++"Strg"+z++ nimmt die letzte Änderung zurück, ++"Strg"+y++ stellt sie wieder her.

Kopieren, Einfügen und **Duplizieren** (++"Strg"+d++) stehen im Reiter **Start** und im Menü **Bearbeiten**. Eine eingefügte Kopie folgt der Maus, bis Sie klicken.

## Kontakte einer Spule zuordnen

Ein Hilfskontakt oder ein weiterer Kontakt eines Tasters schaltet erst mit seinem Betriebsmittel, wenn er zugeordnet ist.

1. Klicken Sie die Spule (oder den Taster) an.
2. Drücken Sie ++b++ (**Zuordnen**).
3. Klicken Sie den Kontakt an. Halten Sie ++"Umschalt"++, um mehrere Kontakte nacheinander zuzuordnen, und drücken Sie dann ++"Esc"++.

Oder wählen Sie den Kontakt aus und wählen Sie im Bereich **Eigenschaften** unter **Zugeordnet zu** das Betriebsmittel.

## Ein Bauteil finden

Auf einem grossen Blatt findet **Bearbeiten** → **Suchen** (++"Strg"+f++) ein Bauteil nach Kennzeichen oder Namen und zeigt es. **Bearbeiten** → **Befehlspalette** (++"Strg"+"Umschalt"+p++) führt jeden Befehl über seinen Namen aus.

## Wenn etwas nicht klappt

| Was Sie sehen | Was es bedeutet | Was Sie tun |
|---|---|---|
| Kein Punkt, wo sich zwei Leitungen treffen | Sie kreuzen sich nur. | Zeichnen Sie die Leitung neu und beenden Sie sie auf der anderen Leitung. |
| Ein Kontakt schaltet in der Simulation nicht | Er ist keinem Betriebsmittel zugeordnet. | Ordnen Sie ihn zu (siehe oben). |

## Verwandte Seiten

- [Ihre erste Schaltung](../getting-started/first-circuit.md): diese Schritte an einem kleinen, vollständigen Beispiel.
- [Ein Rundgang durch das Fenster](../getting-started/tour.md): wo Menüband, Bereiche und Statusleiste liegen.
- [Vorlagen](blueprints.md): einen Teil eines Schaltplans speichern und wieder platzieren.
- [Mit mehreren Dokumenten arbeiten](several-documents.md): Blätter nebeneinander und Reitergruppen.
