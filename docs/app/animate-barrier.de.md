---
title: "Eine Schranke aus dem Schaltplan bewegen"
description: "Mit dem Beispiel Schranken-Lektion: eine Szene mit der Schranke, Signalverknüpfungen von Schütz K1 und Potentiometer R1, der Endschalter zurück zu B1, Linien der Signalverknüpfungen, Randanschlüsse und eine Präsentation im Vollbild."
---

# Eine Schranke aus dem Schaltplan bewegen

In diesem Tutorial öffnet ein Schütz im Schaltplan eine Schranke in einer **Szene**. Der Endschalter der Schranke meldet zurück an die Schaltung und schaltet eine Lampe ein. Sie verwenden das mitgelieferte Beispiel **Schranken-Lektion**. Das dauert etwa zehn Minuten.

<figure markdown="span">
  ![Der Szenen-Tab Gate: das Szenenteil Barrier1 ausgewählt, das Panel Projekt mit Gate unter Szenen, die Eigenschaften mit den Standardwerten der Eingänge](../assets/media/light/scene-tab.png){ width="800" }
</figure>

## Bevor Sie beginnen

- Circuit Simulator 0.14 oder neuer. Diese Seite zeigt die **Signalschnittstelle** mit drei Spalten, neu in 0.23.
- Öffnen, Simulieren und Präsentation sind frei. Zum Setzen von Szenenteilen und zum Anlegen von Signalverknüpfungen brauchen Sie eine Lizenz mit der Funktion **Visualisierung**.
- Die Schranke ist die Baugruppe aus [Eine Schranke bauen](assembly-barrier.md). Sie müssen sie nicht zuerst bauen: Das Beispiel enthält sie.

## 1. Das Beispiel öffnen

Wählen Sie **Datei › Beispiel öffnen › Szenen und Maschinen › Schranken-Lektion**. Das Projekt enthält:

- eine Schaltung mit Schütz `K1`, Potentiometer `R1`, Positionsschalter `B1` und Lampe `H1`;
- die Baugruppe `Barrier`;
- die Szene `Gate` unter **Szenen** im Panel Projekt.

## 2. Den Szenen-Tab öffnen

Das Projekt öffnet sich mit seiner ersten Szene, `Gate`, geteilt neben dem Blatt. Um sie wieder zu öffnen, doppelklicken Sie im Panel Projekt unter **Szenen** auf **Gate** (oder wählen Sie die Szene aus und drücken Sie ++"Eingabe"++); auch das Panel **Seiten** listet die Szenen. Der Szenen-Tab hat seine eigene Farbe. Sein Menüband hat die Tabs **Start**, **Einfügen**, **Anordnen** und **Werkzeuge**:

- **Einfügen** enthält **Szenenteil**, die Gruppe **Verknüpfungen** mit **Mit Signal verknüpfen...** und **Welle verknüpfen...** sowie die Gruppen **Formen** und **Text und Bild** für eigene Zeichnungen der Szene.
- **Anordnen** gruppiert Formen und ändert ihre Reihenfolge.
- **Werkzeuge** enthält die Gruppe **Automatisierung** (die Panels Skripte und Tests) und, wenn der KI-Assistent eingeschaltet ist, die Gruppe **KI**.

Die **Szenenhierarchie** zeigt die Szenenteile.

## 3. Die Schranke setzen

Das Beispiel hat schon das Szenenteil `Barrier1`. So setzen Sie ein weiteres:

1. Klicken Sie auf **Einfügen › Szenenteil** und wählen Sie **Barrier**, oder ziehen Sie **Barrier** aus der **Baugruppenbibliothek** in die Szene. Eine eigene Baugruppendatei kommt mit **Szenenteil › Aus Datei...** oder durch Ablegen der `.csasm`-Datei auf der Szene hinein: Sie wird ins Projekt kopiert.
2. Das neue Szenenteil ist ausgewählt und bekommt einen Namen, zum Beispiel `Barrier2`. Benennen Sie es in **Eigenschaften** um.
3. Verschieben Sie es mit dem Gizmo oder der Taste ++m++.

Sie können auch `Barrier1` auswählen und ++"Strg"+d++ drücken (**Duplizieren**), oder es mit ++"Strg"+c++ kopieren und mit ++"Strg"+v++ einfügen, auch in eine andere Szene.

**Eigenschaften** zeigt die Eingänge des Teils, zum Beispiel `speed`. Der eingegebene Wert gilt, wenn nichts den Eingang steuert. Mit ++"Strg"+z++ entfernen Sie das zusätzliche Teil wieder. Ein Doppelklick auf ein Szenenteil (oder **Baugruppe öffnen** im Kontextmenü) öffnet seine Baugruppe.

## 4. Die Signale verknüpfen

Eine Signalverknüpfung überträgt einen Wert von einem Teil zum anderen: von der Schaltung in die Szene oder von der Szene zurück in die Schaltung. Das Beispiel hat diese Signalverknüpfungen:

| Von | Nach | Bedeutung |
|---|---|---|
| `K1.on` | `Barrier1.open` | das Schütz öffnet die Schranke |
| `R1.position` (in %, also 0 bis 1) | `Barrier1.speed` | das Potentiometer stellt die Geschwindigkeit ein |
| `Barrier1.isOpen` | `B1.switch` | der Endschalter der Schranke betätigt den Positionsschalter |

Als Text geschrieben heißt der Eingang der Schranke `scene:Gate/Barrier1.open`.

### Die Signalverknüpfungen in den Spalten sehen

Das Panel **Signalschnittstelle** unten zeigt die Signalverknüpfungen des ausgewählten Teils in drei Spalten. Linien verbinden jedes Signal mit den Eingängen, die es speist.

1. Wählen Sie `K1` auf dem Blatt aus. Das Panel öffnet sich im Tab **Bauteil**.
2. Die Spalte **B · Dieses Bauteil** zeigt die Signale von K1.
3. Die Spalte **C · Empfänger** zeigt `Barrier1`, mit einer Linie von `K1.on` zu `Barrier1.open`.
4. Wählen Sie jetzt `Barrier1` im Szenen-Tab aus. Die Spalte **A · Eingehende Signale** zeigt `K1.on` und `R1.position`. Die Spalte **C** zeigt `B1`.

Ein Signal, das Eingänge speist, trägt ein Zeichen wie **→1**: die Zahl der Eingänge, die es speist. Halten Sie die Maus über ein Signal oder einen Eingang, um Typ, Einheit und Signalverknüpfung zu sehen.

<figure markdown="span">
  ![Das Panel Signalschnittstelle im Tab Bauteil mit Barrier1 ausgewählt: Spalte A mit K1.on und R1.position, Spalte B mit den Ein- und Ausgängen von Barrier1, Spalte C mit B1 und Linien dazwischen](../assets/media/light/scene-signal-interface.png){ width="800" }
</figure>
<!-- shot: scene-signal-interface -->

### Selbst eine Signalverknüpfung anlegen

Signalverknüpfungen legen Sie bei gestoppter Simulation an. Wählen Sie einen dieser Wege:

- **Drag & Drop:** Ziehen Sie ein Signal auf einen Eingang in den Spalten. Die passenden Eingänge leuchten auf, die mit passendem Namen stärker. Ist ein Eingang schon verknüpft, ersetzt die neue Signalverknüpfung die alte.
- **Einfügen › Verknüpfungen › Mit Signal verknüpfen...:** Wählen Sie zuerst das Szenenteil aus. Die Schaltfläche öffnet die Spalten des Teils.
- **Mit Szenenanschluss verknüpfen...:** Klicken Sie `K1` auf dem Blatt mit der rechten Maustaste an. Das öffnet die Spalten von K1.
- **Tastatur:** Klicken Sie einen Eingang an und drücken Sie ++"Eingabe"++. Eine Liste zeigt die passenden Signale. Wählen Sie eines und drücken Sie erneut ++"Eingabe"++.

Die Einheiten beider Enden müssen von derselben Art sein. Jede Signalverknüpfung ist ein Rückgängig-Schritt.

### Eine Signalverknüpfung entfernen, alle sehen

- Das **×** an einem Eingang entfernt seine Signalverknüpfung.
- Der Tab **Alle Verknüpfungen** listet alle Signalverknüpfungen des Projekts.
- **Im Pop-out öffnen** zeigt die Spalten größer in einem eigenen Fenster. Es folgt der Auswahl wie das Panel.

Während die Simulation läuft, zeigen die Spalten die aktuellen Werte und lassen sich nicht ändern. Löschen Sie ein verknüpftes Szenenteil, sagt die Statusleiste, welche Signalverknüpfungen nun ins Leere führen; **Rückgängig** holt das Teil zurück.

## 5. Die Simulation starten

1. Drücken Sie die ++"Leertaste"++, um die Simulation zu starten.
2. Schalten Sie `K1` ein: Der Schrankenarm öffnet sich im Szenen-Tab.
3. Drehen Sie `R1`, um die Geschwindigkeit zu ändern.
4. Ist der Arm ganz offen, schaltet `isOpen` den Schalter `B1`, und `B1` schaltet `H1` ein.

`B1` schaltet **einen Schritt später**: In jedem Schritt läuft zuerst die Schaltung, dann die Szene. Der Schritt ist so kurz, dass Sie die Verzögerung nicht sehen.

Halten Sie die Maus über `Barrier1`, um die Werte seiner Anschlüsse und seine Signalverknüpfungen zu sehen.

<figure markdown="span">
  ![Der Hinweistext von Barrier1: die Anschlüsse open, speed, angle und isOpen mit ihren Werten und seine drei Signalverknüpfungen](../assets/media/light/scene-hover.png){ width="400" }
</figure>

## 6. Die Signalverknüpfungen als Linien zeigen

Halten Sie bei laufender Simulation ++"Strg"++ gedrückt und klicken Sie `Barrier1` an (oder `K1` auf dem Blatt). Linien zeigen seine Signalverknüpfungen: grün ist ein, grau ist aus, blau ist eine Zahl ungleich 0. Die Teile an den anderen Enden leuchten auf. ++"Esc"++ blendet die Linien aus. Beim Bearbeiten wählen Sie ein Teil aus und dann **Ansicht › Signalverknüpfungen zeigen**: Die Verknüpfungen erscheinen als graue Linien.

<figure markdown="span">
  ![Signalverknüpfungen zeigen für Barrier1: Blatt und Szenen-Tab nebeneinander, Linien von K1 und R1 zur Schranke, eine Linie von der Schranke zu B1](../assets/media/light/scene-link-lines.png){ width="800" }
</figure>

Verschieben Sie jetzt den Szenen-Tab in ein eigenes Fenster: **Ansicht › Tab in eigenes Fenster verschieben**. Eine Linie ins andere Fenster endet am Fensterrand in einem nummerierten **Randanschluss**, zum Beispiel ①. Klicken Sie ihn an: Das andere Fenster kommt nach vorn, und das ferne Ende blinkt.

<figure markdown="span">
  ![Der Szenen-Tab in einem eigenen Fenster: die Linie von K1 endet im Randanschluss ① und geht bei ① im anderen Fenster weiter](../assets/media/light/scene-edge-port.png){ width="800" }
</figure>

## 7. Mit der Präsentation zeigen

Klicken Sie im Szenen-Tab auf **Präsentation** oder wählen Sie **Ansicht › Präsentation**. Die Szene füllt den Bildschirm, zum Beispiel am Beamer, und die Schaltung läuft weiter. ++"Esc"++ beendet die Präsentation.

<figure markdown="span">
  ![Präsentation der Szene Gate bei laufender Simulation: der Schrankenarm halb offen](../assets/media/light/scene-presentation.png){ width="800" }
</figure>

## Wenn etwas nicht klappt

| Anzeichen | Bedeutung | Was tun |
|---|---|---|
| Eine Signalverknüpfung wird abgelehnt | Die Einheiten der beiden Enden sind von verschiedener Art. Die Zeile unter den Spalten sagt, warum. | Ein Signal derselben Art wählen (Winkel, Verhältnis, ein/aus). |
| Die Spalten lassen sich nicht ändern | Die Simulation läuft, oder die Lizenz enthält die Funktion **Visualisierung** nicht. | Die Simulation beenden; die Lizenz prüfen. |
| Das Szenenteil lässt sich nicht verschieben | Die Simulation läuft. | Zuerst die Simulation beenden. |
| Das Teil ist ein gestrichelter Platzhalter | Seine Baugruppe fehlt. | Die Warnung im Panel Meldungen lesen. |
| Keine Linien auf dem Blatt | Die Simulation läuft nicht für das ganze Projekt. | Die Simulation aus dem Projekt starten. |

## Verwandte Seiten

- [Eine Schranke bauen](assembly-barrier.md): die Baugruppe Schranke zeichnen.
- [Visualisierung](../features/visualisation.md): Szenen, Signalverknüpfungen und Präsentation in Kürze.
- [Eine Simulation ausführen](running-a-simulation.md): starten, anhalten, schrittweise, laufen bis.
