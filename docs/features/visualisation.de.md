---
title: "Visualisierung"
description: "Baugruppen und Szenen: bewegte Bilder von Maschinenteilen, mit Signalverknüpfungen an Ihre Schaltung gebunden, mit Linien der Signalverknüpfungen, Randanschlüssen und einer Präsentation im Vollbild."
---

# Visualisierung

Mit **Visualisierung** bewegt Ihre Schaltung eine Maschine auf dem Bildschirm. Sie zeichnen ein Maschinenteil als **Baugruppe**, setzen es in eine **Szene** und verbinden Signale der Schaltung über **Signalverknüpfungen** damit. Beim Simulieren öffnet sich die Schranke, die Tür fährt, die Lampe leuchtet.

<figure markdown="span">
  ![Der Szenen-Tab Gate der Schranken-Lektion: das Szenenteil Barrier1 ausgewählt, das Panel Projekt mit Gate unter Szenen, rechts die Eigenschaften](../assets/media/light/scene-tab.png){ width="800" }
</figure>

## Baugruppen

Eine **Baugruppe** ist ein kleines bewegtes Bild eines Maschinenteils: Formen, Eingänge und Ausgänge und ein **Signalfluss**, der die Eingänge in Bewegung und Farbe umsetzt. Sie testen sie allein mit **Simulieren**. Eine Baugruppe ist ein Bibliothekselement wie ein Bauteil. Siehe das Tutorial [Eine Schranke bauen](../app/assembly-barrier.md).

Der Szenen- und der Baugruppeneditor haben das Panel **Formenbaum**, das die Formen des Bildes auflistet. Im Menüband hat ihr Tab **Werkzeuge** die Gruppe **KI**; im Szeneneditor steht dort auch **Automatisierung**.

## Szenen und Szenenteile

Eine **Szene** zeigt die Maschine, die Ihre Schaltung steuert. Sie legen eine mit **Datei › Neu in diesem Projekt › Visualisierung › Szene in diesem Projekt** an; sie steht unter **Szenen** im Panel Projekt. Ein Doppelklick dort öffnet ihren Tab. Wenn Sie ein Projekt mit einer Szene öffnen, öffnet sich seine erste Szene geteilt neben dem Blatt.

Eine Baugruppe in einer Szene ist ein **Szenenteil**, zum Beispiel `Barrier1` aus der Baugruppe `Barrier`. Sie setzen es mit **Einfügen › Szenenteil** oder ziehen die Baugruppe aus der **Baugruppenbibliothek** in die Szene. **Einfügen › Szenenteil › Aus Datei...** oder eine `.csasm`-Datei, die Sie auf die Szene ziehen, kopiert die Baugruppe dieser Datei in das Projekt und setzt sie. In **Eigenschaften** stellen Sie die Standardwerte seiner Eingänge ein. Ein Doppelklick auf ein Szenenteil (oder **Baugruppe öffnen**) öffnet seine Baugruppe.

Seit 0.21 können Sie Szenenteile kopieren: **Kopieren** (++"Strg"+c++), **Ausschneiden** (++"Strg"+x++), **Einfügen** (++"Strg"+v++) und **Duplizieren** (++"Strg"+d++) stehen in der Gruppe **Start › Zwischenablage** und im Kontextmenü. Sie können in dieselbe Szene einfügen, in eine andere Szene oder in eine Szene eines anderen Projekts. Die Zeichenreihenfolge (**In den Vordergrund**, **In den Hintergrund** und so weiter) und **Gruppieren** stehen im Tab **Anordnen**.

Eine Szene hat auch eigene Formen, zum Beispiel eine Straße oder einen Boden: **Einfügen › Formen** (Rechteck, Ellipse, Linie, Polygon, Kreissektor) und **Einfügen › Text und Bild**.

Eine `.csscene`-Datei enthält eine Szene und die Baugruppen, die sie verwendet. Um sie in Ihrem Projekt zu verwenden, wählen Sie **Datei › Szenendatei zum Projekt hinzufügen...**. Oder Sie klicken mit der rechten Maustaste in das Panel Projekt und wählen **Szenendatei hinzufügen...**, oder Sie ziehen die Datei in das Panel Projekt. Die Szene und ihre Baugruppen werden in das Projekt kopiert; die Datei bleibt, wie sie ist. **Rückgängig** entfernt die Kopie wieder.

## Signalverknüpfungen

Eine **Signalverknüpfung** verbindet ein Signal der Schaltung mit einem Anschluss der Szene:

- ein Signal der Schaltung steuert einen Eingang eines Szenenteils, zum Beispiel `K1.on` → `Barrier1.open`;
- ein Ausgang eines Szenenteils steuert eine Betätigung in der Schaltung, zum Beispiel `Barrier1.isOpen` → Positionsschalter `B1.switch`.

Szenensignale schreibt man `scene:<Szene>/<Teil>.<Anschluss>`, zum Beispiel `scene:Gate/Barrier1.open`. Das gilt in Anhalten wenn, Laufen bis, im Oszilloskop, in Skripten, Tests und auf der Kommandozeile.

Die Einheiten beider Enden müssen von derselben Art sein; Werte werden umgerechnet (50 % wird 0,5). Ein Ausgang der Szene wirkt **einen Schritt später** auf die Schaltung. So läuft eine Schleife wie Motor → Tür → Endschalter → Motor ohne Endlosschleife.

Signalverknüpfungen legen Sie im Panel **Signalschnittstelle** an (ein Signal auf einen Anschluss ziehen) oder mit dem KI-Assistenten. **Mit Signal verknüpfen...** und **Mit Szenenanschluss verknüpfen...** öffnen die Spalten des Teils in der Signalschnittstelle; dort wählen Sie den Partner. Beide Befehle finden Sie im Szenen-Tab unter **Einfügen › Verknüpfungen** und im Kontextmenü eines Teils. Im Szeneneditor ist das Panel von Anfang an zu sehen.

### Die Signalschnittstelle

Das Panel **Signalschnittstelle** hat drei Tabs.

- **Bauteil** zeigt das ausgewählte Teil in drei Spalten. **A · Eingehende Signale** listet die Ausgänge der Teile, die mit ihm verknüpft sind. **B · Dieses Bauteil** zeigt seine eigenen Anschlüsse. **C · Empfänger** listet die Teile, die seine Ausgänge speisen.
- **Signale und Anschlüsse** listet alle Signale und Szenenanschlüsse.
- **Alle Verknüpfungen** listet alle Signalverknüpfungen und Wellen des Projekts, jede mit einem **×**.

Im Tab **Bauteil** verbinden Kurven die Anschlüsse. Ein Zeichen **→N** zählt die Empfänger eines Ausgangs.

Zum Verknüpfen ziehen Sie ein Signal auf einen Anschluss. Beim Ziehen leuchten die passenden und die gleichnamigen Anschlüsse auf. Legen Sie es auf einem schon verknüpften Anschluss ab, ersetzt die neue Verknüpfung die alte in einem Rückgängig-Schritt. Das **×** an einem Anschluss löst seine Verknüpfung.

Mit der Tastatur wählen Sie einen Anschluss aus und drücken ++enter++. Dann wählen Sie den Partner aus der Liste.

**Im Pop-out öffnen** zeigt die Spalten in einem größeren Fenster, das der Auswahl folgt. Während die Simulation läuft, zeigen die Spalten Live-Werte und lassen sich nicht ändern.

<!-- shot: scene-signal-interface -->
<figure markdown="span">
  ![Das Panel Signalschnittstelle, Tab Bauteil: die Spalten A · Eingehende Signale, B · Dieses Bauteil und C · Empfänger für Barrier1, verbunden durch Kurven](../assets/media/light/scene-signal-interface.png){ width="800" }
</figure>

## Linien der Signalverknüpfungen und Randanschlüsse

Halten Sie beim Simulieren **Strg** und klicken Sie ein Bauteil auf einem Blatt oder ein Szenenteil an. Linien zeigen seine Signalverknüpfungen, gefärbt nach dem Wert: grün ist ein, grau ist aus, blau ist eine Zahl ungleich 0. **Esc** blendet sie aus. **Signalverknüpfungen zeigen** im Menü **Ansicht** macht dasselbe für das ausgewählte Teil, auch beim Bearbeiten (dann sind die Linien grau).

<figure markdown="span">
  ![Signalverknüpfungen zeigen für Barrier1: Linien von K1 und R1 zur Schranke und von der Schranke zu B1](../assets/media/light/scene-link-lines.png){ width="800" }
</figure>

Liegt das andere Ende in einem anderen Fenster, endet die Linie am Fensterrand in einem nummerierten **Randanschluss**, zum Beispiel ①. Klicken Sie ihn an: Das andere Fenster kommt nach vorn, und das ferne Ende blinkt.

<figure markdown="span">
  ![Der Szenen-Tab in einem eigenen Fenster: die Linie von K1 endet im Randanschluss ① und geht im anderen Fenster weiter](../assets/media/light/scene-edge-port.png){ width="800" }
</figure>

Halten Sie beim Simulieren die Maus über ein Teil, um seine Signalverknüpfungen und die Werte seiner Anschlüsse zu sehen.

<figure markdown="span">
  ![Der Hinweistext von Barrier1 mit Anschlüssen, Werten und Signalverknüpfungen](../assets/media/light/scene-hover.png){ width="400" }
</figure>

## Präsentation

**Präsentation** im Menü **Ansicht** zeigt die Szene im Vollbild, zum Beispiel am Beamer: ohne Raster, ohne Bearbeiten. **Esc** beendet sie.

<figure markdown="span">
  ![Präsentation der Szene Gate: der Schrankenarm halb offen](../assets/media/light/scene-presentation.png){ width="800" }
</figure>

## Lizenz

Öffnen, Ansehen, Simulieren und Präsentation sind frei. Zum Bearbeiten von Baugruppen und Szenen, zum Setzen von Szenenteilen und zum Anlegen von Signalverknüpfungen brauchen Sie eine Lizenz mit der Funktion **Visualisierung**. Sie kostet nichts (Preis *Kostenlos*), braucht aber eine Lizenzdatei: **Hilfe › Lizenz...** in der App.

Ohne sie sind die Einträge unter **Datei › Neu › Visualisierung** grau, und ihr Tooltip nennt die Lizenz. Szenen und Baugruppen öffnen sich nur zur Ansicht, mit einer Leiste, die sagt, was Sie noch tun können, und der Schaltfläche **Lizenz...**. Ihre Signalverknüpfungen laufen trotzdem.

## Verwandte Seiten

- [Eine Schranke bauen](../app/assembly-barrier.md): die Baugruppe Schranke zeichnen.
- [Eine Schranke aus dem Schaltplan bewegen](../app/animate-barrier.md): die Schranke mit einer Schaltung verknüpfen und laufen lassen.
