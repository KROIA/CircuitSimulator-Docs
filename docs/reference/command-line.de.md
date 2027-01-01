---
title: "Kommandozeile"
description: "Mit dem Programm CircuitSimCli Skripte und Tests ausführen, Projekte bewerten und Dateien exportieren."
---

# Kommandozeile

`CircuitSimCli` ist Circuit Simulator ohne Fenster. Es lohnt sich, wenn Sie dieselbe Aufgabe oft erledigen, zum Beispiel in einer Stapelverarbeitung: ein Projekt simulieren und die Ergebnisse prüfen, die Zeichnungen exportieren, die Tests laufen lassen oder eine ganze Klasse bewerten.

`CircuitSimCli.exe` liegt im Programmordner, neben `CircuitSim.exe`. Öffnen Sie eine Eingabeaufforderung in diesem Ordner, oder geben Sie den vollen Pfad an.

Die Projektdatei wird nie verändert. Skripte und Tests arbeiten auf einer privaten Kopie.

## Ein Aufruf pro Aufgabe

Jeder Aufruf erledigt eine Aufgabe. Welche, entscheidet der erste Schalter aus dieser Liste, der angegeben ist:

1. `--migrate`: ältere Dateien ins aktuelle Format bringen.
2. `--grade`: Abgaben der Lernenden bewerten.
3. `--script`: ein Skript ausführen.
4. `--test`: Tests ausführen.
5. `--sheets`: die Blätter auflisten.
6. `--netlist`: die Netzliste ausgeben.
7. `--export-report`, `--export-pdf`, `--export-svg`, `--export-png`: exportieren.
8. Ohne diese Schalter: das Projekt simulieren.

## Ein Projekt simulieren

```
CircuitSimCli --project latch.csim --stimuli latch.stim.json --time 5 --signals K1.output,M1.on
```

| Schalter | Was er tut |
|---|---|
| `--project <Datei>` | das Projekt, das geöffnet wird. Ein mitgeliefertes Beispiel heißt `:/examples/<Name>.csim`, z. B. `:/examples/latch.csim` |
| `--stimuli <Datei>` | eine Stimulus-Datei: Eingaben zu bestimmten Zeiten und die erwarteten Werte (siehe unten) |
| `--time <s>` | simuliert mindestens so lange, in Sekunden. Der Lauf erreicht immer den letzten Stimulus und die letzte Erwartung |
| `--signals <a,b,...>` | Signale, die am Ende ausgegeben werden, als `signal <Name> <Wert>`. Die Namen schreiben Sie wie unter [Signale und Messwerte](signals-and-measurements.md) |
| `--trace <Datei.csv>` | schreibt die aufgezeichneten Werte der `--signals` über den ganzen Lauf: eine Zeitspalte und eine Spalte pro Signal, eine Zeile bei jeder Änderung |
| `--export-timing <Datei.svg \| Datei.png>` | zeichnet das Zeitdiagramm der `--signals` über den ganzen Lauf, eine Spur pro Signal |

Potenziale (`Q1.13`) und Anschlussströme (`Q1.13.i`) werden nur aufgezeichnet, wenn Sie sie in `--signals` nennen und dazu `--trace` oder `--export-timing` angeben.

### Die Stimulus-Datei

Eine Stimulus-Datei (`*.stim.json`) hat zwei Listen. **stimuli** sind die Eingaben, in der angegebenen Reihenfolge. **expectations** sind die Werte, die geprüft werden, in zeitlicher Reihenfolge.

```json
{
    "stimuli": [
        { "time": 0.1,  "target": "S2.switchManual", "kind": "set", "value": true },
        { "time": 0.15, "target": "S2.switchManual", "kind": "set", "value": false }
    ],
    "expectations": [
        { "time": 0.2, "signal": "K1.output", "value": true },
        { "time": 1.0, "signal": "T1.progress", "value": 0.29, "tolerance": 0.001 }
    ]
}
```

Die Feldnamen bleiben englisch. Ein Stimulus hat `time` (in s), `target` und `kind`:

| kind | Was er tut | Weitere Felder |
|---|---|---|
| `set` (Vorgabe) | setzt einen Schalter oder Taster | `value`: true oder false |
| `toggle` | schaltet ihn in den anderen Zustand | – |
| `analog` | setzt einen analogen Eingang | `value`: eine Zahl |
| `adjust` | verstellt einen analogen Eingang um Schritte | `steps`: eine Zahl |
| `parameter` | ändert einen Parameter eines Bauteils während des Laufs | `key`, `value` |
| `force` | forct einen SPS-Eingang oder -Ausgang, z. B. `A1.%I0.0` oder `A1."Start"` | `value`: true / false, oder eine Zahl für ein Wort |
| `unforce` | hebt das Forcen eines Operanden auf, oder aller Operanden, wenn nur die CPU angegeben ist (`A1`) | – |
| `runStop` | schaltet eine SPS-CPU um, z. B. `A1` | `value`: true für RUN, false für STOP |

Merker (`%M`) lassen sich nicht forcen.

Eine Erwartung hat `time` (in s), `signal`, `value` und bei Zahlen `tolerance` (Vorgabe 0).

### Was ausgegeben wird

```
expect 0.200 K1.output true: pass
expect 1.000 T1.progress 0.29: pass
time 5.000
signal K1.output false
signal M1.on false
result pass
```

Die Ausgabe ist immer englisch:

- `expect <Zeit> <Signal> <Wert>: pass`, oder `: FAIL got <Wert>` mit dem gefundenen Wert.
- `time <s>`: die Zeit, die der Lauf erreicht hat.
- `signal <Name> <Wert>` für jedes der `--signals`.
- `trace <n> signals <Zeilen> rows <Datei>` und `timing <Spuren> lanes <Datei>` für die geschriebenen Dateien.
- Die Befunde des Projekts (Fehler und Warnungen), einer pro Zeile.
- `result pass` oder `result fail`.

## Zeichnungen und Berichte exportieren

```
CircuitSimCli --project latch.csim --export-pdf latch.pdf
CircuitSimCli --project latch.csim --export-report bom stueckliste.csv
```

| Schalter | Was er tut |
|---|---|
| `--export-pdf <Datei.pdf>` | alle Blätter in ein PDF |
| `--export-svg <Datei.svg>`, `--export-png <Datei.png>` | alle Blätter als SVG oder PNG; bei mehreren Blättern eine Datei pro Blatt |
| `--reports`, `--no-reports` | mit oder ohne die Seiten der Stückliste und der Verbindungsliste am Ende (Vorgabe: mit) |
| `--export-report <Art> <Datei.csv \| Datei.xlsx>` | ein Bericht als Tabelle. `bom` ist die Stückliste, `wireList` die Verbindungsliste, `plcio` die I/O-Liste. `all` schreibt alle in eine Excel-Arbeitsmappe (nur `.xlsx`) |

Ausgegeben werden `export <Art> <Seiten> pages <Dateien>` oder `report <Art> <Zeilen> rows <Datei>`, danach `result pass` oder `result fail`.

## Netzliste und Blätter

- `--netlist [<Datei.txt | Datei.json>]` gibt die Netzliste der Hauptebene aus. Mit einer Datei wird sie dorthin geschrieben; `.json` ergibt JSON, jeder andere Name den Text. Beides erklärt [Format der Netzliste](netlist-format.md).
- `--sheets <Datei>` listet jedes Blatt jedes Blocks mit seiner Domäne (electrical, logic, ...), so wie die Datei sich öffnet.

## Ein Skript ausführen

```
CircuitSimCli --project latch.csim --script list-devices.js
```

| Schalter | Was er tut |
|---|---|
| `--script <Datei.js>` | führt das Skript auf einer privaten Kopie des Projekts aus. Ohne `--project` beginnt es mit einem neuen, leeren Projekt |
| `--allow-files` | das Skript darf Dateien speichern und exportieren. Ohne diesen Schalter ist die Gruppe files aus |
| `--timeout <s>` | die längste echte Laufzeit des Skripts, in Sekunden. Vorgabe 60; 0 heißt ohne Grenze |

Ausgegeben werden die Ausgaben des Skripts und `result pass` oder `result fail`. Was ein Skript aufrufen kann, steht in der [Skript-API](script-api.md).

## Tests ausführen

```
CircuitSimCli --project latch.csim --test latch.test.js
CircuitSimCli --project latch.csim --test all
```

`--test` nimmt eines davon:

- eine Testdatei (`.test.js`);
- den Namen eines Tests, der im Projekt gespeichert ist;
- `all`: alle Tests, die im Projekt gespeichert sind. Jeder beginnt mit einer Zeile `test <Name>`;
- `exercise`: die Prüfungen der Übung des Projekts gegen die eigene Antwort. Dafür nehmen Sie die Kopie einer oder eines Lernenden.

`--timeout <s>` gilt wie bei Skripten. Ausgegeben werden eine Zeile pro Prüfung (`...: pass` oder `...: FAIL ...`), `hints <n> cost <c>`, wenn Hinweise geöffnet wurden, `points <erreicht>/<max>` und `result pass` oder `result fail`. Wie Sie Tests schreiben, zeigt [Testskripte](../app/test-scripts.md).

## Abgaben bewerten

```
CircuitSimCli --grade latch-master.csim --submissions abgaben --report bewertung.xlsx
```

| Schalter | Was er tut |
|---|---|
| `--grade <test.js \| master.csim>` | womit bewertet wird: ein Testskript oder der Master einer Übung |
| `--submissions <Ordner \| Muster>` | die `.csim`-Dateien eines Ordners, oder ein Muster wie `abgaben/*.csim` |
| `--report <Datei.xlsx \| Datei.csv>` | der Bericht. Excel hat die Blätter **Summary** und **Checks**; CSV enthält die Zusammenfassung |
| `--report-checks <Datei.csv>` | schreibt zusätzlich die Tabelle der Prüfungen als CSV |
| `--timeout <s>` | die Zeitgrenze für jede Abgabe |
| `--isolate` | bewertet jede Abgabe in einem eigenen Prozess. Stürzt eine ab, kostet das nur diese Abgabe |

Jede Abgabe wird für sich bewertet. Eine Datei, die sich nicht öffnet, ein Skriptfehler oder eine Zeitüberschreitung ergibt 0 Punkte mit dem Grund. Mit einem Master ist die Kopie einer anderen Übung ein Fehler, und eine Kopie mit geändertem gesperrtem Inhalt erhält 0 Punkte als `tampered`. Ausgegeben wird pro Abgabe `grade <Datei> <Punkte>/<max> <Status>` (`pass`, `fail`, `error` oder `tampered`), danach `graded <n> submissions <Bericht>`. Den Bericht erklärt [Lösungen der Lernenden bewerten](../app/grading-student-solutions.md).

## Ältere Dateien umwandeln

```
CircuitSimCli --migrate alt.csim neu.csim
CircuitSimCli --migrate abgaben neues-format
```

`--migrate <ein> <aus>` liest eine Datei und schreibt sie im aktuellen Format. Gemischte Blätter einer älteren Datei werden nach Domäne aufgeteilt. Ein Ordner oder ein Muster (`abgaben/*.csim`) wird in den Ordner `<aus>` geschrieben. Wird die Eingabedatei überschrieben, bleibt die alte Datei als `.bak` erhalten.

Ausgegeben wird pro Datei `migrate <ein> <aus> format <n> <k> split`, eine `split`-Zeile für jedes neue Blatt, dann `migrated <Dateien> files <Blätter> split`.

## Weitere Schalter

- `--version` gibt die Version aus.
- `--help` gibt die Liste der Schalter aus.

## Exit-Codes

| Code | Bedeutung |
|---|---|
| 0 | die Aufgabe ist bestanden. Bei `--grade`: der Bericht wurde geschrieben, egal mit welchen Punkten |
| 1 | die Aufgabe ist gescheitert: eine Prüfung oder Erwartung schlug fehl, eine Datei ließ sich nicht öffnen oder schreiben, oder ein Schalter war falsch |

Mit `--netlist` ohne Datei besteht die Ausgabe nur aus der Netzliste, ohne `result`-Zeile; der Code ist 0.

## Lizenz

Die Kommandozeile verwendet die Lizenz dieses Computers, genau wie die App.

## Verwandte Seiten

- [Automatisieren mit Skripten](../app/automation-with-scripts.md)
- [Testskripte](../app/test-scripts.md)
- [Signale und Messwerte](signals-and-measurements.md)
