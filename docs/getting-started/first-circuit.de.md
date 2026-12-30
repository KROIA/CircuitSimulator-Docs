---
title: "Die erste Schaltung"
description: "Eine Selbsthaltung mit zwei Tastern, einem Schütz und einer Meldeleuchte zeichnen, die Simulation starten und die Schaltung bedienen."
---

# Die erste Schaltung

In etwa zehn Minuten zeichnen Sie eine **Selbsthaltung**, die klassische erste Steuerschaltung. Ein Taster Ein schaltet ein Schütz ein, das Schütz hält sich über einen eigenen Kontakt, und ein Taster Aus schaltet es wieder aus. Eine Meldeleuchte zeigt, wann das Schütz angezogen ist.

Ein **Schütz** ist ein Schalter, den eine Spule betätigt: Fliesst Strom durch die Spule, zieht sie die Kontakte an. Spule und Kontakte sind auf dem Blatt eigene Symbole, gehören aber zum selben Betriebsmittel, hier `Q1`.

!!! tip "Auch in der App, ohne Internet"
    **Hilfe** → **Erste Schritte** zeigt dieselben Schritte in einem Fenster neben dem Blatt. Die fertige Schaltung sehen Sie mit **Datei** → **Beispiel öffnen** → **Erste Schritte** → **Selbsthaltung (hier beginnen)**: ++"Leertaste"++ drücken und auf `S2` klicken.

## Voraussetzungen

- Circuit Simulator ist installiert (siehe [Erste Schritte](index.md)).

## 1. Neues Projekt beginnen

1. Klicken Sie auf der Startseite auf **Neues Elektrik-Projekt** oder wählen Sie **Datei** → **Neu** → **Projekt**.
2. Ein leeres Elektrik-Blatt öffnet sich. In der Mitte des Blatts steht, wie Sie beginnen.

Auf dem Blatt zoomt das Mausrad, Ziehen mit der mittleren Maustaste verschiebt die Ansicht, und ++f++ passt das Blatt in die Ansicht ein. Linkes Ziehen auf einer leeren Stelle zieht einen Auswahlrahmen auf.

## 2. Bauteile platzieren

Der **Bauteilbrowser** links zeigt die Bauteile nach Gruppen. Klicken Sie auf ein Bauteil und dann auf das Blatt, oder ziehen Sie das Bauteil auf das Blatt. Mit ++"/"++ (**Bauteil suchen**) springen Sie in sein Suchfeld; auch Alltagswörter wie *Lampe*, *Stopp* oder *24V* finden die Bauteile. ++r++ dreht das Bauteil beim Platzieren, ++"Esc"++ beendet das Platzieren.

Platzieren Sie diese Bauteile; auf die genaue Stelle kommt es nicht an.

| Bauteil | BMK | Wo | Aufgabe |
|---|---|---|---|
| **Gleichspannungsquelle** | `G1` | links | 24 V zwischen den Anschlüssen **L+** und **M** |
| **Taster Öffner** | `S1` | oben in der Mitte | Aus: öffnet, solange Sie ihn drücken |
| **Taster Schliesser** | `S2` | unter `S1` | Ein: schliesst, solange Sie ihn drücken |
| **Hilfskontakt Schliesser** | – | neben `S2` | wird der Selbsthaltekontakt |
| **Schütz- / Relaisspule** | `Q1` | unter `S2` | die Spule des Schützes |
| **Hilfskontakt Schliesser** | – | oben rechts | schaltet die Meldeleuchte |
| **Meldeleuchte** | `P1` | unter dem zweiten Kontakt | leuchtet, solange `Q1` angezogen ist |

Jedes neue Bauteil erhält ein **BMK** (Betriebsmittelkennzeichen), seinen Namen auf dem Blatt. Der Buchstabe kommt vom Bauteil: Q für ein Schütz, K für ein Relais oder Zeitrelais, P für eine Meldeleuchte, S für einen Taster. Die Beispiele verwenden noch die älteren Buchstaben K für ein Schütz und H für eine Leuchte; beides funktioniert gleich.

<figure markdown="span">
  ![Die Bauteile der ersten Schaltung auf dem Blatt, noch nicht verdrahtet](../assets/media/light/first-circuit-placed.png){ width="600" }
</figure>

## 3. Kontakte der Spule zuordnen

Ein Hilfskontakt tut nichts, solange er zu keinem Betriebsmittel gehört.

1. Klicken Sie auf die Spule `Q1`.
2. Drücken Sie ++b++ (**Zuordnen**). Eine gestrichelte Linie folgt der Maus.
3. Klicken Sie mit gedrückter ++"Umschalt"++-Taste auf beide Hilfskontakte und drücken Sie dann ++"Esc"++.

Die Kontakte heissen nun `Q1`, ihre Anschlüsse sind mit 13-14 und 23-24 bezeichnet, und sie schalten mit der Spule. Statt mit dem Zuordnen-Werkzeug geht es auch im Bereich **Eigenschaften**: Kontakt anklicken und unter **Zugeordnet zu** den Eintrag `Q1` wählen.

<figure markdown="span">
  ![Das Zuordnen-Werkzeug an der Spule Q1: Der Selbsthaltekontakt ist zugeordnet, die gestrichelte Linie führt zum Leuchtenkontakt](../assets/media/light/bind-tool.png){ width="600" }
</figure>

## 4. Leitungen zeichnen

Drücken Sie ++w++ (**Leitung**). Ein Klick auf einen Anschluss beginnt eine Leitung, ein Klick auf den nächsten Anschluss beendet sie. Jeder Klick dazwischen setzt eine Ecke. ++"Esc"++ verlässt das Leitungswerkzeug.

1. **L+** von `G1` zu Anschluss **1** von `S1` und weiter zu Anschluss **23** des Leuchtenkontakts.
2. Anschluss **2** von `S1` zu Anschluss **1** von `S2` und weiter zu Anschluss **13** des Selbsthaltekontakts.
3. Anschluss **2** von `S2` zu **A1** von `Q1`, danach Anschluss **14** des Selbsthaltekontakts an dieselbe Leitung.
4. **A2** von `Q1` zu **M** von `G1`.
5. Anschluss **24** des Leuchtenkontakts zu **X1** von `P1` und **X2** von `P1` an die Leitung von **A2** nach **M**.

„Und weiter“ heisst Abzweig: Die nächste Leitung beginnt oder endet auf der Leitung, die Sie gezeichnet haben. Ein Punkt zeigt die Verbindung. Zwei Leitungen, die sich nur kreuzen, sind nicht verbunden.

<figure markdown="span">
  ![Die fertige Selbsthaltung: G1 links, S1 und S2 in der Mitte mit dem Selbsthaltekontakt neben S2, darunter die Spule Q1, rechts die Meldeleuchte P1 hinter dem zweiten Kontakt von Q1](../assets/media/light/first-circuit-wired.png){ width="600" }
</figure>

## 5. Simulation starten

1. Drücken Sie die ++"Leertaste"++ (**Simulation starten**). Das Blatt zeigt nun die laufende Schaltung.
2. Klicken Sie auf `S2`: `Q1` zieht an und `P1` leuchtet. Lassen Sie los: `Q1` bleibt angezogen, weil sein Kontakt 13-14 jetzt `S2` überbrückt. Das ist die Selbsthaltung.
3. Klicken Sie auf `S1`: Der Stromkreis öffnet, `Q1` fällt ab und `P1` erlischt.
4. Mit der ++"Leertaste"++ (**Simulation beenden**) kehren Sie zum Zeichnen zurück.

<figure markdown="span">
  ![Die laufende Schaltung: Q1 hält sich selbst, die Meldeleuchte P1 leuchtet, Punkte zeigen den Stromfluss](../assets/media/light/first-circuit-running.png){ width="600" }
</figure>

## Wenn etwas nicht klappt

Im Menüband zeigt **Simulation** → **Prüfen** → **Schaltung** (*Schaltung prüfen*), was nicht stimmt. Der Bereich **Meldungen** listet jeden Befund; ein Doppelklick darauf zeigt die Stelle.

| Was Sie sehen | Bedeutung | Abhilfe |
|---|---|---|
| Eine Meldung sagt *Dieser Kontakt ist keiner Spule und keinem Taster zugeordnet* | Ein Hilfskontakt ist nicht zugeordnet. | Schritt 3 für diesen Kontakt wiederholen. |
| Eine Warnung sagt *Keine Einspeisung* | Die Schaltung hat keine Einspeisung, oder `G1` fehlt. | Die **Gleichspannungsquelle** aus **Quellen** platzieren und verdrahten (Leitungen 1 und 4). |
| Beim Klick auf `S2` passiert nichts | **L+** oder **M** von `G1` ist nicht verdrahtet, oder eine Leitung endet nicht auf einem Anschluss. | Leitungen 1 und 4 prüfen. |
| `Q1` fällt ab, wenn Sie `S2` loslassen | Der Selbsthaltekontakt liegt nicht parallel zu `S2` oder gehört zu einem anderen Betriebsmittel. | Leitungen 2 und 3 und **Zugeordnet zu** des Kontakts prüfen. |
| `P1` bleibt dunkel, obwohl `Q1` angezogen ist | Der Leuchtenkontakt ist `Q1` nicht zugeordnet, oder **X2** ist nicht mit **M** verbunden. | Kontakt zuordnen, Leitung 5 prüfen. |

## Verwandte Seiten

- [Ein Rundgang durch das Fenster](tour.md): wozu Menüband, Bereiche und Statusleiste da sind.
- [Leitungen zeichnen und bearbeiten](../app/drawing.md): mehr zum Platzieren, Verdrahten und Verschieben.
- [Eine Simulation ausführen](../app/running-a-simulation.md): Pause, Einzelschritt, Geschwindigkeit und Oszilloskop.
- [Beispiele und Speichern](examples-and-saving.md): die Beispielprojekte und wie Sie eigene speichern.
