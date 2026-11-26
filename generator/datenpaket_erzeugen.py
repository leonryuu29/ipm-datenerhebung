"""Erzeugt das Beispiel-Datenpaket v1.0 (SYNTHETIC) aus den 14 technischen Testvarianten.

Alle Blöcke werden aus testdaten.varianten() abgeleitet, mit festem Seed. Nichts von Hand.
Die Werte sind Testwerte; die Struktur ist die endgültige Struktur für die Umsetzung.

Aufruf:  python generator/datenpaket_erzeugen.py
Ergebnis: data/synthetic/datenpaket_v1.0/datenpaket_beispiel.json
          uebergabe/Datenerhebung_Uebergabe_v1/  (Datenpaket, Schema, Prüfprogramm)
"""
from __future__ import annotations

import json
import random
import shutil
import sys
from pathlib import Path

import felder as fd
import testdaten

WURZEL = Path(__file__).resolve().parent.parent
SEED = 20261126
ERZEUGT_AM = "2026-11-26"

KUNDEN_SEGMENTE = ["E-Commerce", "Lebensmittel", "Industrie", "Pharma", "Möbel", "Elektronik"]
WELLE_GRAMM = {"E": 110, "B": 125, "C": 135, "EB": 230, "BC": 260}
ARBEITSPLAETZE = {"Wellpappe": "Wellpappenanlage", "Zuschnitt": "Inliner 1", "Druck": "Flexodruck 1",
                  "Stanzen": "Flachbettstanze", "Kleben": "Faltschachtelklebe", "Konfektionierung": "Packplatz"}


def _flaeche_m2(v: dict) -> float:
    l, b, h = v.get("Laenge_mm", 300), v.get("Breite_mm", 200), v.get("Hoehe_mm", 150)
    return round((2 * (l + b) + 40) * (b + h + 10) / 1_000_000, 3)


def erzeuge() -> dict:
    rnd = random.Random(SEED)
    varianten = testdaten.varianten()

    kunden = []
    for i in range(1, 21):
        kunden.append({"Kunde_ID": f"KD-{i:03d}", "Segment": KUNDEN_SEGMENTE[(i - 1) % len(KUNDEN_SEGMENTE)],
                       "Schluesselkunde": i <= 4, "Kernmarkt": KUNDEN_SEGMENTE[(i - 1) % len(KUNDEN_SEGMENTE)]
                       in ("E-Commerce", "Lebensmittel")})
    gross_kunde = "KD-001"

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

        n_kunden = min(v.get("Anzahl_Kunden", 3), 4)
        if v.get("Anzahl_Kunden") == 1:
            auswahl = [gross_kunde]
        else:
            auswahl = rnd.sample([k["Kunde_ID"] for k in kunden], n_kunden)
        for k in auswahl:
            auftraege.append(dict(Auftrag_ID=f"A-2026-{a_nr:05d}", Datum=f"2026-{rnd.randint(1, 10):02d}-{rnd.randint(1, 28):02d}",
                                  Kunde_ID=k, Variante=vid, Menge_Stk=max(1, round(v["Absatz_Stk"] / max(n_kunden, 1) / 4)),
                                  Preis_EUR_je_Stk=preis))
            a_nr += 1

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
        "meta": {"schema_version": fd.DATENPAKET_VERSION, "kennzeichnung": fd.KENNZEICHNUNG, "erzeugt_am": ERZEUGT_AM, "seed": SEED,
                 "beschreibung": "Beispiel-Datenpaket mit Testwerten (14 technische Testvarianten). Struktur endgültig, Werte nicht. "
                                 "Am 04.12. folgt dieselbe Struktur mit den Kartonagen-Daten."},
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


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    paket = erzeuge()
    text = json.dumps(paket, ensure_ascii=False, indent=2) + "\n"
    ziel = WURZEL / "data" / "synthetic" / f"datenpaket_v{fd.DATENPAKET_VERSION}"
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel / "datenpaket_beispiel.json").write_text(text, encoding="utf-8")

    ueb = WURZEL / "uebergabe" / "Datenerhebung_Uebergabe_v1"
    ueb.mkdir(parents=True, exist_ok=True)
    (ueb / "datenpaket_beispiel.json").write_text(text, encoding="utf-8")
    (ueb / "datenpaket_fehlerbeispiel.json").write_text(
        json.dumps(fehlerbeispiel(paket), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    schema = WURZEL / "schema" / f"datenpaket_v{fd.DATENPAKET_VERSION}.schema.json"
    shutil.copyfile(schema, ueb / "datenpaket_v1.schema.json")
    shutil.copyfile(WURZEL / "generator" / "pruefe_json.py", ueb / "pruefe_json.py")
    zeilen = {k: (len(v) if isinstance(v, list) else 1) for k, v in paket.items() if k != "meta"}
    print("geschrieben:", (ziel / "datenpaket_beispiel.json").relative_to(WURZEL))
    print("Übergabeordner:", ueb.relative_to(WURZEL))
    print("Zeilen je Block:", ", ".join(f"{k} {n}" for k, n in zeilen.items()))


if __name__ == "__main__":
    main()
