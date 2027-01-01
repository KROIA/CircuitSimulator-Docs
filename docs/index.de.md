---
title: "Circuit Simulator"
description: "Elektrische Steuerungen, Logikschaltungen und SPS-Programme zeichnen, einschalten und live bedienen: was Circuit Simulator kann, für wen es gedacht ist und wo Sie anfangen."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# Circuit Simulator

<p class="hero-tagline">Zeichnen. Einschalten. Zusehen, wie es läuft.</p>

Zeichnen Sie einen Schaltplan, drücken Sie die ++"Leertaste"++ – und die Schaltung erwacht zum Leben. Ein Druck auf den Einschalttaster, und das Schütz zieht an, der Motor läuft, die Lampe leuchtet. Ist etwas falsch verdrahtet, löst die Sicherung aus. Keine Funken, kein Rauch, keine zerstörten Bauteile.

Für Lernende in der Ausbildung und im Studium, für Lehrpersonen, die Schaltungen zeigen und bewerten, und für Fachleute, die eine Idee ausprobieren, bevor sie den Schaltschrank verdrahten.

<div class="domain-chips" markdown>
[:material-flash: Elektrische Schaltungen](electrical/index.md){ .domain-chip }
[:material-gate-and: Digitale Logik](logic/index.md){ .domain-chip }
[:material-cog-transfer-outline: SPS](plc/index.md){ .domain-chip }
[:material-weather-windy: Pneumatik](roadmap.md){ .domain-chip .is-planned title="Pausiert – noch keine Version geplant" }
[:material-water-pump: Hydraulik](roadmap.md){ .domain-chip .is-planned title="Pausiert – noch keine Version geplant" }
[:material-chip: Elektronik](roadmap.md){ .domain-chip .is-planned title="Pausiert – noch keine Version geplant" }
</div>

<div class="download-buttons" markdown>

[:material-download: Download für Windows<small class="download-version">@@LATEST_VERSION@@</small>](@@DOWNLOAD_URL@@){ .md-button .md-button--primary .download-button }
[:material-rocket-launch: Erste Schritte](getting-started/index.md){ .md-button }
[![Buy Me a Coffee](assets/images/shared/buy-me-a-coffee.png){ .coffee-banner .no-zoom }](https://buymeacoffee.com/alexkrieg)

</div>

</div>

!!! note "Zu dieser Version"
    Diese Seiten beschreiben Circuit Simulator 0.23. Der Download kann noch eine ältere Version sein. Manche der beschriebenen Funktionen kommen dann erst mit der nächsten Veröffentlichung.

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

    Gatter, Zeitglieder, Zähler und Funktionsbausteine nach IEC auf eigenen Blättern, über Schnittstellenbauteile mit der Steuerung verbunden. [Digitale Logik entdecken :octicons-arrow-right-24:](logic/index.md)

=== ":material-cog-transfer-outline: SPS"

    <figure markdown="span">
      ![Das Programmblatt des Beispiels Stern-Dreieck mit SPS, während der Motor im Stern läuft: die leitenden Kontakte und Spulen sind grün, das Zeitglied zeigt seine abgelaufene Zeit](assets/media/light/plc-monitor.png){ width="800" }
    </figure>

    Setzen Sie eine SPS mit ihren I/O-Baugruppen, schreiben Sie das Programm in KOP, FUP, GRAFCET oder Strukturiertem Text und sehen Sie ihm beim Arbeiten zu. Eingänge und Ausgänge lassen sich im Betrieb forcen. [Die SPS kennenlernen :octicons-arrow-right-24:](features/plc.md)

=== ":material-movie-open-outline: Szenen"

    <figure markdown="span">
      ![Die Schranken-Szene in der Präsentation: der Schrankenarm halb offen, von der Schaltung bewegt](assets/media/light/scene-presentation.png){ width="800" }
    </figure>

    Zeichnen Sie die Maschine, die Ihre Schaltung steuert, verknüpfen Sie ihre beweglichen Teile mit den Signalen der Schaltung, und die Schranke öffnet sich, sobald das Schütz anzieht. Im Unterricht zeigen Sie die Szene im Vollbild. [Die Visualisierung ansehen :octicons-arrow-right-24:](features/visualisation.md)

=== ":material-school-outline: Übungen"

    <figure markdown="span">
      ![Die Fassung für Lernende der Übung Selbsthaltung im Betrieb: eine Messung an der Messspitze, eine markierte Leitung und das Panel Übung mit Aufgabe, einem Hinweis und den Messungen](assets/media/light/exercise-student.png){ width="800" }
    </figure>

    Bauen Sie Störungen in eine Schaltung ein und lassen Sie die Lernenden sie mit dem Messgerät finden, oder lassen Sie sie eine Schaltung nach einer Aufgabe bauen. Die ganze Klasse bewerten Sie in einem Durchgang. [Eine Übung erstellen :octicons-arrow-right-24:](app/exercises.md)

=== ":material-robot-outline: KI-Assistent"

    <figure markdown="span">
      ![Der KI-Assistent baut nach einem Prompt eine Selbsthaltung mit Schütz; die Änderung erscheint als Vorschau, wird übernommen, und die Schaltung läuft](assets/media/light/home-ai.gif){ width="800" }
    </figure>

    Stellen Sie Fragen zum Projekt oder lassen Sie den Assistenten eine Schaltung bauen. Jede Änderung sehen Sie zuerst, und Sie entscheiden, ob sie bleibt. Der Assistent ist anfangs ausgeschaltet, braucht eine kostenlose Lizenzdatei und arbeitet auch mit lokalen Modellen. [Den Assistenten kennenlernen :octicons-arrow-right-24:](app/ai-assistant.md)

=== ":material-file-document-multiple-outline: Dokumentieren"

    <figure markdown="span">
      ![Eine Projektseite in A3 mit Rahmen, Schriftfeld, Kontaktspiegel und Querverweisen](assets/media/light/home-documentation.png){ width="800" }
    </figure>

    Rahmen, Schriftfelder, BMK, Querverweise, Stückliste und Verbindungsliste – als PDF ausgegeben. [Ein Projekt dokumentieren :octicons-arrow-right-24:](app/documenting-a-project.md)

## Zum Lernen und für die Praxis

<div class="feature-row" markdown>
<div class="feature-text" markdown>

### Live bedienen

Klicken Sie auf einen Taster und halten Sie ihn gedrückt. Das Schütz zieht an, seine Kontakte schalten um. Die Leitungsfarben zeigen das Potenzial, wandernde Punkte den Strom. Spannung und Strom jeder Leitung können Sie messen.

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

### Die Maschine bewegt sich

Setzen Sie eine Schranke, eine Tür oder ein Förderband in eine Szene und verknüpfen Sie sie mit der Schaltung. Läuft die Schaltung, bewegt sich die Maschine, und ihre Endschalter wirken auf die Schaltung zurück. Linien zeigen, welches Signal welches Teil antreibt.

[Visualisierung :octicons-arrow-right-24:](features/visualisation.md) · [Eine Schranke bewegen :octicons-arrow-right-24:](app/animate-barrier.md)

</div>
<figure class="feature-media" markdown="span">
  ![Signalverknüpfungen zeigen für die Schranke: Linien von K1 und R1 zur Schranke und von der Schranke zum Positionsschalter B1](assets/media/light/scene-link-lines.png){ width="600" }
</figure>
</div>

<div class="feature-row feature-row--flip" markdown>
<div class="feature-text" markdown>

### Übungen und Bewertung

Als Lehrperson machen Sie aus einer Schaltung eine Übung: Störungen einbauen, Hinweise, Prüfungen und eine Musterlösung hinzufügen. Dann geben Sie eine Fassung für die Lernenden aus. Sie finden die Störungen oder bauen die Schaltung und geben ab. **Abgaben bewerten...** bewertet alle Fassungen auf einmal. Testskripte prüfen eine Schaltung automatisch, in der App oder auf der Kommandozeile.

[Übungen :octicons-arrow-right-24:](app/exercises.md) · [Testskripte :octicons-arrow-right-24:](app/test-scripts.md) · [Bewerten :octicons-arrow-right-24:](app/grading-student-solutions.md)

</div>
<figure class="feature-media" markdown="span">
  ![Der Master der Lehrperson zur Übung Selbsthaltung: der Tab Übung, eine Störungsmarke an einer Leitung und das Panel Übung mit Aufgabe, Störungen und zwei Hinweisen](assets/media/light/exercise-teacher.png){ width="600" }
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
:material-weather-windy:{ .lg } **[Pneumatik](roadmap.md)** <span class="status-badge">Pausiert</span>

Ventile und Zylinder nach ISO 1219, Weg-Schritt-Diagramme, Elektropneumatik. Noch keine Version geplant.
</div>

<div class="card domain-card is-planned" markdown>
:material-water-pump:{ .lg } **[Hydraulik](roadmap.md)** <span class="status-badge">Pausiert</span>

Pumpen, Ventile, Zylinder und Motoren auf derselben Grundlage wie die Pneumatik. Noch keine Version geplant.
</div>

<div class="card domain-card is-planned" markdown>
:material-chip:{ .lg } **[Elektronik](roadmap.md)** <span class="status-badge">Pausiert</span>

Halbleiter und analoge Schaltungen mit Transientenanalyse. Noch keine Version geplant.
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

    Navigation, Projekte, Bibliotheken, eigene Bauteile, Simulation, Szenen, Übungen, KI und Skripte.

    [:octicons-arrow-right-24: Arbeiten mit der App](app/index.md)

-   :material-book-open-variant:{ .lg .middle } **Ich suche etwas Bestimmtes**

    ---

    Befehle, Tastenkürzel, Signale, die Skript-API und die KI-Werkzeuge.

    [:octicons-arrow-right-24: Referenz](reference/index.md)

</div>

<p class="hero-meta">Windows 10 oder 11, 64 Bit · Elektrik und Logik brauchen keine Lizenz · KI-Assistent, SPS-Programme, Szenen und Baugruppen sowie das Erstellen von Übungen brauchen eine kostenlose Lizenzdatei · Englisch und Deutsch</p>
