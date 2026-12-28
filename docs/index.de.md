---
title: "Circuit Simulator"
description: "Elektrische Steuerungen und Logikschaltungen zeichnen, einschalten und live bedienen: was Circuit Simulator kann und wo Sie anfangen."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# Circuit Simulator

<p class="hero-tagline">Zeichnen. Einschalten. Zusehen, wie es läuft.</p>

Zeichnen Sie einen Schaltplan, drücken Sie ++"Leertaste"++ – und die Schaltung erwacht zum Leben. Ein Druck auf den Einschalttaster, und das Schütz zieht an, der Motor läuft, die Lampe leuchtet. Ist etwas falsch verdrahtet, löst die Sicherung aus. Keine Funken, kein Rauch, keine zerstörten Bauteile.

<div class="domain-chips" markdown>
[:material-flash: Elektrische Schaltungen](electrical/index.md){ .domain-chip }
[:material-gate-and: Digitale Logik](logic/index.md){ .domain-chip }
[:material-cog-transfer-outline: SPS](plc/index.md){ .domain-chip }
[:material-weather-windy: Pneumatik](roadmap.md){ .domain-chip .is-planned title="Geplant für 0.10" }
[:material-water-pump: Hydraulik](roadmap.md){ .domain-chip .is-planned title="Geplant für 0.11" }
[:material-chip: Elektronik](roadmap.md){ .domain-chip .is-planned title="Geplant für 0.13" }
</div>

<div class="download-buttons" markdown>

[:material-download: Download für Windows<small class="download-version">@@LATEST_VERSION@@</small>](@@DOWNLOAD_URL@@){ .md-button .md-button--primary .download-button }
[:material-rocket-launch: Erste Schritte](getting-started/index.md){ .md-button }
[![Buy Me a Coffee](assets/images/shared/buy-me-a-coffee.png){ .coffee-banner .no-zoom }](https://buymeacoffee.com/alexkrieg)

</div>

</div>

<figure markdown="span">
  ![Ein Stern-Dreieck-Anlauf in Circuit Simulator im Betrieb: Leitungen nach Potenzial eingefärbt, Strom fließt, der Motor dreht sich](assets/media/light/home-hero.png){ .hero width="800" }
</figure>

## In Aktion

=== ":material-pencil-ruler: Zeichnen"

    <figure markdown="span">
      ![Auf einem leeren Blatt werden ein Taster, ein Schütz und eine Lampe platziert und verbunden; die Simulation startet, und ein Druck auf den Taster lässt die Lampe leuchten](assets/media/light/home-demo.gif){ width="800" }
    </figure>

    Bauteil auswählen, absetzen, Leitung ziehen. Verschieben Sie ein Bauteil, wandern die Leitungen mit, und das Werkzeug **Zuordnen** verbindet Anschlüsse mit einem Klick. [Zeichnen lernen :octicons-arrow-right-24:](app/drawing.md)

=== ":material-play-circle-outline: Simulieren"

    <figure markdown="span">
      ![Ein Stern-Dreieck-Anlauf schaltet im Betrieb von Stern auf Dreieck um](assets/media/light/stardelta.gif){ width="800" }
    </figure>

    Taster und Schalter bedienen Sie während der Simulation mit der Maus. Sie können anhalten, Schritt für Schritt weiterschalten und ein Zeitdiagramm aufzeichnen. [Simulation starten :octicons-arrow-right-24:](app/running-a-simulation.md)

=== ":material-gate-and: Digitale Logik"

    <figure markdown="span">
      ![Das Ampel-Beispiel in Logik im Betrieb, seine drei Ausgänge im Oszilloskop](assets/media/light/home-logic.gif){ width="800" }
    </figure>

    Gatter, Zeitglieder, Zähler und Funktionsbausteine nach IEC auf demselben Blatt wie die Steuerung. [Digitale Logik entdecken :octicons-arrow-right-24:](logic/index.md)

=== ":material-robot-outline: KI-Assistent"

    <figure markdown="span">
      ![Der KI-Assistent baut nach einem Prompt eine Selbsthaltung mit Schütz; die Änderung erscheint als Vorschau, wird übernommen, und die Schaltung läuft](assets/media/light/home-ai.gif){ width="800" }
    </figure>

    Stellen Sie Fragen zum Projekt oder lassen Sie den Assistenten eine Schaltung bauen. Jede Änderung sehen Sie zuerst, und Sie entscheiden, ob sie bleibt. Der Assistent ist anfangs ausgeschaltet, braucht eine Lizenz und arbeitet auch mit lokalen Modellen. [Den Assistenten kennenlernen :octicons-arrow-right-24:](app/ai-assistant.md)

=== ":material-file-document-multiple-outline: Dokumentieren"

    <figure markdown="span">
      ![Eine Projektseite in A3 mit Rahmen, Schriftfeld, Kontaktspiegel und Querverweisen](assets/media/light/home-documentation.png){ width="800" }
    </figure>

    Rahmen, Schriftfelder, Betriebsmittelkennzeichen, Querverweise, Stückliste und Verbindungsliste – als PDF ausgegeben. [Ein Projekt dokumentieren :octicons-arrow-right-24:](app/documenting-a-project.md)

## Zum Lernen und für die Praxis

<div class="feature-row" markdown>
<div class="feature-text" markdown>

### Live bedienen

Klicken Sie auf einen Taster und halten Sie ihn gedrückt. Das Schütz zieht an, seine Kontakte schalten um. Die Leitungsfarben zeigen das Potenzial, wandernde Punkte den Strom. Spannung und Strom jeder Leitung können Sie abfragen.

[Eine Simulation ausführen :octicons-arrow-right-24:](app/running-a-simulation.md)

</div>
<figure class="feature-media" markdown="span">
  ![Eine Steuerung im Betrieb: Leitungen unter Spannung farbig, Punkte zeigen den Stromfluss, eine Lampe leuchtet](assets/media/light/simulation-flow.png){ width="600" }
</figure>
</div>

<div class="feature-row feature-row--flip" markdown>
<div class="feature-text" markdown>

### Kaputt geht es wie in echt

Sicherungen brennen durch, Leitungsschutzschalter und Überlastrelais lösen aus, der FI-Schutzschalter erkennt den Fehlerstrom. Eine 24-V-Lampe an 230 V brennt durch. Fehler suchen, beheben, zurücksetzen.

[Schutzgeräte :octicons-arrow-right-24:](electrical/protection-devices.md) · [Überlast und Zerstörung :octicons-arrow-right-24:](electrical/damage.md)

</div>
<figure class="feature-media" markdown="span">
  ![Eine Schaltung im Betrieb, in der ein Schutzgerät ausgelöst hat](assets/media/light/protection-trip.png){ width="600" }
</figure>
</div>

<div class="feature-row" markdown>
<div class="feature-text" markdown>

### Eigenes hinzufügen

Im Symboleditor zeichnen Sie neue Bauteile mit Anschlüssen und Animationsregeln und simulieren sie sofort. Rahmen und Schriftfeld gestalten Sie selbst. Einen Ausschnitt des Schaltplans speichern Sie als Vorlage und setzen ihn wieder ein.

[Eigene Bauteile erstellen :octicons-arrow-right-24:](app/custom-parts.md) · [Eigene Rahmen :octicons-arrow-right-24:](app/page-frames.md)

</div>
<figure class="feature-media" markdown="span">
  ![Der Symboleditor mit einem Bauteil in Arbeit: Formen, Anschlüsse und Animationsregeln](assets/media/light/symbol-editor.png){ width="600" }
</figure>
</div>

<div class="feature-row feature-row--flip" markdown>
<div class="feature-text" markdown>

### Automatisch testen und bewerten

Ein Testskript drückt die Taster und prüft die Lampen. Sie führen es in der App oder auf der Kommandozeile aus und bewerten damit die Lösungen einer ganzen Klasse in einem Durchgang.

[Testskripte :octicons-arrow-right-24:](app/test-scripts.md) · [Bewerten :octicons-arrow-right-24:](app/grading-student-solutions.md)

</div>
<figure class="feature-media" markdown="span">
  ![Das Fenster Tests mit den Ergebnissen eines Testskripts](assets/media/light/tests-panel.png){ width="600" }
</figure>
</div>

## Ein Simulator, viele Fachgebiete

Jedes Fachgebiet hat eigene Bauteile und einen eigenen Abschnitt in dieser Dokumentation. Alles andere, vom Zeichnen bis zu den Skripten, funktioniert überall gleich.

<div class="grid" markdown>

<div class="card domain-card" markdown>
:material-flash:{ .lg } **[Elektrische Schaltungen](electrical/index.md)** <span class="status-badge">Verfügbar</span>

Steuerungen mit Wechsel- und Gleichspannung: Schütze, Motoren, Zeitrelais, Schutz- und Messgeräte.
</div>

<div class="card domain-card" markdown>
:material-gate-and:{ .lg } **[Digitale Logik](logic/index.md)** <span class="status-badge">Verfügbar</span>

Gatter, Flipflops, Zähler, Zeitglieder und Funktionsbausteine nach IEC 61131-3.
</div>

<div class="card domain-card" markdown>
:material-cog-transfer-outline:{ .lg } **[SPS](plc/index.md)** <span class="status-badge">Verfügbar</span>

Eine SPS-CPU mit I/O-Baugruppen, programmiert in KOP, FUP, GRAFCET oder Strukturiertem Text, mit Beobachten und Forcen.
</div>

<div class="card domain-card is-planned" markdown>
:material-weather-windy:{ .lg } **[Pneumatik](roadmap.md)** <span class="status-badge">Geplant · 0.10</span>

Ventile und Zylinder nach ISO 1219, Weg-Schritt-Diagramme, Elektropneumatik.
</div>

<div class="card domain-card is-planned" markdown>
:material-water-pump:{ .lg } **[Hydraulik](roadmap.md)** <span class="status-badge">Geplant · 0.11</span>

Pumpen, Ventile, Zylinder und Motoren auf derselben Grundlage wie die Pneumatik.
</div>

<div class="card domain-card is-planned" markdown>
:material-chip:{ .lg } **[Elektronik](roadmap.md)** <span class="status-badge">Geplant · 0.13</span>

Halbleiter und analoge Schaltungen mit Transientenanalyse.
</div>

</div>

## Wo Sie weiterlesen

<div class="grid cards" markdown>

-   :material-rocket-launch:{ .lg .middle } **Ich bin neu hier**

    ---

    Die App installieren und in zehn Minuten die erste Schaltung bauen.

    [:octicons-arrow-right-24: Erste Schritte](getting-started/index.md)

-   :material-school:{ .lg .middle } **Ich möchte die App kennenlernen**

    ---

    Navigation, Projekte, Bibliotheken, eigene Bauteile, Simulation, KI und Skripte.

    [:octicons-arrow-right-24: Arbeiten mit der App](app/index.md)

-   :material-book-open-variant:{ .lg .middle } **Ich suche etwas Bestimmtes**

    ---

    Befehle, Tastenkürzel, Signale, die Skript-API und die KI-Werkzeuge.

    [:octicons-arrow-right-24: Referenz](reference/index.md)

</div>

<p class="hero-meta">Windows 10 oder 11, 64 Bit · Elektrische Schaltungen und digitale Logik sind kostenlos · Der KI-Assistent braucht eine Lizenz · Englisch und Deutsch</p>
