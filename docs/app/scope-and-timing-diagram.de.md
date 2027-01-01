---
title: "Oszilloskop und Zeitdiagramm"
description: "Signale mit dem Oszilloskop über die Zeit aufzeichnen und im Zeitdiagramm auswerten."
---

# Oszilloskop und Zeitdiagramm

Oft tut eine Schaltung das Richtige zur falschen Zeit: Ein Zeitrelais läuft zu kurz, ein Schütz fällt einen Moment zu früh ab. Das **Oszilloskop** macht so etwas sichtbar. Es zeichnet Signale über die Zeit auf und stellt sie als Spuren untereinander dar. Für Ein/Aus-Signale ist das ein **Zeitdiagramm**, wie Sie es aus Datenblättern kennen.

Jedes Signal der Bauteile wird ab dem Start eines Laufs aufgezeichnet. Das Oszilloskop zeigt die Signale, die Sie auswählen.

<figure markdown="span">
  ![Das Panel Oszilloskop des Stern-Dreieck-Anlaufs: fünf Spuren K1.output, K2.output, K3.output, T1.output und M1.mode, zwei Cursor und die Zeit dazwischen](../assets/media/light/simulation-scope.png){ width="800" }
</figure>

## Das Oszilloskop öffnen

Klicken Sie im Menüband-Tab **Simulation** in der Gruppe **Oszilloskop** auf **Oszilloskop**. Unten öffnet sich das Panel **Oszilloskop**.

## Signale hinzufügen

Wählen Sie einen dieser Wege. Alle funktionieren im Bearbeitungsmodus und während der Simulation.

- **Rechtsklick auf ein Bauteil** im Blatt, dann **Zum Oszilloskop hinzufügen**. Wählen Sie ein Signal oder **Alle Signale**.
- **Rechtsklick auf eine Leitung** oder einen Netznamen eines Logiknetzes, dann **@... zum Oszilloskop hinzufügen**. Die Spur heißt wie das Netz, zum Beispiel `@CLK`.
- Klicken Sie im Panel auf **Signal hinzufügen...**. Eine Liste zeigt alle Signale des Projekts. Tippen Sie ins Filterfeld (zum Beispiel `M1` oder `rpm`), wählen Sie ein oder mehrere Signale und klicken Sie auf **Hinzufügen**. Ein Signal, das schon eine Spur hat, ist ausgegraut.
- Im Panel **Eigenschaften** während der Simulation: Rechtsklick auf eine Zeile mit einem Anschlusspotenzial oder einem Messwert, dann **Zum Oszilloskop hinzufügen**. Sie können die Zeile auch auf das Oszilloskop ziehen.
- Bei einer SPS: In der Symboltabelle und im ST-Editor fügt **Zum Oszilloskop hinzufügen** einen Operanden hinzu. Das geht auch bei gestoppter Simulation; die Spur wartet auf den nächsten Lauf.

<figure markdown="span">
  ![Signal hinzufügen... im Panel Oszilloskop: die Liste der Signale des Projekts mit dem Filterfeld, K1.on und K1.output ausgewählt, und die Schaltflächen Hinzufügen und Abbrechen](../assets/media/light/scope-add-signal.png){ width="800" }
</figure>

Die Spuren werden mit dem Projekt gespeichert.

## Die Spuren lesen

- **Ein/Aus-Signale** (zum Beispiel `K1.output`) sind Balken: oben ist ein, unten ist aus.
- **Auswahlwerte** (zum Beispiel `M1.mode` mit *star* und *delta*) sind Balken mit dem Wert darin.
- **Zahlen** (zum Beispiel `M1.rpm` oder `M1.current`) erscheinen als Kurve mit einer Werteachse in ihrer Einheit. Die Achse skaliert sich selbst.
- **Logiksignale** zeigen 0 und 1 als Balken. Ein unbekannter Wert (X) ist schraffiert.

<figure markdown="span">
  ![Das Oszilloskop einer Logikschaltung: der Taktgeber G1 mit den Spuren G1.EN, G1.OUT und P1.on](../assets/media/light/logic-clock-scope.png){ width="800" }
</figure>

## Zeitfenster und Zoom

| Bedienelement | Wirkung |
|---|---|
| **Zeitfenster:** | Wie viel Zeit das Diagramm zeigt: 1 s, 5 s, 10 s, 60 s oder **Alles**. |
| **Mitlaufen** | Das Zeitfenster wandert mit der aktuellen Zeit. Scrollen schaltet das aus. |
| **Alles zeigen** (++"Strg"+0++) | Zeigt die ganze Aufzeichnung. |
| ++"Strg"++ + Mausrad | Zoomt die Zeit um die Mausposition. Die Fensterliste zeigt dann **Benutzerdefiniert (...)**. |

## Eine Zeit mit den Cursorn messen

1. Klicken Sie ins Diagramm: Cursor 1 ist gesetzt.
2. ++"Umschalt"++ + Klick: Cursor 2 ist gesetzt.
3. Die Zeile über dem Diagramm zeigt beide Zeiten, **Δt** und **1/Δt** (die Frequenz). Die Tabelle neben dem Diagramm zeigt den Wert jeder Spur an beiden Cursorn.

Mit einem Rechtsklick ins Diagramm und **Cursor entfernen** löschen Sie die Cursor.

## Die Spuren ordnen

- **Nach oben** und **Nach unten** verschieben die ausgewählte Spur. **Entfernen** (oder ++"Entf"++) nimmt sie heraus.
- Drücken Sie ++f2++ auf einer Spur oder doppelklicken Sie ihren Namen, um ihr einen eigenen Namen zu geben, zum Beispiel *Hauptschütz*. Ein leerer Name bringt den Signalnamen zurück.
- Rechtsklicken Sie auf eine Zahlenspur und wählen Sie **Bereich von ... festlegen...**, um ihre Achse festzulegen. **Automatischer Bereich** lässt sie wieder selbst skalieren. Der Bereich wird nicht gespeichert.

## Exportieren

Klicken Sie im Panel auf **Oszilloskop exportieren** oder im Menüband in der Gruppe **Oszilloskop** auf **Exportieren**:

- **SVG** oder **PNG** speichert das Diagramm als Bild, zum Beispiel für einen Laborbericht.
- **CSV** speichert die Werte als Tabelle, zum Beispiel für eine Tabellenkalkulation.

**Oszilloskop leeren** entfernt alle Spuren.

Auf der Kommandozeile geht das für einen ganzen Lauf, zum Beispiel mit einer Stimulusdatei, die Sie mit **Simulation › Aufzeichnung › Speichern** gespeichert haben:

```text
CircuitSimCli --project latch.csim --stimuli latch.stim.json --signals K1.output,M1.on --export-timing timing.svg --trace trace.csv
```

`--export-timing` schreibt das Zeitdiagramm (SVG oder PNG), `--trace` die Werte als CSV. Siehe [Kommandozeile](../reference/command-line.md).

## Wenn etwas nicht klappt

| Anzeichen | Bedeutung | Was tun |
|---|---|---|
| *Noch keine Signale.* im Diagramm | Das Oszilloskop hat keine Spuren. | Rechtsklick auf ein Bauteil und **Zum Oszilloskop hinzufügen** wählen, oder auf **Signal hinzufügen...** klicken. |
| Eine Spur bleibt flach | Das Signal hat sich nicht geändert, oder die Simulation lief noch nicht. | Die Simulation starten und die Schaltung bedienen. |
| **Oszilloskop exportieren** und **Oszilloskop leeren** sind ausgegraut | Das Oszilloskop hat keine Spuren. | Zuerst ein Signal hinzufügen. |
| Das Diagramm bewegt sich nicht | **Mitlaufen** ist aus. | **Mitlaufen** anhaken oder auf **Alles zeigen** klicken. |
| In einer Übung nimmt das Oszilloskop keine Spannungen oder Ströme auf | Die Fassung für Lernende einer Fehlersuche verbirgt sie. | Stattdessen mit **Messen** messen. |

## Verwandte Seiten

- [Eine Simulation ausführen](running-a-simulation.md): starten, anhalten, schrittweise, laufen bis.
- [Signale und Messwerte](../reference/signals-and-measurements.md): die Namen aller Signale.
- [Logikschaltungen](../logic/logic-circuits.md): Logiksignale im Zeitdiagramm.
