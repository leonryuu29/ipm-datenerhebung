"""Erzeugt ein Datenpaket v1.0 aus Varianten – entweder aus den Testvarianten oder aus Jonas' Excel-Vorlage.

Alle Blöcke werden aus den Varianten abgeleitet, mit festem Seed. Nichts von Hand.
Kunden und Aufträge folgen den Angaben je Variante: Anzahl_Kunden, Hauptkunde_Anteil_Pct, Absatz_Stk
und – falls im Blatt „Annahmen“ vorhanden – Bestellungen_pro_Kunde. Die Summe der Auftragsmengen
ist je Variante genau Absatz_Stk.

Aufruf:
  python generator/datenpaket_erzeugen.py
      -> Beispielpaket aus den 14 Testvarianten:
         data/synthetic/datenpaket_v1.0/datenpaket_beispiel.json und uebergabe/Datenerhebung_Uebergabe_v1/
  python generator/datenpaket_erzeugen.py --excel <vorlage.xlsx> [--out <ordner>]
      -> Kartonagen-Paket aus der ausgefüllten Vorlage (Standard-Ordner: data/kartonagen/):
         datenpaket_kartonagen.json, QUELLEN_KARTONAGEN.md, pruefbericht_kartonagen.txt
"""
from __future__ import annotations

import argparse
import json
import random
import re
import shutil
import sys
from pathlib import Path

import felder as fd
import testdaten

WURZEL = Path(__file__).resolve().parent.parent
SEED = 20261126
ERZEUGT_AM = "2026-11-26"
STANDARD_BESTELLUNGEN = 4  # je Kunde und Jahr, wenn keine Annahme vorliegt

KUNDEN_SEGMENTE = ["E-Commerce", "Lebensmittel", "Industrie", "Pharma", "Möbel", "Elektronik"]
WELLE_GRAMM = {"E": 110, "B": 125, "C": 135, "EB": 230, "BC": 260}
ARBEITSPLAETZE = {"Wellpappe": "Wellpappenanlage", "Zuschnitt": "Inliner 1", "Druck": "Flexodruck 1",
                  "Stanzen": "Flachbettstanze", "Kleben": "Faltschachtelklebe", "Konfektionierung": "Packplatz"}


def _flaeche_m2(v: dict) -> float:
    l, b, h = v.get("Laenge_mm", 300), v.get("Breite_mm", 200), v.get("Hoehe_mm", 150)
    return round((2 * (l + b) + 40) * (b + h + 10) / 1_000_000, 3)


def _kunden(anzahl: int) -> list[dict]:
    kunden = []
    for i in range(1, anzahl + 1):
        seg = KUNDEN_SEGMENTE[(i - 1) % len(KUNDEN_SEGMENTE)]
        kunden.append({"Kunde_ID": f"KD-{i:03d}", "Segment": seg, "Schluesselkunde": False,
                       "Kernmarkt": seg in ("E-Commerce", "Lebensmittel")})
    return kunden


def _anteile(rnd: random.Random, n: int, haupt_pct: float) -> list[float]:
    """Mengenanteile je Kunde: der erste ist der Hauptkunde, die übrigen streuen leicht, keiner größer als er."""
    if n == 1:
        return [1.0]
    haupt = haupt_pct / 100
    gewichte = [rnd.uniform(0.8, 1.2) for _ in range(n - 1)]
    rest = [(1 - haupt) * g / sum(gewichte) for g in gewichte]
    return [haupt] + [min(r, haupt) for r in rest]


def _aufteilen(gesamt: int, anteile: list[float]) -> list[int]:
    """Ganzzahlige Aufteilung, Summe genau = gesamt."""
    summe = sum(anteile)
    roh = [gesamt * a / summe for a in anteile]
    teile = [int(x) for x in roh]
    for k in sorted(range(len(roh)), key=lambda k: roh[k] - teile[k], reverse=True)[:gesamt - sum(teile)]:
        teile[k] += 1
    return teile


def erzeuge(varianten: list[dict] | None = None, annahmen: dict | None = None, *,
            erzeugt_am: str = ERZEUGT_AM, beschreibung: str | None = None) -> dict:
    """varianten: Liste wie im Block varianten (Standard: die 14 Testvarianten).
    annahmen: {Variante: {"Bestellungen_pro_Kunde": int, ...}} aus dem Blatt „Annahmen“ (optional)."""
    rnd = random.Random(SEED)
    varianten = testdaten.varianten() if varianten is None else varianten
    annahmen = annahmen or {}

    groesster = max(int(v.get("Anzahl_Kunden") or 3) for v in varianten)
    kunden = _kunden(max(20, round(groesster * 1.25)))
    kunden_ids = [k["Kunde_ID"] for k in kunden]
    schluessel = set()

    stueckliste, arbeitsplan, kosten, auftraege = [], [], [], []
    schritte = fd.PROZESSSCHRITTE
    a_nr = 1
    for v in varianten:
        vid = v["Variante"]
        welle = v.get("Wellenart", "B")
        flaeche = _flaeche_m2(v)
        stueckliste.append(dict(Variante=vid, Position=10, Komponente_ID=f"WP-{welle}-{WELLE_GRAMM[welle]}",
                                Komponente=f"Wellpappe {welle}-Welle {WELLE_GRAMM[welle]} g", Menge=flaeche,
                                Einheit="m2", Gleichteil=welle in ("B", "BC"), Kosten_EUR_je_Einheit=round(0.35 + WELLE_GRAMM[welle] / 1000, 2)))
        stueckliste.append(dict(Variante=vid, Position=20, Komponente_ID="KL-STD", Komponente="Dispersionskleber",
                                Menge=0.004, Einheit="kg", Gleichteil=True, Kosten_EUR_je_Einheit=2.1))
        if v.get("Druck", "ohne") != "ohne":
            stueckliste.append(dict(Variante=vid, Position=30, Komponente_ID=f"FA-{v['Druck']}", Komponente=f"Druckfarbe {v['Druck']}",
                                    Menge=0.002, Einheit="kg", Gleichteil=False, Kosten_EUR_je_Einheit=9.5))

        bildung = v.get("Variantenbildung_Schritt", "Zuschnitt")
        weg = ["Wellpappe", "Zuschnitt"] + (["Druck"] if v.get("Druck", "ohne") != "ohne" else []) \
            + (["Stanzen"] if bildung == "Stanzen" else []) + ["Kleben"]
        if bildung not in weg:
            weg.append(bildung)
        for n, schritt in enumerate(sorted(weg, key=schritte.index), 1):
            arbeitsplan.append(dict(Variante=vid, Schritt_Nr=n * 10, Prozessschritt=schritt, Arbeitsplatz=ARBEITSPLAETZE[schritt],
                                    Ruestzeit_min=round(v["Ruestkosten_Index"] * rnd.uniform(4, 7), 0),
                                    Stueckzeit_s=round(rnd.uniform(0.3, 1.2), 2), Variantenbildend=schritt == bildung))

        preis = v.get("Preis_EUR", 0.5)
        stueckkosten = preis * (1 - v["Marge_Pct"] / 100)
        kosten.append(dict(Variante=vid, Materialkosten_EUR_je_Stk=round(stueckkosten * 0.65, 3),
                           Fertigungskosten_EUR_je_Stk=round(stueckkosten * 0.35, 3),
                           Ruestkosten_EUR_je_Auftrag=v["Ruestkosten_Index"] * 40,
                           Lagerkosten_EUR_je_Jahr=round(v["Absatz_Stk"] * preis * 0.01, 0),
                           Komplexitaetskosten_EUR_je_Jahr=1500 + v["Ruestkosten_Index"] * 300))

        # Aufträge: genau Anzahl_Kunden Kunden, Hauptkunde mit seinem Anteil, Summe = Absatz_Stk
        n_kunden = int(v.get("Anzahl_Kunden") or 3)
        haupt_pct = v.get("Hauptkunde_Anteil_Pct") or (100 if n_kunden == 1 else 100 / n_kunden)
        auswahl = rnd.sample(kunden_ids, n_kunden)
        if haupt_pct >= 25:
            schluessel.add(auswahl[0])
        mengen = _aufteilen(int(v["Absatz_Stk"]), _anteile(rnd, n_kunden, haupt_pct))
        bestellungen = int(annahmen.get(vid, {}).get("Bestellungen_pro_Kunde") or STANDARD_BESTELLUNGEN)
        for kunde, menge in zip(auswahl, mengen):
            b = max(1, min(bestellungen, menge))
            for nr, m in enumerate(_aufteilen(menge, [1.0] * b)):
                monat = 1 + nr * 12 // b
                auftraege.append(dict(Auftrag_ID=f"A-2026-{a_nr:05d}", Datum=f"2026-{monat:02d}-{rnd.randint(1, 28):02d}",
                                      Kunde_ID=kunde, Variante=vid, Menge_Stk=m, Preis_EUR_je_Stk=preis))
                a_nr += 1

    for k in kunden:
        k["Schluesselkunde"] = k["Kunde_ID"] in schluessel

    kundenanforderungen = [
        dict(Kunde_ID="KD-001", Merkmal="Format", Auspraegung="347x253x118", Prioritaet="Muss", Haeufigkeit_pro_Jahr=24),
        dict(Kunde_ID="KD-002", Merkmal="Wellenart", Auspraegung="B", Prioritaet="Soll", Haeufigkeit_pro_Jahr=12),
        dict(Kunde_ID="KD-003", Merkmal="Druck", Auspraegung="4-farbig", Prioritaet="Kann", Haeufigkeit_pro_Jahr=4),
        dict(Kunde_ID="KD-004", Merkmal="Material", Auspraegung="Graspapier", Prioritaet="Soll", Haeufigkeit_pro_Jahr=6),
        dict(Kunde_ID="KD-007", Merkmal="Wellenart", Auspraegung="EB", Prioritaet="Kann", Haeufigkeit_pro_Jahr=3),
    ]
    wettbewerb = [
        dict(Wettbewerber="Anbieter A (SYNTHETIC)", Produkt="Faltkarton 300x200x150", FEFCO_Typ="0201",
             Laenge_mm=300, Breite_mm=200, Hoehe_mm=150, Wellenart="B", Quelle_URL="https://example.org/katalog-a", Abrufdatum=ERZEUGT_AM),
        dict(Wettbewerber="Anbieter A (SYNTHETIC)", Produkt="Faltkarton 400x300x200", FEFCO_Typ="0201",
             Laenge_mm=400, Breite_mm=300, Hoehe_mm=200, Wellenart="BC", Quelle_URL="https://example.org/katalog-a", Abrufdatum=ERZEUGT_AM),
        dict(Wettbewerber="Anbieter B (SYNTHETIC)", Produkt="Versandschachtel 250x175x80", FEFCO_Typ="0427",
             Laenge_mm=250, Breite_mm=175, Hoehe_mm=80, Wellenart="E", Quelle_URL="https://example.org/katalog-b", Abrufdatum=ERZEUGT_AM),
    ]

    return {
        "meta": {"schema_version": fd.DATENPAKET_VERSION, "kennzeichnung": fd.KENNZEICHNUNG, "erzeugt_am": erzeugt_am, "seed": SEED,
                 "beschreibung": beschreibung or (
                     "Beispiel-Datenpaket mit Testwerten (14 technische Testvarianten). Struktur endgültig, Werte nicht. "
                     "Am 04.12. folgt dieselbe Struktur mit den Kartonagen-Daten.")},
        "unternehmen": {"Unternehmen_ID": "U01", "Name": "vArIanz Kartonagen GmbH (SYNTHETIC)", "Branche": "Wellpappe-Verpackungen",
                        "Umsatz_Mio_EUR": round(sum(v["Umsatz_TEUR"] for v in varianten) / 1000, 2), "Mitarbeitende": 120,
                        "Standorte": 1, "Kernmaerkte": "E-Commerce|Lebensmittel"},
        "varianten": varianten,
        "kunden": kunden,
        "kosten": kosten,
        "stueckliste": stueckliste,
        "arbeitsplan": arbeitsplan,
        "auftraege": auftraege,
        "kundenanforderungen": kundenanforderungen,
        "wettbewerb": wettbewerb,
    }


def fehlerbeispiel(paket: dict) -> dict:
    """Absichtlich fehlerhafte Kopie: zum Vorführen und zum Testen des Buttons."""
    import copy
    f = copy.deepcopy(paket)
    f["meta"]["beschreibung"] = "ABSICHTLICH FEHLERHAFT – zum Testen der Prüfung."
    f["varianten"][0]["Status"] = "Bestseller"          # nicht erlaubter Wert
    f["varianten"][1].pop("Marge_Pct")                  # Pflichtfeld fehlt
    f["kosten"][2]["Variante"] = "K99_GIBT_ES_NICHT"    # Verweis ins Leere
    return f


# ---------------------------------------------------------------- Excel-Vorlage (Jonas)

def lies_excel(pfad: Path) -> dict:
    """Liest Varianten, Annahmen und Quellen aus der ausgefüllten Vorlage.

    Rückgabe: {"varianten", "annahmen", "allgemein", "details", "quellen", "fehler", "hinweise"}.
    """
    from openpyxl import load_workbook
    import excel_zu_prototyp as ez
    import pruefen

    wb = load_workbook(pfad, data_only=True)
    erg = {"varianten": [], "annahmen": {}, "allgemein": [], "details": [], "quellen": {}, "fehler": [], "hinweise": []}
    try:
        varianten, fehler, hinweise = ez.lies_varianten(wb)
    except ez.Lesefehler as e:
        erg["fehler"].append(str(e))
        return erg
    erg["fehler"] += fehler
    erg["hinweise"] += hinweise
    if not fehler:
        f, h = pruefen.pruefe_varianten(varianten)
        erg["fehler"] += f
        erg["hinweise"] += h
    erg["varianten"] = varianten
    if "Annahmen" not in wb.sheetnames:
        erg["hinweise"].append("Blatt 'Annahmen' fehlt: Bestellungen je Kunde = Standardwert, keine Quellenliste.")
        return erg

    kuerzel = {}
    for v in varianten:
        m = re.match(r"^([A-Za-z]+\d+)_", v["Variante"])
        if m:
            kuerzel[m.group(1)] = v["Variante"]
    zeilen = [tuple(c for c in r) for r in wb["Annahmen"].iter_rows(values_only=True)]
    tabelle = False
    q_aktuell = None
    for r in zeilen:
        a = str(r[0]).strip() if r[0] is not None else ""
        if a == "Variante":
            tabelle = True
            continue
        if not tabelle:
            if a and a != "Parameter" and r[2] is not None:
                erg["allgemein"].append({"Parameter": a, "Definition": r[1], "Wert": r[2], "Hinweis": r[3]})
            elif a and r[1] is None and len(a) > 20 and not a.startswith("Annahmen und Quellen"):
                erg["allgemein"].append({"Parameter": None, "Definition": a, "Wert": None, "Hinweis": None})
            continue
        if a in kuerzel and r[1]:
            vid = kuerzel[a]
            erg["details"].append({"Variante": vid, "Feld": str(r[1]), "Wert": r[2], "Einheit": r[3],
                                   "Herkunft": r[4], "Begruendung": r[5], "Quelle": r[6]})
            if r[1] in ("Bestellungen_pro_Kunde", "Mittlere_Bestellmenge") and isinstance(r[2], (int, float)):
                erg["annahmen"].setdefault(vid, {})[str(r[1])] = r[2]
        elif re.match(r"^Q\d+$", a):
            q_aktuell = a
            erg["quellen"][a] = {"Text": r[1], "Katalog": None, "Technik": None}
        elif a in ("Katalog", "Technik") and q_aktuell:
            erg["quellen"][q_aktuell][a] = r[1]
        elif a and not r[1] and len(a) > 20:
            erg["allgemein"].append({"Parameter": None, "Definition": a, "Wert": None, "Hinweis": None})
    return erg


def _md(x) -> str:
    return "" if x is None else str(x).replace("|", "/").replace("\n", " ")


def _kennzeichnung(info: dict, werte: dict) -> str:
    """Welche Varianten echte RAJA-Maße haben und welche synthetische (Quelle mit „fiktiv“ oder „synthetisch“)."""
    q_je_v = {d["Variante"]: d["Quelle"] for d in info["details"] if d["Quelle"] and str(d["Quelle"]).startswith("Q")}
    def kurz(vid):
        return vid.split("_")[0]
    synth = [kurz(v) for v in werte if re.search(r"fiktiv|synthetisch", str(info["quellen"].get(q_je_v.get(v, ""), {}).get("Text", "")), re.I)]
    echt = [kurz(v) for v in werte if kurz(v) not in synth]
    def spanne(liste):
        return f"{liste[0]}–{liste[-1]}" if len(liste) > 2 else ", ".join(liste)
    t = "Kennzeichnung: "
    if echt:
        t += f"Maße und technische Eigenschaften (Wellenart, FEFCO-Typ) von {spanne(echt)} stammen aus öffentlichen RAJA-Quellen. "
    if synth:
        t += f"Bei {spanne(synth)} sind Maße und technische Eigenschaften synthetisch festgelegt; als Preisanker dient jeweils ein RAJA-Artikel. "
    t += ("Die Katalogpreise sind öffentliche RAJA-Preise. Absatz, Kunden, Marge, Rüstkosten, Status und der "
          "Herstellerpreis-Faktor sind **Modellannahmen** (SYNTHETIC).")
    return t


def quellen_md(excel_name: str, info: dict, paket: dict) -> str:
    """QUELLEN_KARTONAGEN.md – direkt aus dem Blatt „Annahmen“, damit Text und Daten übereinstimmen."""
    werte = {v["Variante"]: v for v in paket["varianten"]}
    z = [f"# Quellen und Annahmen – Kartonagen-Datenpaket", "",
         f"Automatisch erzeugt aus `{excel_name}` (Blatt „Annahmen“) am {paket['meta']['erzeugt_am']}. "
         "Nicht von Hand ändern – bei Änderungen die Excel-Datei anpassen und neu erzeugen.", "",
         _kennzeichnung(info, werte), "",
         "## 1. Allgemeine Annahmen", ""]
    for a in info["allgemein"]:
        if a["Parameter"]:
            z.append(f"- **{_md(a['Parameter'])}** = {_md(a['Wert'])} – {_md(a['Definition'])}. {_md(a['Hinweis'])}".rstrip())
        else:
            z.append(f"- {_md(a['Definition'])}")
    z += ["", "## 2. Varianten und Quellen", "",
          "| Variante | Artikel | Status | Preis (EUR/Stk) | Quelle | Katalog | Technik |", "| --- | --- | --- | --- | --- | --- | --- |"]
    q_je_v = {}
    for d in info["details"]:
        if d["Quelle"] and str(d["Quelle"]).startswith("Q"):
            q_je_v[d["Variante"]] = d["Quelle"]
    for vid, v in werte.items():
        q = q_je_v.get(vid, "")
        qi = info["quellen"].get(q, {})
        kat = f"[Katalog]({qi['Katalog']})" if str(qi.get("Katalog") or "").startswith("http") else _md(qi.get("Katalog"))
        tech = f"[Produktseite]({qi['Technik']})" if str(qi.get("Technik") or "").startswith("http") else _md(qi.get("Technik"))
        z.append(f"| {vid} | {_md(v.get('Referenz_Artikelnr'))} | {v.get('Status')} | {v.get('Preis_EUR')} | {q} | {kat} | {tech} |")
    z += ["", "Quellentexte:", ""]
    for q, qi in info["quellen"].items():
        z.append(f"- **{q}**: {_md(qi['Text'])}")
    z += ["", "## 3. Herleitung je Variante", ""]
    aktuell = None
    for d in info["details"]:
        if d["Variante"] != aktuell:
            aktuell = d["Variante"]
            z += ["", f"### {aktuell}", "", "| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |", "| --- | --- | --- | --- | --- | --- |"]
        wert = d["Wert"]
        if wert == "Berechnet" and d["Feld"] in werte[aktuell]:
            wert = f"{werte[aktuell][d['Feld']]} (berechnet)"
        z.append(f"| {_md(d['Feld'])} | {_md(wert)} | {_md(d['Einheit'])} | {_md(d['Herkunft'])} | {_md(d['Begruendung'])} | {_md(d['Quelle'])} |")
    return "\n".join(z) + "\n"


def erzeuge_aus_excel(excel: Path, ziel: Path, erzeugt_am: str) -> int:
    """Kartonagen-Paket erzeugen und prüfen. Rückgabe 0 = ok, 1 = Fehler (dann keine JSON-Datei)."""
    import pruefe_json
    info = lies_excel(excel)
    ziel.mkdir(parents=True, exist_ok=True)
    bericht = [f"Prüfbericht Kartonagen-Datenpaket aus {excel.name}", f"Datenpaket v{fd.DATENPAKET_VERSION}", ""]
    paket = None
    if not info["fehler"]:
        paket = erzeuge(info["varianten"], info["annahmen"], erzeugt_am=erzeugt_am, beschreibung=(
            f"Kartonagen-Datenpaket aus {excel.name}: {len(info['varianten'])} Varianten. "
            + _kennzeichnung(info, {v["Variante"]: v for v in info["varianten"]}).replace("Kennzeichnung: ", "").replace("**", "")
            + " Herleitung: QUELLEN_KARTONAGEN.md."))
        erg = pruefe_json.pruefe(paket)
        info["fehler"] += erg["fehler"]
        info["hinweise"] += erg["hinweise"]
    bericht.append(f"FEHLER ({len(info['fehler'])})")
    bericht += [f"  - {m}" for m in info["fehler"]] or ["  keine"]
    bericht += ["", f"HINWEISE ({len(info['hinweise'])})"]
    bericht += [f"  - {m}" for m in info["hinweise"]] or ["  keine"]
    if paket and not info["fehler"]:
        (ziel / "datenpaket_kartonagen.json").write_text(json.dumps(paket, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        (ziel / "QUELLEN_KARTONAGEN.md").write_text(quellen_md(excel.name, info, paket), encoding="utf-8", newline="\n")
        zeilen = {k: (len(v) if isinstance(v, list) else 1) for k, v in paket.items() if k != "meta"}
        bericht += ["", "Zeilen je Block: " + ", ".join(f"{k} {n}" for k, n in zeilen.items()), "", "ERGEBNIS: Dateien geschrieben."]
        code = 0
    else:
        bericht += ["", "ERGEBNIS: Keine Datei geschrieben, bitte Fehler beheben."]
        code = 1
    (ziel / "pruefbericht_kartonagen.txt").write_text("\n".join(bericht) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(bericht))
    return code


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Datenpaket v1.0 erzeugen.")
    ap.add_argument("--excel", type=Path, help="ausgefüllte Excel-Vorlage (sonst Beispielpaket aus Testvarianten)")
    ap.add_argument("--out", type=Path, default=WURZEL / "data" / "kartonagen", help="Zielordner für --excel")
    ap.add_argument("--datum", default=None, help="Erzeugungsdatum JJJJ-MM-TT (Standard: Änderungsdatum der Excel-Datei)")
    args = ap.parse_args(argv)
    if args.excel:
        if not args.excel.exists():
            print(f"Datei nicht gefunden: {args.excel}")
            return 1
        import datetime
        datum = args.datum or datetime.date.fromtimestamp(args.excel.stat().st_mtime).isoformat()
        return erzeuge_aus_excel(args.excel, args.out, datum)
    beispiel()
    return 0


def beispiel() -> None:
    paket = erzeuge()
    text = json.dumps(paket, ensure_ascii=False, indent=2) + "\n"
    ziel = WURZEL / "data" / "synthetic" / f"datenpaket_v{fd.DATENPAKET_VERSION}"
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel / "datenpaket_beispiel.json").write_text(text, encoding="utf-8", newline="\n")

    ueb = WURZEL / "uebergabe" / "Datenerhebung_Uebergabe_v1"
    ueb.mkdir(parents=True, exist_ok=True)
    (ueb / "datenpaket_beispiel.json").write_text(text, encoding="utf-8", newline="\n")
    (ueb / "datenpaket_fehlerbeispiel.json").write_text(
        json.dumps(fehlerbeispiel(paket), ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    schema = WURZEL / "schema" / f"datenpaket_v{fd.DATENPAKET_VERSION}.schema.json"
    shutil.copyfile(schema, ueb / "datenpaket_v1.schema.json")
    shutil.copyfile(WURZEL / "generator" / "pruefe_json.py", ueb / "pruefe_json.py")
    shutil.copyfile(WURZEL / "generator" / "pruefe_datenpaket.js", ueb / "pruefe_datenpaket.js")
    zeilen = {k: (len(v) if isinstance(v, list) else 1) for k, v in paket.items() if k != "meta"}
    print("geschrieben:", (ziel / "datenpaket_beispiel.json").relative_to(WURZEL))
    print("Übergabeordner:", ueb.relative_to(WURZEL))
    print("Zeilen je Block:", ", ".join(f"{k} {n}" for k, n in zeilen.items()))


if __name__ == "__main__":
    sys.exit(main())
