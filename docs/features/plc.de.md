---
title: "SPS"
description: "Eine SPS simulieren: CPU und I/O-Baugruppen im Schaltplan, eine Symboltabelle, Programme in KOP, FUP, GRAFCET und Strukturiertem Text, ein fester Zyklus, Beobachten und Forcen."
---

# SPS

Mit der Funktion **SPS** steuert eine speicherprogrammierbare Steuerung Ihren Steuerstromkreis. Eine SPS liest Eingänge, führt ihr Programm aus und schaltet Ausgänge. Sie setzen die CPU und ihre I/O-Baugruppen auf das Elektrik-Blatt, geben den Adressen in der **Symboltabelle** Namen und zeichnen das Programm im **Kontaktplan** (KOP) oder im **Funktionsplan** (FUP) auf eigenen **Programmblättern**. Seit Version 0.19 kann das Programm auch **GRAFCET**-Ablaufketten und Bausteine in **Strukturiertem Text** (ST) enthalten. Beim Simulieren zeigt das Programm den Stromfluss und die Werte, und Sie können Eingänge und Ausgänge forcen.

<figure markdown="span">
  ![Das Programmblatt PLC A1 des Beispiels Stern-Dreieck mit SPS, während der Motor im Stern läuft: die leitenden Kontakte und Spulen sind grün, der TON zeigt seine abgelaufene Zeit](../assets/media/light/plc-monitor.png){ width="800" }
</figure>

## Das Wichtigste

- **SPS-Hardware**: CPU 24 V DC, Eingabebaugruppe DI 8, Transistor-Ausgabebaugruppe DQ 8 (0,5 A), Relais-Ausgabebaugruppe DQ 4, Analogbaugruppen AI 2 und AQ 2 (0–10 V).
- **Adressen** wie an einer echten SPS: `%I0.0`, `%Q1.7`, `%M0.0`, Wörter `%IW64`, Doppelwörter `%MD8`.
- **Symboltabelle** je CPU, mit einem Klick aus der Verdrahtung gefüllt.
- **KOP und FUP**: Kontakte, Spulen, Setz- und Rücksetzspulen, Flanken, TON, TOF, TP, CTU, CTD, CTUD, SR, RS, Vergleicher, Rechenbausteine, MOVE, NORM_X und SCALE_X.
- **GRAFCET** (IEC 60848): Schritte, Transitionen, Aktionen N, S, R, P1, P0, D und L, Alternativ- und Parallelverzweigungen, Sprünge; die Schrittvariablen `X3` und `X3.T`.
- **Strukturierter Text** (IEC 61131-3): ST-Bausteine mit IF, CASE, FOR, WHILE, REPEAT, Zeiten und Zählern, und ein ST-Editor mit Vervollständigung und aktuellen Werten.
- **Fester Zyklus**: Eingänge lesen, Netzwerke ausführen, Ausgänge schreiben. Tests und Bewertungen ergeben immer dasselbe.
- **Beobachten und Forcen** während der Simulation, RUN/STOP und SPS-Operanden im Oszilloskop.
- **I/O-Liste** im Druck, als PDF, Excel und CSV.

## Die Hardware

Die SPS-Bauteile stehen in der Standardbibliothek **Elektrik-Grundlagen**, Kategorie **SPS**. Setzen Sie sie auf ein Elektrik-Blatt und verdrahten Sie sie wie andere Bauteile.

| Bauteil | Was es tut |
|---|---|
| SPS-CPU 24 V DC | Führt das Programm aus. Versorgung an L+ und M. Sie läuft erst ab 19,2 V; darunter ist sie in STOP. Parameter **Zykluszeit**, 1 bis 1000 ms, Vorgabe 10 ms. LEDs für RUN, STOP und Forcen. |
| SPS-Eingabebaugruppe DI 8 × 24 V DC | 8 Eingänge: 1 ab 15 V, 0 unter 5 V. |
| SPS-Ausgabebaugruppe DQ 8 × 24 V DC 0,5 A | 8 Transistorausgänge mit eigener Versorgung L+ und M. Bei Überlast über 0,5 A schaltet der Ausgang nach 10 ms ab. |
| SPS-Ausgabebaugruppe DQ 4 × Relais | 4 Relaiskontakte (n.11 bis n.14). Sie schließen 10 ms, nachdem der Ausgang 1 wird, und öffnen 5 ms, nachdem er 0 wird. |
| SPS-Analogeingabebaugruppe AI 2 × 0–10 V | 0 bis 10 V ergeben 0 bis 27648. |
| SPS-Analogausgabebaugruppe AQ 2 × 0–10 V | 0 bis 27648 ergeben 0 bis 10 V. |

Die CPU und ihre Baugruppen sind **ein Betriebsmittel** mit einem BMK, zum Beispiel **A1**. Eine neue Baugruppe gehört zur einzigen CPU des Blocks und erhält die nächste freie **Anfangsadresse** (digital ab 0, analog ab 64). Sie können die Anfangsadresse in **Eigenschaften** ändern. Auf dem Blatt zeigt jeder Kanal seine Adresse und sein Symbol, zum Beispiel `%I0.0 Stop`.

<figure markdown="span">
  ![Das Elektrik-Blatt des Beispiels: die SPS A1 mit CPU, DI 8 und DQ 4 Relais, die I/O-Beschriftungen an den Kanälen](../assets/media/light/plc-hardware.png){ width="800" }
</figure>

Ein Rechtsklick auf die CPU bietet **Neues SPS-Programmblatt** und **Symboltabelle**.

<figure markdown="span">
  ![Das Kontextmenü der CPU A1 mit Neues SPS-Programmblatt und Symboltabelle](../assets/media/light/plc-cpu-menu.png){ width="400" }
</figure>

## Adressen

| Adresse | Bedeutung |
|---|---|
| `%I0.0` | Eingangsbit: Byte 0, Bit 0 |
| `%Q1.7` | Ausgangsbit: Byte 1, Bit 7 |
| `%M0.0` | Merkerbit: Speicher in der CPU |
| `%IW64`, `%QW64`, `%MW10` | Wort (INT); die Bytenummer ist gerade |
| `%MD8` | Doppelwort (REAL); die Bytenummer ist durch 4 teilbar |

Bytes gehen von 0 bis 127, Bits von 0 bis 7. Wörter und Bits eines Bereichs überlappen: `%MW0` enthält `%M0.0` bis `%M1.7`. Deutsche Steuerungen schreiben E und A statt I und Q; Circuit Simulator schreibt immer `%I` und `%Q`. Sie können eine Adresse ohne `%` tippen, zum Beispiel `E0.1` (oder `I0.1`): Sie wird als `%I0.1` gespeichert, und die Eigenschaften oder die Statusleiste sagen es.

Außerhalb des Programms (Oszilloskop, Skripte, Stimulusdateien) nennen Sie einen Operanden mit dem BMK der CPU davor: `A1.%Q0.0`, oder mit einem Symbol in doppelten Anführungszeichen: `A1."K1_Line"`.

Im Programm können Sie auch `TRUE`, `FALSE`, Zahlen und Zeiten wie `T#5s`, `T#500ms` oder `T#1m30s` schreiben.

## Symboltabelle

Ein Symbol gibt einer Adresse einen Namen, zum Beispiel `Start` für `%I0.1`. Sie öffnen die Tabelle mit **Symboltabelle** an der CPU.

<figure markdown="span">
  ![Das Panel Symboltabelle von A1 mit acht Symbolen, Adressen, Typen und Kommentaren](../assets/media/light/plc-symbol-table.png){ width="800" }
</figure>

- Die Spalten sind **Name**, **Adresse**, **Typ** und **Kommentar**. Der Typ folgt aus der Adresse.
- **Hinzufügen** legt ein Symbol auf dem ersten freien Merkerbit an; **Entfernen** entfernt die ausgewählten in einem Rückgängig-Schritt. Elemente, die ein entferntes Symbol noch nennen, behalten den Namen, in der Warnfarbe gezeichnet.
- Solange die Tabelle leer ist, sagt ein Hinweis, wie Sie beginnen.
- **Symbole aus Verdrahtung** legt für jeden verdrahteten Kanal ohne Symbol eines an, benannt nach dem Betriebsmittel am anderen Ende, zum Beispiel `K1`.

Ein Symbolname besteht aus den Buchstaben A bis Z, Ziffern und `_`, höchstens 64 Zeichen. Er beginnt nicht mit einer Ziffer. Namen und Adressen sind je CPU eindeutig. Wenn Sie ein Symbol umbenennen, folgt jeder Operand des Programms.

## Programmblätter und Netzwerke

Jede CPU hat ein oder mehrere **Programmblätter**. Am schnellsten beginnen Sie mit **Neues SPS-Projekt** auf der Startseite oder **Datei › Neu › SPS-Projekt**: Es setzt eine 24-V-DC-Versorgung, eine CPU, eine DI 8 und eine DQ 8 mit bereits verdrahtetem L+ und M und öffnet das Programmblatt der CPU; **Starten** schaltet die CPU sofort in RUN. In einem Projekt legen Sie ein Programmblatt mit **Neues SPS-Programmblatt** im Kontextmenü der CPU an oder auf einem Programmblatt mit **Einfügen › Netzwerk › Neues SPS-Programmblatt**. Auf einem Programmblatt wechseln das Menüband und der Bauteilbrowser in die Domäne **SPS**.

<figure markdown="span">
  ![Das Programmblatt PLC A1 mit fünf KOP-Netzwerken und dem SPS-Menüband mit den Gruppen Kontaktplan, Bausteine und Netzwerk](../assets/media/light/plc-program-sheet.png){ width="800" }
</figure>

Ein **Netzwerk** ist eine Gruppe verbundener Elemente. Die CPU führt die Netzwerke ihrer Programmblätter in der Reihenfolge der Seiten aus, auf jedem Blatt von oben nach unten, dann von links nach rechts. **Neues Netzwerk** setzt eine neue linke und rechte Stromschiene unter das letzte Netzwerk.

### Kontaktplan (KOP)

Ein KOP-Netzwerk beginnt an der **linken Stromschiene**. Kontakte in Reihe sind UND, Kontakte parallel sind ODER; die Spule steht rechts. Der Tab **Einfügen** hat die Gruppen:

- **Kontaktplan**: Linke Stromschiene, Schliesser, Öffner, Spule, Kontakt parallel; der Pfeil einer Schaltfläche listet alle ihre Elemente: *Rechte Stromschiene* unter Linke Stromschiene, die Flankenkontakte unter Schliesser, *Negierte Spule*, *Setzspule* und *Rücksetzspule* unter Spule;
- **Bausteine**: TON (TOF, TP), CTU (CTD, CTUD), R_TRIG (F_TRIG), SR (RS);
- **Netzwerk**: Neues Netzwerk, Neues SPS-Programmblatt.

**Kontakt parallel** legt einen ODER-Zweig an, zum Beispiel die Selbsthaltung eines Starttasters. Wählen Sie einen oder mehrere Kontakte eines Strompfads aus und klicken Sie dann auf **Kontakt parallel**. Oder klicken Sie die Kontakte mit der rechten Maustaste an und wählen Sie **Kontakt parallel**. Ein neuer Schliesser kommt darunter, um sie herum verdrahtet, und ist ausgewählt, damit Sie gleich seinen Operanden eingeben.

Ein KOP-Netzwerk muss aus Reihen- und Parallelschaltungen bestehen. Eine Brücke zwischen zwei Zweigen verhindert den Start der Simulation, und das Panel Meldungen zeigt, wo sie liegt.

### Funktionsplan (FUP)

Im FUP verdrahten Sie Bausteine: UND, ODER, XOR, NICHT, Vergleicher (EQ, NE, GT, GE, LT, LE), Rechnen (ADD, SUB, MUL, DIV, LIMIT), MOVE, NORM_X, SCALE_X, Zeiten und Zähler. **Variable lesen** bringt einen Operanden ins Netzwerk, **Variable schreiben** schreibt ein Ergebnis. Der Tab **FUP** hat die Gruppen **Bitverknüpfung** (UND, ODER, XOR, NICHT), **Funktionen** (Vergleicher, Rechnen, MOVE, NORM_X, SCALE_X), **Variablen** (Variable lesen, Variable schreiben) und **Netzwerk** (**Leitung**). Eine Suche nach **FUP** im Bauteilbrowser listet alle FUP-Elemente. Ein FUP-Netzwerk läuft in der Reihenfolge seines Datenflusses.

Seit 0.21 darf ein FUP-Netzwerk eine **Rückführung** haben: Bausteine, die sich gegenseitig speisen, oder ein Baustein, der seinen eigenen Eingang speist. Dafür brauchen Sie keine Markierung. Die CPU schneidet die Schleife bei ihrem ersten Baustein auf (dem obersten auf dem Blatt; bei gleicher Höhe dem linken). Der Eingang dieses Bausteins, der aus der Schleife kommt, liest den Wert des **letzten** SPS-Zyklus. Eine Schleife aus ADD 1 und MOVE zählt also pro SPS-Zyklus um eins hoch. Das Panel Meldungen zeigt beim Baustein und bei den Leitungen der Schleife die Info *Rückführung, einen SPS-Zyklus später gelesen*, und während die Simulation läuft, zeigt der Eingang ein kleines Schild **Rückführung**. Ein KOP-Netzwerk darf eine solche Schleife weiterhin nicht enthalten.

<figure markdown="span">
  ![Eine FUP-Schleife auf dem Programmblatt PLC A1 während der Simulation: MOVE speist den Eingang IN1 von ADD zurück, der das Schild Rückführung zeigt; das Panel Meldungen zeigt die Info Rückführung, einen SPS-Zyklus später gelesen](../assets/media/light/plc-fbd-feedback.png){ width="800" }
</figure>

### Operanden

Jeder Kontakt, jede Spule und jede Variable hat in **Eigenschaften** den Parameter **Operand**. Geben Sie eine Adresse oder ein Symbol ein; das Feld schlägt die Symbole der CPU vor. Die Vorgabezeit **PT** eines Zeitglieds nimmt Sekunden (`5`), `500 ms` oder eine IEC-Zeit wie `T#5s` oder `T#1m30s`.

Ein Name, der noch nicht in der Symboltabelle steht, zum Beispiel `Lampe`, bleibt erhalten. Das Blatt zeichnet ihn in der Warnfarbe, und **Eigenschaften** zeigt *Lampe steht nicht in der Symboltabelle; bis dahin weist Ausführen das Programm zurück.* mit der Schaltfläche **Lampe zur Symboltabelle hinzufügen**, die ihn als BOOL-Merker anlegt. Ändern Sie seine Adresse in der Symboltabelle, wenn er ein Eingang oder Ausgang ist.

Doppelklicken Sie auf ein Element, um seinen Operanden direkt zu bearbeiten; bei einem Zeitglied bearbeitet das Feld **PT**, bei einem Zähler **PV**. Das Feld öffnet sich über dem Operandentext und folgt dem Blatt, wenn Sie zoomen oder verschieben. ++enter++ übernimmt den Text, ++"Esc"++ bricht ab; ein Klick daneben schließt das Feld. Ein Text, den das Feld zurückweist, bleibt darin stehen, rot markiert, mit dem Grund im Tooltip und in der Statusleiste.

Wählen Sie einen Kontakt, eine Spule, eine Variable oder eine GRAFCET-Aktion aus: Die anderen Elemente auf demselben Blatt, die denselben Operanden verwenden, erhalten einen Hintergrund und eine gestrichelte Linie vom ausgewählten Element. Ein Symbol und seine Adresse gelten als derselbe Operand.

<figure markdown="span">
  ![Das Programmblatt PLC A1 mit ausgewählter Spule K1_Line: Die vier Kontakte K1_Line auf demselben Blatt haben einen Hintergrund und eine gestrichelte Linie von der Spule](../assets/media/light/plc-operand-links.png){ width="800" }
</figure>

### GRAFCET und Strukturierter Text

Der Tab **GRAFCET / ST** eines Programmblatts hat **Neue GRAFCET-Ablaufkette**, **Schritt anhängen** (Taste ++n++), die GRAFCET-Elemente und **Neuer ST-Baustein**. Eine Ablaufkette und jeder ST-Baustein sind eigene Netzwerke; sie teilen sich ein Blatt mit KOP- und FUP-Netzwerken, dürfen sie aber nicht berühren.

<figure markdown="span">
  ![Der Tab GRAFCET / ST mit den Gruppen GRAFCET und ST](../assets/media/light/grafcet-ribbon.png){ width="800" }
</figure>

- [GRAFCET](../plc/grafcet.md): Schritte, Transitionen, Weiterschaltbedingungen, Aktionen, Verzweigungen, Sprünge und wie eine Ablaufkette abläuft.
- [Strukturierter Text](../app/structured-text.md): der ST-Baustein, der ST-Editor und die ST-Sprache dieser Version.

## Der Zyklus

Die CPU arbeitet in einem festen **Zyklus**: Sie liest alle Eingänge, führt alle Netzwerke der Reihe nach aus und schreibt alle Ausgänge. Die **Zykluszeit** legt fest, wie oft. Eine Änderung an einem Eingang erreicht einen Ausgang spätestens nach einer Zykluszeit und einem Simulationsschritt. Der Zyklus selbst braucht keine Zeit, daher ergibt ein Projekt immer dasselbe.

## RUN, STOP und Kaltstart

Die CPU startet in RUN. Klicken Sie während der Simulation auf die CPU im Elektrik-Blatt, oder klicken Sie auf den Schalter **Simulation › SPS › SPS RUN/STOP**. Der Schalter ist im Tab Simulation eines Programmblatts und, solange das Projekt eine CPU hat, der Elektrik-Blätter. Er ist gedrückt, solange die CPU auf RUN steht; sein Tooltip zeigt die Stellung (*A1 steht auf RUN. Klicken, um auf STOP zu schalten.*). Er schaltet die CPU des gezeigten Programmblatts, sonst die ausgewählte oder die einzige CPU.

In STOP sind alle Ausgänge 0; die Eingänge werden weiter gelesen. Ein Programmblatt einer CPU in STOP zeigt oben rechts das Schild **A1: STOP** (**A1: STOP - keine Versorgung** ohne genügend Versorgungsspannung, **A1: STOP - Zykluszeit überschritten** nach einem zu langen Zyklus) und zeichnet das ganze Programm grau: nichts leitet. Der Wechsel von STOP nach RUN ist ein **Kaltstart**: Merker, Zeiten, Zähler und Flanken beginnen wieder bei 0. Eine CPU ohne genügend Versorgungsspannung bleibt auch auf RUN in STOP: Das Panel Meldungen zeigt eine Warnung, die sagt, dass eine 24-V-DC-Versorgung an L+ und M gehört, und der Tooltip des Schalters RUN/STOP sagt dasselbe.

<figure markdown="span">
  ![Das Programmblatt SPS A1 mit der CPU in STOP: das Schild A1: STOP oben rechts, alle Netzwerke grau](../assets/media/light/plc-stop-badge.png){ width="800" }
</figure>

**Extras › SPS** hat die SPS-Befehle an einem Ort: Neues SPS-Programmblatt, Neues Netzwerk, Neue GRAFCET-Ablaufkette, Neuer ST-Baustein, ST prüfen, Symbole aus Verdrahtung, SPS RUN/STOP, Alles Forcen aufheben, die Panels Symboltabelle und ST-Editor und **I/O-Liste...**. Ein Eintrag, der gerade nicht ausführbar ist, ist grau; sein Tooltip sagt, warum.

<figure markdown="span">
  ![Das Menü Extras › SPS](../assets/media/light/plc-tools-menu.png){ width="600" }
</figure>

## Beobachten

Während die Simulation läuft:

- Kontakte und Spulen, die Strom führen, sind durchgezogen grün mit hellem Hintergrund; die anderen sind gestrichelt blau;
- Wörter und Gleitkommazahlen zeigen ihren Wert in einem Schild, zum Beispiel die abgelaufene Zeit eines Zeitglieds;
- die Symboltabelle hat die Spalte **Beobachten** mit dem Wert jedes Symbols.

## Forcen

**Forcen** hält einen Eingang oder Ausgang auf einem Wert, egal was die Schaltung oder das Programm tut.

- Rechtsklick auf einen Kontakt, eine Spule oder eine Variable: **Stop (%I0.0) auf 0 forcen** (oder auf 1), **Forcen von Stop (%I0.0) aufheben**. Eine Adresse ohne Symbol steht allein (**%Q0.1 auf 1 forcen**).
- Oder geben Sie in der Spalte **Forcen** der Symboltabelle einen Wert ein, oder verwenden Sie ihre Schaltflächen **Forcen** und **Forcen aufheben**.
- **Alles Forcen aufheben** hebt jedes Forcen der CPU auf. Es steht im Kontextmenü, unter **Simulation › SPS**, unter **Extras › SPS** und unter der Symboltabelle.

Ein geforcter Eingang wird vor dem Programm gesetzt, ein geforcter Ausgang danach. Merker lassen sich nicht forcen. Ein geforcter Operand zeigt ein **F**; die Statusleiste zeigt **Forcen aktiv**, und die Force-LED der CPU leuchtet. Ein Klick auf **Forcen aktiv** öffnet die Symboltabelle mit **Nur geforcte**: Sie listet nur die geforcten Symbole, geforcte Adressen ohne Symbol stehen unter der Tabelle. Jedes Forcen endet, wenn die Simulation stoppt. Forcen und RUN/STOP werden wie Ihre anderen Bedienungen aufgezeichnet und wiedergegeben.

<figure markdown="span">
  ![Der Eingang %I0.0 auf 0 geforct: der Kontakt zeigt die Markierung F, die Statusleiste zeigt Forcen aktiv](../assets/media/light/plc-forcing.png){ width="800" }
</figure>

<figure markdown="span">
  ![Die Symboltabelle nach einem Klick auf Forcen aktiv: Nur geforcte ist an, sie listet nur die geforcten Symbole](../assets/media/light/plc-forced-only.png){ width="600" }
</figure>

## Oszilloskop

**A1.%Q0.1 zum Oszilloskop hinzufügen** im Kontextmenü oder **Zum Oszilloskop hinzufügen** in der Symboltabelle zeichnet einen Operanden auf, auch bei gestoppter Simulation (die Spur füllt sich ab dem nächsten Start). Ein Bit ist eine Logikspur, ein Wort eine Zahlenspur. Seit Version 0.19 werden diese Spuren mit dem Projekt gespeichert. GRAFCET-Schritte kommen als `A1.X3` und `A1.X3.T` ins Oszilloskop.

<figure markdown="span">
  ![Das Oszilloskop mit den Spuren A1.%Q0.1 und A1.%Q0.2: 5 s Stern, dann Dreieck](../assets/media/light/plc-scope.png){ width="800" }
</figure>

## Prüfungen

Diese Fehler verhindern den Start der Simulation: ein KOP-Netzwerk, das nicht aus Reihen- und Parallelschaltungen besteht, eine Schleife in einem KOP-Netzwerk, ein Element ohne Operand, ein unbekannter Operand, eine FUP-Verbindung, die von zwei Ausgängen getrieben wird, und (seit 0.21) ein Operand, der **an mehr als einer Stelle geschrieben** wird: zwei Spulen, eine Spule und eine Variable schreiben, eine Spule und eine GRAFCET-Aktion, eine Spule und ein ST-Baustein, zwei ST-Bausteine oder zwei Ablaufketten. Schreiben Sie den Operanden an einer Stelle und verknüpfen Sie die Bedingungen dort (parallele Kontakte für ODER); die Meldung nennt das Symbol mit seiner Adresse, zum Beispiel *Motor (%Q0.0)*. Setzspulen und Rücksetzspulen dürfen einen Operanden untereinander und mit einer Spule teilen. Die Aktionen N, D und L der Schritte einer Ablaufkette werden ODER-verknüpft und gelten als eine Stelle.

Diese Warnungen stehen in **Projekteinstellungen**, Tab **ERC**, wo Sie jede auf Aus, Info, Warnung oder Fehler stellen: *SPS-Programmblatt ohne CPU*, *SPS-Operand mit falschem Typ*, *SPS-Adresse ohne I/O-Baugruppe*, *SPS-I/O-Baugruppen auf denselben Adressen*, und seit 0.19 die Warnungen zu GRAFCET und ST *GRAFCET-Ablaufkette ohne Anfangsschritt*, *GRAFCET-Schritt, zu dem keine Transition führt*, *GRAFCET-Transition ohne Weiterschaltbedingung*, *SPS-Symbol mit dem Namen eines GRAFCET-Schritts* und *ST-CASE-Marke doppelt abgedeckt*.

Freie Kanäle einer Baugruppe ohne Leitung melden keinen offenen Anschluss.

Die Prüfungen von Ablaufketten und ST-Bausteinen stehen auf den Seiten [GRAFCET](../plc/grafcet.md#prufungen) und [Strukturierter Text](../app/structured-text.md#prufungen).

## I/O-Liste

Die **I/O-Liste** hat eine Zeile je Kanal einer Baugruppe: Adresse, Symbol, Typ, Kommentar, Baugruppe, Anschluss, angeschlossenes Betriebsmittel und Ort. Ihre Seiten folgen im Druck und im PDF auf die Stückliste und die Verbindungsliste. **Extras › SPS › I/O-Liste...** öffnet **Datei › Berichte exportieren...** mit dem Bericht **I/O-Liste** (CSV oder Excel); **Stückliste, Verbindungsliste und I/O-Liste** schreibt alle drei in eine Excel-Arbeitsmappe. Auf der Kommandozeile: `CircuitSimCli --project mein.csim --export-report plcio io.xlsx`.

<figure markdown="span">
  ![Die I/O-Liste des Beispiels mit 12 Zeilen](../assets/media/light/plc-io-list.png){ width="800" }
</figure>

## KI-Assistent

Auf einem Programmblatt liest der KI-Assistent das Programm als Text (zum Beispiel `%Q0.0 := (%I0.1 OR %Q0.0) AND %I0.0`), die Symboltabelle und die I/O-Liste. Er legt Symbole und Netzwerke an und setzt und verdrahtet Kontakte, Spulen und Bausteine, alles als eine KI-Änderung, die Sie annehmen oder verwerfen. Er baut auch GRAFCET-Ablaufketten, schreibt ST-Bausteine und prüft Weiterschaltbedingungen und ST-Code, bevor er sie verwendet. In einer Übung im Modus **Tutor** erklärt er das Programm, forct aber nicht und liest keine aktuellen Werte. Siehe [KI-Assistent](../app/ai-assistant.md).

## Beispiel

- **Datei › Beispiel öffnen › SPS › Stern-Dreieck mit SPS**: der Stern-Dreieck-Anlauf mit der SPS A1 (DI 8, DQ 4 Relais) und fünf KOP-Netzwerken. Das Tutorial [Stern-Dreieck mit SPS](../plc/star-delta-on-a-plc.md) führt durch das Beispiel.
- **Datei › Beispiel öffnen › SPS › Fußgängerampel (GRAFCET)**: eine Fußgängerampel als eine GRAFCET-Ablaufkette. Das Tutorial [Eine Fußgängerampel in GRAFCET](../plc/pedestrian-crossing-grafcet.md) führt durch das Beispiel.
- **Datei › Beispiel öffnen › SPS › Füllstand eines Behälters (ST)**: eine Pumpensteuerung mit Hysterese und Trockenlaufalarm in einem ST-Baustein (siehe [Strukturierter Text](../app/structured-text.md#das-beispiel-fullstand-eines-behalters-st)).

## Lizenz

Öffnen, Ansehen, Simulieren, Beobachten, Forcen, RUN/STOP, Tests, Bewertungen und das Prüfen von ST-Code sind frei. Zum Bearbeiten von Programmblättern (auch GRAFCET-Ablaufketten und ST-Bausteinen) und der Symboltabelle und zum Setzen von SPS-Hardware brauchen Sie eine Lizenz mit der Funktion **SPS**. Die Funktion kostet nichts (Preis *Kostenlos*), braucht aber eine Lizenzdatei: **Hilfe › Lizenz...** in der App. Ohne sie sind **Neues SPS-Projekt** und die Schaltflächen der SPS-Elemente grau, mit dem Grund als Tooltip. Die elektrische Schaltung bleibt bearbeitbar, ein Projekt mit SPS ist also nie nur zur Ansicht. Ausnahme ist die Fassung für Lernende einer Übung: Ihre nicht gesperrten Programmblätter und ihre Symboltabelle lassen sich ohne Lizenz bearbeiten (siehe [Übungen](../app/exercises.md#ubungen-zu-einem-sps-programm)).

## Verwandte Seiten

- [SPS-Übersicht](../plc/index.md): die SPS-Domäne in Kürze.
- [Stern-Dreieck mit SPS](../plc/star-delta-on-a-plc.md): das Tutorial.
- [GRAFCET](../plc/grafcet.md) und [Strukturierter Text](../app/structured-text.md): die beiden anderen Sprachen.
- [Eine Fußgängerampel in GRAFCET](../plc/pedestrian-crossing-grafcet.md): das GRAFCET-Tutorial.
- [Digitale Logik](../logic/index.md): Logikschaltungen mit Schnittstellenpaaren, eine Alternative zur SPS.
- [Oszilloskop und Zeitdiagramm](../app/scope-and-timing-diagram.md): Signale über die Zeit aufzeichnen.
