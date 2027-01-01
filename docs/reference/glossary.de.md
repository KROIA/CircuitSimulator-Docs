---
title: "Glossar"
description: "Kurze Erklärungen der Elektro- und App-Begriffe, die in dieser Dokumentation vorkommen."
---

# Glossar

Diese Seite erklärt die Begriffe, die in dieser Dokumentation und in der App vorkommen. Die Begriffe sind nach Themen gruppiert und innerhalb jeder Gruppe von A bis Z sortiert.

Zu jedem Begriff steht auch der englische Name. So finden Sie sich auch in der englischen App und in englischen Unterlagen zurecht.

## Schaltpläne und Betriebsmittel

Anschluss
:   Ein Verbindungspunkt eines Bauteils. Leitungen beginnen und enden an Anschlüssen.
    *Englisch:* Pin

Bauteil
:   Ein Element aus der Bibliothek, zum Beispiel eine Lampe, eine Schützspule oder eine Sicherung. Es bringt seine Anschlüsse, Parameter und sein Symbol mit.
    *Englisch:* Part

Betriebsmittel
:   Alles, was ein gemeinsames BMK trägt. Seine Funktionen, etwa Spule und Kontakte, sind eigene Symbole. Sie können sie überall platzieren, auch auf verschiedenen Blättern.
    *Englisch:* Device

Betriebsmittelkennzeichen (BMK)
:   Das Kennzeichen eines Betriebsmittels nach IEC 81346, zum Beispiel `-Q1` oder `-K1`. Alle Funktionen eines Betriebsmittels haben dasselbe BMK.
    *Englisch:* Device tag

Block
:   Eine Teilschaltung, die Sie einmal zeichnen und mehrfach platzieren. Die Definition enthält den gemeinsamen Inhalt. Jede platzierte Instanz hat eigene Parameterwerte und einen eigenen Zustand.
    *Englisch:* Block

Klemmleiste
:   Das Betriebsmittel, zu dem Klemmen gehören, zum Beispiel `X1`. Die Klemmen sind durchnummeriert: `X1:1`, `X1:2` und so weiter.
    *Englisch:* Terminal strip

Kontaktspiegel
:   Die Liste der Kontakte einer Spule unter ihrem Symbol. Jede Zeile zeigt einen Kontakt mit Blatt, Spalte und Klemmen, zum Beispiel `1.5 13-14`.
    *Englisch:* Contact mirror

Kontaktvariante
:   Derselbe Taster, Schalter oder Positionsschalter mit zwei bis vier Kontakten. Die Variante wählen Sie im Panel Eigenschaften.
    *Englisch:* Contact variant

Querverweis
:   Die Verbindung zwischen einer Spule und ihren Kontakten oder zwischen gleichnamigen Unterbrechungspunkten. Er wird als `Blatt.Spalte` angezeigt.
    *Englisch:* Cross-reference

Schliesser / Öffner
:   Ein Schliesser schließt, wenn er betätigt wird. Ein Öffner öffnet, wenn er betätigt wird. Im SPS-Programm heißen die Kontakte im Kontaktplan genauso.
    *Englisch:* NO contact / NC contact

Schutzgerät
:   Ein Bauteil, das bei einem Fehler abschaltet: Leitungsschutzschalter, Sicherung, Fehlerstromschutzschalter, Motorschutzschalter oder thermisches Überlastrelais.
    *Englisch:* Protection device

Unterbauteil
:   Ein Bauteil, das zu einem Hauptbauteil gehört, zum Beispiel ein Hilfskontakt an einem Schütz. Platzierte Unterbauteile erhalten das BMK des Hauptbauteils und ihre Klemmennummern.
    *Englisch:* Subpart

verknüpfte Kontakte
:   Einzelne Schliesser oder Öffner, die an einen Taster oder Schalter gebunden sind. Sie schalten zusammen mit ihm.
    *Englisch:* Linked contacts

Wahlschalter
:   Ein rastender Schalter mit den Stellungen 0, I und II. Stellung I schließt 13-14, Stellung II schließt 23-24.
    *Englisch:* Selector switch

## Blätter und Dokumente

Blattformat
:   Die Papiergröße eines Blatts, A0 bis A4 hoch oder quer, mit Rahmen und Schriftfeld. Ein Blatt kann auch ohne Format sein.
    *Englisch:* Sheet format

Elektrik-Blatt / Logik-Blatt
:   Jedes Blatt gehört zu einer Domäne und enthält nur deren Inhalt. Die Domäne des Blatts bestimmt, welchen Editor und welches Menüband Sie sehen.
    *Englisch:* Electrical sheet / Logic sheet

Hauptebene
:   Die oberste Ebene eines Projekts, über allen Blöcken.
    *Englisch:* Main level, Root

Netzname
:   Ein Name an einer Leitung. Alle Punkte mit demselben Namen sind verbunden, auch auf anderen Blättern derselben Ebene.
    *Englisch:* Net label

Potenzial
:   Eine Beschriftung, die eine Versorgungsleitung benennt, zum Beispiel `L1` oder `0V`. Alle Potenziale mit demselben Namen sind verbunden.
    *Englisch:* Potential

Rahmen
:   Der Zeichnungsrahmen eines Blatts mit Zonen und Schriftfeld.
    *Englisch:* Frame

Schiene
:   Eine waagrechte Versorgungsleitung auf einem Elektrik-Blatt, zum Beispiel `L1` oder `24V`. Die Strompfade hängen an ihr.
    *Englisch:* Rail

Schriftfeld
:   Das Feld unten rechts im Rahmen mit den Angaben zu Projekt, Blatt und Revision.
    *Englisch:* Title block

Stückliste
:   Der Bericht, der jedes Betriebsmittel mit seinen Bauteilen auflistet.
    *Englisch:* Bill of materials (BOM)

Symboleditor
:   Der Editor, in dem Sie das Symbol eines eigenen Bauteils zeichnen.
    *Englisch:* Symbol editor

Unterbrechungspunkt
:   Eine Beschriftung, die eine Leitung auf einem anderen Blatt fortsetzt. Sie zeigt, wo die Leitung weitergeht.
    *Englisch:* Page reference

Verbindungsliste
:   Der Bericht mit einer Zeile pro Leitung: von wo nach wo.
    *Englisch:* Wire list

Vorlage
:   Ein gespeichertes Stück Schaltplan oder eine ganze Seite, die Sie wieder einfügen können. Beim Einfügen erhalten die Betriebsmittel neue BMK.
    *Englisch:* Blueprint

## Simulation und Messen

Anhalten bei
:   Bedingungen, die einen Lauf in dem Schritt anhalten, in dem sie wahr werden.
    *Englisch:* Pause When

Ausführen bis
:   Läuft mit der eingestellten Geschwindigkeit bis zu einer Zeit oder einer Signalbedingung und hält dann an.
    *Englisch:* Run Until

Im Lauf änderbarer Parameter
:   Ein Parameter, den Sie während der Simulation ändern dürfen, zum Beispiel die Spannung einer Quelle oder die Last eines Motors.
    *Englisch:* Tunable parameter

Messgröße
:   Ein Wert, den die App aus der Simulation berechnet: P, Q, S, cos φ, U oder I eines Bauteils.
    *Englisch:* Measurement quantity

Momentaufnahme
:   Ein gespeicherter Zustand der Simulation, aufgenommen während der Pause. Stellen Sie ihn wieder her, läuft die Simulation genau gleich weiter. Momentaufnahmen enden mit dem Stopp der Simulation und werden nicht gespeichert.
    *Englisch:* Snapshot

Oszilloskop
:   Das Panel, das aufgezeichnete Signale als Zeitdiagramm zeigt. Mit zwei Cursorn messen Sie die Zeit zwischen zwei Punkten.
    *Englisch:* Scope

Schaltungsprüfung (ERC)
:   Die elektrische Regelprüfung. Sie meldet Fehler, Warnungen und Hinweise mit einem Link zur Stelle. Ein ERC-Befund blockiert nie die Simulation.
    *Englisch:* Circuit check (ERC)

Signal
:   Ein benannter Wert eines Bauteils, Betriebsmittels, Anschlusses oder einer Leitung, zum Beispiel `Q1.on` oder eine Spannung. Signale treiben die Animation, das Oszilloskop und Tests.
    *Englisch:* Signal

Spur
:   Eine Signalzeile im Oszilloskop: ein Balken für Ein und Aus, ein Band für Zustände oder eine Kurve für Werte.
    *Englisch:* Lane

Stimulusdatei
:   Eine Datei `*.stim.json` mit zeitlich geplanten Eingaben und erwarteten Werten. Die Kommandozeile und die Wiedergabe lesen sie.
    *Englisch:* Stimulus file

Zeiger
:   Das Panel, das Wechselspannungen und -ströme als Pfeile zeigt.
    *Englisch:* Phasors

## Logik

Delta-Zyklus
:   Eine Runde, in der sich die Logik innerhalb eines Simulationsschritts einpendelt. Nach zu vielen Runden meldet die App eine Schwingung.
    *Englisch:* Delta cycle

Logikgatter
:   UND, ODER, XOR, NICHT, NAND oder NOR in der rechteckigen IEC-Form (`&`, `≥1`, `=1`, `1`).
    *Englisch:* Logic gate

Schnittstellenpaar
:   Die beiden Seiten eines Schnittstellenbauteils, etwa einer digitalen Eingabebaugruppe: die elektrische Seite auf einem Elektrik-Blatt und die Logikseite auf einem Logik-Blatt. Beide Seiten bilden ein Betriebsmittel mit einem BMK.
    *Englisch:* Interface pair

Signaltyp
:   Der Typ eines Logikanschlusses: `bit` (0 oder 1), `int` (ganze Zahl) oder `real` (Dezimalzahl). Alle Anschlüsse eines Logiknetzes müssen denselben Typ haben.
    *Englisch:* Signal type

X / Z
:   Zwei besondere Logikwerte. X heißt undefiniert, zum Beispiel wenn zwei Ausgänge gegeneinander auf ein Netz treiben. Z heißt hochohmig: Kein Ausgang treibt das Netz. Ein Eingang liest Z als 0.
    *Englisch:* X / Z

## SPS

Adresse / Operand
:   Was ein Programmelement liest oder schreibt: `%I` Eingang, `%Q` Ausgang, `%M` Merker, zum Beispiel `%I0.0` oder `%IW64`. Außerhalb des Programms schreiben Sie `A1.%Q0.0` oder `A1."Start"`.
    *Englisch:* Address / operand

Anfangsadresse
:   Die erste Adresse einer I/O-Baugruppe, zum Beispiel 0 für die erste DI 8.
    *Englisch:* Start address

Beobachten
:   Die Live-Ansicht eines Programmblatts während der Simulation: Leitende Elemente sind durchgezogen gezeichnet, Werte stehen neben den Elementen.
    *Englisch:* Monitor

CPU
:   Das Bauteil, das ein Betriebsmittel zur SPS macht. Es enthält die Symboltabelle und führt das Programm aus.
    *Englisch:* CPU

forcen
:   Einen Eingang oder Ausgang auf einen festen Wert setzen, egal was Verdrahtung oder Programm sagen. Merker lassen sich nicht forcen. Mit **Forcen aufheben** geben Sie den Wert wieder frei.
    *Englisch:* Force (Unforce)

I/O-Baugruppe
:   Eine Eingabe- oder Ausgabebaugruppe neben der CPU, zum Beispiel DI 8 oder DQ 8. Sie gehört zum Betriebsmittel der CPU.
    *Englisch:* I/O module

I/O-Liste
:   Der Bericht mit einer Zeile pro Kanal einer Baugruppe: Adresse, Symbol, Klemme und das angeschlossene Betriebsmittel.
    *Englisch:* I/O list

Kaltstart
:   Der Wechsel von STOP nach RUN. Merker, Zeiten, Zähler und Flanken beginnen wieder bei null.
    *Englisch:* Cold restart

Kontaktplan (KOP) / Funktionsplan (FUP)
:   Die beiden grafischen Programmiersprachen. Der Kontaktplan zeichnet Kontakte und Spulen zwischen Stromschienen. Der Funktionsplan zeichnet Boxen mit Ein- und Ausgängen.
    *Englisch:* Ladder (LAD) / FBD

Merker
:   Ein `%M`-Speicherbit oder -wort der CPU ohne Klemme.
    *Englisch:* Marker

Netzwerk
:   Eine zusammenhängende Gruppe von Programmelementen. Die CPU arbeitet die Netzwerke Blatt für Blatt von oben nach unten ab.
    *Englisch:* Network

Programmblatt
:   Ein Blatt mit dem Programm einer CPU.
    *Englisch:* Program sheet

Rückführung
:   Eine Schleife aus FUP-Boxen. Die App schneidet sie an ihrer ersten Box auf: Dieser Eingang liest den Wert aus dem letzten SPS-Zyklus.
    *Englisch:* Feedback (FBD)

RUN / STOP
:   Der Zustand der CPU. In STOP sind alle Ausgänge 0, die Eingänge werden aber weiter gelesen.
    *Englisch:* RUN / STOP

SPS-Zyklus / Zykluszeit
:   Die CPU liest die Eingänge, führt das Programm aus und schreibt die Ausgänge, einmal pro Zykluszeit.
    *Englisch:* Scan cycle / cycle time

Stromschiene
:   Die senkrechte Linie links und rechts eines Netzwerks im Kontaktplan.
    *Englisch:* PLC rail

Symboltabelle
:   Die Liste der Namen für Adressen einer CPU, mit Typ und Kommentar.
    *Englisch:* Symbol table

## GRAFCET und Strukturierter Text

Ablaufkette
:   Eine zusammenhängende GRAFCET-Folge aus Schritten und Transitionen.
    *Englisch:* Chart

Aktion
:   Die Box neben einem Schritt. Sie sagt, was geschieht, solange der Schritt aktiv ist. Ihr Bestimmungszeichen, etwa N, S oder R, sagt, wie.
    *Englisch:* Action (Bestimmungszeichen = qualifier)

Alternativverzweigung
:   Eine Stelle, an der die Folge einen von mehreren Wegen nimmt. Sie wird ohne Balken gezeichnet.
    *Englisch:* Alternative branch

Parallelbalken
:   Der Doppelbalken, der parallele Zweige beginnt oder zusammenführt.
    *Englisch:* AND bar

Schritt / Anfangsschritt
:   Ein Zustand der Folge, gezeichnet als Quadrat. Der Anfangsschritt hat ein doppeltes Quadrat und ist nach einem Kaltstart aktiv.
    *Englisch:* Step / initial step

Schrittvariable
:   `X3` ist 1, solange Schritt 3 aktiv ist. `X3.T` ist die Zeit in Sekunden, seit der Schritt aktiv wurde.
    *Englisch:* Step variable

Sprung
:   Ein Pfeil zu einem Zielschritt, auch auf einem anderen Programmblatt derselben CPU.
    *Englisch:* Jump

ST-Baustein
:   Ein Baustein mit Strukturiertem Text auf einem Programmblatt. Seinen Code bearbeiten Sie im Panel ST-Editor.
    *Englisch:* ST block

Strukturierter Text (ST)
:   Die Textsprache für SPS-Programme nach IEC 61131-3.
    *Englisch:* Structured Text (ST)

Transition
:   Der Strich zwischen zwei Schritten. Sie schaltet, wenn der Schritt davor aktiv und ihre Weiterschaltbedingung wahr ist.
    *Englisch:* Transition

Weiterschaltbedingung
:   Die Bedingung einer Transition, zum Beispiel `Start AND NOT Stop` oder `5s/X3`.
    *Englisch:* Receptivity

## Visualisierung

Anker
:   Eine Form, die an ihrem Drehpunkt fest mit der Zeichenfläche verbunden ist. Eine Kette aus Gelenken beginnt an einem Anker.
    *Englisch:* Anchor

Baugruppe
:   Eine wiederverwendbare Zeichnung mit Formen, Eingängen, Ausgängen und einem Signalfluss. Sie platzieren sie als Szenenteil auf einer Szene.
    *Englisch:* Assembly

Drehpunkt
:   Der Punkt, um den sich eine Form dreht und skaliert.
    *Englisch:* Pivot

Gelenk
:   Ein Punkt an einer Form, der sich dreht (Drehgelenk) oder verschiebt (Schubgelenk), mit Ruhewert und Grenzen.
    *Englisch:* Joint

Präsentation
:   Eine Szene im Vollbild, nur zur Ansicht. Mit ++"Esc"++ verlassen Sie sie.
    *Englisch:* Presentation

Signalfluss
:   Das Blockschaltbild in einer Baugruppe. Es macht aus den Eingängen Bewegungen der Formen und Ausgänge.
    *Englisch:* Flow

Signalschnittstelle
:   Das Panel, in dem Sie Signale verknüpfen. Es hat drei Spalten: A „Eingehende Signale“, B „Dieses Bauteil“ und C „Empfänger“. Ziehen Sie ein Signal auf einen Platz, um es zu verknüpfen. Ein anderes Signal auf demselben Platz ersetzt die Verknüpfung. **Im Pop-out öffnen** zeigt das Panel als Pop-out.
    *Englisch:* Signal interface

Signalverknüpfung
:   Eine Verknüpfung von einem Signal der Schaltung zu einem Eingang der Szene, oder von einem Ausgang der Szene zu einer Aktion eines Bauteils. Ein Ausgang der Szene wirkt einen Schritt später.
    *Englisch:* Signal link

Szene
:   Ein Bild der Maschine, das sich mit der Schaltung bewegt: ein Tor, eine Schranke, ein Förderband.
    *Englisch:* Scene

Szenenteil
:   Eine Baugruppe, die auf einer Szene platziert ist.
    *Englisch:* Scene part

Wellenverbindung
:   Die Verknüpfungen zwischen einem Drehstrommotor und einer Maschine auf einer Szene: Die Drehzahl geht zur Maschine, die Last zurück zum Motor.
    *Englisch:* Shaft link

## Übungen

Aufbauübung / Fehlersuche
:   Die beiden Arten von Übungen. In einer Aufbauübung zeichnen die Lernenden die Schaltung. In einer Fehlersuche finden sie versteckte Störungen in einer fertigen, gesperrten Schaltung.
    *Englisch:* Build exercise / troubleshooting exercise

Fassung für Lernende
:   Die Datei, die **Für Lernende exportieren** schreibt. Die Lernenden öffnen und lösen sie.
    *Englisch:* Student copy

Hinweis
:   Ein Hilfetext einer Übung. Jeder Hinweis kann Punkte kosten.
    *Englisch:* Hint

Lehrperson / Lernende
:   Die beiden Rollen einer Übung. Der Master öffnet sich für die Lehrperson, eine Fassung für Lernende für die Lernenden.
    *Englisch:* Teacher / student

Manipuliert
:   Ein Bewertungsergebnis mit 0 Punkten: Die Fassung der Lernenden passt nicht mehr zum Master.
    *Englisch:* Tampered

Markierung
:   Die Antwort der Lernenden, dass ein Element gestört ist, mit der Art der Störung.
    *Englisch:* Fault mark

Master
:   Die Übungsdatei der Lehrperson mit Störungen, Prüfungen und Lösung. Die Bewertung läuft gegen sie.
    *Englisch:* Master

Prüfung
:   Das Bewertungsskript einer Übung. Es vergibt die Punkte.
    *Englisch:* Check

Störung
:   Ein versteckter Defekt in einer Übung, zum Beispiel eine Leitungsunterbrechung oder ein verschweißter Pol. Die Zeichnung zeigt ihn nie.
    *Englisch:* Fault

## KI-Assistent

Dateien im Projektordner
:   Die KI darf die Projektdateien im Ordner des gespeicherten Projekts und in seinen Unterordnern lesen, aber nie ändern.
    *Englisch:* Project folder files

KI-Änderung
:   Alle Änderungen der KI, zusammengehalten, bis Sie sie übernehmen oder verwerfen. Übernehmen macht daraus einen Rückgängig-Schritt.
    *Englisch:* AI edit

Prompt
:   Was Sie der KI im Chat schreiben.
    *Englisch:* Prompt

Übergabe
:   Der Chat eines Tabs gibt einem anderen Editor-Tab eine Aufgabe, zum Beispiel einem Szenen-Tab. Der andere Tab meldet sich zurück, wenn er fertig ist.
    *Englisch:* Hand-over

Wiederherstellungspunkt
:   Eine Kopie des Projekts, wie es vor einer KI-Änderung war. Sie finden sie unter **Projekte wiederherstellen**.
    *Englisch:* Restore point

Zustimmung
:   Die Rückfrage, bevor die KI etwas löscht, ein Projekt anlegt oder die Simulation startet oder stoppt.
    *Englisch:* Consent

## Bibliotheken und Lizenzen

Arbeitsplatz
:   Ein Computer, der mit einem Produktschlüssel aktiviert ist. **Diesen PC freigeben** gibt den Arbeitsplatz für einen anderen Computer frei.
    *Englisch:* Seat

Auseinanderentwickelt
:   Die Kopie in der Bibliothek und die Kopie im Projekt wurden beide geändert, seit sie zuletzt gleich waren.
    *Englisch:* Diverged

Bibliotheksabgleich
:   Die Prüfung, die die Bauteile eines Projekts mit Ihren Bibliotheken vergleicht und die neuere Fassung anbietet.
    *Englisch:* Library sync

Elementverlauf
:   Die früheren Revisionen eines Bibliothekselements. Sie können eine davon als neue Revision wiederherstellen.
    *Englisch:* Item history

Lizenz
:   Die Datei oder der Produktschlüssel, der die lizenzierten Funktionen auf diesem Computer freischaltet.
    *Englisch:* License

lizenzierte Funktion
:   Ein Teil der App, den Sie nur mit Lizenz bearbeiten: KI, Visualisierung, SPS und Ausbildung. Elektrik und Logik sind kostenlos.
    *Englisch:* Licensed feature

Lizenznehmer
:   Die Person oder Organisation, für die eine Lizenz ausgestellt ist.
    *Englisch:* Licensee

nur zur Ansicht
:   Ein Projekt, das eine Funktion nutzt, für die Sie keine Lizenz haben. Sie können es ansehen, durchsuchen, exportieren und speichern, aber nicht bearbeiten.
    *Englisch:* View-only

## Arbeiten in der App

Befehl
:   Eine benannte Aktion der App, zum Beispiel `edit.rotate`. Menüs, Tastenkürzel, Skripte, Tests, die KI und die Kommandozeile verwenden dieselben Befehle.
    *Englisch:* Command

Befehlspalette
:   Das Suchfeld für alle Befehle, geöffnet mit ++"Strg"+"Umschalt"+p++.
    *Englisch:* Command Palette

eigenes Fenster
:   Ein Editor-Tab, der in ein eigenes Fenster verschoben ist, ohne Menüband und Menüleiste.
    *Englisch:* Own window

Gruppe
:   Eine Reihe von Tabs in der Mitte des Fensters. **Rechts teilen** und **Unten teilen** verschieben den aktuellen Tab in eine neue Gruppe.
    *Englisch:* Tab group

Menüband
:   Die Leiste mit Tabs und Schaltflächen oben im Fenster. Sie wechselt mit dem Editor des aktiven Tabs.
    *Englisch:* Ribbon

Panel
:   Ein Fensterteil am Rand des Hauptfensters, zum Beispiel Eigenschaften, Meldungen oder das Oszilloskop. Sie können es andocken, ausblenden oder als Pop-out öffnen.
    *Englisch:* Panel

Pop-out
:   Ein Panel in einem eigenen Fenster.
    *Englisch:* Pop-out

Tab
:   Ein offenes Blatt, eine Szene, ein Bauteil oder ein anderes Dokument in der Mitte des Fensters.
    *Englisch:* Tab

Zweite Ansicht
:   Eine zweite Ansicht desselben Blatts in einer neuen Gruppe. So sehen Sie zwei Stellen gleichzeitig.
    *Englisch:* Second View

## Verwandte Seiten

- [Befehle](commands.md)
- [Signale und Messwerte](signals-and-measurements.md)
- [Tastenkürzel](shortcuts.md)
