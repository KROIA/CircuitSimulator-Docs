---
title: "Vom SPS-Eingang zum Schütz"
description: "Einen Taster über einen Digitaleingang einlesen, auf einem Logik-Blatt ein Impulszeitglied laufen lassen und über einen Digitalausgang eine Schützspule schalten: Schnittstellenpaare, Andere Seite platzieren, der geteilte Tab und Querverweise."
---

# Vom SPS-Eingang zum Schütz

Elektrische Bauteile und Logikbauteile stehen auf getrennten Blättern. Ein **Schnittstellenpaar** verbindet sie: ein Betriebsmittel mit einer elektrischen Seite auf einem Elektrik-Blatt und einer Logikseite auf einem Logik-Blatt. In diesem Tutorial liest ein Taster S1 in den Digitaleingang K1 ein, ein Impulszeitglied K3 hält das Signal 5 Sekunden lang, und der Digitalausgang K2 schaltet die Schützspule Q1. Es dauert etwa fünfzehn Minuten.

<figure markdown="span">
  ![Das Logik-Blatt „Main – Logik“ mit den Logikseiten von K1 und K2, dem Impulszeitglied K3 und der Zahlenanzeige P1; der Domänen-Chip zeigt Logik](../assets/media/light/logic-sheet.png){ width="800" }
</figure>
<!-- shot: logic-sheet (Aufnahme mit dem Panel Seiten, das Main und Main – Logik listet) -->

## Bevor Sie beginnen

- Circuit Simulator 0.12 oder neuer.
- Sie können Bauteile platzieren und Leitungen zeichnen (siehe [Logikschaltungen](logic-circuits.md)).

Der Domänen-Chip links im Menüband zeigt die Domäne des aktiven Blatts: **Elektrik** oder **Logik**. Der **Bauteilbrowser** listet nur die Bauteile dieser Domäne.

## 1. Den elektrischen Eingang zeichnen

1. Wählen Sie **Datei › Neu › Projekt**. Das neue Projekt hat ein Elektrik-Blatt, `Main`.
2. Platzieren Sie aus dem **Bauteilbrowser** links eine **Gleichspannungsquelle** (G1, 24 V), rechts daneben einen **Taster Schliesser** (S1) und unter S1 den **Digitaleingang 24 V DC** aus der Kategorie **Schnittstellen**. Er erhält das BMK K1. Das ist die elektrische Seite von K1 mit den Anschlüssen **I** und **M**.
3. Klicken Sie **Start › Leitung** und zeichnen Sie die 24-V-Schiene von **L+** von G1 zum oberen Anschluss von S1, die Leitung vom unteren Anschluss von S1 zu **I** von K1 und die 0-V-Schiene von **M** von G1 zu **M** von K1.

## 2. Die Logikseite von K1 platzieren

1. Klicken Sie mit der rechten Maustaste auf K1 und wählen Sie **Andere Seite platzieren**.
2. Das Projekt hat noch kein Logik-Blatt, also legt Circuit Simulator das Blatt `Main – Logik` an und platziert die Logikseite von K1 dort, an derselben Stelle. Der ganze Schritt ist ein Rückgängig-Schritt.

Unter jede Seite schreibt Circuit Simulator, wo die andere Seite steht, zum Beispiel */2.2* (Blatt 2, Spalte 2).

<figure markdown="span">
  ![Das Schnittstellenpaar K1: links die elektrische Seite auf dem Elektrik-Blatt (Anschlüsse I und M, Querverweis /2.2), rechts die Logikseite auf dem Logik-Blatt (Ausgang OUT, Querverweis /1.2)](../assets/media/light/interface-pair.png){ width="600" }
</figure>

## 3. Das Logikprogramm bauen

Öffnen Sie das Blatt `Main – Logik` im Panel **Seiten**. Es öffnet sich in einem eigenen Tab neben `Main`. Der Domänen-Chip zeigt jetzt **Logik**, und der **Bauteilbrowser** zeigt die Logikbauteile.

1. Platzieren Sie aus **Schnittstellen** rechts den **Digitalausgang 24 V DC**. Platzieren Sie ihn zuerst, damit er das BMK K2 erhält. Das ist seine Logikseite mit dem Eingang **IN**.
2. Platzieren Sie aus **Funktionsbausteine** den Baustein **TP Impuls** (Impulszeitglied) zwischen K1 und K2. Er erhält das BMK K3. Seine **Vorgabezeit PT** ist 5 s.
3. Platzieren Sie aus **Bedienen und Anzeigen** eine **Zahlenanzeige (Gleitkomma)** (P1) unter K3 und stellen Sie ihre **Einheit** auf `s`.
4. Verbinden Sie **OUT** von K1 mit **IN** von K3, **Q** von K3 mit **IN** von K2 und **ET** von K3 mit dem Eingang von P1. P1 zeigt, wie lange der Impuls schon läuft.

## 4. Die elektrische Seite von K2 platzieren

1. Klicken Sie mit der rechten Maustaste auf K2 und wählen Sie **Andere Seite platzieren**. Circuit Simulator platziert die elektrische Seite auf `Main`, dem ersten Elektrik-Blatt des Projekts.
2. Klicken Sie auf den Tab `Main`. Platzieren Sie unter K2 eine **Schütz- / Relaisspule** (Q1).
3. Verbinden Sie **L+** von K2 mit der 24-V-Schiene, **Q** von K2 mit **A1** von Q1 und **M** von K2 sowie **A2** von Q1 mit der 0-V-Schiene.
4. Klicken Sie **Simulation › Prüfen › Schaltung**. Das Panel **Meldungen** sollte keine Fehler und keine Warnungen zeigen. Der Hinweis *Die Spule von Q1 schaltet keine Kontakte.* ist für dieses Tutorial in Ordnung.

## 5. Beide Hälften im geteilten Tab bearbeiten

1. Wählen Sie auf `Main` K1 aus und wählen Sie **Werkzeuge › Schnittstelle › Schnittstelle bearbeiten**. Sie können auch mit der rechten Maustaste auf K1 klicken und **Schnittstelle bearbeiten** wählen oder K1 mit **Strg+Doppelklick** öffnen.
2. Ein geteilter Tab `Main ▸ Main – Logik` öffnet sich. Er ist ein dritter Tab neben den Tabs `Main` und `Main – Logik`: links das Elektrik-Blatt, rechts das Logik-Blatt. Die Partnerseite des ausgewählten Bauteils ist in der anderen Hälfte umrandet.

<figure markdown="span">
  ![Der geteilte Tab „Main ▸ Main – Logik“: K1 links auf dem Elektrik-Blatt ausgewählt, seine Logikseite rechts auf dem Logik-Blatt umrandet; die Eigenschaften zeigen K1](../assets/media/light/interface-split.png){ width="800" }
</figure>

3. Klicken Sie in die rechte Hälfte. Menüband, **Bauteilbrowser** und Domänen-Chip folgen der Hälfte, in der Sie arbeiten, hier **Logik**. Wählen Sie K3 aus, um seine Parameter in den **Eigenschaften** zu sehen.

<figure markdown="span">
  ![Der geteilte Tab mit aktiver Logik-Hälfte: das Impulszeitglied K3 ausgewählt, die Eigenschaften zeigen seine Parameter, der Domänen-Chip zeigt Logik](../assets/media/light/workspace-split-tab.png){ width="800" }
</figure>

4. Drücken Sie ++esc++, um den geteilten Tab zu schließen. Nur der geteilte Tab schließt sich; die Tabs `Main` und `Main – Logik` bleiben offen.

## 6. Den Querverweisen folgen

1. Doppelklicken Sie auf `Main` auf den Querverweis */2.2* unter K1. Circuit Simulator springt zur Logikseite von K1 auf `Main – Logik`.
2. Klicken Sie **Zurück** (++alt+left++), um zurückzukehren.

## 7. Simulieren

1. Klicken Sie **Simulation › Simulation starten** (++space++).
2. Klicken Sie auf `Main` einmal auf S1. K1 liest 24 V, K3 startet seinen Impuls, und K2 schaltet Q1 ein.
3. Q1 bleibt 5 Sekunden lang an, auch nachdem Sie S1 losgelassen haben. Auf `Main – Logik` zählt P1 bis 5 s hoch. Dann fällt Q1 ab.
4. Klicken Sie **Simulation › Simulation beenden**.

## Wenn etwas nicht klappt

| Symptom | Bedeutung | Was tun |
|---|---|---|
| Der Digitaleingang fehlt im **Bauteilbrowser** | Das aktive Blatt ist ein Logik-Blatt, und der Browser zeigt die Logikbauteile. | Öffnen Sie `Main` oder suchen Sie: Bauteile der anderen Domäne erscheinen ausgegraut mit einem Hinweis; ein Klick darauf bietet in der Statusleiste **Neues Elektrik-Blatt** an. |
| Das Zeitglied hat das BMK K2 erhalten | Es wurde vor dem Digitalausgang platziert. | Benennen Sie es in den **Eigenschaften** um, oder machen Sie den Schritt rückgängig und platzieren Sie zuerst den Digitalausgang. |
| Die Warnung *Schnittstelle K2: Die Seite … ist nicht platziert; ihre Anschlüsse sind offen.* | Nur eine Seite von K2 ist platziert. | Klicken Sie mit der rechten Maustaste auf K2 und wählen Sie **Andere Seite platzieren**. |
| Q1 zieht nie an | L+ oder M von K2 ist nicht verdrahtet. | Prüfen Sie die Leitungen von K2 auf `Main` und klicken Sie **Simulation › Prüfen › Schaltung**. |
| Q1 fällt sofort ab | Die Leitung zu K2 kommt von **ET** statt von **Q** von K3. | Verbinden Sie **Q** von K3 mit **IN** von K2. |

## Verwandte Seiten

- [Logik anbinden](connecting-logic.md): Schnittstellenpaare und die anderen Koppelglieder.
- [IEC-Funktionsbausteine](iec-function-blocks.md): TP, TON, TOF und die anderen Bausteine.
- [Logikbauteile](parts.md): alle Logikbauteile mit ihren Eingängen, Ausgängen und Parametern.
- [Eine Simulation ausführen](../app/running-a-simulation.md): starten, stoppen und Geschwindigkeit.
