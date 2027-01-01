---
title: "Testskripte"
description: "Testskripte schreiben, die eine Schaltung bedienen und ihr Verhalten prüfen, und sie im Panel Tests oder auf der Kommandozeile ausführen."
---

# Testskripte

Ein **Testskript** bedient Ihre Schaltung wie ein Mensch: Es drückt Taster, wartet und prüft, was passiert. Sie schreiben es einmal. Nach jeder Änderung an der Schaltung führen Sie es erneut aus und sehen sofort, ob die Schaltung noch funktioniert. Lehrpersonen verwenden dieselben Skripte als Prüfungen einer [Übung](exercises.md).

Diese Seite zeigt das Panel **Tests**, einen ersten Test für ein mitgeliefertes Beispiel, die wichtigsten Testaufrufe und wie Sie Tests auf der Kommandozeile ausführen.

## Das Panel Tests öffnen

Klicken Sie im Menüband-Tab **Werkzeuge** in der Gruppe **Automatisierung** auf **Tests**. Unten öffnet sich das Panel **Tests**. **Alle Tests ausführen** in derselben Gruppe führt alle Tests auf einmal aus.

<figure markdown="span">
  ![Das Panel Tests mit zwei Tests einer Selbsthaltung: die Zeilen Start and stop und P1 after 1 s mit den Ergebnissen bestanden und NICHT BESTANDEN und ihren Punkten](../assets/media/light/tests-panel.png){ width="800" }
</figure>

Das Panel listet die Tests des Projekts mit den Spalten **Test**, **Ergebnis**, **Punkte** und **Detail**. Die Schaltflächen:

- **Ausführen** führt die gewählten Tests aus.
- **Alle ausführen** führt jeden Test der Liste aus.
- **Stopp** hält nach dem laufenden Test an.
- **Sichtbar ausführen** führt den gewählten Test aus und spielt ihn in Ihrer Simulation ab, damit Sie zusehen können.
- **Aus Aufzeichnung hinzufügen...** macht aus dem, was Sie in der laufenden Simulation geschaltet haben, einen neuen Test.
- **Öffnen...** fügt der Liste eine Testskriptdatei (`.test.js`) hinzu.
- **Entfernen** entfernt den gewählten eingebetteten Test aus dem Projekt oder die Datei aus der Liste.

Ein Test läuft **privat**: Ihr Dokument und Ihre Simulation bleiben unverändert. Nur **Sichtbar ausführen** spielt den Test in Ihrer eigenen Simulation ab. Seine Ergebnisse erscheinen dann im Panel **Meldungen**.

## Ihr erster Test

Dieser Test prüft die Selbsthaltung im Beispiel Selbsthaltung: S2 startet den Motor, das Schütz K1 hält sich selbst, die Leuchte H1 leuchtet nach dem Zeitrelais T1, und S1 schaltet alles ab.

1. Öffnen Sie **Datei › Beispiel öffnen › Erste Schritte › Selbsthaltung (hier beginnen)**.
2. Schreiben Sie diesen Test in einen Texteditor und speichern Sie ihn als `latch.test.js`:

    ```js
    test.name('Selbsthaltung: Start und Stopp');
    wait(0.05);
    test.expect('K1.output', false, {label: 'K1 am Anfang aus'});
    press('S2.switchManual', 0.1);
    test.expect('K1.output', true, {label: 'S2 startet K1'});
    wait(0.5);
    test.expect('K1.output', true, {label: 'K1 hält sich selbst', points: 2});
    test.expect('M1.on', true, {label: 'M1 läuft'});
    waitUntil('H1.on', true, 5, {label: 'H1 leuchtet nach T1'});
    press('S1.switchManual', 0.1);
    wait(0.1);
    test.expect('K1.output', false, {label: 'S1 stoppt K1'});
    ```

3. Klicken Sie im Panel **Tests** auf **Öffnen...** und wählen Sie `latch.test.js`.
4. Wählen Sie den Test und klicken Sie auf **Ausführen**.

Jede Prüfung bekommt eine eigene Zeile mit **ok** oder **FEHLER**. **Detail** zeigt den Wert, den der Test vorgefunden hat. Die Zeile unter der Liste zählt alles zusammen, zum Beispiel `1 bestanden, 0 nicht bestanden (6/6 Punkte)`. Ein Doppelklick auf ein Ergebnis springt zu seinem Bauteil.

Die Texte in `test.name` und `label` schreiben Sie selbst. Sie erscheinen genau so in der Spalte **Test**.

!!! tip "Signalnamen finden"
    Ein Signalname besteht aus dem BMK, einem Punkt und dem Signal, etwa `K1.output` oder `S2.switchManual`. Die Signalnamen sind auch in der deutschen Oberfläche englisch. Klicken Sie mit der rechten Maustaste auf ein Bauteil und wählen Sie **Zum Oszilloskop hinzufügen**: Das [Oszilloskop](scope-and-timing-diagram.md) zeigt die genauen Namen. [Signale und Messungen](../reference/signals-and-measurements.md) listet alle auf.

## Einen Test aus einer Aufzeichnung machen

Sie müssen nicht jeden Schritt eintippen. Lassen Sie die App mitschreiben:

1. Starten Sie die Simulation und bedienen Sie die Schaltung von Hand.
2. Klicken Sie im Tab **Simulation** in der Gruppe **Aufzeichnung** auf **Als Testskript**. Die App schreibt eine `.test.js` mit Ihren Schritten und einer Prüfung für jede Spur des Oszilloskops.
3. Öffnen Sie die Datei in einem Texteditor und löschen Sie die Prüfungen, die Sie nicht brauchen.

Soll der Test im Projekt statt in einer Datei liegen, klicken Sie bei laufender Simulation im Panel **Tests** auf **Aus Aufzeichnung hinzufügen...**. Der Test zeigt dann **Im Projekt eingebettet** und wird mit dem Projekt gespeichert.

## Die Testaufrufe

| Aufruf | Was er tut |
|---|---|
| `test.name('Text')` | Benennt den Test in der Liste. |
| `press('S2.switchManual', 0.2)` | Drückt einen Taster und lässt ihn nach 0,2 s los (Standard). |
| `set('S1.switchManual', true)` | Setzt einen Eingang und lässt ihn so. |
| `wait(0.5)` | Lässt 0,5 s simulierte Zeit vergehen. |
| `waitUntil('H1.on', true, 5)` | Wartet, bis das Signal den Wert hat, höchstens 5 s (Standard 10 s). Danach schlägt die Prüfung fehl, und der Test läuft weiter. Ein `waitUntil` zählt 0 Punkte, wenn Sie keine `points` angeben. |
| `test.expect('K1.output', true, {...})` | Prüft ein Signal jetzt. |
| `test.expectNever(...)`, `test.expectAlways(...)` | Prüfen, dass ein Signal zwischen `from` und `to` (in s) einen Wert nie oder immer hat. |
| `test.check('Text', Bedingung, {points: 1})` | Prüft eine beliebige Bedingung, die Sie in JavaScript schreiben. |
| `value('M1.on')` | Liest ein Signal, für eigene Bedingungen. |
| `now()` | Die simulierte Zeit in s. |
| `test.timeLimit(30)` | Erlaubt höchstens 30 s simulierte Zeit. Ein Test, der darüber läuft, endet mit **Fehler**. |

Die Optionen `{label, points, tolerance}` stehen am Ende einer Prüfung:

- `label` ist der Text in der Spalte **Test**.
- `points` ist, was die Prüfung wert ist (Standard 1, bei `waitUntil` 0).
- `tolerance` erlaubt bei Zahlen eine kleine Abweichung, etwa `{tolerance: 0.5}` für eine Spannung in V.

Im Skript schreiben Sie Dezimalzahlen mit Punkt: `0.5`, nicht `0,5`.

Übungen haben weitere Aufrufe, etwa `test.faultFound(...)`, `test.measured(...)` und `test.hintsUsed()`. SPS-Projekte haben `test.plcState('A1')` und `test.plcStep('A1', 3)`. Die [Skript-API](../reference/script-api.md) beschreibt jeden Aufruf.

Die Beispiele mit mitgelieferten Tests (die Logik-, Schranken-, Garagen-, Parkhaus- und SPS-Beispiele) zeigen weitere Muster.

## Grenzen

Ein Test endet, wenn er eine dieser Grenzen überschreitet:

- 1 MB Skript,
- 60 s echte Zeit,
- 200.000 Aufrufe,
- 3.600 s simulierte Zeit.

## Tests auf der Kommandozeile ausführen

`CircuitSimCli` führt Tests aus, ohne das Fenster zu öffnen, zum Beispiel in einer Stapelverarbeitung:

```text
CircuitSimCli --project latch.csim --test latch.test.js
```

Statt einer Datei geben Sie den Namen eines eingebetteten Tests an, `all` für alle Tests oder `exercise` für die Prüfungen einer Übung. Die Konsole zeigt eine Zeile pro Prüfung (`pass`, oder `FAIL` mit dem vorgefundenen Wert), danach `points <erreicht>/<max>` und `result pass` oder `result fail`. Die Ausgabe der Kommandozeile ist immer englisch. `--timeout <s>` ändert die Grenze von 60 s.

Alle Optionen finden Sie unter [Kommandozeile](../reference/command-line.md).

## Wenn etwas nicht klappt

| Meldung oder Anzeichen | Bedeutung | Was tun |
|---|---|---|
| Das Ergebnis ist **Fehler** | Das Skript selbst hat einen Fehler, oder es nennt ein Signal, das es nicht gibt. | **Detail** lesen. BMK und Signal auf Tippfehler prüfen. |
| Eine `waitUntil`-Prüfung schlägt fehl | Das Signal hat den Wert nicht rechtzeitig erreicht. | Die Schaltung prüfen oder eine längere Zeit angeben. |
| Eine Zahlenprüfung verfehlt den Wert knapp | Der Wert liegt nah dran, ist aber nicht genau gleich. | `tolerance` angeben, etwa `{tolerance: 0.01}`. |
| **Sichtbar ausführen** meldet, dass der Test keine Stimuli angewendet hat | Der Test prüft nur und drückt oder setzt nichts. | Es gibt nichts zu sehen; **Ausführen** verwenden. |
| Der Test endet vorzeitig mit **Fehler** | Er hat eine Grenze überschritten, etwa die Zeit aus `test.timeLimit()`. | Kürzer warten oder die Grenze erhöhen. |

## Verwandte Seiten

- [Automatisieren mit Skripten](automation-with-scripts.md): Skripte, die das Projekt ändern.
- [Übungen](exercises.md): Tests als Prüfungen einer Übung.
- [Lösungen der Lernenden bewerten](grading-student-solutions.md): die Prüfungen über viele Dateien laufen lassen.
- [Skript-API](../reference/script-api.md): jeder Aufruf und seine Optionen.
- [Kommandozeile](../reference/command-line.md): alle Optionen von `CircuitSimCli`.
