---
title: "Vorlagen: Teile eines Schaltplans wiederverwenden"
description: "Einen Ausschnitt des Schaltplans als Vorlage speichern und in jedem Projekt wieder einfügen."
---

# Vorlagen: Teile eines Schaltplans wiederverwenden

In dieser Anleitung beginnen Sie eine Seite mit der eingebauten Drehstromeinspeisung, zeichnen eine kleine Steuerung, speichern sie als eigene Vorlage und fügen sie wieder ein. Das dauert etwa zehn Minuten.

Eine **Vorlage** ist ein gespeichertes Stück Schaltplan (**Teil eines Blatts**) oder eine ganze Seite samt Blattformat und Feldern des Schriftfelds (**Ganze Seite**).

![Die Gruppe Vorlagen im Bauteilbrowser](../assets/media/light/blueprints-browser.png)

## 1. Eine Seite mit der Einspeisung beginnen

1. Legen Sie ein neues Projekt an (**Datei → Neu → Projekt**).
2. Öffnen Sie im Bauteilbrowser die Gruppe **Vorlagen**. In der Kategorie **Einspeisung** liegen die beiden eingebauten Vorlagen **Einspeisung 3/N/PE** und **Steuerung 24 V DC**.
3. Klicken Sie mit der rechten Maustaste auf **Einspeisung 3/N/PE** und wählen Sie **Als neue Seite einfügen**.

Eine neue Seite in A3 quer öffnet sich. Oben verlaufen L1, L2 und L3, unten N und PE. Es sind Signalquellen mit Netznamen.

## 2. Die Steuerspannung ergänzen

1. Wechseln Sie zurück zum ersten Blatt.
2. Klicken Sie in der Gruppe Vorlagen auf **Steuerung 24 V DC**. Die Vorlage hängt nun am Mauszeiger.
3. Mit **R** drehen Sie sie bei Bedarf, mit einem Klick auf das Blatt setzen Sie sie ab. **Esc** bricht ab.

Damit liegt L+ oben und M unten im Steuerteil. Netznamen behalten ihren Namen, deshalb ist jedes `L+` im Projekt dasselbe Netz.

## 3. Etwas zeichnen und speichern

1. Zeichnen Sie zwischen L+ und M eine Start-Stopp-Schaltung: einen Taster S1 als Öffner, einen Taster S2 als Schliesser, eine Schützspule K1 und ihren Selbsthaltekontakt.
2. Markieren Sie die Schaltung, aber nicht die Schienen.
3. Klicken Sie mit der rechten Maustaste auf die Auswahl und wählen Sie **Als Vorlage speichern...**.
4. Füllen Sie den Dialog aus:
   - **Name**: `Selbsthaltung K1`
   - **Beschreibung**: `Start/Stopp mit Selbsthaltekontakt`
   - **Kategorie**: `Steuerung`
   - **Symbolbild**: das gezeichnete Bild behalten oder mit **Wählen...** ein eigenes PNG oder SVG nehmen.
5. Klicken Sie auf **OK**.

![Der Dialog Als Vorlage speichern](../assets/media/light/blueprint-save.png)

Die neue Kachel erscheint in der Gruppe Vorlagen unter **Steuerung**.

Ein ganzes Blatt speichern Sie über einen Rechtsklick auf seinen Tab oder auf seine Zeile im Fenster **Seiten**: Wählen Sie dort **Blatt als Vorlage speichern...**.

## 4. Die Vorlage wieder einfügen

Klicken Sie auf Ihre Kachel und setzen Sie die Vorlage neben die erste Schaltung. Achten Sie auf die Kennzeichen: Die Kopie heißt **S3**, **S4** und **K2**, weil S1, S2 und K1 schon vergeben sind. Beim Einfügen nummeriert Circuit Simulator die Betriebsmittelkennzeichen immer neu; Netznamen und Potenziale bleiben, wie sie sind.

Jedes Einfügen ist ein eigener Rückgängig-Schritt. Mit **Strg+Z** nehmen Sie es zurück.

## 5. Eine Vorlage ändern oder löschen

Klicken Sie mit der rechten Maustaste auf die Kachel:

- **Eigenschaften...** ändert Name, Beschreibung, Kategorie und Symbolbild.
- **Löschen...** entfernt die Vorlage nach einer Rückfrage. Das lässt sich nicht rückgängig machen.
- **Im Ordner anzeigen** öffnet den Ordner mit der Datei.

Die eingebauten Vorlagen sind schreibgeschützt; Sie können sie weder ändern noch löschen.

## Wo die Dateien liegen

Jede eigene Vorlage ist eine `*.csim`-Datei im Ordner `Blueprints` Ihres Datenordners (in der portablen Version neben Circuit Simulator). Um eine Vorlage weiterzugeben, kopieren Sie die Datei in den Ordner `Blueprints` auf dem anderen Rechner. Ein Projekt enthält keine Vorlagen.

## Mit dem KI-Assistenten

Im Bearbeitungsmodus kann der KI-Assistent die Vorlagen auflisten und verwenden. Bitten Sie ihn zum Beispiel: *„Beginne eine neue Seite mit der Drehstromeinspeisung und zeichne darauf einen Direktstarter für einen Motor.“*

Siehe auch: [Referenz → KI-Werkzeuge](../reference/ai-tools.md).
