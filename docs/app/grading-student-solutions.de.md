---
title: "Lösungen der Lernenden bewerten"
description: "Viele Projekte der Lernenden auf einmal mit Ihrer Übung oder einem Testskript bewerten, in der App oder auf der Kommandozeile."
---

# Lösungen der Lernenden bewerten

Wenn eine Klasse ihre Projekte abgibt, wollen Sie nicht jede Datei einzeln öffnen. CircuitSimulator führt auf jeder Datei dieselben Prüfungen aus und liefert eine Tabelle mit den Punkten. Sie bewerten in der App mit einem Dialog oder auf der Kommandozeile, etwa für einen ganzen Kurs in einem Durchgang.

Sie bewerten gegen eines von beiden:

- den **Master** einer [Übung](exercises.md): Seine Prüfungen bewerten jede Kopie der Lernenden, und die App erkennt außerdem, wenn jemand etwas Gesperrtes verändert hat;
- ein **Testskript** (`.test.js`, siehe [Testskripte](test-scripts.md)): Es bewertet jedes Projekt, auch eines, das keine Übung ist. Das geht nur auf der Kommandozeile.

## Bevor Sie die Übung austeilen

Probieren Sie Ihre Prüfungen zuerst aus. Ein Fehler in einer Prüfung kostet alle Lernenden Punkte.

1. Öffnen Sie den Master.
2. Klicken Sie im Tab **Übung** auf **Prüfungen testen**. Die Prüfungen laufen auf dem Master ohne Antwort und auf einer Musterantwort. Die Musterantwort sollte alle Punkte bekommen.
3. Bei einer Aufbauübung speichern Sie Ihre Lösung in einer Kopie des Masters und klicken auf **Mit Lösungsdatei testen...**. Ihre Lösung sollte alle Punkte bekommen.

[Übungen](exercises.md) erklärt beides genauer.

<figure markdown="span">
  ![Prüfungen testen im Panel Übung des Selbsthaltungs-Masters: die Master-Schaltung ohne Antwort und die Musterantwort, mit einer Zeile pro Prüfung](../assets/media/light/exercise-test-checks.png){ width="600" }
</figure>

## In der App bewerten

Das Bewerten gehört zum Master und braucht deshalb die Funktion **Ausbildung** der Lizenz. Es ändert nichts am Master.

1. Sammeln Sie die gespeicherten Kopien der Lernenden, zum Beispiel in einem Ordner.
2. Öffnen Sie den Master der Übung. Hat er Änderungen, speichern Sie ihn zuerst: Die Dateien werden gegen den Master bewertet, wie er gerade geöffnet ist.
3. Klicken Sie auf **Abgaben bewerten...**. Sie finden den Befehl im Tab **Übung** in der Gruppe **Bewertung**, im Panel **Übung** und unter **Extras › Übung**.
4. Klicken Sie auf **Dateien...**, um einzelne Kopien zu wählen, oder auf **Ordner...**, um jede `.csim`-Datei eines Ordners zu bewerten.

Die Bewertung läuft im Hintergrund. Ein Balken zeigt, wie viele Dateien fertig sind. **Abbrechen** hält nach der Datei an, die gerade bewertet wird.

<figure markdown="span">
  ![Der Dialog Abgaben bewerten mit drei bewerteten Kopien: Punkte, Max., Ergebnis und Manipuliert pro Datei und die Prüfungszeilen der aufgeklappten Kopien](../assets/media/light/exercise-grading-dialog.png){ width="600" }
</figure>

### Die Tabelle lesen

Die Tabelle hat eine Zeile pro Datei:

| Spalte | Was sie zeigt |
|---|---|
| **Datei** | Die Datei der oder des Lernenden. |
| **Punkte** | Die Punkte der Prüfungen, abzüglich der Kosten für genutzte Hinweise, mindestens 0. |
| **Max.** | Die höchste Punktzahl der Übung. |
| **Ergebnis** | **bestanden**, wenn jede Prüfung bestanden ist, **nicht bestanden**, wenn eine fehlschlug, **Fehler**, wenn die Datei nicht bewertet werden konnte. |
| **Manipuliert** | **ja**, wenn der gesperrte Inhalt oder die Störungen vom Master abweichen. Die Datei erhält dann 0 Punkte. |
| **Bemerkung** | Warum eine Datei 0 Punkte erhielt, etwa der Grund für einen Fehler. |

Klappen Sie eine Zeile auf, um jede Prüfung dieser Datei zu sehen. Die Zeile unter der Tabelle zählt zusammen, zum Beispiel *3 Dateien bewertet: 2 bestanden, 1 nicht bestanden, 0 manipuliert.*

### Den Bericht exportieren

Klicken Sie auf **Exportieren...** und wählen Sie den Dateityp:

- **Excel-Arbeitsmappe (\*.xlsx)**: das Blatt **Übersicht** mit einer Zeile pro Datei und das Blatt **Prüfungen** mit jeder Prüfung jeder Datei.
- **CSV-Datei (\*.csv)**: nur die Übersicht, für eine Tabellenkalkulation oder das System Ihrer Schule.

<figure markdown="span">
  ![Das Blatt Summary eines Bewertungsberichts der englischen Oberfläche mit zwei Kopien: Punkte, Wertung, Status pass und fail und die Spalten Measurements, Hints und Time (s)](../assets/media/light/exercise-grading.png){ width="600" }
</figure>

Bei einer Übung hat die Übersicht außerdem die Spalten **Messungen**, **Hinweise** und **Zeit (s)** (die Arbeitszeit).

## Auf der Kommandozeile bewerten

`CircuitSimCli` bewertet, ohne das Fenster zu öffnen. Dafür brauchen Sie keine Lizenz.

```text
CircuitSimCli --grade latch-master.csim --submissions abgaben --report bewertung.xlsx
```

- `--grade` nennt den Master (`.csim`) oder ein Testskript (`.test.js`).
- `--submissions` nennt einen Ordner (jede `.csim`-Datei darin) oder ein Muster wie `abgaben/*.csim`.
- `--report` nennt den Bericht: `.xlsx` mit den Blättern Summary und Checks oder `.csv` mit der Übersicht. Die Kommandozeile schreibt Blattnamen, Spalten und Texte immer englisch.

Weitere Optionen:

| Option | Was sie tut |
|---|---|
| `--report-checks <datei.csv>` | Schreibt zusätzlich die Tabelle der Prüfungen als CSV-Datei. |
| `--timeout <s>` | Die längste Zeit, die eine Datei dauern darf. Eine Datei, die länger braucht, erhält 0 Punkte mit dem Grund. |
| `--isolate` | Bewertet jede Datei in einem eigenen Prozess. Bringt eine Datei das Programm zum Absturz, erhält nur diese Datei 0 Punkte, und die Bewertung läuft weiter. |

Die Konsole gibt eine Zeile pro Datei aus, danach eine Summe. Die Ausgabe ist immer englisch:

```text
grade anna.csim 4/4 pass
grade ben.csim 1/4 fail
graded 2 submissions bewertung.xlsx
```

Jede Zeile nennt nur den Dateinamen. Der Rückgabewert ist 0, sobald der Bericht geschrieben ist, auch wenn Dateien durchgefallen sind. 1 bedeutet, dass die Bewertung nicht laufen konnte, zum Beispiel weil der Master nicht öffnet oder der Ordner keine `.csim`-Dateien enthält.

Jede Datei wird für sich bewertet, mit ihren eigenen Störungen. Mit einem Master ist die Kopie einer anderen Übung ein **error**, und veränderter gesperrter Inhalt ist **tampered** (0 Punkte).

Um eine einzelne Übungskopie gegen ihre eigenen Prüfungen zu testen, verwenden Sie `CircuitSimCli --project <kopie.csim> --test exercise`.

Alle Optionen finden Sie unter [Kommandozeile](../reference/command-line.md).

## Die Ergebnisse

| Ergebnis | Bedeutung | Punkte |
|---|---|---|
| `pass` (bestanden) | Jede Prüfung ist bestanden. | Die Punkte der Prüfungen, abzüglich der Hinweiskosten. |
| `fail` (nicht bestanden) | Mindestens eine Prüfung schlug fehl. | Die Punkte der bestandenen Prüfungen, abzüglich der Hinweiskosten. |
| `tampered` (manipuliert) | Die Störungen oder der gesperrte Inhalt weichen vom Master ab. | 0 |
| `error` (Fehler) | Die Datei lässt sich nicht öffnen, gehört zu einer anderen Übung, das Skript schlug fehl, oder die Zeit lief ab. | 0 |

## Wenn etwas nicht klappt

| Meldung oder Anzeichen | Bedeutung | Was tun |
|---|---|---|
| *Öffnen Sie den Master der Übung, um die Dateien der Lernenden zu bewerten.* | Das offene Projekt ist eine Kopie für Lernende oder keine Übung. | Ihren Master öffnen. |
| *Die Übung hat noch keine Prüfungen: Schreiben Sie sie zuerst in das Feld Prüfungen im Panel Übung.* | Es gibt nichts, womit bewertet werden kann. | Die Prüfungen schreiben, dann **Prüfungen testen** klicken. |
| *… enthält keine Projektdateien (\*.csim).* | Im gewählten Ordner liegen keine Kopien. | Den Ordner mit den `.csim`-Dateien wählen. |
| Eine Datei hat das Ergebnis **Fehler** | Die Datei lässt sich nicht öffnen, oder sie ist die Kopie einer anderen Übung. | Die **Bemerkung** lesen. Die richtige Datei anfordern. |
| Alle Dateien erhalten wenig Punkte | Eine Prüfung ist falsch oder zu streng. | **Prüfungen testen** und **Mit Lösungsdatei testen...** am Master ausführen. |
| Auf der Kommandozeile beendet eine Datei den ganzen Lauf | Das Programm ist bei dieser Datei abgestürzt. | `--isolate` anfügen. |

## Verwandte Seiten

- [Übungen](exercises.md): eine Übung erstellen, sperren und austeilen.
- [Testskripte](test-scripts.md): die Prüfungen schreiben.
- [Kommandozeile](../reference/command-line.md): alle Optionen von `CircuitSimCli`.
