---
title: "Eigene Rahmen"
description: "Einen eigenen Rahmen mit Schriftfeld gestalten, seine Felder aus dem Projekt füllen und ihn auf jedem Blatt verwenden."
---

# Eigene Rahmen

Jedes Blatt liegt in einem **Rahmen**: dem Rand mit den Zonen (Spalten 1, 2, 3 ... und Zeilen A, B, C ...), dem **Schriftfeld** und, wenn gewünscht, einer Kopfleiste. CircuitSim bringt fertige Rahmen für jedes Blattformat mit. In dieser Anleitung zeichnen Sie einen eigenen Rahmen mit Ihrem Firmennamen im Schriftfeld und setzen ihn auf alle Blätter eines Projekts. Das dauert etwa fünfzehn Minuten.

## Bevor Sie beginnen

- Ein Projekt mit einigen Blättern. **Datei → Beispiel öffnen → Elektrik → Stern-Dreieck** genügt; seine Blätter sind A3 quer.
- Sehen Sie nach, welches Blattformat Ihre Blätter haben: Klicken Sie auf eine leere Stelle eines Blatts. Der Bereich **Eigenschaften** zeigt sein **Blattformat**, zum Beispiel **A3 quer**. Ein Rahmen passt nur auf Blätter seines eigenen Formats.

## 1. Einen neuen Rahmen beginnen

1. Wählen Sie **Datei → Neu → Rahmen...**. Der Dialog **Neuer Rahmen** öffnet sich.
2. **Name:** Geben Sie `Meine Firma A3` ein. Unter diesem Namen führt das Feld **Rahmen** der Blätter ihn.
3. **Blattformat:** Wählen Sie das Format Ihrer Blätter, zum Beispiel **A3 quer**. Der Dialog schlägt das Format des Blatts vor, das Sie gerade sehen.
4. Klicken Sie auf **OK**.

Der Rahmen öffnet sich in einem eigenen Reiter, **Meine Firma A3 (A3 quer)**. Das Menüband zeigt den Reiter **Rahmen**, die linke Seite den Bereich **Rahmenelemente**. Der Kasten **Rahmen** oben in den Eigenschaften zeigt Name und Format; geben Sie dort einen neuen Namen ein, um den Rahmen umzubenennen.

## 2. Die Zonen anlegen

Ein Blatt braucht Spalten und Zeilen, damit sich eine Stelle darauf benennen lässt („Seite 3, Spalte 4“). Unterbrechungspunkte und Kontaktspiegel verwenden sie.

1. Klicken Sie in der Gruppe **Papier** auf **Spaltenband hinzufügen**. Setzen Sie seine **Anzahl**, zum Beispiel `10`, und seinen Startindex `1`.
2. Klicken Sie auf **Zeilenband hinzufügen** und setzen Sie die **Anzahl** auf `6`: Die Zeilen heissen A bis F.

Unter der Zeichenfläche zeigt die **Prüfliste**, was dem Rahmen noch fehlt. Solange sie einen Fehler zeigt (zum Beispiel, dass die Spalten fehlen), lässt sich der Rahmen weder speichern noch auf Blätter setzen. Zeigen Sie auf eine ausgegraute Schaltfläche: Ihr Tooltip sagt, warum.

## 3. Das Schriftfeld zeichnen

1. Wählen Sie **Rechteck** und ziehen Sie unten rechts einen Kasten auf: Das ist das Schriftfeld.
2. Teilen Sie es mit **Linie** in Felder.
3. Wählen Sie **Textbeschriftung** und klicken Sie in ein Feld. Geben Sie im Kasten **Auswahl** rechts den Text ein, zum Beispiel Ihren Firmennamen.
4. Für ein Feld, das sich von Blatt zu Blatt ändert, geben Sie stattdessen eine **Variable** in geschweiften Klammern ein: `{TITLE}` zeigt den Projekttitel, `{SHEET_NAME}` den Namen des Blatts, `{PAGE}` die Seite, `{DATE}` das Datum, an dem das Projekt gespeichert wurde, `{DRAWING_NUMBER}` die Zeichnungsnummer.

Die eingebauten Variablen nehmen ihre Werte aus **Datei → Projekteigenschaften** und aus dem Blatt. Für ein eigenes Feld, etwa eine Auftragsnummer, klicken Sie in der Gruppe **Felder** auf **Eigenschaft hinzufügen** und geben ihm eine **Variable** (Grossbuchstaben und `_`, zum Beispiel `ORDER`) und einen **Namen**. Jedes Blatt mit diesem Rahmen hat dann dieses Feld in seinen Eigenschaften, und die Beschriftung `{ORDER}` auf dem Rahmen zeigt seinen Wert.

!!! tip "Kontaktspiegel-Linie"
    Wählen Sie **Kontaktspiegel-Linie** und ziehen Sie sie über dem Schriftfeld quer über die Zeichenfläche. Die Kontaktspiegel der Spulen hängen an dieser Linie und laufen so nie ins Schriftfeld.

## 4. Den Rahmen auf die Blätter setzen

1. Klicken Sie im Reiter **Rahmen**, Gruppe **Datei**, auf **Auf Blättern verwenden...**. Der Rahmen wird zuerst in **Meine Rahmen** gespeichert, damit jedes Projekt ihn verwenden kann.
2. Der Dialog zum Verwenden des Rahmens öffnet sich. Lassen Sie **Alle Blätter A3 quer** gewählt, um ihn zum Rahmen des Projekts zu machen, oder wählen Sie, dass nur die angekreuzten Blätter ihn bekommen, und kreuzen Sie diese an.
3. Klicken Sie auf **OK**.

Die Blätter zeigen jetzt Ihren Rahmen. Alle ändern sich in einem Rückgängig-Schritt: **Rückgängig** auf einem Blatt bringt die alten Rahmen zurück. Blätter eines anderen Formats behalten ihre Rahmen; der Dialog sagt, wie viele es sind.

Haben alle Blätter eines Formats Ihren Rahmen, ist er der **Rahmen des Projekts** für dieses Format: Ein Blatt, das Sie später hinzufügen (**Neues Blatt**), bekommt ihn auch.

## 5. Den Druck prüfen

Wählen Sie **Datei → Druckvorschau...**, um die Seiten so zu sehen, wie sie gedruckt werden, mit Ihrem Rahmen und dem ausgefüllten Schriftfeld. Schliessen Sie die Vorschau: Zum Drucker geht nur etwas, wenn Sie darin auf die Druckerschaltfläche klicken.

## Den Rahmen später ändern

- Öffnen Sie ihn wieder über **Werkzeuge → Einstellungen**, Seite **Rahmen**: Wählen Sie ihn aus und klicken Sie auf **Bearbeiten...**. Wenn Sie ihn **speichern**, fragt CircuitSim, ob die Blätter des offenen Projekts den geänderten Rahmen bekommen sollen.
- Ein einzelnes Blatt kann einen anderen Rahmen bekommen: Klicken Sie auf eine leere Stelle des Blatts und wählen Sie einen im Feld **Rahmen** in den Eigenschaften. Die Liste zeigt die mitgelieferten Rahmen, Ihre Rahmen und die Rahmen Ihrer offenen Bibliotheken.
- Um einen Rahmen weiterzugeben, schreibt **Speichern unter** ihn als Rahmendatei (`.csframe`), und **In Bibliothek speichern...** im Reiter **Bibliothek** legt ihn in eine Bibliothek.
- Ein mitgelieferter Rahmen öffnet sich schreibgeschützt. **In Meine Rahmen kopieren** macht eine eigene Kopie, die Sie ändern können.

Das Projekt behält eine eigene Kopie jedes Rahmens, den seine Blätter verwenden. Wenn Sie das Projekt weitergeben, sehen die Blätter auf dem anderen Computer gleich aus.

## Siehe auch

- [Ein Projekt dokumentieren](documenting-a-project.md): Blätter, Schriftfeldfelder, Betriebsmittelkennzeichen, Stückliste und Verbindungsliste, Drucken und Exportieren.
