---
title: "Erste Schritte"
description: "Circuit Simulator unter Windows installieren, zum ersten Mal starten und den Weg zur ersten laufenden Schaltung finden."
---

# Erste Schritte

!!! note "Zu dieser Version"
    Diese Seiten beschreiben Circuit Simulator 0.23. Der Download kann noch eine ältere Version sein. Manche der beschriebenen Funktionen kommen dann erst mit der nächsten Veröffentlichung.

Dieser Abschnitt führt Sie vom Download bis zur ersten laufenden Schaltung. Sie brauchen einen Windows-PC (Windows 10 oder 11, 64 Bit). Elektrische Schaltungen und digitale Logik sind kostenlos und brauchen keine Lizenz.

## Circuit Simulator installieren

1. Laden Sie das Installationsprogramm herunter: [Download für Windows (@@LATEST_VERSION@@)](@@DOWNLOAD_URL@@). Die Datei heißt `CircuitSim-Setup-<Version>.exe`.
2. Starten Sie es. Es installiert Circuit Simulator nur für Sie in `%LOCALAPPDATA%\Programs\CircuitSimulator\`. Ein Administrator kann stattdessen für alle Benutzer in `Program Files` installieren.
3. Auf der Seite **Datenordner** legen Sie fest, wo Ihre Projekte und die Beispielprojekte liegen. Vorgabe ist `Dokumente\CircuitSimulator\`. Die Dialoge **Öffnen** und **Speichern** beginnen dort, und Circuit Simulator kopiert die Beispielprojekte in den Unterordner `Examples\`.
4. Wählen Sie, ob sich `.csim`-Projektdateien mit Circuit Simulator öffnen und ob ein Symbol auf dem Desktop erscheint. Dann schließen Sie die Installation ab.

Ein neueres Installationsprogramm aktualisiert die vorhandene Installation an Ort und Stelle. Das Deinstallieren (Windows-**Einstellungen › Apps**) entfernt das Programm; der Datenordner mit Ihren Projekten bleibt erhalten.

## Zum ersten Mal starten

Startet Circuit Simulator ohne Projekt, füllt die **Startseite** das Fenster:

![Die Startseite: links Start, Zuletzt verwendet, Übungen und Hilfe, rechts die Beispiele nach Themen](../assets/media/light/start-page.png)

- **Neues Elektrik-Projekt**, **Neues Logik-Projekt** und **Neues SPS-Projekt** beginnen ein leeres Projekt.
- **Öffnen...** und die Liste der zuletzt geöffneten Dateien öffnen Ihre eigenen Projekte.
- Rechts stehen die Beispiele nach Themen. Ganz oben steht **Selbsthaltung (hier beginnen)**: eine kleine Steuerschaltung, die Sie sofort laufen lassen können.
- **Übung öffnen...** öffnet eine Übungsdatei von Ihrer Lehrkraft; **Neue Übung** beginnt eine für Ihre Lernenden.
- **Erste Schritte** zeigt die eingebaute Anleitung *Ihre erste Schaltung*. Sie funktioniert auch ohne Internet.

Beim Start fragt Circuit Simulator nicht nach einer Lizenz. KI-Assistent, SPS, Szenen und Baugruppen sowie das Erstellen von Übungen brauchen eine kostenlose Lizenzdatei (**Hilfe › Lizenz...**). Alles andere braucht keine.

!!! tip "Hilfe auf Tastendruck"
    ++f1++ öffnet die Hilfe zum Editor, in dem Sie gerade arbeiten, mit einem Link auf die passende Seite dieser Website.

## Wie es weitergeht

1. [Ihre erste Schaltung](first-circuit.md): eine Selbsthaltung zeichnen, zuordnen und starten, Schritt für Schritt.
2. [Ein Rundgang durch das Fenster](tour.md): wozu Menüs, Menüband und Panels da sind.
3. [Leitungen zeichnen und bearbeiten](../app/drawing.md): Bauteile platzieren, Leitungen zeichnen, verschieben und ändern.
4. [Beispiele und Speichern](examples-and-saving.md): die Beispiele öffnen und eigene Projekte speichern.

## Verwandte Seiten

- [Updates](updates.md): wie Circuit Simulator auf eine neue Version hinweist.
- [Funktionen](../features/index.md): was kostenlos ist und was eine Lizenz braucht.
