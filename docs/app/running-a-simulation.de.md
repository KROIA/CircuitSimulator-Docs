---
title: "Eine Simulation ausführen"
description: "Die Simulation starten und beenden, ihre Geschwindigkeit steuern, Bauteile bedienen, messen, bei Bedingungen anhalten und Momentaufnahmen speichern."
---

# Eine Simulation ausführen

Die Simulation erweckt Ihre Zeichnung zum Leben: Taster lassen sich drücken, Spulen ziehen an, Motoren drehen und Lampen leuchten. Diese Seite zeigt, wie Sie eine Simulation starten und beenden, wie Sie die Bauteile bedienen und was zu tun ist, wenn ein Bauteil auslöst oder durchbrennt.

Alle Bedienelemente finden Sie im Menüband-Tab **Simulation**.

<figure markdown="span">
  ![Der Menüband-Tab Simulation mit den Gruppen Ausführen, Aufzeichnung, Momentaufnahmen, Oszilloskop, Messen, Prüfen und Einblendungen](../assets/media/light/simulation-ribbon.png){ width="800" }
</figure>

## Starten und beenden

1. Öffnen Sie ein Projekt, zum Beispiel **Datei › Beispiel öffnen › Erste Schritte › Selbsthaltung (hier beginnen)**.
2. Drücken Sie die ++"Leertaste"++ oder klicken Sie in der Gruppe **Ausführen** auf **Starten**. Die Statusleiste zeigt jetzt *Simulation* und die simulierte Zeit.
3. Um die Zeichnung wieder zu ändern, drücken Sie erneut die ++"Leertaste"++ oder klicken auf **Beenden**.

**Beenden** schließt den Lauf ab. Jedes Bauteil kehrt in seinen Anfangszustand zurück. Vom Lauf wird nichts im Projekt gespeichert.

### Die Schaltungsprüfung läuft bei jedem Start mit

Vor jedem Start prüft Circuit Simulator die Schaltung. Findet die Prüfung Probleme, startet die Simulation trotzdem. Die Statusleiste nennt dann die Anzahl, zum Beispiel *3 Befunde der Schaltungsprüfung; siehe Meldungen.* Ein Klick auf **Meldungen anzeigen** öffnet das Panel **Meldungen** mit der Liste.

<figure markdown="span">
  ![Die Simulation mit Befunden der Schaltungsprüfung gestartet: Die Statusleiste meldet 3 Befunde mit der Schaltfläche Meldungen anzeigen, das Panel Meldungen listet zwei Warnungen und einen Fehler](../assets/media/light/run-findings.png){ width="800" }
</figure>

Eine Warnung hält den Lauf nicht auf, aber die Schaltung arbeitet vielleicht nicht so, wie Sie erwarten. Ein Fehler in einem Programm (zum Beispiel einem SPS-Programm) lässt das Projekt im Bearbeitungsmodus; das Panel **Meldungen** zeigt, wo er steckt.

Um nur zu prüfen, ohne zu starten, klicken Sie in der Gruppe **Prüfen** auf **Schaltung** (**Schaltung prüfen**).

## Pause, Einzelschritt und Geschwindigkeit

Manchmal geht alles zu schnell. Dann verlangsamen Sie den Lauf oder halten ihn kurz an:

| Bedienelement | Wirkung |
|---|---|
| **Pause** (++"Strg"+"Leertaste"++) | Hält den Lauf an. Ein erneuter Klick setzt ihn fort. |
| **Einzelschritt** (++f10++) | Bei angehaltener Simulation: einen Schritt rechnen, dann wieder anhalten. |
| **Geschwindigkeit** | Stellt das Tempo ein: von 0,01× (Zeitlupe) über 1× (Echtzeit) bis 10×, oder **So schnell wie möglich**. |

## Bauteile bedienen

Während die Simulation läuft, bedient die Maus die Bauteile, statt sie zu bearbeiten:

- **Klicken** Sie auf einen Taster, um ihn zu drücken. Beim Loslassen springt er zurück.
- ++"Umschalt"++ + **Klick** hält einen Taster gedrückt, bis Sie ihn erneut anklicken.
- **Klicken** Sie auf einen Schalter oder Wahlschalter, um ihn umzuschalten.
- Ein Potentiometer drehen Sie mit dem **Mausrad** über seinem Symbol.
- Ein **Rechtsklick** auf ein Bauteil zeigt alle seine Aktionen mit Namen, zum Beispiel die Prüftaste eines Fehlerstrom-Schutzschalters.
- **Ziehen** auf leerer Fläche verschiebt die Ansicht.

Ein Bauteil kann auch eigene Tasten haben. Wählen Sie es im Bearbeitungsmodus aus und legen Sie im Panel **Eigenschaften** unter **Aktionen** eine Taste fest.

### Werte während der Simulation ändern

Manche Werte lassen sich während des Laufs ändern, zum Beispiel die Last eines Motors, eine Versorgungsspannung oder der Einstellstrom eines Motorschutzschalters. Wählen Sie das Bauteil aus und ändern Sie den Wert in **Eigenschaften**. Die Änderung gilt nur für diesen Lauf; das Projekt bleibt, wie es war.

<figure markdown="span">
  ![Das Panel Eigenschaften des Motors M1 bei laufender Simulation](../assets/media/light/simulation-tunable.png){ width="800" }
</figure>

## Messen

**Messen** arbeitet wie ein Multimeter mit zwei Messspitzen. Sie finden es in der Gruppe **Messen**, Taste ++p++.

1. Starten Sie die Simulation.
2. Drücken Sie ++p++ und klicken Sie mit der roten Messspitze auf einen Anschluss oder eine Leitung.
3. Setzen Sie die schwarze Messspitze auf einen zweiten Anschluss oder eine zweite Leitung. Der Messwert in V DC und V AC erscheint an der schwarzen Messspitze.
4. Für die nächste Messung setzen Sie wieder die rote Messspitze. ++"Esc"++ verwirft die rote Messspitze; ein zweites ++"Esc"++ beendet das Werkzeug.

**Zeiger** in derselben Gruppe öffnet ein Panel, das die Spannungen und Ströme des ausgewählten Bauteils als Pfeile zeigt. Siehe [Wechselstrommessung, Leistung und Zeiger](../electrical/ac-measurement.md).

## Im richtigen Moment anhalten

### Ausführen bis

**Ausführen bis** lässt die Simulation laufen und hält sie selbst an:

- **Bis zur Zeit**: Geben Sie die Zeit ein, zum Beispiel 3 s.
- **Bis ein Signal einen Wert hat**: Wählen Sie **Signal:**, **Wert:** und bei Zahlen eine **Toleranz:**.

Klicken Sie auf **Ausführen**. Die Simulation hält an, sobald die Bedingung erreicht ist.

### Anhalten bei

**Anhalten bei** wirkt wie ein Haltepunkt. Es führt eine Liste von Bedingungen. Der Lauf hält in dem Schritt an, in dem eine davon eintritt.

1. Klicken Sie auf den Pfeil von **Anhalten bei**.
2. Wählen Sie **Bei Schutzauslösung** oder **Bedingung hinzufügen...** für ein Signal und einen Wert (zum Beispiel `K1.output` = `true`).
3. Starten Sie die Simulation. Hält sie an, nennt die Statusleiste die Bedingung.

Die Liste gehört zum Projekt und bleibt für die nächsten Läufe erhalten. **Alle entfernen** leert sie.

## Momentaufnahmen

Eine Momentaufnahme hält den Zustand des Laufs fest. So können Sie etwas ausprobieren und danach zurückgehen.

1. Halten Sie die Simulation an.
2. Klicken Sie in der Gruppe **Momentaufnahmen** auf **Erstellen** (**Momentaufnahme erstellen**).
3. Lassen Sie die Simulation weiterlaufen und probieren Sie etwas aus.
4. Halten Sie wieder an und klicken Sie auf **Wiederherstellen** (**Momentaufnahme wiederherstellen**). Der Lauf kehrt zum Zustand der Momentaufnahme zurück.

Ein Lauf behält bis zu 20 Momentaufnahmen. **Beenden** verwirft sie.

## Aufzeichnen und wiedergeben

Die Gruppe **Aufzeichnung** hält fest, was Sie während eines Laufs geschaltet haben:

- **Speichern** schreibt es als Stimulusdatei (`.stim.json`).
- **Wiedergabe** spielt eine Stimulusdatei ab dem Start eines Laufs ab.
- **Als Testskript** macht daraus einen Test. Siehe [Testskripte](test-scripts.md).

## Schutzgeräte und Zerstörung

Leitungsschutzschalter, Sicherungen, Fehlerstrom-Schutzschalter, Motorschutzschalter und Motorschutzrelais lösen aus wie echte. Leitungsschutzschalter, Motorschutzschalter und Fehlerstrom-Schutzschalter sind zu Beginn ausgeschaltet: Klicken Sie sie an, um sie einzuschalten. Das Panel **Meldungen** nennt den Auslöser und den Strom. Siehe [Schutzgeräte](../electrical/protection-devices.md).

Bauteile, die über ihre Nennwerte hinaus betrieben werden, gehen kaputt wie echte. Eine Lampe, ein Motor oder eine Spule mit mehr als 10 % Überspannung brennt sofort durch. Ein durchgebranntes Bauteil wird verbrannt gezeichnet und wirkt wie eine offene Stelle. Das Panel **Meldungen** führt es als Fehler. Beim Beenden der Simulation sind alle Bauteile wieder heil.

Sie können das abschalten: **Extras › Einstellungen**, Seite **Simulation › Allgemein**, Abschnitt **Bauteile**, Option **Bauteile zerstören, die über ihre Nennwerte hinaus betrieben werden**. Siehe [Überlast und Zerstörung](../electrical/damage.md).

## Eine SPS im Projekt

Hat das Projekt eine SPS-CPU, zeigt der Tab **Simulation** zusätzlich die Gruppe **SPS**. **SPS RUN/STOP** schaltet die CPU zwischen RUN und STOP um, wie der Schalter an einer echten CPU. **Alles Forcen aufheben** nimmt alle geforcten Werte zurück. Eine CPU ohne 24-V-DC-Versorgung an L+ und M bleibt in STOP; ihre Anzeige meldet *STOP - keine Versorgung*. Siehe [SPS](../features/plc.md).

## Was während der Simulation gesperrt ist

Während die Simulation läuft, lässt sich die Zeichnung nicht ändern. Der Tab **Einfügen** ist ausgeblendet. Eine Bearbeitungstaste (zum Beispiel ++"Entf"++ oder ++w++ für **Leitung**) zeigt nur diesen Hinweis in der Statusleiste: *... ist während der Simulation nicht verfügbar: Beenden Sie zuerst die Simulation (Leertaste).* Drücken Sie die ++"Leertaste"++, um zu beenden, und bearbeiten Sie dann.

## Wenn etwas nicht klappt

| Meldung oder Anzeichen | Bedeutung | Was tun |
|---|---|---|
| *Keine Einspeisung: Nichts speist diese Schaltung, deshalb können ... und die anderen Verbraucher nie einschalten.* | Die Schaltung hat kein Netz, keine Gleichspannungsquelle, kein Netzteil und keine Signalquelle. | Eine Einspeisung aus **Quellen** im **Bauteilbrowser** platzieren und mit der Schaltung verdrahten. |
| Ein Klick auf ein Bauteil bewirkt nichts | Die Simulation läuft nicht, oder das Bauteil hat keine Aktion. | Die ++"Leertaste"++ drücken. Mit einem Rechtsklick die Aktionen des Bauteils ansehen. |
| Ein Kontakt schaltet nie | Der Kontakt ist keiner Spule und keinem Taster zugeordnet. | Die Simulation beenden, den Kontakt auswählen, ++b++ (**Zuordnen**) drücken und die Spule anklicken. |
| *... ist während der Simulation nicht verfügbar* | Sie wollten während des Laufs bearbeiten. | Mit der ++"Leertaste"++ beenden, dann bearbeiten. |
| Ein Leitungs- oder Motorschutzschalter lässt sich nicht wieder einschalten | Er hat wegen Überlast ausgelöst und ist noch heiß. | Warten, bis er abgekühlt ist, dann anklicken. |
| Eine Lampe oder ein Motor raucht und bleibt aus | Das Bauteil ist durchgebrannt: zu viel Spannung. | Die Simulation beenden, die Spannung prüfen, neu starten. |
| Die SPS bleibt in STOP | Die CPU hat keine 24-V-DC-Versorgung. | Eine 24-V-DC-Versorgung an die Anschlüsse L+ und M der CPU verdrahten. |

## Verwandte Seiten

- [Oszilloskop und Zeitdiagramm](scope-and-timing-diagram.md): Signale über die Zeit aufzeichnen.
- [Testskripte](test-scripts.md): das Verhalten einer Schaltung automatisch prüfen.
- [Schutzgeräte](../electrical/protection-devices.md): wie Leitungsschutzschalter, Sicherungen und Fehlerstrom-Schutzschalter auslösen.
- [Ihre erste Schaltung](../getting-started/first-circuit.md): eine Selbsthaltung Schritt für Schritt zeichnen und simulieren.
