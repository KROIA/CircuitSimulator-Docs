---
title: "Format der Netzliste"
description: "Die Netzliste eines Blocks als Text oder JSON, vom KI-Assistenten oder von der Kommandozeile."
---

# Format der Netzliste

Die Netzliste führt die Bauteile, Betriebsmittel und Netze eines Blocks auf. Der KI-Assistent liest sie mit `query.netlist`. Denselben Text erhalten Sie auf der Kommandozeile:

```
CircuitSimCli --project latch.csim --netlist [file]
```

Ohne Datei geht die Ausgabe auf die Standardausgabe. Eine Datei mit der Endung `.json` erhält JSON, jede andere Datei Text.

`query.netlist` kennt die Optionen `block`, `sheet`, `format` (`text` oder `json`) und `positions`.

## Beispiel (Text)

```
netlist 1 block="24 V DC self-holding circuit" root
sheet 1 "Main" format=none
part G1 def="DC supply" sheet=1 pins=L+,M
part K1 def="Contactor / relay coil" sheet=1 pins=A1,A2
part K1 def="Aux contact NO" sheet=1 pins=13,14
part S1 def="Pushbutton NC" sheet=1 pins=1,2
part S2 def="Pushbutton NO" sheet=1 pins=1,2
device G1 parts=1
device K1 parts=4
net 1 G1.L+ K1.23 K1.33 S1.1 T1.17
net 4 K1.13 S1.2 S2.1
net 5 K1.14 K1.A1 S2.2
```

(gekürzt)

## Zeilen

| Zeile | Bedeutung |
|---|---|
| `netlist <version> block="<name>" [root]` | Kopfzeile: Formatversion und Block; `root` steht für die Hauptebene |
| `sheet <n> "<name>" format=<format>` | ein Blatt des Blocks; `format=none` ist das endlose Raster |
| `part <tag> def="<part>" sheet=<n> pins=<pin>,…` | ein platziertes Bauteil: Betriebsmittelkennzeichen, Bibliotheksbauteil, Blatt und Anschlüsse. Ein Betriebsmittel aus mehreren Bauteilen (Spule und Kontakte) hat eine Zeile je Bauteil |
| `device <tag> parts=<n>` | ein Betriebsmittel und die Zahl seiner Bauteile |
| `net <n> <tag.pin> …` | ein Netz mit allen Anschlüssen darauf. Netze werden über Blätter, Netznamen und Potenziale hinweg zusammengeführt |

Enthält der Block weitere Elemente, kommen entsprechende Zeilen hinzu: Busse, offene Anschlüsse (Anschlüsse ohne Netz) und Blockinstanzen. Mit `positions` tragen die Bauteile ihre Position auf dem Blatt.

Anschlüsse stehen als `tag.pin` in der Liste – in derselben Schreibweise, die der Assistent in seinen Werkzeugen verwendet.
