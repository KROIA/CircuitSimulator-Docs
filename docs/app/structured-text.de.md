---
title: "Strukturierter Text"
description: "SPS-Code in Strukturiertem Text (IEC 61131-3) schreiben: der ST-Baustein, der ST-Editor mit Vervollständigung, Prüfungen und Live-Werten, die ST-Sprache dieser Version, das Zyklusbudget und das Beispiel Füllstand eines Behälters (ST)."
---

# Strukturierter Text

**Strukturierter Text** (ST, IEC 61131-3) ist die Textsprache einer SPS. In Circuit Simulator schreiben Sie ihn in einen **ST-Baustein** auf einem Programmblatt einer CPU. Die CPU führt den Baustein in ihrem Zyklus aus, zusammen mit ihren Netzwerken in KOP, FUP und GRAFCET. Ein Projekt gibt deshalb immer dasselbe Ergebnis.

<figure markdown="span">
  ![Der ST-Editor mit dem Code des Beispiels Füllstand eines Behälters (ST): Zeilennummern, Farben für Schlüsselwörter, Operanden und Kommentare und eine rote Marke an einer Zeile mit einem Fehler](../assets/media/light/st-editor.png){ width="800" }
</figure>

## Bevor Sie beginnen

- Circuit Simulator 0.19 oder neuer.
- Eine CPU mit einem Programmblatt (siehe [SPS](../features/plc.md#programmblatter-und-netzwerke)).
- Öffnen, Simulieren und Prüfen von ST-Code sind frei. Zum Schreiben oder Ändern von ST-Code brauchen Sie eine Lizenz mit der Funktion **SPS**. Sie kostet zurzeit nichts (Preis *Kostenlos*), braucht aber eine Lizenzdatei: **Hilfe › Lizenz...** in der App.

## Der ST-Baustein

Wählen Sie auf einem Programmblatt **GRAFCET / ST → Neuer ST-Baustein**: Der neue Baustein kommt unter das unterste Element des Blatts und ist ausgewählt, der ST-Editor zeigt ihn also. Oder wählen Sie den ST-Baustein in der Bibliothek **SPS-Grundlagen** im **Bauteilbrowser** und klicken Sie auf das Blatt. Der Baustein hat keine Anschlüsse: Sein Code liest und schreibt die Operanden der CPU direkt. Auf dem Blatt zeigt er **ST**, seinen Namen und die ersten Zeilen seines Codes. Ein neuer Baustein heißt `ST1`, `ST2` und so weiter; den Namen ändern Sie unter **Eigenschaften**.

Jeder ST-Baustein ist ein eigenes Netzwerk. Die CPU führt ihn an seiner Stelle in der Reihenfolge der Netzwerke aus (Seitenreihenfolge, von oben nach unten, von links nach rechts). Ein ST-Baustein darf keine anderen Elemente berühren: Liegt er im selben Netzwerk wie Elemente in KOP, FUP oder GRAFCET, startet die Simulation nicht.

<figure markdown="span">
  ![Der ST-Baustein Tank auf dem Programmblatt PLC A1 während der Simulation: der Kopf mit ST, dem Namen und der Anzeige RUN, darunter die ersten Zeilen des Codes](../assets/media/light/st-block.png){ width="500" }
</figure>

## Der ST-Editor

Der **ST-Editor** ist ein Panel unten, neben **Meldungen**. Sie öffnen ihn:

- mit einem Doppelklick auf einen ST-Baustein;
- mit **Im ST-Editor bearbeiten** unter **Eigenschaften**, wenn ein ST-Baustein ausgewählt ist;
- mit **Ansicht → ST-Editor**.

Der Editor zeigt den ausgewählten ST-Baustein. Oben stehen sein Name und seine CPU, zum Beispiel *Tank (A1)*.

### Code schreiben

- **Farben** kennzeichnen Schlüsselwörter, Typen, Funktionen, Zahlen und Zeiten, Kommentare, Operanden der CPU und Schritte.
- **Vervollständigung:** Tippen Sie zwei Buchstaben oder einen `.`, oder drücken Sie ++ctrl+space++. Die Liste enthält die Schlüsselwörter, die Symbole der CPU, ihre freien Kanaladressen, ihre Schritte sowie die lokalen Variablen und Funktionsbausteine des Bausteins mit ihren Ausgängen (`DryRun`, `DryRun.Q`, `DryRun.ET`). ++enter++ oder ++tab++ übernimmt den Eintrag.
- **Prüfungen:** 0,3 s, nachdem Sie aufgehört haben zu tippen, prüft der Editor den Code. Eine Wellenlinie markiert die Stelle, rot für einen Fehler und gelb für eine Warnung, und die Zeilennummer bekommt einen Punkt. Zeigen Sie mit der Maus darauf, um die Meldung zu lesen. Nur der erste Syntaxfehler wird angezeigt. Der erste Befund steht auch unter dem Code (*Zeile 3: ...*, Fehler zuerst); ein Klick darauf setzt den Cursor dorthin. **GRAFCET / ST → ST prüfen** führt dieselbe Prüfung sofort aus.
- **Adressen ohne `%`:** Eine als `E0.1` (oder `I0.1`) getippte Adresse wird beim Übernehmen als `%I0.1` gespeichert; die Statusleiste nennt, was geändert wurde.
- **Ein leerer Editor** sagt, wie Sie beginnen: einen ST-Baustein auswählen oder doppelklicken, oder einen mit **GRAFCET / ST → Neuer ST-Baustein** anlegen.

### Code übernehmen

Der Code geht in den Baustein, wenn Sie:

- ++ctrl+enter++ drücken oder auf **Anwenden** klicken;
- den Editor verlassen;
- einen anderen ST-Baustein anzeigen;
- die Simulation starten.

Jedes Übernehmen ist ein Rückgängig-Schritt; ++"Strg"+z++ nimmt es zurück.

Der Editor ist schreibgeschützt, mit einem Hinweis oben, solange die Simulation läuft, ohne die Funktion **SPS** (eine Fassung für Lernende einer Übung braucht sie nicht), solange das Projekt nur zur Ansicht ist, und für Lernende, wenn der Baustein oder sein Blatt in der Übung gesperrt ist. Auf einem Blatt ohne CPU können Sie tippen, aber der Code wird nicht geprüft.

++f1++ im ST-Editor, oder wenn ein ST-Baustein auf dem Blatt ausgewählt ist, öffnet diese Seite.

## Die Sprache

### Deklarationen

Ein Baustein kann mit einem Deklarationsteil beginnen:

```
VAR
    State : INT := 0;       (* 0 Ruhe, 1 Füllen, 2 Alarm *)
    Level : REAL := 0.0;
    Started : BOOL := FALSE;
    DryRun : TON;
END_VAR
```

- **Lokale Variablen** der Typen `BOOL`, `INT` und `REAL`, jede mit einem Startwert. Ein Kaltstart (STOP nach RUN) setzt sie darauf zurück.
- **Funktionsbausteine** `TON`, `TOF`, `TP`, `CTU`, `CTD`, `CTUD`, `R_TRIG`, `F_TRIG`, `SR` und `RS`. Rufen Sie eine Instanz mit ihren Eingängen auf, `DryRun(IN := State = 1, PT := T#10s);`, und lesen Sie ihre Ausgänge, `DryRun.Q` und `DryRun.ET`. Ein Eingang, den Sie weglassen, behält seinen letzten Wert.

### Anweisungen

| Anweisung | Beispiel |
|---|---|
| Zuweisung | `Pump := State = 1;` |
| IF | `IF Level < 20.0 THEN State := 1; ELSIF Ack THEN State := 0; ELSE ... END_IF;` |
| CASE | `CASE State OF 0: ...; 1, 2: ...; 3..5: ...; ELSE ... END_CASE;` |
| FOR | `FOR i := 1 TO 4 BY 1 DO ... END_FOR;` |
| WHILE | `WHILE i < 10 DO ... END_WHILE;` |
| REPEAT | `REPEAT ... UNTIL i >= 10 END_REPEAT;` |
| EXIT | verlässt die innerste Schleife |
| RETURN | beendet den Baustein für diesen Zyklus |
| Kommentar | `// bis zum Zeilenende`, `(* ... *)` über mehrere Zeilen |

Ein CASE prüft seine Marken der Reihe nach. Ist eine Marke durch eine frühere abgedeckt, gilt die frühere, und der Editor warnt.

### Ausdrücke

- **Operatoren**, vom schwächsten zum stärksten: `OR`, `XOR`, `AND` (oder `&`), die Vergleiche `=`, `<>`, `<`, `<=`, `>`, `>=`, dann `+` und `-`, dann `*`, `/` und `MOD`, dann `NOT` und das Minuszeichen. Setzen Sie Klammern, wenn Sie nicht sicher sind.
- **Funktionen:** `LIMIT(mn, in, mx)`, `NORM_X(min, value, max)`, `SCALE_X(min, value, max)`, `MIN`, `MAX`, `ABS`, `BOOL_TO_INT`, `INT_TO_REAL`, `REAL_TO_INT`. Die Argumente stehen in ihrer Reihenfolge, ohne Namen.
- **Operanden:** Symbole (`Pump`, oder `"Pump"` in Anführungszeichen), Adressen (`%IW64`, `%Q0.0`, `%M0.0`), GRAFCET-Schritte (`X3` ist 1, solange Schritt 3 aktiv ist, `X3.T` ist seine Zeit in Sekunden), lokale Variablen und Ausgänge von Funktionsbausteinen.
- **Werte:** `TRUE`, `FALSE`, ganze Zahlen, Dezimalzahlen und Zeiten (`T#5s`, `T#500ms`). Eine Zeit ist eine REAL-Zahl in Sekunden.

### Typen

- `INT` hat 16 Bit. Ein zu großer Wert läuft beim Zuweisen über, wie bei einer echten SPS.
- Ein `INT` darf stehen, wo ein `REAL` gebraucht wird. Ein `REAL` in ein `INT` braucht `REAL_TO_INT`; es rundet halbe Werte von null weg.
- Mit einem `BOOL` können Sie nicht rechnen; schreiben Sie `BOOL_TO_INT(x)`.
- Eingänge (`%I`) können nicht geschrieben werden.
- Eine lokale Variable darf nicht den Namen eines Symbols, eines Schritts, einer Funktion oder eines Funktionsbaustein-Typs haben.
- Die ST-Schlüsselwörter (`IF`, `CASE`, `VAR` ...) sind nur in ST reserviert; Ihre Symboltabelle bleibt, wie sie ist.

### Nicht in dieser Version

Felder, Strukturen, Zeichenketten, die Typen TIME und DATE, Zeiger, eigene Funktionen und Funktionsbausteine, ST-Boxen mit Anschlüssen im FUP, remanente Daten, Änderungen bei laufender CPU, Haltepunkte und Einzelschritte. Eingänge von Funktionsbausteinen (`DryRun.IN`) können nicht gelesen werden, nur Ausgänge.

## Schleifen und das Zyklusbudget

Ein SPS-Zyklus führt höchstens **100 000** ST-Anweisungen aus. Eine Schleife, die nicht endet, zum Beispiel `WHILE TRUE DO END_WHILE;` oder eine FOR-Schleife mit `BY 0`, würde den Zyklus für immer anhalten. Deshalb geht die CPU in **STOP**: Alle Ausgänge gehen auf 0, der ST-Baustein zeigt **STOP** in der Warnfarbe, und **Meldungen** sagt:

*SPS A1 in STOP: ein SPS-Zyklus hat mehr als 100000 Anweisungen ausgeführt (eine Schleife, die nicht endet?), in Tank in Zeile 12. Schalten Sie die CPU auf STOP und wieder auf RUN, um sie neu zu starten.*

Die Meldung nennt die CPU, den ST-Baustein und die Zeile.

Korrigieren Sie den Code, schalten Sie dann die CPU auf STOP und wieder auf RUN, oder starten Sie die Simulation neu.

## Während die Simulation läuft

- Jede Zeile des ST-Editors zeigt ihren Wert nach dem letzten Zyklus, zum Beispiel `= 42,5`. Ein BOOL erscheint als `TRUE` oder `FALSE`. Eine Zuweisung zeigt den geschriebenen Wert; eine Zeile, die eine Funktionsbaustein-Instanz aufruft, etwa `DryRun(IN := ..., PT := T#10s);`, zeigt den Hauptausgang der Instanz (`Q`; `QU` bei CTUD, `Q1` bei SR und RS), nicht den zuletzt gesetzten Eingang. Wurde die Zeile im letzten Zyklus nicht ausgeführt, zum Beispiel im anderen Zweig eines IF, behält sie grau den Wert des Zyklus, in dem sie zuletzt lief; eine Zeile, die seit dem Start noch nicht lief, zeigt keinen Wert.
- Der ST-Baustein auf dem Blatt zeigt oben rechts **RUN** oder **STOP**.
- Klicken Sie mit der rechten Maustaste auf einen Operanden im Editor. Das Menü nennt den Operanden in der Schreibweise der CPU, zum Beispiel für `Ack`: **Ack (%I0.0) forcen** (ein Bit auf das Gegenteil seines Werts, ein Wort auf seinen Wert), **Forcen von Ack (%I0.0) aufheben** und **A1.%I0.0 zum Oszilloskop hinzufügen**. Nur Eingänge und Ausgänge können geforct werden. **... zum Oszilloskop hinzufügen** steht auch bei gestoppter Simulation im Menü; die Spur füllt sich ab dem nächsten Start. Lokale Variablen können weder geforct werden noch ins Oszilloskop; ihre Werte stehen nur im Editor.

<figure markdown="span">
  ![Der ST-Editor während der Simulation: jede Zeile zeigt ihren Wert; die Zeilen des Zweigs, der nicht lief, sind grau](../assets/media/light/st-editor-monitor.png){ width="800" }
</figure>

## Prüfungen

Beim Start der Simulation prüft die CPU jeden ST-Baustein. Jede Meldung nennt Zeile und Spalte. Diese Fehler verhindern den Start:

| Meldung (kurz) | Bedeutung |
|---|---|
| *... erwartet, gefunden ...* | ein Syntaxfehler, zum Beispiel ein fehlendes `;` oder `END_IF` |
| *... ist ein Eingang (%I) und kann nicht geschrieben werden* | der Code weist einem Eingang etwas zu |
| *... ist doppelt deklariert oder der Name eines Symbols, Schritts, einer Funktion oder eines FB-Typs* | eine lokale Variable mit einem vergebenen Namen |
| *... ist kein Datentyp und kein Funktionsbaustein von ST* | ein unbekannter Typ in `VAR` |
| *... ist ..., hier wird aber ... erwartet* | die Typen passen nicht, zum Beispiel ein REAL in ein INT |
| *... ist weder ein Symbol ihrer Symboltabelle noch eine Adresse oder ein hier verwendbarer Wert* | ein unbekannter Name |
| *GRAFCET-Elemente oder ein ST-Baustein teilen sich ein Netzwerk mit anderen Elementen* | der Baustein berührt andere Elemente |

Eine CASE-Marke, die eine frühere Marke abdeckt, ist eine Warnung. Der Skriptbefehl `plc.checkSt {cpu: 'A1', code: '...'}` führt dieselbe Prüfung aus, ohne etwas zu ändern; er ist frei.

## Das Beispiel Füllstand eines Behälters (ST)

Wählen Sie **Datei → Beispiel öffnen → SPS → Füllstand eines Behälters (ST)**. Das Schütz `K1` schaltet den Pumpenmotor `M1`. Die SPS `A1` hat eine Eingabebaugruppe DI 8, eine Analog-Eingabebaugruppe AI 2 und eine Relais-Ausgabebaugruppe DQ 4:

| Symbol | Adresse | Verdrahtet mit |
|---|---|---|
| `LevelSensor` | `%IW64` | Schleifer des Potentiometers `R1`, 0 bis 10 V = 0 bis 100 % |
| `Ack` | `%I0.0` | Quittiertaster `S1` |
| `Pump` | `%Q0.0` | Spule des Pumpenschützes `K1` |
| `Alarm` | `%Q0.1` | rote Alarmleuchte `H1` |

Das Programmblatt **PLC A1** hat einen ST-Baustein, `Tank`. Er:

1. rechnet den Sensor in Prozent um: `Raw := SCALE_X(0.0, NORM_X(0, LevelSensor, 27648), 100.0);`
2. mittelt die letzten 4 Werte in einer FOR-Schleife (es gibt keine Felder, deshalb sind die Werte die lokalen Variablen `Sample1` bis `Sample4`);
3. führt eine CASE-Zustandsmaschine aus: **0** Ruhe (die Pumpe ist aus, bis der Füllstand unter 20 % fällt), **1** Füllen (bis der Füllstand über 80 % liegt), **2** Alarm (bis `S1` quittiert);
4. überwacht das Füllen mit dem TON `DryRun`: Steigt der Füllstand in 10 s nicht um 2 %, geht der Zustand auf Alarm;
5. schreibt `Pump := State = 1;` und `Alarm := State = 2;`.

Starten Sie die Simulation und doppelklicken Sie auf den Baustein. Drehen Sie `R1` mit dem Mausrad: Unter 20 % läuft die Pumpe an, über 80 % hält sie an, dazwischen behält sie ihren Zustand. Starten Sie die Pumpe und lassen Sie `R1` stehen: Nach 10 s leuchtet `H1`, und die Pumpe hält an. Drücken Sie `S1`, um zu quittieren.

Auf der Kommandozeile führt `CircuitSimCli --project :/examples/plc-tank.csim --test :/examples/plc-tank.test.js` den mitgelieferten Test aus (30 Punkte).

## Wenn etwas nicht klappt

| Anzeichen | Bedeutung | Was Sie tun |
|---|---|---|
| Der Editor zeigt *Kein ST-Baustein* | Kein ST-Baustein ist ausgewählt. | Doppelklicken Sie auf einen ST-Baustein auf einem Programmblatt. |
| Sie können im Editor nicht tippen | Die Simulation läuft, die Lizenz hat keine Funktion **SPS**, das Projekt ist nur zur Ansicht, oder der Baustein ist in einer Übung gesperrt. | Lesen Sie den Hinweis oben im Editor. |
| Der Code hat keine Markierungen, obwohl er falsch ist | Das Blatt gehört zu keiner CPU, also wird der Code nicht geprüft. | Legen Sie das Programmblatt mit **Neues SPS-Programmblatt** im Kontextmenü der CPU an. |
| Die CPU geht in STOP, und der Baustein zeigt STOP in der Warnfarbe | Eine Schleife endete nicht (Zyklusbudget). | Korrigieren Sie die Schleife in der Zeile aus **Meldungen**; schalten Sie die CPU auf STOP und wieder auf RUN. |
| Die Simulation startet nicht; **Meldungen** nennt den Baustein | Eine Prüfung ist fehlgeschlagen. | Korrigieren Sie die Zeile und Spalte, die die Meldung nennt. |

## Verwandte Seiten

- [GRAFCET](../plc/grafcet.md): Abläufe als GRAFCET, in derselben CPU.
- [SPS](../features/plc.md): Hardware, Symboltabelle, KOP, FUP, Forcen und die I/O-Liste.
- [Testskripte](test-scripts.md): ein Programm mit einem Skript prüfen.
