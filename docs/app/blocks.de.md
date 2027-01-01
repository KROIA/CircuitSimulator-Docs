---
title: "Blöcke"
description: "Bauteile zu hierarchischen Blöcken mit Ports, Parametern und Bussen zusammenfassen und aus Bibliotheken wiederverwenden."
---

# Blöcke

Ein **Block** ist ein Stück Schaltung mit eigenen Blättern, verpackt in ein Symbol. Sie zeichnen ihn einmal und setzen ihn so oft, wie Sie wollen. Jede gesetzte Kopie ist eine **Instanz** des Blocks, mit dem Kennbuchstaben A: A1, A2 und so weiter.

Ein Block kann selbst wieder Blöcke enthalten. So hat eine Schaltung mehrere Ebenen, wie eine Maschine mit ihren Baugruppen.

Beispiel: Ein Block *Verzögertes Licht* enthält ein Zeitrelais, einen Kontakt und eine Lampe. Sie setzen ihn zweimal, als A1 und A2, und geben jedem eine eigene Verzögerung.

Zum Ausprobieren öffnen Sie **Datei → Beispiel öffnen → Elektrik → Verschachtelte Blöcke**: zwei verzögerte Lichter, jedes ein Block mit einer verschachtelten Zeitstufe.

![Das Beispiel Verschachtelte Blöcke](../assets/media/light/blocks-nested-example.png)

## Einen Block anlegen

### Ein neuer, leerer Block

1. Klicken Sie im Panel **Projekt** mit der rechten Maustaste auf **Blöcke** und wählen Sie **Neuer Block**. Alternativ: **Einfügen → Block → Neuer Block**.
2. Geben Sie dem Block einen Namen. Im Panel **Projekt** können Sie ihn jederzeit mit ++f2++ umbenennen.
3. Der Block öffnet sich mit einem leeren Blatt. Zeichnen Sie seine Schaltung wie gewohnt.
4. Setzen Sie Ports für die Verbindungen nach außen (siehe unten).

### Ein Block aus einem Stück Ihrer Schaltung

Ihr Blatt ist gewachsen, und ein Teil davon gehört zusammen? Machen Sie einen Block daraus.

1. Wählen Sie die Bauteile und Leitungen aus, die in den Block sollen.
2. Klicken Sie mit der rechten Maustaste auf eines davon und wählen Sie **Block aus Auswahl erstellen**.

Die Auswahl wird durch eine Instanz des neuen Blocks ersetzt. Elektrisch bleibt die Schaltung gleich: Jedes Netz, das die Auswahl verlässt, wird zu einem Port des Blocks, und die Betriebsmittel darin behalten ihr BMK.

![Block aus Auswahl erstellen](../assets/media/light/blocks-create-from-selection.png)

Der Befehl wird mit einer Meldung im Panel **Meldungen** abgelehnt, wenn die Auswahl auf mehr als einem Blatt liegt, einen Port enthält oder nur einen Teil der Bauteile eines Betriebsmittels umfasst. Ein Betriebsmittel wandert immer mit allen seinen Bauteilen.

### Einen Block auflösen

Klicken Sie mit der rechten Maustaste auf eine Instanz und wählen Sie **Block auflösen**. Ihr Inhalt kommt zurück aufs Blatt, und jeder Port wird zu einer Leitung nach außen. Der Block selbst bleibt im Projekt, andere Instanzen funktionieren also weiter.

## Ports: die Verbindungen nach außen

Ein Block ist über **Ports** mit der übrigen Schaltung verbunden. Jeder Port, den Sie im Block setzen, wird zu einem **Anschluss** an seinem Symbol.

Einen Port setzen Sie über **Einfügen → Block**:

| Schaltfläche | Anschluss am Symbol |
|---|---|
| **Eingang** | links |
| **Ausgang** | rechts |
| **Bidirektional** | unten |

Wählen Sie einen Port aus und geben Sie ihm im Panel **Eigenschaften** einen **Namen**, zum Beispiel `L+` oder `IN`. Der Name steht neben dem Anschluss.

Im Block wirkt eine Leitung zum Port wie eine Leitung zum Anschluss außen. Port und Anschluss sind derselbe Punkt der Schaltung.

## In einen Block hinein und zurück

- Ein **Doppelklick** auf eine Instanz führt hinein. Das geht beim Bearbeiten und während der Simulation.
- Beim Bearbeiten ändert eine Änderung in einer Instanz den Block selbst, also jede Instanz.
- **Eine Ebene nach oben** (++"Bild auf"++, ++"Alt"+"Pfeil oben"++ oder ++"Esc"++) führt wieder hinaus. ++"Esc"++ bricht zuerst ab, was Sie gerade tun, und hebt die Auswahl auf; das nächste ++"Esc"++ geht nach oben.
- **Eine Ebene nach unten** (++"Bild ab"++) führt in die ausgewählte Instanz.
- Mit Rechtsklick auf eine Instanz und **In einem neuen Tab öffnen** bleibt das äußere Blatt zusätzlich offen.

Der Pfad oben links in der Ansicht zeigt, wo Sie sind. Ein Klick auf eine Ebene im Pfad springt dorthin.

![Der Pfad in einem verschachtelten Block](../assets/media/light/blocks-breadcrumb.png)

Während die Simulation läuft, hat jede Instanz ihren eigenen Zustand. Gehen Sie in einer Ansicht in A1 und in einer zweiten Ansicht in A2, dann sehen Sie beide nebeneinander. Mehr unter [Navigation](navigation.md).

![Zwei Instanzen nebeneinander](../assets/media/light/blocks-split-view.png)

## Der Tab Block

Solange Sie in einem Block sind und bearbeiten, hat das Menüband einen Tab **Block**:

- **Darstellung** öffnet das Aussehen des Blocks in einem eigenen Tab: Anschlüsse an den Seiten verschieben, Größe, Titel, Beschreibung und ein Bild ändern.
- **Parameter** öffnet die Parametertabelle des Blocks.
- **Sperren** sperrt den Block (siehe unten).

## Parameter

Ein Block kann eigene **Parameter** haben, zum Beispiel eine Verzögerung, die jede Instanz selbst festlegt.

1. Gehen Sie in den Block und wählen Sie **Block → Parameter**.
2. Klicken Sie auf **Parameter hinzufügen**. Geben Sie einen Schlüssel ein, zum Beispiel `delay`, dazu eine Beschriftung, einen Typ, eine Einheit und einen Standardwert.
3. Klicken Sie auf **OK**.

![Die Parametertabelle eines Blocks](../assets/media/light/blocks-parameters.png)

Wählen Sie nun eine Instanz aus. Ihre Parameter erscheinen im Panel **Eigenschaften**, und jede Instanz behält ihren eigenen Wert. Ein leerer Wert bedeutet: der Standardwert.

### Formeln

Ein Wert, der mit `=` beginnt, ist eine Formel. Im Block *Verzögertes Licht* könnte die Verzögerung des Zeitrelais `=delay*2` sein. In A1 mit `delay` = 1 wartet das Relais 2 s, in A2 mit `delay` = 3 wartet es 6 s.

Formeln kennen `+ - * /`, Klammern, SI-Vorsätze wie `4.7k` oder `100m` und die Parameterschlüssel des Blocks, in dem das Bauteil sitzt.

### Verwaiste Werte

Hat ein Block einen Parameter nicht mehr, behalten die Instanzen ihren alten Wert dafür. Das Panel **Eigenschaften** listet diese unter **Verwaiste Werte** mit einer Schaltfläche **Entfernen**.

## Busse

Ein **Bus** fasst mehrere Leiter zu einer dicken Leitung zusammen, zum Beispiel L1, L2, L3 und N.

1. Klicken Sie im Panel **Projekt** mit der rechten Maustaste auf **Bustypen** und wählen Sie **Neuer Bustyp...**.
2. Geben Sie ihm einen Namen und fügen Sie seine Leiter mit **Leiter hinzufügen** hinzu.
3. Soll ein Block einen Bus-Anschluss bekommen, tragen Sie beim Port als Bustyp diesen Namen ein.

Für jeden Bustyp bietet die Bibliothek ein Aufteilungsbauteil an. Es führt den Bus in seine einzelnen Leiter auseinander. **Bustyp bearbeiten...** ändert einen Bustyp später; einer, der noch verwendet wird, lässt sich nicht löschen.

## Sehen, wo ein Block verwendet wird

Im Panel **Projekt** listet jeder Block die Stellen, an denen er verwendet wird, zum Beispiel *A1/A3*. Ein Doppelklick auf eine Stelle öffnet diese Instanz. **Verwendungsnachweis** im Kontextmenü klappt diese Liste auf.

## Gesperrte Blöcke

Ein **gesperrter** Block lässt sich setzen, simulieren und exportieren, aber niemand kann hineinschauen oder ihn ändern. Anschlüsse, Name und Parameter bleiben sichtbar. Das hilft zum Beispiel einer Lehrkraft, oder wenn Sie eine fertige Baugruppe weitergeben.

- Einen offenen Block sperren Sie mit **Block → Sperren**.
- Entsperren geht im Panel **Projekt**: Rechtsklick auf den Block, dann **Entsperren**.
- Das Panel **Projekt** zeigt bei gesperrten Blöcken ein Schloss.

## Blöcke aus einer Bibliothek

Ein Block aus einer Bibliothek ist in Ihrem Projekt **schreibgeschützt**. Sie können ihn beliebig oft setzen, aber nicht ändern. Wollen Sie ihn doch ändern, klicken Sie ihn im Panel **Projekt** mit der rechten Maustaste an und wählen **Lokale Kopie erstellen**. Ihre Kopie ist dann nicht mehr mit der Bibliothek verbunden.

**Extras → Bibliotheken → Block in Bibliothek exportieren...** schreibt einen eigenen Block in eine Bibliothek, damit andere Projekte ihn nutzen können. Mehr unter [Bibliotheken](libraries.md).

## Verwandte Seiten

- [Navigation](navigation.md)
- [Projekte, Blätter und Seiten](projects.md)
- [Bibliotheken](libraries.md)
