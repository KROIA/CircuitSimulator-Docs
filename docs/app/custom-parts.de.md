---
title: "Eigene Bauteile erstellen"
description: "Ein neues Bauteil im Symboleditor anlegen, mit Anschlüssen und Animationsregeln versehen, dann platzieren und simulieren."
---

# Eigene Bauteile erstellen

In diesem Tutorial erstellen Sie ein eigenes Bauteil: einen Summer. Sie wählen, was er ist, zeichnen sein Symbol, prüfen seine Anschlüsse, lassen ihn leuchten, solange er tönt, platzieren ihn auf einem Blatt und simulieren ihn. Das dauert etwa zehn Minuten.

Ein selbst erstelltes Bauteil simuliert wie ein eingebautes. Sie schreiben kein Modell: Sie wählen, was das Bauteil **ist** (ein Verbraucher, eine Spule, ein Kontakt, ein Logikgatter, ...), und das Bauteil simuliert wie dieses. Sie zeichnen nur das Symbol.

## Bevor Sie beginnen

- Ein Projekt mit einem Blatt. **Datei → Beispiel öffnen → Erste Schritte → Selbsthaltung (hier beginnen)** genügt, oder **Datei → Neu → Projekt**.
- Sonst nichts. Das Bauteil bleibt im Projekt; in eine Bibliothek können Sie es später übernehmen.

## 1. Das Bauteil anlegen

1. Wählen Sie **Einfügen → Bauteil → Neue Bauteildefinition...** Der Dialog **Neues Bauteil** öffnet sich.
2. **Name:** Geben Sie `Summer` ein.
3. **Basiert auf:** Öffnen Sie die Liste und wählen Sie **Verbraucher**. Die Liste ist in **Elektrisch**, **Logik**, **Sensoren und Antriebe** und **SPS** gegliedert. Darunter steht in einer Zeile, was der gewählte Eintrag ist. Fahren Sie mit der Maus über einen Eintrag, um seine Anschlüsse zu sehen.
4. **Kategorie:** Lassen Sie **Eigene (Dieses Projekt)** stehen.
5. Klicken Sie auf **OK**.

**OK** bleibt gesperrt, bis Sie unter **Basiert auf** etwas gewählt haben. Das ist Absicht: Ein Bauteil ohne Verhalten kann nicht simulieren.

Der Symboleditor öffnet sich als Tab **Symbol: Summer**. Das Bauteil hat schon zwei Anschlüsse, `X1` und `X2`, und einen einfachen Kasten als Symbol. Das Menüband dieses Tabs hat **Symbol**, **Regeln**, **Bauteil** und **Werkzeuge** (mit dem KI-Assistenten, wenn er eingeschaltet ist).

!!! tip "Andere Wege zu einem neuen Bauteil"
    - **Datei → Neu → Bauteil → Elektrik-Bauteil** (oder **→ Logik-Bauteil**) stellt dieselben Fragen und legt eine Bauteildatei (`.cspart`) in einem eigenen Tab an. Ihre Liste **Basiert auf** zeigt nur, was passt: elektrische Bauteile für ein Elektrik-Bauteil, Logikbauteile für ein Logik-Bauteil.
    - Die Schaltfläche **Neues Bauteil** neben dem Filterfeld des Bauteilbrowsers, oder **Neues Bauteil...** im Kontextmenü des Bauteilbrowsers oder des Panels Projekt.

## 2. Das Symbol zeichnen

1. Wählen Sie im Menüband-Tab **Symbol** den **Kreis**. Ziehen Sie von der Mitte zwischen den beiden Anschlüssen nach außen: Das ist der Körper des Summers.
2. Wählen Sie **Linie** und zeichnen Sie ein paar kurze Linien in den Kreis, wie Schallwellen.
3. Drücken Sie ++"Esc"++, um zu **Auswahl** zurückzukehren.

Solange das Symbol noch leer ist, sagt ein Hinweis unter der Zeichenfläche dasselbe: zuerst das Symbol mit den Werkzeugen des Tabs Symbol zeichnen, dann die Anschlüsse setzen.

Die Farben unter **Linienfarbe** und **Füllung** auf der Seite **Symbol** sind Farben des Farbschemas, etwa die Linienfarbe oder die Lampenfarbe. So sieht das Symbol im dunklen, im hellen und im Druckschema richtig aus.

## 3. Die Anschlüsse prüfen

Die Anschlüsse kamen mit **Verbraucher**: Ein Verbraucher hat genau zwei. Markieren Sie einen Anschluss, um seinen **Anschlussnamen** und seine **Anschlussbezeichnung** auf der Seite **Symbol** zu sehen; ziehen Sie ihn, um ihn zu verschieben.

Einen Anschluss fügen Sie mit **Anschluss** und einem Klick auf einen Rasterpunkt hinzu. Eine Änderung, die nicht zu dem passt, was das Bauteil ist, etwa ein dritter Anschluss an einem Verbraucher, wird abgelehnt, und die Meldung sagt, warum.

## 4. Den Summer leuchten lassen

1. Klicken Sie mit **Auswahl** auf den Kreis.
2. Klicken Sie auf der Seite **Regeln** im Panel Eigenschaften auf **Regel hinzufügen**. Der Kreis nimmt nun die Lampenfarbe an, solange der Summer an ist.
3. Setzen Sie im Feld **Vorschau** darunter das Signal `on`: Der Kreis leuchtet. Nehmen Sie das Häkchen wieder weg.

## 5. Das Bauteil finden und platzieren

Ihr Bauteil steht jetzt an zwei Stellen:

- im **Bauteilbrowser**, Gruppe **Dieses Projekt**;
- im Panel **Projekt** unter **Bauteile**, mit dem Tooltip, dass es noch nicht platziert ist.

1. Klicken Sie auf den Tab des Projekts.
2. Öffnen Sie im Bauteilbrowser **Dieses Projekt** und klicken Sie auf **Summer**.
3. Klicken Sie auf das Blatt, um ihn zu platzieren. Er erhält das BMK `P1` (oder die nächste freie `P`-Nummer).

## 6. Den Summer simulieren

1. Verdrahten Sie den Summer über einen Taster mit der 24-V-Versorgung, oder schalten Sie ihn parallel zur Lampe des Beispiels.
2. Starten Sie die Simulation (++"Leertaste"++).
3. Drücken Sie den Taster. Der Summer schaltet ein und sein Kreis leuchtet.

## Das Bauteil später ändern

- **Ihr eigenes Bauteil:** Doppelklicken Sie im Panel Projekt darauf, oder klicken Sie es im Bauteilbrowser oder im Panel Projekt mit der rechten Maustaste an und wählen Sie **Symbol bearbeiten**. Auf dem Blatt klicken Sie einen platzierten Summer mit der rechten Maustaste an und wählen **Bauteil bearbeiten**. Im Bauteilbrowser und im Panel Projekt können Sie es auch **umbenennen** und **löschen**; Löschen geht nur, solange das Bauteil nicht platziert ist.
- **Was das Bauteil ist:** Auf der Seite **Info** zeigt **Basiert auf** es an. Ändern können Sie es, solange das Bauteil nirgends platziert ist. Ein Bauteil ohne Verhalten (etwa aus einer älteren Version) sagt dort, dass es nicht simuliert, und die Simulation nennt es im Panel Meldungen.
- **Ein Bauteil Ihrer eigenen Bibliothek:** Klicken Sie es im Bauteilbrowser oder im Panel Projekt mit der rechten Maustaste an und wählen Sie **In Bibliothek bearbeiten**. Das Bauteil öffnet sich im Tab seiner Bibliothek. Speichern Sie dort die Bibliothek und wählen Sie dann im Projekt **Aus Bibliothek aktualisieren**. Der Symboleditor eines solchen Bauteils im Projekt hat dafür ebenfalls eine Schaltfläche **In Bibliothek bearbeiten**.
- **Ein Bauteil der Standardbibliothek:** Es ist schreibgeschützt. Klicken Sie es im Bauteilbrowser mit der rechten Maustaste an und wählen Sie **Kopie bearbeiten**: Die Kopie kommt in Ihr Projekt.
- **Mit anderen Projekten teilen:** Rechtsklick und **In Bibliothek speichern...**

## Ein neues Bauteil schließen

Schließen Sie den Tab eines neuen Bauteils, das noch nicht platziert ist, fragt Circuit Simulator, ob Sie das neue Bauteil behalten wollen. **Behalten** lässt es im Projekt (Bauteilbrowser, **Dieses Projekt**); **Entfernen** nimmt es wieder heraus. Auf die Festplatte wird dabei noch nichts geschrieben: Das Bauteil wird mit dem Projekt gespeichert.

## Nächste Schritte

- [Bibliotheken](libraries.md): Bewahren Sie Ihre Bauteile in einer Bibliothek auf und verwenden Sie sie in jedem Projekt.
- [Mit mehreren Dokumenten arbeiten](several-documents.md): Bauteildateien, Bibliotheks-Tabs und das Menüband je Tab.
