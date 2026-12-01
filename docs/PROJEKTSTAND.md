# Projektstand – Teilprojekt Datenerhebung

**Stand:** 01.12.2026  
**Status-Labels:** `BESCHLOSSEN` (im Team oder mit Betreuer festgelegt) · `VORSCHLAG` (noch abzustimmen) · `OFFEN`

## 1. Auftrag (Thema 6, Steffen Feld)

Wie könnte ein KI-Agent aussehen, der anhand von Stücklisten, Portfolioübersichten, Merkmalsanforderungen und Ausprägungen ein Optimum an Varianten generiert – zwischen ausreichender Marktvarianz (kein Wettbewerbsnachteil) und wettbewerbsfähiger Fertigung (Skaleneffekte)? Quelle: Aufgabenstellung IPM WiSe 2026/27, Folie 15.

## 2. Beschlüsse

| Datum | Beschluss | Quelle | Status |
| --- | --- | --- | --- |
| 05.11. | Produktgruppe frei wählbar; einfache Beispiele (Verpackung, Farben, Größen, Profillängen) empfohlen. Keine Hettich-Daten. | Gespräch Steffen Feld | BESCHLOSSEN |
| 05.11. | Agent soll neue Varianten vorschlagen; Ergebnis 2–3 Vorschläge als Rangfolge plus Empfehlung. | Gespräch Steffen Feld | BESCHLOSSEN |
| 05.11. | Bewertung berücksichtigt Variantenkosten und den Variantenbildungspunkt (möglichst spät, „Tannenbaum“). | Gespräch Steffen Feld | BESCHLOSSEN |
| 05.11. | Nur Produktionsbetriebe; nach Strategie unterscheiden: Massenproduzent, Kostenführer, Innovationsführer, Nischenanbieter. | Gespräch Steffen Feld | BESCHLOSSEN |
| 05.11. | Schnittstelle für Fertigungskomplexität vorsehen, auch wenn sie im Beispiel leer bleibt. | Gespräch Steffen Feld | BESCHLOSSEN |
| 05.11. | Öffentliche Wettbewerbsinformationen zulässig, Quellen immer angeben. | Gespräch Steffen Feld | BESCHLOSSEN |
| 09.11. | Kein eigenes Modelltraining: Interface/Schnittstelle vor bestehendem LLM (ChatGPT, Gemini o. ä.), Daten als JSON. | Teammeeting | BESCHLOSSEN |
| 09.11. | Am Ende lauffähiger Prototyp mit selbst gewählten, fiktiven Daten in kleinem Umfang. | Teammeeting | BESCHLOSSEN |
| 09.11. | Rollen: Yannick (Projektleitung, Umsetzung), Linus (Umsetzung), Lukas + David (Konzeptentwicklung), Mark (Controlling/Wirtschaftlichkeit), Yu + Jonas (Datenerhebung). Marketing und Fertigungsaufwand entfallen. | Teammeeting; IPM Gruppezuteilung 6.xlsx | BESCHLOSSEN |
| 09.11. | Testphase mit synthetischen Daten; Struktur an realen ERP-Exporten orientiert, damit reale Daten später austauschbar sind. | Abstimmung Yu | BESCHLOSSEN |
| 10.11. | Produktfall: fiktiver Kartonagenhersteller mit 3–4 Strategieprofilen. | Aufgabenliste Datenerhebung; Pitch v3; Teammeeting 24.11. | BESCHLOSSEN (Kartonagen-Beispiel wird für die Vorführung verwendet) |
| 11.11. | Arbeitsteilung Datenerhebung: Jonas fachlich (Produktfall, Strategieprofile, Annahmen, Plausibilität), Yu technisch (Schema, Generator, Validierung, Übergabe). | Zusage Jonas per Chat | BESCHLOSSEN |
| 11.11. | Jonas trägt bis zum Treffen am 13.11. etwa 10–15 Kartonvarianten und die vier Strategieprofile in die Excel-Vorlage ein; am 13.11. wird die Tabelle in den Prototyp geladen. | Chat Yu/Jonas | BESCHLOSSEN |
| 11.11. | Feldliste und JSON-Schema v0.1: Stufe 1 = Variantentabelle (sieben Pflichtspalten des Prototyps plus optionale Felder) und Strategieprofile (elf Regler des Prototyps); Stufe 2 = Entwurf der weiteren ERP-Blöcke. | `reports/FELDLISTE_v0.1_DE.pdf`, `schema/` | VORSCHLAG |
| 11.11. | Übergabe an den Prototyp nur über den Konverter (`generator/excel_zu_prototyp.py`), nicht als direkt aus Excel gespeicherte CSV. | Testprotokoll 11.11., Befund B1 | VORSCHLAG |
| 12.11. | Varianten orientieren sich an einem öffentlichen Katalog (RAJA Hauptkatalog 09/2026): Artikelnummer, Maße und Wellenzahl stammen aus dem Katalog, alle Geschäftszahlen bleiben SYNTHETIC. | Vorschlag Jonas per Chat; `data/reference/QUELLEN.md` | VORSCHLAG |
| 12.11. | Neues optionales Feld `Referenz_Artikelnr` in der Variantentabelle (Schema bleibt v0.1, da noch nicht abgestimmt). | `generator/felder.py` | VORSCHLAG |
| 13.11. | Übergabeformat: JSON ist das offizielle Format für die Produktdaten; CSV bleibt vorerst als Nebenausgabe, bis die Umsetzung startet. | Teamtreffen 13.11. | BESCHLOSSEN |
| 13.11. | `Must_Have` wird aus den Daten entfernt; die Auswahl trifft der Nutzer später in der Oberfläche (Maske). | Teamtreffen 13.11. | BESCHLOSSEN |
| 13.11. | Subjektive Beschreibungsfelder entfallen; die Daten enthalten nur objektive Produktinformationen. `Bemerkung` entfällt sicher; über weitere Felder entscheidet das Konzept. | Teamtreffen 13.11. | BESCHLOSSEN (Details OFFEN) |
| 13.11. | Das Konzept erstellt auf Basis unserer Feldliste v0.1 eine eigene vollständige Fassung; danach gemeinsamer Abgleich und Schema v1. | Teamtreffen 13.11.; Gespräch Yannick, Lukas, Yu | BESCHLOSSEN |
| 13.11. | Keine Erzeugung von ERP-Testdaten, bevor die Felder feststehen. | Gespräch Yannick, Lukas, Yu | BESCHLOSSEN |
| 13.11. | Der HTML-Prototyp der Umsetzung ist nur eine Konzeptdemo und wird nicht weiter als Maßstab für die Daten verwendet. | Teamtreffen 13.11. | BESCHLOSSEN |
| 13.11. | Projektname und Logo: vArIanz – KI-basiertes Variantenmanagement (Konzept). | Teamtreffen 13.11.; `logo.jpeg` | BESCHLOSSEN |
| 13.11. | Schema v0.2: `Must_Have` und `Bemerkung` aus Variantentabelle, Vorlage und Testdaten entfernt; Beispielzeilen der Vorlage werden über die Kennung `BEISPIEL_…` erkannt. | `generator/felder.py`, `reports/FELDLISTE_v0.2_DE.pdf` | BESCHLOSSEN (folgt aus dem Treffen) |
| 13.11. | Ein gemeinsamer Datensatz mit vier Strategieprofilen statt eines Datensatzes je Strategie (passt zu Folie 11: gleicher Datensatz, anderes Profil, andere Empfehlung). | Yu | VORSCHLAG |
| 24.11. | Die Datengrundlage der Umsetzung folgt unserem Datenplan (Feldliste v0.2, ohne `Must_Have` und `Bemerkung`). Weitere Änderungen nur, wenn die Umsetzung etwas anmerkt. | Teammeeting 24.11. (Yannick) | BESCHLOSSEN |
| 24.11. | Liefergegenstand ist die JSON-Datei mit genügend Beispieldaten, geordnet nach unseren Datenblöcken, fertig bis Freitag 04.12. | Teammeeting 24.11. (Yannick) | BESCHLOSSEN |
| 24.11. | Was in der Oberfläche gewählt wird (Strategie, Umwelt usw.), steht nicht in der JSON. | Teammeeting 24.11. | BESCHLOSSEN |
| 24.11. | Die Konsistenzprüfung in der Oberfläche läuft als Python-Skript nach dem Upload; dafür kann unsere Prüfung (`generator/pruefen.py`) verwendet werden. | Teammeeting 24.11. (Yannick) | VORSCHLAG |
| 26.11. | Datenpaket v1.0 übergeben: ein JSON mit allen ERP-Blöcken, Struktur endgültig, Werte SYNTHETIC. Kernblöcke (Pflicht): unternehmen, varianten, kunden, kosten; optional: stueckliste, arbeitsplan, auftraege, kundenanforderungen, wettbewerb. Ohne Strategieprofil; `Strategie` und `Fertigungsart` aus `unternehmen` entfernt. | `uebergabe/Datenerhebung_Uebergabe_v1/`, Yu | VORSCHLAG (Bestätigung durch Umsetzung OFFEN) |
| 01.12. | Kartonagen-Datenpaket aus Vorlage v0.4 (Jonas' Korrekturen: Kennzeichnung K01–K15 echt / K16–K18 synthetisch, Preisherleitung „erst rechnen, dann runden“, Begründung K18) im Team-Repo `05_Daten/` (Branch `daten/datenpaket-v1`, PR #1, Entwurf). Termin 04.12. damit vorzeitig erfüllt. | Yu, Jonas | ERLEDIGT (Review durch Yannick OFFEN) |
| 01.12. | Jonas' Vorlage v0.3 (18 Varianten, Blatt „Annahmen“ mit Quellen Q01–Q18) geprüft: 0 Fehler. Generator liest die Excel direkt; Kunden und Aufträge folgen Anzahl_Kunden, Hauptkunde_Anteil_Pct und Bestellungen_pro_Kunde (Summe Aufträge = Absatz). Quellenübersicht `data/kartonagen/QUELLEN_KARTONAGEN.md` wird aus der Excel erzeugt. | Yu, Jonas | BESCHLOSSEN (Teilprojekt) |
| 01.12. | Prüfung zusätzlich als JavaScript (`pruefe_datenpaket.js`), gleiche Regeln wie Python (Paritätstests), weil der Prototyp vorerst ohne Backend läuft. Ablage im Team-Repo in `05_Daten/` auf eigenem Branch von main (Absprache Yannick 30.11.: nicht auf imp/frontend). | Yu, Yannick | BESCHLOSSEN |
| 26.11. | Konsistenzprüfung als eigenständiges Skript `pruefe_json.py` (Kommandozeile und Funktion `pruefe()`), prüft Schema, eindeutige Kennungen und Verweise zwischen Blöcken. | Yu | VORSCHLAG |
| 24.11. | Gliederung der Doku nach Netzplan/Arbeitspaketen, mit Kapitel Beispieldaten/Datengenerierung; ca. 8 Seiten pro Person, Kennzeichnung der Autoren. | Teammeeting 24.11.; Aufgabenstellung Folie 5 | BESCHLOSSEN (Vorlage OFFEN) |

## 3. Termine

| Termin | Was | Wer |
| --- | --- | --- |
| 10.11., 12:00 | Teilaufgaben je Gruppe in den Share-Ordner | alle Gruppen |
| 11.11., 18:00 | Erste Projektpräsentation per Mail an Prof. Fahrig | Yannick (Integration) |
| 12.11., 16:00 | One-Pager KW46 | Yannick |
| 13.11., 09:30 | Teamtreffen in Präsenz (Protokoll: `docs/PROTOKOLL_2026-11-13_CN.md`) | alle |
| 20.11., mittags | Gespräch mit Prof. Michael Fahrig (Modul) und Steffen Feld vor Ort; jeder stellt seinen Teil vor, eher Fragen als Vortrag | alle |
| 24.11., 16:30 | Teammeeting online (Protokoll: `docs/PROTOKOLL_2026-11-24_CN.md`) | alle |
| 26.11. | Übergabe Datenpaket v1 (Beispiel) an die Umsetzung, vorgezogen von 27.11. Stand 15:30: lokal fertig, Upload in den Drive und Gruppennachricht OFFEN; Widersprüche siehe `docs/LAGE_2026-11-26_CN.md` | Yu |
| 26.11. | One-Pager KW48 (v1.0, im Share-Ordner): AP C Beispieldaten 85 %; M4 „Beispieldaten fertig“ = **02.12.** (laut Yannick 26.11. im Chat ein Versehen: **04.12. gilt**); KW49 Backend durch Linus und Yannick | Yannick |
| 27.11. | (WhatsApp 26.11.: Mark erst ab 11 Uhr verfügbar, hat Fahrig informiert.) Zoom-Statusrunde mit Prof. Fahrig, 20 Min. je Team: One-Pager, Controlling, Technik, Ausblick; jeder muss jeden Teil vorstellen können (Vorbereitung: `docs/FREITAG_2026-11-27_CN.md`) | alle |
| 27.11. | Arbeitspakete und Meilensteine (Excel) | Mark |
| 27.11. | Teams-Meeting: Konzept final, Start der Umsetzung; Konzept per Mail mit Screenshots an Prof. Fahrig | Konzept, Yannick, Linus |
| 04.12. | **JSON mit Beispieldaten fertig** (nach unseren Datenblöcken geordnet) | Yu, Jonas |
| KW49–50 | Erster Prototyp | Umsetzung |
| 17.12. | Abschlusspräsentation (ca. 30 Min., gleiche Redeanteile, 25 % der Note) | alle |
| 15.01.2027 | Abgabe Hausarbeit (ca. 8 Seiten pro Person, 75 % der Note) | alle |

## 4. Stand der Arbeitspakete

| AP | Stand 01.12. |
| --- | --- |
| D1 Mindestfelder | Abgeschlossen: Die Umsetzung übernimmt unseren Datenplan (v0.2). |
| D2 Produktfall und Strategieprofile | Abgeschlossen: 18 Varianten (K01–K15 RAJA, K16–K18 synthetische Sonderfälle) mit Geschäftszahlen und begründeten Annahmen (Vorlage v0.4, Jonas). Strategie wird in der Oberfläche gewählt. |
| D3 Datenmodell und JSON-Schema | Datenpaket v1.0 (`schema/datenpaket_v1.0.schema.json`); Variantentabelle für Prototyp und Excel-Vorlage bleibt v0.2. |
| D6/D9 Datenpaket als JSON | Erledigt 01.12.: `datenpaket_kartonagen.json` (18 Varianten, 75 Kunden, 2600 Aufträge) plus Quellen-PDF im Team-Repo (PR #1). Review OFFEN. |
| D7/D10 Validierung, Integration | Prüfung in Python und JavaScript (gleiche Regeln); 112 Tests grün (Linux und Windows). Anbindung an die Website OFFEN (wartet auf Entscheidung zu imp/frontend). |
| D8 Testszenarien | Testfallkatalog v0.1; passt zum gewünschten Kartonagen-Beispiel. |
| D11 Doku | Kapitel Beispieldaten/Datengenerierung, je ca. 8 Seiten Yu und Jonas. |

## 5. Offene Punkte

1. (Teilweise gelöst 26.11.: alle Blöcke, Kern/optional.) Welche optionalen Blöcke braucht die Umsetzung wirklich? Yannick: „das ERP-Ding ist egal, nur die JSON“ – Vorschlag: Varianten plus die Blöcke, die die KI für die Empfehlung braucht (Stückliste, Kosten, Kunden), alles in einer Datei.
2. (Erledigt 01.12.) Geschäftszahlen und Annahmen von Jonas, Vorlage v0.4.
2a. Kapazität je Arbeitsplatz für „Kapazität vs. Deckungsbeitrag“ (Phase 3 der Umsetzung) fehlt – bei Yannick nachfragen.
2b. `wettbewerb` und `kundenanforderungen` sind Platzhalter; echte Wettbewerbsdaten optional (Jonas).
3. Regelwerk: Wie soll die KI mit den Datenblöcken umgehen? Noch niemand zugeteilt.
4. Schnittstelle: Wie wird unsere Prüfung im Backend der Website aufgerufen (Kommandozeile, Funktion, eigene API)?
5. Vorlage für die Doku: Vorlage der HSBI oder die Doku von Gruppe 2 aus dem letzten Semester (`Gruppe 2 Chatbot HSBI.pdf` im Drive).
6. Analyse je Produktgruppe statt für das ganze Unternehmen – Folgen für die Datenstruktur.
7. Klären, ob später reale oder anonymisierte Daten von Steffen Feld möglich sind.
8. Arbeitszeiten laufend an Mark melden (bis 20.11.: ca. 23 h Yu; KW 48: ca. 12 h, gemeldet 30.11.).

## 6. Quellen

- Aufgabenstellung IPM WiSe 2026/27 (Prof. Fahrig), Folie 15 – Thema 6.
- Transkript Gespräch mit Steffen Feld, 05.11.2026.
- Transkript Teammeeting, 09.11.2026 („11.9分工&计划&实操细节“).
- IPM Gruppezuteilung 6.xlsx (Share-Ordner, Stand 09.11.2026).
- Team-Repo YanOkoli/hsbi-ipm: PROJEKTKONTEXT.md, Pflichtenheft-Entwurf v0.3, PSP-Entwurf.
- Prototyp der Umsetzung `ki_wrapper_variantenmanagement.html`, Stand 10.11.2026 (Share-Ordner); Kopie für Tests in `tests/prototyp/`.
- Testprotokoll `tests/TESTPROTOKOLL_2026-11-11.md`.
- Protokoll Teamtreffen 13.11.2026: `docs/PROTOKOLL_2026-11-13_CN.md`; Aufnahme und Transkript im Projektordner `会议录音（重点看）`.
- Protokoll Teammeeting 24.11.2026: `docs/PROTOKOLL_2026-11-24_CN.md`.
- Aufgabenstellung IPM, Folie 5: Bericht mit Management Summary, Vorgehensweise, Ergebnisse der Teilprojekte, Lessons Learned; 25 % Vortrag, 75 % Bericht.
