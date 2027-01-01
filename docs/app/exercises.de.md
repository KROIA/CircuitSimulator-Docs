---
title: "Übungen"
description: "Fehlersuchen und Aufbauübungen mit verborgenen Störungen erstellen, eine Fassung für Lernende ausgeben und die Antworten in der App oder auf der Kommandozeile bewerten."
---

# Übungen

Eine **Übung** ist ein Projekt, das eine Lehrperson für Lernende vorbereitet. Bei einer **Fehlersuche** ist die Schaltung vollständig, aber die Lehrperson hat eine oder mehrere **Störungen** darin versteckt. Die Lernenden messen, finden die Störungen und markieren sie. Bei einer **Aufbauübung** bauen die Lernenden die Schaltung selbst auf oder vervollständigen sie.

Die Lehrperson arbeitet in der **Masterdatei**. Sie enthält die Aufgabe, die Störungen, die Hinweise, die Prüfungen und die Musterlösung. Daraus exportiert die Lehrperson eine **Fassung für Lernende** und gibt sie aus. Die Lernenden lösen sie, speichern sie und geben sie zurück. Bewertet werden alle Fassungen auf einmal, gegen die Masterdatei.

Zum Erstellen und Ändern einer Übung braucht die Lizenz die Funktion **Ausbildung**. Die Funktion kostet zurzeit nichts (Preis *Kostenlos*), braucht aber eine Lizenzdatei: **Hilfe › Lizenz...** in der App. Übungen öffnen und lösen, messen, die Punkte im Übungsmodus und das Bewerten auf der Kommandozeile gehen ohne Lizenz. **Abgaben bewerten...** und **Prüfungen testen** gehören zur Masterdatei und brauchen ebenfalls die Funktion Ausbildung.

## Eine Übung erstellen

1. Öffnen oder zeichnen Sie die Schaltung, zum Beispiel eine Selbsthaltung.
2. Klicken Sie im Menüband-Tab **Übung** auf **Neue Übung**. Ein Klick erstellt eine Fehlersuche; der Pfeil der Schaltfläche bietet auch **Aufbauübung** an. Dieselben Einträge finden Sie unter **Extras › Übung**.
3. Rechts neben **Eigenschaften** öffnet sich das Panel **Übung**. Tragen Sie **Titel** und **Aufgabe** (Markdown) ein und wählen Sie die Einstellungen unter **Modus für Lernende**.
4. Fügen Sie Störungen, Hinweise, Prüfungen und die **Musterlösung** hinzu.
5. Sperren Sie, was die Lernenden nicht ändern dürfen, und legen Sie mit **Erlaubte Bauteile...** fest, was sie platzieren dürfen.
6. Probieren Sie die Übung mit **Mit Störungen simulieren** und **Als Lernende ansehen** aus.
7. Speichern Sie die Masterdatei und klicken Sie dann auf **Für Lernende exportieren...**.

<figure markdown="span">
  ![Die Masterdatei der Selbsthaltungsübung: der Tab Übung, die Störungsmarke F1 auf der Selbsthalteleitung und das Panel Übung mit Aufgabe, Einstellungen, Störungsliste und zwei Hinweisen](../assets/media/light/exercise-teacher.png){ width="600" }
</figure>

Eine neue Fehlersuche beginnt mit gesperrten Blättern und ohne platzierbare Bauteile. Bei einer neuen Aufbauübung ist nichts gesperrt, und alle Bauteile sind erlaubt. Die **Art:** im Panel Übung können Sie jederzeit umstellen. Passen die Sperren oder die erlaubten Bauteile nicht zur neuen Art, fragt die App nach: **Entsperren und alle Bauteile erlauben** für eine Aufbauübung, **Blätter sperren, keine Bauteile erlauben** für eine Fehlersuche, oder **Beibehalten**.

### Störungen

Klicken Sie mit der rechten Maustaste auf eine Leitung oder ein Bauteil und wählen Sie **Störung hinzufügen**. Das Untermenü zeigt nur die Arten, die zum Element passen:

| Eintrag | Wirkung in der Simulation |
|---|---|
| **Leitungsunterbrechung** | Die Leitung ist an dem Abschnitt unterbrochen, der dem Klick am nächsten liegt. |
| **Offener Anschluss** | Der Anschluss unter dem Mauszeiger ist nicht verbunden. |
| **Offenes Bauteil** | Das Bauteil tut nichts: Eine Spule zieht nicht an, eine Lampe bleibt dunkel. |
| **Offener Pol** | Ein Pol eines Kontakts, eines Schutzgeräts oder eines Wahlschalters schließt nie. |
| **Verschweißter Pol** | Ein Pol eines Kontakts, eines Schutzgeräts oder eines Wahlschalters ist immer geschlossen. |
| **Hängt auf 0** / **Hängt auf 1** | Ein Logikausgang bleibt auf 0 oder 1. |

Jede Störung erhält eine ID (`F1`, `F2`, ...) und erscheint in der Masterdatei als rotes Kreuz mit dieser ID. Diese Marken sieht nur die Lehrperson; sie werden nie gedruckt oder exportiert. Die Störungen wirken ab dem Start der Simulation. Zeichnung, Schaltungsprüfung und das Panel **Meldungen** zeigen immer die Schaltung ohne Störungen und verraten deshalb nichts.

Auf einem SPS-Programmblatt gibt es kein **Störung hinzufügen**: Das Programm läuft getrennt von der Verdrahtung, eine Störung dort würde also nichts bewirken. Setzen Sie die Störung stattdessen auf die Verdrahtung der I/O-Baugruppe, zum Beispiel eine Leitungsunterbrechung oder einen verschweißten Kontakt eines Sensors.

### Hinweise, Prüfungen und Lösung

- **Hinweise:** Text eingeben, Kosten in Punkten setzen und auf **Hinweis hinzufügen** klicken. Die Lernenden öffnen die Hinweise einzeln; jeder kostet seine Punkte.
- **Prüfungen:** ein Testskript, das die Antwort bewertet ([Testskripte](test-scripts.md) listet alle Prüfungen). `test.faultFound('F1', { points: 3 })` gibt Punkte, wenn die Störung `F1` markiert ist; die richtige Stelle mit der falschen Art ergibt die halben Punkte. `test.measured('K1.13', 'K1.14', { points: 1 })` gibt Punkte für eine Messung zwischen zwei Punkten. `test.measurements()` und `test.hintsUsed()` zählen die Messungen und die Hinweise. Bei einer Aufbauübung drücken Sie die Taster, warten und prüfen die Ausgänge: **Prüfung einfügen › Drücken, Warten, Erwarten** fügt solche Zeilen ein. Eine falsch geschriebene Prüfung wird mit einem Vorschlag gemeldet, zum Beispiel *test.signal ist keine Prüfung. Meinten Sie test.expect?*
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
- **Für Lernende exportieren...** schreibt die Fassung für Lernende, standardmäßig als `<master>-schueler.csim`. Prüfungen und Lösung bleiben in der Masterdatei, außer im Übungsmodus. Zuerst listet der Export auf, was nicht passen könnte, zum Beispiel eine leere Aufgabe, keine Prüfungen oder bei einer Aufbauübung lauter gesperrte Blätter, sodass die Lernenden nirgends aufbauen können (**Für Lernende sperren › Alles freigeben**) oder keine erlaubten Bauteile; klicken Sie auf **Trotzdem exportieren** oder **Abbrechen**.
- **Prüfungen testen** führt die Prüfungen zweimal aus, ohne die Übung zu ändern: mit der **Masterschaltung ohne Antwort** (eine Fehlersuche sollte hier wenige oder keine Punkte erhalten) und mit einer **Musterantwort**, die jede Störung markiert und jede Messung protokolliert, nach der die Prüfungen fragen (sie sollte alle Punkte erhalten). Das Panel zeigt eine Zeile pro Prüfung, als Satz zu lesen, zum Beispiel *Störung F1 gefunden*, *Gemessen zwischen S1:2 und S2:2* oder *K1.output ist true bei 0,20 s*, mit *bestanden* oder *NICHT BESTANDEN* und dem Grund.
- Bei einer **Aufbauübung** ist die Masterdatei der Start der Lernenden, nicht die Lösung. **Prüfungen testen** führt die Prüfungen darauf aus (*Start der Lernenden (dieser Master), ohne Antwort*: wenige Punkte) und auf Ihrer Lösung. Bauen Sie die Lösung in einer Kopie der Masterdatei auf, speichern Sie sie und wählen Sie sie mit **Mit Lösungsdatei testen...** (sie sollte alle Punkte erhalten).

<figure markdown="span">
  ![Prüfungen testen im Panel Übung der Selbsthaltungs-Masterdatei: die Masterschaltung ohne Antwort und die Musterantwort, mit einer Zeile pro Prüfung](../assets/media/light/exercise-test-checks.png){ width="600" }
</figure>

!!! warning "Die Masterdatei aufbewahren"
    Zum Bewerten braucht es die Masterdatei. Wenn Sie nach dem Ausgeben die Störungen oder die Sperren ändern, werden die früheren Fassungen als `tampered` bewertet. Exportieren Sie dann neu und geben Sie die neue Fassung aus.

## Eine Übung lösen

Öffnen Sie die Datei der Lehrperson mit **Datei › Öffnen...** oder auf der Startseite mit **Übung öffnen...**. Eine Fassung für Lernende öffnet sich im Modus für Lernende, auf ihrem ersten Blatt, das nicht gesperrt ist. Das Panel **Übung** zeigt die Aufgabe (falls es verborgen ist: **Ansicht › Übung**). Im Menüband-Tab **Simulation** steht **Messen** (Taste ++p++) in der Gruppe **Messen**, **Störung markieren**, **Hinweis** und **Abgeben** in der Gruppe **Übung**. Eine Aufbauübung hat keine Störungen zu finden: Ihr Panel zeigt **Werkzeuge** mit nur **Messen** und den Hinweis *Bauen Sie die Schaltung auf, die die Aufgabe verlangt, testen Sie sie mit Ausführen und geben Sie sie dann ab.*

<figure markdown="span">
  ![Die Fassung für Lernende der Selbsthaltungsübung während der Simulation: ein Messwert an der schwarzen Messspitze, eine orange Markierung auf einer Leitung und das Panel Übung mit Aufgabe, Markierungen, einem angezeigten Hinweis und der Messliste](../assets/media/light/exercise-student.png){ width="600" }
</figure>

Die Fassung für Lernende verbirgt die Störungen und, außer im Übungsmodus, die Prüfungen und die Lösung. Bei einer Fehlersuche sind die Messspitze beim Überfahren und die Netzfarben meist aus, das **Oszilloskop** nimmt keine Potenziale oder Ströme auf, und **Eigenschaften** zeigt keine Spannungen oder Ströme. Den eigenen Zustand zeigen die Bauteile weiterhin: Eine Lampe leuchtet, eine Spule zieht an.

1. Starten Sie die Simulation.
2. **Messen:** Setzen Sie zuerst die rote, dann die schwarze Messspitze (auf einen Anschluss oder eine Leitung). Der Messwert in V DC und V AC erscheint an der schwarzen Messspitze und in der Liste **Messungen**. Mit ++"Esc"++ verwerfen Sie die rote Messspitze.
3. **Störung markieren:** Klicken Sie das Bauteil, die Leitung oder den Anschluss an, das bzw. die vermutlich gestört ist, und wählen Sie die Art. Die Markierung erscheint als orange Fahne. Ein erneutes Markieren ändert die Art; **Markierung entfernen** löscht sie.
4. **Nächsten Hinweis zeigen** öffnet den nächsten Hinweis. Seine Kosten werden von den Punkten abgezogen.
5. **Abgeben** übergibt Markierungen, Messungen und Hinweise. Sie können erneut abgeben.
6. **Abgeben** speichert die Datei auch; eine nie gespeicherte Fassung (die Beispielübung) fragt zuerst nach einem Dateinamen. Geben Sie die gespeicherte Datei der Lehrperson. Speichern Sie nach späteren Änderungen erneut (++"Strg"+s++).

Im Übungsmodus führt **Abgeben** die Prüfungen sofort aus und zeigt *Punkte: x von y.*, auf Wunsch der Lehrperson auch die Musterlösung.

## Antworten bewerten

### In der App

Öffnen Sie die Masterdatei und klicken Sie auf **Abgaben bewerten...** (im Tab **Übung**, im Panel Übung oder unter **Extras › Übung**). Klicken Sie auf **Dateien...**, um die Fassungen der Lernenden zu wählen, oder auf **Ordner...**, um jede `.csim`-Datei eines Ordners zu bewerten. Die Bewertung läuft im Hintergrund; **Abbrechen** hält sie an. Die Tabelle hat eine Zeile pro Datei mit **Punkte**, **Max.**, **Ergebnis**, **Manipuliert** und einer **Bemerkung**; klappen Sie eine Zeile auf, um ihre Prüfungen zu sehen. **Exportieren...** schreibt den Bewertungsbericht als Excel-Arbeitsmappe oder CSV-Datei. Das Bewerten ändert nichts an der Masterdatei.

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

Bei einer Übung hat die Zusammenfassung drei zusätzliche Spalten: **Measurements**, **Hints** und **Time (s)** (die Arbeitszeit). `CircuitSimCli --project <Fassung.csim> --test exercise` führt die Prüfungen einer Fassung im Übungsmodus gegen ihre eigene Antwort aus. Alle Optionen von `--grade` beschreibt [Lösungen der Lernenden bewerten](grading-student-solutions.md).

## Der KI-Assistent in Übungen

Die Lehrperson legt fest, was der Assistent in der Fassung für Lernende darf:

- **Aus:** Der Chat ist aus.
- **Tutor** (Standard): Er liest und erklärt, ändert aber nichts am Projekt, misst nicht und markiert nicht. Die Aufgabe löst er nicht.
- **Vollständig:** Er arbeitet wie in einem normalen Projekt, kann aber keine Störungen markieren, keine Hinweise öffnen und nicht abgeben.

Die verborgenen Störungen sieht der Assistent nie; seine eigene Simulation läuft ohne sie. In der Masterdatei hilft er der Lehrperson beim Hinzufügen von Störungen, Hinweisen und Prüfungen.

## Keine Prüfungssicherheit

!!! note "Verschleiert, nicht verschlüsselt"
    Die Fassung für Lernende verbirgt Störungen, Prüfungen und Lösung, indem sie sie in der Datei verwürfelt. Das hält Lernende ab, die die Datei in einem Texteditor öffnen, aber nicht jemanden, der sie gezielt entschlüsselt. Ein Passwort gibt es nicht. Bewertet wird nur gegen die Masterdatei. Setzen Sie Übungen im Unterricht und zum Üben ein, nicht für Prüfungen, bei denen Schummeln eine Rolle spielt.

## Beispiel: Störung finden: Selbsthaltung

**Datei › Beispiel öffnen › Übungen › Störung finden: Selbsthaltung** öffnet eine Fehlersuche im Übungsmodus; die Startseite listet sie ebenfalls unter **Übungen**. K1 soll nach dem Loslassen von S2 eingeschaltet bleiben, gehalten von seinem Kontakt K1 13-14. In dieser Fassung fällt K1 ab.

- Die Störung: `F1`, eine Leitungsunterbrechung auf der Selbsthalteleitung von S1 zu K1 13.
- Zwei Hinweise, sie kosten 0,5 und 1 Punkt.
- 4 Punkte: 3 für die als **Leitungsunterbrechung** markierte Leitung, 1 für eine Messung über die Selbsthaltung.

Starten Sie die Simulation, drücken Sie S2 und lassen Sie ihn los. Messen Sie entlang der Selbsthaltung, markieren Sie die unterbrochene Leitung und klicken Sie auf **Abgeben**.

## Übungen zu einem SPS-Programm

Eine Aufbauübung kann nach einem SPS-Programm fragen. Sperren Sie die Verdrahtungsblätter und lassen Sie das SPS-Programmblatt frei. Die Lernenden öffnen ihre Fassung auf diesem Blatt und schreiben das Programm **ohne SPS-Lizenz**: In einer Fassung für Lernende lassen sich die nicht gesperrten Programmblätter und die Symboltabelle bearbeiten. Die Verdrahtung bleibt gesperrt. Die Masterdatei der Lehrperson und jedes Projekt, das keine Fassung für Lernende ist, brauchen weiterhin die Funktion **SPS**, um ein Programm zu ändern. **Für Lernende exportieren...** weist vor dem Schreiben darauf hin.

Schreiben Sie die Prüfungen auf die Operanden der SPS oder die Signale der Anlage, zum Beispiel `test.expect('A1.%Q0.0', true, { points: 1 })`, und probieren Sie sie mit **Mit Lösungsdatei testen...** an einer Kopie mit Ihrem Programm aus.

## Wenn etwas nicht klappt

| Meldung oder Symptom | Bedeutung | Abhilfe |
|---|---|---|
| Die Schaltflächen im Tab **Übung** sind ausgegraut | Das Projekt ist noch keine Übung, die Datei ist eine Fassung für Lernende, oder die Lizenz enthält die Funktion Ausbildung nicht. | **Neue Übung** klicken, die Masterdatei öffnen oder die Lizenz prüfen. |
| Ein Blatt oder Element lässt sich nicht ändern | Es ist für Lernende gesperrt. | Nichts tun: Die Lehrperson hat es absichtlich gesperrt. |
| Ein Bauteil lässt sich nicht platzieren | Es fehlt in der Liste unter **Erlaubte Bauteile...**. | Ein erlaubtes Bauteil verwenden. |
| *Eine Störung der Art ... lässt sich nicht auf ... setzen* | Die Störung passt nicht zum Element, oder das Element liegt auf einem SPS-Programmblatt. | Ein anderes Bauteil oder eine andere Art wählen; SPS-Störungen auf die Verdrahtung der I/O-Baugruppe setzen. |
| **Prüfungen testen** gibt einer Aufbauübung keine Punkte | Die Masterdatei ist der Start der Lernenden, nicht die Lösung. | **Mit Lösungsdatei testen...** mit einer Kopie wählen, die Ihre Lösung enthält. |
| **Messen** zeigt nichts | Die Simulation läuft nicht, oder der Punkt ist nicht elektrisch. | Simulation starten; an elektrischen Anschlüssen und Leitungen messen. |
| Eine Fassung wird als `tampered` bewertet | Die Masterdatei wurde nach dem Export geändert. | Neu exportieren und die neue Fassung ausgeben. |

## Verwandte Seiten

- [Testskripte](test-scripts.md): wie die Prüfungen geschrieben werden.
- [Lösungen der Lernenden bewerten](grading-student-solutions.md): das Bewerten in der App und auf der Kommandozeile, Schritt für Schritt.
- [Mit dem KI-Assistenten arbeiten](ai-assistant.md): Modi und Einstellungen des Assistenten.
- [Eine Bibliothek mit der Klasse teilen](library-sharing.md): Bauteile und Rahmen an Lernende ausgeben.
