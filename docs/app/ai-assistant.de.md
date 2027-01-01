---
title: "Mit dem KI-Assistenten arbeiten"
description: "Den optionalen KI-Assistenten einschalten, einen Anbieter wählen, Fragen zum Projekt stellen und Schaltungen bauen lassen, die Sie übernehmen oder verwerfen."
---

# Mit dem KI-Assistenten arbeiten

Circuit Simulator enthält einen optionalen KI-Assistenten. Im Panel **KI-Chat** stellen Sie ihm Fragen zu Ihrem Projekt. **Darf er ändern**, baut und ändert er auch Schaltungen. Ob seine Änderungen bleiben, entscheiden immer Sie.

Der Assistent ist **anfangs ausgeschaltet**. Solange er aus ist, baut Circuit Simulator für ihn keine Verbindung auf.

## 1. Einen Anbieter wählen

Beim ersten Mal wählen Sie im Menü **Extras › KI-Assistent...** oder im leeren Chat **Assistent einrichten...**. Die geführte Einrichtung **KI-Assistent einrichten** hat drei Schritte:

1. **Lizenz**: Der Assistent braucht eine Lizenzdatei mit der KI-Funktion. **Lizenz öffnen...** zeigt die Lizenzseite (auch **Hilfe › Lizenz...**).
2. **Anbieter**: Wählen Sie, welche KI antwortet, und klicken Sie auf **Verbindung testen**. Der Test fragt den Anbieter einmal, ob er antwortet, sendet keinen Prompt und sagt Ihnen, was fehlt (zum Beispiel, ob Ollama läuft, oder welches Modell Sie laden müssen).
3. **Modus**: **Nur lesen** oder **Darf ändern** (siehe Abschnitt 2).

**Chat öffnen** schaltet den Assistenten mit dieser Auswahl ein und öffnet den KI-Chat. Danach zeigt **Extras › KI-Assistent...** einfach den Chat.

Um den Anbieter später zu ändern, öffnen Sie im Menüband eines beliebigen Editors **Werkzeuge → KI → KI-Einstellungen** oder klicken auf das Zahnrad über dem Chat. Die Gruppe **Werkzeuge → KI** und die KI-Einträge im Menü Extras sind sichtbar, solange der Assistent eingeschaltet ist. Unter **Einstellungen → KI-Assistent** finden Sie den Schalter **KI-Assistent aktivieren**, den Modus und die Grenzen pro Anfrage; **Anbieter-Einstellungen...** öffnet dort ebenfalls die KI-Einstellungen. Die drei Anbieter:

   - **Ollama (lokale Modelle)** läuft auf Ihrem Rechner. Installieren Sie [Ollama](https://ollama.com) und laden Sie ein Modell, zum Beispiel mit `ollama pull qwen3`. Wählen Sie es dann in der Liste **Modell** aus. Circuit Simulator fordert bei Ollama einen ausreichend großen Kontext an (bis zu 65 536 Token). Ist das Modell zu langsam oder lädt es nicht, stellen Sie im Tab **Kontext** eine kleinere **Kontextgrenze** ein (mindestens etwa 16 000).
   - **Claude-Abonnement (Claude-Code-Anmeldung)**: Installieren Sie Claude Code, starten Sie `claude` einmal in einem Terminal und melden Sie sich an. Ein Schlüssel ist nicht nötig.
   - **OpenAI-kompatibler Server**: LM Studio, llama.cpp, vLLM oder ein gehosteter Dienst. Tragen Sie die Adresse, das Modell und bei Bedarf den API-Schlüssel ein.

Klicken Sie in den KI-Einstellungen zum Schluss auf **Anwenden**.

**API-Schlüssel** speichert Circuit Simulator verschlüsselt für Ihr Windows-Benutzerkonto in `QtLLM\credentials.json` im Einstellungsordner. In der Einstellungsdatei oder in einem Projekt landen sie nie. Ist die Umgebungsvariable `OPENAI_API_KEY` gesetzt, hat sie Vorrang vor dem gespeicherten Schlüssel.

## 2. Nur lesen oder Darf ändern

- **Nur lesen** (Standard): Der Assistent liest das Projekt und erklärt es, zeigt auf Bauteile im Blatt und führt eigene, private Simulationen aus. Er ändert nichts.
- **Darf ändern**: Zusätzlich platziert, verbindet und ändert er Bauteile, legt Blätter an und kann Ihre Simulation steuern. Seine Änderungen warten auf Ihr **Übernehmen**.

Umschalten können Sie oben im KI-Chat (**Der Assistent:** *Nur lesen* / *Darf ändern*) oder mit **KI darf ändern** in der Gruppe **Werkzeuge → KI** des Menübands oder im Menü Extras.

## 3. Eine Frage stellen

Öffnen Sie den **KI-Chat**. Ein leerer Chat bietet drei Beispielanfragen zum offenen Editor an; ein Klick setzt eine davon in die Eingabe. Fragen Sie zum Beispiel: *„Warum bleibt K1 nicht an, wenn ich S2 loslasse?“* Der Assistent liest die Netzliste und die Prüfmeldungen und antwortet. Nennt er ein Bauteil, kann er das Blatt öffnen und das Bauteil blinken lassen. Unter jeder Antwort zeigt eine Zeile, wie lange sie gedauert und wie viele Token sie gebraucht hat (oder was sie gekostet hat).

Im Panel **Meldungen** klicken Sie mit der rechten Maustaste auf eine Meldung und wählen **Die KI zu dieser Meldung fragen**, um nach einem Prüfergebnis zu fragen.

Um einen Chat aufzuheben, nehmen Sie **Chat speichern**: als Text mit Formatierung (`.md`) oder als JSON mit dem Werkzeugprotokoll für einen Fehlerbericht.

## 4. Eine Schaltung bauen lassen

1. Legen Sie ein neues Projekt an und stellen Sie den Assistenten auf **Darf ändern**.
2. Bitten Sie: *„Erstelle eine Selbsthaltung für einen Motor: Motor 230 V AC, Steuerspannung 24 V DC.“*
3. Der Assistent setzt die Bauteile in Strompfade, verbindet sie, prüft die Schaltung und testet sie in einer privaten Simulation.
4. Alle seine Änderungen bilden zusammen eine **KI-Änderung**. Die Leiste über den Blättern zählt, was hinzugekommen, geändert und entfernt ist, und sagt, was auf Ihre Entscheidung wartet. Auf dem Blatt sind neue Bauteile grün umrandet, geänderte blau und entfernte gestrichelt.
5. Mit **Änderungen zeigen** gehen Sie die Änderungen einzeln durch. Danach klicken Sie auf **Übernehmen** oder **Verwerfen**.

Übernehmen macht die ganze KI-Änderung zu einem einzigen Rückgängig-Schritt. Verwerfen stellt das Projekt genau so wieder her, wie es vorher war; die Statusleiste bietet danach eine Weile **Wiederherstellen** an, bis Sie das Projekt wieder ändern.

Solange der Assistent noch arbeitet, ist **Übernehmen** ausgegraut. **Verwerfen** fragt zuerst nach und bietet **Anhalten und verwerfen** an.

Bis Sie eine KI-Änderung übernehmen oder verwerfen, können Sie das Projekt nicht bearbeiten, nichts rückgängig machen, nicht speichern und nicht simulieren.

![Die Leiste der KI-Änderung mit der Markierung auf dem Blatt](../assets/media/light/ai-edit-bar.png)

## 5. Wenn der Assistent nachfragt

Bevor der Assistent etwas löscht, das schon vorher da war, ein neues Projekt anlegt oder Ihre Simulation startet oder stoppt, fragt er nach: **Erlauben**, **Ablehnen** oder **Für diesen Chat erlauben**. Was er selbst in der ausstehenden KI-Änderung hinzugefügt hat, darf er ohne Rückfrage löschen.

## 6. Private Simulation

Der Assistent testet eine Schaltung an einer Kopie Ihres Projekts. Er setzt Eingänge zu bestimmten Zeitpunkten (in Sekunden) und prüft Werte. Ihre eigene Simulation und Ihr Rückgängig-Verlauf bleiben dabei unberührt, und Sie können währenddessen weiterarbeiten.

## 7. Skripte

Für wiederkehrende Arbeit kann der Assistent ein kurzes JavaScript-Skript schreiben. Ein Skript, das etwas ändert, bekommen Sie zuerst im Fenster **Run script?** zu sehen; es ist auch in der deutschen Oberfläche englisch. **Run** führt das Skript aus, **Decline** lehnt es ab. Steht bereits eine KI-Änderung aus, fragt der Assistent nicht erneut. Was das Skript ändert, wird Teil der KI-Änderung. Das Skript endet, wenn Sie abbrechen, den Chat leeren, die KI-Änderung übernehmen oder verwerfen oder das Projekt schließen.

## 8. Wiederherstellungspunkte und Abstürze

Vor jeder KI-Änderung legt Circuit Simulator einen Wiederherstellungspunkt des Projekts an. Stürzt Circuit Simulator ab, bietet der nächste Start **Projekte wiederherstellen** an: entweder den Stand **Vor der KI-Änderung** oder den Stand **Mit den nicht übernommenen Änderungen der KI**. Danach können Sie einen Fehlerbericht senden (**Hilfe → Fehlerbericht erstellen...**). Jeden Teil des Berichts sehen Sie, bevor er verschickt wird.

## 9. Datenschutz: was gesendet wird

Mit Ollama oder einem Server auf `localhost` verlässt nichts Ihren Rechner. Bei Claude Code oder einem anderen Rechner fragt Circuit Simulator vor der ersten Nachricht einmal nach. Danach sendet es:

- Ihre Nachrichten und den bisherigen Verlauf des Chats;
- die eingebauten Anweisungen, Ihre zusätzlichen Anweisungen und die Beschreibungen der Werkzeuge;
- die Ergebnisse der Werkzeuge mit Projektdaten (BMK, Bauteile, Parameter, Netze, Prüfmeldungen, Simulationsergebnisse);
- die Teile einer Datei im Projektordner, die der Assistent liest (siehe Abschnitt 11), und ein Bild oder eine PDF-Seite, die Sie in einer Nachricht genannt haben.

API-Schlüssel und andere Dateien werden nie gesendet.

## 10. Eine Aufgabe an einen anderen Tab übergeben

Alle Blätter eines Projekts teilen sich einen Chat; ein Bauteil-, Rahmen-, Bibliotheks-, Szenen- oder Baugruppen-Tab und jede andere Datei hat einen eigenen. Der Chat folgt jedem Tabwechsel.

Manche Arbeit gehört in einen anderen Editor. Darum kann der Assistent eine Aufgabe an den passenden Tab **übergeben**:

- an einen Bauteil-, Rahmen- oder Bibliotheks-Tab: Der Tab erledigt die Aufgabe, und seine Antwort kommt als eine Zeile zurück: *Ergebnis von „…“: …*;
- an eine **Szene** (eine neue oder eine des Projekts), eine **Baugruppe** des Projekts (eine neue, eine vorhandene oder eine Baugruppendatei) oder das **SPS-Programmblatt** einer CPU: Der Tab arbeitet an der Aufgabe und **berichtet** danach **zurück**. Circuit Simulator wechselt zurück zum ersten Tab, sein Chat zeigt *Bericht von „…“: …*, und der erste Tab setzt seine Aufgabe fort.

Während Aufgaben weitergegeben werden, zeigt ein Streifen oben im Chat die Kette. **Alle anhalten** hält den Assistenten in jedem Tab der Kette an. Ein Tab, der eine Aufgabe bekommen hat, zeigt *Aufgabe aus …*, und **Zurück zu …** bringt Sie zum Tab, der sie übergeben hat.

Ein Beispiel: Auf dem SPS-Programmblatt der Fußgängerampel bitten Sie *„Erstelle eine Szene mit einer Straße, einer Autoampel und einer Fußgängerampel, die dem Programm folgen.“* Das Programmblatt übergibt die Szene an einen neuen Szenen-Tab. Der Assistent der Szene zeichnet die Straße, übergibt eine eigene Fußgängerampel an einen neuen Baugruppen-Tab, platziert die Teile, sobald dieser zurückberichtet, und verknüpft sie mit den Ausgängen der SPS. Danach berichtet er an das Programmblatt.

Die Änderungen all dieser Tabs gehören zur KI-Änderung des Projekts: Sie übernehmen oder verwerfen sie einmal. Jeder Tab hat sein eigenes **Für diesen Chat erlauben**. Damit die Kosten im Rahmen bleiben, ist eine Kette kurz: Ein Tab, der eine Aufgabe bekommen hat, darf sie noch einmal weitergeben, eine Aufgabe geht nie an den Tab zurück, der sie übergeben hat, ein Prompt startet höchstens 6 Übergaben, bis Sie wieder schreiben, und eine übergebene Aufgabe, die mehr als 500 000 Token braucht, wird angehalten. Im Modus **Nur lesen** übergibt der Assistent nur an Tabs oder Elemente, die es schon gibt.

In einem Szenen-Tab zeichnet der Assistent auch die eigenen Formen der Szene (eine Straße, einen Boden, Beschriftungen) und platziert und verknüpft Szenenteile.

## 11. Dateien im Projektordner

Ist das Projekt gespeichert, kann der Assistent die Projekte, Bibliotheken, Baugruppen, Szenen und Rahmen (`.csim`, `.cslib`, `.csasm`, `.csscene`, `.csframe`) im Projektordner und seinen Unterordnern auflisten und lesen. Er liest sie nur. Dateien außerhalb des Ordners, Pfade über eine Verknüpfung oder Junction in einen anderen Ordner und Dateien über 8 MB lehnt er ab. Um eine Szenendatei ins Projekt zu holen, nimmt er **Datei → Szenendatei zum Projekt hinzufügen...**, und Sie bestätigen es.
