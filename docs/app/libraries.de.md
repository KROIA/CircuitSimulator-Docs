---
title: "Bibliotheken"
description: "Bauteile im Bauteilbrowser finden, eigene Bibliotheken anlegen, Bauteile zwischen ihnen verschieben und aktuell halten."
---

# Bibliotheken

Eine **Bibliothek** ist eine Datei mit Bauteilen, Blöcken, Rahmen und Baugruppen, die Sie in vielen Projekten wiederverwenden. Zeichnen Sie ein besonderes Relais einmal, speichern Sie es in Ihrer Bibliothek, und jedes neue Projekt kann es setzen.

Ein Projekt behält eine eigene Kopie jedes Bibliothekselements, das es verwendet. Deshalb öffnet es sich auf einem anderen PC genauso, auch wenn dieser PC andere Bibliotheken hat.

## Ihre Bibliotheken

- **Mitgelieferte Bibliotheken:** *Elektrik-Grundlagen*, *Logik-Grundlagen* und *SPS-Grundlagen* sowie die *Mitgelieferten Rahmen*. Sie kommen mit der App und sind schreibgeschützt.
- **Eigene Bibliotheken:** `.cslib`-Dateien in Ihren Bibliotheksordnern. *Meine Bibliothek* ist meist die erste.
- **Meine Rahmen:** Ihre eigenen Zeichnungsrahmen. Siehe [Eigene Rahmen](page-frames.md).

## Ein Bauteil finden

Das Bibliotheks-Panel zeigt die Bibliotheken des Editors, in dem Sie gerade arbeiten:

- Auf einem Elektrik-Blatt ist es der **Bauteilbrowser**.
- Im Tab eines Bauteils die **Bauteilbibliothek** mit den Bauteilen und Blöcken Ihrer Bibliotheken.
- Im Tab eines Rahmens die **Rahmenbibliothek**.
- Im Tab einer Szene oder Baugruppe die **Baugruppenbibliothek**.

Mit ++slash++ springen Sie in das Filterfeld oben (**Bauteil suchen**, **Rahmen suchen**, **Baugruppe suchen**). Tippen Sie ein paar Buchstaben und ziehen Sie das Bauteil aufs Blatt.

![Die Bauteilbibliothek](../assets/media/light/library-browser-parts.png)

Jedes Element zeigt **Name**, **Revision** und **Status**:

| Status | Bedeutung |
|---|---|
| **Verknüpft** | Die Kopie im Projekt gleicht der Kopie in der Bibliothek. |
| **Abgelehnt** | Sie haben entschieden, die Kopie des Projekts zu behalten. |
| **Auf beiden Seiten geändert** | Projekt und Bibliothek haben dieses Element beide geändert. |

Ein Rechtsklick auf ein Element bietet **Öffnen**, **Revisionen anzeigen...**, **Umbenennen...**, **Entfernen** und **Element exportieren...**. Umbenennen und Entfernen gehen nur in einer Bibliothek, die Sie beschreiben dürfen. **Entfernen** fragt vorher und behält eine Sicherungskopie des Elements.

## Die erste eigene Bibliothek

Vorbereiten müssen Sie nichts. Speichern Sie ein Bauteil, und die Bibliothek entsteht von selbst:

1. Öffnen Sie das Bauteil, den Rahmen oder die Baugruppe, die Sie behalten wollen.
2. Klicken Sie in dessen Tab auf **In Bibliothek speichern...**.
3. Haben Sie noch keine Bibliothek, bietet die Liste **Meine Bibliothek (neu)** an.
4. Schreiben Sie einen kurzen Änderungshinweis, etwa *erste Fassung*, und klicken Sie auf **Speichern**.

Das Element steht jetzt in Ihrer Bibliothek, und jedes Projekt kann es nutzen. Die Statusleiste sagt, welche Bibliothek es bekommen hat.

Eine Bibliothek können Sie auch gezielt anlegen: **Datei → Neu → Bibliothek...** oder **Extras → Bibliotheken → Neue Bibliothek...**. Wählen Sie Namen und Ort. Die App nimmt die Bibliothek in Ihre Bibliotheken auf.

## Eine fremde Bibliothek nutzen

Eine Kollegin oder eine Lehrkraft hat Ihnen eine `.cslib`-Datei gegeben? Wählen Sie **Extras → Bibliotheken → Vorhandene Bibliothek hinzufügen...**. Die App fragt, wie:

- **Am Ort verwenden:** Der Ordner der Datei kommt zu Ihren Bibliotheksordnern. Änderungen, die dort gespeichert werden, etwa auf einem gemeinsamen Laufwerk, erreichen Sie.
- **In meinen Bibliotheksordner kopieren:** Sie erhalten eine eigene Kopie. Spätere Änderungen am Original erreichen sie nicht.

## Projekt und Bibliotheken abgleichen

Beim Öffnen eines Projekts vergleicht die App seine Bibliothekselemente mit den Bibliotheken auf diesem PC. Gibt es Unterschiede, öffnet sich das Fenster **Bibliotheksabgleich**.

![Das Fenster Bibliotheksabgleich](../assets/media/light/library-sync.png)

Sie müssen nichts tun: Das Projekt bringt seine eigenen Kopien mit und funktioniert so, wie es ist. **Später entscheiden** ändert nichts.

Wollen Sie gleich entscheiden, bietet jede Zeile eine Aktion:

| Status | Vorgeschlagene Aktion |
|---|---|
| **Gleich** | nichts zu tun |
| **Nicht in Ihren Bibliotheken** | **Zu meinen Bibliotheken hinzufügen** |
| **Neuer im Projekt** | **Meine Bibliothek aktualisieren** |
| **Neuer in Ihrer Bibliothek** | **Das Projekt aktualisieren** |
| **Auf beiden Seiten geändert** | **Ablehnen**, **Meine ersetzen (Sicherung bleibt)** oder **Beide behalten** |

**Ablehnen** verliert nichts: Das Projekt behält seine Kopie, Ihre Bibliothek bleibt, wie sie ist. **Anwenden** führt die Aktionen aus. **Was bedeutet das?** erklärt das Fenster.

Selbst öffnen Sie das Fenster mit **Extras → Bibliotheken → Nach Bibliotheksaktualisierungen suchen**.

Wie eine Lehrkraft und eine Klasse das Schritt für Schritt nutzen: [Eine Bibliothek mit der Klasse teilen](library-sharing.md).

## In Bibliothek speichern, aktualisieren und lokal machen

Im Tab eines Bauteils, Rahmens oder einer Baugruppe hat das Menüband diese Bibliotheks-Schaltflächen:

- **In Bibliothek speichern...** speichert das Element mit einem Änderungshinweis. Ein geändertes Element bekommt die nächste Revision.
- **Aus Bibliothek aktualisieren** übernimmt die neuere Fassung der Bibliothek.
- **Lokal machen** trennt die Verbindung zur Bibliothek. Das Element gehört dann nur noch dem Projekt.
- **Revisionen** öffnet den Verlauf des Elements.

Solange eine KI-Änderung auf Ihre Entscheidung wartet, wird **In Bibliothek speichern...** abgelehnt. Übernehmen oder verwerfen Sie die KI-Änderung zuerst.

## Der Verlauf eines Elements

**Revisionen** zeigt jede gespeicherte Revision eines Elements, die neueste zuerst, mit ihrem Änderungshinweis. Die Spalte **Zustand** zeigt, welche Revision in diesem Dokument, in der Bibliothek und in jeder Sicherungskopie steckt.

![Das Fenster Revisionen](../assets/media/light/library-history.png)

- **Vergleichen** zeigt, welche Felder sich unterscheiden.
- **Als neue Revision wiederherstellen** holt eine ältere Revision als neueste zurück. Verloren geht nichts: Der ersetzte Stand kommt vorher in eine Sicherungskopie.

## Extras → Bibliotheken

| Eintrag | Was er tut |
|---|---|
| **Neue Bibliothek...** | Legt eine leere Bibliothek an einem Ort Ihrer Wahl an und nimmt sie in Ihre Bibliotheken auf. |
| **Vorhandene Bibliothek hinzufügen...** | Fügt eine Bibliotheksdatei hinzu, die Sie schon haben. |
| **Bibliothek öffnen...** | Öffnet eine Bibliothek in einem Tab, um sie anzusehen oder Elemente umzubenennen und zu entfernen. |
| **Nach Bibliotheksaktualisierungen suchen** | Öffnet das Fenster **Bibliotheksabgleich** für das offene Projekt. |
| **Block in Bibliothek exportieren...** | Schreibt einen Block in eine Bibliothek. Siehe [Blöcke](blocks.md). |
| **Ordner verwalten...** | Öffnet die Einstellungen bei den Bibliotheksordnern. Siehe [Einstellungen und Darstellung](settings.md). |

## Verwandte Seiten

- [Eine Bibliothek mit der Klasse teilen](library-sharing.md)
- [Eigene Bauteile erstellen](custom-parts.md)
- [Eigene Rahmen](page-frames.md)
- [Blöcke](blocks.md)
