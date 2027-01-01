---
title: "Eine Schranke bauen"
description: "Eine Parkhausschranke als Baugruppe zeichnen: Formen, ein Drehpunkt, Eingänge, ein Signalfluss, der den Arm dreht und die Lampe färbt, ein Test mit Simulieren und das Speichern in eine Bibliothek."
---

# Eine Schranke bauen

Eine **Baugruppe** ist ein kleines bewegtes Bild eines Maschinenteils. In diesem Tutorial bauen Sie eine Parkhausschranke: einen Arm, der sich von 0° bis 90° öffnet, eine Lampe, die bei geschlossener Schranke rot und bei offener grün ist, und eine Beschriftung, die den Winkel zeigt. Sie zeichnen die Formen, geben der Baugruppe zwei Eingänge, verbinden sie im Panel **Signalfluss** und testen sie mit **Simulieren**. Das dauert etwa fünfzehn Minuten.

<figure markdown="span">
  ![Ein Baugruppen-Tab: die Schranke auf der Zeichenfläche, links der Formenbaum, rechts die Eigenschaften, unten das Panel Signalfluss](../assets/media/light/assembly-editor.png){ width="800" }
</figure>

## Bevor Sie beginnen

- Circuit Simulator 0.11 oder neuer.
- Zum Bearbeiten einer Baugruppe brauchen Sie eine Lizenz mit der Funktion **Visualisierung**. Ohne sie öffnet sich die Baugruppe nur zur Ansicht. Öffnen und **Simulieren** sind frei.

Längen sind in mm, Winkel in Grad. Die y-Achse zeigt nach unten.

## 1. Die Formen zeichnen

1. Wählen Sie **Datei › Neu › Visualisierung › Baugruppe**. Ein neuer Tab mit dem Baugruppen-Editor öffnet sich. Sein Menüband hat die Tabs **Start**, **Einfügen** und **Anordnen** sowie einen Tab **Werkzeuge** mit der Gruppe **KI** (sichtbar, wenn der KI-Assistent in den Einstellungen eingeschaltet ist).
2. **Einfügen › Rechteck**: Zeichnen Sie unten links den Pfosten. Setzen Sie in **Eigenschaften** den **Name** auf `Base`.
3. **Einfügen › Rechteck**: Zeichnen Sie rechts vom Pfosten einen langen, schmalen Arm. Nennen Sie ihn `Arm`.
4. **Einfügen › Ellipse**: Zeichnen Sie eine kleine Lampe auf den Pfosten. Nennen Sie sie `Lamp`.

Jede neue Form erhält einen Namen ihrer Art, etwa `Rechteck1`. Geben Sie jeder Form, die sich bewegt, einen sprechenden Namen: Der Signalfluss findet Formen über ihren Namen. Solange ein Werkzeug aktiv ist, sagt die Statusleiste, was der nächste Klick tut.

Der **Formenbaum** links zeigt die Formen in Zeichenreihenfolge: Die erste Zeile liegt ganz hinten. Klicken Sie eine Zeile an, um die Form auszuwählen, ziehen Sie Zeilen, um die Reihenfolge zu ändern, und doppelklicken Sie einen Namen, um ihn umzubenennen.

<figure markdown="span">
  ![Der Formenbaum: der Pfosten, der Arm, die Lampe und die Beschriftung der Schranke](../assets/media/light/assembly-shape-tree.png){ width="250" }
</figure>

## 2. Den Drehpunkt des Arms setzen

Der Arm soll sich um sein linkes Ende drehen, nicht um seine Mitte. Eine Form dreht sich um ihren **Drehpunkt**.

1. Klicken Sie auf **Auswählen** und wählen Sie `Arm`. Das **Gizmo** erscheint an seinem Drehpunkt.
2. Wählen Sie **Start › Drehpunkt** (oder halten Sie ++"Alt"++) und ziehen Sie das Quadrat in der Mitte des Gizmos an das linke Ende des Arms, auf den Pfosten. Nur der Drehpunkt bewegt sich; der Arm bleibt, wo er ist.
3. Testen Sie es: Drücken Sie ++r++ und bewegen Sie die Maus. Der Arm dreht sich um den Pfosten. Mit ++"Esc"++ brechen Sie ab.

<figure markdown="span">
  ![Das Gizmo am ausgewählten Arm: Verschiebepfeile, Drehring, Skalierquadrate und der Drehpunkt](../assets/media/light/assembly-gizmo.png){ width="600" }
</figure>

Der rote und der grüne Pfeil verschieben in x und y, der orange Ring dreht, die Quadrate an den Pfeilspitzen skalieren. ++m++, ++r++ und ++s++ verschieben, drehen und skalieren mit der Tastatur; zum Beispiel verschiebt ++m++ ++x++ ++3++ ++0++ ++"Eingabe"++ um 30 mm in x.

## 3. Der Baugruppe ihre Eingänge geben

1. Klicken Sie auf eine leere Stelle der Zeichenfläche, sodass keine Form ausgewählt ist. **Eigenschaften** zeigt jetzt die **Schnittstelle**.
2. Klicken Sie auf **Eingang hinzufügen**. Setzen Sie **Name** auf `angle`, **Einheit** auf `deg`, **Minimum** 0 und **Maximum** 90.
3. Klicken Sie noch einmal auf **Eingang hinzufügen**. Setzen Sie **Name** auf `open` und **Art** auf **Ein/Aus (bool)**.

<figure markdown="span">
  ![Die Schnittstelle in den Eigenschaften: die Eingänge angle (deg, 0 bis 90) und open (bool), angle ausgewählt](../assets/media/light/assembly-interface.png){ width="300" }
</figure>

Lehnt Circuit Simulator eine Änderung ab (ein Name, den es schon gibt, eine unbekannte Einheit, ein Minimum über dem Maximum), steht der Grund in der Statuszeile unter der Zeichenfläche.

## 4. Eine Beschriftung mit dem Winkel

1. **Einfügen › Text**: Zeichnen Sie den Text unter den Pfosten (der offene Arm steht darüber). Nennen Sie ihn `Label`.
2. Tippen Sie in **Eigenschaften › Text** den Text `{angle} °`. Sie können `angle` auch unter **Wert anzeigen** wählen.

Die Beschriftung zeigt nur die Zahl; schreiben Sie die Einheit deshalb in den Text. Um einen Text später zu ändern, wählen Sie ihn aus und drücken ++f2++ oder doppelklicken ihn, dann tippen Sie direkt auf der Zeichenfläche.

## 5. Den Signalfluss bauen

Das Panel **Signalfluss** unten zeigt links die Eingänge und rechts die Ausgänge und die gebundenen Formwerte.

1. Klicken Sie auf **+ Eingang angle** und **+ Eingang open**, um ihre Bausteine hinzuzufügen.
2. Setzen Sie einen Baustein **Bereich umrechnen**: Klicken Sie ihn in der Palette an, dann in den Signalfluss. Doppelklicken Sie jeden Parameter und setzen Sie **inMin** 0, **inMax** 90, **outMin** 0, **outMax** -90 und **unit** `deg`. Der Arm dreht nach oben, deshalb ist der Winkel negativ (y zeigt nach unten).
3. Ziehen Sie eine Verbindung vom Ausgang von **angle** in den Eingang von **Bereich umrechnen**.
4. Wählen Sie unter **Formeigenschaft oder Gelenk ansteuern:** `Arm` und **Drehung**. Ziehen Sie eine Verbindung vom Ausgang von **Bereich umrechnen** auf den Bindungsanschluss rechts.
5. Setzen Sie zwei Bausteine **Konstante** mit den Werten `#e11d48` (rot) und `#10b981` (grün) und einen Baustein **Auswahl**.
6. Verbinden Sie **open** mit **sel**, grün mit **a** und rot mit **b**.
7. Wählen Sie unter **Formeigenschaft oder Gelenk ansteuern:** `Lamp` und **Füllfarbe**. Ziehen Sie eine Verbindung vom Ausgang von **Auswahl** auf den Bindungsanschluss.

<figure markdown="span">
  ![Der Signalfluss der Schranke: angle über Bereich umrechnen zur Drehung von Arm, open über Auswahl (zwei Konstanten-Farben an a und b) zur Füllfarbe von Lamp](../assets/media/light/assembly-flow.png){ width="800" }
</figure>

Zeigen Sie in der Palette auf einen Baustein, um zu lesen, was er tut. Circuit Simulator lehnt eine Verbindung ab, deren Einheiten nicht passen oder die eine Schleife bildet. Nach jeder Änderung läuft der Signalfluss einmal mit den Standardwerten der Eingänge und zeigt die Werte an den Anschlüssen. Jede Änderung ist ein Rückgängig-Schritt.

## 6. Mit Simulieren testen

1. Klicken Sie auf **Start › Simulieren**. Neben der Zeichenfläche öffnet sich das Stimulus-Panel.
2. Bewegen Sie den Schieberegler **angle**: Der Arm dreht sich, und die Beschriftung zeigt den Winkel.
3. Haken Sie **open** an: Die Lampe wird grün.

<figure markdown="span">
  ![Simulieren: das Stimulus-Panel mit dem Regler angle auf 45 ° und open angehakt; der Arm ist halb offen, die Lampe grün](../assets/media/light/assembly-simulate.png){ width="800" }
</figure>

Während der Simulation lassen sich die Formen nicht bearbeiten, der **Signalfluss** aber schon. Simulieren ändert das Dokument nie. Klicken Sie noch einmal auf **Simulieren**, um aufzuhören.

## 7. Speichern und weitergeben

1. Wählen Sie **Datei › Speichern** und speichern Sie die Baugruppe als `Barrier.csasm`.
2. Zum Weitergeben klicken Sie auf **Start › In Bibliothek speichern...**, wählen eine Bibliothek und schreiben einen **Änderungshinweis**.

Die Baugruppe ist jetzt ein Bibliothekselement wie ein Bauteil: Sie hat eine Id, eine Revision und einen Verlauf, und der **Bibliotheksabgleich** bietet anderen ihre Aktualisierungen an (siehe [Eine Bibliothek mit der Klasse teilen](library-sharing.md)). Das Panel **Baugruppenbibliothek** zeigt die Baugruppen Ihrer Bibliotheken.

## Wenn etwas nicht klappt

| Anzeichen | Bedeutung | Was tun |
|---|---|---|
| Der Arm dreht sich um seine Mitte | Der Drehpunkt liegt noch in der Mitte des Arms. | `Arm` auswählen, **Drehpunkt** wählen und das Mittelquadrat an das linke Ende ziehen. |
| Der Arm dreht nach unten | **outMax** ist 90 statt -90. | **outMax** von **Bereich umrechnen** auf -90 setzen. |
| Eine Verbindung wird abgelehnt | Die Einheiten passen nicht, oder die Verbindung bildet eine Schleife. | Die Statuszeile unter der Zeichenfläche lesen. |
| Kein Gizmo, der Signalfluss zeigt einen Hinweis | Keine Lizenz mit der Funktion **Visualisierung**. | Ansehen und Simulieren gehen trotzdem. |

## Verwandte Seiten

- [Bibliotheken](libraries.md): Ihre eigenen Bibliotheken.
- [Eine Bibliothek mit der Klasse teilen](library-sharing.md): Bibliothekselemente und ihre Aktualisierungen ausgeben.
- [Mit mehreren Dokumenten arbeiten](several-documents.md): Projekte, Bauteile, Rahmen und Baugruppen in einem Fenster.
