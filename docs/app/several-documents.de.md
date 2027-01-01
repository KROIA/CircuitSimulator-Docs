---
title: "Mit mehreren Dokumenten arbeiten"
description: "Projekt, Bibliothek, Bauteil und Rahmen in einem Fenster öffnen, jedes für sich speichern, einen Tab in ein eigenes Fenster holen und sehen, welcher KI-Chat zu welchem Tab gehört."
---

# Mit mehreren Dokumenten arbeiten

In dieser Anleitung öffnen Sie ein Projekt, eine Bibliothek, ein Bauteil und einen Rahmen nebeneinander in einem Fenster. Sie sehen, wie das Menüband dem aktiven Tab folgt, speichern ein Dokument, ohne die anderen anzufassen, stellen Tabs nebeneinander, holen einen Tab in ein eigenes Fenster und wieder zurück und sehen, welcher KI-Chat zu welchem Tab gehört. Das dauert etwa zehn Minuten.

Jede geöffnete Datei ist ein **Dokument**. Jedes Dokument hat einen eigenen Tab, einen eigenen Verlauf für **Rückgängig** und ein eigenes **Speichern**.

<figure markdown="span">
  ![Das Hauptfenster mit einem Projekt-, einem Bauteil- und einem Rahmen-Tab, oben rechts die Domänenanzeige](../assets/media/light/workspace-tabs.png){ width="600" }
</figure>

## Bevor Sie beginnen

- Eine Bibliotheksdatei (`.cslib`) mit einigen Bauteilen, falls vorhanden. Ohne sie lassen Sie die Schritte 2 und 3 aus, der Rest funktioniert genauso.
- Für den letzten Abschnitt: den eingeschalteten KI-Assistenten (siehe [Mit dem KI-Assistenten arbeiten](ai-assistant.md)).

Diese Dateien öffnen sich als Dokument:

| Datei | Endung | Öffnet sich in |
|---|---|---|
| Projekt | `.csim` | dem Schaltplaneditor mit seinen Blättern |
| Bibliothek | `.cslib` | einem Bibliotheks-Tab mit den Bauteilen, nach Kategorie geordnet |
| Bauteil | `.cspart` | dem Symboleditor |
| Rahmen | `.csframe` | dem Rahmeneditor |
| Baugruppe | `.csasm` | dem Baugruppeneditor |
| Szenendatei | `.csscene` | dem Szeneneditor |

Das Fenster enthält immer genau ein Projekt. Bibliotheken, Bauteile, Rahmen und die übrigen Dateien öffnen sich daneben.

## 1. Projekt, Bibliothek, Bauteil und Rahmen öffnen

1. Wählen Sie **Datei → Beispiel öffnen → Erste Schritte → Selbsthaltung (hier beginnen)**. Das Projekt erscheint im ersten Tab.
2. Öffnen Sie über **Datei → Öffnen...** Ihre Bibliotheksdatei. Sie erscheint in einem neuen Tab neben dem Projekt, die Bauteile nach Kategorie geordnet.
3. Doppelklicken Sie im Bibliotheks-Tab auf ein Bauteil (oder markieren Sie es und drücken Sie ++"Eingabe"++). Sein Symboleditor öffnet sich in einem weiteren Tab.
4. Wählen Sie **Datei → Neu → Bauteil → Elektrik-Bauteil**. Der Dialog **Neues Bauteil** fragt, was das Bauteil ist (**Basiert auf**, etwa **Verbraucher**); klicken Sie auf **OK**. Eine neue Bauteildatei öffnet sich mit dem Symboleditor in einem eigenen Tab (siehe [Eigene Bauteile erstellen](custom-parts.md)).
5. Mit **Datei → Neu → Rahmen...** legen Sie eine neue Rahmendatei an. Sie öffnet sich mit dem Rahmeneditor in einem eigenen Tab.

<figure markdown="span">
  ![Ein Bibliotheks-Tab mit seinen Bauteilen nach Kategorie, daneben eines seiner Bauteile im Symboleditor](../assets/media/light/symbol-editor-library.png){ width="600" }
</figure>

**Datei → Neu** enthält diese Einträge:

- **Projekt** und **SPS-Projekt**;
- **Bauteil**: **Elektrik-Bauteil** oder **Logik-Bauteil**. Die Anschlüsse eines Elektrik-Bauteils sind elektrisch, die eines Logik-Bauteils sind Logiksignale;
- **Visualisierung**: **Szene in diesem Projekt**, **Baugruppe in diesem Projekt**, **Baugruppe** (als eigene Datei) und **Szenendatei (.csscene)...**;
- **Bibliothek...** und **Rahmen...**.

<figure markdown="span">
  ![Das Menü Datei mit geöffnetem Datei → Neu (Projekt, SPS-Projekt, Bauteil, Visualisierung, Bibliothek... und Rahmen...) und seinem Untermenü Visualisierung](../assets/media/light/file-new-menu.png){ width="600" }
</figure>

Dateien lassen sich auch per Drag & Drop aus dem Windows-Explorer auf das Fenster ziehen: Bibliotheken, Bauteile und Rahmen öffnen sich in neuen Tabs. Öffnen Sie mit **Datei → Öffnen...** ein anderes Projekt, ersetzt es das geöffnete; bei nicht gespeicherten Änderungen fragt Circuit Simulator vorher nach.

Im Panel **Projekt** stehen unter **Dokumente** alle geöffneten Dokumente. Ein Klick auf eines holt seinen Tab nach vorne.

## 2. Das Menüband folgt dem Tab

Jeder Tab gehört zu einem Editor, auch **Domäne** genannt. Die Domäne bestimmt, welche Tabs im Menüband und welche Panels Sie sehen.

1. Klicken Sie auf den Tab des Projekts. Das Menüband zeigt **Start**, **Einfügen**, **Simulation**, **Werkzeuge** und **Übung**. Oben rechts im Menüband steht in der Domänenanzeige **Elektrik** (auf einem Logik-Blatt **Logik**).
2. Klicken Sie auf den Tab des Bauteils. Jetzt zeigt das Menüband **Symbol**, **Regeln**, **Bauteil** und **Werkzeuge**, die Domänenanzeige **Bauteil / Symbol**.
3. Klicken Sie auf den Tab des Rahmens. Das Menüband zeigt **Rahmen**, **Bibliothek** und **Werkzeuge**, die Domänenanzeige **Rahmen**, und links öffnet sich das Panel **Rahmenelemente**.

<figure markdown="span">
  ![Das Menüband eines Rahmen-Tabs: der farbige Tab Rahmen und oben rechts die Domänenanzeige Rahmen](../assets/media/light/workspace-domain-chip.png){ width="600" }
</figure>

Die übrigen Editoren haben eigene Tabs im Menüband:

| Tab | Tabs im Menüband |
|---|---|
| Elektrik- oder Logik-Blatt | **Start**, **Einfügen**, **Simulation**, **Werkzeuge**, **Übung** (nicht in einer Fassung für Lernende); **Block**, solange Sie in einem Block bearbeiten |
| SPS-Programmblatt | **Start**, **Einfügen**, **FUP**, **GRAFCET / ST**, **Simulation**, **Werkzeuge**, **Übung** |
| Bauteil | **Symbol**, **Regeln**, **Bauteil**, **Werkzeuge** |
| Rahmen | **Rahmen**, **Bibliothek**, **Werkzeuge** |
| Szene oder Baugruppe | **Start**, **Einfügen**, **Anordnen**, **Werkzeuge** (bei der Szene enthält **Werkzeuge** auch **Automatisierung**) |

Der Tab **Werkzeuge** jedes Editors enthält die Gruppe **KI**, solange der KI-Assistent eingeschaltet ist. Das Panel **Formenbaum** gibt es nur im Szenen- und im Baugruppeneditor.

Jede Domäne hat ihre eigene Farbe. Die Domänenanzeige, die Tabs der Domäne im Menüband und die Schrift des Dokument-Tabs tragen sie. So sehen Sie immer, in welchem Editor Sie arbeiten.

Jeder Tab merkt sich seinen Tab im Menüband. Öffnen Sie im Projekt den Tab **Einfügen**, klicken Sie auf den Tab des Bauteils und dann wieder auf das Projekt: Das Menüband zeigt wieder **Einfügen**. Ein neuer Tab beginnt mit dem ersten Menüband-Tab seiner Domäne. Auch der **Bauteilbrowser** wird beim Tabwechsel nicht neu aufgebaut: Jede Domäne behält ihre Liste, ihren Filter und ihre Bildlaufposition.

Auch die Panels merkt sich jede Domäne für sich. Blenden Sie im Rahmeneditor ein Panel aus, bleibt es im Schaltplaneditor sichtbar. **Ansicht → Layout dieses Editors zurücksetzen** stellt die Panels des aktiven Editors wieder her. Die Panels **Eigenschaften** und **KI-Chat** gehören zu jeder Domäne und zeigen, was zum aktiven Tab gehört.

<figure markdown="span">
  ![Ein Rahmen-Tab: der Tab Rahmen im Menüband, links die Rahmenelemente, in der Mitte der Rahmen, rechts seine Einstellungen](../assets/media/light/frames-editor.png){ width="600" }
</figure>

## 3. Jedes Dokument für sich speichern

1. Wechseln Sie zum Tab des Bauteils und zeichnen Sie im Tab **Symbol** mit **Linie** eine Linie. Nur der Tab des Bauteils bekommt einen `*`.
2. Wechseln Sie zum Tab des Projekts. **Rückgängig** ist dort weiterhin ausgegraut, denn Rückgängig und Wiederholen wirken nur auf das Dokument des aktiven Tabs.
3. Wechseln Sie wieder zum Bauteil und drücken Sie ++"Strg"+s++. Circuit Simulator fragt nach einem Dateinamen, weil das Bauteil neu ist. Der `*` verschwindet; das Projekt wird dabei nicht gespeichert.

**Datei → Speichern** speichert immer das Dokument des aktiven Tabs, **Datei → Speichern unter** speichert es unter einem neuen Namen. Ein Bauteil, das Sie aus einer Bibliothek geöffnet haben, wird mit der Bibliothek gespeichert, ein Bauteil des Projekts mit dem Projekt.

Beim Schließen eines Tabs fragt Circuit Simulator nach den nicht gespeicherten Änderungen dieses Dokuments. Beim Schließen des Fensters fragt es nach jedem Dokument mit nicht gespeicherten Änderungen.

**Ansicht → Tab schließen** (++"Strg"+w++) schließt den aktiven Tab.

## 4. Tabs nebeneinander stellen

Jedes Blatt des Projekts kann einen eigenen Tab haben. Ein Klick auf ein Blatt im Panel **Seiten** öffnet es in einem eigenen Tab oder holt seinen Tab nach vorne. **Ansicht → Vorherige Seite** (++"Strg"+"Bild auf"++) und **Ansicht → Nächste Seite** (++"Strg"+"Bild ab"++) blättern innerhalb des Tabs, in dem Sie gerade sind.

Die Tabs des Hauptfensters liegen in **Tab-Gruppen**. Zwei Tabs lassen sich nebeneinander oder untereinander zeigen:

1. Klicken Sie mit der rechten Maustaste auf den Tab des Bauteils und wählen Sie **Rechts teilen**. Der Tab des Bauteils wandert in eine neue Gruppe rechts vom Projekt. **Unten teilen** legt ihn darunter. Dasselbe erreichen Sie für den aktuellen Tab mit **Ansicht → Rechts teilen** und **Ansicht → Unten teilen**. Beide sind aus, solange der Tab der einzige seiner Gruppe ist.
2. Klicken Sie mit der rechten Maustaste auf einen Blatt-Tab des Projekts und wählen Sie **Zweite Ansicht** (oder **Ansicht → Zweite Ansicht**). Rechts daneben öffnet sich in einer neuen Gruppe eine zweite Ansicht desselben Blatts; die erste bleibt. Jede Ansicht hat ihre eigene Stelle, ihren Zoom und ihre Auswahl.
3. Ziehen Sie einen Tab aus seiner Tableiste. Eine hervorgehobene Fläche zeigt, wohin er kommt:
    - nahe am linken, rechten, oberen oder unteren Rand einer Gruppe: eine neue Gruppe auf dieser Seite;
    - auf die Tableiste einer anderen Gruppe oder in deren Mitte: Der Tab kommt in diese Gruppe;
    - außerhalb der Fenster von Circuit Simulator: Der Tab kommt an dieser Stelle in ein eigenes Fenster.

    Lassen Sie die Maustaste los, um ihn abzulegen, oder brechen Sie mit ++"Esc"++ ab. Innerhalb der eigenen Tableiste ändert das Ziehen nur die Reihenfolge der Tabs.

<figure markdown="span">
  ![Ein Blatt-Tab, gezogen auf die untere Hälfte der rechten Gruppe mit der Zweiten Ansicht des Blatts Main: Die hervorgehobene Fläche zeigt die neue Gruppe, die der Tab dort bekommt](../assets/media/light/workspace-tab-groups.png){ width="800" }
</figure>

**In andere Gruppe verschieben** im Kontextmenü des Tabs schiebt ihn in die nächste Gruppe. Verliert eine Gruppe ihren letzten Tab, schließt sie sich, und die übrigen nehmen ihren Platz ein.

## 5. Einen Tab in ein eigenes Fenster holen und zurück

1. Klicken Sie mit der rechten Maustaste auf den Tab des Bauteils und wählen Sie **Tab in eigenes Fenster verschieben**. Dasselbe erreichen Sie mit **Ansicht → Tab in eigenes Fenster verschieben** oder indem Sie den Tab aus dem Fenster ziehen. Das Bauteil erscheint in einem eigenen Fenster, das Sie zum Beispiel auf den zweiten Bildschirm schieben können.
2. Klicken Sie in das eigene Fenster. Menüband, Domänenanzeige und das Panel **Eigenschaften** im Hauptfenster folgen nun seinem Tab. Das eigene Fenster hat weder Menüband noch Menüleiste; die Tastenkürzel des Hauptfensters gelten auch dort.
3. Klicken Sie im eigenen Fenster mit der rechten Maustaste auf den Tab und wählen Sie **Zurück ins Hauptfenster**. Der Tab kehrt an seinen alten Platz zurück. Schließen Sie das eigene Fenster, geschieht dasselbe.

<figure markdown="span">
  ![Ein Bauteil-Tab im eigenen Fenster neben dem Hauptfenster](../assets/media/light/workspace-own-window.png){ width="600" }
</figure>

Ein eigenes Fenster liegt immer über dem Hauptfenster, hat keine eigene Schaltfläche in der Windows-Taskleiste und schließt sich mit dem Hauptfenster. Im Hauptfenster bleibt immer mindestens ein Tab.

## 6. Sehen, welcher Chat zu einem Tab gehört

Alle Blätter eines Projekts, ob Elektrik, Logik oder SPS, teilen sich einen Chat: Wechseln Sie von einem Blatt zum anderen, bleibt das Gespräch erhalten. Ein Bauteil-, Rahmen-, Bibliotheks-, Szenen- oder Baugruppen-Tab und jede andere Datei hat einen eigenen Chat. Chat, Menüband und Eigenschaften folgen jedem Tabwechsel, auch beim Teilen oder Schließen eines Tabs, beim Klick auf einen Tab in einer anderen Gruppe und in einem eigenen Fenster.

1. Wechseln Sie zum Tab des Projekts, öffnen Sie den **KI-Chat** und stellen Sie eine Frage zur Schaltung, zum Beispiel *Wie hält sich K1 selbst?*
2. Wechseln Sie zum Tab des Bauteils. Der Chat ist leer, denn das Bauteil hat einen eigenen Chat. Fragen Sie *Was macht dieses Bauteil?*
3. Wechseln Sie zurück zum Projekt. Der frühere Chat ist wieder da.

<figure markdown="span">
  ![Der KI-Chat neben einem Bauteil-Tab mit dessen eigenem Chat, oben rechts die Domänenanzeige Bauteil / Symbol](../assets/media/light/ai-per-tab.png){ width="600" }
</figure>

Der Assistent weiß, zu welchem Editor der Tab gehört. Im Bauteil-Tab arbeitet er an Symbol, Anschlüssen und Texten des Bauteils, im Rahmen-Tab am Rahmen und auf einem Blatt des Projekts an der Schaltung. Alle Tabs nutzen den Anbieter aus den **KI-Einstellungen**.

- Läuft noch eine Antwort, wartet der Chat mit dem Wechsel und zeigt *Antwortet in* mit dem Namen des Tabs.
- Ein Tabwechsel oder das Schließen eines Dokuments hält die Skripte des Assistenten an.
- **Für diesen Chat erlauben** gilt nur für den Chat, in dem Sie es gewählt haben.

Der Assistent kann eine Aufgabe auch an einen anderen Tab übergeben, zum Beispiel ein neues Bauteil, eine Szene oder eine Baugruppe. Der andere Tab arbeitet in seinem eigenen Chat daran; ein Szenen-, Baugruppen- oder SPS-Tab berichtet danach an den ersten Tab zurück. Siehe [Mit dem KI-Assistenten arbeiten](ai-assistant.md#10-eine-aufgabe-an-einen-anderen-tab-ubergeben).

## Wenn etwas nicht klappt

| Meldung oder Beobachtung | Bedeutung | Abhilfe |
|---|---|---|
| *Simulation starten läuft nur in einem Projektdokument, nicht in einer Bibliothek, einem Bauteil oder einem Rahmen.* | Der aktive Tab gehört nicht zum Projekt. | Klicken Sie auf einen Blatt-Tab des Projekts und starten Sie dann die Simulation. |
| Der Rahmen-Tab zeigt *(schreibgeschützt)*, nichts lässt sich ändern | Es ist ein mitgelieferter Rahmen. | Speichern Sie ihn mit **Speichern unter...** unter neuem Namen; die Kopie lässt sich bearbeiten. |
| **Tab in eigenes Fenster verschieben** ist ausgegraut | Es ist der letzte Tab im Hauptfenster. | Öffnen Sie zuerst ein weiteres Dokument oder nehmen Sie einen anderen Tab. |
| **Rechts teilen** und **Unten teilen** sind ausgegraut | Der Tab ist der einzige seiner Gruppe. | Nehmen Sie **Zweite Ansicht** für eine zweite Ansicht eines Blatts, oder öffnen Sie zuerst einen weiteren Tab in der Gruppe. |
| Das geöffnete Projekt hat das bisherige ersetzt | Das Fenster enthält genau ein Projekt. | Speichern Sie Ihre Arbeit, bevor Sie ein anderes Projekt öffnen. Bibliotheken, Bauteile und Rahmen öffnen sich dagegen neben dem Projekt. |

## Verwandte Seiten

- [Navigation](navigation.md): zoomen, verschieben, blättern und springen im Schaltplaneditor.
- [Eigene Bauteile erstellen](custom-parts.md): Bauteile im Symboleditor zeichnen und ändern.
- [Eigene Rahmen](page-frames.md): Rahmen, Zonen und Schriftfeld.
- [Mit dem KI-Assistenten arbeiten](ai-assistant.md): geführte Einrichtung, Anbieter, Nur lesen oder Darf ändern, Änderungen übernehmen.
