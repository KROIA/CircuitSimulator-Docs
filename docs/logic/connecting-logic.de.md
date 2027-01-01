---
title: "Logik an den Steuerstromkreis anbinden"
description: "Logik über Schnittstellenpaare mit dem elektrischen Stromkreis verbinden: ein Betriebsmittel, eine elektrische Seite und eine Logikseite."
---

# Logik an den Steuerstromkreis anbinden

Jedes Blatt hat eine Domäne: **Elektrik** oder **Logik**. Logik und elektrischer Stromkreis stehen auf getrennten Blättern. Sie treffen sich in **Schnittstellenbauteilen**: Digitaleingang und Digitalausgang 24 V DC, Relaisausgang sowie Analogeingang und Analogausgang 0–10 V. Sie finden sie in der Kategorie **Schnittstellen** des Bauteilbrowsers.

Ein Beispiel Schritt für Schritt zeigt das Tutorial [Vom SPS-Eingang zum Schütz](plc-input-to-contactor.md).

## Ein Betriebsmittel, zwei Seiten

Ein Schnittstellenbauteil ist ein Betriebsmittel mit zwei Seiten:

- die **elektrische Seite** mit den elektrischen Anschlüssen (zum Beispiel I und M eines Digitaleingangs, 11 und 14 eines Relaisausgangs). Sie steht auf einem Elektrik-Blatt.
- die **Logikseite** mit dem einen Logikanschluss (OUT eines Eingangs, IN eines Ausgangs). Sie steht auf einem Logik-Blatt.

Beide Seiten zusammen sind ein **Schnittstellenpaar**. Sie haben ein gemeinsames BMK (zum Beispiel *K1*), dieselben Parameter und einen Eintrag in der Stückliste. In der Simulation arbeiten sie als ein Bauteil. Ändern Sie einen Parameter auf einer Seite, ändert sich das Paar.

<figure markdown="span">
  ![Das Schnittstellenpaar K1: links die elektrische Seite auf dem Elektrik-Blatt (Anschlüsse I und M, Querverweis /2.2), rechts die Logikseite auf dem Logik-Blatt (Ausgang OUT, Querverweis /1.2)](../assets/media/light/interface-pair.png){ width="600" }
</figure>

## Andere Seite platzieren

1. Platzieren Sie das Schnittstellenbauteil auf einem Blatt. Sie erhalten die Seite für die Domäne dieses Blatts.
2. Klicken Sie mit der rechten Maustaste auf das Bauteil und wählen Sie **Andere Seite platzieren**. Circuit Simulator platziert die andere Seite, an dasselbe Betriebsmittel gebunden:
    - in der anderen Hälfte eines geteilten Tabs, wenn diese ein Blatt der anderen Domäne zeigt;
    - sonst auf dem ersten Blatt der anderen Domäne im Block;
    - sonst auf einem neuen Blatt *<Blatt> – Logik*, das Circuit Simulator anlegt.

Der ganze Schritt ist ein Rückgängig-Schritt. **Andere Seite platzieren** ist aus, wenn beide Seiten schon platziert sind.

## Schnittstelle bearbeiten (geteilter Tab)

Um beide Seiten zugleich zu sehen, wählen Sie eine Seite aus und wählen Sie **Werkzeuge › Schnittstelle › Schnittstelle bearbeiten**. Sie können auch mit der rechten Maustaste darauf klicken und **Schnittstelle bearbeiten** wählen oder die Seite mit **Strg+Doppelklick** öffnen.

Ein geteilter Tab öffnet sich als eigener Tab neben den Tabs der beiden Blätter: links das Elektrik-Blatt, rechts das Logik-Blatt. Jede Hälfte ist ein normales Blatt. Das Menüband folgt der Hälfte, in der Sie arbeiten. Die Partnerseite der ausgewählten Seite ist in der anderen Hälfte gestrichelt umrandet. Mit ++esc++ oder dem Schließen des Tabs kommen Sie zurück. Dabei schließt sich nur der geteilte Tab; die Tabs der Blätter bleiben offen.

## Querverweise

Unter jeder Seite schreibt Circuit Simulator, wo die andere Seite steht, zum Beispiel */2.3* (Blatt 2, Spalte 3). Ein Doppelklick springt zur anderen Seite; **Zurück** (++alt+left++) bringt Sie zurück.

## Seiten ohne Partner

Eine Seite ohne Partner funktioniert im Editor, aber **Simulation › Prüfen › Schaltung** meldet sie im Panel **Meldungen**: eine Warnung, wenn die andere Seite fehlt, ein Fehler, wenn eine Seite doppelt platziert ist.

## Ältere Projekte

Projekte aus Circuit Simulator 0.11.0 oder älter können Logik- und Elektrikbauteile auf einem Blatt haben, verbunden über Koppelglieder. Ein solches Blatt wird beim Öffnen aufgeteilt: Das Blatt behält seinen elektrischen Inhalt, ein neues Blatt *<Blatt> – Logik* erhält den Logikinhalt, und jedes Koppelglied wird zu einem Schnittstellenpaar mit demselben BMK. Die Schaltung simuliert wie vorher. Alter Inhalt, den Sie einfügen, wird genauso aufgeteilt.
