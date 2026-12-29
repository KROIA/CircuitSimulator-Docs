---
title: "KI-Werkzeuge"
description: "Alle Werkzeuge, die der KI-Assistent aufrufen kann, mit Argumenten, Modus und der Angabe, ob er Sie vorher fragt."
---

# KI-Werkzeuge

Der KI-Assistent arbeitet mit den Befehlen von Circuit Simulator. Jeder Befehl, den er verwenden darf, ist ein **Werkzeug**. Der Werkzeugname ist die Befehls-ID mit `_` statt `.` (`edit.place` → `edit_place`). Die Liste entsteht aus dem Befehlsverzeichnis (`AiCatalog`).

## Gruppen und Modi

| Gruppe | Nur lesend | Im Modus | Was sie enthält |
|---|---|---|---|
| read | ja | Nur lesen und Bearbeiten | alle Abfragebefehle (`query.*`, auch `query.blueprints`) und `erc.run` |
| point | ja | Nur lesen und Bearbeiten | `ai.point`, `view.open` |
| private | ja | Nur lesen und Bearbeiten | `query.simulate` |
| edit | nein (ändert das Projekt) | Bearbeiten | die Bearbeitungsbefehle (`edit.*`, auch `edit.placeSubpart`; `sheet.*`, `block.*`, `bus.*`, `definition.*`, `device.*`, `part.*`, `project.create`, `project.setProperties`, `project.setSettings`, `blueprint.insert`) |
| sim | nein (steuert Ihre Simulation) | Bearbeiten | `sim.start`, `sim.stop`, `sim.advance`, `sim.input`, `sim.pause`, `sim.step`, `sim.speed`, `sim.setParameter`, `sim.snapshot`, `sim.restore`, `sim.runUntil`, `sim.pauseWhen`, `sim.clearPauseWhen`, `trace.add`, `trace.remove`, `scope.add`, `scope.remove`, `scope.clear`, `scope.alias` |
| Skripte | – | beide | `run_script`, `script_api`, `script_status`, `stop_script` (das Skript richtet sich nach dem Modus) |

**Nie angeboten:** Dateibefehle (Öffnen, Neu, Schließen, Speichern, Exportieren, Drucken), die Zwischenablage, Rückgängig und Wiederherstellen, Alles auswählen, Verschieben mit den Pfeiltasten, `sim.replay`, Sperren und Entsperren von Blöcken, `blueprint.save`, `blueprint.setProperties` und `blueprint.delete` (Ihre Vorlagendateien gehören Ihnen) sowie die Befehle `library.`, `dialog.`, `tool.`, `view.` (außer `view.open`), `test.`, `symbol.`, `help.` und `insert.`.

## Basiswerkzeuge

Diese Werkzeuge sind immer geladen. Alle anderen sind **nachgeladen**: Das Modell sucht sie mit `find_tools` und ruft sie mit `call_tool` auf.

| Werkzeug | Gruppe | Ändert das Projekt | Fragt Sie | Was es tut |
|---|---|---|---|---|
| `query_netlist` | read | nein | nein | listet Bauteile, Betriebsmittel, Netze, Busse und offene Anschlüsse ([Format](netlist-format.md)) |
| `query_libraryDefinitions` | read | nein | nein | listet die Bibliotheksbauteile, die sich platzieren lassen |
| `query_parts` | read | nein | nein | listet die Bauteile eines Blatts (mit ihren Unterbauteilen) |
| `query_diagnostics` | read | nein | nein | die aktuellen Meldungen |
| `query_layout` | read | nein | nein | bewertet das Layout eines Blatts (Überlappungen, Kreuzungen, Knicke, Leitungslänge, Raster) und nennt die sich kreuzenden Leitungen |
| `erc_run` | read | nein | nein | führt die Schaltungsprüfung aus (**Schaltung prüfen**) |
| `query_simulate` | private | nein | nein | simuliert eine Kopie des Projekts mit Eingaben und Prüfungen; der Ablauf erscheint auf dem Blatt (siehe unten) |
| `ai_point` | point | nein | nein | lässt ein Bauteil pulsieren oder hebt ein Netz hervor |
| `view_open` | point | nein | nein | öffnet ein Blatt oder einen Block |
| `edit_place` | edit | ja | nein | platziert ein Bauteil (auch neben einem anderen Bauteil) |
| `edit_placeCircuit` | edit | ja | nein | zeichnet eine ganze Schaltung als Strompfade, auch dreiphasig (siehe unten) |
| `edit_placeLogic` | edit | ja | nein | zeichnet eine Logikschaltung von links nach rechts |
| `edit_connect` | edit | ja | nein | verlegt eine Leitung zwischen Anschlüssen oder Netzen ([Details](edit-connect.md)) |
| `edit_setTag` | edit | ja | nein | setzt ein Betriebsmittelkennzeichen |
| `edit_setParameter` | edit | ja | nein | setzt einen Parameter |
| `edit_bindDevice` | edit | ja | nein | ordnet ein Bauteil einem Betriebsmittel zu (ein Hilfskontakt belegt ein freies Unterbauteil) |
| `edit_move` | edit | ja | nein | verschiebt Elemente |
| `edit_delete` | edit | ja | bei mehr als 5 Elementen, einem Blatt oder der Auswahl | löscht Elemente |

## Neu in 0.8.0 (nachgeladene Werkzeuge)

| Werkzeug | Gruppe | Argumente | Was es tut |
|---|---|---|---|
| `edit_placeSubpart` | edit | `device` (Kennzeichen), `subpart` (Schlüssel aus `query_parts`), `x`, `y`, `rotation?`, `sheet?` | platziert ein Hilfskontakt-Unterbauteil eines Geräts, ordnet es zu und vergibt seine Klemmenbezeichnungen, alles in einem Rückgängig-Schritt. Abgelehnt mit `edit.subpartPlaced` (schon platziert) und `edit.unknownSubpart` (kein solches Unterbauteil). Siehe [Unterbauteile](../electrical/subparts.md). |
| `query_blueprints` | read | – | listet die Vorlagen: ID, Name, Beschreibung, Kategorie, Art (`page` oder `selection`), Format, mitgeliefert |
| `blueprint_insert` | edit | `blueprint` (ID oder Name), `at?` (Rasterpunkt der linken oberen Ecke), `sheet?` | fügt eine Vorlage ein; Betriebsmittelkennzeichen werden neu nummeriert, Netznamen behalten ihren Namen und schließen sich den Netzen des Projekts an; ein Rückgängig-Schritt |
| `sheet_add` | edit | neu: `blueprint?` | legt ein Blatt auf Grundlage einer Vorlage an: mit deren Blattformat, Schriftfeldeinträgen und Inhalt |

### `edit_placeCircuit`: dreiphasige Strompfade

- **Pfadargument `lines`**, zum Beispiel `["L1", "L2", "L3"]` (wahlweise mit `N`, `PE`): Der Pfad ist ein dreiphasiges Bündel. Die Leiter laufen nebeneinander in einer Spalte, 2 Rasterschritte voneinander entfernt.
- **Elementargument `poles`**: die Anschlusspaare eines mehrpoligen Bauteils, eines je Leiter (Vorgabe `1-2`, `3-4`, `5-6`). Leitungsschutzschalter, Schütz-Hauptkontakte, Motorschutzrelais und Motor werden Pol für Pol auf die Leiter gesetzt; die Anschlüsse U1 V1 W1 eines Motors werden den Leitern zugeordnet.
- Mehrere dreiphasige Pfade teilen sich oben gestapelte Schienen L1, L2, L3. `query_layout` zählt die Kreuzungen ihrer Abgänge nicht mit.
- Nach dem Verlegen entfernt ein eigener Durchgang Kreuzungen: zuerst die kürzesten Leitungen, dann Aufreißen und Neuverlegen mit Umwegen, zuletzt ein Spiegelversuch. Eine Variante bleibt nur, wenn die Kreuzungen weniger werden oder bei gleich vielen Kreuzungen die Leitung kürzer wird.
- Ein Verweis auf das Anschlusspaar eines Unterbauteils, zum Beispiel `F2 95/96`, wird zu einem platzierten Unterbauteil von F2.
- Einpolige Pläne werden wie bisher gezeichnet.

### Die KI-Simulationsansicht

Nach `query_simulate` zeigt Circuit Simulator den Ablauf auf dem Blatt: bis zu 60 Momentbilder (Start, nach jeder Eingabe, bei jeder Prüfung, Ende), die einmal ablaufen. Die Steuerung dafür sitzt in der KI-Änderungsleiste (◀ ▶, Schieberegler, **Ausblenden**). Die Änderungen der KI treten in den Hintergrund, die Simulationsfarben liegen obenauf. Die Ansicht verschwindet bei jeder Änderung, bei **Ausblenden**, **Verwerfen** oder wenn Sie selbst simulieren. **KI-Einstellungen → KI-Simulation anzeigen** schaltet sie ab. Was das Modell erhält, bleibt davon unberührt.

## Neu in 0.21 (Editor-Reiter)

Jeder Editor-Reiter (Szene, Baugruppe, Bauteil, Rahmen, Bibliothek, SPS-Programmblatt) lädt die Werkzeuge seiner eigenen Domäne. Neu sind:

| Werkzeug | Gruppe | Argumente | Was es tut |
|---|---|---|---|
| `ai_editorOpen` | point | `kind` (`scene`, `assembly`, `plc`, `part`, `frame`, `library`), `item?`, `name?`, `task` | öffnet den Editor-Reiter und übergibt ihm eine Aufgabe. Ein Szenen-, Baugruppen- oder SPS-Reiter arbeitet sie ab und schickt einen Bericht zurück; ein Bauteil-, Rahmen- oder Bibliotheksreiter schickt eine Ergebniszeile. Höchstens 2 Übergaben tief und 6 je Anfrage. Siehe [KI-Assistent](../app/ai-assistant.md#10-eine-aufgabe-an-einen-anderen-reiter-ubergeben). |
| `assembly_new` | edit | `name` | legt eine neue Baugruppe im Projekt an (Szenen- und Baugruppen-Reiter) |
| `scene_import` | edit | `path` | kopiert eine `.csscene`-Datei mit ihren Baugruppen in das Projekt, wie **Datei → Szenendatei zum Projekt hinzufügen...**. Nur eine Datei im Projektordner oder ein Pfad, den Sie im Chat geschrieben haben. |
| `query_projectFiles` | read | – | listet die Elementdateien im Projektordner (Bauteile, Rahmen, Bibliotheken, Baugruppen, Szenen) |
| `query_projectFile` | read | `path`, `offset?` | liest eine dieser Dateien in Teilen von 60 000 Zeichen (`nextOffset`). Abgelehnt: Pfade außerhalb des Ordners, Verknüpfungen, Dateien über 8 MB. |

Geändert in 0.21: `query_libraryDefinitions` ohne Suche, Art oder Datei gibt eine kurze Liste (ID, Name, Art, Kategorie, Bibliothek); `details: true` fügt Beschreibung, Anschlüsse, Revision, Datei und Symbolvarianten hinzu. Mit Suche, Art oder Datei gibt es die vollen Einträge. `query_plcProgram` gibt das übersetzte Programm und die Befunde seiner Prüfung zurück. Eine Zeichnung auf einem Blatt, deren Farbe als `#rrggbb` angegeben ist, erhält die nächstgelegene Farbe des Farbschemas; so bleibt sie im dunklen Farbschema und auf Papier lesbar.

## Wann der Assistent Sie fragt

- `edit_delete`: wenn er mehr als fünf Elemente, ein Blatt oder die aktuelle Auswahl löscht.
- Alle anderen Befehle, die etwas löschen, sowie `project_create`, `sim_start` und `sim_stop`: immer.
- `scene_import`: immer.
- Keine Rückfrage für Dinge, die der Assistent in der ausstehenden KI-Änderung selbst hinzugefügt hat.

Die Antworten lauten **Erlauben**, **Ablehnen** und **Für diese Unterhaltung erlauben**.

## Schreibweise

Ein Bauteil oder Betriebsmittel über sein Kennzeichen (`K1`, `-K1`) oder seine ID (`#17`); ein Anschluss als `tag.pin` (`K1.A1`); ein Signal als `tag.name` (`K1.output`); ein Netz als `@label` (`@L+`); innerhalb einer Blockinstanz `A1/K1.13`.
