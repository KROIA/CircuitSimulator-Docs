---
title: "Elektrische Bauteile"
description: "Alle Bauteile der Elektrobibliothek mit ihren Anschlüssen, Parametern und ihrem Verhalten."
---

# Elektrische Bauteile

Diese Seite listet die Bauteile der mitgelieferten Bibliothek **Elektrik-Grundlagen**, gruppiert wie im **Bauteilbrowser**. Um ein Bauteil schnell zu finden, drücken Sie ++"/"++ (**Bauteil suchen**) und tippen ein paar Buchstaben. Den ganzen Text zu einem Bauteil lesen Sie mit einem Rechtsklick im Bauteilbrowser und **Über dieses Bauteil...**.

Die Spalte **BMK** zeigt den Buchstaben, den ein neues Bauteil erhält, zum Beispiel Q für eine neue Schützspule (Q1, Q2, ...). Sie können das BMK im Panel **Eigenschaften** ändern. Bauteile ohne Buchstaben übernehmen das BMK des Bauteils, zu dem sie gehören (ein Kontakt das BMK seiner Spule), oder haben gar keins.

## Quellen

| Bauteil | BMK | Zweck |
|---|---|---|
| Netz 1/N/PE 230 V | X | Einphasiges Netz: L, N und PE, 230 V, 50 Hz. |
| Netz 3/N/PE 400/230 V | X | Drehstromnetz: L1, L2, L3, N und PE; 400 V zwischen den Außenleitern, 230 V gegen N. |
| Gleichspannungsquelle | G | Gleichspannung mit L+ und M (0 V). Löst bei Kurzschluss aus. |
| Netzgerät 230 V AC / 24 V DC | T | Schaltnetzteil: Eingang L, N, PE; Ausgang L+ und M; Ausgangsnennstrom 5 A. Darüber sinkt die Spannung. |
| Signalquelle | – | Speist ein Potenzial ohne Einspeisung in ihr Netz: L1, L2, L3, N, PE, eine Gleichspannung (24V, 12V, 5V, 3.3V, 1.8V), 0V/GND, L+ oder M. |
| Erde (PE) | – | Anschlusspunkt für den Schutzleiter. |
| Neutralleiter (Nagel) | – | Speist N in sein Netz; beginnt die N-Schiene einer Seite. |

Alle Potenziale haben denselben Bezug: N, PE, 0V, GND und M sind die geerdeten 0 V. Eine Signalquelle L1 ist also dasselbe wie der L1 eines Netzes 3/N/PE.

## Transformatoren

| Bauteil | BMK | Zweck |
|---|---|---|
| Transformator 1~ | T | Einphasentransformator, zum Beispiel 230 V auf 24 V für einen Steuerstromkreis. |
| Transformator 3~ (Yyn) | T | Drehstromtransformator in Schaltung Yyn mit sekundärem Neutralleiter 2N. |

## Schalter und Taster

Taster und Positionsschalter wirken nur, solange Sie sie halten (Klicken und halten oder Umschalt+Klick, um sie gedrückt zu lassen). Schalter wechseln mit jedem Klick. Viele gibt es auch mit 2, 3 oder 4 Kontakten, die gemeinsam schalten.

| Bauteil | BMK | Zweck |
|---|---|---|
| Taster Schliesser, Taster Öffner | S | Geschlossen (Schliesser) oder offen (Öffner), solange er gedrückt ist. Auch mit 2, 3 oder 4 Kontakten. |
| Schalter Schliesser, Schalter Öffner | S | Rastender Schalter; jeder Klick schaltet um. |
| Drehschalter Schliesser, Drehschalter Öffner | S | Rastender Drehschalter. Auch mit 2, 3 oder 4 Kontakten. |
| Abschließbarer Drehschalter Schliesser, Abschließbarer Drehschalter Öffner | S | Rastender Drehschalter mit Schloss. |
| Schlüsselschalter Schliesser, Schlüsselschalter Öffner | S | Rastender Schlüsselschalter. |
| Schlüsseltaster Schliesser, Schlüsseltaster Öffner | S | Betätigt nur, solange der Schlüssel gedreht gehalten wird. |
| Wahlschalter 0-I-II | S | Drei Stellungen; 1-2 ist in I geschlossen, 3-4 in II. Ein Klick schaltet zur nächsten Stellung. |
| Wahlschalter H-0-A | S | Hand-Aus-Automatik: Klemme 1 verbindet mit einem der Ausgänge 2, 3 oder 4. Er beginnt in der Mittelstellung. |
| Hauptschalter 3-polig | Q | Hauptschalter für den Hauptstromkreis; jeder Klick schaltet um. |
| Positionsschalter Schliesser, Positionsschalter Öffner | B | Endschalter, betätigt, solange er angefahren ist. Auch mit 2, 3 oder 4 Kontakten. |
| Thermostat Schliesser, Thermostat Öffner | B | Temperaturschalter. In der Simulation schaltet jeder Klick um. |
| Sicherheitsthermostat Schliesser, Sicherheitsthermostat Öffner | B | Temperaturbegrenzer, der beim Auslösen verriegelt. Jeder Klick schaltet um. |
| Strömungswächter Schliesser, Strömungswächter Öffner | B | Schaltet, solange das Medium fließt. Jeder Klick schaltet um. |
| Bewegungsmelder Schliesser, Bewegungsmelder Öffner | B | Schaltet, wenn er eine Bewegung erkennt. Jeder Klick schaltet um. |
| Lichtschranke PNP | B | Sensor 24 V DC, 3 Leiter: L+ (1), M (3), Ausgang Q (4). Q schaltet, solange der Strahl unterbrochen (oder frei) ist, mit Ein- und Ausschaltverzögerung. |

## Schütze und Relais

| Bauteil | BMK | Zweck |
|---|---|---|
| Schütz- / Relaisspule | Q | Spule A1-A2. Die Kontakte, die demselben Betriebsmittel zugeordnet sind, folgen ihr. Bemessungsspannung standardmäßig 24 V. |
| Hauptkontakte 3-polig | – | Drei Hauptkontakte 1-2, 3-4, 5-6 eines Schützes; einer Spule zuordnen. |
| Hilfskontakt Schliesser, Hilfskontakt Öffner | – | Hilfskontakte; einer Spule zuordnen. |
| Zeitrelais anzugsverzögert | K | Schaltet seine Kontakte, wenn es die Verzögerungszeit lang angesteuert war. |
| Zeitrelais abfallverzögert | K | Lässt seine Kontakte los, wenn es die Verzögerungszeit lang nicht mehr angesteuert war. |

Um einen Kontakt einer Spule zuzuordnen, wählen Sie ihn aus und drücken Sie ++b++ (**Zuordnen**). Siehe [Grundlagen der Steuerstromkreise](control-circuits.md).

## Schutzgeräte

| Bauteil | BMK | Zweck |
|---|---|---|
| Schmelzsicherung gG 1-polig | F | Sicherung 1-2. Schmilzt bei Überlast und sofort bei Kurzschluss. Ein Klick ersetzt eine geschmolzene Sicherung. |
| Sicherungslasttrenner 3-polig | F | Drei gG-Sicherungseinsätze 1-2, 3-4, 5-6; jeder schmilzt für sich. Beginnt eingeschaltet. |
| Leitungsschutzschalter 1-polig, 1+N, 3-polig | F | Leitungsschutzschalter, Charakteristik B oder C. Thermische Auslösung bei Überlast, magnetische bei Kurzschluss. Hilfskontakte 13-14 und 21-22 als Unterbauteile. |
| FI-Schutzschalter 2-polig (1+N), 4-polig (3+N) | F | Fehlerstromschutzschalter, 30 mA. Hat die Aktion Prüftaste. Kein Schutz bei Überlast oder Kurzschluss. |
| Motorschutzschalter 3-polig | Q | Motorschutz, Auslöseklasse 10, magnetische Auslösung bei 13 × Ir. Ein Bauteil je Einstellbereich, von 0,11–0,16 A bis 20–25 A. Hilfskontakte 13-14 und 21-22 als Unterbauteile. |
| Motorschutzrelais (thermisch) | F | Überlastschutz für einen Motor, Auslöseklasse 10. Der Hauptstromkreis leitet immer. Ein Bauteil je Einstellbereich, von 0,11–0,16 A bis 34–40 A. |
| Hilfskontakt Öffner (Motorschutzrelais) | – | Kontakt 95-96 eines Motorschutzrelais; öffnet beim Auslösen. |
| Hilfskontakt Schliesser (Motorschutzrelais) | – | Kontakt 97-98 eines Motorschutzrelais; schließt beim Auslösen. |

Wie die einzelnen Geräte auslösen, steht unter [Schutzgeräte](protection-devices.md). Die Hilfskontakte sind [Unterbauteile](subparts.md).

## Verbraucher

| Bauteil | BMK | Zweck |
|---|---|---|
| Meldeleuchte | P | Leuchtet bei ihrer Bemessungsspannung in ihrer Farbe. |
| Hupe / Summer | P | Ertönt bei ihrer Bemessungsspannung. |
| Motor DC | M | Gleichstrommotor, Anker A1-A2. |
| Motor 1~ | M | Einphasen-Wechselstrommotor, Klemmen U1-U2. |
| Motor 3~ (U V W) | M | Drehstrommotor; dreht in Richtung der Phasenfolge. Bei Belastung 1 zieht er seinen Bemessungsstrom. |
| Motor 3~ Y/Δ (6 Klemmen) | M | Drehstrommotor für den Stern-Dreieck-Anlauf. In Stern zieht er ein Drittel des Stroms in Dreieck. |
| Servoantrieb | M | Servo 24 V DC: Versorgung L+ und M, Sollwert S (0 bis 10 V). Der Armwinkel folgt dem Sollwert. Verknüpfen Sie seinen Winkel mit einem Servoarm in einer Szene. |

## Passive Bauelemente

| Bauteil | BMK | Zweck |
|---|---|---|
| Widerstand | R | Widerstand 1-2; derselbe Wert für Gleich- und Wechselstrom. |
| Spule (Drossel) | R | Spule 1-2. Bei Gleichstrom nur ihr Wicklungswiderstand; bei Wechselstrom eilt der Strom der Spannung nach. |
| Kondensator | C | Kondensator 1-2. Sperrt Gleichstrom; bei Wechselstrom eilt der Strom der Spannung vor. |
| Stellwiderstand | R | Einstellbarer Widerstand 1-2. Die Stellung (0 bis 100 %) bestimmt den Widerstand. Drehen Sie während der Simulation das Mausrad über ihm. |
| Potentiometer | R | Widerstand 1-3 mit dem Schleifer 2. Die Stellung teilt den Widerstand auf. |

## Messgeräte

| Bauteil | BMK | Zweck |
|---|---|---|
| Spannungsmesser | P | Spannung von + nach −, parallel angeschlossen; 10 MΩ. |
| Strommesser | P | Strom von + nach −, in Reihe angeschlossen. |
| Leistungsmesser 1~ | P | Wirkleistung: Strompfad I+ nach I−, Spannungspfad U+ nach U−. |
| Multimeter | P | COM, V/Ω und A. Messarten V Gleichspannung, V Wechselspannung, A, Widerstand und Durchgang. |

Jedes Messgerät zeigt seinen Messwert während der Simulation am Symbol. Siehe [Wechselstrommessung, Leistung und Zeiger](ac-measurement.md).

## Klemmen und Steckdosen

| Bauteil | BMK | Zweck |
|---|---|---|
| Klemme | X | Eine Klemme einer Klemmleiste. Die Leiste ist das Betriebsmittel (X1); die Klemmen werden beim Platzieren nummeriert (X1:1, X1:2, ...). |
| Steckdose 1/N/PE | X | Anschlusspunkt für L, N und PE. |

## Blöcke

| Bauteil | BMK | Zweck |
|---|---|---|
| Eingangsport | – | Ein Eingang eines Blocks: ein Anschluss links am Blocksymbol. |
| Ausgangsport | – | Ein Ausgang eines Blocks: ein Anschluss rechts. |
| Bidirektionaler Port | – | Ein Anschluss unten am Blocksymbol. |

Siehe [Blöcke](../app/blocks.md).

## SPS

| Bauteil | BMK | Zweck |
|---|---|---|
| SPS-CPU 24 V DC | A | Führt das SPS-Programm im SPS-Zyklus aus (standardmäßig 10 ms), sobald zwischen L+ und M mindestens 19,2 V anliegen. Ein Klick schaltet zwischen RUN und STOP um. |
| SPS-Eingabebaugruppe DI 8 × 24 V DC | A | 8 Digitaleingänge; 1 ab 15 V, 0 unter 5 V. |
| SPS-Ausgabebaugruppe DQ 8 × 24 V DC 0,5 A | A | 8 Digitalausgänge, die L+ durchschalten; über 0,5 A schaltet ein Ausgang ab. |
| SPS-Ausgabebaugruppe DQ 4 × Relais | A | 4 Relaisausgänge mit potenzialfreien Kontakten n.11–n.14. |
| SPS-Analogeingabebaugruppe AI 2 × 0–10 V | A | 2 Analogeingänge, 0 bis 27648 für 0 bis 10 V. |
| SPS-Analogausgabebaugruppe AQ 2 × 0–10 V | A | 2 Analogausgänge, 0 bis 27648 für 0 bis 10 V. |

Eine I/O-Baugruppe gehört zum Betriebsmittel ihrer CPU (dasselbe BMK). Siehe [SPS](../plc/index.md).

## Verwandte Seiten

- [Grundlagen der Steuerstromkreise](control-circuits.md)
- [Schutzgeräte](protection-devices.md)
- [Logikbauteile](../logic/parts.md)
