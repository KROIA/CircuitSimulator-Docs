---
title: "KI-Werkzeuge"
description: "Alle Werkzeuge, die der KI-Assistent aufrufen kann – mit Gruppe, den Editoren, die sie anbieten, und wann er Sie vorher fragt."
---

# KI-Werkzeuge

Der KI-Assistent arbeitet mit den Befehlen von Circuit Simulator – mit denselben, die auch Sie verwenden. Jeder Befehl, den er nutzen darf, ist ein **Werkzeug**. Der Werkzeugname ist die Befehls-ID mit `_` statt `.`: Aus `edit.place` wird `edit_place`.

Diese Seite richtet sich an alle, die genau wissen wollen, was der Assistent kann und was nicht. Für die tägliche Arbeit lesen Sie [Mit dem KI-Assistenten arbeiten](../app/ai-assistant.md).

## Gruppen und Modi

Den Modus wählen Sie oben im Chat: **Nur lesen** oder **Darf ändern** (der Befehl heißt **KI darf ändern**). Der Modus bestimmt, welche Gruppen von Werkzeugen der Assistent erhält.

| Gruppe | Ändert etwas | Angeboten in | Was sie enthält |
|---|---|---|---|
| read | nein | Nur lesen und Darf ändern | alle Abfragebefehle (`query.*`), `erc.run`, `plc.checkSt` und das Lesen einer Übung (`exercise.info`, `exercise.faults`, `answer.info`) |
| point | nein | Nur lesen und Darf ändern | `ai.point`, `view.open`, `ai_editorOpen` |
| private | nein | Nur lesen und Darf ändern | `query.simulate` (simuliert eine Kopie, nicht Ihr Projekt) |
| edit | ja, das Projekt | Darf ändern | die Bearbeitungsbefehle: `edit.*`, `sheet.*`, `block.*`, `bus.*`, `definition.*`, `device.*`, `part.*`, `project.create`, `project.setProperties`, `project.setSettings`, `blueprint.insert` sowie die Befehle der anderen Editoren (`scene.*`, `assembly.*`, `plc.*`, `frame.*`, die Befehle zum Erstellen von Übungen) |
| sim | ja, Ihre Simulation | Darf ändern | `sim.start`, `sim.stop`, `sim.advance`, `sim.input`, `sim.pause`, `sim.step`, `sim.speed`, `sim.setParameter`, `sim.snapshot`, `sim.restore`, `sim.runUntil`, `sim.pauseWhen`, `sim.clearPauseWhen`, `trace.add`, `trace.remove`, `scope.add`, `scope.remove`, `scope.clear`, `scope.alias` |
| library | ja, eine Bibliotheksdatei | Darf ändern | `library.new`, `library.addItem`, `library.removeItem`, `library.renameItem`. Sie schreiben Bibliotheksdateien direkt (mit Sicherungskopie) und lassen sich nicht rückgängig machen. Deshalb fragen sie immer |
| Skripte | so weit der Modus es erlaubt | Nur lesen und Darf ändern | `run_script`, `script_api`, `script_status`, `stop_script`. Ein Skript erhält dieselben Werkzeuge wie der Modus, als Skriptmethoden |

### Nie angeboten

Manche Befehle sind in keinem Modus Werkzeuge:

- Dateien öffnen, anlegen und schließen, Speichern und Exportieren, Drucken und die Druckvorschau.
- Die Zwischenablage, Rückgängig und Wiederherstellen, Alles auswählen, Verschieben mit den Pfeiltasten und `edit.moveSelection`.
- `sim.replay`, Sperren und Entsperren von Blöcken, `block.setImage`, `bus.types` und Bilddateien in Baugruppen.
- Ihre eigenen Vorlagendateien: `blueprint.save`, `blueprint.setProperties`, `blueprint.delete`, `blueprint.renameCategory`, `blueprint.saveBack`.
- `library.restoreItem` und der Abgleich mit der Bibliothek.
- Die Befehle, die mit `dialog.`, `tool.`, `view.` (außer `view.open`), `test.`, `symbol.`, `help.`, `insert.` und `ai.` (außer `ai.point`) beginnen.
- In Übungen: das Entfernen der Übung, der Export der Fassung für Lernende und die eigenen Antworten der Lernenden (Störungen markieren, Hinweise, Abgeben).

## Werkzeuge der einzelnen Editoren

Jeder Editor-Tab hat seinen eigenen Chat und seine eigenen Werkzeuge. Alle Blätter eines Projekts teilen sich einen Chat. Einige Werkzeuge jedes Editors sind **Basiswerkzeuge**: Sie sind immer geladen. Alle anderen werden **nachgeladen**: Das Modell sucht sie mit `find_tools` und ruft sie mit `call_tool` auf. `find_tools` nennt auch Werkzeuge anderer Editoren und sagt, wie man zu ihnen kommt.

### Elektrik-Blatt

| Werkzeug | Gruppe | Fragt Sie | Was es tut |
|---|---|---|---|
| `query_netlist` | read | nein | listet Bauteile, Betriebsmittel, Netze, Busse und offene Anschlüsse ([Format](netlist-format.md)) |
| `query_libraryDefinitions` | read | nein | listet die Bibliotheksbauteile, die sich platzieren lassen |
| `query_parts` | read | nein | listet die Bauteile eines Blatts mit ihren Unterbauteilen |
| `query_diagnostics` | read | nein | die aktuellen Meldungen |
| `query_layout` | read | nein | bewertet das Layout eines Blatts (Überlappungen, Kreuzungen, Knicke, Leitungslänge, Raster) und nennt die sich kreuzenden Leitungen |
| `erc_run` | read | nein | führt die Schaltungsprüfung aus |
| `query_simulate` | private | nein | simuliert eine Kopie des Projekts mit Eingaben und Prüfungen; der Ablauf erscheint auf dem Blatt (siehe unten) |
| `ai_point` | point | nein | lässt ein Bauteil pulsieren oder hebt ein Netz hervor |
| `view_open` | point | nein | öffnet ein Blatt oder einen Block |
| `edit_place` | edit | nein | platziert ein Bauteil, auch neben einem anderen Bauteil |
| `edit_placeCircuit` | edit | nein | zeichnet eine ganze Schaltung als Strompfade, auch dreiphasig (siehe unten) |
| `edit_placeOtherSide` | edit | nein | platziert die andere Seite eines Schnittstellenpaars auf ihrem Blatt |
| `edit_connect` | edit | nein | verlegt eine Leitung zwischen Anschlüssen oder Netzen ([Details](edit-connect.md)) |
| `edit_setTag` | edit | nein | setzt ein BMK |
| `edit_setParameter` | edit | nein | setzt einen Parameter |
| `edit_bindDevice` | edit | nein | ordnet ein Bauteil einem Betriebsmittel zu (ein Hilfskontakt belegt ein freies Unterbauteil) |
| `edit_move` | edit | nein | verschiebt Elemente |
| `edit_delete` | edit | bei mehr als 5 Elementen, einem Blatt oder der Auswahl | löscht Elemente |

Auf einem Blatt gibt es außerdem `scene_link` als nachgeladenes Werkzeug. So lässt sich das Signal eines Bauteils direkt von seinem Blatt aus mit einer Szene verknüpfen.

### Logik-Blatt

Wie das Elektrik-Blatt, mit zwei Unterschieden: `edit_placeLogic` (zeichnet eine Logikschaltung von links nach rechts) ersetzt `edit_placeCircuit`, und `query_interfacePairs` kommt hinzu. Die Werkzeuge des Elektrik-Blatts sind nachgeladen ebenfalls verfügbar.

### SPS-Programmblatt

- Lesen: `query_plcProgram` (das übersetzte Programm und die Befunde seiner Prüfung), `query_plc`, `query_plcIo`, `query_libraryDefinitions`, `query_diagnostics`, `erc_run`, `query_simulate`.
- Netzwerke und Symbole: `plc_newNetwork`, `plc_newProgramSheet`, `plc_addSymbol`, `plc_setSymbol`, `plc_renameSymbol`, `plc_removeSymbol`, `plc_symbolsFromWiring`.
- GRAFCET und ST: `plc_newChart`, `plc_appendStep`, `plc_loopToInitial`, `plc_alternativeBranch`, `plc_addStBlock`, `plc_setStCode`, `plc_checkSt`.
- Zeichnen: `edit_place`, `edit_addWire`, `edit_setParameter`, `edit_move`, `edit_delete`, `ai_point`, `view_open`.

Die Werkzeuge des Elektrik-Blatts sind nachgeladen ebenfalls verfügbar.

### Szene

- `scene_place`, `scene_setPart`, `scene_linkShaft`, `scene_import`.
- `scene_link` verknüpft ein Projektsignal mit einem Szeneneingang oder einen Szenenausgang mit der Aktion eines Bauteils. Wird das Ziel schon von einer anderen Verknüpfung angesteuert, lehnt das Werkzeug mit `link.targetTaken` ab. Mit `replace: true` entfernt es diese Verknüpfung im selben Rückgängig-Schritt.
- `scene_unlink` entfernt eine Verknüpfung – über ihre ID (`link`) oder über das Ziel, das sie ansteuert (`target`).
- Lesen: `query_scenes`, `query_links`, `query_sceneState`, `query_projectFiles`.
- Die eigene Zeichnung und der Signalfluss der Szene: `assembly_addShape`, `assembly_transform`, `assembly_removeShapes`, `assembly_setShapeProperty`, `assembly_reorder`, `assembly_group`, `assembly_ungroup`, `assembly_duplicateShapes`, `assembly_addInput`, `assembly_addOutput`, `assembly_setInterface`, `assembly_addFlowNode`, `assembly_connectFlow`, `assembly_removeFlow`, `assembly_setFlowParam`, `query_assembly`.
- `ai_showToAi` zeigt dem Modell ein Bild der Szene.

### Baugruppe

Alle Baugruppen-Werkzeuge sind Basiswerkzeuge: Formen, Gruppen, Reihenfolge, Signale, Flussbausteine, Bindungen, Gelenke und ihre Verbindungen, Verankerungen, Klickflächen, dazu `assembly_new` (eine neue Baugruppe im Projekt), `query_assembly` und `query_assemblyEvaluate`. `ai_showToAi` zeigt dem Modell ein Bild der Zeichnung.

### Bauteil- und Bibliotheks-Tabs

`definition_setSymbol`, `part_setPins`, `part_setBehaviour`, `definition_setParameters`, `definition_setActions`, `definition_setInfo`, `query_definitions`, `query_behaviours`, `query_libraryDefinitions` sowie `ai_showToAi` für ein Bild des Symbols.

### Rahmen-Tab

`frame_addElement`, `frame_setElement`, `frame_removeElement`, `frame_addVariable`, `frame_setPaper`, `frame_check`, `query_frame` sowie `ai_showToAi` für ein Bild des Rahmens.

## Werkzeuge des Assistenten selbst

Diese Werkzeuge sind keine Befehle. Der Assistent bringt sie selbst mit.

| Werkzeug | Gruppe | Fragt Sie | Was es tut |
|---|---|---|---|
| `find_tools`, `call_tool` | – | nein | ein nachgeladenes Werkzeug finden und aufrufen |
| `ai_showToAi` | read | nein | ein Bild der Zeichenfläche eines Bauteil-, Bibliotheks-, Rahmen-, Baugruppen- oder Szenen-Tabs, so wie Sie sie sehen (mit Zoom). Längste Seite standardmäßig 1280 Pixel |
| `read_user_file` | read | nein | liest ein Bild oder eine Seite einer PDF-Datei. Nur einen vollständigen Pfad, den Sie im Chat geschrieben haben |
| `ai_editorOpen` | point | nein | öffnet einen anderen Editor-Tab und übergibt ihm eine Aufgabe (siehe unten) |

### Eine Aufgabe an einen anderen Tab übergeben

`ai_editorOpen` erhält `kind` (`scene`, `assembly`, `plc`, `part`, `frame` oder `library`), `item` (welches Element; leer für ein neues), `name` (für eine neue Szene oder Baugruppe) und `task`.

- Ein Szenen-, Baugruppen- oder SPS-Tab arbeitet die Aufgabe ab und schickt einen Bericht zurück.
- Ein Bauteil-, Rahmen- oder Bibliotheks-Tab schickt eine Ergebniszeile zurück. Er kann seine Aufgabe nicht weitergeben.
- Eine Kette von Übergaben ist höchstens 2 Stufen tief.
- Eine Kette startet höchstens 6 Übergaben, bis Sie wieder im ersten Chat schreiben.
- Eine übergebene Aufgabe endet, wenn sie mehr als 500 000 Token verbraucht hat.

Siehe [KI-Assistent](../app/ai-assistant.md#10-eine-aufgabe-an-einen-anderen-tab-ubergeben).

### Dateien im Projektordner

| Werkzeug | Was es tut |
|---|---|
| `query_projectFiles` | listet die Dateien `.csim`, `.cslib`, `.csasm`, `.csscene` und `.csframe` im Projektordner und seinen Unterordnern: bis zu 8 Ordner tief und bis zu 500 Dateien |
| `query_projectFile` | liest eine dieser Dateien in Teilen von 60 000 Zeichen (`nextOffset` nennt den nächsten Teil). Abgelehnt: Pfade außerhalb des Ordners, Verknüpfungen und Dateien über 8 MB |
| `scene_import` | kopiert eine `.csscene`-Datei mit ihren Baugruppen in das Projekt, wie **Datei › Szenendatei zum Projekt hinzufügen...**. Nur eine Datei im Projektordner oder einen Pfad, den Sie im Chat geschrieben haben |

Der Assistent kann diese Dateien nur lesen. Siehe [KI-Assistent](../app/ai-assistant.md#11-dateien-im-projektordner).

## Einzelheiten zu einigen Werkzeugen

### `edit_placeCircuit`: dreiphasige Strompfade

- **Pfadargument `lines`**, zum Beispiel `["L1", "L2", "L3"]` (wahlweise mit `N`, `PE`): Der Pfad ist ein dreiphasiges Bündel. Die Leiter laufen nebeneinander in einer Spalte, 2 Rasterschritte voneinander entfernt.
- **Elementargument `poles`**: die Anschlusspaare eines mehrpoligen Bauteils, eines je Leiter (Vorgabe `1-2`, `3-4`, `5-6`). Leitungsschutzschalter, Schütz-Hauptkontakte, Motorschutzrelais und Motor werden Pol für Pol auf die Leiter gesetzt; die Anschlüsse U1 V1 W1 eines Motors werden den Leitern zugeordnet.
- Mehrere dreiphasige Pfade teilen sich oben gestapelte Schienen L1, L2, L3. `query_layout` zählt die Kreuzungen ihrer Abgänge nicht mit.
- Nach dem Verlegen entfernt ein eigener Durchgang Kreuzungen: zuerst die kürzesten Leitungen, dann Aufreißen und Neuverlegen mit Umwegen, zuletzt ein Spiegelversuch. Eine Variante bleibt nur, wenn die Kreuzungen weniger werden oder bei gleich vielen Kreuzungen die Leitung kürzer wird.
- Ein Verweis auf das Anschlusspaar eines Unterbauteils, zum Beispiel `F2 95/96`, wird zu einem platzierten Unterbauteil von F2.

### Weitere nachgeladene Werkzeuge

| Werkzeug | Gruppe | Argumente | Was es tut |
|---|---|---|---|
| `edit_placeSubpart` | edit | `device` (BMK), `subpart` (Schlüssel aus `query_parts`), `x`, `y`, `rotation?`, `sheet?` | platziert ein Hilfskontakt-Unterbauteil eines Betriebsmittels, ordnet es zu und vergibt seine Anschlussbezeichnungen, alles in einem Rückgängig-Schritt. Abgelehnt mit `edit.subpartPlaced` (schon platziert) und `edit.unknownSubpart` (kein solches Unterbauteil). Siehe [Unterbauteile](../electrical/subparts.md) |
| `query_blueprints` | read | – | listet die Vorlagen: ID, Name, Beschreibung, Kategorie, Art (`page` oder `selection`), Format, mitgeliefert |
| `blueprint_insert` | edit | `blueprint` (ID oder Name), `at?` (Rasterpunkt der linken oberen Ecke), `sheet?` | fügt eine Vorlage ein; BMK werden neu nummeriert, Netznamen behalten ihren Namen und schließen sich den Netzen des Projekts an; ein Rückgängig-Schritt |
| `sheet_add` | edit | `blueprint?` | legt ein Blatt an; mit einer Vorlage übernimmt es deren Blattformat, Schriftfeldeinträge und Inhalt |

`query_libraryDefinitions` ohne Suche, Art oder Datei gibt eine kurze Liste (ID, Name, Art, Kategorie, Bibliothek). `details: true` ergänzt Beschreibung, Anschlüsse, Revision, Datei und Symbolvarianten. Eine Zeichenfarbe, die als `#rrggbb` angegeben ist, erhält die nächstgelegene Farbe des Farbschemas; so bleibt sie im dunklen Farbschema und auf Papier lesbar.

### Die KI-Simulationsansicht

Nach `query_simulate` zeigt Circuit Simulator den Ablauf auf dem Blatt. Bis zu 60 Momentbilder (Start, nach jeder Eingabe, bei jeder Prüfung, Ende) laufen einmal ab. Die Steuerung dafür sitzt in der KI-Änderungsleiste (◀ ▶, Schieberegler, **Ausblenden**). Die Änderungen der KI treten in den Hintergrund, die Simulationsfarben liegen obenauf.

Die Ansicht verschwindet bei jeder Änderung, bei **Ausblenden**, bei **Verwerfen** oder wenn Sie selbst simulieren. Zum Abschalten entfernen Sie das Häkchen bei **KI-Simulation anzeigen** in den **KI-Einstellungen**. Was das Modell erhält, bleibt dabei gleich.

## Wann der Assistent Sie fragt

- `edit_delete`: wenn er mehr als fünf Elemente, ein Blatt oder die aktuelle Auswahl löscht.
- Alle anderen Befehle, die etwas löschen, sowie `project_create`, `sim_start` und `sim_stop`: immer.
- `scene_import`: immer.
- Die Bibliothekswerkzeuge: immer, und zwar bei jedem einzelnen Aufruf.
- Keine Rückfrage für Dinge, die der Assistent in der ausstehenden KI-Änderung selbst angelegt hat.

Die Frage nennt den Befehl in Worten. Unter **Details einblenden...** stehen die Befehls-ID und die Argumente. Die Antworten lauten **Erlauben**, **Ablehnen** und **Für diesen Chat erlauben**. Beim Schreiben in eine Bibliothek gibt es kein **Für diesen Chat erlauben**.

## In Übungen

In einer Übung legt die Lehrkraft in den Übungseinstellungen fest, wie viel Hilfe die KI den Lernenden geben darf. Danach richtet sich, was der Assistent darf:

| Einstellung | Werkzeuge für die Lernenden |
|---|---|
| Aus | keine; der Chat ist gesperrt |
| Tutor | nur Werkzeuge, die nichts ändern. Kein `sim.measure`, kein Lesen der laufenden Simulation der Lernenden (sie enthält die Störungen), keine Übungswerkzeuge, keine Übergabe. Der Assistent erklärt und leitet an, löst aber nie |
| Vollständig | die üblichen Werkzeuge des Modus, aber keine Übungswerkzeuge (`exercise.*`, `answer.*`) |

Die Lehrkraft, die an der Übung selbst arbeitet, erhält alle Werkzeuge – auch die zum Erstellen der Übung. **Als Lernende ansehen** zählt wie die Sicht der Lernenden. Siehe [Übungen](../app/exercises.md).

## Grenzen

- Höchstens 200 Werkzeugaufrufe je Prompt, einer nach dem anderen.
- Die Eingabe jedes Aufrufs wird vor dem Ausführen gegen die Argumente des Werkzeugs geprüft.

## Schreibweise

Ein Bauteil oder Betriebsmittel über sein BMK (`K1`, `-K1`) oder seine ID (`#17`); ein Anschluss als `tag.pin`, so wie `query_netlist` ihn ausgibt (`K1.A1`); ein Signal als `tag.name` (`K1.output`); ein Netz als `@label` (`@L+`); innerhalb einer Blockinstanz `A1/K1.13`. Siehe [Signale und Messungen](signals-and-measurements.md).
