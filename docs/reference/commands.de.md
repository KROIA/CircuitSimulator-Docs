---
title: "Befehle"
description: "Alle Befehle der App mit Namen, ID und vorgegebenem Tastenkürzel."
---

# Befehle

Jede Schaltfläche und jeder Menüeintrag von Circuit Simulator führt einen Befehl aus. Jeder Befehl hat einen **Namen** (so heißt die Schaltfläche) und eine **ID** (so rufen Skripte und die KI ihn auf).

Namen und IDs brauchen Sie, wenn Sie:

- einen Befehl in der **Befehlspalette** (++"Strg"+"Umschalt"+p++) suchen: Tippen Sie einen Teil des Namens;
- einem Befehl eine Taste geben: **Extras › Einstellungen**, Seite **Tastenkürzel**;
- einen Befehl aus einem Skript aufrufen: `edit.rotate({ ... })`, siehe [Skript-API](script-api.md).

Die IDs bleiben immer englisch. Tasten in Klammern sind die vorgegebenen Tastenkürzel. Die Befehle `query.*` lesen nur; sie haben keine Schaltfläche und werden von Skripten und der KI verwendet.

## Dateien und Dokumente

| ID | Name | Was er tut |
|---|---|---|
| `file.new` | Neu (++"Strg"+n++) | beginnt ein neues, unbenanntes Dokument: ein Projekt, oder eine Bibliothek, ein Bauteil, einen Rahmen, eine Baugruppe oder eine Szene |
| `project.create` | Neues Projekt | beginnt ein neues Projekt mit einem leeren Blatt, auf Papier oder auf einem endlosen Raster |
| `file.open` | Öffnen (++"Strg"+o++) | öffnet eine Projekt-, Bibliotheks-, Bauteil-, Rahmen-, Baugruppen- oder Szenendatei |
| `file.save` | Speichern (++"Strg"+s++) | speichert das Projekt |
| `file.saveAs` | Speichern unter (++"Strg"+"Umschalt"+s++) | speichert das Projekt unter einem neuen Namen |
| `file.close` | Schließen (++"Strg"+"Umschalt"+w++) | schließt das Projekt |
| `document.activate` | Dokument aktivieren | zeigt den Tab eines offenen Dokuments und macht es zum aktiven |
| `document.close` | Dokument schließen | schließt ein offenes Dokument; fragt vorher nach ungespeicherten Änderungen |
| `file.print` | Drucken... (++"Strg"+p++) | druckt alle Seiten, einen Seitenbereich oder das gezeigte Blatt im Maßstab 1:1 |
| `file.printPreview` | Druckvorschau... | zeigt die Seiten so, wie sie gedruckt werden |
| `dialog.export` | Exportieren... | exportiert alle Seiten oder das gezeigte Blatt als PDF, SVG oder PNG |
| `file.exportPdf` | PDF exportieren | schreibt die Blätter als PDF im Maßstab 1:1, mit Rahmen und Schriftfeld |
| `file.exportSvg` | SVG exportieren | schreibt das gezeigte Blatt oder jedes Blatt als SVG |
| `file.exportPng` | PNG exportieren | schreibt das gezeigte Blatt oder jedes Blatt als PNG |
| `dialog.exportReports` | Berichte exportieren... | exportiert Stückliste, Verbindungsliste und I/O-Liste |
| `report.export` | Bericht exportieren | schreibt einen Bericht als CSV- oder Excel-Datei |
| `dialog.projectProperties` | Projekteigenschaften | öffnet die Projekteigenschaften: Schriftfeld, Titel, Zeichnungsnummer, Firma und mehr |
| `project.setProperties` | Projekteigenschaften | setzt Titel, Autor und Schriftfeldfelder des Projekts |
| `dialog.projectSettings` | Projekteinstellungen | öffnet die Projekteinstellungen |
| `project.setSettings` | Projekteinstellungen | setzt Projekteinstellungen |
| `file.updateDefinitions` | Definitionen aus Bibliothek aktualisieren | ersetzt die Definitionen des Projekts durch die eines Bibliotheksprojekts mit derselben ID |
| `app.exit` | Beenden | schließt das Fenster und beendet das Programm; fragt vorher nach ungespeicherten Änderungen |

## Bearbeiten

| ID | Name | Was er tut |
|---|---|---|
| `edit.undo` | Rückgängig (++"Strg"+z++) | macht die letzte Änderung rückgängig |
| `edit.redo` | Wiederholen (++"Strg"+y++) | stellt die zuletzt rückgängig gemachte Änderung wieder her |
| `edit.cut` | Ausschneiden (++"Strg"+x++) | kopiert die Auswahl und löscht sie dann |
| `edit.copy` | Kopieren (++"Strg"+c++) | kopiert Bauteile, Leitungen, Netznamen und Grafiken |
| `edit.copyImage` | Als Bild kopieren | kopiert die Auswahl oder das ganze Blatt als Bild (PNG und SVG) |
| `edit.paste` | Einfügen (++"Strg"+v++) | fügt mit neuen IDs ein; ein belegtes BMK erhält die nächste freie Nummer |
| `edit.duplicate` | Duplizieren (++"Strg"+d++) | kopiert die Auswahl 2 Rasterschritte nach rechts unten |
| `edit.delete` | Löschen (++"Entf"++) | löscht Blätter, Bauteile, Leitungen, Netznamen, Grafiken oder Betriebsmittel |
| `edit.selectAll` | Alles auswählen (++"Strg"+a++) | wählt alles auf dem aktuellen Blatt aus |
| `edit.move` | Verschieben | verschiebt die Auswahl um einen Rasterversatz; angeschlossene Leitungsenden folgen |
| `edit.moveSelection` | Mit der Maus verschieben (++m++) | verschiebt die Auswahl mit der Maus, bis ein Klick sie absetzt |
| `edit.nudgeLeft`, `edit.nudgeRight`, `edit.nudgeUp`, `edit.nudgeDown` | Nach links/rechts/oben/unten verschieben (++"Strg"+arrow-left++ usw.) | verschiebt die Auswahl um einen Rasterschritt |
| `edit.rotate` | Drehen (++r++) | dreht die Auswahl um eine Vierteldrehung im Uhrzeigersinn |
| `edit.mirror` | Spiegeln (++"Umschalt"+m++) | spiegelt die Auswahl von links nach rechts |
| `view.find` | Suchen (++"Strg"+f++) | öffnet die Suchleiste: BMK, Namen und Texte in allen Blöcken |
| `edit.replace` | Text ersetzen | ersetzt Text in BMK, Netznamen und Textgrafiken aller Blöcke |
| `edit.addGraphic` | Grafik hinzufügen | zeichnet eine Linie, ein Rechteck, einen Kreis, einen Bogen, einen Text oder ein Bild ohne elektrische Bedeutung |
| `edit.setGraphic` | Grafik ändern | ändert die Zeichnung einer Blattgrafik |
| `edit.setGraphicOrder` | Grafikreihenfolge | holt Grafiken in den Vordergrund oder schiebt sie in den Hintergrund |

## Leitungen und Netznamen

| ID | Name | Was er tut |
|---|---|---|
| `edit.addWire` | Leitung hinzufügen | zeichnet eine Leitung durch Rasterpunkte |
| `edit.connect` | Verbinden | verbindet zwei Anschlüsse oder Netze mit einer geführten Leitung; siehe [Anschlüsse verbinden](edit-connect.md) |
| `edit.addRail` | Schiene hinzufügen | zeichnet eine waagrechte Schiene mit Einspeisung und Netznamen |
| `edit.reroute` | Leitungen neu führen | führt sich kreuzende Leitungen neu; eine Änderung bleibt nur, wenn das Layout besser wird |
| `edit.moveWireVertex` | Leitungsecke verschieben | verschiebt eine Ecke oder ein Ende einer Leitung |
| `edit.selectConnection` | Netz auswählen (++u++) | wählt alle Leitungen eines Netzes auf seinem Blatt aus |
| `edit.placeLabel` | Netzname platzieren | setzt einen Netznamen, einen Unterbrechungspunkt oder ein Potenzial |
| `edit.renameLabel` | Netzname umbenennen | benennt einen Netznamen um; er verbindet sich mit den Netzen des neuen Namens |
| `edit.setLabel` | Netzname ändern | ändert die Art oder die Drehung eines Netznamens |

## Bauteile und Betriebsmittel

| ID | Name | Was er tut |
|---|---|---|
| `edit.place` | Bauteil platzieren | setzt ein Bauteil auf einen Rasterpunkt |
| `tool.place`, `insert.part` | Bauteil platzieren, Bauteil einfügen | setzt Bauteile mit der Maus |
| `tool.placeSubpart` | Unterbauteil platzieren | setzt ein Unterbauteil eines Betriebsmittels, z. B. einen Hilfskontakt eines Schutzschalters |
| `edit.placeCircuit` | Schaltung platzieren | setzt eine Schaltung als Strompfade auf das Spaltenraster, mit Leitungen und Schienen |
| `edit.placeLogic` | Logik platzieren | setzt eine Logikschaltung mit Signalfluss von links nach rechts, mit Leitungen |
| `edit.setTag` | Betriebsmittel umbenennen | gibt einem Betriebsmittel ein neues BMK |
| `edit.bindDevice` | Betriebsmittel zuordnen | ordnet ein Bauteil einem Betriebsmittel zu |
| `edit.unbind` | Zuordnung aufheben | löst Kontakte von ihrem Betriebsmittel |
| `edit.unlinkContacts` | Kontaktzuordnung aufheben | löst die einzelnen Kontakte eines Tasters oder Schalters |
| `edit.setParameter` | Parameter setzen | setzt einen Parameter von Bauteilen |
| `edit.addContact` | Kontakt oder Eingang hinzufügen (++"+"++) | fügt Tastern und Schaltern einen Kontakt oder Logikgattern einen Eingang hinzu |
| `edit.removeContact` | Kontakt oder Eingang entfernen (++"−"++) | entfernt den letzten Kontakt oder Eingang |
| `edit.setContacts` | Kontakte setzen | setzt die Zahl der Kontakte von Tastern und Schaltern |
| `edit.setContactTypes` | Kontaktarten setzen | macht jeden Kontakt zum Schliesser oder Öffner |
| `edit.setInputs` | Eingänge setzen | setzt die Zahl der Eingänge von Logikgattern (2 bis 8) |
| `edit.setSymbolVariant` | Symbolvariante setzen | zeichnet ein Bauteil mit einem anderen Symbol; die Schaltung bleibt |
| `edit.setPartLabel` | Textbeschriftung setzen | setzt die eigene Textbeschriftung von Bauteilen |
| `edit.setInstanceText` | Textposition setzen | verschiebt, dreht, verbirgt oder ändert einen Text eines Bauteils |
| `edit.setSettingRange` | Einstellbereich setzen | setzt den Einstellbereich von Motorschutzschaltern und Überlastrelais |
| `edit.setActionBinding` | Aktionsbelegung setzen | legt fest, wie eine Aktion eines Bauteils betätigt wird |
| `edit.setAnalogValue` | Startwert setzen | setzt den Wert, mit dem eine analoge Aktion beginnt |
| `edit.setStrip` | Klemmleiste festlegen | setzt Klemmen auf eine Klemmleiste |
| `edit.setTerminal` | Anschlussbezeichnung setzen | überschreibt die Anschlussbezeichnung eines Anschlusses |
| `device.renumber`, `dialog.renumber` | Betriebsmittel neu nummerieren, Neu nummerieren | nummeriert die BMK in Lesereihenfolge neu |
| `device.setArticle` | Artikeldaten setzen | setzt Hersteller, Bestellnummer und Beschreibung |
| `device.setAspects` | Aspekte des Betriebsmittels setzen | setzt Funktion (=) und Ort (+) eines Betriebsmittels |

## Werkzeuge

| ID | Name | Was er tut |
|---|---|---|
| `tool.select` | Auswählen (++v++) | wählt Bauteile und Leitungen aus und verschiebt sie |
| `tool.wire` | Leitung (++w++) | zeichnet Leitungen |
| `tool.bind` | Zuordnen (++b++) | ordnet einen Kontakt dem Betriebsmittel seiner Spule oder seines Tasters zu |
| `tool.linkContacts` | Kontakte zuordnen... | ordnet einem Taster oder Schalter mehrere einzelne Kontakte zu |
| `tool.measure` | Messen (++p++) | misst die Spannung zwischen zwei Punkten der laufenden Schaltung |
| `tool.markFault` | Störung markieren | markiert das Bauteil, die Leitung oder den Anschluss, den Sie für fehlerhaft halten (Übung) |
| `tool.insertBlueprint` | Vorlage einfügen | lässt eine Vorlage mit der Maus schweben, bis ein Klick sie absetzt |

## Blöcke, Blätter und Definitionen

| ID | Name | Was er tut |
|---|---|---|
| `sheet.add` | Neues Blatt | fügt ein Blatt hinzu, leer oder aus einer Vorlage |
| `sheet.rename` | Blatt umbenennen | benennt ein Blatt um |
| `sheet.delete` | Blatt löschen | löscht ein Blatt; das letzte bleibt |
| `sheet.setDomain` | Blattdomäne festlegen | macht ein Blatt zum Elektrik-Blatt oder Logik-Blatt |
| `sheet.setFormat` | Blattformat setzen | setzt das Papier: keins, oder A0 bis A4 |
| `sheet.setFields` | Blattfelder setzen | setzt Funktion, Ort, Stromkreis und Schriftfeldfelder eines Blatts |
| `sheet.setFrame` | Blattrahmen setzen | setzt den Rahmen eines Papierblatts |
| `view.open` | Block öffnen | öffnet einen Block auf einem Blatt |
| `block.new` | Neuer Block | legt einen Block mit einem Blatt an |
| `block.fromSelection` | Block aus Auswahl erstellen | verschiebt die Auswahl in einen neuen Block |
| `block.dissolve` | Block auflösen | ersetzt einen Block durch seinen Inhalt |
| `block.rename` | Block umbenennen | benennt einen Block um |
| `block.lock`, `block.unlock` | Sperren, Entsperren | schützt den Inhalt eines Blocks oder macht ihn wieder lesbar |
| `dialog.blockAppearance`, `block.setAppearance` | Darstellung, Blockdarstellung | wie ein gesetzter Block aussieht: Größe, Titel, Bild, Anschlüsse |
| `block.setImage` | Blockbild | zeigt ein Bild auf dem Block |
| `dialog.blockParameters`, `block.setParameters` | Parameter, Blockparameter | die Parameter eines Blocks |
| `block.removeParameterValue` | Parameterwert entfernen | entfernt einen Wert, den ein Bauteil für einen nicht mehr vorhandenen Parameter behält |
| `edit.placeOtherSide` | Andere Seite platzieren | setzt die andere Seite eines Schnittstellenpaars auf ein Blatt der anderen Domäne |
| `view.editInterface` | Schnittstelle bearbeiten | öffnet beide Seiten eines Schnittstellenpaars in einem Tab |
| `definition.delete` | Definition löschen | entfernt eine Bauteil- oder Blockdefinition, die nirgends gesetzt ist |
| `definition.setInfo` | Definitionsangaben | Name, Beschreibung, Kategorie und Kennbuchstabe einer Definition |
| `definition.setParameters` | Definitionsparameter | die Parameter eines Bauteils oder Blocks |
| `definition.setActions` | Bauteilaktionen | die Aktionen eines Bauteils |
| `definition.setSymbol` | Symbol festlegen | das Symbol eines Bauteils oder Blocks für eine Norm |
| `bus.define`, `bus.edit`, `bus.delete` | Bustyp definieren, Bustyp bearbeiten, Bustyp löschen | Bustypen mit ihren Mitgliedern |
| `bus.types` | Bustypen | zeigt die Bustypen im Panel Projekt |

## Vorlagen

| ID | Name | Was er tut |
|---|---|---|
| `blueprint.save`, `dialog.saveBlueprint` | Als Vorlage speichern, Als Vorlage speichern... | speichert die Auswahl oder das Blatt als Vorlage |
| `dialog.saveSheetBlueprint` | Blatt als Vorlage speichern... | speichert das Blatt mit Format und Feldern |
| `blueprint.insert` | Vorlage einfügen | fügt eine Vorlage in ein Blatt ein |
| `blueprint.edit` | Vorlage bearbeiten | öffnet eine Vorlage auf einer Seite, um sie zu bearbeiten |
| `blueprint.saveBack` | In Vorlage speichern | schreibt die Seite zurück in ihre Vorlage |
| `blueprint.closeEdit` | Vorlagenseite schließen | beendet das Bearbeiten; die Vorlage ändert sich nicht |
| `blueprint.setProperties` | Vorlageneigenschaften | Name, Beschreibung, Kategorie und Symbol |
| `blueprint.renameCategory` | Vorlagenkategorie umbenennen | benennt eine Kategorie um |
| `blueprint.delete` | Vorlage löschen | löscht eine Vorlage |

## Rahmen

| ID | Name | Was er tut |
|---|---|---|
| `frame.load` | Rahmen laden | füllt ein neues Rahmendokument mit einem Ihrer Rahmen oder einem eingebauten Rahmen |
| `frame.addElement`, `frame.setElement`, `frame.removeElement` | Rahmenelement hinzufügen, Rahmenelement ändern, Rahmenelement entfernen | Linien, Formen, Logos, Texte und Felder des Rahmens |
| `frame.addVariable`, `frame.setVariable`, `frame.renameVariable`, `frame.removeVariable` | Rahmeneigenschaft hinzufügen, Rahmeneigenschaft ändern, Rahmeneigenschaft umbenennen, Rahmeneigenschaft entfernen | die Eigenschaften, die ein Blatt mit diesem Rahmen ausfüllen kann |
| `frame.setPaper` | Rahmenpapier festlegen | Zonen, Kopfbänder, Bereiche und Kontaktspiegel-Linie |
| `frame.set` | Rahmen ändern | ersetzt den ganzen Rahmen auf einmal |
| `frame.check` | Rahmen prüfen | listet, was dem Rahmen fehlt |
| `frame.rename` | Rahmen umbenennen | benennt den Rahmen um |
| `frame.save` | Rahmen speichern | speichert den Rahmen in Ihre Rahmen |
| `frame.makeLocal` | Lokal machen | löst den Rahmen von seiner Bibliothek |
| `sheet.useFrame` | Rahmen auf Blättern verwenden | setzt einen Rahmen in einem Schritt auf viele Blätter |

## Bibliotheken

| ID | Name | Was er tut |
|---|---|---|
| `dialog.newLibrary`, `library.new` | Neue Bibliothek... | legt eine leere Bibliotheksdatei an |
| `dialog.addLibrary` | Vorhandene Bibliothek hinzufügen... | fügt Ihren Bibliotheken eine Bibliotheksdatei hinzu, z. B. die eines Kollegen |
| `library.open` | Bibliothek öffnen... | öffnet eine Bibliothek in einem Tab, um ihre Bauteile zu bearbeiten |
| `library.openInNewWindow` | In zweiter CircuitSim-Instanz öffnen | öffnet eine Bibliothek in einem zweiten Programmfenster |
| `library.export` | Block in Bibliothek exportieren... | fügt einer Bibliothek einen Block mit allem hinzu, was er verwendet |
| `library.exportItem` | Als Einzeldatei exportieren | schreibt ein Bauteil, eine Baugruppe, eine Szene oder einen Rahmen in eine eigene Datei |
| `library.addItem` | Zur Bibliothek hinzufügen | fügt einer Bibliothek ein Element hinzu |
| `library.removeItem` | Aus Bibliothek entfernen | entfernt ein Element; eine Sicherung bleibt erhalten |
| `library.renameItem` | Bibliothekselement umbenennen | benennt ein Element um; seine ID bleibt |
| `library.restoreItem` | Als neue Revision wiederherstellen | holt einen gesicherten Stand als nächste Revision zurück |
| `library.update` | Aus Bibliothek aktualisieren | übernimmt die neuere Revision von Bibliotheksdefinitionen |
| `library.sync` | Mit Bibliotheken abgleichen | vergleicht das Projekt mit den Bibliotheken |
| `dialog.updateFromLibrary` | Nach Bibliotheksaktualisierungen suchen | fragt, was mit jedem geänderten Bibliothekselement geschehen soll |
| `definition.makeLocal` | Lokale Kopie erstellen | ersetzt eine Bibliotheksdefinition durch eine bearbeitbare Kopie |
| `item.saveToLibrary` | In Bibliothek speichern... | speichert das Bauteil, den Rahmen oder die Baugruppe dieses Editors in eine Bibliothek |
| `item.updateFromLibrary` | Aus Bibliothek aktualisieren | übernimmt die neuere Fassung der Bibliothek |
| `item.makeLocal` | Lokal machen | löst das Element dieses Editors von seiner Bibliothek |
| `view.itemHistory` | Revisionen | zeigt die gespeicherten Revisionen eines Bibliothekselements |

## Bauteil-Editor

| ID | Name | Was er tut |
|---|---|---|
| `dialog.newPart`, `part.new` | Neues Bauteil..., Neues Bauteil | legt ein neues Bauteil an |
| `part.setBehaviour` | Verhalten festlegen | legt fest, was ein Bauteil ist |
| `part.setPins` | Anschlüsse festlegen | ersetzt die Anschlüsse eines Bauteils |
| `view.symbolEditor` | Symbol bearbeiten | öffnet den Symboleditor eines Bauteils oder Blocks |
| `symbol.discard` | Symboländerungen verwerfen | verwirft die ungespeicherten Änderungen im Symboleditor |
| `symbol.restartPreview` | Vorschau neu starten | startet die Regelvorschau von vorn |

## Simulation

| ID | Name | Was er tut |
|---|---|---|
| `erc.run` | Schaltung prüfen | prüft die Schaltung und listet die Befunde |
| `sim.start` | Simulation starten (++"Leertaste"++) | prüft das Projekt und startet die Simulation |
| `sim.stop` | Simulation beenden (++"Leertaste"++) | beendet die Simulation |
| `sim.pause` | Pause (++"Strg"+"Leertaste"++) | hält an oder läuft weiter |
| `sim.step` | Einzelschritt (++f10++) | im angehaltenen Zustand: ein Schritt |
| `sim.speed` | Simulationsgeschwindigkeit | legt fest, wie schnell die Simulation läuft; 0 heißt so schnell wie möglich |
| `sim.advance` | Simulation vorspulen | läuft so schnell wie möglich um eine Zeit weiter oder bis ein Signal einen Wert hat |
| `dialog.runUntil`, `sim.runUntil` | Ausführen bis | läuft bis zu einer Zeit oder einem Signalwert und hält dann an |
| `sim.pauseWhen` | Anhalten bei | hält an, wenn ein Signal einen Wert erreicht oder ein Schutzorgan auslöst |
| `sim.clearPauseWhen` | Anhalten-bei-Bedingungen entfernen | entfernt Anhalten-bei-Bedingungen |
| `sim.input` | Aktion betätigen | betätigt eine Aktion eines Bauteils, z. B. `S1.switchManual` |
| `sim.setParameter` | Parameter während der Simulation ändern | ändert einen Parameter, während die Simulation läuft |
| `sim.snapshot` | Momentaufnahme erstellen | im angehaltenen Zustand: hält den Zustand unter einem Namen fest (bis zu 20) |
| `sim.restore` | Momentaufnahme wiederherstellen | im angehaltenen Zustand: geht zu einer Momentaufnahme zurück |
| `sim.replay` | Wiedergabe | spielt eine Stimulus-Datei ab und prüft ihre Erwartungen |
| `sim.saveRecording` | Aufzeichnung speichern | speichert die Eingaben des Laufs als Stimulus-Datei oder Testskript |
| `dialog.saveTestScript` | Als Testskript speichern | speichert die Aufzeichnung als Test mit Prüfungen der Oszilloskop-Spuren |
| `trace.add`, `trace.remove` | Spur hinzufügen, Spur entfernen | zeichnet ein Potenzial, einen Anschlussstrom oder einen Messwert auf, oder hört damit auf |
| `trace.exportCsv` | Spuren exportieren | schreibt aufgezeichnete Werte als CSV |
| `trace.exportTiming` | Zeitdiagramm exportieren | schreibt aufgezeichnete Werte als Zeitdiagramm (SVG, PNG) |
| `scope.add` | Zum Oszilloskop hinzufügen | fügt dem Oszilloskop ein Signal hinzu |
| `scope.remove` | Aus dem Oszilloskop entfernen | entfernt eine Spur |
| `scope.alias` | Oszilloskop-Spur umbenennen | gibt einer Spur einen eigenen Namen |
| `scope.clear` | Oszilloskop leeren | entfernt alle Spuren und beide Cursor |
| `scope.export` | Oszilloskop exportieren | schreibt das Oszilloskop als Zeitdiagramm oder Tabelle |
| `phasor.export` | Zeiger exportieren | schreibt das Zeigerdiagramm als Bild (im Panel Zeiger) |

## SPS

| ID | Name | Was er tut |
|---|---|---|
| `plc.newProgramSheet` | Neues SPS-Programmblatt | fügt ein Programmblatt für eine CPU hinzu |
| `plc.newNetwork` | Neues Netzwerk | fügt einem Programmblatt ein Netzwerk hinzu |
| `plc.parallelContact` | Kontakt parallel | setzt einen Schliesser parallel zu Kontakten eines Strompfads, z. B. eine Selbsthaltung |
| `plc.newChart` | Neue GRAFCET-Ablaufkette | fügt eine Ablaufkette hinzu: Anfangsschritt, Transition, Schritt |
| `plc.appendStep` | Schritt anhängen (++n++) | setzt die Ablaufkette unter einem Schritt oder einer Transition fort |
| `plc.loopToInitial` | Rücksprung zum Anfangsschritt | schließt die Ablaufkette mit einem Sprung zum Anfangsschritt |
| `plc.alternativeBranch` | Alternativverzweigung | setzt zwei Transitionen nebeneinander, jede mit einem neuen Schritt |
| `plc.addStBlock` | Neuer ST-Baustein | fügt einen Baustein in Strukturiertem Text hinzu |
| `plc.setStCode` | ST-Code setzen | setzt den Text eines ST-Bausteins |
| `plc.checkSt` | ST prüfen | prüft Strukturierten Text, ohne etwas zu ändern |
| `plc.addSymbol`, `plc.setSymbol`, `plc.removeSymbol` | SPS-Symbol hinzufügen, SPS-Symbol ändern, SPS-Symbol entfernen | die Symboltabelle einer CPU |
| `plc.renameSymbol` | SPS-Symbol umbenennen | benennt ein Symbol und jeden Operanden um, der es verwendet |
| `plc.symbolsFromWiring` | Symbole aus Verdrahtung | legt für jeden verdrahteten I/O-Kanal ein Symbol an, benannt nach dem Betriebsmittel |
| `plc.runSwitch` | SPS RUN/STOP | schaltet die CPU zwischen RUN und STOP um |
| `plc.run`, `plc.stop` | SPS RUN, SPS STOP | setzt den Betriebsartenschalter einer CPU |
| `plc.force` | SPS-Operand forcen | forct einen Eingang oder Ausgang auf einen Wert |
| `plc.unforce` | Forcen des SPS-Operanden aufheben | hebt das Forcen eines Operanden auf |
| `plc.unforceAll` | Alles Forcen aufheben | hebt jedes Forcen einer CPU auf |

## Baugruppen

| ID | Name | Was er tut |
|---|---|---|
| `assembly.new` | Neue Baugruppe in diesem Projekt | fügt dem Projekt eine neue Baugruppe hinzu |
| `assembly.addShape`, `assembly.removeShapes` | Form hinzufügen, Formen entfernen | die Formen der Baugruppe |
| `assembly.addImage` | Bild hinzufügen | bettet ein PNG-, JPEG- oder SVG-Bild als Form ein |
| `assembly.setShapeProperty` | Formeigenschaft setzen | Name, Position, Drehung, Skalierung, Drehpunkt, Stil, Sichtbarkeit |
| `assembly.transform` | Formen transformieren | verschiebt, dreht oder skaliert Formen in einem Schritt |
| `assembly.copyShapes`, `assembly.pasteShapes`, `assembly.duplicateShapes` | Formen kopieren, Formen einfügen, Formen duplizieren | kopiert Formen mit ihren Kindern |
| `assembly.group`, `assembly.ungroup` | Gruppieren, Gruppierung aufheben | fasst Formen zu einer Gruppe zusammen oder löst sie auf |
| `assembly.reparent` | In Gruppe verschieben | verschiebt Formen in eine Gruppe oder auf die oberste Ebene |
| `assembly.reorder` | Zeichenreihenfolge ändern | nach vorn, nach hinten oder einen Schritt |
| `assembly.addInput`, `assembly.addOutput` | Eingang hinzufügen, Ausgang hinzufügen | fügt der Schnittstelle ein Signal hinzu |
| `assembly.setInterface` | Signal ändern | Name, Richtung, Einheit, Bereich oder Vorgabe eines Signals |
| `assembly.addFlowNode` | Flussbaustein hinzufügen | fügt dem Signalfluss einen Baustein hinzu |
| `assembly.connectFlow` | Flussbausteine verbinden | verbindet einen Ausgang eines Flussbausteins mit einem Eingang |
| `assembly.setFlowParam` | Flussbaustein-Parameter setzen | die Parameter eines Flussbausteins |
| `assembly.removeFlow` | Fluss entfernen | entfernt Flussbausteine und Verbindungen |
| `assembly.bindProperty` | Formeigenschaft binden | steuert eine Eigenschaft einer Form über ein Signal |
| `assembly.bindLabel` | Beschriftung binden | zeigt Signalwerte in einer Beschriftung |
| `assembly.setHotspot` | Klickfläche für Eingang setzen | macht eine Form zum Taster oder Schalter für einen Eingang |
| `assembly.addJoint`, `assembly.setJoint`, `assembly.removeJoint` | Gelenk hinzufügen, Gelenk ändern, Gelenk entfernen | Gelenke einer Form |
| `assembly.linkJoint`, `assembly.unlinkJoint` | Gelenke verbinden, Gelenk lösen | hängt eine Form an ein Gelenk einer anderen oder löst sie |
| `assembly.bindJoint` | Gelenk binden | steuert ein Gelenk über ein Signal |
| `assembly.anchor` | Form verankern | befestigt eine Form an der Zeichenfläche |

## Szenen

| ID | Name | Was er tut |
|---|---|---|
| `scene.new` | Neue Szene | fügt dem Projekt eine leere Szene hinzu |
| `scene.import` | Szenendatei zum Projekt hinzufügen... | kopiert eine Szenendatei in das Projekt |
| `scene.place` | Szenenteil einsetzen | setzt eine Baugruppe als Szenenteil ein |
| `scene.placeFile` | Baugruppendatei platzieren | kopiert eine Baugruppendatei in das Projekt und setzt sie ein |
| `scene.setPart` | Eingänge des Szenenteils | die Werte, die die Eingänge eines Szenenteils haben, solange nichts sie steuert |
| `scene.link` | Mit Szene verknüpfen | verknüpft ein Signal mit einem Szeneneingang, oder einen Szenenausgang mit der Aktion eines Bauteils; `replace: true` ersetzt eine bestehende Verknüpfung |
| `scene.unlink` | Signalverknüpfung entfernen | entfernt eine Verknüpfung, über ihre ID oder über das Ziel, das sie steuert |
| `scene.linkShaft`, `scene.unlinkShaft` | Welle verknüpfen, Welle entfernen | koppelt einen Motor und eine Maschine über eine Welle, oder trennt sie |
| `view.showLinks` | Signalverknüpfungen zeigen | zeigt die Verknüpfungen des ausgewählten Teils als Linien |
| `view.presentation` | Präsentation | zeigt eine Szene im Vollbild ohne Bearbeiten; ++"Esc"++ beendet sie |

Das Panel **Signalschnittstelle** (`view.panel.signalInterface`) zeigt alle Verknüpfungen in drei Spalten. Seine Schaltfläche **Im Pop-out öffnen** gehört zum Panel und ist kein Befehl.

## Übungen

| ID | Name | Was er tut |
|---|---|---|
| `exercise.create` | Neue Übung | macht das Projekt zu einer Fehlersuch- oder Aufbauübung |
| `exercise.remove` | Übung entfernen | macht die Übung wieder zu einem normalen Projekt |
| `exercise.setText` | Übungstext bearbeiten | Titel und Aufgabentext |
| `exercise.setSettings` | Übungseinstellungen bearbeiten | Art, erlaubte Bauteile, Prüfspitze, Einblendungen, KI, Übungsmodus, Lösung |
| `exercise.setPalette` | Erlaubte Bauteile bearbeiten | die Bauteile, die Lernende setzen dürfen |
| `exercise.addFault`, `exercise.removeFault` | Störung hinzufügen, Störung entfernen | versteckte Störungen |
| `exercise.setFaultNote` | Notiz zur Störung bearbeiten | die Notiz der Lehrkraft zu einer Störung |
| `exercise.addHint`, `exercise.setHint`, `exercise.moveHint`, `exercise.removeHint` | Hinweis hinzufügen, Hinweis bearbeiten, Hinweis verschieben, Hinweis entfernen | Hinweise und was sie kosten |
| `exercise.setChecks` | Übungsprüfungen bearbeiten | das Testskript, das die Antwort bewertet |
| `exercise.setSolution` | Musterlösung festlegen | die Erklärung, die nach dem Abgeben erscheint |
| `exercise.lock`, `exercise.unlock` | Für Lernende sperren, Für Lernende freigeben | Blätter oder Elemente, die Lernende nicht ändern können |
| `exercise.testChecks` | Prüfungen testen | führt die Prüfungen auf dem Master und einer Beispielantwort aus |
| `exercise.exportStudent` | Für Lernende exportieren | schreibt die Kopie für die Lernenden |
| `exercise.gradeSubmissions` | Abgaben bewerten | bewertet die Dateien der Lernenden und exportiert den Bericht |
| `view.previewAsStudent` | Als Lernende ansehen | zeigt die Übung so, wie die Lernenden sie sehen |
| `view.simulateWithFaults` | Mit Störungen simulieren | ob die Simulation der Lehrkraft die versteckten Störungen verwendet |
| `answer.markFault`, `answer.unmarkFault` | Störung markieren, Störungsmarkierung entfernen | die Störungsmarkierungen der Lernenden |
| `answer.hint` | Hinweis | zeigt den nächsten Hinweis; er kostet seine Punkte |
| `answer.submit` | Abgeben | gibt die Antwort ab |

## Tests

| ID | Name | Was er tut |
|---|---|---|
| `test.add`, `test.remove` | Test hinzufügen, Test entfernen | Tests, die im Projekt gespeichert sind |
| `test.list` | Tests auflisten | listet die Tests |
| `test.run` | Test ausführen | führt einen Test auf einer privaten Kopie aus |
| `test.runAll` | Alle Tests ausführen | führt alle Tests des Projekts aus |

## KI-Assistent

| ID | Name | Was er tut |
|---|---|---|
| `view.panel.chat` | KI-Chat | zeigt oder verbirgt den KI-Chat |
| `ai.mode` | KI darf ändern | schaltet zwischen Nur lesen und Darf ändern um |
| `ai.accept` | KI-Änderung übernehmen | behält die Änderung der KI als einen Rückgängig-Schritt |
| `ai.reject` | KI-Änderung verwerfen | verwirft die Änderung der KI |
| `ai.restore` | Verworfene KI-Änderung wiederherstellen | holt die zuletzt verworfene Änderung zurück |
| `ai.showToAi` | Der KI zeigen | setzt die Auswahl in das Eingabefeld des Chats; nichts wird gesendet. Im Panel Meldungen: **Die KI zu dieser Meldung fragen** |
| `ai.point` | Zeigen auf | die KI zeigt Ihnen ein Blatt, ein Bauteil oder ein Netz |
| `dialog.aiSettings` | KI-Einstellungen | Anbieter, Adresse, Modell und API-Schlüssel |

## Ansicht und Tabs

| ID | Name | Was er tut |
|---|---|---|
| `view.fit` | Einpassen (++f++) | passt die Zeichnung ins Fenster ein |
| `view.fitPage` | Seite einpassen (++"Umschalt"+f++) | passt die ganze Seite ein |
| `view.zoomIn`, `view.zoomOut` | Hineinzoomen, Herauszoomen (++"Strg"+"+"++, ++"Strg"+"−"++) | zoomt um die Mitte |
| `view.highlightNet` | Netz hervorheben (++h++) | hebt ein Netz hervor |
| `view.toggleFlow` | Stromfluss (++c++) | zeigt oder verbirgt die Stromfluss-Punkte während der Simulation |
| `view.toggleLegend` | Legende | zeigt oder verbirgt die Farblegende der Netze während der Simulation |
| `view.theme` | Farbschema | folgt dem System, hell oder dunkel |
| `view.searchParts` | Bauteil suchen (++"/"++) | springt in das Suchfeld der Bibliothek |
| `view.commandPalette` | Befehlspalette (++"Strg"+"Umschalt"+p++) | führt einen Befehl über seinen Namen aus; `@` springt zu einem BMK, `+` setzt ein Bibliotheksbauteil |
| `view.up`, `view.down` | Eine Ebene nach oben, Eine Ebene nach unten (++"Alt"+arrow-up++, ++"Bild ab"++) | aus einem Block heraus oder in einen hinein |
| `view.back`, `view.forward` | Zurück, Vor (++"Alt"+arrow-left++, ++"Alt"+arrow-right++) | der vorige oder nächste Ort |
| `view.previousPage`, `view.nextPage` | Vorherige Seite, Nächste Seite (++"Strg"+"Bild auf"++, ++"Strg"+"Bild ab"++) | blättert um |
| `view.firstPage`, `view.lastPage` | Erste Seite, Letzte Seite (++"Pos1"++, ++"Ende"++) | die erste oder letzte Seite |
| `view.openInNewTab` | In einem neuen Tab öffnen | öffnet einen Block in einem eigenen Tab |
| `view.closeTab` | Tab schließen (++"Strg"+w++) | schließt den aktuellen Tab |
| `view.split`, `view.splitDown` | Rechts teilen, Unten teilen | verschiebt den Tab in eine neue Tab-Gruppe rechts neben oder unter seiner Gruppe |
| `view.secondView` | Zweite Ansicht | öffnet das Blatt ein zweites Mal in einer neuen Tab-Gruppe |
| `view.splitInTab` | In Tab teilen | zeigt zwei Blätter nebeneinander in einem Tab |
| `view.tearOff` | Tab in eigenes Fenster verschieben | verschiebt den Tab in ein eigenes Fenster |
| `view.dockBack` | Zurück ins Hauptfenster | holt den Tab zurück ins Hauptfenster |
| `view.nextPanel`, `view.previousPanel` | Nächster Bereich, Vorheriger Bereich (++f6++, ++"Umschalt"+f6++) | setzt den Fokus weiter: Menüband, Browser, Blatt, Eigenschaften, Meldungen |
| `view.ribbon` | Menüband (++"Strg"+f1++) | zeigt das Menüband mit Beschriftungen oder nur mit Symbolen |
| `view.statusBar` | Statusleiste | zeigt oder verbirgt die Statusleiste |
| `view.fullScreen` | Vollbild (++f11++) | das Fenster auf dem ganzen Bildschirm |
| `view.resetLayout` | Layout dieses Editors zurücksetzen | setzt die Panels dieses Editors an ihren vorgegebenen Platz zurück |

### Panels

Jedes Panel hat einen Befehl `view.panel.<Name>`, der es zeigt oder verbirgt:

| ID | Panel |
|---|---|
| `view.panel.project` | Projekt |
| `view.panel.pages` | Seiten |
| `view.panel.blueprints` | Vorlagen |
| `view.panel.scope` | Oszilloskop |
| `view.panel.phasor` | Zeiger |
| `view.panel.scripts` | Skripte |
| `view.panel.tests` | Tests |
| `view.panel.signalInterface` | Signalschnittstelle |
| `view.panel.plcSymbols` | Symboltabelle |
| `view.panel.plcSt` | ST-Editor |
| `view.panel.exercise` | Übung |
| `view.panel.chat` | KI-Chat |
| `view.panel.shapeTree` | Formenbaum (Baugruppen- und Szenen-Editor) |
| `view.panel.flowEditor` | Signalfluss (Baugruppen-Editor) |
| `view.panel.frameElements` | Rahmenelemente (Rahmen-Editor) |
| `view.panel.symbolShapes`, `view.panel.rulePreview` | Symbolformen, Regelvorschau (Symboleditor) |

## Hilfe und Einstellungen

| ID | Name | Was er tut |
|---|---|---|
| `help.show` | Hilfe (++f1++) | öffnet die Hilfe zum aktuellen Editor |
| `help.gettingStarted` | Erste Schritte | die eingebaute Anleitung „Ihre erste Schaltung“, auch ohne Internet |
| `help.shortcuts` | Tastenkürzel | öffnet die Einstellungen bei den Tastenkürzeln |
| `dialog.settings` | Einstellungen | Allgemein, Darstellung, Sprache und Tastenkürzel |
| `dialog.license` | Lizenz... | Lizenzdatei, Online-Aktivierung und lizenzierte Funktionen |
| `help.checkUpdates` | Nach Aktualisierungen suchen | sucht sofort nach einer neueren Version |
| `help.bugReport` | Fehlerbericht erstellen... | sendet einen Fehlerbericht, nachdem Sie den Inhalt geprüft haben |
| `help.feedback` | Rückmeldung senden... | sendet einen Wunsch, eine Frage oder eine Idee |
| `help.terms` | Lizenzvertrag und Nutzungsbedingungen... | Lizenzvertrag, Nutzungsbedingungen und Datenschutzhinweis |
| `help.about` | Über | die Version und die Lizenzen |

## Lesende Befehle

Diese Befehle ändern nichts. Skripte und die KI lesen damit das Projekt.

| ID | Was er liefert |
|---|---|
| `query.project` | ID, Format, Eigenschaften und Einstellungen des Projekts |
| `query.definitions` | die Definitionen des Projekts und wie oft sie gesetzt sind |
| `query.sheets` | die Blätter eines Blocks mit Format, Domäne, Rahmen und Feldern |
| `query.parts` | die Bauteile des aktuellen Blocks mit Position, Anschlüssen und BMK |
| `query.devices` | die Betriebsmittel des aktuellen Blocks |
| `query.parameters` | die Parameter eines Bauteils mit ihren Werten |
| `query.whereUsed` | wo eine Definition gesetzt ist |
| `query.crossReferences` | Spulen, Kontaktspiegel und Unterbrechungspunkte eines Blocks |
| `query.find` | eine Textsuche in allen Blöcken |
| `query.netlist` | die Netzliste; siehe [Format der Netzliste](netlist-format.md) |
| `query.layout` | wie lesbar ein Blatt ist: Überlappungen, Kreuzungen, Knicke, eine Note von 0 bis 100 und Hinweise |
| `query.interfacePairs` | die Schnittstellenpaare zwischen Elektrik- und Logik-Blättern |
| `query.bom`, `query.wireList`, `query.plcIo` | die Stückliste, die Verbindungsliste, die I/O-Liste |
| `query.diagnostics` | die Befunde der Prüfung und während der Simulation das Protokoll |
| `query.signal` | den aktuellen Wert eines Signals |
| `query.trace` | die aufgezeichneten Änderungen eines Signals |
| `query.power` | P, Q, S und cos φ eines Bauteils oder aller Bauteile |
| `query.speed` | die eingestellte und die erreichte Geschwindigkeit |
| `query.snapshots` | die Momentaufnahmen des Laufs |
| `query.pauseWhen` | die Anhalten-bei-Bedingungen |
| `query.replay` | die Ergebnisse einer Wiedergabe |
| `query.simulate` | simuliert eine private Kopie, ohne Ihre Simulation zu berühren |
| `query.plc`, `query.plcProgram` | den Zustand der laufenden CPUs und das übersetzte Programm |
| `query.assembly`, `query.assemblyEvaluate` | eine Baugruppe, und was ihr Signalfluss für gegebene Eingänge liefert |
| `query.scenes`, `query.sceneState`, `query.links` | die Szenen, den Live-Zustand einer Szene, die Verknüpfungen |
| `query.frame` | den Rahmen des Rahmendokuments |
| `query.behaviours` | die Verhalten, auf denen ein Bauteil aufbauen kann |
| `query.blueprints` | die Vorlagen |
| `query.libraryDefinitions` | was die Bibliotheken anbieten |
| `query.outdatedDefinitions`, `query.librarySync`, `query.itemHistory` | neuere Bibliotheksrevisionen, Befunde des Abgleichs, den Verlauf eines Elements |
| `query.projectFiles`, `query.projectFile` | die Dateien im Projektordner und eine davon |
| `exercise.info`, `exercise.faults`, `answer.info` | die Übung, ihre Störungen (nur für die Lehrkraft), die Antwort der Lernenden |
