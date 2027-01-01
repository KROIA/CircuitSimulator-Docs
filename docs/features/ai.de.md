---
title: "KI-Assistent"
description: "Die Funktion KI-Assistent: Fragen zum Projekt stellen oder den Assistenten eine Schaltung bauen und testen lassen, und entscheiden, was bleibt. Braucht eine kostenlose Lizenzdatei."
---

# KI-Assistent

Beschreiben Sie die gewünschte Schaltung, und der Assistent setzt die Bauteile, verbindet sie, führt die Prüfung aus und testet die Schaltung in einer privaten Simulation. Oder fragen Sie, warum K1 nicht angezogen bleibt: Er liest Ihr Projekt und antwortet. Jede Änderung sehen Sie zuerst, und Sie entscheiden, ob sie bleibt.

<figure markdown="span">
  ![Der KI-Assistent baut aus einer Anfrage eine Selbsthaltung mit Schütz; die Änderung wird angezeigt, übernommen, und die Schaltung läuft](../assets/media/light/home-ai.gif){ width="800" }
</figure>

## Das Wichtigste

- **Ein Chat je Editor**: Alle Blätter eines Projekts (Elektrik, Logik, SPS) teilen sich einen Chat. Ein Szenen-, Baugruppen-, Bauteil-, Rahmen- oder Bibliotheks-Tab hat einen eigenen. Der Chat folgt jedem Tabwechsel und spricht so immer über den Tab, der vorne liegt.
- **In jedem Editor**: Im Menüband hat der Tab **Werkzeuge** die Gruppe **KI**.
- **Fragen zum Projekt**: Der Assistent liest die Netzliste und die Prüfmeldungen und erklärt. Nennt er ein Bauteil, kann er das Blatt öffnen und das Bauteil pulsieren lassen.
- **Bauen lassen**: Mit **Darf ändern** (dem Umschalter im Kopf des Chats) setzt, verbindet und ändert er Bauteile, fügt Blätter hinzu und kann Ihre Simulation steuern.
- **Sie behalten die Kontrolle**: Alle seine Änderungen bilden eine *KI-Änderung*. Hinzugefügte Bauteile sind grün umrandet, geänderte blau, entfernte gestrichelt. **Übernehmen** macht daraus einen Rückgängig-Schritt, **Verwerfen** stellt das Projekt genau wie vorher wieder her.
- **Er fragt zuerst**: bevor er etwas löscht, das schon da war, ein neues Projekt beginnt oder Ihre Simulation startet oder stoppt.
- **Private Simulation**: Er testet an einer Kopie Ihres Projekts. Ihre eigene Simulation und der Rückgängig-Verlauf bleiben unberührt.
- **Wiederherstellungspunkte**: Vor jeder KI-Änderung speichert Circuit Simulator einen Wiederherstellungspunkt Ihres Projekts.
- **Anbieter nach Wahl**: Ollama (lokale Modelle auf Ihrem Computer), ein Claude-Abonnement (Claude-Code-Anmeldung) oder ein OpenAI-kompatibler Server.
- **Datenschutz**: anfangs ausgeschaltet. Mit Ollama oder einem Server auf `localhost` verlässt nichts Ihren Computer. API-Schlüssel werden nie gesendet; von Ihren Dateien liest er nur die Projektdateien im Projektordner.

<div class="feature-row" markdown>
<div class="feature-text" markdown>

### Was Sie damit tun können

Lassen Sie aus einem Satz eine Selbsthaltung für einen Motor entwerfen, finden Sie heraus, warum eine Schaltung nicht funktioniert, oder lassen Sie wiederkehrende Arbeit von einem kurzen Skript erledigen, das Sie zuerst freigeben.

</div>
<figure class="feature-media" markdown="span">
  ![Die KI-Änderungsleiste mit der Hervorhebung](../assets/media/light/ai-edit-bar.png){ width="600" }
</figure>
</div>

### Für wen

- **Lernende und Studierende**, die sich eine Schaltung Schritt für Schritt erklären lassen wollen.
- **Lehrpersonen**, die Übungen und Beispiele schneller vorbereiten.
- **Alle**, die einen ersten Entwurf einer Schaltung prüfen und verbessern wollen.

## Mehr erfahren

- [Mit dem KI-Assistenten arbeiten](../app/ai-assistant.md)
- [Referenz der KI-Werkzeuge](../reference/ai-tools.md)

## Verfügbarkeit

Der KI-Assistent braucht eine Lizenzdatei mit der Funktion **KI**. **Sie kostet nichts** (Preis *Kostenlos*). Öffnen Sie in der App **Hilfe › Lizenz...**, klicken Sie auf **Lizenz anfordern...** und aktivieren Sie die Lizenz dort. Die Schritte stehen unter [Funktionen](index.md#so-erhalten-sie-eine-lizenz).

**Extras › KI-Assistent...** richtet den Assistenten in einem geführten Durchgang ein: die Lizenz, den Anbieter mit **Verbindung testen**, den Modus, dann öffnet sich der Chat.
