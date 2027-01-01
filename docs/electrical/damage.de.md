---
title: "Überlast und Zerstörung"
description: "Bauteile können durch Überspannung, Überhitzung oder zu schnelles Schalten zerstört werden: was das auslöst und wie Sie sie zurücksetzen."
---

# Überlast und Zerstörung

Ein echtes Bauteil hat Bemessungswerte: eine Spule für 24 V, eine Leuchte für 230 V, ein Motor für einen Bemessungsstrom. Betreiben Sie es darüber hinaus, wird es heiß und geht schließlich kaputt. Circuit Simulator macht es genauso. Eine falsche Versorgungsspannung oder ein fehlender Überlastkontakt zeigt sich dann als verbranntes Bauteil und nicht nur als falscher Zahlenwert.

## Was kaputtgehen kann

| Bauteil | Geht kaputt durch |
|---|---|
| Spulen von Relais, Schützen und Zeitrelais | Überspannung, zu häufiges Schalten |
| Leuchten, Hupen, Gleichstrom- und Einphasenmotoren | Überspannung |
| Drehstrommotoren | Überspannung an der Wicklung |
| Motorschutzrelais (thermisch) | einen Strom weit über ihrer Auslöseschwelle |

Kontakte, Schalter und die übrigen Schutzgeräte gehen nie kaputt.

## Die Regeln

**Überspannung.** Bis 1 % über der Bemessungsspannung liegt im Toleranzbereich. Darüber erwärmt sich das Bauteil. Je höher die Spannung, desto schneller: Bei 10 % zu viel ist es nach etwa 20 s zerstört, bei 5 % nach etwa 40 s. Bei mehr als 10 % zu viel ist es sofort zerstört. Stimmt die Spannung wieder, kühlt das Bauteil ab. Ein Motor mit Überspannung läuft außerdem schneller als mit seiner Bemessungsdrehzahl.

**Motorschutzrelais.** Ein Relais, das ausgelöst hat, dessen Kontakt 95-96 aber nicht verdrahtet ist, führt den Überlaststrom weiter. Es erwärmt sich weiter und ist beim Dreifachen seiner Auslöseschwelle zerstört. Siehe [Schutzgeräte](protection-devices.md#das-motorschutzrelais).

**Zu häufiges Schalten.** Eine Spule, deren Anker in einer Sekunde mehr als zehnmal wechselt, beginnt sich zu erwärmen. Nach zehn Sekunden ist sie zerstört. Schaltet sie wieder langsamer, kühlt sie ab. Das passiert zum Beispiel, wenn ein Schütz über seinen eigenen Kontakt abfällt und sofort wieder anzieht.

## Wie Schäden aussehen

- Ein Bauteil, das sich erwärmt, glüht orange. Je heißer es wird, desto röter und stärker pulsiert das Glühen.
- Ein zerstörtes Bauteil ist schwarz verbrannt. Es platzt und raucht etwa eine Minute lang.
- Eine Zeile im Panel **Meldungen** nennt die Ursache, zum Beispiel *Zerstört: Überspannung … %.*, *Zerstört: Überlast, … A bei einer Einstellung von … A.* oder *Zerstört: zu oft geschaltet (… Schaltungen in einer Sekunde).*

Ein zerstörtes Bauteil wirkt wie eine offene Stelle im Stromkreis. Seine Signale sind aus: Eine zerstörte Spule schaltet ihre Kontakte nicht mehr, eine zerstörte Leuchte bleibt dunkel.

## Bauteile wieder instand setzen

- **Neuen Lauf starten:** Beenden Sie die Simulation und starten Sie sie erneut. Jeder neue Lauf beginnt ohne Schäden.
- **Zerstörung abschalten:** Wählen Sie **Extras › Einstellungen › Simulation › Allgemein** und deaktivieren Sie in der Gruppe **Bauteile** die Option **Bauteile zerstören, die über ihre Nennwerte hinaus betrieben werden**. Alle zerstörten Bauteile sind dann sofort wieder in Ordnung, und kein Bauteil geht mehr kaputt.

Die Zerstörung ist standardmäßig eingeschaltet. Schäden werden nie mit dem Projekt gespeichert.

## Ausprobieren

1. Wählen Sie **Datei › Beispiel öffnen › Erste Schritte › Selbsthaltung (hier beginnen)**.
2. Wählen Sie die Spule **K1** aus. Setzen Sie im Panel **Eigenschaften** die **Bemessungsspannung** auf 12 V. Die Schaltung läuft weiterhin mit 24 V.
3. Drücken Sie ++space++, um die Simulation zu starten.
4. Klicken Sie den Einschalttaster **S2** an. K1 erhält die doppelte Bemessungsspannung und verbrennt sofort. Das Panel **Meldungen** zeigt *Zerstört: Überspannung 100 %.*
5. Beenden Sie die Simulation. Setzen Sie die **Bemessungsspannung** wieder auf 24 V und starten Sie neu: Alles funktioniert.

## Verwandte Seiten

- [Schutzgeräte](protection-devices.md): Sicherungen, Leitungsschutzschalter und Motorschutzrelais.
- [Grundlagen der Steuerstromkreise](control-circuits.md): Spulen, Kontakte und die Bemessungsspannung.
- [Einstellungen und Darstellung](../app/settings.md): die Simulationseinstellungen.
