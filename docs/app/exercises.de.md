---
title: "Übungen"
description: "Fehlersuchen und Aufbauübungen mit verborgenen Störungen erstellen, eine Fassung für Lernende ausgeben und die Antworten auf der Kommandozeile bewerten."
---

# Übungen

Eine **Übung** ist ein Projekt, das eine Lehrperson für Lernende vorbereitet. Bei einer **Fehlersuche** ist die Schaltung vollständig, aber die Lehrperson hat eine oder mehrere **Störungen** darin versteckt. Die Lernenden messen, finden die Störungen und markieren sie. Bei einer **Aufbauübung** bauen die Lernenden die Schaltung selbst auf oder vervollständigen sie.

Die Lehrperson arbeitet in der **Masterdatei**. Sie enthält die Aufgabe, die Störungen, die Hinweise, die Prüfungen und die Musterlösung. Daraus exportiert die Lehrperson eine **Fassung für Lernende** und gibt sie aus. Die Lernenden lösen sie, speichern sie und geben sie zurück. Bewertet werden alle Fassungen auf einmal, gegen die Masterdatei.

Zum Erstellen und Ändern einer Übung braucht die Lizenz die Funktion **Ausbildung**. Die Funktion kostet zurzeit nichts (Preis *Kostenlos*), braucht aber eine Lizenzdatei: **Hilfe › Lizenz...** in der App. Übungen öffnen und lösen, messen, die Punkte im Übungsmodus und das Bewerten gehen ohne Lizenz.

## Eine Übung erstellen

1. Öffnen oder zeichnen Sie die Schaltung, zum Beispiel eine Selbsthaltung.
2. Klicken Sie im Menüband-Tab **Übung** auf **Neue Übung**. Ein Klick erstellt eine Fehlersuche; der Pfeil der Schaltfläche bietet auch **Aufbauübung** an. Dieselben Einträge finden Sie unter **Extras** → **Übung**.
3. Rechts neben **Eigenschaften** öffnet sich der Bereich **Übung**. Tragen Sie **Titel** und **Aufgabe** (Markdown) ein und wählen Sie die Einstellungen unter **Modus für Lernende**.
4. Fügen Sie Störungen, Hinweise, Prüfungen und die **Musterlösung** hinzu.
5. Sperren Sie, was die Lernenden nicht ändern dürfen, und legen Sie mit **Erlaubte Bauteile...** fest, was sie platzieren dürfen.
6. Probieren Sie die Übung mit **Mit Störungen simulieren** und **Als Lernende ansehen** aus.
7. Speichern Sie die Masterdatei und klicken Sie dann auf **Für Lernende exportieren...**.

<figure markdown="span">
  ![Die Masterdatei der Selbsthaltungsübung: der Tab Übung, die Störungsmarke F1 auf der Selbsthalteleitung und der Bereich Übung mit Aufgabe, Einstellungen, Störungsliste und zwei Hinweisen](../assets/media/light/exercise-teacher.png){ width="600" }
</figure>

Eine neue Fehlersuche beginnt mit gesperrten Blättern und ohne platzierbare Bauteile. Bei einer neuen Aufbauübung ist nichts gesperrt, und alle Bauteile sind erlaubt.

### Störungen

Klicken Sie mit der rechten Maustaste auf eine Leitung oder ein Bauteil und wählen Sie **Störung hinzufügen**. Das Untermenü zeigt nur die Arten, die zum Element passen:

| Eintrag | Wirkung in der Simulation |
|---|---|
| **Leitungsunterbrechung** | Die Leitung ist an dem Abschnitt unterbrochen, der dem Klick am nächsten liegt. |
| **Offener Anschluss** | Der Anschluss unter dem Mauszeiger ist nicht verbunden. |
| **Offenes Bauteil** | Das Bauteil tut nichts: Eine Spule zieht nicht an, eine Lampe bleibt dunkel. |
| **Offener Pol** | Ein Pol eines Kontakts, eines Schutzgeräts oder eines Wahlschalters schliesst nie. |
| **Verschweißter Pol** | Ein Pol eines Kontakts, eines Schutzgeräts oder eines Wahlschalters ist immer geschlossen. |
| **Hängt auf 0** / **Hängt auf 1** | Ein Logikausgang bleibt auf 0 oder 1. |

Jede Störung erhält eine ID (`F1`, `F2`, ...) und erscheint in der Masterdatei als rotes Kreuz mit dieser ID. Diese Marken sieht nur die Lehrperson; sie werden nie gedruckt oder exportiert. Die Störungen wirken ab dem Start der Simulation. Zeichnung, Schaltungsprüfung und der Bereich **Meldungen** zeigen immer die Schaltung ohne Störungen und verraten deshalb nichts.

### Hinweise, Prüfungen und Lösung

- **Hinweise:** Text eingeben, Kosten in Punkten setzen und auf **Hinweis hinzufügen** klicken. Die Lernenden öffnen die Hinweise einzeln; jeder kostet seine Punkte.
- **Prüfungen:** ein Testskript (siehe [Testskripte](test-scripts.md)), das die Antwort bewertet. `test.faultFound('F1', { points: 3 })` gibt Punkte, wenn die Störung `F1` markiert ist; die richtige Stelle mit der falschen Art ergibt die halben Punkte. `test.measured('K1.13', 'K1.14', { points: 1 })` gibt Punkte für eine Messung zwischen zwei Punkten. `test.measurements()` und `test.hintsUsed()` zählen die Messungen und die Hinweise.
- **Musterlösung:** die Erklärung, die eine Fassung im Übungsmodus nach dem **Abgeben** zeigt.

### Einstellungen

| Einstellung | Standard | Wirkung |
|---|---|---|
| **Messspitze beim Überfahren** | aus bei Fehlersuche | Der Werte-Tooltip an Anschlüssen und Leitungen. |
| **Netzfarben und Werte** | aus bei Fehlersuche | Netzfarben, Stromfluss und Wertanzeigen. |
| **Übungsmodus (Punkte nach dem Abgeben)** | aus | Die Fassung behält die Prüfungen; **Abgeben** zeigt sofort die Punkte. |
| **Lösung nach dem Abgeben zeigen** | aus | Eine Fassung im Übungsmodus zeigt nach dem **Abgeben** die Musterlösung. |
| **KI-Assistent:** | **Tutor** | **Aus**, **Tutor** oder **Vollständig**. |

### Sperren, ausprobieren und exportieren

- **Für Lernende sperren** sperrt die Auswahl oder, wenn nichts ausgewählt ist, das aktuelle Blatt. Der Pfeil bietet **Aktuelles Blatt sperren**, **Auswahl sperren**, **Alles sperren** und dieselben Einträge zum Freigeben.
- **Erlaubte Bauteile...** legt fest, welche Bauteile die Lernenden platzieren dürfen: alle oder eine Liste.
- **Mit Störungen simulieren** schaltet die Störungen für Ihre eigene Simulation ein oder aus, ab dem nächsten Start.
- **Als Lernende ansehen** zeigt das Projekt so, wie die Lernenden es sehen: schreibgeschützt und ohne Marken. Ein zweiter Klick beendet die Ansicht.
- **Für Lernende exportieren...** schreibt die Fassung für Lernende, standardmässig als `<master>-student.csim`. Prüfungen und Lösung bleiben in der Masterdatei, ausser im Übungsmodus.
- **Prüfungen testen** führt die Prüfungen zweimal aus, ohne die Übung zu ändern: mit der **Masterschaltung ohne Antwort** (eine Fehlersuche sollte hier wenige oder keine Punkte erhalten) und mit einer **Musterantwort**, die jede Störung markiert und jede Messung protokolliert, nach der die Prüfungen fragen (sie sollte alle Punkte erhalten). Der Bereich zeigt eine Zeile pro Prüfung, zum Beispiel *Störung F1 gefunden* oder *Gemessen zwischen S1:2 und S2:2*, mit *bestanden* oder *NICHT BESTANDEN* und dem Grund.

<figure markdown="span">
  ![Prüfungen testen im Bereich Übung der Selbsthaltungs-Masterdatei: die Masterschaltung ohne Antwort und die Musterantwort, mit einer Zeile pro Prüfung](../assets/media/light/exercise-test-checks.png){ width="600" }
</figure>

!!! warning "Die Masterdatei aufbewahren"
    Zum Bewerten braucht es die Masterdatei. Wenn Sie nach dem Ausgeben die Störungen oder die Sperren ändern, werden die früheren Fassungen als `tampered` bewertet. Exportieren Sie dann neu und geben Sie die neue Fassung aus.

## Eine Übung lösen

Öffnen Sie die Datei der Lehrperson mit **Datei** → **Öffnen...** oder auf der Startseite mit **Übung öffnen...**. Eine Fassung für Lernende öffnet sich im Modus für Lernende. Der Bereich **Übung** zeigt die Aufgabe (falls er verborgen ist: **Ansicht** → **Übung**). Im Menüband-Tab **Simulation** stehen in der Gruppe **Übung** die Schaltflächen **Messen**, **Störung markieren**, **Hinweis** und **Abgeben**.

<figure markdown="span">
  ![Die Fassung für Lernende der Selbsthaltungsübung während der Simulation: ein Messwert an der schwarzen Messspitze, eine orange Markierung auf einer Leitung und der Bereich Übung mit Aufgabe, Markierungen, einem angezeigten Hinweis und der Messliste](../assets/media/light/exercise-student.png){ width="600" }
</figure>

Die Fassung für Lernende verbirgt die Störungen und, ausser im Übungsmodus, die Prüfungen und die Lösung. Bei einer Fehlersuche sind die Messspitze beim Überfahren und die Netzfarben meist aus, das **Oszilloskop** nimmt keine Potenziale oder Ströme auf, und **Eigenschaften** zeigt keine Spannungen oder Ströme. Den eigenen Zustand zeigen die Bauteile weiterhin: Eine Lampe leuchtet, eine Spule zieht an.

1. Simulation starten.
2. **Messen:** zuerst die rote, dann die schwarze Messspitze setzen (auf einen Anschluss oder eine Leitung). Der Messwert in V DC und V AC erscheint an der schwarzen Messspitze und in der Liste **Messungen**. Mit ++"Esc"++ verwerfen Sie die rote Messspitze.
3. **Störung markieren:** das Bauteil, die Leitung oder den Anschluss anklicken, das bzw. die vermutlich gestört ist, und die Art wählen. Die Markierung erscheint als orange Fahne. Ein erneutes Markieren ändert die Art; **Markierung entfernen** löscht sie.
4. **Nächsten Hinweis zeigen** öffnet den nächsten Hinweis. Seine Kosten werden von den Punkten abgezogen.
5. **Abgeben** übergibt Markierungen, Messungen und Hinweise. Sie können erneut abgeben.
6. **Abgeben** speichert die Datei auch; eine nie gespeicherte Fassung (die Beispielübung) fragt zuerst nach einem Dateinamen. Geben Sie die gespeicherte Datei der Lehrperson. Nach späteren Änderungen erneut speichern (++"Strg"+s++).

Im Übungsmodus führt **Abgeben** die Prüfungen sofort aus und zeigt *Punkte: x von y.*, auf Wunsch der Lehrperson auch die Musterlösung.

## Antworten bewerten

### In der App

Öffnen Sie die Masterdatei und klicken Sie auf **Abgaben bewerten...** (im Register **Übung**, im Bereich Übung oder unter **Extras → Übung**). Klicken Sie auf **Dateien...**, um die Fassungen der Lernenden zu wählen, oder auf **Ordner...**, um jede `.csim`-Datei eines Ordners zu bewerten. Die Bewertung läuft im Hintergrund; **Abbrechen** hält sie an. Die Tabelle hat eine Zeile pro Datei mit **Punkte**, **Max.**, **Ergebnis**, **Manipuliert** und einer **Bemerkung**; klappen Sie eine Zeile auf, um ihre Prüfungen zu sehen. **Exportieren...** schreibt den Bewertungsbericht als Excel-Arbeitsmappe oder CSV-Datei. Das Bewerten ändert nichts an der Masterdatei.

<figure markdown="span">
  ![Der Dialog Abgaben bewerten mit drei bewerteten Fassungen: Punkte, Max., Ergebnis und Manipuliert pro Datei und die Prüfungszeilen der aufgeklappten Fassungen](../assets/media/light/exercise-grading-dialog.png){ width="600" }
</figure>

### Auf der Kommandozeile

Legen Sie die gespeicherten Fassungen der Lernenden in einen Ordner und führen Sie aus:

```text
CircuitSimCli --grade <master.csim> --submissions <Ordner> --report <Datei.xlsx | Datei.csv>
```

Die Prüfungen der Masterdatei laufen auf jeder Fassung, mit deren Störungen. Die Punkte sind die Punkte der Prüfungen abzüglich der Kosten der benutzten Hinweise, mindestens 0.

<figure markdown="span">
  ![Das Blatt Summary eines Bewertungsberichts mit zwei Fassungen: Points, Score %, Status pass und fail und die Spalten Measurements, Hints und Time (s)](../assets/media/light/exercise-grading.png){ width="600" }
</figure>

| Status | Bedeutung |
|---|---|
| `pass` | Alle Prüfungen bestanden. |
| `fail` | Mindestens eine Prüfung nicht bestanden. |
| `tampered` | Störungen oder gesperrte Inhalte weichen von der Masterdatei ab. 0 Punkte. |
| `error` | Die Datei lässt sich nicht öffnen, gehört zu einer anderen Übung, oder das Skript ist fehlgeschlagen. 0 Punkte. |

Bei einer Übung hat die Zusammenfassung drei zusätzliche Spalten: **Measurements**, **Hints** und **Time (s)** (die Arbeitszeit). `CircuitSimCli --project <Fassung.csim> --test exercise` führt die Prüfungen einer Fassung im Übungsmodus gegen ihre eigene Antwort aus.

## Der KI-Assistent in Übungen

Die Lehrperson legt fest, was der Assistent in der Fassung für Lernende darf:

- **Aus:** Der Chat ist aus.
- **Tutor** (Standard): Er liest und erklärt, ändert aber nichts am Projekt, misst nicht und markiert nicht. Die Aufgabe löst er nicht.
- **Vollständig:** Er arbeitet wie in einem normalen Projekt, kann aber keine Störungen markieren, keine Hinweise öffnen und nicht abgeben.

Die verborgenen Störungen sieht der Assistent nie; seine eigene Simulation läuft ohne sie. In der Masterdatei hilft er der Lehrperson beim Hinzufügen von Störungen, Hinweisen und Prüfungen.

## Keine Prüfungssicherheit

!!! note "Verschleiert, nicht verschlüsselt"
    Die Fassung für Lernende verbirgt Störungen, Prüfungen und Lösung, indem sie sie in der Datei verwürfelt. Das hält Lernende ab, die die Datei in einem Texteditor öffnen, aber nicht jemanden, der sie gezielt entschlüsselt. Ein Passwort gibt es nicht. Bewertet wird nur gegen die Masterdatei. Setzen Sie Übungen im Unterricht und zum Üben ein, nicht für Prüfungen, bei denen Schummeln eine Rolle spielt.

## Beispiel: Finde die Störung: Selbsthaltung

**Datei** → **Beispiel öffnen** → **Übungen** → **Finde die Störung: Selbsthaltung** öffnet eine Fehlersuche im Übungsmodus; die Startseite listet sie ebenfalls unter **Übungen**. K1 soll nach dem Loslassen von S2 eingeschaltet bleiben, gehalten von seinem Kontakt K1 13-14. In dieser Fassung fällt K1 ab.

- Die Störung: `F1`, eine Leitungsunterbrechung auf der Selbsthalteleitung von S1 zu K1 13.
- Zwei Hinweise, sie kosten 0,5 und 1 Punkt.
- 4 Punkte: 3 für die als **Leitungsunterbrechung** markierte Leitung, 1 für eine Messung über die Selbsthaltung.

Starten Sie die Simulation, drücken Sie S2 und lassen Sie ihn los. Messen Sie entlang der Selbsthaltung, markieren Sie die unterbrochene Leitung und klicken Sie auf **Abgeben**.

## Wenn etwas nicht klappt

| Meldung oder Symptom | Bedeutung | Abhilfe |
|---|---|---|
| Die Schaltflächen im Tab **Übung** sind ausgegraut | Das Projekt ist noch keine Übung, die Datei ist eine Fassung für Lernende, oder die Lizenz enthält die Funktion Ausbildung nicht. | **Neue Übung** klicken, die Masterdatei öffnen oder die Lizenz prüfen. |
| Ein Blatt oder Element lässt sich nicht ändern | Es ist für Lernende gesperrt. | Nichts tun: Die Lehrperson hat es absichtlich gesperrt. |
| Ein Bauteil lässt sich nicht platzieren | Es fehlt in der Liste unter **Erlaubte Bauteile...**. | Ein erlaubtes Bauteil verwenden. |
| **Messen** zeigt nichts | Die Simulation läuft nicht, oder der Punkt ist nicht elektrisch. | Simulation starten; an elektrischen Anschlüssen und Leitungen messen. |
| Eine Fassung wird als `tampered` bewertet | Die Masterdatei wurde nach dem Export geändert. | Neu exportieren und die neue Fassung ausgeben. |

## Verwandte Seiten

- [Testskripte](test-scripts.md): wie die Prüfungen geschrieben werden.
- [Schülerlösungen bewerten](grading-student-solutions.md): das Bewerten auf der Kommandozeile allgemein.
- [Mit dem KI-Assistenten arbeiten](ai-assistant.md): Modi und Einstellungen des Assistenten.
- [Eine Bibliothek mit der Klasse teilen](library-sharing.md): Bauteile und Rahmen an Lernende ausgeben.
