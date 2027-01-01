---
title: "Eine Fußgängerampel in GRAFCET"
description: "Das Beispiel Fußgängerampel (GRAFCET): eine Ablaufkette mit Alternativverzweigung, parallelen Zweigen und Sprüngen lesen, die aktiven Schritte und ihre Zeiten beobachten, einen Schritt im Oszilloskop aufzeichnen, den Nachtbetrieb forcen und eine Schrittzeit ändern."
---

# Eine Fußgängerampel in GRAFCET

In diesem Tutorial steuert eine SPS die Ampel eines Fußgängerüberwegs mit einer GRAFCET-Ablaufkette. Sie lesen die Ablaufkette, drücken den Anforderungstaster und beobachten, wie die Schritte nacheinander aktiv werden. Danach zeichnen Sie einen Schritt im Oszilloskop auf, schalten den Nachtbetrieb durch Forcen eines Eingangs ein und ändern die Grünzeit der Fußgänger. Sie verwenden das mitgelieferte Beispiel **Fußgängerampel (GRAFCET)**. Es dauert etwa fünfzehn Minuten.

<figure markdown="span">
  ![Das Programmblatt PLC A1, während die Fußgänger Grün haben: die aktiven Schritte X2 und X4 haben eine Marke, die wartenden Transitionen sind gelb](../assets/media/light/grafcet-monitor.png){ width="800" }
</figure>

## Bevor Sie beginnen

- Circuit Simulator 0.19 oder neuer.
- Öffnen, Simulieren, Beobachten und Forcen sind frei. Zum Ändern der Ablaufkette (Schritt 9) brauchen Sie eine Lizenz mit der Funktion **SPS**. Sie kostet zurzeit nichts (Preis *Kostenlos*), braucht aber eine Lizenzdatei: **Hilfe › Lizenz...** in der App.
- Es hilft, die Grundlagen der SPS zu kennen: siehe das Tutorial [Stern-Dreieck mit SPS](star-delta-on-a-plc.md). Die Elemente einer Ablaufkette erklärt die Seite [GRAFCET](grafcet.md).

## 1. Das Beispiel öffnen

Wählen Sie **Datei › Beispiel öffnen › SPS › Fußgängerampel (GRAFCET)**. Das Projekt hat zwei Blätter:

- **Main**: die SPS `A1`, die Taster und die sechs Leuchten;
- **PLC A1**: das Programm der CPU `A1`, eine Ablaufkette.

## 2. Die Hardware ansehen

Auf dem Blatt **Main** hat die SPS `A1` eine **CPU**, eine **Eingabebaugruppe DI 8** und eine **Ausgabebaugruppe DQ 8**.

| Symbol | Adresse | Verdrahtet mit |
|---|---|---|
| `Request` | `%I0.0` | Anforderungstaster `S1` |
| `Night` | `%I0.1` | Schalter Nachtbetrieb `S2` |
| `CarRed` | `%Q0.0` | rote Autoampel `H1` |
| `CarAmber` | `%Q0.1` | gelbe Autoampel `H2` |
| `CarGreen` | `%Q0.2` | grüne Autoampel `H3` |
| `PedRed` | `%Q0.3` | rote Fußgängerampel `H4` |
| `PedGreen` | `%Q0.4` | grüne Fußgängerampel `H5` |
| `Waiting` | `%Q0.5` | weiße Anforderungsleuchte `H6` („bitte warten“) |

## 3. Die Ablaufkette lesen

Öffnen Sie das Blatt **PLC A1** im Panel **Seiten**; es öffnet sich in einem eigenen Tab. Die Ablaufkette hat 9 Schritte, 10 Transitionen und 14 Aktionen. Lesen Sie sie von oben:

1. **Schritt 0** ist der Anfangsschritt (das doppelte Quadrat): Autos Grün, Fußgänger Rot. Danach folgen zwei Transitionen nebeneinander: eine **Alternativverzweigung**.
2. `Request AND NOT Night` führt zu **Schritt 1**: Autos Gelb. Die Aktion **S Waiting** schaltet die Anforderungsleuchte ein und hält sie an.
3. Nach `3s/X1` (Schritt 1 ist seit 3 s aktiv) startet ein **Parallelbalken** zwei Zweige zugleich:
    - den Zweig der Autos, **Schritt 2**: Autos Rot;
    - den Zweig der Fußgänger: **Schritt 3** (noch Rot, 1 s Räumzeit), **Schritt 4** (Fußgänger 5 s Grün; **R Waiting** schaltet die Anforderungsleuchte aus) und **Schritt 5** (wieder Rot).
4. Ein zweiter Parallelbalken führt die beiden Zweige zusammen: Seine Transition wartet, bis die Schritte 2 und 5 beide aktiv sind. Nach `2s/X5` zeigt **Schritt 6** den Autos 1 s lang Rot und Gelb. Ein **Sprung** führt zurück zu Schritt 0.
5. `Night` führt von Schritt 0 in den Nachtbetrieb: **Schritt 7** (Gelb) und **Schritt 8** (dunkel) wechseln sich alle 0,5 s ab. Nach Schritt 8 entscheidet eine zweite Alternativverzweigung: `500ms/X8 AND Night` springt zurück zu Schritt 7, `NOT Night` springt zurück zu Schritt 0.

Im Nachtbetrieb sind die Fußgängerleuchten dunkel; die Autos sehen gelbes Blinklicht.

<figure markdown="span">
  ![Die Ablaufkette im Bearbeitungsmodus: die Alternativverzweigung nach Schritt 0, der Parallelbalken in den Zweig der Autos und den der Fußgänger, der Parallelbalken, der sie zusammenführt, und die Sprünge zurück zu Schritt 0](../assets/media/light/grafcet-chart.png){ width="800" }
</figure>

Die beiden Transitionen nach Schritt 0 schließen sich gegenseitig aus: `Request AND NOT Night` und `Night` sind nie zusammen wahr. In GRAFCET schalten alle Transitionen, die schalten können, gleichzeitig. Wären beide wahr, starteten beide Zweige.

## 4. Eine Anforderung stellen

1. Drücken Sie ++"Leertaste"++, um die Simulation zu starten. Schritt 0 ist aktiv: `H3` (Autos Grün) und `H4` (Fußgänger Rot) leuchten.
2. Drücken Sie `S1`. Die Anforderungsleuchte `H6` leuchtet, und die Autos bekommen Gelb.
3. Nach 3 s bekommen die Autos Rot. 1 s später bekommen die Fußgänger Grün, und `H6` erlischt.
4. Nach 5 s bekommen die Fußgänger Rot. 2 s später bekommen die Autos 1 s lang Rot und Gelb, dann wieder Grün.

Autos und Fußgänger haben nie zugleich Grün: Der Zweig der Fußgänger erreicht seinen Grünschritt erst, nachdem der Zweig der Autos auf Rot geschaltet hat.

## 5. Die Schritte beobachten

Sehen Sie sich während des Ablaufs das Blatt **PLC A1** an:

- Ein **aktiver Schritt** hat einen hellgrünen Hintergrund und einen Punkt (die **Marke**) unter seiner Nummer. Links zeigt eine Zeitanzeige, wie lange er schon aktiv ist, zum Beispiel `2.4 s`.
- Eine **Transition** ist gelb, solange sie freigegeben ist, also solange der Schritt über ihr aktiv ist und sie auf ihre Weiterschaltbedingung wartet.
- Eine **Aktion**, die gerade wirkt, hat einen hellgrünen Hintergrund.

Während der Grünzeit der Fußgänger sind zwei Schritte zugleich aktiv: Schritt 2 im Zweig der Autos und Schritt 4 im Zweig der Fußgänger. Schritt 2 wartet am Parallelbalken, bis auch Schritt 5 aktiv ist.

## 6. Einen Schritt im Oszilloskop aufzeichnen

1. Klicken Sie mit der rechten Maustaste auf Schritt 4 und wählen Sie **A1.X4 zum Oszilloskop hinzufügen**. Machen Sie dasselbe für Schritt 2 (**A1.X2 zum Oszilloskop hinzufügen**).
2. Drücken Sie wieder `S1`.

Das Oszilloskop zeigt `A1.X4` (die Grünzeit der Fußgänger, 5 s) innerhalb von `A1.X2` (Autos Rot). Die Spur eines Schritts zeigt den ganzen Lauf, auch die Zeit, bevor Sie sie hinzugefügt haben. **A1.X4.T zum Oszilloskop hinzufügen** zeichnet die Schrittzeit als Zahlenspur auf.

Speichern Sie das Projekt: Seit Version 0.19 werden SPS-Spuren, auch die der Schritte, mit ihm gespeichert.

<figure markdown="span">
  ![Das Kontextmenü von Schritt 4 während der Simulation, mit A1.X4 zum Oszilloskop hinzufügen und A1.X4.T zum Oszilloskop hinzufügen](../assets/media/light/grafcet-step-menu.png){ width="500" }
</figure>

<figure markdown="span">
  ![Das Oszilloskop mit den Spuren A1.X2 und A1.X4: die Grünzeit der Fußgänger liegt innerhalb der Rotphase der Autos](../assets/media/light/grafcet-scope.png){ width="800" }
</figure>

## 7. Den Nachtbetrieb einschalten

Schalten Sie `S2` ein. Ist die Ablaufkette in Schritt 0, geht sie zu Schritt 7, und das gelbe Licht der Autoampel blinkt. Eine Anforderung mit `S1` wird jetzt nicht beachtet, weil `Request AND NOT Night` falsch ist. Schalten Sie `S2` aus. Innerhalb von 0,5 s geht die Ablaufkette zurück zu Schritt 0, weil die Transition `NOT Night` nach Schritt 8 schaltet.

Statt des Schalters können Sie auch den Eingang forcen. Das Kontextmenü einer Transition bietet jeden Operanden ihrer Weiterschaltbedingung an.

1. Klicken Sie auf dem Blatt **PLC A1** mit der rechten Maustaste auf die Transition `Request AND NOT Night` nach Schritt 0.
2. Wählen Sie **Night (%I0.1) auf 1 forcen**. Die Statusleiste zeigt **Forcen aktiv**, und die Ablaufkette geht in den Nachtbetrieb, egal was `S2` sagt.
3. Klicken Sie wieder mit der rechten Maustaste auf die Transition und wählen Sie **Forcen von Night (%I0.1) aufheben**, um das Forcen zu beenden.

Das Forcen endet, wenn Sie die Simulation beenden.

<figure markdown="span">
  ![Das Kontextmenü der Transition Request AND NOT Night während der Simulation: auf 1 forcen, auf 0 forcen und zum Oszilloskop hinzufügen für A1.%I0.0 (Request) und für A1.%I0.1 (Night)](../assets/media/light/grafcet-transition-menu.png){ width="500" }
</figure>

Die Symboltabelle kann dasselbe: Klicken Sie auf dem Blatt **Main** mit der rechten Maustaste auf die CPU von `A1`, wählen Sie **Symboltabelle** und tippen Sie in der Zeile `Night` in der Spalte **Forcen** eine 1.

Schritte selbst können nicht geforct werden: Sie forcen die Eingänge, und die Ablaufkette folgt.

## 8. Auf STOP und zurück schalten

Klicken Sie auf dem Blatt **PLC A1** auf den Schalter **Simulation › SPS › SPS RUN/STOP**. Die CPU geht in STOP: Alle Ausgänge gehen auf 0, und alle Leuchten erlöschen. Klicken Sie erneut auf den Schalter. Die CPU macht einen **Kaltstart**, und nur der Anfangsschritt 0 ist aktiv.

## 9. Die Grünzeit ändern

Dieser Schritt braucht die Funktion **SPS**. Die Ablaufkette lässt sich nur ändern, solange die Simulation nicht läuft.

1. Beenden Sie die Simulation.
2. Wählen Sie auf dem Blatt **PLC A1** die Transition unter Schritt 4 aus (Weiterschaltbedingung `5s/X4`).
3. Setzen Sie im Panel **Eigenschaften** die **Weiterschaltbedingung** auf `8s/X4`. Wenn Sie das Feld verlassen, prüft es Ihren Text: Einen Text, den die CPU nicht lesen kann, markiert es rot und speichert ihn nicht. Sie können die Transition auch doppelklicken und die Weiterschaltbedingung direkt eintippen.
4. Starten Sie die Simulation und drücken Sie `S1`. Die Fußgänger haben jetzt 8 s Grün.

Drücken Sie ++"Strg"+z++, um die Änderung rückgängig zu machen.

Um am Ende der Ablaufkette einen Schritt anzufügen, wählen Sie einen Schritt aus und drücken ++n++ (**Schritt anhängen**). Circuit Simulator setzt darunter eine Transition und einen neuen Schritt, verbunden, mit der nächsten freien Schrittnummer.

## 10. Den Test ausführen

Auf der Kommandozeile prüfen die mitgelieferte Stimulus-Datei und der Test den ganzen Ablauf:

```
CircuitSimCli --project :/examples/plc-crossing.csim --stimuli :/examples/plc-crossing.stim.json
CircuitSimCli --project :/examples/plc-crossing.csim --test :/examples/plc-crossing.test.js
```

Der erste Aufruf prüft 46 Erwartungen, der zweite gibt 21 Punkte. In einem Test gibt `test.plcStep('A1', 4)` 1 zurück, solange Schritt 4 aktiv ist. Alle Schalter stehen unter [Kommandozeile](../reference/command-line.md).

## Wenn etwas nicht klappt

| Anzeichen | Bedeutung | Was Sie tun |
|---|---|---|
| Nichts geschieht, wenn Sie `S1` drücken | Der Nachtbetrieb ist an (`S2`, oder `Night` ist geforct), oder die Ablaufkette ist nicht in Schritt 0. | Schalten Sie `S2` aus; achten Sie auf **Forcen aktiv** in der Statusleiste und heben Sie das Forcen auf. |
| Alle Leuchten sind dunkel | Die CPU ist in STOP. | Schalten Sie sie mit **SPS RUN/STOP** auf RUN. |
| Die Simulation startet nicht; **Meldungen** nennt ein GRAFCET-Element | Eine Prüfung ist fehlgeschlagen, zum Beispiel ein Sprung zu einem Schritt, den es nicht gibt. | Korrigieren Sie das Element, das die Meldung nennt; siehe [GRAFCET](grafcet.md#prufungen). |
| Sie können eine Weiterschaltbedingung nicht ändern | Die Lizenz hat keine Funktion **SPS**, oder die Simulation läuft. | Beenden Sie die Simulation; siehe [Lizenz](../features/plc.md#lizenz). |
| Version 0.18 öffnet das Projekt nicht | Das Projekt ist im Dateiformat 8 gespeichert. | Verwenden Sie 0.19 oder neuer. |

## Verwandte Seiten

- [GRAFCET](grafcet.md): alle Elemente, Bestimmungszeichen und Regeln einer Ablaufkette.
- [Strukturierter Text](../app/structured-text.md): Programmtext in derselben CPU.
- [Stern-Dreieck mit SPS](star-delta-on-a-plc.md): das SPS-Tutorial mit KOP.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): Signale über die Zeit aufzeichnen.
