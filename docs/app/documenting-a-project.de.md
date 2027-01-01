---
title: "Ein Projekt dokumentieren"
description: "Aus einem Schaltplan eine Projektdokumentation machen: Blätter, Schriftfelder, Betriebsmittelkennzeichen, Stückliste und Verbindungsliste."
---

# Ein Projekt dokumentieren

Circuit Simulator zeichnet Ihre Schaltung als echte Schaltplan-Dokumentation: Blätter auf Papier mit Rahmen und Schriftfeld, Betriebsmittelkennzeichen (BMK) nach IEC 81346, Netznamen und Unterbrechungspunkte zwischen den Blättern, Kontaktspiegel unter den Spulen, eine Stückliste und eine Verbindungsliste. Diese Seite führt Sie von einer laufenden Schaltung zur gedruckten Dokumentation.

Um das Ziel zu sehen, öffnen Sie **Datei → Beispiel öffnen → Elektrik → Stern-Dreieck (Dokumentation)**: drei Blätter A3 (**Power**, **Control**, **Lamps**) mit ausgefülltem Schriftfeld, Kontaktspiegeln und Artikeldaten für jedes Betriebsmittel.

## 1. Das Papier wählen

Jedes Blatt hat ein **Blattformat**: eine Papiergröße wie **A4 quer** oder **A3 quer**, oder **Keine** für ein endloses Blatt ohne Rahmen.

- Klicken Sie auf eine leere Stelle des Blatts. Das Panel **Eigenschaften** zeigt das Blatt: Ändern Sie dort sein **Blattformat**, oder mit dem Feld **Blattformat** neben **Neues Blatt** im Tab **Einfügen**.
- **Datei → Projekteinstellungen**, Tab **Allgemein**, **Blattformat neuer Blätter**, legt das Format fest, das neue Blätter bekommen.

Der Rahmen teilt die Zeichenfläche in Zonen: nummerierte Spalten und Zeilen mit Buchstaben. Bauteile, Leitungen und Beschriftungen bleiben innerhalb des Rahmens. **Ansicht → Seite einpassen** (++"Umschalt"+f++) zeigt das ganze Papier.

Das Feld **Rahmen** in den Eigenschaften des Blatts wählt den Rahmen: einen mitgelieferten, einen Ihrer eigenen oder einen aus einer Bibliothek. Wie Sie einen eigenen Rahmen mit dem Schriftfeld Ihrer Firma zeichnen, steht unter [Eigene Rahmen](page-frames.md).

## 2. Das Schriftfeld ausfüllen

Das Schriftfeld füllt sich aus dem Projekt. Wählen Sie **Datei → Projekteigenschaften** und geben Sie **Titel**, **Zeichnungsnummer**, **Revision**, **Firma**, **Kunde**, **Anlage** und **Autor** ein. Das Datum ist das Datum der letzten Speicherung, die Seitenzahl zählt Circuit Simulator selbst.

Im selben Dialog wählt **Schriftfeld** das Layout: **Kompakt** (ein Streifen unten über die ganze Breite des Rahmens, die Vorgabe), **ISO 7200** (ein Block unten rechts) oder **Keine**. **Kopfleiste** fügt oben einen Streifen mit einem **Logo** hinzu.

Jedes Blatt hat auch eigene Felder: Klicken Sie auf eine leere Stelle des Blatts und geben Sie ihm einen **Namen** (er steht auf dem Blatt-Tab und im Schriftfeld), eine **Funktion (=)** und einen **Einbauort (+)**, zum Beispiel `SD1` und `CAB1`. Die Betriebsmittel auf dem Blatt übernehmen sie, solange sie keine eigenen haben.

## 3. Die Schaltung auf Blätter verteilen

Eine Dokumentation hat meist ein Leistungsblatt und ein Steuerblatt. Ein Blatt fügen Sie mit **Einfügen → Neues Blatt** hinzu. Wo eine Leitung auf einem anderen Blatt weitergeht, verwenden Sie die Beschriftungen der Gruppe **Einfügen → Beschriftungen**:

| Beschriftung | Wofür |
|---|---|
| **Netzname** | dasselbe Netz an mehreren Stellen, auf jedem Blatt des Blocks |
| **Unterbrechungspunkt** | eine Leitung, die ein Blatt verlässt und auf einem anderen weitergeht; neben die Fahne schreibt Circuit Simulator, wo der Partner liegt, zum Beispiel `/2.1` |
| **Potenzial** | ein Netz, das durch das ganze Projekt läuft, etwa L1, N oder PE |

Klicken Sie auf das Werkzeug, dann auf eine Leitung oder einen Anschluss, geben Sie den Namen ein und drücken Sie ++"Eingabe"++. Beschriftungen mit demselben Namen sind verbunden.

Eine Stelle wird als **Blatt.Spalte** geschrieben: `2.4` ist Blatt 2, Spalte 4. Ein Doppelklick auf eine solche Angabe springt dorthin; **Zurück** (++"Alt"+"Pfeil links"++) kehrt zurück.

## 4. Kontaktspiegel und Querverweise

Unter jeder Spule, die Kontakte schaltet, zeichnet Circuit Simulator einen **Kontaktspiegel**: eine kleine Tabelle aller Kontakte dieses Betriebsmittels mit Stelle und Anschlüssen, zum Beispiel `1.5 13-14`. Neben jeden Kontakt schreibt es, wo seine Spule liegt, zum Beispiel `/1.3`. Sie müssen nichts dafür tun: Beides folgt, wenn Sie Bauteile verschieben oder Blätter hinzufügen.

- Ziehen Sie einen Spiegel oder einen `/1.3`-Text, um ihn zu verschieben; **Beschriftungsposition zurücksetzen** im Kontextmenü des Bauteils setzt ihn zurück.
- Klicken Sie auf einen Spiegel und drücken Sie ++"Entf"++, um ihn auszublenden; **Kontaktspiegel anzeigen** in den Eigenschaften der Spule holt ihn zurück.

## 5. Betriebsmittelkennzeichen

Jedes Betriebsmittel hat ein **BMK**, zum Beispiel `Q1`. Eine Spule und ihre Kontakte teilen sich ein BMK, wo immer sie gezeichnet sind. Neue Bauteile bekommen Kennbuchstaben nach IEC 81346-2: ein Schütz **Q**, ein Zeitrelais **K**, eine Leuchte **P**, ein Motor **M**.

- Für eine saubere Nummerierung wählen Sie **Werkzeuge → Betriebsmittel → Neu nummerieren**. Wählen Sie den Bereich (das aktuelle Blatt oder den ganzen Block) und prüfen Sie die Vorschau, zum Beispiel `Q4 → Q1`. **Neu nummerieren** übernimmt alle Änderungen in einem Rückgängig-Schritt.
- **Start → Suchen** (++"Strg"+f++) ersetzt auch BMK, Beschriftungen und Texte.

Wählen Sie ein Bauteil, um seinen Abschnitt **Betriebsmittel** in den Eigenschaften zu sehen: **Hersteller**, **Bestellnummer** und **Beschreibung** kommen in die Stückliste. **Kontakte laut Artikel** und **Kontakte belegt** zeigen, ob der Artikel genug Kontakte für das hat, was Sie gezeichnet haben.

## 6. Stückliste und Verbindungsliste

Circuit Simulator erstellt die Berichte aus dem Schaltplan, sie passen also immer zur Zeichnung:

- die **Stückliste**: eine Zeile je Artikel, mit Menge, BMK, Hersteller, Bestellnummer und Beschreibung;
- die **Verbindungsliste**: eine Zeile je Verbindung, von `-Q1:A1` nach `-S1:14`, mit dem Netznamen und der Stelle;
- in einem Projekt mit einer SPS die **I/O-Liste**.

Wenn Sie die Dokumentation drucken oder exportieren, folgen die Berichte als zusätzliche Seiten auf die Blätter. **Datei → Berichte exportieren...** schreibt sie als Excel-Arbeitsmappe oder als CSV-Dateien.

## 7. Drucken und exportieren

All das finden Sie im Menü **Datei** und in der Gruppe **Ausgabe** des Tabs **Werkzeuge** eines Blatts:

- **Druckvorschau...** zeigt die Seiten so, wie sie gedruckt werden: die Blätter, dann Stückliste und Verbindungsliste, jede mit ihrem Rahmen und „Seite n von N“. Blättern und zoomen Sie in der Vorschau; zum Drucker geht nur etwas, wenn Sie auf ihre Druckerschaltfläche klicken.
- **Drucken...** (++"Strg"+p++) druckt alle Seiten, einen Seitenbereich oder die aktuelle Seite. Jede Seite wird 1:1 auf ihr Papier gedruckt; eine Seite, die nicht auf das Papier des Druckers passt, wird verkleinert.
- **Exportieren...** schreibt ein **PDF-Dokument** mit allen Seiten, oder je Seite eine **SVG-Zeichnung** oder ein **PNG-Bild**. **Exportieren als** überspringt den Dialog.

Ist der Export fertig, bietet die Statusleiste **Öffnen** und **Im Ordner anzeigen**.

## Siehe auch

- [Eigene Rahmen](page-frames.md): Ihr eigener Rahmen mit Schriftfeld auf jedem Blatt.
- [Bibliotheken](libraries.md): Bauteile und Rahmen zwischen Projekten teilen.
