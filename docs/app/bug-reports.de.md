---
title: "Ein Problem melden"
description: "Einen Fehlerbericht mit Projekt und Protokoll erstellen, eine Rückmeldung senden und was nach einem Absturz passiert."
---

# Ein Problem melden

Wenn etwas schiefgeht, können Sie dem Entwickler direkt aus Circuit Simulator einen Bericht schicken. Sie brauchen dafür kein Konto und kein E-Mail-Programm.

Circuit Simulator stellt den Bericht zuerst auf Ihrem Computer zusammen und zeigt Ihnen jeden Teil davon. **Gesendet wird erst, wenn Sie auf Senden klicken.**

## Einen Fehlerbericht erstellen

1. Wählen Sie **Hilfe › Fehlerbericht erstellen...**.
2. Das Fenster listet die Teile des Berichts. Unter jedem Teil sehen Sie die genauen Dateien und ihre Größe.
3. Entfernen Sie den Haken bei jedem Teil, den Sie nicht senden wollen, zum Beispiel bei einem vertraulichen Projekt.
4. Schreiben Sie unter **Beschreibung**, was Sie getan haben, was passiert ist und was Sie erwartet hatten.
5. **E-Mail** ist freiwillig. Tragen Sie sie nur ein, wenn Sie Rückfragen zum Bericht möchten.
6. Klicken Sie auf **Senden**.

<figure markdown="span">
  ![Das Fenster Fehlerbericht erstellen mit dem geöffneten Beispiel Stern-Dreieck-Anlauf: die Teile Berichtsangaben, Geöffnetes Projekt (Schaltplan) und seine Bibliotheken, Protokolldateien und Zusammenfassung der Einstellungen mit ihren Dateien und Größen, die Schaltflächen Dateien hinzufügen..., Bildschirmfoto und Entfernen, eine Beschreibung, das leere Feld E-Mail sowie Senden, Nur Zip speichern und Abbrechen](../assets/media/light/bug-report-dialog.png){ width="700" }
</figure>

## Was im Bericht steht

| Teil | Inhalt |
|---|---|
| **Berichtsangaben** | Immer dabei: Version, System, Ihre Lizenz, die Hardware-ID dieses PCs und Ihre Beschreibung. |
| **Absturzbericht und Speicherabbild** | Der Bericht des letzten Absturzes. Nach einem Absturz angehakt. |
| **Geöffnetes Projekt (Schaltplan) und seine Bibliotheken** | Das Projekt, wie es gerade offen ist, mit ungespeicherten Änderungen, und Ihre eigenen Bibliotheken, aus denen seine Bauteile stammen. |
| **KI-Chatverlauf** | Der aktuelle Chat mit dem KI-Assistenten samt Werkzeugprotokoll. Nur angeboten, wenn es einen Chat gibt. |
| **Protokolldateien** | Von jeder Protokolldatei das letzte 1 MB. |
| **Zusammenfassung der Einstellungen** | Eine kurze Übersicht Ihrer Einstellungen, ohne Schlüssel und ohne Ordnernamen. |
| **Ihre Dateien** | Dateien, die Sie selbst hinzufügen. Sie werden unverändert gesendet. |

Warum Lizenz und Hardware-ID? Damit findet der Entwickler Ihre Lizenz und den PC, auf dem sie läuft. Ihr Produktschlüssel wird nie vollständig gesendet.

Protokolle und Absturzberichte können Ordnernamen enthalten. Ein Ordnername kann Ihren Windows-Benutzernamen enthalten.

API-Schlüssel und Tokens in Ihrer Beschreibung werden durch `[redacted]` ersetzt, bevor der Bericht gespeichert wird.

## Eigene Dateien anhängen

Ein Foto der echten Schaltung oder ein Beispielprojekt hilft oft weiter. Drei Schaltflächen unter der Liste fügen Dateien hinzu:

- **Dateien hinzufügen...** hängt beliebige Dateien an.
- **Bildschirmfoto** hängt ein Bild des Hauptfensters von Circuit Simulator an. Nur das Hauptfenster ist darauf zu sehen: nicht das Berichtsfenster, keine anderen Programme, nicht der Desktop.
- ++"Strg"+v++ hängt ein Bild aus der Zwischenablage an, etwa aus dem Windows-Snipping-Tool. In einem Textfeld fügt ++"Strg"+v++ weiterhin Text ein.

**Entfernen** nimmt die ausgewählte Datei wieder heraus.

Eine Datei darf höchstens 10 MB groß sein. Alle Ihre Dateien zusammen dürfen höchstens 25 MB groß sein, höchstens 20 Dateien.

**Ihre Dateien werden unverändert gesendet.** Circuit Simulator schaut nicht hinein. Hängen Sie nur an, was Sie teilen wollen.

## Senden oder speichern

- **Senden** speichert den Bericht als Zip und lädt ihn über eine verschlüsselte Verbindung hoch. Ein Fortschrittsbalken zeigt das Hochladen; **Abbrechen** hält es an. Ist der Bericht angekommen, erhalten Sie eine Referenznummer, und das Zip wird von Ihrem Computer gelöscht.
- **Nur Zip speichern** speichert das Zip, ohne es zu senden, zum Beispiel für den Anhang einer E-Mail.
- **Abbrechen** schließt das Fenster und schreibt nichts.

Klappt das Senden nicht, etwa ohne Netzwerk, bleibt das Zip erhalten. Die Meldung sagt, wo es liegt, und **Ordner öffnen** zeigt es. Die neuesten 10 Zips bleiben erhalten.

## Nach einem Absturz

Wurde Circuit Simulator unerwartet beendet, hilft Ihnen der nächste Start:

1. Zuerst bietet das Programm an, Ihre ungespeicherte Arbeit wiederherzustellen. Siehe [Projekte, Blätter und Seiten](projects.md#nach-einem-absturz-arbeit-zuruckholen).
2. Danach meldet es, dass es beim letzten Mal unerwartet beendet wurde.
3. **Bericht senden...** öffnet das Fenster für den Fehlerbericht, der Absturzbericht ist schon angehakt. Sie sehen trotzdem alles, bevor Sie senden.
4. **Schließen** sendet nichts.

## Eine Rückmeldung senden

Sie haben einen Wunsch, eine Idee oder eine Frage? **Hilfe › Rückmeldung senden...** schickt sie auf demselben Weg.

- **Kategorie:** Allgemein, Funktionswunsch, Fehler, Änderungswunsch, Bedienbarkeit, Frage, Dokumentation oder KI-Assistent.
- **Titel:** eine kurze Zusammenfassung. Bleibt er leer, wird die erste Zeile des Textes (höchstens 80 Zeichen) zum Titel.
- **Text:** Ihre Rückmeldung. Dieses Feld ist Pflicht.
- **E-Mail:** freiwillig.

Darunter zeigt dieselbe Liste der Teile, was angehängt wird. Nur das geöffnete Projekt ist angehakt. Haken Sie die anderen Teile nur an, wenn sie weiterhelfen.

## Datenschutz in Kürze

- Ohne Ihren Klick auf **Senden** geht nichts hinaus, und nur das, was die Liste zeigt.
- Ihre API-Schlüssel und Ihre Einstellungsdatei sind nie Teil eines Berichts.
- Ihre E-Mail-Adresse wird nur gesendet, wenn Sie eine eintragen.

## Verwandte Seiten

- [Projekte, Blätter und Seiten](projects.md)
- [Mit dem KI-Assistenten arbeiten](ai-assistant.md)
