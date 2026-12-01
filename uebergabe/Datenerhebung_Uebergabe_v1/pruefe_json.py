"""Konsistenzprüfung für ein Datenpaket (JSON) – Teilprojekt Datenerhebung, IPM Gruppe 6.

Eigenständig: braucht nur Python 3.9+ und jsonschema ab Version 4 (pip install -U "jsonschema>=4")
und die Schema-Datei im selben Ordner.

Aufruf im Terminal:
    python pruefe_json.py datenpaket.json
    -> gibt "OK" oder eine Fehlerliste aus; Exit-Code 0 = bestanden, 1 = Fehler.

Aufruf aus Python (z. B. im Backend für den Button „Konsistenz prüfen“):
    from pruefe_json import pruefe
    ergebnis = pruefe("datenpaket.json")      # oder pruefe(bereits_geladenes_dict)
    # {"ok": True/False, "fehler": [...], "hinweise": [...]}

Fehler   = Datei so nicht verwenden (Schema verletzt, doppelte Kennung, Verweis ins Leere).
Hinweise = fachlich auffällig, Datei bleibt nutzbar.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:  # jsonschema fehlt oder ist älter als 4.0
    sys.exit("Bitte zuerst installieren: pip install -U \"jsonschema>=4\"  (Version 4 oder neuer nötig)")

SCHEMA_DATEIEN = ["datenpaket_v1.schema.json", "datenpaket_v1.0.schema.json"]
UMSATZ_TOLERANZ_REL = 0.02
UMSATZ_TOLERANZ_ABS = 0.1  # Tsd. EUR
AUFTRAG_TOLERANZ_REL = 0.02  # Summe Aufträge vs. Absatz_Stk
ANTEIL_TOLERANZ_PP = 2.0     # Prozentpunkte beim Hauptkunden-Anteil


def _lade_schema() -> dict:
    hier = Path(__file__).resolve().parent
    for ort in (hier, hier.parent / "schema"):
        for name in SCHEMA_DATEIEN:
            if (ort / name).exists():
                return json.loads((ort / name).read_text(encoding="utf-8"))
    raise FileNotFoundError("Schema-Datei datenpaket_v1.schema.json nicht gefunden (gehört in denselben Ordner).")


def _ort(pfad: list, daten: dict) -> str:
    if not pfad:
        return "Datei"
    block = pfad[0]
    if len(pfad) > 1 and isinstance(pfad[1], int):
        ort = f"{block}, Zeile {pfad[1] + 1}"
        zeile = daten.get(block, [])[pfad[1]] if isinstance(daten.get(block), list) else None
        if isinstance(zeile, dict) and isinstance(zeile.get("Variante"), str):
            ort += f" ({zeile['Variante']})"
        if len(pfad) > 2:
            ort += f", Feld {pfad[2]}"
        return ort
    return f"{block}" + (f", Feld {pfad[1]}" if len(pfad) > 1 else "")


def _ids(zeilen, feld: str) -> list:
    return [z.get(feld) for z in zeilen if isinstance(z, dict)] if isinstance(zeilen, list) else []


def pruefe(quelle) -> dict:
    """Prüft ein Datenpaket. quelle = Dateipfad oder bereits geladenes dict."""
    fehler: list[str] = []
    hinweise: list[str] = []

    if isinstance(quelle, (str, Path)):
        try:
            daten = json.loads(Path(quelle).read_text(encoding="utf-8"))
        except FileNotFoundError:
            return {"ok": False, "fehler": [f"Datei nicht gefunden: {quelle}"], "hinweise": []}
        except json.JSONDecodeError as e:
            return {"ok": False, "fehler": [f"Keine gültige JSON-Datei (Zeile {e.lineno}, Spalte {e.colno}): {e.msg}"], "hinweise": []}
    else:
        daten = quelle

    # 1. Schema: Blöcke, Pflichtfelder, Typen, erlaubte Werte
    validator = Draft202012Validator(_lade_schema(), format_checker=FormatChecker())
    for e in sorted(validator.iter_errors(daten), key=lambda e: [str(x) for x in e.absolute_path]):
        fehler.append(f"{_ort(list(e.absolute_path), daten if isinstance(daten, dict) else {})}: {e.message}")
    if not isinstance(daten, dict):
        return {"ok": False, "fehler": fehler, "hinweise": hinweise}

    # 2. Eindeutige Kennungen
    for block, feld in (("varianten", "Variante"), ("kunden", "Kunde_ID"), ("kosten", "Variante"), ("auftraege", "Auftrag_ID")):
        werte = _ids(daten.get(block), feld)
        for w in sorted({w for w in werte if w is not None and werte.count(w) > 1}, key=str):
            fehler.append(f"{block}: {feld} {w} kommt {werte.count(w)}-mal vor, muss eindeutig sein.")

    # 3. Verweise zwischen den Blöcken
    varianten = set(_ids(daten.get("varianten"), "Variante"))
    kunden = set(_ids(daten.get("kunden"), "Kunde_ID"))
    for block in ("kosten", "stueckliste", "arbeitsplan", "auftraege"):
        for i, z in enumerate(daten.get(block) or [], 1):
            if isinstance(z, dict) and z.get("Variante") is not None and z.get("Variante") not in varianten:
                fehler.append(f"{block}, Zeile {i}: Variante {z.get('Variante')} gibt es im Block varianten nicht.")
    for block in ("auftraege", "kundenanforderungen"):
        for i, z in enumerate(daten.get(block) or [], 1):
            if isinstance(z, dict) and z.get("Kunde_ID") is not None and z.get("Kunde_ID") not in kunden:
                fehler.append(f"{block}, Zeile {i}: Kunde {z.get('Kunde_ID')} gibt es im Block kunden nicht.")

    # 4. Fachliche Hinweise
    ohne_kosten = sorted(varianten - set(_ids(daten.get("kosten"), "Variante")), key=str)
    if ohne_kosten:
        hinweise.append("Varianten ohne Zeile im Block kosten: " + ", ".join(map(str, ohne_kosten)) + ".")
    for i, v in enumerate(daten.get("varianten") or [], 1):
        if not isinstance(v, dict):
            continue
        vid = v.get("Variante")
        umsatz, absatz, preis = v.get("Umsatz_TEUR"), v.get("Absatz_Stk"), v.get("Preis_EUR")
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in (umsatz, absatz, preis)):
            erwartet = absatz * preis / 1000
            if abs(erwartet - umsatz) > max(UMSATZ_TOLERANZ_ABS, UMSATZ_TOLERANZ_REL * umsatz):
                hinweise.append(f"varianten, Zeile {i} ({vid}): Umsatz_TEUR = {umsatz}, aber Absatz × Preis / 1000 = {erwartet:.1f}.")
        if v.get("Anzahl_Kunden") == 1 and v.get("Hauptkunde_Anteil_Pct") not in (None, 100):
            hinweise.append(f"varianten, Zeile {i} ({vid}): nur ein Kunde, aber Hauptkunde_Anteil_Pct = {v.get('Hauptkunde_Anteil_Pct')}.")
    bildend: dict = {}
    for z in daten.get("arbeitsplan") or []:
        if isinstance(z, dict) and z.get("Variantenbildend") is True:
            bildend[z.get("Variante")] = bildend.get(z.get("Variante"), 0) + 1
    for vid, n in sorted(bildend.items(), key=lambda x: str(x[0])):
        if n > 1:
            hinweise.append(f"arbeitsplan: Variante {vid} hat {n} variantenbildende Schritte, erwartet ist einer.")
    # Aufträge gegen Variantenangaben (nur wenn der Block Aufträge gefüllt ist)
    menge: dict = {}
    je_kunde: dict = {}
    for z in daten.get("auftraege") or []:
        if isinstance(z, dict) and isinstance(z.get("Menge_Stk"), (int, float)) and not isinstance(z.get("Menge_Stk"), bool):
            vid = z.get("Variante")
            menge[vid] = menge.get(vid, 0) + z["Menge_Stk"]
            je_kunde.setdefault(vid, {})
            je_kunde[vid][z.get("Kunde_ID")] = je_kunde[vid].get(z.get("Kunde_ID"), 0) + z["Menge_Stk"]
    if menge:
        for i, v in enumerate(daten.get("varianten") or [], 1):
            if not isinstance(v, dict) or v.get("Variante") not in menge:
                continue
            vid, summe = v.get("Variante"), menge[v.get("Variante")]
            absatz = v.get("Absatz_Stk")
            if isinstance(absatz, (int, float)) and absatz > 0 and abs(summe - absatz) > AUFTRAG_TOLERANZ_REL * absatz:
                hinweise.append(f"auftraege: Summe Menge_Stk für {vid} = {summe}, aber Absatz_Stk = {absatz}.")
            kunden_n = len(je_kunde[vid])
            if isinstance(v.get("Anzahl_Kunden"), int) and kunden_n != v["Anzahl_Kunden"]:
                hinweise.append(f"auftraege: {vid} hat Aufträge von {kunden_n} Kunden, aber Anzahl_Kunden = {v['Anzahl_Kunden']}.")
            anteil = v.get("Hauptkunde_Anteil_Pct")
            if isinstance(anteil, (int, float)) and summe > 0:
                groesster = max(je_kunde[vid].values()) / summe * 100
                if abs(groesster - anteil) > ANTEIL_TOLERANZ_PP:
                    hinweise.append(f"auftraege: größter Kunde von {vid} hat {groesster:.1f} %, aber Hauptkunde_Anteil_Pct = {anteil}.")

    meta = daten.get("meta") if isinstance(daten.get("meta"), dict) else {}
    if meta.get("kennzeichnung") == "SYNTHETIC":
        hinweise.append("meta: Daten sind als SYNTHETIC (erfunden) gekennzeichnet.")

    return {"ok": not fehler, "fehler": fehler, "hinweise": hinweise}


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(argv) != 2:
        print("Aufruf: python pruefe_json.py <datenpaket.json>")
        return 2
    erg = pruefe(argv[1])
    if erg["ok"]:
        print(f"OK – {argv[1]} besteht die Prüfung.")
    else:
        print(f"NICHT BESTANDEN – {len(erg['fehler'])} Fehler in {argv[1]}:")
        for f in erg["fehler"]:
            print("  FEHLER  ", f)
    for h in erg["hinweise"]:
        print("  Hinweis ", h)
    return 0 if erg["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
