---
title: "Datenerhebung – Übergabe v1 an die Umsetzung"
subtitle: "IPM WiSe 2026/27 · Gruppe 6 · Stand 26.11.2026 · Yu Zhaoze, Jonas Flütebonies"
---

## Was ist in diesem Ordner?

| Datei | Inhalt |
|---|---|
| `datenpaket_beispiel.json` | Ein komplettes Datenpaket mit **allen Blöcken**. Die **Struktur ist endgültig**, die Werte sind Testwerte (SYNTHETIC). |
| `datenpaket_v1.schema.json` | Die Datenvereinbarung: welche Blöcke und Felder es gibt, welche Pflicht sind, welche Werte erlaubt sind (JSON Schema). |
| `pruefe_json.py` | Unsere Konsistenzprüfung für den Button „Konsistenz prüfen“. |
| `datenpaket_fehlerbeispiel.json` | Absichtlich fehlerhafte Datei (3 Fehler) zum Testen des Buttons. |

## Wichtig: Das ist nicht die kleine JSON aus der Prototyp-Demo

Die kleine JSON aus der Demo war nur **ein Block** (`varianten`). Das Datenpaket enthält zusätzlich die ERP-Blöcke.

| Kernblöcke (immer gefüllt) | Optionale Blöcke (bei Bedarf nutzen) |
|---|---|
| `unternehmen`, `varianten`, `kunden`, `kosten` | `stueckliste`, `arbeitsplan`, `auftraege`, `kundenanforderungen`, `wettbewerb` |

Empfehlung: Startet mit den Kernblöcken. Sagt uns, welche optionalen Blöcke ihr braucht.
**Die Strategie ist nicht in den Daten.** Sie wird in der Oberfläche gewählt.

## Prüfung benutzen

Voraussetzung: Python 3.9+ und `pip install -U "jsonschema>=4"`. Schema-Datei im selben Ordner.

```
python pruefe_json.py datenpaket_beispiel.json      -> OK, Exit-Code 0
python pruefe_json.py datenpaket_fehlerbeispiel.json -> 3 Fehler, Exit-Code 1
```

Aus Python (z. B. im Backend):

```
from pruefe_json import pruefe
ergebnis = pruefe("datenpaket.json")   # oder pruefe(dict)
# {"ok": True/False, "fehler": [...], "hinweise": [...]}
```

**Fehler**: Schema verletzt, doppelte Kennung, Verweis auf eine Variante oder einen Kunden, den es nicht gibt.
**Hinweise**: fachlich auffällig, z. B. Umsatz passt nicht zu Absatz × Preis. Die Datei bleibt nutzbar.

Ohne Python-Backend kann das Frontend die Schema-Datei auch direkt mit einer JavaScript-Bibliothek (z. B. Ajv) prüfen. Dann fehlen nur die Zusatzregeln.

## Wie geht es weiter?

- **04.12.2026**: dieselbe Datei mit den echten Kartonagen-Daten (Rajapack-Varianten von Jonas).
- An der Struktur ändert sich nichts, außer ihr sagt uns, dass etwas fehlt oder überflüssig ist. Dann zählen wir die Version hoch (v1.1) und sagen Bescheid.
