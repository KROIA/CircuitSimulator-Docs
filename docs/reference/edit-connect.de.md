---
title: "edit.connect"
description: "Zwei Anschlüsse oder Netze mit einer automatisch verlegten Leitung verbinden – aus der Befehlspalette, einem Skript oder über den KI-Assistenten."
---

# edit.connect

`edit.connect` verbindet zwei Anschlüsse oder Netze mit einer Leitung, die Circuit Simulator selbst verlegt. Sie rufen den Befehl in der Befehlspalette auf (Strg+Umschalt+P, **Verbinden**) oder in einem Skript; der KI-Assistent nutzt ihn als `edit_connect`.

## Argumente

| Argument | Pflicht | Wert |
|---|---|---|
| `from` | ja | ein Anschluss (`K1.A1` oder `K1:A1`), die ID einer Leitung oder eines Netznamens oder ein Netz (`@L+`) |
| `to` | ja | dieselben Arten wie bei `from` |
| `sheet` | nein | Blatt-ID. Vorgabe: das Blatt des Anschlusses oder Elements, sonst das aktuelle Blatt |

## Was der Befehl tut

- Die Leitung verläuft rechtwinklig (nur waagerechte und senkrechte Stücke) und liegt auf dem Raster.
- Sie führt um Bauteilkörper herum und berührt keine Anschlüsse anderer Netze.
- Gibt es einen vertretbaren Umweg, weicht sie auch Kennzeichen und Parametertexten aus.
- Sie darf andere Leitungen kreuzen. Eine Kreuzung verbindet nichts.
- Beide Enden müssen auf demselben Blatt liegen. Sonst schlägt der Befehl mit `edit.connectSheets` fehl; verwenden Sie dann einen Netznamen oder einen Unterbrechungspunkt.
- Die ganze Verbindung ist ein einziger Rückgängig-Schritt.
- Das Ergebnis enthält die IDs der neuen Leitungen.

## Beispiel (Skript)

```js
edit.connect({ from: "S2.2", to: "K1.A1" });
edit.connect({ from: "K1.14", to: "@L+" });
```

## Verwandte Befehle

`edit.place` mit `near` und `side` setzt ein Bauteil auf den ersten freien Platz neben einem anderen Bauteil. `edit.placeCircuit` und `edit.placeLogic` platzieren und verbinden eine ganze Schaltung.
