---
title: "Eine Schranke aus dem Schaltplan bewegen"
description: "Mit dem Beispiel Schranken-Lektion: eine Szene mit der Schranke, Signalverknüpfungen von Schütz K1 und Potentiometer R1, der Endschalter zurück zu B1, Linien der Signalverknüpfungen, Randanschlüsse und eine Präsentation im Vollbild."
---

# Eine Schranke aus dem Schaltplan bewegen

In diesem Tutorial öffnet ein Schütz im Schaltplan eine Schranke in einer **Szene**. Der Endschalter der Schranke meldet zurück an die Schaltung und schaltet eine Lampe ein. Sie verwenden das mitgelieferte Beispiel **Schranken-Lektion**. Das dauert etwa zehn Minuten.

<figure markdown="span">
  ![Der Szenen-Reiter Gate: der Szenenteil Barrier1 ausgewählt, der Bereich Projekt mit Gate unter Szenen, die Eigenschaften mit den Standardwerten der Eingänge](../assets/media/light/scene-tab.png){ width="800" }
</figure>

## Bevor Sie beginnen

- Circuit Simulator 0.14 oder neuer.
- Öffnen, Simulieren und Präsentation sind frei. Zum Setzen von Szenenteilen und zum Anlegen von Signalverknüpfungen brauchen Sie eine Lizenz mit der Funktion **Visualisierung**.
- Die Schranke ist die Baugruppe aus [Eine Schranke bauen](assembly-barrier.md). Sie müssen sie nicht zuerst bauen: Das Beispiel enthält sie.

## 1. Das Beispiel öffnen

Wählen Sie **Datei → Beispiel öffnen → Schranken-Lektion**. Das Projekt enthält:

- eine Schaltung mit Schütz `K1`, Potentiometer `R1`, Positionsschalter `B1` und Lampe `H1`;
- die Baugruppe `Barrier`;
- die Szene `Gate` unter **Szenen** im Bereich Projekt.

## 2. Den Szenen-Reiter öffnen

Das Projekt öffnet sich mit seiner ersten Szene, `Gate`, geteilt neben dem Blatt. Um sie wieder zu öffnen, doppelklicken Sie im Bereich Projekt unter **Szenen** auf **Gate** (oder wählen Sie die Szene aus und drücken Sie **Enter**); auch der Bereich **Seiten** listet die Szenen. Der Szenen-Reiter hat seine eigene Farbe. Sein Menüband hat die Reiter **Start**, **Einfügen** und **Anordnen**: **Einfügen** enthält **Szenenteil**, die Gruppe **Verknüpfungen** mit **Mit Signal verknüpfen...** und **Welle verknüpfen...** sowie die Gruppen **Formen** und **Text und Bild** für eigene Zeichnungen der Szene; **Anordnen** gruppiert Formen und ändert ihre Reihenfolge. Die **Szenenhierarchie** zeigt die Szenenteile.

## 3. Die Schranke setzen

Das Beispiel hat schon den Szenenteil `Barrier1`. So setzen Sie einen weiteren:

1. Klicken Sie **Einfügen → Szenenteil** und wählen Sie **Barrier**, oder ziehen Sie **Barrier** aus der **Baugruppenbibliothek** in die Szene. Eine eigene Baugruppendatei kommt mit **Szenenteil → Aus Datei...** oder durch Ablegen der `.csasm`-Datei auf der Szene hinein: Sie wird ins Projekt kopiert.
2. Der neue Szenenteil ist ausgewählt und bekommt einen Namen, zum Beispiel `Barrier2`. Benennen Sie ihn in **Eigenschaften** um.
3. Verschieben Sie ihn mit dem Gizmo oder der Taste **M**.

Sie können auch `Barrier1` auswählen und ++ctrl+d++ drücken (**Duplizieren**), oder ihn mit ++ctrl+c++ kopieren und mit ++ctrl+v++ einfügen, auch in eine andere Szene.

**Eigenschaften** zeigt die Eingänge des Teils, zum Beispiel `speed`. Der eingegebene Wert gilt, wenn nichts den Eingang steuert. Mit **Strg+Z** entfernen Sie das zusätzliche Teil wieder. Ein Doppelklick auf einen Szenenteil (oder **Baugruppe öffnen** im Kontextmenü) öffnet seine Baugruppe.

## 4. Die Signale verknüpfen

Wählen Sie `K1` auf dem Blatt aus. Der Bereich **Signalschnittstelle** unten zeigt seine Signale. Das Beispiel hat diese Signalverknüpfungen:

| Von | Nach | Bedeutung |
|---|---|---|
| `K1.on` | `Barrier1.open` | das Schütz öffnet die Schranke |
| `R1.position` (in %, also 0 bis 1) | `Barrier1.speed` | das Potentiometer stellt die Geschwindigkeit ein |
| `Barrier1.isOpen` | `B1.switch` | der Endschalter der Schranke betätigt den Positionsschalter |

Als Text geschrieben heißt der Eingang der Schranke `scene:Gate/Barrier1.open`.

So legen Sie selbst eine Signalverknüpfung an:

- ziehen Sie im Bereich **Signalschnittstelle** ein Signal auf einen Anschluss des Szenenteils, oder
- wählen Sie den Szenenteil aus und klicken Sie **Einfügen → Mit Signal verknüpfen...**, oder wählen Sie **Mit Signal verknüpfen...** im Kontextmenü des Szenenteils, oder
- klicken Sie `K1` auf dem Blatt mit der rechten Maustaste an und wählen Sie **Mit Szenenanschluss verknüpfen...**.

Die Signale mit passender Einheit stehen zuoberst, und das Filterfeld findet eines nach Namen; ist die Liste leer, steht dort, warum. Die Einheiten beider Enden müssen von derselben Art sein. Der Bereich **Signalschnittstelle** listet alle Signalverknüpfungen des Projekts; mit **×** entfernen Sie eine. Jede Signalverknüpfung ist ein Rückgängig-Schritt. Löschen Sie einen verknüpften Szenenteil, sagt die Statusleiste, welche Signalverknüpfungen nun ins Leere führen; **Rückgängig** holt das Teil zurück.

<figure markdown="span">
  ![Die Signalschnittstelle: die Signale von K1 und die Anschlüsse von Barrier1 mit ihren Signalverknüpfungen und Werten](../assets/media/light/scene-signal-interface.png){ width="800" }
</figure>

## 5. Die Simulation starten

1. Drücken Sie **Leertaste**, um die Simulation zu starten.
2. Schalten Sie `K1` ein: Der Schrankenarm öffnet sich im Szenen-Reiter.
3. Drehen Sie `R1`, um die Geschwindigkeit zu ändern.
4. Ist der Arm ganz offen, schaltet `isOpen` den Schalter `B1`, und `B1` schaltet `H1` ein.

`B1` schaltet **einen Schritt später**: In jedem Schritt läuft zuerst die Schaltung, dann die Szene. Der Schritt ist so kurz, dass Sie die Verzögerung nicht sehen.

Halten Sie die Maus über `Barrier1`, um die Werte seiner Anschlüsse und seine Signalverknüpfungen zu sehen.

<figure markdown="span">
  ![Der Hinweistext von Barrier1: die Anschlüsse open, speed, angle und isOpen mit ihren Werten und seine drei Signalverknüpfungen](../assets/media/light/scene-hover.png){ width="400" }
</figure>

## 6. Die Signalverknüpfungen als Linien zeigen

Halten Sie bei laufender Simulation **Strg** und klicken Sie `Barrier1` an (oder `K1` auf dem Blatt). Linien zeigen seine Signalverknüpfungen: grün ist ein, grau ist aus, blau ist eine Zahl ungleich 0. Die Teile an den anderen Enden leuchten auf. **Esc** blendet die Linien aus. Beim Bearbeiten wählen Sie ein Teil aus und dann **Ansicht → Signalverknüpfungen zeigen**: Die Verknüpfungen erscheinen als graue Linien.

<figure markdown="span">
  ![Signalverknüpfungen zeigen für Barrier1: Blatt und Szenen-Reiter nebeneinander, Linien von K1 und R1 zur Schranke, eine Linie von der Schranke zu B1](../assets/media/light/scene-link-lines.png){ width="800" }
</figure>

Öffnen Sie jetzt den Szenen-Reiter in einem eigenen Fenster (Menü **Ansicht**). Eine Linie ins andere Fenster endet am Fensterrand in einem nummerierten **Randanschluss**, zum Beispiel ①. Klicken Sie ihn an: Das andere Fenster kommt nach vorn, und das ferne Ende blinkt.

<figure markdown="span">
  ![Der Szenen-Reiter in einem eigenen Fenster: die Linie von K1 endet im Randanschluss ① und geht bei ① im anderen Fenster weiter](../assets/media/light/scene-edge-port.png){ width="800" }
</figure>

## 7. Mit der Präsentation zeigen

Klicken Sie im Szenen-Reiter auf **Präsentation** oder wählen Sie **Ansicht → Präsentation**. Die Szene füllt den Bildschirm, zum Beispiel am Beamer, und die Schaltung läuft weiter. **Esc** beendet die Präsentation.

<figure markdown="span">
  ![Präsentation der Szene Gate bei laufender Simulation: der Schrankenarm halb offen](../assets/media/light/scene-presentation.png){ width="800" }
</figure>

## Wenn etwas nicht klappt

| Anzeichen | Bedeutung | Was tun |
|---|---|---|
| Eine Signalverknüpfung wird abgelehnt | Die Einheiten der beiden Enden sind von verschiedener Art. | Ein Signal derselben Art wählen (Winkel, Verhältnis, ein/aus). |
| Der Szenenteil lässt sich nicht verschieben | Die Simulation läuft. | Zuerst die Simulation anhalten. |
| Das Teil ist ein gestrichelter Platzhalter | Seine Baugruppe fehlt. | Die Warnung im Bereich Meldungen lesen. |
| Keine Linien auf dem Blatt | Die Simulation läuft nicht für das ganze Projekt. | Die Simulation aus dem Projekt starten. |

## Verwandte Seiten

- [Eine Schranke bauen](assembly-barrier.md): die Baugruppe Schranke zeichnen.
- [Visualisierung](../features/visualisation.md): Szenen, Signalverknüpfungen und Präsentation in Kürze.
- [Eine Simulation ausführen](running-a-simulation.md): starten, anhalten, schrittweise, laufen bis.
