"""Erzeugt aus QUELLEN_KARTONAGEN.md eine PDF im Format der Projektdokumente.

Aufruf:  python generator/quellen_pdf.py [--md data/kartonagen/QUELLEN_KARTONAGEN.md] [--pdf ...]
Braucht Playwright mit Chromium (wie die Browser-Tests). Die PDF wird immer aus der MD-Datei erzeugt,
damit beide gleich bleiben – nie von Hand bearbeiten.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
MD = WURZEL / "data" / "kartonagen" / "QUELLEN_KARTONAGEN.md"
PDF = WURZEL / "data" / "kartonagen" / "QUELLEN_KARTONAGEN.pdf"

KOPF = {
    "Projekt": "IPM WiSe 2026/27 · Gruppe 6 · KI-gestütztes Variantenmanagement (vArIanz)",
    "Teilprojekt": "Daten (TP 2)",
    "Autoren": "Jonas Flütebonies (Daten, Annahmen, Quellen) · Yu Zhaoze (Datenpaket, Prüfung, Dokument)",
    "Betreuung": "Prof. Dr.-Ing. H.-Michael Fahrig (Modul) · Steffen Feld (Betreuer)",
}


def _inline(t: str) -> str:
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t


def md_zu_html(md: str) -> tuple[str, str]:
    """Kleiner Umsetzer für genau die Elemente, die QUELLEN_KARTONAGEN.md benutzt."""
    zeilen = md.splitlines()
    titel = zeilen[0].lstrip("# ").strip() if zeilen and zeilen[0].startswith("# ") else "Quellen und Annahmen"
    aus, liste, tabelle = [], False, []

    def tabelle_schliessen():
        if not tabelle:
            return
        kopf, *rest = tabelle
        aus.append("<table><thead><tr>" + "".join(f"<th>{_inline(c)}</th>" for c in kopf) + "</tr></thead><tbody>")
        for r in rest:
            aus.append("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>")
        aus.append("</tbody></table>")
        tabelle.clear()

    for z in zeilen[1:]:
        s = z.strip()
        if s.startswith("|"):
            zellen = [c.strip() for c in s.strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in zellen):
                tabelle.append(zellen)
            continue
        tabelle_schliessen()
        if s.startswith("- "):
            if not liste:
                aus.append("<ul>")
                liste = True
            aus.append(f"<li>{_inline(s[2:])}</li>")
            continue
        if liste:
            aus.append("</ul>")
            liste = False
        if s.startswith("### "):
            aus.append(f"<h3>{_inline(s[4:])}</h3>")
        elif s.startswith("## "):
            aus.append(f"<h2>{_inline(s[3:])}</h2>")
        elif s:
            aus.append(f"<p>{_inline(s)}</p>")
    tabelle_schliessen()
    if liste:
        aus.append("</ul>")
    return titel, "\n".join(aus)


def html_seite(md: str, stand: str) -> str:
    titel, inhalt = md_zu_html(md)
    kopf = "".join(f"<tr><th>{html.escape(k)}</th><td>{html.escape(v)}</td></tr>" for k, v in KOPF.items())
    kopf += f"<tr><th>Stand</th><td>{html.escape(stand)}</td></tr>"
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{html.escape(titel)}</title>
<style>
@page {{ size: A4; margin: 18mm 15mm 18mm 15mm; }}
body {{ font-family: Arial, Helvetica, sans-serif; font-size: 9.5pt; color: #1b2f3a; line-height: 1.4; }}
.oberzeile {{ font-size: 8pt; letter-spacing: .08em; color: #1b6f8a; font-weight: bold; text-transform: uppercase; }}
h1 {{ font-size: 20pt; margin: 4px 0 10px; }}
h2 {{ font-size: 13pt; margin: 18px 0 6px; padding-bottom: 3px; border-bottom: 1px solid #c9d3d8; }}
h3 {{ font-size: 10.5pt; margin: 14px 0 4px; background: #eef4f3; padding: 4px 6px; break-after: avoid; }}
table {{ border-collapse: collapse; width: 100%; margin: 4px 0 8px; font-size: 8.5pt; }}
th, td {{ border: 1px solid #c9d3d8; padding: 3px 5px; text-align: left; vertical-align: top; }}
thead th {{ background: #1b2f3a; color: #fff; }}
tr {{ break-inside: avoid; }}
table.kopf th {{ width: 22%; background: #eef4f3; color: #1b2f3a; }}
code {{ font-family: "Courier New", monospace; font-size: 8.5pt; }}
a {{ color: #1b6f8a; text-decoration: none; }}
ul {{ margin: 4px 0 8px 18px; padding: 0; }}
</style></head><body>
<div class="oberzeile">Dokumentation · Datengrundlage</div>
<h1>{html.escape(titel)}</h1>
<table class="kopf">{kopf}</table>
{inhalt}
</body></html>"""


def erzeuge_pdf(md_pfad: Path, pdf_pfad: Path) -> None:
    from playwright.sync_api import sync_playwright
    md = md_pfad.read_text(encoding="utf-8")
    m = re.search(r"am (\d{4}-\d{2}-\d{2})", md)
    stand = m.group(1) if m else ""
    seite = html_seite(md, stand)
    fuss = ('<div style="font-size:7pt;width:100%;padding:0 15mm;color:#55666f;display:flex;justify-content:space-between;">'
            f'<span>IPM Gruppe 6 · Teilprojekt Daten · Quellen und Annahmen (Stand {stand})</span>'
            '<span>Seite <span class="pageNumber"></span> von <span class="totalPages"></span></span></div>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        s = b.new_page()
        s.set_content(seite, wait_until="load")
        s.pdf(path=str(pdf_pfad), format="A4", display_header_footer=True, header_template="<div></div>",
              footer_template=fuss, margin={"top": "15mm", "bottom": "18mm", "left": "15mm", "right": "15mm"})
        b.close()


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="QUELLEN_KARTONAGEN.md als PDF")
    ap.add_argument("--md", type=Path, default=MD)
    ap.add_argument("--pdf", type=Path, default=PDF)
    a = ap.parse_args(argv)
    erzeuge_pdf(a.md, a.pdf)
    print("geschrieben:", a.pdf)
    return 0


if __name__ == "__main__":
    sys.exit(main())
