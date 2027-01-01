---
title: "Logikbauteile"
description: "Alle Logikbauteile mit ihren Eingängen, Ausgängen und Parametern."
---

# Logikbauteile

Alle Logikbauteile stehen in der Bibliothek **Logik-Grundlagen**. Auf einem Logik-Blatt zeigt der **Bauteilbrowser** sie in Gruppen: Schnittstellen, Funktionsbausteine, Gatter sowie Bedienen und Anzeigen. Die Gruppe Blöcke enthält die Ports für eigene Blöcke. Den vollständigen Text zu einem Bauteil sehen Sie, wenn Sie im Bauteilbrowser mit der rechten Maustaste darauf klicken und **Über dieses Bauteil...** wählen.

Eingänge liegen links am Symbol, Ausgänge rechts. Ein Anschluss ohne Typangabe führt ein Bit.

## Schnittstellen

Ein Schnittstellenpaar hat eine Elektrikseite auf einem Elektrik-Blatt und eine Logikseite auf einem Logik-Blatt. Es bringt ein Signal aus dem Stromkreis in die Logik oder zurück. BMK K. Siehe [Logik an den Steuerstromkreis anbinden](connecting-logic.md).

| Bauteil | Elektrische Anschlüsse | Logikanschluss | Zweck |
|---|---|---|---|
| **Digitaleingang 24 V DC** | I, M | OUT | OUT ist 1 ab 15 V zwischen I und M, 0 bei 5 V oder weniger. Dazwischen behält er seinen Zustand. Er nimmt etwa 7 mA auf (3,3 kΩ). |
| **Digitalausgang 24 V DC** | L+, Q, M | IN | Schaltet L+ auf Q durch, solange IN 1 ist, einen Schritt später. Fließt 10 ms lang mehr als sein Bemessungsstrom, schaltet er ab und meldet eine Überlast, bis IN 0 ist. |
| **Relaisausgang** | 11, 14 | IN | Ein Relaiskontakt 11-14, geschlossen, solange IN 1 ist, mit Anzugs- und Abfallverzögerung. |
| **Analogeingang 0–10 V** | U, M | OUT (Real) | Wandelt 0 bis 10 V in eine Zahl. **Wert bei 0 V** und **Wert bei 10 V** legen die Skalierung fest. |
| **Analogausgang 0–10 V** | U, M | IN (Real) | Wandelt eine Zahl in 0 bis 10 V, einen Schritt später. **Wert bei 0 V** und **Wert bei 10 V** legen die Skalierung fest. |

## Funktionsbausteine

Die Bausteine nach IEC 61131-3. BMK K. Die Seite [IEC-Funktionsbausteine](iec-function-blocks.md) erklärt jeden einzeln.

| Bauteil | Eingänge | Ausgänge | Zweck |
|---|---|---|---|
| **TON Einschaltverzögerung** | IN | Q, ET (Real) | Q folgt IN nach der Zeit PT. |
| **TOF Ausschaltverzögerung** | IN | Q, ET (Real) | Q bleibt nach dem Abfallen von IN noch PT lang 1. |
| **TP Impuls** | IN | Q, ET (Real) | Eine steigende Flanke an IN ergibt einen Impuls der Länge PT. |
| **CTU Vorwärtszähler** | CU, R | Q, CV (Int) | Zählt steigende Flanken aufwärts. Q bei CV ≥ PV. |
| **CTD Rückwärtszähler** | CD, LD | Q, CV (Int) | Zählt steigende Flanken von PV abwärts. Q bei CV ≤ 0. |
| **SR Flipflop (setzdominant)** | S1, R | Q1 | Speichert ein Bit. Setzen gewinnt. |
| **RS Flipflop (rücksetzdominant)** | S, R1 | Q1 | Speichert ein Bit. Rücksetzen gewinnt. |
| **R_TRIG steigende Flanke** | CLK | Q | Einen Schritt lang 1 bei einer steigenden Flanke. |
| **F_TRIG fallende Flanke** | CLK | Q | Einen Schritt lang 1 bei einer fallenden Flanke. |
| **EQ gleich**, **NE ungleich** | IN1, IN2 | OUT | Vergleich auf gleich oder ungleich. |
| **GT größer als**, **GE größer oder gleich** | IN1, IN2 | OUT | Vergleich auf größer. |
| **LT kleiner als**, **LE kleiner oder gleich** | IN1, IN2 | OUT | Vergleich auf kleiner. |
| **ADD Addition**, **SUB Subtraktion** | IN1, IN2 | OUT | Addieren oder subtrahieren. |
| **MUL Multiplikation**, **DIV Division** | IN1, IN2 | OUT | Multiplizieren oder dividieren. |
| **BOOL_TO_INT Bit in Ganzzahl** | IN | OUT (Int) | Ein Bit als 1 oder 0. |
| **INT_TO_REAL Ganzzahl in Gleitkomma** | IN (Int) | OUT (Real) | Ein Int als Real. |
| **REAL_TO_INT Gleitkomma in Ganzzahl** | IN (Real) | OUT (Int) | Ein Real, auf einen Int gerundet. |

Jeden Vergleichs- und Rechenbaustein gibt es zweimal: **(Ganzzahl)** mit Int-Anschlüssen und **(Gleitkomma)** mit Real-Anschlüssen.

## Gatter

BMK K. Die Seite [Logikschaltungen](logic-circuits.md) erklärt die Gatter.

| Bauteil | Eingänge | Ausgang | Zweck |
|---|---|---|---|
| **UND** | IN1 … IN8 (2 bis 8) | OUT | 1, wenn alle Eingänge 1 sind. |
| **ODER** | IN1 … IN8 (2 bis 8) | OUT | 1, wenn ein Eingang 1 ist. |
| **NAND** | IN1 … IN8 (2 bis 8) | OUT | 0, wenn alle Eingänge 1 sind. |
| **NOR** | IN1 … IN8 (2 bis 8) | OUT | 0, wenn ein Eingang 1 ist. |
| **Exklusiv-ODER** | IN1, IN2 | OUT | 1, wenn genau ein Eingang 1 ist. |
| **NICHT** | IN | OUT | Kehrt den Eingang um. |

## Bedienen und Anzeigen

| Bauteil | BMK | Anschlüsse | Zweck |
|---|---|---|---|
| **Logikschalter** | S | OUT | Ein Schalter, den Sie per Klick ein- und ausschalten. **Anfangszustand ein** legt seinen Startwert fest. |
| **Logiktaster** | S | OUT | Ein Taster, 1, solange Sie ihn halten. |
| **Konstante** | – | OUT | Ein festes Bit. Ein **Wert** ungleich 0 ergibt 1. |
| **Konstante (Ganzzahl)** | – | OUT (Int) | Eine feste ganze Zahl. |
| **Konstante (Gleitkomma)** | – | OUT (Real) | Eine feste Zahl mit Nachkommastellen. |
| **Taktgeber** | G | OUT | Ein Rechtecksignal mit **Periodendauer** und **Tastgrad**. |
| **Taktgeber mit Freigabe** | G | EN → OUT | Ein Taktgeber, der nur läuft, solange EN 1 ist. Bei EN = 0 ist der Ausgang 0; die nächste Freigabe beginnt eine neue Periode. |
| **Logikanzeige** | P | IN | Eine Leuchte, die bei 1 leuchtet, in der gewählten **Farbe**. |
| **Zahlenanzeige** | P | IN (Int) | Zeigt eine Ganzzahl, mit **Nachkommastellen** und **Einheit**. |
| **Zahlenanzeige (Gleitkomma)** | P | IN (Real) | Zeigt eine Gleitkommazahl, mit **Nachkommastellen** und **Einheit**. |
| **Inkrementalgeber** | B | A, B, COUNT (Int) | Wandelt den **Wellenwinkel** der Encoderscheibe einer Szene in die Impulse A und B und einen Zählwert. **Impulse pro Umdrehung**, ab Werk 10. |
| **Lichtschranke (Logik)** | B | OUT | Eine Lichtschranke als Logikeingang. Verknüpfen Sie ihre Aktion **Strahl unterbrochen** mit einer Lichtschranke in einer Szene. **Schaltfunktion** (dunkel- oder hellschaltend), **Einschaltverzögerung**, **Ausschaltverzögerung**. |

## Blöcke

| Bauteil | BMK | Zweck |
|---|---|---|
| **Eingangsport** | – | Ein Eingang eines Blocks: ein Anschluss links am Blocksymbol. |
| **Ausgangsport** | – | Ein Ausgang eines Blocks: ein Anschluss rechts. |
| **Bidirektionaler Port** | – | Ein Anschluss unten am Blocksymbol. |

Siehe [Blöcke](../app/blocks.md).

## Verwandte Seiten

- [Logikschaltungen](logic-circuits.md): eine Schaltung mit diesen Bauteilen aufbauen.
- [Logiksignale und Werte](signals-and-values.md): Bits, Ganzzahlen, Gleitkommazahlen, X und Z.
- [Elektrische Bauteile](../electrical/parts.md): die Bauteile auf Elektrik-Blättern.
- [SPS](../plc/index.md): die SPS-Bausteine in der Bibliothek SPS-Grundlagen.
