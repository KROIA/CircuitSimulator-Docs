---
title: "IEC-Funktionsbausteine"
description: "IEC-Funktionsbausteine wie Zeitglieder, Zähler und Flankenerkennung in einer Logikschaltung einsetzen."
---

# IEC-Funktionsbausteine

Ein Funktionsbaustein ist ein kleines, fertiges Programm mit Eingängen und Ausgängen. Die Norm IEC 61131-3 legt die gängigen fest: Zeitglieder, Zähler, Flipflops und Flankenerkennung. Jede SPS hat sie. In Circuit Simulator sind sie Logikbauteile. So können Sie sie auf einem Logik-Blatt ausprobieren, bevor Sie eine SPS programmieren.

Die Funktionsbausteine finden Sie im **Bauteilbrowser**, Bibliothek **Logik-Grundlagen**, Gruppe **Funktionsbausteine**. Jeder Baustein bekommt das BMK K.

<figure markdown="span">
  ![Der Bauteilbrowser mit geöffneter Gruppe Funktionsbausteine: TON, TOF, TP, CTU, CTD, SR, RS, R_TRIG, F_TRIG und die Vergleichsbausteine](../assets/media/light/logic-function-blocks.png){ width="300" }
</figure>

## Zeitglieder: TON, TOF, TP

Ein Zeitglied verzögert ein Signal oder erzeugt einen Impuls fester Länge. Alle drei haben den Eingang IN, den Ausgang Q und den Ausgang ET (abgelaufene Zeit, ein Real-Wert in Sekunden).

| Baustein | Was Q tut |
|---|---|
| **TON Einschaltverzögerung** | Q wird 1, wenn IN die Zeit PT lang 1 war. Q geht mit IN auf 0 zurück. ET zählt bis PT. |
| **TOF Ausschaltverzögerung** | Q ist 1, solange IN 1 ist. Q geht auf 0, wenn IN die Zeit PT lang 0 war. ET ist die Zeit seit dem Abfallen von IN. |
| **TP Impuls** | Eine steigende Flanke an IN macht Q für genau PT zu 1. Flanken während des Impulses zählen nicht. ET zählt während des Impulses und bleibt dann auf PT, bis IN 0 ist. |

Der Parameter **Vorgabezeit PT** legt die Zeit fest, ab Werk 5 s. Sie können ihn auch während der Simulation ändern. Die Zeit wird in ganzen Simulationsschritten gezählt. Ein X an IN gilt als 0.

Welches Zeitglied wofür:

- **TON**: Etwas darf erst nach einer Wartezeit geschehen, zum Beispiel das Umschalten von Stern auf Dreieck.
- **TOF**: Etwas soll nachlaufen, zum Beispiel ein Lüfter, nachdem die Heizung ausgeschaltet hat.
- **TP**: Ein kurzer Tastendruck soll ein Signal fester Länge ergeben.

## Zähler: CTU, CTD

Ein Zähler zählt steigende Flanken. Sein Zählwert CV ist ein Int.

| Baustein | Eingänge | Was er tut |
|---|---|---|
| **CTU Vorwärtszähler** | CU, R | Jede steigende Flanke an CU erhöht CV um 1. R setzt CV auf 0 und hat Vorrang vor CU. Q ist 1, solange CV ≥ PV. |
| **CTD Rückwärtszähler** | CD, LD | Jede steigende Flanke an CD verringert CV um 1. LD lädt PV in CV und hat Vorrang vor CD. Q ist 1, solange CV ≤ 0, also auch beim Start. |

Der Parameter **Vorgabewert PV** legt das Ziel fest, ab Werk 5. Auch er lässt sich während der Simulation ändern.

Ein Zähler zählt Flanken, keine Zeit. Ein Schalter, der geschlossen bleibt, zählt nur einmal.

## Flipflops: SR, RS

Ein Flipflop speichert ein Bit. Es merkt sich einen kurzen Tastendruck, wie eine Selbsthaltung mit einem Schütz.

| Baustein | Eingänge | Wenn beide Eingänge 1 sind |
|---|---|---|
| **SR Flipflop (setzdominant)** | S1 setzt, R setzt zurück | Q1 ist 1: Setzen gewinnt |
| **RS Flipflop (rücksetzdominant)** | S setzt, R1 setzt zurück | Q1 ist 0: Rücksetzen gewinnt |

Die 1 im Anschlussnamen zeigt, welcher Eingang gewinnt. **Anfangszustand Q1** legt Q1 beim Start fest. Ein X an einem Eingang gilt als 0.

Für eine Start-Stopp-Schaltung nehmen Sie das RS-Flipflop. Dann gewinnt immer der Stopp, wie in einem sicheren Steuerstromkreis.

## Flankenerkennung: R_TRIG, F_TRIG

Eine Flankenerkennung gibt für genau einen Simulationsschritt eine 1 aus.

- **R_TRIG steigende Flanke**: Q ist einen Schritt lang 1, wenn CLK von 0 auf 1 wechselt.
- **F_TRIG fallende Flanke**: Q ist einen Schritt lang 1, wenn CLK von 1 auf 0 wechselt.

Ist CLK beim Start schon 1, zählt das als steigende Flanke.

## Vergleichsbausteine

Vergleichsbausteine vergleichen IN1 mit IN2. OUT ist ein Bit.

| Baustein | OUT ist 1, solange |
|---|---|
| **EQ** | IN1 = IN2 |
| **NE** | IN1 ≠ IN2 |
| **GT** | IN1 > IN2 |
| **GE** | IN1 ≥ IN2 |
| **LT** | IN1 < IN2 |
| **LE** | IN1 ≤ IN2 |

Jeden Baustein gibt es für Ganzzahlen und für Gleitkommazahlen, zum Beispiel **LT kleiner als (Ganzzahl)** und **LT kleiner als (Gleitkomma)**. EQ und NE für Gleitkommazahlen haben eine **Toleranz**: Eine Differenz bis zur Toleranz gilt als gleich. Ein X an einem Eingang ergibt X an OUT.

## Rechenbausteine

Rechenbausteine berechnen OUT aus IN1 und IN2.

| Baustein | OUT |
|---|---|
| **ADD** | IN1 + IN2 |
| **SUB** | IN1 − IN2 |
| **MUL** | IN1 × IN2 |
| **DIV** | IN1 ÷ IN2 |

Jeden gibt es für Ganzzahlen und für Gleitkommazahlen. Ganzzahlen laufen wie in einer SPS bei 32 Bit über. DIV für Ganzzahlen schneidet die Nachkommastellen in Richtung null ab: 7 ÷ 2 = 3, −7 ÷ 2 = −3.

Eine Division durch null ergibt X an OUT, und das Panel **Meldungen** meldet:
*Division durch null: … / 0. Der Ausgang des DIV-Bausteins ist undefiniert (X), solange der Divisor 0 ist.*
Auch ein Gleitkomma-Ergebnis, das keine endliche Zahl ist, ergibt X. Ein X an einem Eingang ergibt X an OUT.

## Typwandlung

| Baustein | Was er tut |
|---|---|
| **BOOL_TO_INT Bit in Ganzzahl** | Gibt das Bit als Int 1 oder 0 aus. |
| **INT_TO_REAL Ganzzahl in Gleitkomma** | Gibt den Int als Real aus. |
| **REAL_TO_INT Gleitkomma in Ganzzahl** | Rundet auf die nächste Ganzzahl. Hälften werden von null weg gerundet: 2,5 ergibt 3, −2,5 ergibt −3. Ein Wert außerhalb des 32-Bit-Bereichs ergibt X. |

## Bausteine nur in der SPS

Ein SPS-Programm kennt einige Bausteine mehr: **CTUD** (Vor-/Rückwärtszähler), **MOVE**, **SCALE_X**, **NORM_X** und **LIMIT**. Sie stehen in der Bibliothek **SPS-Grundlagen** und arbeiten nur in einem SPS-Programm. Siehe [SPS](../plc/index.md).

## Die Beispiele ausprobieren

### Zähler

1. Wählen Sie **Datei › Beispiel öffnen › Logik › Zähler**.
2. Starten Sie die Simulation.
3. Klicken Sie fünfmal auf den Positionsschalter B1. Der Vorwärtszähler K3 zählt jeden Klick. Bei CV = 5 leuchtet die Leuchte P1.
4. Klicken Sie noch einmal auf B1. CV zählt weiter auf 6. P1 bleibt an, denn CV ≥ PV.
5. Drücken Sie S1. CV geht auf 0 zurück, P1 geht aus.

### Stern-Dreieck mit Logik-Zeitgliedern

1. Wählen Sie **Datei › Beispiel öffnen › Logik › Stern-Dreieck mit Logik-Zeitgliedern**.
2. Starten Sie die Simulation und klicken Sie auf den Motorschutzschalter Q0, um ihn einzuschalten.
3. Drücken Sie S1. Der Motor läuft in Stern an. Das RS-Flipflop K7 hält den Betrieb.
4. Nach 3 s schaltet die Einschaltverzögerung K8 um: Das Sternschütz K2 fällt ab, danach zieht das Dreieckschütz K3 an.
5. Drücken Sie S0. Alles schaltet ab.

### Ampel

Dieses Beispiel nutzt alle drei Zeitglieder und zeigt ihr ET im Oszilloskop.

1. Wählen Sie **Datei › Beispiel öffnen › Logik › Ampel**.
2. Starten Sie die Simulation und schalten Sie S1 ein. S1 gibt den Taktgeber G1 mit 10 s Periodendauer frei.
3. Beobachten Sie die Leuchten: 4 s Rot, dann 1 s Rot und Gelb, 3 s Grün, 2 s Gelb, dann wieder Rot.

Die Einschaltverzögerung K3 (4 s) schaltet am Ende der Rotphase Gelb dazu. Der Impuls K4 gibt 3 s Grün. Die Einschaltverzögerung K5 (3 s) schaltet danach Gelb ein.

<figure markdown="span">
  ![Das Beispiel Ampel im Betrieb: Das Oszilloskop zeigt G1.OUT, die Leuchten P1 bis P3 und die abgelaufenen Zeiten K3.ET, K4.ET und K5.ET](../assets/media/light/logic-traffic-scope.png){ width="700" }
</figure>

## Verwandte Seiten

- [Logikschaltungen](logic-circuits.md): Gatter, Schalter und Anzeigen.
- [Logiksignale und Werte](signals-and-values.md): Bits, Ganzzahlen, Gleitkommazahlen, X und Z.
- [Logikbauteile](parts.md): alle Logikbauteile mit ihren Anschlüssen.
- [SPS](../plc/index.md): dieselben Bausteine in einem SPS-Programm.
