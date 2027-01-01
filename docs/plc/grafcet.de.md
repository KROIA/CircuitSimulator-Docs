---
title: "GRAFCET"
description: "Einen Ablauf als GRAFCET-Ablaufkette (IEC 60848) auf einem SPS-Programmblatt zeichnen: Schritte, Transitionen, Aktionen mit Bestimmungszeichen, Verzweigungen, Parallelbalken und Sprünge; Weiterschaltbedingungen, Schrittvariablen, wie eine Ablaufkette abläuft, Beobachten und Prüfungen."
---

# GRAFCET

**GRAFCET** (IEC 60848) stellt einen Ablauf als Ablaufkette dar. Die Maschine ist in einem **Schritt**. Eine **Transition** schaltet sie zum nächsten Schritt weiter, wenn ihre Bedingung wahr ist. Jeder Schritt kann mit **Aktionen** Ausgänge schalten. In Circuit Simulator zeichnen Sie eine Ablaufkette auf ein Programmblatt einer CPU. Die CPU führt sie in ihrem SPS-Zyklus aus, zusammen mit ihren Netzwerken in KOP, FUP und ST.

Neu bei GRAFCET? Beginnen Sie mit dem Tutorial [Eine Fußgängerampel in GRAFCET](pedestrian-crossing-grafcet.md) und kommen Sie dann für die Einzelheiten hierher zurück.

<figure markdown="span">
  ![Das Programmblatt PLC A1 des Beispiels Fußgängerampel (GRAFCET) während der Simulation: die aktiven Schritte X2 und X4 haben eine Marke, die wartenden Transitionen sind gelb](../assets/media/light/grafcet-monitor.png){ width="800" }
</figure>

## Bevor Sie beginnen

- Circuit Simulator 0.19 oder neuer.
- Eine CPU mit einem Programmblatt (siehe [SPS](../features/plc.md#programmblatter-und-netzwerke)).
- Öffnen, Simulieren, Beobachten und Forcen sind frei. Zum Zeichnen oder Ändern einer Ablaufkette brauchen Sie eine Lizenz mit der Funktion **SPS**. Sie kostet zurzeit nichts (Preis *Kostenlos*), braucht aber eine Lizenzdatei: **Hilfe › Lizenz...** in der App.

## Der Tab GRAFCET / ST

Auf einem Programmblatt hat das Menüband den Tab **GRAFCET / ST**, nach **FUP**. Während die Simulation läuft, ist er ausgeblendet, denn dann lässt sich das Programm nicht ändern.

<!-- shot: grafcet-ribbon -->
<figure markdown="span">
  ![Der Tab GRAFCET / ST: die Gruppe GRAFCET mit Neue GRAFCET-Ablaufkette, Schritt anhängen, Rücksprung, Alternativverzweigung, Anfangsschritt, Schritt, Transition, Aktion, Parallelbalken und Sprung, und die Gruppe ST mit Neuer ST-Baustein und ST prüfen](../assets/media/light/grafcet-ribbon.png){ width="800" }
</figure>

| Schaltfläche | Was sie tut |
|---|---|
| **Neue GRAFCET-Ablaufkette** | Setzt einen Anfangsschritt, eine Transition und einen Schritt, schon verbunden, unter das unterste Element des Blatts. Der neue Schritt ist ausgewählt. Das Blatt muss zu einer CPU gehören. |
| **Schritt anhängen** (++n++) | Setzt die Ablaufkette unter dem ausgewählten Schritt (eine Transition und ein Schritt) oder der ausgewählten Transition (ein Schritt) fort. Der neue Schritt ist ausgewählt, Sie drücken also für den nächsten wieder ++n++. |
| **Rücksprung** | Schließt die Ablaufkette. Unter dem ausgewählten Schritt setzt er eine Transition und einen Sprung zurück zum Anfangsschritt, unter einer ausgewählten Transition nur den Sprung. |
| **Alternativverzweigung** | Setzt unter den ausgewählten Schritt eine ODER-Verzweigung: zwei Transitionen nebeneinander, jede gefolgt von einem neuen Schritt. Die Ablaufkette nimmt dann den einen oder den anderen Zweig. |
| **Anfangsschritt**, **Schritt**, **Transition**, **Sprung** | Setzen ein Element. |
| **Aktion** | Setzt eine Aktion mit dem Bestimmungszeichen N. Der kleine Pfeil listet alle Bestimmungszeichen: N, S, R, P1, P0, D und L. |
| **Parallelbalken** | Setzt einen Parallelbalken mit 2 Zweigen. Der kleine Pfeil hat die Balken mit 3 und 4 Zweigen. |
| **Neuer ST-Baustein** | Setzt einen neuen ST-Baustein (`ST1`, `ST2`, ...) unter das unterste Element des Blatts, wählt ihn aus und öffnet den ST-Editor, siehe [Strukturierter Text](../app/structured-text.md). |
| **ST prüfen** | Prüft den Text des ST-Bausteins im ST-Editor. Die Befunde sind im Editor markiert, die Statusleiste nennt ihre Anzahl. |

**Schritt anhängen**, **Rücksprung** und **Alternativverzweigung** stehen auch im Kontextmenü eines Schritts oder einer Transition.

Der **Bauteilbrowser** hat dieselben Elemente in der Bibliothek **SPS-Grundlagen**, Abschnitt **GRAFCET**.

Ist ein GRAFCET-Element ausgewählt oder der Tab **GRAFCET / ST** aktiv, öffnet ++f1++ diese Seite.

Schritt anhängen fügt am Ende einer Ablaufkette an. Geht das ausgewählte Element unten schon weiter, sagt das Panel **Meldungen** das. Für eine Verzweigung nehmen Sie **Alternativverzweigung**, für den Rücksprung **Rücksprung**.

## Elemente

| Element | Darstellung | Eigenschaften |
|---|---|---|
| **Anfangsschritt** | doppeltes Quadrat mit seiner Nummer | **Schrittnummer**. Er ist nach dem Start aktiv. |
| **Schritt** | Quadrat mit seiner Nummer | **Schrittnummer**, 0 bis 9999. |
| **Transition** | dicker Strich quer zur Verbindung, rechts die Weiterschaltbedingung | **Weiterschaltbedingung**: die Bedingung, die die Ablaufkette weiterschaltet. |
| **Aktion** | Kasten rechts neben einem Schritt: links das Bestimmungszeichen, rechts der Operand, darüber die Bedingung | **Bestimmungszeichen**, **Aktion**, **Zuweisungsbedingung**, **Zeit** (für D und L). |
| **Parallelbalken** | Doppellinie mit 2, 3 oder 4 Zweigen | keine |
| **Sprung** | Pfeil nach unten mit der Zielnummer | **Schrittnummer**: die Nummer des Schritts, bei dem die Ablaufkette weitergeht. |

Jeder Schritt und jede Transition hat oben einen Anschluss **IN** und unten einen Anschluss **OUT**. Ein Schritt hat rechts einen Anschluss **ACTION**.

Eine Schrittnummer muss in der CPU eindeutig sein, über alle ihre Programmblätter. Setzen Sie einen Schritt, dessen Nummer schon vergeben ist, nimmt er die nächste freie Nummer. Ein Schritt heißt `X` mit seiner Nummer: Schritt 3 ist `X3`.

Doppelklicken Sie auf einen Schritt, um seine Nummer direkt zu ändern, auf einen Sprung für seinen Zielschritt und auf eine Transition für ihre Weiterschaltbedingung. Ein Text, der nicht angenommen wird, bleibt rot markiert im Feld; den Grund zeigen der Tooltip und die Statusleiste.

## Verbindungen

Sie verbinden die Elemente mit Leitungen, wie im KOP:

| Verbindung | So zeichnen Sie sie |
|---|---|
| **Folge** | OUT eines Schritts an IN einer Transition, und OUT der Transition an IN des nächsten Schritts |
| **Alternativverzweigung** | OUT eines Schritts an IN mehrerer Transitionen; die Ablaufkette nimmt den Zweig, dessen Transition schaltet. **Alternativverzweigung** zeichnet sie für Sie. |
| **Alternativzusammenführung** | OUT mehrerer Transitionen an IN eines Schritts oder an einen Sprung |
| **Parallelverzweigung** | OUT einer Transition an die Oberseite eines Parallelbalkens, und die Unterseite des Balkens an IN mehrerer Schritte; alle diese Schritte werden zusammen aktiv |
| **Parallelzusammenführung** | OUT mehrerer Schritte an die Oberseite eines Parallelbalkens, und die Unterseite des Balkens an IN einer Transition; die Transition wartet, bis alle diese Schritte aktiv sind |
| **Sprung** | OUT einer Transition an einen Sprung; die Ablaufkette geht beim Schritt mit der Nummer des Sprungs weiter, auch auf einem anderen Programmblatt derselben CPU. **Rücksprung** zeichnet einen Sprung zurück zum Anfangsschritt. |

Eine Verbindung führt von einem Schritt zu Transitionen oder von Transitionen zu einem Schritt. Zwei Schritte oder zwei Transitionen an einer Leitung sind ein Fehler. Mehrere Schritte treffen nur über einen Parallelbalken auf eine Transition. Ein Parallelbalken hat höchstens 4 Zweige.

<figure markdown="span">
  ![Die Ablaufkette des Beispiels Fußgängerampel (GRAFCET) im Bearbeitungsmodus: eine Alternativverzweigung nach dem Anfangsschritt X0, eine Parallelverzweigung in den Zweig der Autos und den der Fußgänger, die Parallelzusammenführung und die Sprünge zurück zu Schritt 0](../assets/media/light/grafcet-chart.png){ width="800" }
</figure>

## Weiterschaltbedingungen

Die **Weiterschaltbedingung** einer Transition (in DIN EN 60848: Transitionsbedingung) ist eine Bedingung, geschrieben wie in [Strukturiertem Text](../app/structured-text.md):

| Weiterschaltbedingung | Schaltet, wenn |
|---|---|
| `Request AND NOT Night` | das Symbol `Request` 1 ist und `Night` 0 |
| `%I0.0` | der Eingang `%I0.0` 1 ist |
| `P(Start)` | `Start` von 0 auf 1 geht (steigende Flanke) |
| `N(Start)` | `Start` von 1 auf 0 geht (fallende Flanke) |
| `3s/X1` | Schritt 1 seit 3 s aktiv ist (`500ms/X7` für eine halbe Sekunde) |
| `Level > 80.0` | der Vergleich wahr ist |
| `1` | immer |

Das Feld prüft Ihren Text, wenn Sie es verlassen.

- Einen Text, den die CPU nicht lesen kann, markiert es rot, mit dem Grund als Tooltip, und speichert ihn nicht.
- Eine Adresse ohne `%` (`E0.1 AND NOT A0.0`) wird mit `%` gespeichert (`%I0.1 AND NOT %Q0.0`), und das Panel **Eigenschaften** sagt es.
- Ein Name, der noch nicht in der Symboltabelle steht, zum Beispiel in `Train AND Foo`, wird gespeichert. **Eigenschaften** zeigt *Foo steht nicht in der Symboltabelle; bis dahin weist Ausführen das Programm zurück.* mit der Schaltfläche **Foo zur Symboltabelle hinzufügen**.

Während Sie tippen, schlägt das Feld die Symbole, die freien Kanaladressen und die Schritte der CPU vor.

Eine Transition ohne Weiterschaltbedingung schaltet nie. Das Blatt zeigt `???` dort, wo ihre Weiterschaltbedingung steht, und **Meldungen** warnt davor. Schreiben Sie `1` für eine Transition, die immer schaltet.

## Aktionen

Eine Aktion gehört zum Schritt links von ihr. Schieben Sie sie neben den Schritt: Sie rastet am Anschluss ACTION des Schritts ein und verbindet sich selbst. Eine zweite Aktion desselben Schritts rastet rechts neben der ersten ein. Das Einrasten geht nur für Elemente, die nicht gedreht sind.

Das Feld **Aktion** enthält einen BOOL-Operanden: einen Ausgang (`%Q0.0`), einen Merker (`%M0.0`) oder ein Symbol davon. Eine Aktion kann keinen Eingang und kein Wort ansteuern.

Die Bestimmungszeichen folgen der IEC 61131-3 (AS):

| Bestimmungszeichen | Bedeutung |
|---|---|
| **N** kontinuierlich | Der Operand ist 1, solange der Schritt aktiv ist. |
| **S** speichernd setzen | Setzt den Operanden auf 1, wenn der Schritt aktiv wird. Er bleibt 1, bis eine Aktion R oder eine Rücksetzspule ihn zurücksetzt. |
| **R** speichernd rücksetzen | Setzt den Operanden auf 0, wenn der Schritt aktiv wird. |
| **P1** beim Aktivieren | Führt eine ST-Zuweisung aus, wenn der Schritt aktiv wird, zum Beispiel `Count := Count + 1`. |
| **P0** beim Deaktivieren | Führt eine ST-Zuweisung aus, wenn der Schritt inaktiv wird. |
| **D** verzögert | Der Operand ist 1, sobald der Schritt seit **Zeit** aktiv ist. |
| **L** zeitbegrenzt | Der Operand ist höchstens **Zeit** lang 1, nachdem der Schritt aktiv wurde. |

!!! note "Darstellung nach IEC 60848"
    In der Darstellung nach IEC 60848 sind P1 und P0 die speichernd wirkenden Aktionen beim Aktivieren (↑) und beim Deaktivieren (↓). D und L sind kontinuierlich wirkende Aktionen mit zeitabhängiger Zuweisungsbedingung.

Bei D und L steht die Zeit unter dem Aktionskasten, zum Beispiel `T#1s`.

Die **Zuweisungsbedingung** ist eine optionale Bedingung, geschrieben wie eine Weiterschaltbedingung. Die Aktion wirkt nur, solange sie wahr ist, zum Beispiel die Aktion `N Pump` mit der Bedingung `NOT Full`.

Steuern mehrere aktive Schritte einer Ablaufkette denselben Operanden mit N, D oder L an, ist der Operand 1, wenn einer von ihnen ihn ansteuert. Steuert ihn kein aktiver Schritt an, ist er 0.

Seit 0.21 ist eine KOP-Spule, eine ST-Zuweisung oder eine zweite Ablaufkette, die denselben Operanden schreibt, ein Fehler, und die Simulation startet nicht (siehe [Prüfungen](#prufungen)). Aktionen S und R sowie P1 und P0 sind speichernd; mit ihnen dürfen mehrere Schritte und eine Spule einen Operanden schreiben.

## Schrittvariablen

Jeder Schritt gibt zwei Operanden, die Sie überall im Programm verwenden können: in KOP-Kontakten, im FUP, in ST, in Weiterschaltbedingungen und in Bedingungen.

| Operand | Typ | Bedeutung |
|---|---|---|
| `X3` | BOOL | 1, solange Schritt 3 aktiv ist |
| `X3.T` | REAL | die Zeit in Sekunden, seit Schritt 3 aktiv wurde; 0, solange er inaktiv ist; sie zählt in ganzen SPS-Zyklen |

Außerhalb des Programms stellen Sie das BMK der CPU davor: `A1.X3`, `A1.X3.T`. Diese Namen verwenden Sie im Oszilloskop, in Skripten, in Stimulus-Dateien und in Tests (siehe [Signale und Messwerte](../reference/signals-and-measurements.md)).

Hat ein Symbol der CPU den Namen eines Schritts, zum Beispiel ein Symbol `X3`, gilt das Symbol, und **Meldungen** warnt davor.

## Wie eine Ablaufkette abläuft

Die CPU führt eine Ablaufkette an ihrer Stelle in der Reihenfolge der Netzwerke aus (Seitenreihenfolge, von oben nach unten, von links nach rechts), wie jedes andere Netzwerk. Ein KOP-Netzwerk nach der Ablaufkette sieht schon die neuen Schritte. Elemente, die ein Sprung verbindet, auch auf einem anderen Blatt, sind eine Ablaufkette.

In jedem SPS-Zyklus folgt die Ablaufkette den Regeln der IEC 60848:

1. **Start.** Nach einem Kaltstart (Start der Simulation oder STOP nach RUN) sind genau die Anfangsschritte aktiv.
2. **Freigegeben.** Eine Transition ist freigegeben, wenn alle Schritte direkt über ihr aktiv sind.
3. **Schalten.** Eine freigegebene Transition, deren Weiterschaltbedingung wahr ist, schaltet: Die Schritte über ihr werden inaktiv, die Schritte unter ihr werden aktiv.
4. **Gleichzeitig.** Alle Transitionen, die schalten können, schalten zusammen, auch beide Zweige einer Alternativverzweigung. Machen Sie deshalb die Weiterschaltbedingungen einer Alternativverzweigung gegenseitig ausschließend, wie das Beispiel mit `Request AND NOT Night` und `Night`.
5. **Aktivieren hat Vorrang.** Ein Schritt, der zugleich inaktiv und aktiv wird, bleibt aktiv.
6. **Flüchtige Schritte.** Nach einem Schalten prüft die Ablaufkette ihre Transitionen im selben SPS-Zyklus erneut, bis keine mehr schaltet. Ein Schritt, der nur für einen solchen Moment aktiv ist, ist **instabil**. Seine speichernden Aktionen (S, R, P1, P0) wirken; seine kontinuierlichen Aktionen (N, D, L) nicht.
7. **Stabile Situation.** Die kontinuierlichen Aktionen folgen den Schritten, die am Ende aktiv sind. Dann läuft das nächste Netzwerk.
8. **Flanken.** `P(a)` und `N(a)` sind nur in der ersten Prüfung eines SPS-Zyklus wahr. Ein Tastendruck kann also nicht zwei Transitionen nacheinander schalten.

Schalten die Transitionen fortlaufend im Kreis, zum Beispiel zwei Transitionen mit der Weiterschaltbedingung `1` in einem Ring, hält die Ablaufkette nach einer Anzahl Prüfungen an und behält ihre Schritte. **Meldungen** zeigt eine Warnung mit der CPU und den Schritten, zum Beispiel *SPS A1: die Ablaufkette erreicht keine stabile Situation: ihre Transitionen schalten fortlaufend im Kreis. Sie hält nach 3 Entwicklungen in einem SPS-Zyklus an, aktive Schritte: X1, X2.* Die CPU läuft weiter.

## Während die Simulation läuft

Solange die CPU in RUN ist, zeigt das Programmblatt, was die Ablaufkette tut. In STOP sind die Elemente schlicht gezeichnet.

- Ein **aktiver Schritt** hat einen hellgrünen Hintergrund und einen Punkt (die Marke) unter seiner Nummer. Links zeigt eine Zeitanzeige seine Zeit, zum Beispiel `2.4 s`.
- Eine **Transition** ist gelb, solange sie freigegeben ist und auf ihre Weiterschaltbedingung wartet. Grün (freigegeben und Bedingung wahr) erscheint nur in einer instabilen Ablaufkette, weil eine normale Transition sofort schaltet.
- Eine **wirkende Aktion** hat einen hellgrünen Hintergrund: eine Aktion N, solange ihr Schritt aktiv ist und ihre Bedingung gilt, eine Aktion D, sobald ihre Zeit um ist, eine Aktion L, bis ihre Zeit um ist. Eine speichernde Aktion (S, R, P1, P0) wird angezeigt, solange ihr Schritt aktiv ist.

Klicken Sie mit der rechten Maustaste auf einen Schritt und wählen Sie **A1.X3 zum Oszilloskop hinzufügen** oder **A1.X3.T zum Oszilloskop hinzufügen**. Das geht auch, solange die Simulation nicht läuft; die Spur füllt sich ab dem nächsten Start. Die Spur eines Schritts zeigt den ganzen Lauf, weil die Schrittbits ab dem Start der Simulation aufgezeichnet werden. Eine Schrittzeit wird ab dem Moment aufgezeichnet, in dem Sie sie hinzufügen. Seit 0.19 werden SPS-Spuren mit dem Projekt gespeichert. Schritte können nicht geforct werden; forcen Sie stattdessen die Eingänge (siehe [Forcen](../features/plc.md#forcen)).

<figure markdown="span">
  ![Das Kontextmenü eines aktiven Schritts während der Simulation, mit A1.X4 zum Oszilloskop hinzufügen und A1.X4.T zum Oszilloskop hinzufügen](../assets/media/light/grafcet-step-menu.png){ width="500" }
</figure>

Auch Aktionen und Transitionen haben ein Menü:

- Eine **Aktion** bietet ihren Operanden an wie eine Spule: **%Q0.1 auf 1 forcen**, **%Q0.1 auf 0 forcen**, **Forcen von %Q0.1 aufheben** (solange er geforct ist) und **A1.%Q0.1 zum Oszilloskop hinzufügen**. Bei einem Symbol nennen die Einträge das Symbol mit seiner Adresse, zum Beispiel **Motor (%Q0.0) auf 1 forcen**. Bei P1 und P0 ist der Operand das Ziel der Zuweisung. Ein Merker (`%M`) kann nicht geforct werden; er hat nur den Eintrag für das Oszilloskop.
- Eine **Transition** bietet dieselben Einträge für jeden Operanden ihrer Weiterschaltbedingung, der Reihe nach. Ein Schritt darin (`X3`) hat nur den Eintrag für das Oszilloskop, eine Schrittzeit (`3s/X1`) keinen.

Die Einträge für das Oszilloskop nennen jeden Operanden in der Schreibweise der CPU (BMK und Adresse), auch wenn die Ablaufkette ein Symbol verwendet.

<figure markdown="span">
  ![Das Kontextmenü der Transition Request AND NOT Night während der Simulation: auf 1 forcen, auf 0 forcen und zum Oszilloskop hinzufügen für A1.%I0.0 und für A1.%I0.1](../assets/media/light/grafcet-transition-menu.png){ width="500" }
</figure>

## Prüfungen

Beim Start der Simulation prüft die CPU ihre Ablaufketten. Diese Fehler verhindern den Start:

| Meldung (kurz) | Bedeutung |
|---|---|
| *diese GRAFCET-Elemente sind auf eine Weise verbunden, die ein GRAFCET nicht haben kann* | zwei Schritte oder zwei Transitionen an einer Leitung, ein fehlender Parallelbalken, oder eine Transition oder ein Sprung ohne Verbindung |
| *der Schritt ... ist mehrfach vorhanden* | zwei Schritte der CPU haben dieselbe Nummer |
| *die Schrittnummer ... ist ungültig* | die Nummer ist keine ganze Zahl von 0 bis 9999 |
| *der Sprung führt zu ..., aber kein Schritt dieser CPU hat diese Nummer* | die Nummer eines Sprungs nennt keinen Schritt |
| *die Aktion ... kann ... nicht ansteuern* | eine Aktion N, S, R, D oder L auf einem Eingang, einem Wort oder einem Schritt |
| *GRAFCET-Elemente oder ein ST-Baustein teilen sich ein Netzwerk mit anderen Elementen* | die Ablaufkette berührt Elemente in KOP oder FUP |
| *... wird an mehr als einer Stelle geschrieben* (seit 0.21) | die Ablaufkette und eine Spule, ein ST-Baustein oder eine andere Ablaufkette schreiben denselben Operanden; die Aktionen N, D und L einer Ablaufkette gelten als eine Stelle |

Diese sind Warnungen; die Simulation startet trotzdem:

| Meldung (kurz) | Bedeutung |
|---|---|
| *Diese Ablaufkette hat keinen Anfangsschritt* | nach dem Start ist keiner ihrer Schritte aktiv; ersetzen Sie ihren ersten Schritt durch einen **Anfangsschritt** (Bauteilbrowser, Gruppe GRAFCET) oder beginnen Sie die Ablaufkette mit **Neue GRAFCET-Ablaufkette** |
| *keine Transition führt zum Schritt ..., und er ist kein Anfangsschritt* | der Schritt wird nie aktiv |
| *diese Transition hat keine Weiterschaltbedingung* | sie schaltet nie |
| *das Symbol ... trägt den Namen eines Schritts* | der Name liest das Symbol, nicht den Schritt |

**Projekteinstellungen**, Tab **ERC**, listet diese Warnungen als *GRAFCET-Ablaufkette ohne Anfangsschritt*, *GRAFCET-Schritt, zu dem keine Transition führt*, *GRAFCET-Transition ohne Weiterschaltbedingung* und *SPS-Symbol mit dem Namen eines GRAFCET-Schritts*. Dort stellen Sie jede auf Aus, Info, Warnung oder Fehler.

Das Panel **Meldungen** zeigt jede Meldung an ihrem Element. Doppelklicken Sie auf die Zeile, um dorthin zu gehen.

## Dateien, Skripte und der KI-Assistent

- Projekte mit Ablaufketten oder ST-Bausteinen werden im Dateiformat 8 gespeichert. Versionen bis 0.18 können sie nicht öffnen. Ältere Projekte öffnen sich wie bisher.
- In einem Test gibt `test.plcStep('A1', 3)` 1 zurück, solange Schritt 3 von `A1` aktiv ist. `query.plcProgram` gibt eine Ablaufkette als Text aus. `plc.newChart`, `plc.appendStep`, `plc.loopToInitial` und `plc.alternativeBranch` bauen eine Ablaufkette aus einem Skript. Siehe [Testskripte](../app/test-scripts.md), [Automatisierung mit Skripten](../app/automation-with-scripts.md) und [Skript-API](../reference/script-api.md).
- Auf einem Programmblatt beginnt der [KI-Assistent](../app/ai-assistant.md) eine Ablaufkette, hängt Schritte an, setzt Aktionen und schreibt Weiterschaltbedingungen. Während das Projekt simuliert, liest er die aktiven Schritte. Alle Blätter des Projekts teilen sich einen Chat; beim Wechsel des Tabs bleibt er erhalten. In einer Übung im Tutor-Modus erklärt er eine Ablaufkette, ändert sie aber nicht.

## Wenn etwas nicht klappt

| Anzeichen | Bedeutung | Was Sie tun |
|---|---|---|
| **Neue GRAFCET-Ablaufkette** setzt nichts, und eine Meldung sagt, dass das Blatt zu keiner CPU gehört | Das Programmblatt hat keine CPU. | Legen Sie das Programmblatt mit **Neues SPS-Programmblatt** an (Kontextmenü der CPU oder **Einfügen › Netzwerk**). |
| Die Ablaufkette bleibt in ihrem Anfangsschritt | Die Weiterschaltbedingung ist falsch, oder die Transition ist nicht freigegeben. | Suchen Sie eine gelbe Transition: Sie wartet auf ihre Weiterschaltbedingung. |
| Beide Zweige einer Alternativverzweigung starten | Beide Bedingungen waren im selben SPS-Zyklus wahr. | Machen Sie sie gegenseitig ausschließend, zum Beispiel `a AND NOT b` und `b`. |
| Ein Ausgang bleibt nach seinem Schritt an | Er wurde mit S gesetzt. | Setzen Sie ihn in einem späteren Schritt mit einer Aktion R zurück. |
| Die Warnung *erreicht keine stabile Situation* | Transitionen schalten im Kreis. | Geben Sie einer von ihnen eine echte Bedingung, zum Beispiel eine Schrittzeit. |

## Verwandte Seiten

- [Eine Fußgängerampel in GRAFCET](pedestrian-crossing-grafcet.md): das Tutorial zu dieser Seite.
- [Strukturierter Text](../app/structured-text.md): Programmtext in derselben CPU.
- [SPS](../features/plc.md): Hardware, Symboltabelle, KOP, FUP, Forcen und die I/O-Liste.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): Schritte über die Zeit aufzeichnen.
