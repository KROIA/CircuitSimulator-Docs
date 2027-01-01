---
title: "Stern-Dreieck-Anlauf"
description: "Eine Stern-Dreieck-Schaltung mit Zeitrelais aufbauen, starten und die Umschaltung im Zeitdiagramm verfolgen."
---

# Stern-Dreieck-Anlauf

Ein Drehstrommotor, den Sie direkt ans Netz schalten, zieht beim Anlaufen einen sehr hohen Strom. Der Stern-Dreieck-Anlauf verringert ihn. Der Motor läuft in **Stern** an: Jede Wicklung erhält nur die Strangspannung, 230 V statt 400 V, und der Motor zieht ein Drittel des Stroms, den er in Dreieck ziehen würde. Nach einigen Sekunden, wenn der Motor hochgelaufen ist, schaltet die Steuerung auf **Dreieck** um. Dort läuft er mit voller Leistung.

Diese Seite führt Sie durch das mitgelieferte Beispiel **Stern-Dreieck**. Das dauert etwa zehn Minuten.

<figure markdown="span">
  ![Das Stern-Dreieck-Beispiel, während der Motor in Dreieck läuft; die Leitungen sind nach Potenzial eingefärbt](../assets/media/light/stardelta-delta.png){ width="600" }
</figure>

## Bevor Sie beginnen

Sie sollten wissen, was Schliesser und Öffner, Spulen, Selbsthaltung und Verriegelung sind. Siehe [Grundlagen der Steuerstromkreise](control-circuits.md).

## Die Betriebsmittel

| BMK | Bauteil | Aufgabe |
|---|---|---|
| Q0 | Motorschutzschalter 3-polig | schaltet den Motorstromkreis ein und schützt den Motor; sein Hilfskontakt 13-14 ist platziert |
| S1 | Taster Schliesser | Ein |
| S0 | Taster Öffner | Aus |
| K1 | Schütz- / Relaisspule mit Hauptkontakten | Netzschütz; hält sich mit dem eigenen Schliesser selbst |
| K2 | Schütz- / Relaisspule mit Hauptkontakten | Sternschütz: verbindet die Enden der drei Wicklungen |
| K3 | Schütz- / Relaisspule mit Hauptkontakten | Dreieckschütz: verbindet jede Wicklung mit dem nächsten Außenleiter |
| T1 | Zeitrelais anzugsverzögert | schaltet nach seiner Verzögerungszeit von 3 s von Stern auf Dreieck um |
| M1 | Motor 3~ Y/Δ (6 Klemmen) | der Motor, mit halber Bemessungslast |

Der Steuerstromkreis arbeitet mit 24 V DC.

## So arbeitet der Steuerstromkreis

- K1 hält sich selbst, wie in der [Selbsthaltung](control-circuits.md#selbsthaltung).
- Die Spule von K2 liegt hinter einem Öffner von T1 und einem Öffner von K3.
- Die Spule von K3 liegt hinter einem Schliesser von T1 und einem Öffner von K2.

K2 und K3 verriegeln sich also gegenseitig: Der Öffner des einen hält das andere aus. Stern- und Dreieckschütz sind nie gleichzeitig an. Wären sie es, schlössen sie das Netz kurz.

## Starten

1. Wählen Sie **Datei › Beispiel öffnen › Elektrik › Stern-Dreieck**.
2. Drücken Sie die ++space++, um die Simulation zu starten.
3. Klicken Sie auf **Q0**, um ihn einzuschalten. Wie jeder Schutzschalter ist er zu Beginn aus.
4. Klicken Sie auf den Ein-Taster **S1**. K1 und K2 ziehen an, M1 läuft in Stern. T1 beginnt seine Verzögerung.

    <figure markdown="span">
      ![Das Beispiel läuft in Stern, daneben der Szenen-Tab Line](../assets/media/light/stardelta-star.png){ width="600" }
    </figure>

5. Nach 3 s schaltet T1. Sein Öffner lässt K2 abfallen. Der Öffner von K2 schließt wieder und lässt zusammen mit dem Schliesser von T1 K3 anziehen. M1 läuft jetzt in Dreieck.
6. Klicken Sie auf den Aus-Taster **S0**. K1 und K3 fallen ab, der Motor bleibt stehen. Q0 bleibt eingeschaltet.
7. Drücken Sie noch einmal die ++space++, um die Simulation zu beenden.

Das Beispiel hat außerdem einen Szenen-Tab, **Line**: Dort treibt die Drehzahl des Motors ein Förderband an.

## Die Umschaltung verfolgen

1. Starten Sie die Simulation und schalten Sie Q0 ein.
2. Klicken Sie mit der rechten Maustaste auf K2 und fügen Sie seinen Zustand mit **Zum Oszilloskop hinzufügen** hinzu. Machen Sie dasselbe mit K3.
3. Klicken Sie auf S1 und warten Sie, bis der Motor in Dreieck läuft.
4. Das **Oszilloskop** zeigt, wie K2 ausschaltet und K3 einen Augenblick später einschaltet. Die Lücke dazwischen ist die Verriegelung bei der Arbeit.

Mehr zum Oszilloskop unter [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md).

## Zum Ausprobieren

- **Die Verzögerung ändern.** Beenden Sie die Simulation, wählen Sie T1 aus und ändern Sie im Panel **Eigenschaften** die **Verzögerungszeit**. Bei einer kurzen Zeit schaltet die Steuerung auf Dreieck, bevor der Motor hochgelaufen ist.
- **Den Strom beobachten.** Wählen Sie M1 aus, während die Simulation läuft. Das Panel **Eigenschaften** zeigt seine Live-Werte und seine Leistung. Vergleichen Sie den Strom in Stern und in Dreieck.

## Verwandte Seiten

- [Schutzgeräte](protection-devices.md): Motorschutzschalter und Motorschutzrelais.
- [Stern-Dreieck mit SPS](../plc/star-delta-on-a-plc.md): derselbe Anlauf mit einem SPS-Programm statt eines Zeitrelais.
- [Logikbauteile](../logic/parts.md): Das Beispiel **Stern-Dreieck mit Logik-Zeitgliedern** macht dasselbe mit Logikbausteinen.
