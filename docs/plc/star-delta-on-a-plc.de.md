---
title: "Stern-Dreieck mit SPS"
description: "Das Beispiel Stern-Dreieck mit SPS: die SPS A1 mit DI 8 und DQ 4 Relais, ihre Symboltabelle und fünf KOP-Netzwerke; Beobachten, Forcen, RUN/STOP und die I/O-Liste."
---

# Stern-Dreieck mit SPS

In diesem Tutorial steuert eine SPS einen Stern-Dreieck-Anlauf. Sie sehen sich die Hardware und die Symboltabelle an, lesen die fünf KOP-Netzwerke und beobachten das Programm, während der Motor anläuft. Danach forcen Sie einen Eingang, schalten die CPU in STOP und ändern die Sternzeit. Sie verwenden das mitgelieferte Beispiel **Stern-Dreieck mit SPS**. Es dauert etwa fünfzehn Minuten.

<figure markdown="span">
  ![Das Programmblatt PLC A1, während der Motor im Stern läuft: Netzwerk 1 und 3 leiten, der TON zeigt seine abgelaufene Zeit](../assets/media/light/plc-monitor.png){ width="800" }
</figure>

## Bevor Sie beginnen

- Circuit Simulator 0.18 oder neuer.
- Öffnen, Simulieren, Beobachten und Forcen sind frei. Zum Ändern des Programms (Schritt 9) brauchen Sie eine Lizenz mit der Funktion **SPS**. Sie kostet zurzeit nichts (Preis *Kostenlos*), braucht aber eine Lizenzdatei: **Hilfe › Lizenz...** in der App.
- Es hilft, den Stern-Dreieck-Anlauf zu kennen: siehe [Stern-Dreieck-Anlauf](../electrical/star-delta.md).

## 1. Das Beispiel öffnen

Wählen Sie **Datei › Beispiel öffnen › SPS › Stern-Dreieck mit SPS**. Das Projekt hat zwei Blätter:

- **Main**: der Hauptstromkreis mit dem Motorschutzschalter `Q0`, den Schützen `K1` (Netz), `K2` (Stern) und `K3` (Dreieck), dem Motor `M1` und der SPS `A1`;
- **PLC A1**: das Programm der CPU `A1`.

## 2. Die Hardware ansehen

Auf dem Blatt **Main** besteht die SPS `A1` aus drei Teilen: der **CPU**, einer **Eingabebaugruppe DI 8** und einer **Relais-Ausgabebaugruppe DQ 4**. Sie sind ein Betriebsmittel mit dem BMK `A1`.

| Kanal | Adresse | Verdrahtet mit |
|---|---|---|
| DI 0 | `%I0.0` | Aus-Taster `S0` (Öffner) |
| DI 1 | `%I0.1` | Ein-Taster `S1` |
| DI 2 | `%I0.2` | Hilfskontakt 13-14 von `Q0` |
| DQ 0 | `%Q0.0` | Spule von `K1` |
| DQ 1 | `%Q0.1` | Spule von `K2` |
| DQ 2 | `%Q0.2` | Spule von `K3` |
| DQ 3 | `%Q0.3` | Störungsleuchte `H1` |

Jeder Kanal zeigt auf dem Blatt seine Adresse und sein Symbol, zum Beispiel `%I0.0 Stop`.

<figure markdown="span">
  ![Das Blatt Main: die SPS A1 mit CPU, DI 8 und DQ 4 Relais; die I/O-Beschriftungen an den Kanälen](../assets/media/light/plc-hardware.png){ width="800" }
</figure>

`S0` ist ein Öffner. Sein Eingang `%I0.0` ist 1, solange niemand drückt. Deshalb verwendet das Programm für `Stop` einen **Schliesser**. Ein Drahtbruch hält den Motor dann an, wie es sein soll.

## 3. Die Symboltabelle öffnen

Klicken Sie mit der rechten Maustaste auf die CPU von `A1` und wählen Sie **Symboltabelle**. Das Panel listet die acht Symbole mit Adresse, Typ und Kommentar:

| Name | Adresse | Bedeutung |
|---|---|---|
| `Stop` | `%I0.0` | Aus-Taster `S0`, 1, solange er nicht gedrückt ist |
| `Start` | `%I0.1` | Ein-Taster `S1` |
| `Q0_On` | `%I0.2` | `Q0` ist ein; 0, wenn er aus oder ausgelöst ist |
| `K1_Line` | `%Q0.0` | Netzschütz `K1` |
| `K2_Star` | `%Q0.1` | Sternschütz `K2` |
| `K3_Delta` | `%Q0.2` | Dreieckschütz `K3` |
| `H1_Fault` | `%Q0.3` | Störungsleuchte `H1` |
| `StarTimeOver` | `%M0.0` | Merker: die Sternzeit ist abgelaufen |

<figure markdown="span">
  ![Das Panel Symboltabelle von A1 mit den acht Symbolen](../assets/media/light/plc-symbol-table.png){ width="800" }
</figure>

In eigenen Projekten müssen Sie eine solche Tabelle nicht abtippen. **Extras › SPS › Symbole aus Verdrahtung** füllt sie für Sie: Jeder verdrahtete Kanal bekommt den Namen des Betriebsmittels am anderen Ende.

## 4. Das Programm lesen

Öffnen Sie das Blatt **PLC A1** im Panel **Seiten**. Es öffnet sich in einem eigenen Tab, und **Main** bleibt in seinem Tab offen. Das Menüband wechselt in die Domäne **SPS**. Das Blatt hat fünf KOP-Netzwerke; jedes beginnt an der linken Stromschiene.

1. **Selbsthaltung**: `Start` oder `K1_Line` parallel, dann `Stop` und `Q0_On` in Reihe, schalten die Spule `K1_Line`.
2. **Sternzeit**: Solange `K1_Line` ein ist, setzt ein **TON** mit der Vorgabezeit 5 s den Merker `StarTimeOver`.
3. **Stern**: `K1_Line` und nicht `StarTimeOver` und nicht `K3_Delta` schalten `K2_Star`.
4. **Dreieck**: `K1_Line` und `StarTimeOver` und nicht `K2_Star` schalten `K3_Delta`.
5. **Störungsleuchte**: `H1_Fault` ist ein, solange `Q0_On` 0 ist.

Die Netzwerke 3 und 4 enthalten die **Verriegelung**: `K2_Star` und `K3_Delta` sind nie gleichzeitig ein.

<figure markdown="span">
  ![Das Programmblatt PLC A1 mit den fünf Netzwerken und dem SPS-Menüband](../assets/media/light/plc-program-sheet.png){ width="800" }
</figure>

## 5. Den Motor starten

1. Drücken Sie ++"Leertaste"++, um die Simulation zu starten. `Q0` ist noch aus, deshalb leitet Netzwerk 5, und `H1` leuchtet.
2. Klicken Sie auf dem Blatt **Main** auf `Q0`, um ihn einzuschalten. `H1` erlischt.
3. Drücken Sie `S1`. `K1` und `K2` ziehen an: Der Motor läuft im **Stern**.
4. Auf dem Blatt **PLC A1** sind die leitenden Kontakte und Spulen grün, die anderen gestrichelt blau. Der TON zeigt seine abgelaufene Zeit.
5. Nach 5 s fällt `K2` ab, danach zieht `K3` an: Der Motor läuft im **Dreieck**.

Die Spalte **Beobachten** der Symboltabelle zeigt den Wert jedes Symbols nach dem letzten SPS-Zyklus.

Die CPU arbeitet alle 10 ms einen SPS-Zyklus ab (ihre **Zykluszeit**). Eine Änderung an einem Eingang erreicht einen Ausgang spätestens nach einem Zyklus und einem Simulationsschritt. Die Relaiskontakte und die Schütze kommen mit ihren eigenen Verzögerungen dazu.

## 6. Die Umschaltung im Oszilloskop ansehen

1. Beenden Sie die Simulation und starten Sie sie neu.
2. Klicken Sie mit der rechten Maustaste auf die Spule `K2_Star` und wählen Sie **A1.%Q0.1 zum Oszilloskop hinzufügen**. Machen Sie dasselbe für `K3_Delta` (**A1.%Q0.2 zum Oszilloskop hinzufügen**).
3. Schalten Sie `Q0` ein und drücken Sie `S1`.

Das Oszilloskop zeigt 5 s lang `%Q0.1`, dann `%Q0.2`. Die beiden Spuren überlappen nie. Seit Version 0.19 werden SPS-Spuren mit dem Projekt gespeichert.

<figure markdown="span">
  ![Das Oszilloskop mit A1.%Q0.1 und A1.%Q0.2: 5 s Stern, dann Dreieck](../assets/media/light/plc-scope.png){ width="800" }
</figure>

## 7. Einen Eingang forcen

Mit dem Forcen testen Sie das Programm, ohne die Verdrahtung anzufassen. Klicken Sie, während der Motor läuft, mit der rechten Maustaste auf den Kontakt `Stop` in Netzwerk 1 und wählen Sie **Stop (%I0.0) auf 0 forcen**.

- Der Kontakt zeigt ein **F**, und die Statusleiste zeigt **Forcen aktiv**.
- Das Programm sieht den Aus-Taster jetzt als gedrückt: `K1` fällt ab, und der Motor hält an.
- Solange `Stop` geforct ist, startet `S1` den Motor nicht.

Klicken Sie wieder mit der rechten Maustaste auf den Kontakt und wählen Sie **Forcen von Stop (%I0.0) aufheben**. Jetzt startet `S1` den Motor wieder. Das Forcen endet auch für alle Operanden, wenn Sie die Simulation beenden.

<figure markdown="span">
  ![%I0.0 auf 0 geforct: die Markierung F am Kontakt Stop, Forcen aktiv in der Statusleiste](../assets/media/light/plc-forcing.png){ width="800" }
</figure>

## 8. In STOP und zurück schalten

Klicken Sie auf dem Blatt **PLC A1** auf den Schalter **Simulation › SPS › SPS RUN/STOP**. Die CPU geht in STOP: Alle Ausgänge gehen auf 0, und der Motor hält an. Klicken Sie erneut auf den Schalter. Die CPU geht in RUN und macht einen **Kaltstart**. Die Selbsthaltung ging in STOP verloren, daher bleibt der Motor aus, bis Sie wieder `S1` drücken.

Sie können auch auf dem Blatt **Main** auf die CPU klicken, um zwischen RUN und STOP umzuschalten.

<figure markdown="span">
  ![Der Tab Simulation auf einem Programmblatt mit der Gruppe SPS: der Schalter SPS RUN/STOP und Alles Forcen aufheben](../assets/media/light/plc-ribbon-simulation.png){ width="600" }
</figure>

## 9. Die Sternzeit ändern

Für diesen Schritt brauchen Sie die Funktion **SPS**. Das Programm lässt sich nur ändern, solange die Simulation nicht läuft.

1. Beenden Sie die Simulation.
2. Wählen Sie auf dem Blatt **PLC A1** den TON in Netzwerk 2 aus.
3. Stellen Sie im Panel **Eigenschaften** die **Vorgabezeit PT** auf 3 s.
4. Starten Sie die Simulation, schalten Sie `Q0` ein und drücken Sie `S1`. Der Motor schaltet jetzt nach 3 s auf Dreieck um.

Mit ++"Strg"+z++ machen Sie die Änderung rückgängig.

## 10. Die I/O-Liste exportieren

Die I/O-Liste hat eine Zeile je Kanal: Adresse, Symbol, Typ, Kommentar, Baugruppe, Klemme, das angeschlossene Betriebsmittel und seinen Ort. Sie erhalten sie auf drei Wegen:

- **Datei › Exportieren...** mit **Stückliste, Verbindungsliste und I/O-Liste anhängen** nimmt die I/O-Liste in den Ausdruck oder das PDF auf, nach der Stückliste und der Verbindungsliste.
- **Datei › Berichte exportieren...** speichert sie als Excel-Arbeitsmappe oder CSV-Datei.
- **Extras › SPS › I/O-Liste...** öffnet denselben Export, die I/O-Liste ist dort schon ausgewählt.

Auf der Kommandozeile schreibt

```
CircuitSimCli --project :/examples/plc-stardelta.csim --export-report plcio io.csv
```

die 12 Zeilen als CSV-Datei. Der mitgelieferte Test spielt den ganzen Ablauf durch, auch einen blockierten Läufer, der `Q0` auslöst, und vergibt 30 Punkte:

```
CircuitSimCli --project :/examples/plc-stardelta.csim --test :/examples/plc-stardelta.test.js
```

Alle Schalter stehen unter [Kommandozeile](../reference/command-line.md).

<figure markdown="span">
  ![Die I/O-Liste des Beispiels mit 12 Zeilen](../assets/media/light/plc-io-list.png){ width="800" }
</figure>

## Wenn etwas nicht klappt

| Anzeichen | Was es bedeutet | Was Sie tun |
|---|---|---|
| Beim Drücken von `S1` passiert nichts | `Q0` ist aus, also ist `Q0_On` 0; oder ein Eingang ist noch geforct. | Schalten Sie `Q0` ein. Achten Sie auf **Forcen aktiv** in der Statusleiste und heben Sie das Forcen auf. |
| Die CPU bleibt in STOP | Ihre Versorgung L+ gegen M liegt unter 19,2 V, oder sie wurde in STOP geschaltet. | Lesen Sie die Warnung im Panel **Meldungen**; schalten Sie die CPU mit **SPS RUN/STOP** auf RUN. |
| Die Simulation startet nicht; das Panel **Meldungen** nennt ein Netzwerk | Das Netzwerk besteht nicht aus Reihen- und Parallelschaltungen, oder ein Operand ist unbekannt. | Korrigieren Sie das Netzwerk oder den Operanden, den die Meldung nennt. |
| Sie können das Programm nicht ändern | Die Lizenz hat die Funktion **SPS** nicht, oder die Simulation läuft. | Beenden Sie die Simulation; siehe [Lizenz](../features/plc.md#lizenz). |
| Die Oszilloskop-Spuren fehlen nach dem erneuten Öffnen | Version 0.18 hat SPS-Spuren nur für die aktuelle Sitzung behalten. | Fügen Sie sie wieder hinzu und speichern Sie; seit 0.19 werden sie gespeichert. |

## Verwandte Seiten

- [SPS](../features/plc.md): Hardware, Adressen, KOP und FUP, Forcen und die I/O-Liste im Einzelnen.
- [Stern-Dreieck-Anlauf](../electrical/star-delta.md): derselbe Anlauf mit einem Zeitrelais.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): Signale über die Zeit aufzeichnen.
- [Testskripte](../app/test-scripts.md): eine Schaltung mit einem Skript prüfen.
