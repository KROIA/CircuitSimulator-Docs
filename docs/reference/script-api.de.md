---
title: "Skript-API"
description: "Die Objekte und Funktionen, die Sie in Makros und Testskripten verwenden können."
---

# Skript-API

Skripte schreiben Sie in JavaScript. Ein Skript kann jeden Befehl der App aufrufen, den ein Skript verwenden darf, dazu einige Hilfsfunktionen für Tests. Diese Seite zeigt, wie Sie sie aufrufen und was sie zurückgeben.

Für ein erstes Skript lesen Sie [Automatisieren mit Skripten](../app/automation-with-scripts.md), für einen ersten Test [Testskripte](../app/test-scripts.md).

## Einen Befehl aufrufen

Jeder Befehl ist eine Methode, die so heißt wie die ID des Befehls. Sie erhält **ein Objekt** mit den Argumenten:

```js
edit.setTag({ device: "K1", tag: "K2" });
sim.input({ target: "S1.switchManual", value: true });
const parts = query.parts();
```

- Argumente, die Sie weglassen, erhalten ihren Vorgabewert.
- Der Tab **API** im Panel **Skripte** führt jede Methode mit ihren Argumenten auf. [Befehle](commands.md) listet die Befehle nach Bereichen.
- Bauteile, Anschlüsse, Netze und Signale benennen Sie wie unter [Signale und Messwerte](signals-and-measurements.md).

### Was eine Methode zurückgibt

| Der Befehl liefert | Das Skript erhält |
|---|---|
| true / false, eine Zahl, einen Text | dasselbe |
| eine Liste oder einen Datensatz | ein JavaScript-Array oder -Objekt |
| einen Punkt | `[x, y]` |
| eine ID | ihren Text |
| nichts | `null` |

### Wenn ein Befehl scheitert

Ein gescheiterter Befehl löst einen Fehler aus. Sein Text ist die Meldung des Befehls, zum Beispiel zu einem unbekannten BMK. Das Skript hält an dieser Zeile an, außer Sie fangen den Fehler ab:

```js
try {
    edit.setTag({ device: "K99", tag: "K9" });
} catch (e) {
    log("BMK konnte nicht gesetzt werden: " + e);
}
```

### Ausgaben schreiben

`log(text)` schreibt eine Zeile in die Ausgabe. `print()` und `console.log()` tun dasselbe.

## Methodengruppen

Die Methoden sind in vier Gruppen eingeteilt. Testskripte und die Kommandozeile schalten eine ganze Gruppe ab; in der App schalten Sie einzelne Methoden ein oder aus.

| Gruppe | Was sie enthält |
|---|---|
| read | alle Befehle, die nur lesen (`query.*` und andere) |
| edit | alle übrigen Befehle: die Befehle, die das Projekt ändern, auch die für Szenen, Baugruppen, SPS-Programme und Rahmen (`scene.*`, `assembly.*`, `plc.*`, `frame.*`), und die Ansichtsbefehle |
| sim | `sim.*` und `trace.*`: die Simulation |
| files | Befehle, die speichern oder exportieren (`file.save`, `file.saveAs`, `file.exportPdf`, `report.export`, `trace.exportCsv`, `sim.saveRecording`, `library.export`, `scope.export`, `phasor.export` und ähnliche), Änderungen an Ihren eigenen Vorlagendateien sowie das Schreiben in Bibliotheken mit `library.new`, `library.addItem`, `library.removeItem`, `library.renameItem` |

- In der App listet der Tab **Methods** unter **Extras › Einstellungen**, Seite **Allgemein › Skripte**, die Methoden nach Gruppen; jede lässt sich ein- oder ausschalten. Dialoge, die Hilfe und `test.run` sind im Panel **Skripte** immer aus.
- In Testskripten ist die Gruppe files immer aus.
- Auf der Kommandozeile ist die Gruppe files aus, außer Sie geben `--allow-files` an.

Ruft ein Skript eine Methode aus einer abgeschalteten Gruppe auf, wird es abgelehnt, bevor es läuft.

## Hilfsfunktionen für Tests

Ein Testskript hat diese zusätzlichen Funktionen. Die Argumente stehen in fester Reihenfolge; die Optionen kommen als Objekt ans Ende.

| Aufruf | Gibt zurück | Was er tut |
|---|---|---|
| `test.name(text)` | – | der Name des Tests in der Liste |
| `test.expect(signal, value, {tolerance, points, label})` | true, wenn bestanden | prüft den Wert eines Signals jetzt |
| `test.check(label, condition, {points})` | true, wenn bestanden | prüft eine beliebige Bedingung, die Sie selbst berechnen |
| `test.expectNever(signal, value, {from, to, tolerance, points, label})` | true, wenn bestanden | das Signal hatte zwischen `from` und `to` (in s) nie diesen Wert |
| `test.expectAlways(signal, value, {from, to, tolerance, points, label})` | true, wenn bestanden | das Signal hatte zwischen `from` und `to` (in s) immer diesen Wert |
| `test.timeLimit(seconds)` | die neue Grenze | senkt die simulierte Zeit, die der Test erreichen darf |
| `press(target, seconds)` | die Zeit | betätigt einen Taster, wartet `seconds` (Vorgabe 0,2) und lässt ihn wieder los |
| `set(target, value)` | – | setzt einen Eingang: true / false für einen Schalter, eine Zahl für einen analogen Eingang |
| `wait(seconds)` | die Zeit | lässt simulierte Zeit vergehen |
| `waitUntil(signal, value, timeout, {tolerance, points, label})` | true, wenn erreicht | simuliert, bis das Signal den Wert hat, höchstens `timeout` s (Vorgabe 10). Läuft die Zeit ab, schlägt diese Prüfung fehl, und das Skript läuft weiter |
| `value(signal)` | der Wert | liest ein Signal jetzt |
| `now()` | die Zeit in s | die simulierte Zeit; 0, bevor die Simulation startet |
| `test.plcState(cpu)` | `"RUN"` oder `"STOP"` | der Zustand einer SPS-CPU, z. B. `test.plcState("A1")` |
| `test.plcStep(cpu, step)` | 1 oder 0 | ob Schritt X`step` einer GRAFCET-Ablaufkette aktiv ist, z. B. `test.plcStep("A1", 3)` |

Hinweise:

- `from` ist standardmäßig 0, `to` der aktuelle Zeitpunkt. Liegt `to` in der Zukunft, läuft die Simulation zuerst bis dorthin.
- `test.expectNever` und `test.expectAlways` lesen die Aufzeichnung. Ein Potenzial oder Anschlussstrom muss vorher aufgezeichnet werden, mit `trace.add({ signal: "Q1.13" })`.
- `points` ist standardmäßig 1, bei `waitUntil` 0.
- Die meisten Hilfsfunktionen starten die Simulation, wenn sie noch nicht läuft.

### Prüfungen einer Übung

In den Prüfungen einer [Übung](../app/exercises.md) gibt es zusätzlich diese Funktionen. Sie lesen die Antwort der Lernenden so, wie sie beim Start der Prüfung war.

| Aufruf | Gibt zurück | Was er tut |
|---|---|---|
| `test.faultFound(id, {points, kind, label})` | die vergebenen Punkte | die Lernenden haben die Störung `id` an der richtigen Stelle markiert. Mit `kind: true` (Vorgabe) muss auch die markierte Art stimmen; eine Markierung mit anderer Art erhält die halben Punkte. `kind: false` gibt die vollen Punkte schon für die richtige Stelle |
| `test.measured(from, to, {points, label})` | true, wenn bestanden | die Lernenden haben zwischen diesen zwei Punkten gemessen, in beliebiger Reihenfolge. Ein Punkt ist ein Anschluss, ein Netz oder eine Leitungs-ID |
| `test.measurements()` | eine Zahl | wie viele Messungen die Lernenden gemacht haben |
| `test.hintsUsed()` | eine Zahl | wie viele Hinweise die Lernenden geöffnet haben |
| `exercise.answer()` | ein Objekt | die ganze Antwort: `marks`, `measurements`, `hintsUsed`, `hintCost`, `elapsedMs`, `submitted` |

Das Ergebnis von `test.faultFound` nennt nur die ID der Störung, nie ihren Ort oder ihre Art. Die Kosten der geöffneten Hinweise werden von den Punkten abgezogen.

## Tests im Projekt

Diese Befehle verwalten die Tests, die im Projekt gespeichert sind:

| Befehl | Was er tut |
|---|---|
| `test.add({ name, code })` | fügt einen Test hinzu oder ersetzt den Code des Tests mit diesem Namen |
| `test.remove({ name })` | entfernt einen Test |
| `test.list()` | listet die Tests: `[{ name, code }]` |
| `test.run({ name })`, `test.run({ code })`, `test.run({ file })` | führt einen Test privat aus und gibt sein Ergebnis zurück |
| `test.runAll()` | führt alle Tests des Projekts aus |

`test.run` und `test.runAll` funktionieren nicht innerhalb eines Tests.

## Beispiel: ein Test mit eigener Prüfung

```js
test.name("Motor läuft hoch");
press("S2.switchManual");
wait(2);
test.expect("M1.rpm", 1450, { tolerance: 50, label: "volle Drehzahl nach 2 s" });
const power = value("M1.p");
test.check("Leistung unter 2 kW", power < 2000, { points: 1 });
```

## Grenzen

Ein Skriptlauf endet, wenn er eine seiner Grenzen überschreitet: die Größe des Skripts, die echte Laufzeit, die Zahl der Aufrufe oder die simulierte Zeit. Die Werte stehen unter [Testskripte](../app/test-scripts.md#grenzen).
