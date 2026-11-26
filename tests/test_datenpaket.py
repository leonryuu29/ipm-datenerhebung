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
