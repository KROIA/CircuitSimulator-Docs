---
title: "Eine Bibliothek mit der Klasse teilen"
description: "Eine Lehrkraft erstellt eine Bibliothek und ein Projekt; die Lernenden öffnen das Projekt, beantworten den Bibliotheksabgleich und erhalten die Aktualisierungen der Lehrkraft, auch auf schreibgeschützten Schul-PCs."
---

# Eine Bibliothek mit der Klasse teilen

In dieser Anleitung erstellt eine Lehrkraft eine Bibliothek mit den Bauteilen und Rahmen eines Kurses und gibt ein Projekt aus, das sie verwendet. Die Lernenden öffnen das Projekt, und Circuit Simulator bringt die Elemente der Lehrkraft mit dem Dialog **Bibliotheksabgleich** auf ihre PCs. Später ändert die Lehrkraft ein Bauteil, und die Lernenden erhalten die neue Version. Sie sehen auch, was geschieht, wenn Lernende ein Bauteil der Lehrkraft selbst geändert haben, und wie alles auf Schul-PCs funktioniert, deren Bibliotheksordner schreibgeschützt ist. Das dauert etwa fünfzehn Minuten.

<figure markdown="span">
  ![Der Bibliotheksabgleich mit je einer Zeile jeder Art: neuer im Projekt, neuer in Ihrer Bibliothek, auf beiden Seiten geändert, nicht in Ihren Bibliotheken und gleich](../assets/media/light/library-sync.png){ width="600" }
</figure>

## Bevor Sie beginnen

- **Lehrkraft:** Circuit Simulator und einige eigene Bauteile oder ein eigener Rahmen (siehe [Eigene Bauteile erstellen](custom-parts.md) und [Eigene Rahmen](page-frames.md)).
- **Lernende:** Circuit Simulator. Die Bibliotheksdatei brauchen sie nicht: Jedes Projekt enthält eine Kopie jedes Bibliothekselements, das es verwendet.

Jedes Bibliothekselement (ein Bauteil, ein Block, ein Rahmen oder eine Baugruppe) hat eine feste **ID**, eine **Revision**, die seine gespeicherten Änderungen zählt, und einen **Verlauf** seiner früheren Stände. Damit weiß Circuit Simulator, welche Kopie eines Elements neuer ist, auch wenn Sie es umbenennen. Elemente werden nie über ihren Namen verglichen.

## 1. Lehrkraft: die Bibliothek erstellen

1. Wählen Sie **Extras → Bibliotheken → Neue Bibliothek...** und speichern Sie die Datei, zum Beispiel `Schule.cslib`. Circuit Simulator nimmt ihren Ordner in Ihre Bibliotheksordner auf.
2. Öffnen Sie eines Ihrer Bauteile, sodass es in einem Tab **Bauteil** erscheint. Klicken Sie im Menüband-Tab **Bauteil** in der Gruppe **Bibliothek** auf **In Bibliothek speichern...**.
3. Wählen Sie Ihre neue Bibliothek, schreiben Sie einen **Änderungshinweis** (zum Beispiel *Erste Version*) und klicken Sie auf **Speichern**. Das Bauteil kommt mit allen Bauteilen und Rahmen, die es verwendet, in die Bibliothek, und die Statusleiste nennt die Bibliothek und ihre Datei.

    Noch keine Bibliothek? **Neue Bibliothek...** im selben Dialog erstellt eine und wählt sie aus. Kann keine Ihrer Bibliotheken beschrieben werden, bietet die Liste **Meine Bibliothek (neu)** an: **Speichern** legt dann `Meine Bibliothek.cslib` in Ihrem Bibliotheksordner an.
4. Für einen Rahmen: Öffnen Sie ihn in seinem Tab **Rahmen** und verwenden Sie **In Bibliothek speichern...** im Menüband-Tab **Bibliothek** des Rahmeneditors.

Das Bibliotheks-Panel zeigt Ihre Bibliothek mit ihren Elementen. In einem Tab **Bauteil** heißt dieses Panel **Bauteilbibliothek**, in einem Tab **Rahmen** **Rahmenbibliothek**. Schreibgeschützte Bibliotheken sind unter **In Bibliothek speichern...** ausgegraut, und die Zeile sagt, warum; die mitgelieferten Bibliotheken sind immer schreibgeschützt.

## 2. Lehrkraft: das Projekt erstellen und ausgeben

1. Erstellen Sie das Projekt der Lektion und platzieren Sie die Bauteile Ihrer Bibliothek auf seinen Blättern. Verwenden Sie Ihren Rahmen auf den Seiten.
2. Speichern Sie das Projekt und geben Sie die `.csim`-Datei aus, zum Beispiel im Schulnetz oder auf Ihrer Lernplattform.

Das Projekt enthält eine Kopie jedes Bibliothekselements, das es verwendet. So öffnet es sich auf jedem PC gleich und sieht gleich aus, auch auf einem PC ohne Ihre Bibliotheken.

## 3. Lernende: das Projekt öffnen

1. Wählen Sie **Datei → Öffnen...** und öffnen Sie das Projekt der Lehrkraft.
2. Circuit Simulator vergleicht jedes Bibliothekselement des Projekts mit den Bibliotheken auf diesem PC. Wenn sich etwas unterscheidet, öffnet sich der Dialog **Bibliotheksabgleich**.

Der Dialog listet die Elemente nach Bibliothek, mit **Element**, **Art**, der Revision im **Projekt** und auf **Dieser PC**, dem **Status**, der **Aktion** und den **Änderungshinweisen** der neueren Seite. **Was bedeutet das?** öffnet die Hilfeseite zu den Bibliotheken.

| Status | Bedeutung | Vorgabe | Andere Wahl |
|---|---|---|---|
| **Nicht in Ihren Bibliotheken** | Auf diesem PC fehlt das Element noch. | **Zu meinen Bibliotheken hinzufügen** | **Ablehnen** |
| **Neuer im Projekt** | Das Projekt der Lehrkraft hat eine neuere Version. | **Meine Bibliothek aktualisieren** | **Ablehnen** |
| **Neuer in Ihrer Bibliothek** | Auf dem PC liegt schon eine neuere Version. | **Das Projekt aktualisieren** | **Ablehnen** |
| **Auf beiden Seiten geändert** | Beide Seiten haben das Element geändert. | **Ablehnen** | **Meine ersetzen (Sicherung bleibt)**, **Beide behalten** |
| **Gleich** | Beide Kopien sind gleich. | **Verknüpft** | — |

3. Prüfen Sie die Aktionen und klicken Sie auf **Anwenden**. Die Änderungen am Projekt sind ein Rückgängig-Schritt. Importierte Elemente kommen in `Imported.cslib` im ersten beschreibbaren Bibliotheksordner auf diesem PC.

**Später entscheiden** ändert nichts: Das Projekt verwendet seine eigenen Kopien, und der Dialog fragt beim nächsten Öffnen des Projekts wieder. Auch **Ablehnen** verliert nichts: Das Projekt behält seine Kopie, die Bibliothek bleibt, wie sie ist, und Circuit Simulator fragt erst wieder, wenn die Bibliothek eine andere Version anbietet.

Sie können den Dialog jederzeit selbst öffnen: **Extras → Bibliotheken → Nach Bibliotheksaktualisierungen suchen**.

## 4. Lehrkraft: ein Bauteil ändern, Lernende aktualisieren

1. Die Lehrkraft ändert ein Bauteil und speichert es wieder mit **In Bibliothek speichern...** und einem **Änderungshinweis**, zum Beispiel *Spulenspannung 24 V DC*. Das Bauteil erhält die nächste Revision.
2. Die Lehrkraft speichert das Projekt der nächsten Lektion mit dem neuen Bauteil.
3. Lernende öffnen dieses Projekt. Das Bauteil erscheint als **Neuer im Projekt**, der Änderungshinweis unter **Änderungshinweise**, und die Aktion ist **Meine Bibliothek aktualisieren**. **Anwenden** schreibt die neue Version in ihre eigene Bibliothek.

Wer die Aktualisierungen der Lehrkraft künftig ohne Nachfrage übernehmen will, wählt einmal eine Zeile der Bibliothek der Lehrkraft und klickt auf **Aus dieser Bibliothek immer aktualisieren**. Circuit Simulator merkt sich das pro Bibliothek. Aktualisiert wird nur auf die neuere Version, nie auf eine ältere.

**Auf alle aus dieser Bibliothek anwenden** übernimmt die gewählte Aktion für alle Elemente derselben Bibliothek.

## 5. Wenn Lernende ein Bauteil der Lehrkraft geändert haben

Es gibt keine Sperre: Lernende dürfen ein Bauteil aus der Bibliothek der Lehrkraft ändern. Ändert die Lehrkraft dasselbe Bauteil ebenfalls, ist keine Kopie ein früherer Stand der anderen. Das Bauteil ist **auf beiden Seiten geändert**, und der Dialog bietet an:

- **Ablehnen** (die Vorgabe): Das Projekt behält die Kopie der Lehrkraft, die Bibliothek der Lernenden ihre eigene.
- **Meine ersetzen (Sicherung bleibt)**: Die Kopie der Lehrkraft ersetzt die der Lernenden in der Bibliothek. Deren Version kommt vorher in eine Sicherung, in den Ordner `.backup` neben der Bibliotheksdatei.
- **Beide behalten**: Die Kopie der Lehrkraft erhält eine neue ID und bleibt im Projekt, neben der Version der Lernenden in der Bibliothek.

## 6. Schreibgeschützte Schul-PCs

Auf einem verwalteten PC kann der Bibliotheksordner schreibgeschützt sein. Circuit Simulator schreibt nie in eine schreibgeschützte Bibliothek oder einen schreibgeschützten Ordner. Es prüft das nicht einmal durch einen Schreibversuch.

- Importe und Aktualisierungen kommen in `Imported.cslib` im ersten Bibliotheksordner, den die Lernenden beschreiben dürfen.
- Gibt es keinen solchen Ordner, legt Circuit Simulator den Ordner `Libraries` im Benutzerdatenordner an und nimmt ihn in die Bibliotheksordner auf.
- Im Dialog heißt **Meine Bibliothek aktualisieren** dann **In meine Bibliothek „Imported“ kopieren**, und **Meine ersetzen (Sicherung bleibt)** wird nicht angeboten.

So können die Lernenden mit den Projekten der Lehrkraft arbeiten, auch wenn die Informatikabteilung die Kursbibliothek schreibgeschützt installiert hat. Die Bibliotheksordner stellen Sie unter **Extras → Bibliotheken → Ordner verwalten...** ein.

## 7. Den Stand im Bibliotheks-Panel sehen

Die Panels **Bauteilbibliothek** und **Rahmenbibliothek** zeigen jedes Element mit **Name**, **Revision** und **Status**:

| Status | Bedeutung |
|---|---|
| **Verknüpft** | Die Kopie des Projekts ist gleich wie die der Bibliothek. |
| **Abgelehnt** | Sie haben gewählt, die Kopie des Projekts zu behalten. |
| **Auf beiden Seiten geändert** | Projekt und Bibliothek haben dieses Element beide geändert. |

<figure markdown="span">
  ![Die Bauteilbibliothek mit der geöffneten Schulbibliothek: Elemente mit Revision und den Status Verknüpft, Abgelehnt und Auf beiden Seiten geändert](../assets/media/light/library-browser-parts.png){ width="400" }
</figure>

<figure markdown="span">
  ![Die Rahmenbibliothek: der Schulrahmen verknüpft, darunter Meine Rahmen und die mitgelieferten Rahmen](../assets/media/light/library-browser-frames.png){ width="400" }
</figure>

Klicken Sie mit der rechten Maustaste auf ein Element und wählen Sie **Revisionen anzeigen...**, um den Dialog **Revisionen** zu öffnen. Er listet die Revisionen, die neueste zuerst, mit **Revision**, **Fingerabdruck** (ein kurzer Code des Inhalts: gleicher Fingerabdruck heißt gleiche Revision), **Änderungshinweis** und **Zustand**: welche Revision **Dieses Dokument**, die **Bibliothek** und jede **Sicherungskopie** enthält. **Vergleichen** zeigt, in welchen Feldern sich eine Revision unterscheidet. **Als neue Revision wiederherstellen** schreibt eine Sicherung als nächste Revision zurück in die Bibliothek.

<figure markdown="span">
  ![Die Revisionen des Schützes: Revision 3 in diesem Dokument, Revision 2 in der Bibliothek, verglichen](../assets/media/light/library-history.png){ width="600" }
</figure>

## Wenn etwas nicht klappt

| Meldung oder Anzeichen | Bedeutung | Was tun |
|---|---|---|
| Der Dialog öffnet sich bei jedem Öffnen des Projekts | Es wurde **Später entscheiden** gewählt. | Wählen Sie eine Aktion und klicken Sie auf **Anwenden**, oder **Ablehnen** Sie das Element. |
| Die Bibliothek von Lernenden wird nicht aktualisiert | Die Bibliothek ist schreibgeschützt, oder diese Version wurde abgelehnt. | Suchen Sie das Element in `Imported.cslib`. Ein abgelehntes Element wird wieder angeboten, wenn die Bibliothek eine andere Version hat. |
| Die Bibliothek ist unter **In Bibliothek speichern...** ausgegraut | Die Bibliothek ist schreibgeschützt (mitgeliefert, oder Datei oder Ordner schreibgeschützt); die Zeile sagt, was zutrifft. | Klicken Sie im Dialog auf **Neue Bibliothek...**, oder wählen Sie **Meine Bibliothek (neu)**. |
| Eigene Änderungen der Lernenden sind nach **Meine ersetzen (Sicherung bleibt)** weg | Die Version der Lehrkraft hat sie ersetzt. | Öffnen Sie **Revisionen anzeigen...** und verwenden Sie **Als neue Revision wiederherstellen** auf der Sicherung. |

## Verwandte Seiten

- [Bibliotheken](libraries.md): der Bauteilbrowser, eigene Bibliotheken und der Verlauf eines Elements.
- [Eigene Bauteile erstellen](custom-parts.md): Bauteile im Symboleditor zeichnen.
- [Eigene Rahmen](page-frames.md): Rahmen, Zonen und Schriftfeld.
- [Mit mehreren Dokumenten arbeiten](several-documents.md): Projekte, Bibliotheken, Bauteile und Rahmen in einem Fenster.
