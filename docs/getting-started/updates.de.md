---
title: "Updates"
description: "Wie Circuit Simulator nach Updates sucht, eine neue Version installiert und die Neuerungen zeigt."
---

# Updates

## Die Suche bei jedem Start

Einige Sekunden nachdem sich das Fenster geöffnet hat, prüft Circuit Simulator, ob eine neuere Version veröffentlicht ist. Die Suche läuft im Hintergrund und hält Ihre Arbeit nie auf. Ohne Netzwerkverbindung passiert nichts: keine Meldung und kein Dialog. Vorabversionen werden nie angeboten.

Um selbst zu suchen, wählen Sie **Hilfe › Nach Aktualisierungen suchen**. Die Statusleiste zeigt das Ergebnis.

## Die Update-Schaltfläche

Gibt es eine neuere Version, erscheint oben rechts im Fenster, rechts neben den Tabs des Menübands, eine kleine grüne Download-Schaltfläche. Ihr Tooltip nennt die neue und die installierte Version. Ein Klick öffnet nur ihr Menü; heruntergeladen wird erst, wenn Sie einen Eintrag wählen:

- **Neuerungen in** *Version*...: die Änderungen aller Versionen zwischen Ihrer und der neuen, mit Filtern und einer Suche.
- *Version* **herunterladen und installieren**: holt das Update (siehe unten).
- **Release-Seite öffnen**: öffnet die Veröffentlichung in Ihrem Browser.

## Ein Update installieren

Bei einem installierten Circuit Simulator fragt **herunterladen und installieren** zuerst, ob Sie Ihre Änderungen speichern möchten, wie beim Beenden. Dann lädt es die Setup-Datei der neuen Version herunter und zeigt den Fortschritt. Circuit Simulator prüft die Datei gegen die veröffentlichte Prüfsumme; stimmt sie nicht, wird nichts installiert. Danach startet das Setup, und Circuit Simulator schließt sich. Das Setup aktualisiert die Installation an Ort und Stelle und behält Ihre Einstellungen, Ihren Datenordner und die Beispiele. Danach startet die neue Version und öffnet das Projekt, das Sie offen hatten, sofern es in einer Datei gespeichert war.

Bei einem portablen Ordner öffnet Circuit Simulator stattdessen die Release-Seite. Laden Sie dort das neue ZIP-Archiv herunter und entpacken Sie es in einen neuen Ordner.

## Einstellungen

**Extras › Einstellungen › Allgemein › Aktualisierungen**:

- **Bei jedem Start nach Aktualisierungen suchen**: anfangs eingeschaltet.
- **Jetzt prüfen**: sucht sofort, auch wenn die Suche beim Start ausgeschaltet ist.

## Verwandte Seiten

- [Erste Schritte](index.md): Circuit Simulator installieren.
- [Beispiele und Speichern](examples-and-saving.md): die Beispiele öffnen und Projekte speichern.
