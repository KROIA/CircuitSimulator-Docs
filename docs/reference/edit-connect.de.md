---
title: "Anschlüsse verbinden (edit.connect)"
description: "Zwei Anschlüsse oder Netze mit einer automatisch verlegten Leitung verbinden – aus der Befehlspalette, einem Skript oder über den KI-Assistenten."
---

# Anschlüsse verbinden (edit.connect)

`edit.connect` verbindet zwei Anschlüsse oder Netze mit einer Leitung. Circuit Simulator verlegt die Leitung selbst.

Sie können den Befehl auf drei Wegen nutzen:

- In der Befehlspalette: Drücken Sie ++"Strg"+"Umschalt"+p++ und wählen Sie **Verbinden**.
- In einem Skript: `edit.connect({ ... })`.
- Über den KI-Assistenten, der ihn als `edit_connect` aufruft.

## Argumente

| Argument | Pflicht | Wert |
|---|---|---|
| `from` | ja | ein Anschluss, die ID einer Leitung oder eines Netznamens oder ein Netz (siehe unten) |
| `to` | ja | dieselben Arten wie bei `from` |
| `via` | nein | Wegpunkte, durch die die Leitung der Reihe nach läuft: `[[x, y], ...]` in Rasterpunkten |
| `sheet` | nein | Blatt-ID. Vorgabe: das Blatt des Anschlusses, der Leitung oder des Netznamens, sonst das aktuelle Blatt |

### So geben Sie ein Ende an

| Eingabe | Bedeutung |
|---|---|
| `K1.A1` oder `K1:A1` | Anschluss A1 des Bauteils mit dem BMK K1 |
| `_1.PE` | ein Anschluss eines Bauteils ohne BMK, so wie `query.netlist` ihn nennt |
| `port:start` | der Port `start` eines Blockblatts, so wie `query.netlist` ihn nennt |
| `@24V` | das Netz mit dem Netznamen 24V |
| `#12` oder `12` | die Leitung oder der Netzname mit der ID 12; sie steht für ihr Netz |

Groß- und Kleinschreibung spielt keine Rolle. Ein Anschlusstext aus [`query.netlist`](netlist-format.md) passt immer; Sie können ihn also von dort übernehmen. Passt ein Name auf mehrere Anschlüsse, lehnt der Befehl ihn ab.

## Was der Befehl tut

- Die Leitung verläuft rechtwinklig (nur waagerechte und senkrechte Stücke) und liegt auf dem Raster.
- Sie führt um Bauteilkörper herum und berührt keine Anschlüsse anderer Netze.
- Gibt es einen vertretbaren Umweg, weicht sie auch BMK und Parametertexten aus.
- Sie darf andere Leitungen kreuzen. Eine Kreuzung verbindet nichts.
- Mit `via` läuft die Leitung von `from` zum ersten Wegpunkt und vom letzten Wegpunkt zu `to`. Zwischen zwei Wegpunkten läuft sie gerade oder als L (zuerst waagerecht). Jeder Wegpunkt muss ein ganzer Rasterpunkt sein.
- Beide Enden müssen auf demselben Blatt liegen. Sonst schlägt der Befehl mit `edit.connectSheets` fehl. Verwenden Sie dann einen Netznamen oder einen Unterbrechungspunkt.
- Liegen beide Enden schon im selben Netz, ändert sich nichts. Das Ergebnis meldet dann `alreadyConnected: true`.
- Die ganze Verbindung ist ein einziger Rückgängig-Schritt.

## Ergebnis

| Feld | Wert |
|---|---|
| `wires` | die IDs der neuen Leitungen |
| `points` | die Eckpunkte des Wegs in Rasterpunkten |
| `sheet` | die Blatt-ID |
| `length`, `bends`, `crossings` | Länge des Wegs, Zahl der Knicke, Zahl der Kreuzungen mit anderen Leitungen |

## Beispiel (Skript)

```js
edit.connect({ from: "S2.2", to: "K1.A1" });
edit.connect({ from: "K1.14", to: "@L+" });
edit.connect({ from: "K1.13", to: "H1.X1", via: [[40, 12]] });
```

## Verwandte Befehle

- `edit.place` mit `near` und `side` setzt ein Bauteil auf den ersten freien Platz neben einem anderen Bauteil.
- `edit.placeCircuit` und `edit.placeLogic` platzieren und verbinden eine ganze Schaltung.
- [Netzlistenformat](netlist-format.md) zeigt die Anschlusstexte einer Schaltung.
- [Skript-API](script-api.md) erklärt, wie Skripte Befehle aufrufen.
