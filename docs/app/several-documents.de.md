---
title: "Mit mehreren Dokumenten arbeiten"
description: "Projekt, Bibliothek, Bauteil und Rahmen in einem Fenster öffnen, jedes für sich speichern, einen Reiter in ein eigenes Fenster holen und die KI pro Reiter fragen."
---

# Mit mehreren Dokumenten arbeiten

In dieser Anleitung öffnen Sie ein Projekt, eine Bibliothek, ein Bauteil und einen Rahmen nebeneinander in einem Fenster. Sie sehen, wie das Menüband dem aktiven Reiter folgt, speichern ein Dokument, ohne die anderen anzufassen, stellen Reiter nebeneinander, holen einen Reiter in ein eigenes Fenster und wieder zurück und führen in jedem Reiter eine eigene Unterhaltung mit der KI. Das dauert etwa zehn Minuten.

Jede geöffnete Datei ist ein **Dokument**. Jedes Dokument hat einen eigenen Reiter, einen eigenen Verlauf für **Rückgängig** und ein eigenes **Speichern**.

<figure markdown="span">
  ![Das Hauptfenster mit einem Projekt-, einem Bauteil- und einem Rahmen-Reiter, oben rechts die Bereichsanzeige](../assets/media/light/workspace-tabs.png){ width="600" }
</figure>

## Bevor Sie beginnen

- Eine Bibliotheksdatei (`.cslib`) mit einigen Bauteilen, falls vorhanden. Ohne sie lassen Sie die Schritte 2 und 3 aus, der Rest funktioniert genauso.
- Für den letzten Abschnitt: den eingeschalteten KI-Assistenten (siehe [Mit dem KI-Assistenten arbeiten](ai-assistant.md)).

Diese Dateien öffnen sich als Dokument:

| Datei | Endung | Öffnet sich in |
|---|---|---|
| Projekt | `.csim` | dem Schaltplaneditor mit seinen Blättern |
| Bibliothek | `.cslib` | einem Bibliotheksreiter mit den Bauteilen, nach Kategorie geordnet |
| Bauteil | `.cspart` | dem Symboleditor |
| Rahmen | `.csframe` | dem Rahmeneditor |

Das Fenster enthält immer genau ein Projekt. Bibliotheken, Bauteile und Rahmen öffnen sich daneben.

## 1. Projekt, Bibliothek, Bauteil und Rahmen öffnen

1. Öffnen Sie über **Datei → Beispiel öffnen** das Beispiel **Selbsthaltung 24 V DC**. Das Projekt erscheint im ersten Reiter.
2. Öffnen Sie über **Datei → Öffnen...** Ihre Bibliotheksdatei. Sie erscheint in einem neuen Reiter neben dem Projekt, die Bauteile nach Kategorie geordnet.
3. Doppelklicken Sie im Bibliotheksreiter auf ein Bauteil (oder markieren Sie es und drücken Sie ++"Eingabe"++). Sein Symboleditor öffnet sich in einem weiteren Reiter.
4. Wählen Sie **Datei → Neu → Bauteil → Elektrik-Bauteil**. Der Dialog **Neues Bauteil** fragt, was das Bauteil ist (**Basiert auf**, etwa **Verbraucher**); klicken Sie auf **OK**. Eine neue Bauteildatei öffnet sich mit dem Symboleditor in einem eigenen Reiter (siehe [Eigene Bauteile erstellen](custom-parts.md)).
5. Mit **Datei → Neu → Rahmen** legen Sie eine neue Rahmendatei an. Sie öffnet sich mit dem Rahmeneditor in einem eigenen Reiter.

<figure markdown="span">
  ![Ein Bibliotheksreiter mit den Bauteilen nach Kategorie und daneben eines der Bauteile im Symboleditor](../assets/media/light/symbol-editor-library.png){ width="600" }
</figure>

**Datei → Neu** ordnet die Einträge nach Bereich: **Projekt**; **Bauteil** (**Elektrik-Bauteil**, **Logik-Bauteil**); **Visualisierung** (**Baugruppe**, **Szenendatei (.csscene)...**); **Bibliothek**; **Rahmen**. Die Anschlüsse eines Elektrik-Bauteils sind elektrisch, die eines Logik-Bauteils sind Logiksignale.

<figure markdown="span">
  ![Das Menü Datei mit geöffnetem Datei → Neu: Projekt, Bauteil, Visualisierung mit Baugruppe und Szenendatei (.csscene)..., Bibliothek und Rahmen](../assets/media/light/file-new-menu.png){ width="600" }
</figure>

Dateien lassen sich auch aus dem Windows-Explorer auf das Fenster ziehen: Bibliotheken, Bauteile und Rahmen öffnen sich in neuen Reitern. Öffnen Sie mit **Datei → Öffnen...** ein anderes Projekt, ersetzt es das geöffnete; bei nicht gespeicherten Änderungen fragt Circuit Simulator vorher nach.

Im Fenster **Projekt** stehen unter **Dokumente** alle geöffneten Dokumente. Ein Klick auf eines holt seinen Reiter nach vorne.

## 2. Das Menüband folgt dem Reiter

Jeder Reiter gehört zu einem Editor, auch **Bereich** genannt. Der Bereich bestimmt, welche Tabs im Menüband und welche Fenster Sie sehen.

1. Klicken Sie auf den Reiter des Projekts. Das Menüband zeigt **Start**, **Einfügen**, **Simulation** und **Werkzeuge**. Oben rechts im Menüband steht in der Bereichsanzeige **Elektrik** (auf einem Logik-Blatt **Logik**).
2. Klicken Sie auf den Reiter des Bauteils. Jetzt zeigt das Menüband **Symbol**, **Regeln** und **Bauteil**, die Bereichsanzeige **Bauteil / Symbol**.
3. Klicken Sie auf den Reiter des Rahmens. Das Menüband zeigt **Rahmen**, die Bereichsanzeige ebenfalls **Rahmen**, und links öffnet sich das Fenster **Rahmenelemente**.

<figure markdown="span">
  ![Das Menüband eines Rahmen-Reiters: der farbige Tab Rahmen und oben rechts die Bereichsanzeige Rahmen](../assets/media/light/workspace-domain-chip.png){ width="600" }
</figure>

Jeder Bereich hat seine eigene Farbe. Die Bereichsanzeige, die Tabs des Bereichs im Menüband und die Schrift des Reiters tragen sie. So sehen Sie immer, in welchem Editor Sie arbeiten.

Jeder Reiter merkt sich seinen Tab im Menüband. Öffnen Sie im Projekt den Tab **Einfügen**, klicken Sie auf den Reiter des Bauteils und dann wieder auf das Projekt: Das Menüband zeigt wieder **Einfügen**. Ein neuer Reiter beginnt mit dem ersten Tab seines Bereichs. Auch der **Bauteilbrowser** wird beim Reiterwechsel nicht neu aufgebaut: Jeder Bereich behält seine Liste, seinen Filter und seine Bildlaufposition.

Auch die Fenster merkt sich jeder Bereich für sich. Blenden Sie im Rahmeneditor ein Fenster aus, bleibt es im Schaltplaneditor sichtbar. **Ansicht → Anordnung dieses Editors zurücksetzen** stellt die Fenster des aktiven Editors wieder her. **Eigenschaften** und **KI-Chat** gehören zu jedem Bereich und zeigen, was zum aktiven Reiter gehört.

<figure markdown="span">
  ![Ein Rahmen-Reiter: der Tab Rahmen im Menüband, links die Rahmenelemente, in der Mitte der Rahmen, rechts seine Einstellungen](../assets/media/light/frames-editor.png){ width="600" }
</figure>

## 3. Jedes Dokument für sich speichern

1. Wechseln Sie zum Reiter des Bauteils und zeichnen Sie im Tab **Symbol** mit **Linie** eine Linie. Nur der Reiter des Bauteils bekommt einen `*`.
2. Wechseln Sie zum Reiter des Projekts. **Rückgängig** ist dort weiterhin ausgegraut, denn Rückgängig und Wiederholen wirken nur auf das Dokument des aktiven Reiters.
3. Wechseln Sie zurück zum Bauteil und drücken Sie ++"Strg"+s++. Weil das Bauteil neu ist, fragt Circuit Simulator nach einem Dateinamen. Danach ist der `*` weg; das Projekt wurde nicht mitgespeichert.

**Datei → Speichern** speichert immer das Dokument des aktiven Reiters, **Datei → Speichern unter...** speichert es unter einem neuen Namen. Ein Bauteil, das Sie aus einer Bibliothek geöffnet haben, wird mit der Bibliothek gespeichert, ein Bauteil des Projekts mit dem Projekt.

Beim Schließen eines Reiters fragt Circuit Simulator nach den nicht gespeicherten Änderungen dieses Dokuments. Beim Schließen des Fensters fragt es nach jedem Dokument mit nicht gespeicherten Änderungen.

## 4. Reiter nebeneinander stellen

Die Reiter des Hauptfensters liegen in **Gruppen**. Zwei Reiter lassen sich nebeneinander oder untereinander zeigen:

1. Klicken Sie mit der rechten Maustaste auf den Reiter des Bauteils und wählen Sie **Rechts teilen**. Der Reiter des Bauteils wandert in eine neue Gruppe rechts vom Projekt. **Unten teilen** legt ihn darunter. Dasselbe erreichen Sie für den aktuellen Reiter mit **Ansicht → Rechts teilen** und **Ansicht → Unten teilen**. Beide sind aus, solange der Reiter der einzige seiner Gruppe ist.
2. Klicken Sie mit der rechten Maustaste auf einen Blatt-Reiter des Projekts und wählen Sie **Zweite Ansicht** (oder **Ansicht → Zweite Ansicht**). Rechts daneben öffnet sich in einer neuen Gruppe eine zweite Ansicht desselben Blatts; die erste bleibt. Jede Ansicht hat ihre eigene Stelle, ihren Zoom und ihre Auswahl.
3. Ziehen Sie einen Reiter aus seiner Reiterleiste. Eine hervorgehobene Fläche zeigt, wohin er kommt:
    - nahe am linken, rechten, oberen oder unteren Rand einer Gruppe: eine neue Gruppe auf dieser Seite;
    - auf die Reiterleiste einer anderen Gruppe oder in deren Mitte: Der Reiter kommt in diese Gruppe;
    - außerhalb der Fenster von Circuit Simulator: Der Reiter kommt an dieser Stelle in ein eigenes Fenster.

    Lassen Sie die Maustaste los, um ihn abzulegen, oder brechen Sie mit ++"Esc"++ ab. Innerhalb der eigenen Reiterleiste ändert das Ziehen nur die Reihenfolge der Reiter.

<figure markdown="span">
  ![Ein Blatt-Reiter, gezogen auf die untere Hälfte der rechten Gruppe mit der Zweiten Ansicht des Blatts Main: Die hervorgehobene Fläche zeigt die neue Gruppe, die der Reiter dort bekommt](../assets/media/light/workspace-tab-groups.png){ width="800" }
</figure>

**In andere Gruppe verschieben** im Kontextmenü des Reiters schiebt ihn in die nächste Gruppe. Verliert eine Gruppe ihren letzten Reiter, schließt sie sich, und die übrigen nehmen ihren Platz ein.

## 5. Einen Reiter in ein eigenes Fenster holen und zurück

1. Klicken Sie mit der rechten Maustaste auf den Reiter des Bauteils und wählen Sie **Tab in eigenes Fenster verschieben**. Dasselbe erreichen Sie mit **Ansicht → Tab in eigenes Fenster verschieben** oder indem Sie den Reiter aus dem Fenster ziehen. Das Bauteil erscheint in einem eigenen Fenster, das Sie z. B. auf den zweiten Bildschirm schieben können.
2. Klicken Sie in das eigene Fenster. Menüband, Bereichsanzeige und das Fenster **Eigenschaften** im Hauptfenster folgen nun seinem Reiter. Das eigene Fenster hat weder Menüband noch Menüleiste; die Tastenkürzel des Hauptfensters gelten auch dort.
3. Klicken Sie im eigenen Fenster mit der rechten Maustaste auf den Reiter und wählen Sie **Zurück ins Hauptfenster**. Der Reiter kehrt an seinen alten Platz zurück. Schließen Sie das eigene Fenster, geschieht dasselbe.

<figure markdown="span">
  ![Ein Bauteil-Reiter im eigenen Fenster neben dem Hauptfenster](../assets/media/light/workspace-own-window.png){ width="600" }
</figure>

Ein eigenes Fenster liegt immer über dem Hauptfenster, hat keine eigene Schaltfläche in der Windows-Taskleiste und schließt sich mit dem Hauptfenster. Im Hauptfenster bleibt immer mindestens ein Reiter.

## 6. Die KI in jedem Reiter fragen

1. Wechseln Sie zum Reiter des Projekts, öffnen Sie den **KI-Chat** und stellen Sie eine Frage zur Schaltung, z. B. *Wie hält sich K1 selbst?*
2. Wechseln Sie zum Reiter des Bauteils. Der Chat ist leer, denn dieser Reiter hat seine eigene Unterhaltung. Fragen Sie *Was macht dieses Bauteil?*
3. Wechseln Sie zurück zum Projekt. Die frühere Unterhaltung ist wieder da.

<figure markdown="span">
  ![Der KI-Chat neben einem Bauteil-Reiter mit dessen eigener Unterhaltung, oben rechts die Bereichsanzeige Bauteil / Symbol](../assets/media/light/ai-per-tab.png){ width="600" }
</figure>

Der Assistent weiß, zu welchem Editor der Reiter gehört. Im Bauteil-Reiter arbeitet er an Symbol, Anschlüssen und Texten des Bauteils, im Rahmen-Reiter am Rahmen und im Projekt an der Schaltung. Alle Reiter nutzen den Anbieter aus den **KI-Einstellungen**.

- Läuft noch eine Antwort, wartet der Chat mit dem Wechsel und zeigt *Antwortet in* mit dem Namen des Reiters.
- Ein Reiterwechsel oder das Schließen eines Dokuments hält die Skripte des Assistenten an.
- **Für diese Unterhaltung erlauben** gilt nur für die Unterhaltung dieses Reiters.
- Wählen Sie einen anderen Anbieter, werden die Unterhaltungen der übrigen Reiter geleert.

Der Assistent kann eine Aufgabe auch an einen anderen Reiter übergeben, z. B. ein neues Bauteil, eine Szene oder eine Baugruppe. Der andere Reiter arbeitet in seiner eigenen Unterhaltung daran; ein Szenen-, Baugruppen- oder SPS-Reiter berichtet danach an den ersten Reiter zurück. Siehe [Mit dem KI-Assistenten arbeiten](ai-assistant.md).

## Wenn etwas nicht klappt

| Meldung oder Beobachtung | Bedeutung | Abhilfe |
|---|---|---|
| *Simulation starten läuft nur in einem Projektdokument, nicht in einer Bibliothek, einem Bauteil oder einem Rahmen.* | Der aktive Reiter gehört nicht zum Projekt. | Klicken Sie auf einen Blatt-Reiter des Projekts und starten Sie dann die Simulation. |
| Der Rahmen-Reiter zeigt *(schreibgeschützt)*, nichts lässt sich ändern | Es ist ein mitgelieferter Rahmen. | Speichern Sie ihn mit **Speichern unter...** unter neuem Namen; die Kopie lässt sich bearbeiten. |
| **Tab in eigenes Fenster verschieben** ist ausgegraut | Es ist der letzte Reiter im Hauptfenster. | Öffnen Sie zuerst ein weiteres Dokument oder nehmen Sie einen anderen Reiter. |
| **Rechts teilen** und **Unten teilen** sind ausgegraut | Der Reiter ist der einzige seiner Gruppe. | Nehmen Sie **Zweite Ansicht** für eine zweite Ansicht eines Blatts, oder öffnen Sie zuerst einen weiteren Reiter in der Gruppe. |
| Das geöffnete Projekt hat das bisherige ersetzt | Das Fenster enthält genau ein Projekt. | Speichern Sie Ihre Arbeit, bevor Sie ein anderes Projekt öffnen. Bibliotheken, Bauteile und Rahmen öffnen sich dagegen neben dem Projekt. |

## Verwandte Seiten

- [Navigation](navigation.md): Zoomen, Verschieben und die Blatt-Reiter im Schaltplaneditor.
- [Eigene Bauteile erstellen](custom-parts.md): Bauteile im Symboleditor zeichnen und ändern.
- [Eigene Rahmen](page-frames.md): Rahmen, Zonen und Schriftfeld.
- [Mit dem KI-Assistenten arbeiten](ai-assistant.md): geführte Einrichtung, Anbieter, Nur lesen oder Darf ändern, Änderungen übernehmen.
