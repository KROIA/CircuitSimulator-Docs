---
title: "Grundlagen der Steuerstromkreise"
description: "Wie Circuit Simulator Kontakte, Spulen, Potenziale und den Stromfluss nachbildet und was die Farben auf dem Blatt bedeuten."
---

# Grundlagen der Steuerstromkreise

Ein Steuerstromkreis schaltet Spulen. Ein Taster oder ein Sensor schließt einen Kontakt, der Kontakt lässt Strom durch eine Schützspule fließen, und das Schütz schaltet den Verbraucher: einen Motor, eine Leuchte, eine Heizung. Diese Seite erklärt die Grundbausteine und wie sie sich in Circuit Simulator verhalten. Das mitgelieferte Beispiel **Selbsthaltung (hier beginnen)** zeigt sie alle in einer kleinen Schaltung.

<figure markdown="span">
  ![Eine laufende Steuerung: Leitungen unter Spannung farbig, Punkte zeigen den Stromfluss, eine Leuchte leuchtet](../assets/media/light/simulation-flow.png){ width="600" }
</figure>

## Potenziale und Leitungsfarben

Jede Leitung führt ein Potenzial. Während die Simulation läuft, färbt Circuit Simulator jede Leitung nach ihrer Spannung ein. So sehen Sie auf einen Blick, wo Spannung anliegt.

| Potenzial | Bedeutung | Farbe |
|---|---|---|
| L1, L2, L3 | die drei Außenleiter des Netzes | braun, schwarz, grau |
| N | Neutralleiter | blau |
| PE | Schutzleiter | grün-gelb |
| DC + | der Pluspol einer Gleichspannungsquelle, zum Beispiel 24 V | rot |
| DC 0 V (M) | der 0-V-Pol einer Gleichspannungsquelle | dunkelblau |

- Eine Leitung ohne Spannung ist grau.
- Eine Wechselspannungsleitung erhält die Farbe des Außenleiters, dem ihre Phasenlage am nächsten kommt.
- N, PE und M erscheinen nur dann kräftig, wenn eine Spannung auf ihnen liegt, etwa nach einem Fehler.
- **Simulation › Einblendungen › Legende** blendet diese Farben in der Ecke des Blatts ein.
- **Simulation › Einblendungen › Stromfluss** zeigt wandernde Punkte auf den Leitungen, durch die Strom fließt. Die Punkte laufen in Stromrichtung.

Die Farben ändern Sie unter **Extras › Einstellungen**, Seite **Simulation › Simulationsfarben**.

## Schliesser und Öffner

Ein Kontakt ist entweder offen oder geschlossen.

- Ein **Schliesser** ist in Ruhe offen und schließt, wenn er betätigt wird. Mit ihm schalten Sie etwas ein.
- Ein **Öffner** ist in Ruhe geschlossen und öffnet, wenn er betätigt wird. Mit ihm schalten Sie etwas aus. Ein Drahtbruch schaltet dann ebenfalls aus, und das ist sicher.

In der Bibliothek finden Sie beide Arten als Taster, Schalter, Positionsschalter und Sensoren und als Hilfskontakte von Schützen. Während die Simulation läuft, drückt ein Klick einen Taster, solange Sie die Maustaste halten. Mit **Umschalt+Klick** bleibt er gedrückt. Ein Klick auf einen Schalter ändert seine Stellung.

## Spulen und Schütze

Ein Schütz hat eine Spule (Anschlüsse A1 und A2) und Kontakte. Die Kontakte tragen dasselbe BMK wie die Spule, zum Beispiel *K1*, und schalten mit ihr.

- Die Spule zieht an, sobald ihre Spannung 70 % der Bemessungsspannung erreicht, und fällt unter 50 % ab.
- Das Anziehen dauert 15 ms, das Abfallen 10 ms. Erst danach schalten die Kontakte.
- Die Bemessungsspannung ist 24 V. Im Panel **Eigenschaften** wählen Sie 12, 24, 48, 110, 230 oder 400 V.

Um einer Spule einen Kontakt zu geben, platzieren Sie **Hauptkontakte 3-polig** oder einen **Hilfskontakt Schliesser** / **Hilfskontakt Öffner** und ordnen ihn mit **Zuordnen** (Taste ++b++) der Spule zu. Unter der Spule zeigt der Kontaktspiegel, wo ihre Kontakte liegen.

Ein **Zeitrelais** ist eine Spule mit Verzögerung. Das **Zeitrelais anzugsverzögert** schaltet seine Kontakte, wenn es für die Verzögerungszeit unter Spannung steht. Das **Zeitrelais abfallverzögert** lässt seine Kontakte los, wenn es für die Verzögerungszeit spannungslos ist.

## Selbsthaltung

Ein Taster springt zurück, sobald Sie loslassen. Damit ein Schütz nach einem kurzen Druck eingeschaltet bleibt, liegt ein Schliesser des Schützes selbst parallel zum Einschalttaster. Ist die Spule einmal an, hält dieser Kontakt sie an. Ein Aus-Taster als Öffner in Reihe unterbricht den Stromkreis, und das Schütz fällt ab.

Probieren Sie es am Beispiel aus:

1. Wählen Sie **Datei › Beispiel öffnen › Erste Schritte › Selbsthaltung (hier beginnen)**. Es ist eine Steuerung mit 24 V DC.
2. Drücken Sie die ++space++, um die Simulation zu starten.
3. Klicken Sie auf den Ein-Taster **S2**. Das Schütz **K1** zieht an und bleibt an, auch wenn Sie loslassen: Sein eigener Schliesser hält es. Der Motor **M1** läuft.
4. K1 startet außerdem das Zeitrelais **T1**. Nach 3 s leuchtet die Meldeleuchte **H1**.
5. Klicken Sie auf den Aus-Taster **S1**. K1 fällt ab, Motor und Leuchte gehen aus.
6. Drücken Sie noch einmal die ++space++, um die Simulation zu beenden.

## Verriegelung

Zwei Schütze, die nie gleichzeitig an sein dürfen, etwa für Links- und Rechtslauf oder für Stern und Dreieck, verriegeln sich gegenseitig. Jede Spule erhält einen Öffner des anderen Schützes in ihren Stromkreis. Ist das eine an, hält sein Öffner das andere aus. Der [Stern-Dreieck-Anlauf](star-delta.md) verriegelt so sein Stern- und sein Dreieckschütz.

## Verwandte Seiten

- [Stern-Dreieck-Anlauf](star-delta.md): Selbsthaltung, Verriegelung und ein Zeitrelais in einer Motorsteuerung.
- [Schutzgeräte](protection-devices.md): Sicherungen, Leitungsschutzschalter und Motorschutzrelais.
- [Elektrische Bauteile](parts.md): alle Bauteile der Bibliothek.
- [Eine Simulation ausführen](../app/running-a-simulation.md): starten, anhalten und im Einzelschritt weiterschalten.
