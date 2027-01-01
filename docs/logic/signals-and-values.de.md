---
title: "Logiksignale und Werte"
description: "Welche Werte ein Logiksignal annehmen kann – 0, 1, X und Z sowie Zahlen – und wie sie auf dem Blatt und im Oszilloskop erscheinen."
---

# Logiksignale und Werte

Jede Logikleitung führt ein Signal. Meist ist es ein Bit: 1 oder 0. Manche Leitungen führen eine Zahl, zum Beispiel einen Zählerstand oder eine gemessene Temperatur. Diese Seite erklärt die Signaltypen, die beiden Sonderwerte X und Z und wie Sie die Werte auf dem Blatt und im Oszilloskop ablesen.

## Signaltypen

Jeder Logikanschluss hat einen Typ. Eine Leitung verbindet Anschlüsse desselben Typs.

| Typ | Werte | Wofür |
|---|---|---|
| **Bit** | 1 oder 0 | Schalter, Gatter, Zeitglieder, Anzeigen |
| **Int** | ganze Zahlen, 32 Bit | Zählerstände (CV), Ganzzahl-Arithmetik |
| **Real** | Zahlen mit Nachkommastellen | Analogwerte, Gleitkomma-Arithmetik |

Ein Int läuft wie in einer SPS über, wenn es die 32-Bit-Grenze überschreitet: Es springt auf das andere Ende des Bereichs.

Den Typ wechseln Sie mit einem Umwandlungsbaustein: **BOOL_TO_INT**, **INT_TO_REAL** oder **REAL_TO_INT**. Siehe [IEC-Funktionsbausteine](iec-function-blocks.md).

Treffen Anschlüsse verschiedener Typen an einem Netz zusammen, meldet die Schaltungsprüfung im Panel **Meldungen**:
*Unterschiedliche Signaltypen an einem Logiknetz: … (…) und … (…).*

## Die Sonderwerte X und Z

Nicht jedes Netz hat einen sauberen Wert. Circuit Simulator kennt zwei Sonderwerte.

| Wert | Bedeutung | Was ein Baustein liest |
|---|---|---|
| **Z** | Kein Ausgang treibt das Netz, zum Beispiel an einem offenen Eingang. | 0 |
| **X** | Der Wert ist undefiniert: Zwei Ausgänge treiben verschiedene Werte, es wird durch null geteilt, oder ein X kommt von einem Eingang. | Vergleichs- und Rechenbausteine geben X weiter. Gatter auch, außer ein anderer Eingang entscheidet: Eine 0 an UND ergibt 0, eine 1 an ODER ergibt 1. Zeitglieder, Zähler und Flipflops lesen X als 0. |

<figure markdown="span">
  ![X und Z auf einem Logik-Blatt: Ein DIV-Baustein teilt 7 durch 0, darum zeigen sein Ausgang und die Anzeige P1 X; das NICHT-Gatter K2 hat einen offenen Eingang; das Panel Meldungen listet die Warnungen](../assets/media/light/logic-x-z.png){ width="700" }
</figure>

### Die Meldungen

Die Schaltungsprüfung läuft beim Start der Simulation. Sie können sie auch mit **Simulation › Prüfen › Schaltung** starten. Sie findet:

- *Ein Logiknetz wird von mehr als einem Ausgang getrieben: … und ….*
- *Logikeingang …: Kein Ausgang treibt sein Netz.*

Während die Simulation läuft, können diese Meldungen erscheinen:

- *Logikkonflikt: Die Ausgänge treiben … und …; das Netz ist undefiniert (X).*
- *Division durch null: … / 0. Der Ausgang des DIV-Bausteins ist undefiniert (X), solange der Divisor 0 ist.*

Ein offener Eingang ist nur eine Warnung. Er gilt als 0, und oft ist genau das gewollt.

## Werte auf dem Blatt ablesen

Während die Simulation läuft, zeigt die Leitungsfarbe den Wert:

| Farbe | Wert |
|---|---|
| Grün | 1 |
| Blau | 0 |
| Violett | Int oder Real |
| Bernstein | X |
| Grau, gestrichelt | Z |

Int-Leitungen sind gestrichelt, Real-Leitungen strichpunktiert. Beide tragen eine Wertmarke mit der aktuellen Zahl.

<figure markdown="span">
  ![Zwei Zahlenleitungen: eine Ganzzahl-Konstante 42 an einer gestrichelten Leitung mit der Wertmarke 42, eine Gleitkomma-Konstante 3,14159 an einer strichpunktierten Leitung mit der Wertmarke 3,142](../assets/media/light/logic-value-badge.png){ width="600" }
</figure>

Die Legende erklärt die Farben: **Simulation › Einblendungen › Legende**. Ihre erste Zeile zeigt die Logikfarben.

## Zahlen anzeigen

Eine **Zahlenanzeige** zeigt eine Zahl auf dem Blatt. Es gibt sie für Ganzzahlen und für Gleitkommazahlen.

- **Nachkommastellen** legt fest, wie viele Stellen nach dem Komma stehen.
- **Einheit** setzt eine Einheit hinter die Zahl, zum Beispiel V oder °C.
- Ein undefinierter Wert erscheint als X.

<figure markdown="span">
  ![Eine Ganzzahl-Konstante 42 an der Zahlenanzeige P1 und eine Gleitkomma-Konstante 3,14159 an der Zahlenanzeige P2, die 3,14 V zeigt](../assets/media/light/logic-numeric-displays.png){ width="700" }
</figure>

Eine feste Zahl geben Sie mit **Konstante (Ganzzahl)** oder **Konstante (Gleitkomma)** vor. **Wert** lässt sich auch während der Simulation ändern.

## Zahlen von der und zur Elektrikseite

Analoge Schnittstellenpaare wandeln eine Spannung in eine Zahl und zurück:

- **Analogeingang 0–10 V** misst die Spannung zwischen U und M und gibt an OUT einen Real-Wert aus. **Wert bei 0 V** und **Wert bei 10 V** legen die Skalierung fest, zum Beispiel 0 und 100 für einen Fühler, der 0 bis 10 V für 0 bis 100 °C liefert. Spannungen außerhalb von 0 bis 10 V werden begrenzt.
- **Analogausgang 0–10 V** wandelt den Real-Wert an IN zurück in eine Spannung zwischen U und M, mit denselben zwei Skalierungswerten. Die Spannung wird auf 0 bis 10 V begrenzt.

Digitaleingänge und Digitalausgänge wandeln 24 V in ein Bit und zurück. Siehe [Logik an den Steuerstromkreis anbinden](connecting-logic.md).

## Signale im Oszilloskop

Das Oszilloskop zeichnet ein Signal über die Zeit. Ein Bit erscheint als Linie, die zwischen 0 und 1 springt.

So fügen Sie während der Simulation ein Signal hinzu:

- Klicken Sie mit der rechten Maustaste auf eine Logikleitung und wählen Sie **… zum Oszilloskop hinzufügen**, oder
- klicken Sie mit der rechten Maustaste auf ein Bauteil und wählen Sie einen seiner Anschlüsse, zum Beispiel `K1.OUT`.

<figure markdown="span">
  ![Ein Taktgeber G1, freigegeben über den Logikschalter S1; das Oszilloskop zeigt G1.EN, das Rechtecksignal G1.OUT und die Leuchte P1.on](../assets/media/light/logic-clock-scope.png){ width="700" }
</figure>

## Verwandte Seiten

- [Logikschaltungen](logic-circuits.md): Gatter, Schalter und Anzeigen.
- [IEC-Funktionsbausteine](iec-function-blocks.md): Zeitglieder, Zähler, Vergleichs- und Rechenbausteine.
- [Logikbauteile](parts.md): alle Logikbauteile mit ihren Anschlüssen.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): Signale über die Zeit aufzeichnen.
