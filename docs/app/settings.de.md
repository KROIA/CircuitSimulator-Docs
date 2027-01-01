---
title: "Einstellungen und Darstellung"
description: "Farbschema, Raster, Sprache, Tastenkürzel und die übrigen Einstellungen von Circuit Simulator ändern."
---

# Einstellungen und Darstellung

Die Einstellungen gehören Ihnen, nicht einem Projekt. Sie gelten für jedes Projekt, das Sie auf diesem PC öffnen.

Regeln, die zu einem einzelnen Projekt gehören, etwa sein Raster oder seine Symbolnorm, stehen dagegen unter **Datei → Projekteinstellungen**: [Projekte, Blätter und Seiten](projects.md#projekteigenschaften-und-projekteinstellungen).

## Die Einstellungen öffnen

1. Wählen Sie **Extras → Einstellungen**.
2. Links steht ein Baum mit Seiten. Ein Klick auf eine Seite zeigt ihre Einstellungen.
3. Sie suchen eine bestimmte Einstellung? Tippen Sie ein Wort in das Filterfeld oben.
4. **Speichern** übernimmt Ihre Änderungen, **Abbrechen** verwirft sie.

Eine Schaltfläche setzt die Einstellungen der angezeigten Seite auf ihre Standardwerte zurück. Schließen Sie das Fenster mit Änderungen, fragt es: *Die geänderten Einstellungen speichern?*

![Das Fenster Einstellungen mit der Seite Tastenkürzel](../assets/media/light/keyboard-settings-shortcuts.png)

## Allgemein

- **Bearbeiten:** wie viele Rückgängig-Schritte die App behält (*0 = unbegrenzt*), das Intervall der automatischen Speicherung in Minuten (*0 = aus*) und *Linkes Ziehen auf freier Fläche verschiebt die Ansicht*. Ist dieser Schalter an, ziehen Sie den Auswahlrahmen mit ++"Umschalt"++ + Ziehen oder mit der rechten Maustaste auf.
- **Datenordner:** wo Ihre Projekte und die Beispiele liegen. Leer heißt: der Standardordner.
- **Sprache:** Deutsch oder Englisch. Die neue Sprache erscheint nach dem nächsten Start. **Extras → Sprache...** öffnet diese Seite direkt.
- **Aktualisierungen:** ob die App bei jedem Start nach einer neuen Version sucht. **Jetzt prüfen** sucht sofort.
- **Skripte** und **Lizenz** haben eigene Seiten. Siehe [Automatisieren mit Skripten](automation-with-scripts.md) und [Funktionen](../features/index.md).

## Darstellung

![Die Seiten unter Darstellung](../assets/media/light/settings-appearance.png)

- **Oberfläche:** das Farbschema (**System**, **Hell** oder **Dunkel**) und die Größe der Oberfläche (100 bis 200 %, ab dem nächsten Start). Schneller wechseln Sie das Farbschema über **Ansicht → Farbschema**.
- **Raster:** Punkte oder Linien, und ob das Raster mit exportiert wird.
- **Leitungen:** die Linienbreite von Leitungen und Anschlüssen.
- **Leitungsstile:** Farbe, Breite und Muster der Leitungen für Bit-, Integer- und Real-Signale.
- **Kontaktspiegel:** die Größe der Kontaktspiegel unter den Spulen. Eine Änderung gilt für das offene Projekt und für neue Projekte.
- **Rahmen:** die Zeichnungsrahmen jedes Blattformats. Siehe [Eigene Rahmen](page-frames.md).

## Simulation

- **Allgemein:** ob Bauteile, die über ihre Nennwerte hinaus betrieben werden, kaputtgehen wie ein echtes Bauteil. Außerdem: ob Wechselspannung während der Simulation pulsiert, und der farbige Rand um die Zeichenfläche, solange eine Simulation läuft.
- **Simulationsfarben:** Farbe und Linienbreite jedes benannten Signals während der Simulation.

## Tastenkürzel

Hier steht jeder Befehl mit einer Taste, sortiert nach Themen: Datei, Bearbeiten, Ansicht, Fenster, Navigation, Werkzeuge, Bauteile und weitere.

- Die Seite **Tastenkürzel** selbst zeigt alle Tastenkürzel in einer Tabelle: **Befehl**, **Tastenkürzel** und **Seite**. Ein Doppelklick auf eine Zeile öffnet ihre Seite.
- **Konflikte** darunter listet Tasten, die zwei Befehle teilen. Geben Sie einem der beiden eine andere Taste.
- Um eine Taste zu ändern, klicken Sie in ihr Feld und drücken die neuen Tasten. Das **X** neben dem Feld leert es.

**Hilfe → Tastenkürzel** öffnet diese Seite ebenfalls.

## Bibliotheken

**Bibliotheksordner** listet die Ordner, in denen die App nach Ihren Bibliotheken sucht. **Extras → Bibliotheken → Ordner verwalten...** öffnet diese Seite. Siehe [Bibliotheken](libraries.md).

## KI-Assistent

Hier schalten Sie den KI-Assistenten ein, legen fest, ob er nur lesen oder auch ändern darf, und setzen die Grenzen einer Anfrage. **Anbieter-Einstellungen...** richtet die Verbindung zum KI-Anbieter ein.

![Die Einstellungen des KI-Assistenten](../assets/media/light/settings-ai.png)

Am einfachsten geht es über **Extras → KI-Assistent...**: Beim ersten Mal führt es Sie durch die Einrichtung. Siehe [Mit dem KI-Assistenten arbeiten](ai-assistant.md).

Manche Seiten gehören zu einer lizenzierten Funktion. Ohne die Lizenz sind sie zu sehen, lassen sich aber nicht ändern.

## Verwandte Seiten

- [Navigation](navigation.md)
- [Mit dem KI-Assistenten arbeiten](ai-assistant.md)
- [Bibliotheken](libraries.md)
