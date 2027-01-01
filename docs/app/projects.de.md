---
title: "Projekte, Blätter und Seiten"
description: "Projekte anlegen, öffnen und speichern, Blätter und Seiten hinzufügen, Projekteigenschaften festlegen und nach einem Absturz Arbeit zurückholen."
---

# Projekte, Blätter und Seiten

Ein **Projekt** enthält Ihren ganzen Auftrag: alle Blätter, alle Blöcke, die Betriebsmittel und die verwendeten Bauteile. Es wird als eine `.csim`-Datei gespeichert.

## Ein Projekt beginnen

Solange kein Projekt offen ist, zeigt die Startseite die schnellsten Wege:

- **Neues Elektrik-Projekt** beginnt mit einem leeren Elektrik-Blatt.
- **Neues Logik-Projekt** beginnt mit einem leeren Logik-Blatt.
- **Neues SPS-Projekt** beginnt mit einer 24-V-Versorgung, die an eine SPS-CPU, eine Eingangs- und eine Ausgangsbaugruppe angeschlossen ist, und einem SPS-Programmblatt. Dafür brauchen Sie die SPS-Lizenz.
- **Öffnen...** öffnet eine Datei, **Zuletzt verwendet** listet die zuletzt benutzten Dateien.
- **Beispiele** öffnet ein fertiges Beispiel, sortiert nach Thema. Ein guter Einstieg ist *Selbsthaltung (hier beginnen)*.

![Die Startseite](../assets/media/light/start-page.png)

Dasselbe finden Sie im Menü: **Datei → Neu → Projekt** (++"Strg"+n++), **Datei → Neu → SPS-Projekt**, **Datei → Öffnen** (++"Strg"+o++), **Datei → Zuletzt geöffnet** und **Datei → Beispiel öffnen**.

Ein Beispiel öffnet sich als unbenannte Kopie. Sie können es frei ändern; das Original bleibt, wie es ist. Mit **Speichern unter** geben Sie Ihrer Kopie einen Namen.

## Eine Datei aus einer älteren Version öffnen

Ein Projekt, das eine ältere Version von Circuit Simulator gespeichert hat, hat ein älteres Dateiformat. Beim Öffnen fragt die App, was geschehen soll:

![Die Frage nach dem älteren Dateiformat](../assets/media/light/older-format-dialog.png)

- **Migrieren und speichern** wandelt die Datei sofort in das aktuelle Format um. Die alte Datei bleibt als Sicherungskopie (`.bak`) erhalten.
- **Nur laden** öffnet das Projekt, ohne die Datei zu ändern. Wenn Sie später darüber speichern, fragt die App erneut.

## Speichern und schließen

- **Datei → Speichern** (++"Strg"+s++) speichert das Projekt. Ein neues Projekt fragt beim ersten Mal nach einem Dateinamen.
- **Datei → Speichern unter** (++"Strg"+"Umschalt"+s++) speichert es unter einem neuen Namen. Danach arbeiten Sie in der neuen Datei weiter.
- **Datei → Schließen** (++"Strg"+"Umschalt"+w++) schließt das Projekt. Ist noch etwas ungespeichert, fragt die App vorher.

**Datei → Szenendatei zum Projekt hinzufügen...** kopiert die Szene einer `.csscene`-Datei in das Projekt. So bleibt das Projekt eine einzige Datei.

## Blätter

Ein Projekt kann viele Blätter haben, etwa eines für den Hauptstromkreis und eines für den Steuerstromkreis. Jedes Blatt gehört zu einer **Domäne**: Elektrik, Logik oder SPS-Programm.

So fügen Sie ein Blatt hinzu:

1. Wählen Sie **Datei → Neu in diesem Projekt → Blatt**.
2. Wählen Sie **Elektrik**, **Logik** oder **SPS-Programm**.
3. Das neue Blatt öffnet sich in einem eigenen Tab, mit dem Menüband seiner Domäne.

Sie können auch im Panel **Projekt** mit der rechten Maustaste auf **Blätter** klicken und **Neues Blatt** wählen.

Zum Umbenennen wählen Sie das Blatt im Panel **Projekt** aus und drücken ++f2++. Die Domäne eines Blatts ändern Sie per Rechtsklick mit **Domäne ändern**. Ein Eintrag ist ausgegraut, wenn der Inhalt des Blatts nicht zur anderen Domäne passt.

## Das Panel Projekt

Das Panel **Projekt** zeigt, was im Projekt steckt:

| Abschnitt | Inhalt |
|---|---|
| **Blätter** | Die Blätter des aktuellen Blocks. Das aktuelle Blatt ist fett. |
| **Blöcke** | Alle Blöcke, mit der Zahl der Stellen, an denen sie verwendet werden. |
| **Bauteile** | Alle Bauteiltypen, die Sie gesetzt haben, mit der Zahl ihrer Verwendungen. |
| **Betriebsmittel** | Alle Betriebsmittel nach BMK. Unter jedem Betriebsmittel seine Bauteile und wo sie liegen. |
| **Bustypen** | Die Bustypen des Projekts. |
| **Szenen** | Die Szenen des Projekts. |
| **Baugruppen** | Die Baugruppen des Projekts. Nur zu sehen, wenn es eine gibt. |
| **Dokumente** | Die Dateien, die neben dem Projekt offen sind, etwa eine Bibliothek. Nur zu sehen, wenn mehr als eine offen ist. |

Ein Doppelklick öffnet einen Eintrag. Ein Doppelklick auf ein Betriebsmittel zeigt das Blatt seines ersten Bauteils und weist auf das Bauteil.

Ein Rechtsklick bietet mehr: **Öffnen**, **Neues Blatt**, **Neuer Block**, **Neue Szene**, **Umbenennen**, **Löschen**, **Verwendungsnachweis**, **Sperren** oder **Entsperren** und **Lokale Kopie erstellen**.

## Seiten

Beim Drucken oder Exportieren wird jedes Blatt zu einer **Seite** auf Papier. Stückliste und Verbindungsliste folgen als weitere Seiten. Das Panel **Seiten** listet sie alle der Reihe nach; ein Klick öffnet eine Seite in einem eigenen Tab.

Papiergröße, Schriftfeld und Berichte haben eine eigene Seite: [Ein Projekt dokumentieren](documenting-a-project.md).

## Projekteigenschaften und Projekteinstellungen

- **Datei → Projekteigenschaften** enthält die Texte des Schriftfelds, etwa Titel, Zeichnungsnummer und Autor: [Das Schriftfeld ausfüllen](documenting-a-project.md#2-das-schriftfeld-ausfullen).
- **Datei → Projekteinstellungen** enthält die Regeln dieses Projekts: Symbolnorm, Raster, Simulationsschritt, wie BMK angezeigt werden, das Blattformat neuer Blätter, die Zonengröße und wie streng jede Schaltungsprüfung ist.

Beides wird im Projekt gespeichert und reist mit der Datei.

## Automatische Speicherung

Während Sie arbeiten, speichert die App im Hintergrund eine Kopie jedes geänderten Projekts, standardmäßig alle 2 Minuten. Ihre eigene Datei bleibt dabei unberührt.

Das Intervall ändern Sie unter **Extras → Einstellungen → Allgemein → Bearbeiten** mit *Intervall der automatischen Speicherung in Minuten*. 0 schaltet die automatische Speicherung aus.

## Nach einem Absturz Arbeit zurückholen

Wurde die App unerwartet beendet, öffnet der nächste Start das Fenster **Projekte wiederherstellen**. Es listet jedes Projekt mit Änderungen, die nicht gespeichert wurden.

<figure markdown="span">
  ![Das Fenster Projekte wiederherstellen mit zwei Projekten mit ungespeicherten Änderungen, eines als Datei gespeichert und eines noch nicht gespeichert, den Spalten Projekt, Zustand, Datei und Gespeichert und den Schaltflächen Wiederherstellen, Verwerfen und Später](../assets/media/light/recover-projects.png){ width="640" }
</figure>

Die Spalte **Zustand** sagt, welche Fassung Sie bekommen:

- **Ungespeicherte Änderungen**: Ihre Arbeit bis zur letzten automatischen Speicherung.
- **Mit den nicht übernommenen Änderungen der KI**: einschließlich einer KI-Änderung, die Sie noch nicht übernommen hatten.
- **Vor der KI-Änderung**: Ihre Arbeit vor dieser KI-Änderung.

Für jedes Projekt wählen Sie:

- **Wiederherstellen** öffnet die automatische Speicherung. Speichern Sie danach, damit die Arbeit in Ihrer Datei landet.
- **Verwerfen** löscht die automatische Speicherung.
- **Später** behält sie. Das Fenster fragt beim nächsten Start erneut.

Nach dem Absturz können Sie auch einen Bericht senden: [Ein Problem melden](bug-reports.md).

## Verwandte Seiten

- [Navigation](navigation.md)
- [Mit mehreren Dokumenten arbeiten](several-documents.md)
- [Ein Projekt dokumentieren](documenting-a-project.md)
- [Blöcke](blocks.md)
