---
title: "Wechselstrommessung, Leistung und Zeiger"
description: "Spannungen und Ströme in Wechselstromkreisen messen und Leistungs- und Zeigerwerte ablesen."
---

# Wechselstrommessung, Leistung und Zeiger

Im Gleichstromkreis ergibt Spannung mal Strom die Leistung. Im Wechselstromkreis ist es nicht ganz so einfach. Eine Spule oder ein Kondensator verschiebt den Strom gegenüber der Spannung. Ein Teil des Stroms pendelt dann nur hin und her und verrichtet keine Arbeit. Deshalb hat die Wechselstromleistung drei Werte:

- Die **Wirkleistung P** (W) verrichtet die Arbeit: Wärme, Licht, einen drehenden Motor.
- Die **Blindleistung Q** (var) pendelt zwischen der Quelle und den Spulen oder Kondensatoren. Eine Spule nimmt positive Blindleistung auf, ein Kondensator negative.
- Die **Scheinleistung S** (VA) ist Spannung mal Strom. Leitungen und Einspeisung müssen sie tragen.

Der **Leistungsfaktor cos φ** ist P geteilt durch S. Ein Widerstand hat cos φ = 1. Ein Motor hat meist weniger, zum Beispiel 0,8.

Circuit Simulator zeigt Wechselgrößen als Effektivwerte, so wie ein echtes Messgerät. Das Netz hat 50 Hz.

## Drei Wege zum Messwert

| Weg | Was Sie erhalten | Wann er passt |
|---|---|---|
| Ein Messgerät auf dem Blatt | Spannungsmesser, Strommesser, Leistungsmesser oder Multimeter zeigen ihren Messwert am Symbol | der Messwert gehört zur Schaltung, wie auf einem Prüfstand |
| Das Werkzeug **Messen** | die Spannung zwischen zwei Punkten, die Sie anklicken | eine schnelle Prüfung, wie mit zwei Messspitzen |
| Die Panels **Eigenschaften** und **Zeiger** | Live-Werte, P, Q, S und cos φ eines Bauteils sowie sein Zeigerdiagramm | um zu verstehen, was ein Bauteil tut |

Alle drei brauchen eine laufende Simulation.

## Messgeräte

Die Bibliotheksgruppe **Messgeräte** enthält vier Geräte, BMK P:

- **Spannungsmesser**: zeigt die Spannung von + nach −. Er hat innen 10 MΩ und belastet die Schaltung daher kaum.
- **Strommesser**: zeigt den Strom von + nach −. Schalten Sie ihn in Reihe, wie einen echten.
- **Leistungsmesser 1~**: Der Strompfad I+ nach I− liegt in Reihe, der Spannungspfad U+ nach U− parallel. Er zeigt die Wirkleistung P in W.
- **Multimeter**: Anschlüsse COM, V/Ω und A. Stellen Sie im Panel **Eigenschaften** die **Messart** ein: V Gleichspannung, V Wechselspannung, A, Widerstand Ω oder Durchgang. Die Messart lässt sich auch während der Simulation ändern.

Spannungs- und Strommesser zeigen den Gleichwert, solange nur Gleichspannung anliegt. Mit einem Wechselanteil zeigen sie den Effektivwert. Das Multimeter zeigt in V Gleichspannung nur den Gleichanteil, in V Wechselspannung nur den Wechselanteil.

!!! note "Widerstand und Durchgang"
    Wie ein echtes Gerät misst das Multimeter Widerstand und Durchgang nur in einer spannungsfreien Schaltung. Liegt an den Anschlüssen eine Spannung, zeigt es statt eines Werts einen Strich. Durchgang bedeutet weniger als 50 Ω. Über 40 MΩ zeigt es **OL**.

## Das Werkzeug Messen

1. Starten Sie die Simulation mit ++space++.
2. Wählen Sie **Simulation › Messen › Messen** oder drücken Sie ++p++.
3. Klicken Sie den Punkt für die rote Messspitze an: einen Anschluss oder eine Leitung.
4. Klicken Sie den Punkt für die schwarze Messspitze an.

Der Messwert erscheint neben der schwarzen Messspitze und in der Statusleiste, zum Beispiel *230 V AC*. Bei einer Mischspannung stehen beide Anteile da: der Gleichanteil und der Effektivwert des Wechselanteils. Für die nächste Messung klicken Sie wieder die rote Messspitze an. ++esc++ verwirft die rote Messspitze.

## Leistung im Panel Eigenschaften

Wählen Sie während der Simulation ein Bauteil aus. Das Panel **Eigenschaften** zeigt:

- **Live-Werte**: die Spannung an jedem Anschluss.
- **Leistung**: **Wirkleistung P**, **Blindleistung Q**, **Scheinleistung S** und **Leistungsfaktor cos φ**.

Die Gruppe **Leistung** erscheint bei Bauteilen, die Leistung aufnehmen oder abgeben, etwa Widerständen, Spulen, Kondensatoren, Motoren, Leuchten und Quellen. Kontakte, Klemmen und Schutzgeräte haben keine.

<figure markdown="span">
  ![Das Beispiel Wechselstrommessung mit Messgeräten und den Leistungswerten eines Bauteils im Panel Eigenschaften](../assets/media/light/ac-measurement.png){ width="600" }
</figure>

Um einen Wert über die Zeit zu verfolgen, klicken Sie das Bauteil während der Simulation mit der rechten Maustaste an und wählen Sie **Zum Oszilloskop hinzufügen**. Mehr dazu unter [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md).

## Das Panel Zeiger

Ein Zeiger ist ein Pfeil für eine Wechselgröße. Seine Länge ist der Effektivwert, sein Winkel die Phasenverschiebung. Bei einem Widerstand zeigen Spannung und Strom in dieselbe Richtung. Bei einer Spule eilt der Strom der Spannung um bis zu 90° nach, bei einem Kondensator eilt er vor.

1. Starten Sie die Simulation.
2. Wählen Sie **Simulation › Messen › Zeiger**. Das Panel **Zeiger** öffnet sich.
3. Wählen Sie ein Bauteil oder eine Leitung aus.

Das Panel zeichnet die Spannungen gegen den Bezug (0 V) und die Ströme des ausgewählten Bauteils. Eine Tabelle darunter listet jeden Zeiger mit Betrag und Winkel. Führt das Bauteil keine Wechselgrößen, sagt das Panel das.

<figure markdown="span">
  ![Das Panel Zeiger mit den Zeigern des Motors M1](../assets/media/light/phasors.png){ width="600" }
</figure>

Um das Diagramm als Bild zu speichern, klicken Sie im Panel **Zeiger** auf **Zeiger exportieren**. Sie können es als SVG oder PNG speichern. Die Schaltfläche gibt es nur im Panel, nicht im Menüband.

## Im Beispiel ausprobieren

Das Beispiel hat eine 230-V-Einspeisung mit dem Leitungsschutzschalter F1. Der Strommesser P1 und der Leistungsmesser P2 messen Gesamtstrom und Gesamtleistung, der Spannungsmesser P3 die Netzspannung. Vier Schalter schalten je einen Zweig zu.

1. Wählen Sie **Datei › Beispiel öffnen › Elektrik › Wechselstrommessung**.
2. Drücken Sie ++space++, um die Simulation zu starten.
3. Klicken Sie **F1** an, um die Einspeisung einzuschalten. P3 zeigt 230 V.
4. Klicken Sie **S1** an. Der Widerstand R1 und der Stellwiderstand R2 ziehen etwa 1,53 A. P2 zeigt etwa 353 W: Bei einem Widerstand ist P gleich U × I.
5. Klicken Sie **S2** an. Die Spule R3 bringt Blindleistung dazu (etwa 168 var). Der Strom an P1 steigt, die Leistung an P2 aber nur wenig.
6. Klicken Sie **S3** an. Der Kondensator C1 bringt etwa −166 var. Er hebt den größten Teil der Blindleistung der Spule auf, und der Gesamtstrom an P1 sinkt wieder. So funktioniert eine Blindleistungskompensation.
7. Klicken Sie **S4** an. Der Motor M1 läuft an. Wählen Sie ihn aus: Das Panel **Eigenschaften** zeigt etwa 48 W bei cos φ 0,8, und P5 misst seinen Strom von etwa 0,26 A.
8. Zeigen Sie auf den Stellwiderstand R2 und drehen Sie das Mausrad. Damit verschieben Sie seinen Schleifer und ändern seinen Widerstand. Beobachten Sie, wie sich P1 und P2 ändern.
9. Wählen Sie M1 aus und öffnen Sie das Panel **Zeiger**. Dort sehen Sie, wie sein Strom der Spannung nacheilt.

## Verwandte Seiten

- [Schutzgeräte](protection-devices.md): der Leitungsschutzschalter F1.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): Werte über die Zeit.
- [Signale und Messwerte](../reference/signals-and-measurements.md): die Signalnamen der Messgeräte.
- [Elektrische Bauteile](parts.md): die Messgeräte und passiven Bauelemente der Bibliothek.
