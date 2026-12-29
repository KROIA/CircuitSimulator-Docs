---
title: "Mit dem KI-Assistenten arbeiten"
description: "Den optionalen KI-Assistenten einschalten, einen Anbieter wählen, Fragen zum Projekt stellen und Schaltungen bauen lassen, die Sie übernehmen oder verwerfen."
---

# Mit dem KI-Assistenten arbeiten

Circuit Simulator enthält einen optionalen KI-Assistenten. In einem Chat-Fenster stellen Sie ihm Fragen zu Ihrem Projekt. Im Bearbeitungsmodus baut und ändert er auch Schaltungen. Ob seine Änderungen bleiben, entscheiden immer Sie.

Der Assistent ist **anfangs ausgeschaltet**. Solange er aus ist, baut Circuit Simulator für ihn keine Verbindung auf.

## 1. Einen Anbieter wählen

1. Öffnen Sie **Einstellungen → KI-Assistent** und setzen Sie den Haken bei **KI-Assistent aktivieren**.
2. Öffnen Sie im Menüband **Werkzeuge → KI → KI-Einstellungen**.
3. Wählen Sie einen der drei Anbieter:
   - **Ollama (lokale Modelle)** läuft auf Ihrem Rechner. Installieren Sie [Ollama](https://ollama.com) und laden Sie ein Modell, zum Beispiel mit `ollama pull qwen3`. Wählen Sie es dann in der Liste **Modell** aus. Circuit Simulator fordert bei Ollama einen ausreichend großen Kontext an (bis zu 65 536 Token). Ist das Modell zu langsam oder lädt es nicht, stellen Sie im Tab **Kontext** eine kleinere **Kontextgrenze** ein (mindestens etwa 16 000).
   - **Claude-Abonnement (Claude-Code-Anmeldung)**: Installieren Sie Claude Code, starten Sie `claude` einmal in einem Terminal und melden Sie sich an. Ein Schlüssel ist nicht nötig.
   - **OpenAI-kompatibler Server**: LM Studio, llama.cpp, vLLM oder ein gehosteter Dienst. Tragen Sie die Adresse, das Modell und bei Bedarf den API-Schlüssel ein.
4. Klicken Sie auf **Anwenden**.

**API-Schlüssel** speichert Circuit Simulator verschlüsselt für Ihr Windows-Benutzerkonto in `QtLLM\credentials.json` im Einstellungsordner. In der Einstellungsdatei oder in einem Projekt landen sie nie. Ist die Umgebungsvariable `OPENAI_API_KEY` gesetzt, hat sie Vorrang vor dem gespeicherten Schlüssel.

## 2. Nur lesen und Bearbeitungsmodus

- **Nur lesen** (Standard): Der Assistent liest das Projekt und erklärt es, zeigt auf Bauteile im Blatt und führt eigene, private Simulationen aus.
- **Bearbeitungsmodus**: Zusätzlich platziert, verbindet und ändert er Bauteile, legt Blätter an und kann Ihre Simulation steuern.

Umschalten können Sie mit der Schaltfläche **Bearbeitungsmodus** unter **Werkzeuge → KI**.

## 3. Eine Frage stellen

Öffnen Sie den **KI-Chat** und fragen Sie zum Beispiel: *„Warum bleibt K1 nicht an, wenn ich S2 loslasse?“* Der Assistent liest die Netzliste und die Prüfmeldungen und antwortet. Nennt er ein Bauteil, kann er das Blatt öffnen und das Bauteil blinken lassen.

## 4. Eine Schaltung bauen lassen

1. Legen Sie ein neues Projekt an und schalten Sie in den **Bearbeitungsmodus**.
2. Bitten Sie: *„Erstelle eine Selbsthaltung für einen Motor: Motor 230 V AC, Steuerspannung 24 V DC.“*
3. Der Assistent setzt die Bauteile in Strompfade, verbindet sie, prüft die Schaltung und testet sie in einer privaten Simulation.
4. Alle seine Änderungen bilden zusammen eine **KI-Änderung**. Die Leiste über den Blättern zählt, was hinzugekommen, geändert und entfernt ist. Auf dem Blatt sind neue Bauteile grün umrandet, geänderte blau und entfernte gestrichelt.
5. Mit **Änderungen zeigen** gehen Sie die Änderungen einzeln durch. Danach klicken Sie auf **Übernehmen** oder **Verwerfen**.

Übernehmen macht die ganze KI-Änderung zu einem einzigen Rückgängig-Schritt. Verwerfen stellt das Projekt genau so wieder her, wie es vorher war.

Solange eine KI-Änderung aussteht, können Sie nicht bearbeiten, rückgängig machen oder simulieren und keine Dateien öffnen, schließen oder speichern. Übernehmen oder verwerfen Sie die Änderung zuerst.

![Die Leiste der KI-Änderung mit der Markierung auf dem Blatt](../assets/media/light/ai-edit-bar.png)

## 5. Wenn der Assistent nachfragt

Bevor der Assistent etwas löscht, das schon vorher da war, ein neues Projekt anlegt oder Ihre Simulation startet oder stoppt, fragt er nach: **Erlauben**, **Ablehnen** oder **Für diese Unterhaltung erlauben**. Was er selbst in der ausstehenden KI-Änderung hinzugefügt hat, darf er ohne Rückfrage löschen.

## 6. Private Simulation

Der Assistent testet eine Schaltung an einer Kopie Ihres Projekts. Er setzt Eingänge zu bestimmten Zeitpunkten (in Sekunden) und prüft Werte. Ihre eigene Simulation und Ihr Rückgängig-Verlauf bleiben dabei unberührt, und Sie können währenddessen weiterarbeiten.

## 7. Skripte

Für wiederkehrende Arbeit kann der Assistent ein kurzes JavaScript-Skript schreiben. Ein Skript, das etwas ändert, bekommen Sie zuerst zu sehen (**Run** oder **Decline**), es sei denn, es steht bereits eine KI-Änderung aus. Was das Skript ändert, wird Teil der KI-Änderung. Das Skript endet, wenn Sie abbrechen, den Chat leeren, die KI-Änderung übernehmen oder verwerfen oder das Projekt schließen.

## 8. Wiederherstellungspunkte und Abstürze

Vor jeder KI-Änderung legt Circuit Simulator einen Wiederherstellungspunkt des Projekts an. Stürzt Circuit Simulator ab, bietet der nächste Start **Projekte wiederherstellen** an: entweder den Stand **Vor der KI-Änderung** oder den Stand **Mit den nicht übernommenen Änderungen der KI**. Danach können Sie einen Fehlerbericht senden (**Hilfe → Fehlerbericht erstellen...**). Jeden Teil des Berichts sehen Sie, bevor er verschickt wird.

## 9. Datenschutz: was gesendet wird

Mit Ollama oder einem Server auf `localhost` verlässt nichts Ihren Rechner. Bei Claude Code oder einem anderen Rechner fragt Circuit Simulator vor der ersten Nachricht einmal nach. Danach sendet es:

- Ihre Nachrichten und den bisherigen Verlauf des Chats;
- die eingebauten Anweisungen, Ihre zusätzlichen Anweisungen und die Beschreibungen der Werkzeuge;
- die Ergebnisse der Werkzeuge mit Projektdaten (BMK, Bauteile, Parameter, Netze, Prüfmeldungen, Simulationsergebnisse);
- die Teile einer Datei im Projektordner, die der Assistent liest (siehe Abschnitt 11), und ein Bild oder eine PDF-Seite, die Sie in einer Nachricht genannt haben.

API-Schlüssel und andere Dateien werden nie gesendet.

## 10. Eine Aufgabe an einen anderen Reiter übergeben

Jeder Reiter hat seine eigene Unterhaltung. Manche Arbeit gehört in einen anderen Editor. Darum kann der Assistent eine Aufgabe an den passenden Reiter **übergeben**:

- an einen Bauteil-, Rahmen- oder Bibliotheksreiter: Der Reiter erledigt die Aufgabe, und seine Antwort kommt als eine Zeile zurück: *Ergebnis von „…“: …*;
- an eine **Szene** (eine neue oder eine des Projekts), eine **Baugruppe** des Projekts (eine neue, eine vorhandene oder eine Baugruppendatei) oder das **SPS-Programmblatt** einer CPU: Der Reiter arbeitet an der Aufgabe und **berichtet** danach **zurück**. Circuit Simulator wechselt zurück zum ersten Reiter, sein Chat zeigt *Bericht von „…“: …*, und der erste Reiter setzt seine Aufgabe fort.

Ein Beispiel: Auf dem SPS-Programmblatt der Fußgängerampel bitten Sie *„Erstelle eine Szene mit einer Straße, einer Autoampel und einer Fußgängerampel, die dem Programm folgen.“* Das Programmblatt übergibt die Szene an einen neuen Szenen-Reiter. Der Assistent der Szene zeichnet die Straße, übergibt eine eigene Fußgängerampel an einen neuen Baugruppen-Reiter, platziert die Teile, sobald dieser zurückberichtet, und verknüpft sie mit den Ausgängen der SPS. Danach berichtet er an das Programmblatt.

Die Änderungen all dieser Reiter gehören zur KI-Änderung des Projekts: Sie übernehmen oder verwerfen sie einmal. Jeder Reiter hat sein eigenes **Für diese Unterhaltung erlauben**. Damit die Kosten im Rahmen bleiben, ist eine Kette kurz: Ein Reiter, der eine Aufgabe bekommen hat, darf sie noch einmal weitergeben, eine Aufgabe geht nie an den Reiter zurück, der sie übergeben hat, eine Anfrage startet höchstens 6 Übergaben, bis Sie wieder schreiben, und eine übergebene Aufgabe, die mehr als 500 000 Token braucht, wird angehalten. Im Modus **Nur lesen** übergibt der Assistent nur an Reiter oder Elemente, die es schon gibt.

In einem Szenen-Reiter zeichnet der Assistent auch die eigenen Formen der Szene (eine Straße, einen Boden, Beschriftungen) und platziert und verknüpft Szenenteile.

## 11. Dateien im Projektordner

Ist das Projekt gespeichert, kann der Assistent die Projekte, Bibliotheken, Baugruppen, Szenen und Rahmen (`.csim`, `.cslib`, `.csasm`, `.csscene`, `.csframe`) im Projektordner und seinen Unterordnern auflisten und lesen. Er liest sie nur. Dateien außerhalb des Ordners, Pfade über eine Verknüpfung oder Junction in einen anderen Ordner und Dateien über 8 MB lehnt er ab. Um eine Szenendatei ins Projekt zu holen, nimmt er **Datei → Szenendatei zum Projekt hinzufügen...**, und Sie bestätigen es.
