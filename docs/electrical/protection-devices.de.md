---
title: "Schutzgeräte"
description: "Sicherungen, Leitungsschutzschalter und Motorschutz einsetzen und sehen, was beim Auslösen passiert."
---

# Schutzgeräte

Schutzgeräte schalten einen Stromkreis ab, bevor Leitungen oder Verbraucher Schaden nehmen. Eine **Überlast** ist ein Strom, der etwas über dem Bemessungswert liegt, dafür aber lange fließt. Sie erwärmt Leitungen und Motor langsam. Ein **Kurzschluss** ist ein sehr hoher Strom, der sofort auftritt. Ein **Fehlerstrom** fließt gegen Erde ab, zum Beispiel durch einen Menschen. Jedes Schutzgerät der Bibliothek reagiert auf einen Teil dieser Fehler, so wie sein reales Vorbild.

Das mitgelieferte Beispiel **Schutzgeräte** enthält eine Sicherung, einen Leitungsschutzschalter, einen FI-Schutzschalter und ein Motorschutzrelais. Für alles auf dieser Seite brauchen Sie etwa eine Viertelstunde.

<figure markdown="span">
  ![Eine laufende Schaltung, in der ein Schutzgerät ausgelöst hat](../assets/media/light/protection-trip.png){ width="600" }
</figure>

## Was die einzelnen Geräte tun

| Gerät | BMK | Überlast | Kurzschluss | Fehlerstrom | Nach dem Auslösen |
|---|---|---|---|---|---|
| Schmelzsicherung gG 1-polig | F | schmilzt: bei 2 × In nach etwa 17 s, bei 5 × In nach etwa 2 s | schmilzt sofort | – | ein Klick ersetzt sie |
| Sicherungslasttrenner 3-polig | F | jeder Einsatz schmilzt für sich | schmilzt sofort | – | ein Klick ersetzt die geschmolzenen Einsätze |
| Leitungsschutzschalter 1-polig, 1+N, 3-polig | F | löst aus: bei 2 × In nach etwa 60 s | löst sofort aus ab 5 × In (Charakteristik B) oder 10 × In (Charakteristik C) | – | ein Klick schaltet ihn wieder ein |
| FI-Schutzschalter 2-polig (1+N), 4-polig (3+N) | F | – | – | löst aus, wenn 20 ms lang 30 mA oder mehr fließen | ein Klick schaltet ihn wieder ein |
| Motorschutzschalter 3-polig | Q | löst nach Auslöseklasse 10 aus: bei 7,2 × Ir nach etwa 6 s | löst sofort aus ab 13 × Ir | – | ein Klick schaltet ihn wieder ein, sobald er abgekühlt ist |
| Motorschutzrelais (thermisch) | F | löst nach Auslöseklasse 10 aus: bei 7,2 × Ir nach etwa 6 s | – (kein Schutz) | – | ein Klick setzt es zurück |

Der thermische Auslöser arbeitet wie ein echtes Bimetall. Er erwärmt sich mit dem Quadrat des Stroms und kühlt mit derselben Zeitkonstante wieder ab. Bis zum 1,13-Fachen seiner Einstellung (bei einer Sicherung bis zum 1,5-Fachen) löst er nie aus. Weil er seine Wärme behält, löst eine zweite Überlast kurz nach der ersten schneller aus.

## Ein- und Ausschalten

- Leitungsschutzschalter, Motorschutzschalter und FI-Schutzschalter sind zu Beginn **ausgeschaltet**. Ein Klick schaltet sie ein oder aus.
- Solange ein Gerät nach einer thermischen Auslösung noch warm ist, lässt es sich nicht wieder einschalten. Warten Sie einen Moment und klicken Sie erneut.
- Die Geräte sind freiauslösend: Schalten Sie auf einen bestehenden Fehler ein, lösen sie sofort wieder aus.
- Schmelzsicherung und Sicherungslasttrenner sind zu Beginn eingesetzt. Ein Klick auf eine geschmolzene Sicherung ersetzt sie. Sonst entfernt oder setzt ein Klick sie ein. So können Sie einen Stromkreis freischalten.
- Eine Einspeisung (Netz oder Gleichspannungsquelle) hat einen eigenen Kurzschlussschutz: Über 50 A schaltet sie nach 10 ms ab. Ein Klick auf die ausgelöste Einspeisung setzt sie zurück.

Jede Auslösung schreibt eine Zeile in das Panel **Meldungen**, zum Beispiel *Vom thermischen Auslöser ausgelöst (Überlast): … A bei einer Einstellung von … A.* mit dem gemessenen Strom und der Einstellung. Die Meldung nennt die Ursache: den thermischen Auslöser, den magnetischen Auslöser, den Fehlerstrom oder eine geschmolzene Sicherung.

## Das Motorschutzrelais

Das Motorschutzrelais schützt einen Motor vor Überlast, nicht vor Kurzschluss. Sein Hauptstromkreis (1-2, 3-4, 5-6) leitet immer. Beim Auslösen schaltet es nur seine Hilfskontakte:

- **95-96** (Öffner) öffnet. Legen Sie ihn in den Spulenkreis des Motorschützes, damit das Schütz abfällt.
- **97-98** (Schliesser) schließt. Schließen Sie daran eine Störungsleuchte an.

Die Hilfskontakte sind [Unterbauteile](subparts.md): Sie werden Ihnen direkt nach dem Platzieren des Relais angeboten.

Ein Klick auf das Relais löst es von Hand aus, wie seine Prüftaste. Der nächste Klick setzt es zurück, auch wenn es noch warm ist. Im Panel **Eigenschaften** können Sie im Abschnitt **Aktionen** der Aktion **Auslösen / zurücksetzen** eine Taste geben. In einer Stern-Dreieck-Schaltung liegt das Relais im Wicklungsstrang und wird auf das 0,58-Fache des Motorbemessungsstroms eingestellt.

!!! warning "95-96 verdrahten"
    Liegt 95-96 nicht im Spulenkreis, bleibt das Schütz nach dem Auslösen eingeschaltet und der Motor zieht weiter den Überlaststrom. Das Relais erwärmt sich dann weiter und kann [zerstört](damage.md) werden.

## Die Prüftaste des FI-Schutzschalters

Ein FI-Schutzschalter hat die Aktion **Prüftaste**. Sie lässt das Doppelte des Bemessungsfehlerstroms fließen und löst den FI-Schutzschalter damit aus. Wählen Sie dazu den FI-Schutzschalter aus und geben Sie der **Prüftaste** im Panel **Eigenschaften**, Abschnitt **Aktionen**, eine Taste. Drücken Sie diese Taste während der Simulation, um zu prüfen, ob der FI-Schutzschalter funktioniert.

## Einstellungen

Wählen Sie ein Gerät aus und stellen Sie es im Panel **Eigenschaften** ein:

- Leitungsschutzschalter: **Bemessungsstrom In** und **Auslösecharakteristik** (B oder C).
- Motorschutzschalter und Motorschutzrelais: **Stromeinstellung Ir** innerhalb des Bereichs des Bauteils. Jeder Einstellbereich ist ein eigenes Bauteil in der Bibliothek, zum Beispiel *Motorschutzschalter 3-polig (1,1–1,6 A)*.
- FI-Schutzschalter: **Bemessungsfehlerstrom IΔn**, standardmäßig 30 mA.

## Im Beispiel ausprobieren

1. Wählen Sie **Datei › Beispiel öffnen › Elektrik › Schutzgeräte**.
2. Drücken Sie ++space++, um die Simulation zu starten.
3. Klicken Sie den FI-Schutzschalter **F3** und den Leitungsschutzschalter **F4** an, um sie einzuschalten. Klicken Sie dann **S2** an, um die Leuchte **E1** einzuschalten.
4. Klicken Sie den Einschalttaster **S1** an. Das Schütz **Q1** zieht an und der Motor **M1** läuft.
5. **Überlast:** Wählen Sie M1 aus und setzen Sie im Panel **Eigenschaften** die **Belastung (Anteil der Bemessungslast)** auf 1,5. Der Strom steigt. Nach etwa drei Minuten Simulationszeit löst das Motorschutzrelais **F2** aus: Q1 fällt ab und die Störungsleuchte **P1** leuchtet. Mit **Geschwindigkeit** in der Gruppe **Ausführen** kommen Sie schneller dorthin.
6. **Kurzschluss:** Klicken Sie **S3** an. Der Leitungsschutzschalter F4 löst über seinen magnetischen Auslöser sofort aus, und E1 erlischt. Der FI-Schutzschalter F3 bleibt eingeschaltet. Klicken Sie F4 an, um ihn wieder einzuschalten.
7. **FI-Prüfung:** Geben Sie der **Prüftaste** von F3 eine Taste (siehe oben) und drücken Sie sie. F3 löst aus, und E1 erlischt. Klicken Sie F3 an, um ihn wieder einzuschalten.
8. **Fehlerstrom:** Klicken Sie **S4** an. Strom fließt gegen Erde ab, und F3 löst erneut aus.
9. Drücken Sie ++space++, um die Simulation zu beenden.

## Verwandte Seiten

- [Unterbauteile](subparts.md): die Hilfskontakte der Schutzgeräte.
- [Überlast und Zerstörung](damage.md): was passiert, wenn der Schutz fehlt.
- [Stern-Dreieck-Anlauf](star-delta.md): ein Motorschutzschalter in einer Motorsteuerung.
- [Elektrische Bauteile](parts.md): alle Schutzgeräte der Bibliothek.
