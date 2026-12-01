"""Tests für das Datenpaket v1.0 und die Konsistenzprüfung pruefe_json.py."""
import copy
import json
import subprocess
import sys

import pytest

import datenpaket_erzeugen
import pruefe_json
from conftest import WURZEL

UEBERGABE = WURZEL / "uebergabe" / "Datenerhebung_Uebergabe_v1"


@pytest.fixture
def paket():
    return datenpaket_erzeugen.erzeuge()


def test_beispiel_besteht_pruefung(paket):
    erg = pruefe_json.pruefe(paket)
    assert erg["ok"], erg["fehler"]
    assert erg["hinweise"] == ["meta: Daten sind als SYNTHETIC (erfunden) gekennzeichnet."]


def test_alle_bloecke_vorhanden_und_ohne_strategie(paket):
    assert set(paket) == {"meta", "unternehmen", "varianten", "kunden", "kosten", "stueckliste",
                          "arbeitsplan", "auftraege", "kundenanforderungen", "wettbewerb"}
    assert len(paket["varianten"]) == 14


def test_erzeugung_ist_reproduzierbar():
    assert datenpaket_erzeugen.erzeuge() == datenpaket_erzeugen.erzeuge()


def test_uebergabedatei_ist_aktuell(paket):
    datei = json.loads((UEBERGABE / "datenpaket_beispiel.json").read_text(encoding="utf-8"))
    assert datei == paket, "Übergabe veraltet: generator/datenpaket_erzeugen.py ausführen"


def test_fehlerbeispiel_wird_abgelehnt():
    erg = pruefe_json.pruefe(UEBERGABE / "datenpaket_fehlerbeispiel.json")
    assert not erg["ok"] and len(erg["fehler"]) == 3


FEHLER = {
    "Kernblock fehlt": lambda p: p.pop("kosten"),
    "Strategie wieder drin": lambda p: p.update(strategieprofil={"Strategie": "Kostenführer"}),
    "Variante doppelt": lambda p: p["varianten"].append(copy.deepcopy(p["varianten"][0])),
    "Kunde unbekannt im Auftrag": lambda p: p["auftraege"][0].update(Kunde_ID="KD-999"),
    "Variante unbekannt in Stückliste": lambda p: p["stueckliste"][0].update(Variante="X1"),
    "falsche Version": lambda p: p["meta"].update(schema_version="0.2"),
}


@pytest.mark.parametrize("fall", FEHLER)
def test_fehlerfaelle(paket, fall):
    FEHLER[fall](paket)
    assert not pruefe_json.pruefe(paket)["ok"]


def test_umsatz_passt_nicht_ist_nur_hinweis(paket):
    paket["varianten"][0]["Umsatz_TEUR"] *= 2
    erg = pruefe_json.pruefe(paket)
    assert erg["ok"] and any("Umsatz_TEUR" in h for h in erg["hinweise"])


def test_kaputte_datei(tmp_path):
    d = tmp_path / "x.json"
    d.write_text("{ kaputt", encoding="utf-8")
    erg = pruefe_json.pruefe(d)
    assert not erg["ok"] and "Keine gültige JSON-Datei" in erg["fehler"][0]


def test_kommandozeile_im_uebergabeordner():
    ok = subprocess.run([sys.executable, "-I", "pruefe_json.py", "datenpaket_beispiel.json"], cwd=UEBERGABE,
                        capture_output=True, text=True, encoding="utf-8")
    assert ok.returncode == 0 and ok.stdout.startswith("OK")
    nein = subprocess.run([sys.executable, "-I", "pruefe_json.py", "datenpaket_fehlerbeispiel.json"], cwd=UEBERGABE,
                          capture_output=True, text=True, encoding="utf-8")
    assert nein.returncode == 1 and "NICHT BESTANDEN" in nein.stdout


# ------------------------------------------------------------ Aufträge folgen den Variantenangaben

def test_auftraege_summieren_auf_absatz(paket):
    for v in paket["varianten"]:
        menge = [a["Menge_Stk"] for a in paket["auftraege"] if a["Variante"] == v["Variante"]]
        kunden = {a["Kunde_ID"] for a in paket["auftraege"] if a["Variante"] == v["Variante"]}
        assert sum(menge) == v["Absatz_Stk"]
        assert len(kunden) == v["Anzahl_Kunden"]


@pytest.mark.parametrize("fall", ["Menge", "Kunde", "Anteil"])
def test_auftrags_hinweise(paket, fall):
    v0 = paket["varianten"][0]["Variante"]
    if fall == "Menge":
        next(a for a in paket["auftraege"] if a["Variante"] == v0)["Menge_Stk"] *= 100
    elif fall == "Kunde":
        paket["varianten"][0]["Anzahl_Kunden"] += 5
    else:
        paket["varianten"][0]["Hauptkunde_Anteil_Pct"] = 50
    erg = pruefe_json.pruefe(paket)
    assert erg["ok"] and any(h.startswith("auftraege:") for h in erg["hinweise"])


# ------------------------------------------------------------ Kartonagen-Paket aus Jonas' Excel

EINGANG = WURZEL / "data" / "eingang" / "VARIANTEN_VORLAGE_v0.3.xlsx"
KARTONAGEN = WURZEL / "data" / "kartonagen"


@pytest.fixture(scope="module")
def excel_info():
    return datenpaket_erzeugen.lies_excel(EINGANG)


def test_excel_wird_fehlerfrei_gelesen(excel_info):
    assert excel_info["fehler"] == []
    assert len(excel_info["varianten"]) == 18
    assert len(excel_info["annahmen"]) == 18
    assert len(excel_info["quellen"]) == 18


def test_kartonagen_paket_besteht_pruefung_und_folgt_annahmen(excel_info):
    paket = datenpaket_erzeugen.erzeuge(excel_info["varianten"], excel_info["annahmen"], erzeugt_am="2026-11-30")
    erg = pruefe_json.pruefe(paket)
    assert erg["ok"], erg["fehler"]
    assert erg["hinweise"] == ["meta: Daten sind als SYNTHETIC (erfunden) gekennzeichnet."]
    for v in paket["varianten"]:
        n = sum(1 for a in paket["auftraege"] if a["Variante"] == v["Variante"])
        b = excel_info["annahmen"][v["Variante"]]["Bestellungen_pro_Kunde"]
        assert n == v["Anzahl_Kunden"] * b


def test_kartonagen_dateien_sind_aktuell(tmp_path):
    code = datenpaket_erzeugen.main(["--excel", str(EINGANG), "--out", str(tmp_path), "--datum", "2026-11-30"])
    assert code == 0
    for name in ("datenpaket_kartonagen.json", "QUELLEN_KARTONAGEN.md"):
        assert (tmp_path / name).read_text(encoding="utf-8") == (KARTONAGEN / name).read_text(encoding="utf-8"), \
            f"{name} veraltet: python generator/datenpaket_erzeugen.py --excel {EINGANG.name} --datum 2026-11-30"


def test_quellen_stimmen_mit_excel_ueberein(excel_info):
    md = (KARTONAGEN / "QUELLEN_KARTONAGEN.md").read_text(encoding="utf-8")
    for v in excel_info["varianten"]:
        assert v["Variante"] in md and str(v["Referenz_Artikelnr"]) in md
    for q, info in excel_info["quellen"].items():
        assert f"**{q}**" in md
        if str(info["Katalog"]).startswith("http"):
            assert info["Katalog"] in md


def test_fehler_in_excel_ergibt_keine_datei(tmp_path):
    import openpyxl
    wb = openpyxl.load_workbook(EINGANG)
    wb["Varianten"]["F3"] = "Bestseller"
    kaputt = tmp_path / "kaputt.xlsx"
    wb.save(kaputt)
    code = datenpaket_erzeugen.main(["--excel", str(kaputt), "--out", str(tmp_path / "aus"), "--datum", "2026-11-30"])
    assert code == 1
    assert not (tmp_path / "aus" / "datenpaket_kartonagen.json").exists()


# ------------------------------------------------------------ JavaScript-Fassung = Python-Fassung

import shutil as _shutil

NODE = _shutil.which("node")
JS = WURZEL / "generator" / "pruefe_datenpaket.js"


def _js(daten) -> dict:
    skript = ("const p=require(process.argv[1]);const fs=require('fs');"
              "const s=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));"
              "const d=fs.readFileSync(0,'utf8');process.stdout.write(JSON.stringify(p.pruefe(d,s)));")
    schema = WURZEL / "schema" / "datenpaket_v1.0.schema.json"
    r = subprocess.run([NODE, "-e", skript, str(JS), str(schema)], input=json.dumps(daten, ensure_ascii=False),
                       capture_output=True, text=True, encoding="utf-8", check=True)
    return json.loads(r.stdout)


def _ort(meldung: str) -> str:
    return meldung.split(": ")[0]


PARITAET = dict(FEHLER)
PARITAET.update({
    "Status falsch": lambda p: p["varianten"][0].update(Status="Bestseller"),
    "Pflichtfeld fehlt": lambda p: p["varianten"][1].pop("Marge_Pct"),
    "Text statt Zahl": lambda p: p["varianten"][2].update(Absatz_Stk="viel"),
    "negativ": lambda p: p["kosten"][0].update(Materialkosten_EUR_je_Stk=-1),
    "Leerzeichen in Kennung": lambda p: p["varianten"][3].update(Variante="K 04"),
    "Datum falsch": lambda p: p["auftraege"][0].update(Datum="2026-13-40"),
    "fremdes Feld": lambda p: p["varianten"][0].update(Farbe="rot"),
    "Umsatz Hinweis": lambda p: p["varianten"][0].update(Umsatz_TEUR=p["varianten"][0]["Umsatz_TEUR"] * 2),
    "Kunde fehlt im Kundenblock": lambda p: p["kundenanforderungen"][0].update(Kunde_ID="KD-999"),
    "Variante ohne Kosten": lambda p: p["kosten"].pop(),
    "keine Änderung": lambda p: None,
})


@pytest.mark.skipif(NODE is None, reason="Node.js nicht installiert")
@pytest.mark.parametrize("fall", PARITAET)
def test_js_und_python_gleich(paket, fall):
    PARITAET[fall](paket)
    py, js = pruefe_json.pruefe(copy.deepcopy(paket)), _js(paket)
    assert py["ok"] == js["ok"]
    assert [_ort(f) for f in py["fehler"]] == [_ort(f) for f in js["fehler"]]
    assert py["hinweise"] == js["hinweise"]


@pytest.mark.skipif(NODE is None, reason="Node.js nicht installiert")
def test_js_kartonagen_und_kommandozeile():
    paket = json.loads((KARTONAGEN / "datenpaket_kartonagen.json").read_text(encoding="utf-8"))
    assert _js(paket) == {"ok": True, "fehler": [], "hinweise": ["meta: Daten sind als SYNTHETIC (erfunden) gekennzeichnet."]}
    ok = subprocess.run([NODE, "pruefe_datenpaket.js", "datenpaket_beispiel.json"], cwd=UEBERGABE, capture_output=True, text=True, encoding="utf-8")
    nein = subprocess.run([NODE, "pruefe_datenpaket.js", "datenpaket_fehlerbeispiel.json"], cwd=UEBERGABE, capture_output=True, text=True, encoding="utf-8")
    assert ok.returncode == 0 and ok.stdout.startswith("OK")
    assert nein.returncode == 1 and "3 Fehler" in nein.stdout


def test_quellen_pdf_inhalt_entspricht_md():
    import quellen_pdf
    md = (KARTONAGEN / "QUELLEN_KARTONAGEN.md").read_text(encoding="utf-8")
    seite = quellen_pdf.html_seite(md, "2026-11-30")
    assert "Jonas Flütebonies" in seite and "Yu Zhaoze" in seite and "Gruppe 6" in seite
    assert seite.count("<h3>") == 18
    for z in md.splitlines():
        if z.startswith("| K") and "_0201_" in z:
            assert z.split("|")[1].strip() in seite
