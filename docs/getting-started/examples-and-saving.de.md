---
title: "Beispiele und Speichern"
description: "Die Beispielprojekte öffnen, eigene Projekte als .csim-Datei speichern und Arbeit aus einer automatischen Speicherung zurückholen."
---

# Beispiele und Speichern

## Ein Beispiel öffnen

Circuit Simulator bringt Beispielprojekte mit. Sie finden sie an zwei Stellen:

- auf der **Startseite** (sie erscheint, solange kein Projekt offen ist), rechts nach Themen geordnet; ein Klick öffnet ein Beispiel;
- im Menü **Datei › Beispiel öffnen**, mit einem Untermenü pro Thema: **Erste Schritte**, **Elektrik**, **Logik**, **SPS**, **Szenen und Maschinen** und **Übungen**.

![Datei › Beispiel öffnen mit den Untermenüs der Themen](../assets/media/light/file-open-example.png)

Beginnen Sie mit **Selbsthaltung (hier beginnen)**. Die Notiz auf dem Blatt erklärt, was Sie drücken und was dann passiert. Mit der ++"Leertaste"++ starten Sie die Simulation; dann klicken Sie auf die Taster.

Ein Beispiel öffnet sich als neues, unbenanntes Projekt. Sie können es beliebig ändern: Das Beispiel selbst bleibt, wie es ist. Um Ihre Fassung aufzuheben, speichern Sie sie unter einem eigenen Namen.

## Projekte speichern und öffnen

- **Datei › Speichern** (++"Strg"+s++) speichert das Dokument des aktiven Tabs. Beim ersten Mal fragt Circuit Simulator nach einem Namen und einem Ordner.
- **Datei › Speichern unter** speichert es unter einem neuen Namen.
- **Datei › Öffnen...** (oder **Öffnen...** auf der Startseite) öffnet ein Projekt, eine Bibliothek, ein Bauteil, einen Rahmen, eine Baugruppe oder eine Szenendatei.
- **Datei › Zuletzt geöffnet** und die Liste auf der Startseite zeigen die zuletzt geöffneten Dateien.

Ein Projekt ist eine `.csim`-Datei mit allen seinen Blättern. Die Dialoge **Öffnen** und **Speichern** beginnen in Ihrem Datenordner, anfangs `Dokumente\CircuitSimulator\`. Ändern können Sie ihn unter **Extras › Einstellungen › Allgemein › Datenordner**.

## Automatisches Speichern und Wiederherstellen

Circuit Simulator speichert alle 2 Minuten eine Kopie Ihrer ungespeicherten Änderungen. Das Intervall stellen Sie unter **Extras › Einstellungen › Allgemein › Bearbeiten** ein (*Intervall der automatischen Speicherung in Minuten (0 = aus)*). Diese Kopie überschreibt nie Ihre eigene Datei.

Wurde Circuit Simulator nicht richtig beendet, zeigt der nächste Start **Projekte wiederherstellen** mit den Projekten, die ungespeicherte Änderungen hatten:

- **Wiederherstellen** öffnet das gewählte Projekt aus seiner automatischen Speicherung. Speichern Sie es, um die Änderungen zu behalten.
- **Verwerfen** löscht die gewählten automatischen Speicherungen.
- **Später** behält sie; der nächste Start bietet sie wieder an.

## Verwandte Seiten

- [Ihre erste Schaltung](first-circuit.md): eine eigene Schaltung zeichnen.
- [Updates](updates.md): wie Circuit Simulator auf eine neue Version hinweist.
