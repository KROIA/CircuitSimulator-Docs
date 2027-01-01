---
title: "Automatisieren mit Skripten"
description: "Wiederkehrende Arbeit mit Makros im Panel Skripte automatisieren und jeden Befehl über seinen Namen ausführen."
---

# Automatisieren mit Skripten

Manche Arbeit ist jedes Mal gleich: viele Bauteile umbenennen, einen Wert an jeder Lampe setzen, eine Liste von Betriebsmitteln prüfen. Das erledigt ein **Skript** für Sie. Es ist ein kurzes Programm in JavaScript, das dieselben Befehle aufruft wie das Menüband. Diese Seite zeigt das Panel **Skripte**, ein erstes Skript an einem mitgelieferten Beispiel und wie Sie ein Skript auf der Kommandozeile ausführen.

Für einen einzelnen Befehl ohne Skript nehmen Sie die **Befehlspalette** (siehe Ende dieser Seite).

## Das Panel Skripte öffnen

Klicken Sie im Menüband-Tab **Werkzeuge** in der Gruppe **Automatisierung** auf **Skripte**. Unten öffnet sich das Panel **Skripte**.

<figure markdown="span">
  ![Der Menüband-Tab Werkzeuge mit der Gruppe Automatisierung: Skripte, Tests und Alle Tests ausführen](../assets/media/light/ribbon-tools-automation.png){ width="800" }
</figure>

Das Panel enthält:

- den Editor, in den Sie das Skript schreiben;
- **Arguments (JSON):** für Werte, die Sie dem Skript mitgeben;
- die Tabs **Output** (was das Skript schreibt), **Calls** (die aufgerufenen Befehle) und **API** (alle Befehle mit ihren Argumenten);
- rechts die Liste **Methods a script can call:**. Ein Doppelklick fügt eine Methode ins Skript ein;
- unten die Schaltflächen **Check**, **Run**, **Dry run**, **Debug**, **Step**, **Next call**, **Continue** und **Stop**;
- oben **Öffnen...**, **Speichern** und **Speichern unter...** für Skriptdateien (`.js`).

Der Skripteditor ist auch in der deutschen Oberfläche englisch beschriftet.

<figure markdown="span">
  ![Das Panel Skripte mit einem Skript, das jede Meldeleuchte rot färbt, seiner Ausgabe und der Liste der Methoden, die ein Skript aufrufen kann](../assets/media/light/scripts-macro.png){ width="800" }
</figure>

## Ihr erstes Skript

Dieses Skript listet die Betriebsmittel des Beispiels Selbsthaltung mit ihren Bauteilnamen auf.

1. Öffnen Sie **Datei › Beispiel öffnen › Erste Schritte › Selbsthaltung (hier beginnen)**.
2. Öffnen Sie das Panel **Skripte**.
3. Schreiben Sie dieses Skript in den Editor:

    ```js
    // Jedes Bauteil mit BMK auflisten.
    const parts = query.parts();
    for (const part of parts)
        if (part.tag)
            log(part.tag + '  ' + part.name);
    ```

4. Klicken Sie auf **Check**. Das findet Tippfehler und unbekannte Methoden, ohne das Skript auszuführen.
5. Klicken Sie auf **Run**. Der Tab **Output** zeigt eine Zeile pro Bauteil, zum Beispiel `S2  Pushbutton NO` oder `K1  Contactor / relay coil`. `part.name` ist immer der englische Name des Bauteils, auch in der deutschen Oberfläche. Ein Betriebsmittel mit mehreren Bauteilen, wie K1 mit Spule und Hilfskontakten, erscheint einmal pro Bauteil.

`log()` schreibt eine Zeile in **Output**. `print()` und `console.log()` tun dasselbe.

### Was beim Ausführen geschieht

- **Run** ändert das Projekt. Alle Änderungen eines Laufs sind **ein Rückgängig-Schritt**: ++"Strg"+z++ nimmt den ganzen Lauf zurück.
- **Dry run** führt das Skript aus, aber Methoden, die etwas ändern, werden nur aufgezeichnet, nicht aufgerufen. Der Tab **Calls** zeigt, was das Skript tun würde. So probieren Sie ein Skript gefahrlos aus.
- **Debug** hält vor der ersten Zeile an. **Step** führt eine Zeile aus, **Next call** läuft bis zum nächsten Methodenaufruf, **Continue** bis zum nächsten Haltepunkt, **Stop** beendet den Lauf.
- Schlägt ein Befehl fehl, hält das Skript an, und **Output** nennt den Grund.

### Was ein Skript kann

Jeder Befehl der App ist eine Methode mit der Befehls-ID als Namen, zum Beispiel `query.parts()` oder `sim.input()`. Die Methoden gehören zu vier Gruppen: **read** (liest nur), **edit** (ändert das Projekt), **sim** (die Simulation) und **files** (Speichern und Exportieren); siehe [Skript-API](../reference/script-api.md#methodengruppen). Der Tab **API** listet alle mit ihren Argumenten. Ein Skript im Panel **Skripte** kann keine Tests ausführen, keine Dialoge öffnen und nicht die Hilfe öffnen.

Welche Methoden Skripte verwenden dürfen, legen Sie im Tab **Methods** unter **Extras › Einstellungen**, Seite **Allgemein › Skripte** fest. Der Tab listet die Methoden nach Gruppen, jede mit einem eigenen Schalter. Diese Seite ist auch in der deutschen Oberfläche englisch beschriftet.

## Ein Skript auf der Kommandozeile ausführen

`CircuitSimCli` führt ein Skript aus, ohne das Fenster zu öffnen, zum Beispiel in einer Stapelverarbeitung:

```text
CircuitSimCli --project latch.csim --script list-devices.js
```

- Das Skript arbeitet an einer privaten Kopie des Projekts. Die Datei auf der Festplatte bleibt unverändert.
- Die Konsole zeigt, was das Skript mit `log()` schreibt, danach `result pass` oder `result fail`.
- Befehle, die Dateien lesen oder schreiben, sind aus. Mit `--allow-files` erlauben Sie sie.
- Ein Skript wird nach 60 s angehalten. `--timeout <s>` setzt eine andere Grenze; `--timeout 0` heißt keine Grenze.

Alle Optionen finden Sie unter [Kommandozeile](../reference/command-line.md).

## Einen Befehl über seinen Namen ausführen: die Befehlspalette

Die **Befehlspalette** findet jeden Befehl über seinen Namen, ohne dass Sie die Schaltfläche suchen müssen.

1. Drücken Sie ++"Strg"+"Umschalt"+p++ oder klicken Sie im Tab **Start** in der Gruppe **Suchen** auf **Befehlspalette**.
2. Tippen Sie einen Teil des Namens, zum Beispiel `test`.
3. Wählen Sie den Befehl mit den Pfeiltasten und drücken Sie ++"Eingabe"++.

<figure markdown="span">
  ![Die Befehlspalette mit dem Text test: die Befehle Tests, Test ausführen, Alle Tests ausführen und weitere](../assets/media/light/command-palette.png){ width="800" }
</figure>

## Wenn etwas nicht klappt

| Meldung oder Anzeichen | Bedeutung | Was tun |
|---|---|---|
| **Check** meldet einen Fehler | Das Skript hat einen Tippfehler oder ruft eine Methode auf, die es nicht gibt. | Die genannte Zeile korrigieren. Die Methode unter **Methods a script can call:** oder im Tab **API** nachschlagen. |
| Das Skript hält mit der Meldung eines Befehls an | Ein Befehl hat seine Argumente abgelehnt, zum Beispiel ein BMK, das es nicht gibt. | Die Meldung in **Output** lesen und das Argument korrigieren. |
| Eine Methode fehlt in der Liste | Skripte dürfen sie nicht verwenden. | Den Tab **Methods** unter **Extras › Einstellungen**, Seite **Allgemein › Skripte** prüfen. |
| Auf der Kommandozeile: ein Dateibefehl wird abgelehnt | Dateizugriff ist standardmäßig aus. | `--allow-files` anfügen. |
| Auf der Kommandozeile: das Skript wird angehalten | Es lief länger als 60 s. | `--timeout <s>` mit einem größeren Wert anfügen. |

## Verwandte Seiten

- [Testskripte](test-scripts.md): Skripte, die eine Schaltung bedienen und ihr Verhalten prüfen.
- [Skript-API](../reference/script-api.md): alle Methoden und ihre Argumente.
- [Kommandozeile](../reference/command-line.md): alle Optionen von `CircuitSimCli`.
