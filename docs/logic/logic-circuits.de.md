---
title: "Logikschaltungen"
description: "Logikschaltungen aus Logikbauteilen aufbauen und ihre Werte an den Leitungsfarben ablesen."
---

# Logikschaltungen

Eine Logikschaltung arbeitet mit Signalen, die 1 oder 0 sind. Gatter verknüpfen diese Signale. Schalter und Taster setzen sie, Anzeigen zeigen sie an. Auf dieser Seite bauen Sie eine Logikschaltung auf und beobachten ihre Werte im Betrieb.

<figure markdown="span">
  ![Ein UND-Gatter auf einem Logik-Blatt mit zwei Logikschaltern und einer Logikanzeige](../assets/media/light/logic-and-gate.png){ width="600" }
</figure>

## Logik-Blätter

Logikbauteile gehören auf ein Logik-Blatt, Elektrikbauteile auf ein Elektrik-Blatt. Der Domänen-Chip links im Menüband zeigt, welche Art von Blatt gerade aktiv ist.

Für ein neues Logik-Blatt klicken Sie mit der rechten Maustaste in das Panel **Seiten** und wählen **Neues Blatt › Logik**. Das neue Blatt öffnet sich in einem eigenen Tab.

Der **Bauteilbrowser** zeigt nur die Bauteile der Domäne des aktiven Blatts. Auf einem Logik-Blatt sehen Sie die Bibliothek **Logik-Grundlagen**.

<figure markdown="span">
  ![Der Bauteilbrowser mit den Logikbauteilen: Schnittstellen, Funktionsbausteine, Gatter, Bedienen und Anzeigen](../assets/media/light/logic-component-browser.png){ width="400" }
</figure>

## Gatter

Ein Gatter hat links seine Eingänge (IN1, IN2, ...) und rechts seinen Ausgang OUT.

| Gatter | OUT ist 1, wenn ... | Eingänge |
|---|---|---|
| UND | alle Eingänge 1 sind | 2 bis 8 |
| ODER | mindestens ein Eingang 1 ist | 2 bis 8 |
| NAND | nicht alle Eingänge 1 sind | 2 bis 8 |
| NOR | kein Eingang 1 ist | 2 bis 8 |
| Exklusiv-ODER (=1) | genau einer der beiden Eingänge 1 ist | 2 |
| NICHT | der Eingang 0 ist | 1 |

Ein offener Eingang von UND, ODER, NAND oder NOR gilt als 0. Ist der Eingang von NICHT offen, ist der Ausgang 1.

### Mehr oder weniger Eingänge

UND, ODER, NAND und NOR können 2 bis 8 Eingänge haben. Markieren Sie das Gatter. Dann:

- drücken Sie ++"+"++ (**Kontakt oder Eingang hinzufügen**) für einen Eingang mehr, oder
- drücken Sie ++"-"++ (**Kontakt oder Eingang entfernen**) für einen weniger, oder
- tragen Sie die Anzahl im Feld **Eingänge** im Panel **Eigenschaften** ein.

## Bedien- und Anzeigebauteile

Mit diesen Bauteilen geben Sie Werte vor und sehen Ergebnisse.

| Bauteil | Was es tut |
|---|---|
| **Logikschalter** | Jeder Klick während der Simulation schaltet ihn zwischen 0 und 1 um. **Anfangszustand ein** legt seinen Wert beim Start fest. |
| **Logiktaster** | Er ist nur 1, solange Sie die Maustaste auf ihm gedrückt halten. |
| **Konstante** | Ein fester Wert. **Wert** lässt sich auch während der Simulation ändern. |
| **Taktgeber** | Wechselt von selbst zwischen 1 und 0, mit **Periodendauer** und **Tastgrad**. |
| **Logikanzeige** | Eine Leuchte für ein Bit. Sie leuchtet, wenn ihr Eingang 1 ist. Unter **Farbe** wählen Sie Rot, Grün, Gelb, Weiß, Blau oder Orange. |
| **Zahlenanzeige** | Zeigt eine Ganzzahl oder eine Gleitkommazahl. |

Alle Bauteile mit ihren Anschlüssen finden Sie unter [Logikbauteile](parts.md).

## Werte ablesen

Während die Simulation läuft, zeigt jede Logikleitung ihren Wert als Farbe: Grün für 1, Blau für 0. Leitungen mit einer Zahl sind gestrichelt und tragen eine Wertmarke.

Was die Farben bedeuten, zeigt die Legende: **Simulation › Einblendungen › Legende**. Die Legende erscheint, solange die Simulation läuft.

X (bernsteinfarben) und Z (grau, gestrichelt) bedeuten, dass der Wert keine saubere 0 oder 1 ist. Mehr dazu unter [Logiksignale und Werte](signals-and-values.md).

## Beispiel: die Logikgatter

Dieses Beispiel zeigt alle sechs Gatter nebeneinander. Jedes Gatter bekommt dieselben zwei Eingänge. So können Sie die Ergebnisse direkt vergleichen.

1. Wählen Sie **Datei › Beispiel öffnen › Logik › Logikgatter**.
2. Starten Sie die Simulation: **Simulation › Simulation starten** (++space++).
3. Sehen Sie sich die Anzeigen an. Bei S1 = 0 und S2 = 0 leuchten P3 (NAND), P4 (NOR) und P6 (NICHT von S1).
4. Klicken Sie auf S1. Jetzt leuchten P2 (ODER), P3 (NAND) und P5 (Exklusiv-ODER).

    <figure markdown="span">
      ![Das Beispiel Logikgatter im dunklen Design mit S1 = 1 und S2 = 0: P2, P3 und P5 leuchten; neben den Gattern die Wahrheitstabelle, unten rechts die Legende](../assets/media/light/logic-dark-legend.png){ width="700" }
    </figure>

5. Klicken Sie zusätzlich auf S2. Jetzt leuchten P1 (UND) und P2 (ODER).
6. Klicken Sie noch einmal auf S1, sodass nur S2 auf 1 steht. Vergleichen Sie die Anzeigen mit der Tabelle oben.

K1 bis K6 sind die Gatter UND, ODER, NAND, NOR, Exklusiv-ODER und NICHT. P1 bis P6 zeigen ihre Ausgänge.

## Beispiel: ein Schütz, von der Logik gesteuert

In einer echten Anlage entscheidet die Logik, wann ein Schütz schalten darf. Dieses Beispiel startet einen Drehstrommotor über die Logik.

1. Wählen Sie **Datei › Beispiel öffnen › Logik › Logikgesteuertes Schütz**.
2. Starten Sie die Simulation.
3. Klicken Sie auf den Motorschutzschalter Q0, um ihn einzuschalten. Er ist beim Start ausgeschaltet.
4. Drücken Sie den Einschalttaster S1. Das Schütz Q1 zieht an, der Motor M1 läuft. Q1 bleibt an, auch wenn Sie S1 loslassen.
5. Warten Sie. Die Leuchte P1 geht 2 Sekunden später an. Ein Einschaltverzögerungsglied (TON) mit 2 s Vorgabezeit verzögert sie.
6. Drücken Sie den Ausschalttaster S2. Q1 fällt ab, M1 bleibt stehen und P1 geht aus.
7. Drücken Sie S1 und S2 gleichzeitig. Q1 bleibt aus. Der Speicher ist ein RS-Baustein, und beim RS-Baustein gewinnt das Rücksetzen.

Das Zeitglied und den RS-Baustein erklärt die Seite [IEC-Funktionsbausteine](iec-function-blocks.md). Wie die Logik das Schütz erreicht, steht unter [Logik an den Steuerstromkreis anbinden](connecting-logic.md).

## Verwandte Seiten

- [Logiksignale und Werte](signals-and-values.md): 0, 1, X, Z und Zahlen.
- [IEC-Funktionsbausteine](iec-function-blocks.md): Zeitglieder, Zähler, Speicher und Flankenerkennung.
- [Logikbauteile](parts.md): alle Logikbauteile mit ihren Anschlüssen.
- [Logik an den Steuerstromkreis anbinden](connecting-logic.md): Schnittstellenpaare zwischen Logik- und Elektrikbauteilen.
