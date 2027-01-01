---
title: "Format der Netzliste"
description: "Die Netzliste eines Blocks als Text oder JSON – vom KI-Assistenten, aus einem Skript oder von der Kommandozeile."
---

# Format der Netzliste

Die Netzliste zeigt, woraus eine Schaltung besteht: Bauteile, Betriebsmittel und Netze. Wie die Blätter aussehen, steht nicht darin. Deshalb eignet sie sich gut, um zwei Schaltungen zu vergleichen oder zu prüfen, was wirklich verbunden ist.

Sie erhalten die Netzliste auf drei Wegen:

- Der KI-Assistent liest sie mit `query.netlist`, bevor er eine Schaltung ändert.
- Ein Skript ruft `query.netlist({ ... })` auf. In der Befehlspalette heißt der Befehl **Netzliste**.
- Die Kommandozeile schreibt die Netzliste der Hauptebene:

```
CircuitSimCli --project latch.csim --netlist [file]
```

Ohne Datei geht die Netzliste auf die Standardausgabe. Eine Datei mit der Endung `.json` erhält JSON, jede andere Datei Text. Siehe [Kommandozeile](command-line.md).

## Optionen von query.netlist

| Option | Wert |
|---|---|
| `block` | welcher Block: die ID einer Blockdefinition, ihr englischer Name oder das BMK einer Blockinstanz im aktuellen Block. Vorgabe: der aktuelle Block |
| `sheet` | eine Blatt-ID dieses Blocks. Vorgabe: alle Blätter |
| `format` | `text` (Vorgabe) oder `json` |
| `positions` | `true` ergänzt bei jedem Bauteil Position, Drehung und die Rasterpunkte der Anschlüsse. Vorgabe: `false` |

## Beispiel

Das ist die Netzliste des Beispiels *24 V DC self-holding circuit* (`latch.csim`). Namen von Blöcken und Bauteilen stehen in der Netzliste immer auf Englisch.

```
netlist 1 block="24 V DC self-holding circuit" root
sheet 1 "Main" format=A4-landscape
part H1 def="Lamp" sheet=1 pins=X1,X2
part K1 def="Contactor / relay coil" sheet=1 pins=A1,A2
part K1 def="Aux contact NO" sheet=1 pins=13,14
part K1 def="Aux contact NO" sheet=1 pins=23,24
part K1 def="Aux contact NO" sheet=1 pins=33,34
part M1 def="Motor DC" sheet=1 pins=A1,A2
part S1 def="Pushbutton NC" sheet=1 pins=1,2
part S2 def="Pushbutton NO" sheet=1 pins=1,2
part T1 def="Timer on-delay" sheet=1 pins=A1,A2
part T1 def="Aux contact NO" sheet=1 pins=17,18
part _1 def="Signal source" sheet=1 pins=1 params=potential=24V
part _2 def="Signal source" sheet=1 pins=1 params=potential=0V
device H1 parts=1
device K1 parts=4
device M1 parts=1
device S1 parts=1
device S2 parts=1
device T1 parts=2
net 1 "24V" _1.1 K1.23 K1.33 S1.1 T1.17
net 2 _2.1 H1.X2 K1.A2 M1.A2 T1.A2
net 3 H1.X1 T1.18
net 4 K1.13 S1.2 S2.1
net 5 K1.14 K1.A1 S2.2
net 6 K1.24 M1.A1
net 7 K1.34 T1.A1
```

So lesen Sie die Liste:

- K1 ist ein Betriebsmittel aus vier Bauteilen: der Spule und drei Hilfskontakten.
- Die beiden Versorgungssymbole haben kein BMK. Sie heißen deshalb `_1` und `_2`.
- Netz 5 ist die Selbsthaltung: S2.2, der Kontakt K1.14 und die Spule K1.A1 liegen in einem Netz.
- Netz 1 trägt den Netznamen 24V; der Name steht deshalb in Anführungszeichen.

## Zeilen

Die Textform hat eine Zeile je Eintrag, in dieser Reihenfolge.

| Zeile | Bedeutung |
|---|---|
| `netlist 1 block="<name>" [root]` | die Kopfzeile: Formatversion 1 und der Name des Blocks. `root` kennzeichnet die Hauptebene |
| `sheet <n> "<name>" format=<format>` | ein Blatt des Blocks, ab 1 nummeriert. Das Format ist das Blattformat, z. B. `A4-landscape`; `none` ist das endlose Raster |
| `part <ref> def="<name>" sheet=<n> ...` | ein platziertes Bauteil (Felder siehe unten). Ein Betriebsmittel aus mehreren Bauteilen hat eine Zeile je Bauteil |
| `block <ref> def="<name>" sheet=<n> ...` | eine Blockinstanz, mit denselben Feldern wie ein Bauteil |
| `port <ref> def="<name>" sheet=<n> ...` | ein Port eines Blockblatts; er hat kein Feld `pins=` |
| `device <tag> parts=<n>` | ein Betriebsmittel und die Zahl seiner Bauteile |
| `net <n> ["<namen>"] [bus="<bus>"] [type=<typ>] <anschluss> <anschluss> ...` | ein Netz mit allen Anschlüssen darauf |
| `open <anschluss>` | ein Anschluss, der in keinem Netz liegt |

### Felder einer Bauteil-, Block- oder Port-Zeile

| Feld | Bedeutung |
|---|---|
| `<ref>` | das BMK, z. B. `K1`. Ein Bauteil ohne BMK heißt `_1`, `_2` usw.; ein Port trägt seinen Portnamen |
| `def="<name>"` | der englische Name des Bibliotheksbauteils |
| `sheet=<n>` | die Blattnummer aus den `sheet`-Zeilen |
| `at=x,y rot=r [mirrored]` | nur mit `positions`: die Position in Rasterpunkten, die Drehung in Grad (im Uhrzeigersinn) und `mirrored`, wenn das Bauteil gespiegelt ist |
| `pins=a,b,...` | die Anschlüsse, mit Anschlussbezeichnung, sonst mit Anschlussnamen |
| `side=<seite>` | bei einem Teil eines Schnittstellenpaars: die Seite, die es zeigt, z. B. `electrical` oder `logic` |
| `contacts=no,nc,...` | die Kontaktarten eines Bauteils mit einem Kontaktsatz (`no` = Schliesser, `nc` = Öffner) |
| `inputs=<n>` | die Zahl der Eingänge eines Bauteils mit veränderlicher Eingangszahl |
| `sub=<platz>` | der Platz eines Betriebsmittels, den dieses Bauteil belegt |
| `params=k=v;k=v` | die Parameterwerte, z. B. `potential=24V`. Parameter, die zu den Einstellungen des Bauteils nicht passen, fehlen |
| `unbound` | ein Kontakt oder anderes Folgebauteil, das an kein Betriebsmittel gebunden ist |

In `params` sind `true` und `false` Schalter, Zahlen haben bis zu 12 Stellen, und leerer Text sowie Text mit Leerzeichen oder `;` stehen in Anführungszeichen. Eine Formel steht in geschweiften Klammern: `{...}`.

### Netze

- Netze werden über Blätter, Netznamen und Potenziale hinweg zusammengeführt. Ein Netz kann also mehrere Blätter umfassen.
- Ein Netz erscheint, wenn es mindestens zwei Anschlüsse hat, oder einen Anschluss und einen Namen.
- `"<namen>"` nennt die Netznamen auf dem Netz, durch Kommas getrennt.
- `bus="<bus>"` kennzeichnet ein Netz, das durch einen Bus läuft.
- `type=<typ>` nennt den Signaltyp eines Logiknetzes, z. B. `bit` oder `real`. Elektrische Netze haben keinen Typ.
- Die Netze sind in der Reihenfolge ihres ersten Anschlusses nummeriert.

### Anschlusstexte

Ein Anschluss steht als `<ref>.<anschluss>`, zum Beispiel `K1.A1` oder `_1.1`. Ein Port steht als `port:<name>`. Kommt derselbe Text mehrmals vor (etwa bei zwei Bauteilen eines Betriebsmittels mit derselben Anschlussnummer), erhält der zweite `~2`, der dritte `~3`, in der Reihenfolge der Bauteilzeilen.

[`edit.connect`](edit-connect.md) nimmt diese Texte ohne die Endung `~` an, solange der Text nur einen Anschluss bezeichnet.

## JSON-Form

Mit `format: "json"` (oder einer `.json`-Datei auf der Kommandozeile) kommt derselbe Inhalt als ein JSON-Objekt:

| Schlüssel | Inhalt |
|---|---|
| `format`, `version` | `"netlist"` und `1` |
| `block`, `root` | der Name des Blocks und `true` für die Hauptebene |
| `sheets` | eine Liste aus `{ number, name, format }` |
| `parts` | eine Liste aus `{ kind, ref, definition, name, sheet, pins }`, dazu `tag`, `port`, `side`, `variant`, `parameters` und `unbound`, wenn sie zutreffen. `kind` ist `part`, `block` oder `port`; `definition` ist die ID der Definition |
| `devices` | eine Liste aus `{ tag, parts }` |
| `nets` | eine Liste aus `{ number, names, pins }`, dazu `bus` und `type`, wenn sie zutreffen |
| `open` | die offenen Anschlüsse |

Mit `positions` hat jedes Bauteil zusätzlich `x`, `y`, `rotation`, `mirrored` und `pinPoints`. `pinPoints` enthält für jeden Anschluss den Rasterpunkt `[x, y]`, in der Reihenfolge von `pins`.
