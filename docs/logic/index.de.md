---
title: "Digitale Logik"
description: "Digitale Logik simulieren: Gatter, Flipflops, Zähler, Zeitglieder und IEC-Funktionsbausteine, für sich allein oder als Ansteuerung eines Steuerstromkreises."
---

# Digitale Logik

Die Logikdomäne simuliert digitale Schaltungen ereignisgesteuert: Gatter, Flipflops, Zähler, Zeitglieder und die Funktionsbausteine nach IEC 61131-3. Jedes Blatt hat eine Domäne: **Elektrik** oder **Logik**. Logikbauteile stehen auf Logik-Blättern, elektrische Bauteile auf Elektrik-Blättern. Schnittstellenpaare verbinden beide – so kann eine Logikschaltung einen Taster abfragen und ein Schütz schalten.

<figure markdown="span">
  ![Das Ampel-Beispiel im Betrieb, die drei Ausgänge im Oszilloskop](../assets/media/light/logic-traffic-scope.png){ width="600" }
</figure>

## Was die Logikdomäne umfasst

- **Signale**: ein Bit, eine Ganzzahl oder eine Gleitkommazahl. Ein Bit kann außerdem X (undefiniert) oder Z (hochohmig) sein. Mehr dazu unter [Logiksignale und Werte](signals-and-values.md).
- **Gatter**: UND, ODER, NAND und NOR mit 2 bis 8 Eingängen, Exklusiv-ODER (XOR) und NICHT.
- **IEC-Funktionsbausteine**: 32 Bausteine, darunter TON, TOF, TP, CTU, CTD, SR, RS, R_TRIG, F_TRIG, Vergleicher, Arithmetik und Typumwandlungen. Mehr dazu unter [IEC-Funktionsbausteine](iec-function-blocks.md).
- **Bedienen und Anzeigen**: Logikschalter und Logiktaster, Konstanten, Taktgeber, Logikanzeigen und Zahlenanzeigen.
- **Schnittstellenpaare**: ein Betriebsmittel mit einer elektrischen Seite auf einem Elektrik-Blatt und einer Logikseite auf einem Logik-Blatt. Ein Digitaleingang bringt ein elektrisches Signal in die Logik; ein Digitalausgang oder Relaisausgang steuert eine Spule an. Mehr dazu unter [Logik anbinden](connecting-logic.md).
- **Ältere Projekte**: Ein Projekt aus Circuit Simulator 0.11.0 oder älter mit Logik- und Elektrikbauteilen auf einem Blatt wird beim Öffnen aufgeteilt. Seine Koppelglieder (die früheren Verbindungen zwischen Logik- und Elektrikbauteilen) werden zu Schnittstellenpaaren.

## Hier beginnen

<div class="grid cards" markdown>

-   :material-electric-switch:{ .lg .middle } **[Vom SPS-Eingang zum Schütz](plc-input-to-contactor.md)**

    ---

    Tutorial: ein Taster über einen Digitaleingang, ein Impulszeitglied und eine Schützspule über einen Digitalausgang.

-   :material-gate-and:{ .lg .middle } **[Logikschaltungen](logic-circuits.md)**

    ---

    Gatter platzieren, verbinden und zusehen, wie sich die Werte ändern.

-   :material-timer-outline:{ .lg .middle } **[IEC-Funktionsbausteine](iec-function-blocks.md)**

    ---

    Zeitglieder, Zähler und Flankenerkennung wie in einer SPS.

-   :material-transit-connection-variant:{ .lg .middle } **[Logik anbinden](connecting-logic.md)**

    ---

    Schnittstellenpaare: die Logik Taster abfragen und Schütze schalten lassen.

-   :material-sine-wave:{ .lg .middle } **[Logiksignale und Werte](signals-and-values.md)**

    ---

    Bits, Ganzzahlen und Gleitkommazahlen, und was X und Z bedeuten.

</div>

## Verwandte Seiten

- [Logikbauteile](parts.md): alle Logikbauteile mit ihren Eingängen, Ausgängen und Parametern.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): Logiksignale über die Zeit aufzeichnen.
- [SPS](../plc/index.md): eine SPS-CPU mit I/O-Baugruppen und ihr Programm in KOP, FUP, GRAFCET oder Strukturiertem Text.
