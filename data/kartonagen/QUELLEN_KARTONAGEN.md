# Quellen und Annahmen – Kartonagen-Datenpaket

Automatisch erzeugt aus `VARIANTEN_VORLAGE_v0.4.xlsx` (Blatt „Annahmen“) am 2026-12-01. Nicht von Hand ändern – bei Änderungen die Excel-Datei anpassen und neu erzeugen.

Kennzeichnung: Maße und technische Eigenschaften (Wellenart, FEFCO-Typ) von K01–K15 stammen aus öffentlichen RAJA-Quellen. Bei K16–K18 sind Maße und technische Eigenschaften synthetisch festgelegt; als Preisanker dient jeweils ein RAJA-Artikel. Die Katalogpreise sind öffentliche RAJA-Preise. Absatz, Kunden, Marge, Rüstkosten, Status und der Herstellerpreis-Faktor sind **Modellannahmen** (SYNTHETIC).

## 1. Allgemeine Annahmen

- 18 Varianten. Die Kürzel K01 bis K18 entsprechen der Nummer am Anfang der Variantenkennung. Stand 30.11.2026.
- Ein gemeinsames fiktives Modelljahr 2026 einschließlich Pilotabsatz. Alle Preise als EUR je Stück netto modelliert.
- **Preisfaktor** = 0.6 – Anteil am Katalogpreis. Frei gewählte Annahme für Direktvertrieb und Großmengen. Ein verifiziertes Herstellerangebot liegt dafür nicht vor.
- **Modelljahr** = 2026 – Gemeinsamer Jahresbezug für Absatz und Umsatz. Die Zukunftsvariante hat Pilotverkäufe im Modelljahr. Der Auslaufartikel enthält letzte Restabrufe.
- Absatz = Kundenzahl × durchschnittliche Bestellungen je Kunde × durchschnittliche Stückzahl je Bestellung. Einzelkunden können vom Mittelwert abweichen.
- Marge_Pct ist der angenommene Deckungsbeitrag vom Umsatz. Ruestkosten_Index bewertet die relative Rüstbelastung von 1 bis 10.
- Status und Variantenbildung sind Festlegungen des Modellunternehmens. Bei Sonderkartons wurden Maße und technische Eigenschaften als Testfall entworfen.
- Quellen zu den Referenzartikeln
- Testfälle: K15 Auslauf. K16 Zukunft mit Pilotabsatz. K17 Kleinserie. K18 kundenspezifische Sondergröße mit genau einem Großkunden.
- Bei Hauptkunde_Anteil_Pct und Marge_Pct werden Prozentpunkte als Zahl gespeichert. Strategieprofile sind der bestehende Entwurf der Vorlage.

## 2. Varianten und Quellen

| Variante | Artikel | Status | Preis (EUR/Stk) | Quelle | Katalog | Technik |
| --- | --- | --- | --- | --- | --- | --- |
| K01_0201_300x200x170_B | CAS16 | Standard | 0.48 | Q01 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/faltkartons-aus-wellpappe/braune-wellpapp-faltkartons-rajabox-1-wellig-lange-300-bis-400mm_skuCAS16.html) |
| K02_0201_300x200x170_BC | CAD03 | Standard | 1.09 | Q02 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/sonderformat-kartonagen/braune-flache-wellpapp-faltkartons-rajabox-2-wellig_skuCAD03.html) |
| K03_0201_300x200x200_BC | CAD04 | Standard | 1.15 | Q03 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/faltkartons-aus-wellpappe/braune-wellpapp-faltkartons-rajabox-2-wellig-lange-bis-400mm_skuCAD04.html) |
| K04_0201_300x250x200_B | CAS17 | Standard | 1.09 | Q04 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/faltkartons-aus-wellpappe/braune-wellpapp-faltkartons-rajabox-1-wellig-lange-300-bis-400mm_skuCAS17.html) |
| K05_0201_300x250x200_BC | CAD04B | Standard | 1.24 | Q05 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/sonderformat-kartonagen/braune-flache-wellpapp-faltkartons-rajabox-2-wellig_skuCAD04B.html) |
| K06_0201_300x300x150_B | CAS18 | Standard | 0.95 | Q06 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/sonderformat-kartonagen/braune-flache-wellpapp-faltkartons-rajabox-1-wellig_skuCAS18.html) |
| K07_0201_300x300x150_BC | CAD04C | Standard | 1.24 | Q07 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/sonderformat-kartonagen/quadratische-wellpapp-faltkartons-rajabox-2-wellig-braun_skuCAD04C.html) |
| K08_0201_300x300x200_B | CAS18A | Standard | 0.98 | Q08 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/sonderformat-kartonagen/quadratische-wellpapp-faltkartons-rajabox-1-wellig-braun_skuCAS18A.html) |
| K09_0201_300x300x200_BC | CAD04D | Standard | 1.32 | Q09 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/fr_CH/caisses-cartons-containers/caisses-carton-caisses-americaines/caisses-carton-double-cannelure_skuCAD04D.html) |
| K10_0201_300x300x300_B | CAS19 | Standard | 1.21 | Q10 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/sonderformat-kartonagen/quadratische-wellpapp-faltkartons-rajabox-1-wellig-braun_skuCAS19.html) |
| K11_0201_300x300x300_BC | CAD05 | Standard | 1.09 | Q11 | [Katalog](https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/sonderformat-kartonagen/quadratische-wellpapp-faltkartons-rajabox-2-wellig-braun_skuCAD05.html) |
| K12_0201_310x220x150_B | CAS15A | Standard | 0.76 | Q12 | [Katalog](https://interactive.rajapack.de/Raja-General/47-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/faltkartons-aus-wellpappe/braune-wellpapp-faltkartons-rajabox-1-wellig-lange-300-bis-400mm_skuCAS15A.html) |
| K13_0201_310x220x200_B | CAS15C | Standard | 0.82 | Q13 | [Katalog](https://interactive.rajapack.de/Raja-General/47-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/faltkartons-aus-wellpappe/braune-wellpapp-faltkartons-rajabox-1-wellig-lange-300-bis-400mm_skuCAS15C.html) |
| K14_0201_310x220x200_BC | CAD05E | Standard | 1.15 | Q14 | [Katalog](https://interactive.rajapack.de/Raja-General/47-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/faltkartons-aus-wellpappe/braune-wellpapp-faltkartons-rajabox-2-wellig-lange-bis-400mm_skuCAD05E.html) |
| K15_0201_310x220x250_B | CAS15B | Auslauf | 0.89 | Q15 | [Katalog](https://interactive.rajapack.de/Raja-General/47-Rajapack-DE-GENERAL-Septembre-2026.html) | [Produktseite](https://www.rajapack.ch/de_CH/kartons-schachteln-container/faltkartons-aus-wellpappe/braune-wellpapp-faltkartons-rajabox-1-wellig-lange-300-bis-400mm_skuCAS15B.html) |
| K16_0201_295x210x55_E | SOND-016 | Zukunft | 0.87 | Q16 | [Katalog](https://interactive.rajapack.de/Raja-General/47-Rajapack-DE-GENERAL-Septembre-2026.html) | Synthetischer Sonderkarton |
| K17_0201_460x165x110_EB | SOND-017 | Sonderlocke | 1.61 | Q17 | [Katalog](https://interactive.rajapack.de/Raja-General/47-Rajapack-DE-GENERAL-Septembre-2026.html) | Synthetischer Sonderkarton |
| K18_0201_345x265x185_BC | SOND-018 | Sonderlocke | 1.52 | Q18 | [Katalog](https://interactive.rajapack.de/Raja-General/47-Rajapack-DE-GENERAL-Septembre-2026.html) | Synthetischer Sonderkarton |

Quellentexte:

- **Q01**: CAS16. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q02**: CAD03. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q03**: CAD04. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q04**: CAS17. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q05**: CAD04B. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q06**: CAS18. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q07**: CAD04C. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q08**: CAS18A. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q09**: CAD04D. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q10**: CAS19. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q11**: CAD05. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q12**: CAS15A. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q13**: CAS15C. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q14**: CAD05E. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q15**: CAS15B. Maße und Preis aus DE-Katalog. Wellenart und FEFCO aus CH-Produktseite. Abruf 2026-11-30. DE EUR-Preis. CH-Seite nur für Technik.
- **Q16**: SOND-016 (fiktiv). RAJA CAS14 als Preisanker Abruf 2026-11-30. Technik synthetisch
- **Q17**: SOND-017 (fiktiv). RAJA CAD05E als Preisanker Abruf 2026-11-30. Technik synthetisch
- **Q18**: SOND-018 (fiktiv). RAJA CAD04D als Preisanker Abruf 2026-11-30. Technik synthetisch

## 3. Herleitung je Variante


### K01_0201_300x200x170_B

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAS16. | Q01 |
| Breite_mm | 200 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAS16. | Q01 |
| Hoehe_mm | 170 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAS16. | Q01 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q01 |
| Wellenart | B | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q01 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q01 |
| Katalogpreis_Referenz | 0.8 | EUR/Stück | Öffentlicher Katalog | RAJA CAS16. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q01 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 0.48 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q01 |
| Anzahl_Kunden | 60 | Kunden/Jahr | Modellannahme | Breit eingesetzte Standardgröße für leichten Versand. Bestseller mit wiederkehrenden Aufträgen. 60 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 12 | pro Jahr | Modellannahme | 12 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 800 | Stück/Auftrag | Modellannahme | 800 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 576000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 60 Kunden × 12 Bestellungen je Kunde × 800 Stück = 576000 Stück im Modelljahr. | Modell |
| Marge_Pct | 29 | % vom Umsatz | Modellannahme | 29 % Deckungsbeitrag als Annahme für wiederkehrende Standardaufträge und gute Auslastung. | Modell |
| Ruestkosten_Index | 2 | Index 1 bis 10 | Modellannahme | Geringe relative Rüstbelastung durch gebündelte wiederkehrende Aufträge. | Modell |
| Hauptkunde_Anteil_Pct | 8 | % Variantenumsatz | Modellannahme | 8 % als plausible Umsatzkonzentration bei 60 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 276.48 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Breit eingesetzte Standardgröße für leichten Versand. Bestseller mit wiederkehrenden Aufträgen. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K02_0201_300x200x170_BC

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAD03. | Q02 |
| Breite_mm | 200 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAD03. | Q02 |
| Hoehe_mm | 170 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAD03. | Q02 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q02 |
| Wellenart | BC | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q02 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q02 |
| Katalogpreis_Referenz | 1.81 | EUR/Stück | Öffentlicher Katalog | RAJA CAD03. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q02 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.09 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q02 |
| Anzahl_Kunden | 18 | Kunden/Jahr | Modellannahme | Gleiches Innenmaß wie K01. BC-Welle für Kunden mit höherem Schutzbedarf. 18 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 8 | pro Jahr | Modellannahme | 8 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 144000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 18 Kunden × 8 Bestellungen je Kunde × 1000 Stück = 144000 Stück im Modelljahr. | Modell |
| Marge_Pct | 23 | % vom Umsatz | Modellannahme | 23 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 3 | Index 1 bis 10 | Modellannahme | Geringe relative Rüstbelastung durch gebündelte wiederkehrende Aufträge. | Modell |
| Hauptkunde_Anteil_Pct | 16 | % Variantenumsatz | Modellannahme | 16 % als plausible Umsatzkonzentration bei 18 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 156.96 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Gleiches Innenmaß wie K01. BC-Welle für Kunden mit höherem Schutzbedarf. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K03_0201_300x200x200_BC

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAD04. | Q03 |
| Breite_mm | 200 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAD04. | Q03 |
| Hoehe_mm | 200 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAD04. | Q03 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q03 |
| Wellenart | BC | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q03 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q03 |
| Katalogpreis_Referenz | 1.92 | EUR/Stück | Öffentlicher Katalog | RAJA CAD04. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q03 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.15 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q03 |
| Anzahl_Kunden | 6 | Kunden/Jahr | Modellannahme | Zusätzliche Höhe gegenüber K02. Begrenzte Nachfrage und häufigere Umstellungen. 6 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 4 | pro Jahr | Modellannahme | 4 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1500 | Stück/Auftrag | Modellannahme | 1500 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 36000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 6 Kunden × 4 Bestellungen je Kunde × 1500 Stück = 36000 Stück im Modelljahr. | Modell |
| Marge_Pct | 16 | % vom Umsatz | Modellannahme | 16 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 5 | Index 1 bis 10 | Modellannahme | Mittlere Rüstbelastung durch kleinere Lose und zusätzliche Formatwechsel. | Modell |
| Hauptkunde_Anteil_Pct | 38 | % Variantenumsatz | Modellannahme | 38 % als plausible Umsatzkonzentration bei 6 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 41.4 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Zusätzliche Höhe gegenüber K02. Begrenzte Nachfrage und häufigere Umstellungen. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K04_0201_300x250x200_B

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAS17. | Q04 |
| Breite_mm | 250 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAS17. | Q04 |
| Hoehe_mm | 200 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAS17. | Q04 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q04 |
| Wellenart | B | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q04 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q04 |
| Katalogpreis_Referenz | 1.81 | EUR/Stück | Öffentlicher Katalog | RAJA CAS17. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q04 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.09 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q04 |
| Anzahl_Kunden | 40 | Kunden/Jahr | Modellannahme | Zweiter Bestseller für mittelgroße Versandgüter mit gebündelten Fertigungsaufträgen. 40 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 10 | pro Jahr | Modellannahme | 10 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 900 | Stück/Auftrag | Modellannahme | 900 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 360000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 40 Kunden × 10 Bestellungen je Kunde × 900 Stück = 360000 Stück im Modelljahr. | Modell |
| Marge_Pct | 28 | % vom Umsatz | Modellannahme | 28 % Deckungsbeitrag als Annahme für wiederkehrende Standardaufträge und gute Auslastung. | Modell |
| Ruestkosten_Index | 2 | Index 1 bis 10 | Modellannahme | Geringe relative Rüstbelastung durch gebündelte wiederkehrende Aufträge. | Modell |
| Hauptkunde_Anteil_Pct | 12 | % Variantenumsatz | Modellannahme | 12 % als plausible Umsatzkonzentration bei 40 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 392.4 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Zweiter Bestseller für mittelgroße Versandgüter mit gebündelten Fertigungsaufträgen. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K05_0201_300x250x200_BC

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAD04B. | Q05 |
| Breite_mm | 250 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAD04B. | Q05 |
| Hoehe_mm | 200 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAD04B. | Q05 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q05 |
| Wellenart | BC | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q05 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q05 |
| Katalogpreis_Referenz | 2.06 | EUR/Stück | Öffentlicher Katalog | RAJA CAD04B. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q05 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.24 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q05 |
| Anzahl_Kunden | 25 | Kunden/Jahr | Modellannahme | BC-Alternative zu K04 für höheren Schutzbedarf bei gleichem Innenmaß. 25 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 8 | pro Jahr | Modellannahme | 8 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1200 | Stück/Auftrag | Modellannahme | 1200 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 240000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 25 Kunden × 8 Bestellungen je Kunde × 1200 Stück = 240000 Stück im Modelljahr. | Modell |
| Marge_Pct | 25 | % vom Umsatz | Modellannahme | 25 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 3 | Index 1 bis 10 | Modellannahme | Geringe relative Rüstbelastung durch gebündelte wiederkehrende Aufträge. | Modell |
| Hauptkunde_Anteil_Pct | 14 | % Variantenumsatz | Modellannahme | 14 % als plausible Umsatzkonzentration bei 25 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 297.6 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | BC-Alternative zu K04 für höheren Schutzbedarf bei gleichem Innenmaß. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K06_0201_300x300x150_B

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAS18. | Q06 |
| Breite_mm | 300 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAS18. | Q06 |
| Hoehe_mm | 150 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAS18. | Q06 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q06 |
| Wellenart | B | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q06 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q06 |
| Katalogpreis_Referenz | 1.58 | EUR/Stück | Öffentlicher Katalog | RAJA CAS18. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q06 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 0.95 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q06 |
| Anzahl_Kunden | 12 | Kunden/Jahr | Modellannahme | Flacher quadratischer Standardkarton mit mittlerer Nachfrage. 12 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 6 | pro Jahr | Modellannahme | 6 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 72000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 12 Kunden × 6 Bestellungen je Kunde × 1000 Stück = 72000 Stück im Modelljahr. | Modell |
| Marge_Pct | 21 | % vom Umsatz | Modellannahme | 21 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 4 | Index 1 bis 10 | Modellannahme | Mittlere Rüstbelastung durch kleinere Lose und zusätzliche Formatwechsel. | Modell |
| Hauptkunde_Anteil_Pct | 22 | % Variantenumsatz | Modellannahme | 22 % als plausible Umsatzkonzentration bei 12 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 68.4 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Flacher quadratischer Standardkarton mit mittlerer Nachfrage. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K07_0201_300x300x150_BC

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAD04C. | Q07 |
| Breite_mm | 300 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAD04C. | Q07 |
| Hoehe_mm | 150 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAD04C. | Q07 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q07 |
| Wellenart | BC | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q07 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q07 |
| Katalogpreis_Referenz | 2.06 | EUR/Stück | Öffentlicher Katalog | RAJA CAD04C. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q07 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.24 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q07 |
| Anzahl_Kunden | 5 | Kunden/Jahr | Modellannahme | BC-Alternative zu K06 mit geringer Nachfrage und kurzen Produktionslosen. 5 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 4 | pro Jahr | Modellannahme | 4 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 900 | Stück/Auftrag | Modellannahme | 900 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 18000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 5 Kunden × 4 Bestellungen je Kunde × 900 Stück = 18000 Stück im Modelljahr. | Modell |
| Marge_Pct | 14 | % vom Umsatz | Modellannahme | 14 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 6 | Index 1 bis 10 | Modellannahme | Mittlere Rüstbelastung durch kleinere Lose und zusätzliche Formatwechsel. | Modell |
| Hauptkunde_Anteil_Pct | 55 | % Variantenumsatz | Modellannahme | 55 % als plausible Umsatzkonzentration bei 5 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 22.32 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | BC-Alternative zu K06 mit geringer Nachfrage und kurzen Produktionslosen. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K08_0201_300x300x200_B

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAS18A. | Q08 |
| Breite_mm | 300 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAS18A. | Q08 |
| Hoehe_mm | 200 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAS18A. | Q08 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q08 |
| Wellenart | B | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q08 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q08 |
| Katalogpreis_Referenz | 1.64 | EUR/Stück | Öffentlicher Katalog | RAJA CAS18A. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q08 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 0.98 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q08 |
| Anzahl_Kunden | 8 | Kunden/Jahr | Modellannahme | Quadratisches Zwischenformat mit stabiler Nachfrage aus mehreren Branchen. 8 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 5 | pro Jahr | Modellannahme | 5 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 40000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 8 Kunden × 5 Bestellungen je Kunde × 1000 Stück = 40000 Stück im Modelljahr. | Modell |
| Marge_Pct | 22 | % vom Umsatz | Modellannahme | 22 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 4 | Index 1 bis 10 | Modellannahme | Mittlere Rüstbelastung durch kleinere Lose und zusätzliche Formatwechsel. | Modell |
| Hauptkunde_Anteil_Pct | 30 | % Variantenumsatz | Modellannahme | 30 % als plausible Umsatzkonzentration bei 8 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 39.2 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Quadratisches Zwischenformat mit stabiler Nachfrage aus mehreren Branchen. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K09_0201_300x300x200_BC

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAD04D. | Q09 |
| Breite_mm | 300 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAD04D. | Q09 |
| Hoehe_mm | 200 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAD04D. | Q09 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q09 |
| Wellenart | BC | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q09 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q09 |
| Katalogpreis_Referenz | 2.2 | EUR/Stück | Öffentlicher Katalog | RAJA CAD04D. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q09 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.32 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q09 |
| Anzahl_Kunden | 4 | Kunden/Jahr | Modellannahme | BC-Alternative zu K08 mit wenigen Kunden und häufigen Wechseln zwischen Kleinaufträgen. 4 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 3 | pro Jahr | Modellannahme | 3 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 12000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 4 Kunden × 3 Bestellungen je Kunde × 1000 Stück = 12000 Stück im Modelljahr. | Modell |
| Marge_Pct | 18 | % vom Umsatz | Modellannahme | 18 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 7 | Index 1 bis 10 | Modellannahme | Hohe Rüstbelastung durch Anlauf oder seltene Formatwechsel mit kleinen Losen. | Modell |
| Hauptkunde_Anteil_Pct | 60 | % Variantenumsatz | Modellannahme | 60 % als plausible Umsatzkonzentration bei 4 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 15.84 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | BC-Alternative zu K08 mit wenigen Kunden und häufigen Wechseln zwischen Kleinaufträgen. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K10_0201_300x300x300_B

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAS19. | Q10 |
| Breite_mm | 300 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAS19. | Q10 |
| Hoehe_mm | 300 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAS19. | Q10 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q10 |
| Wellenart | B | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q10 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q10 |
| Katalogpreis_Referenz | 2.02 | EUR/Stück | Öffentlicher Katalog | RAJA CAS19. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q10 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.21 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q10 |
| Anzahl_Kunden | 15 | Kunden/Jahr | Modellannahme | Kubischer Standardkarton für regelmäßige Versandaufträge. 15 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 6 | pro Jahr | Modellannahme | 6 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 90000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 15 Kunden × 6 Bestellungen je Kunde × 1000 Stück = 90000 Stück im Modelljahr. | Modell |
| Marge_Pct | 24 | % vom Umsatz | Modellannahme | 24 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 3 | Index 1 bis 10 | Modellannahme | Geringe relative Rüstbelastung durch gebündelte wiederkehrende Aufträge. | Modell |
| Hauptkunde_Anteil_Pct | 18 | % Variantenumsatz | Modellannahme | 18 % als plausible Umsatzkonzentration bei 15 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 108.9 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Kubischer Standardkarton für regelmäßige Versandaufträge. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K11_0201_300x300x300_BC

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 300 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAD05. | Q11 |
| Breite_mm | 300 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAD05. | Q11 |
| Hoehe_mm | 300 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAD05. | Q11 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q11 |
| Wellenart | BC | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q11 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q11 |
| Katalogpreis_Referenz | 1.82 | EUR/Stück | Öffentlicher Katalog | RAJA CAD05. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q11 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.09 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q11 |
| Anzahl_Kunden | 20 | Kunden/Jahr | Modellannahme | Kubische BC-Variante für höheren Schutzbedarf mit planbaren Aufträgen. 20 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 6 | pro Jahr | Modellannahme | 6 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1200 | Stück/Auftrag | Modellannahme | 1200 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 144000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 20 Kunden × 6 Bestellungen je Kunde × 1200 Stück = 144000 Stück im Modelljahr. | Modell |
| Marge_Pct | 27 | % vom Umsatz | Modellannahme | 27 % Deckungsbeitrag als Annahme für wiederkehrende Standardaufträge und gute Auslastung. | Modell |
| Ruestkosten_Index | 3 | Index 1 bis 10 | Modellannahme | Geringe relative Rüstbelastung durch gebündelte wiederkehrende Aufträge. | Modell |
| Hauptkunde_Anteil_Pct | 16 | % Variantenumsatz | Modellannahme | 16 % als plausible Umsatzkonzentration bei 20 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 156.96 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Kubische BC-Variante für höheren Schutzbedarf mit planbaren Aufträgen. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K12_0201_310x220x150_B

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 310 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAS15A. | Q12 |
| Breite_mm | 220 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAS15A. | Q12 |
| Hoehe_mm | 150 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAS15A. | Q12 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q12 |
| Wellenart | B | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q12 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q12 |
| Katalogpreis_Referenz | 1.26 | EUR/Stück | Öffentlicher Katalog | RAJA CAS15A. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q12 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 0.76 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q12 |
| Anzahl_Kunden | 24 | Kunden/Jahr | Modellannahme | Flaches Versandformat mit regelmäßigen Abrufen und niedriger Rüstbelastung. 24 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 8 | pro Jahr | Modellannahme | 8 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 192000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 24 Kunden × 8 Bestellungen je Kunde × 1000 Stück = 192000 Stück im Modelljahr. | Modell |
| Marge_Pct | 26 | % vom Umsatz | Modellannahme | 26 % Deckungsbeitrag als Annahme für wiederkehrende Standardaufträge und gute Auslastung. | Modell |
| Ruestkosten_Index | 2 | Index 1 bis 10 | Modellannahme | Geringe relative Rüstbelastung durch gebündelte wiederkehrende Aufträge. | Modell |
| Hauptkunde_Anteil_Pct | 14 | % Variantenumsatz | Modellannahme | 14 % als plausible Umsatzkonzentration bei 24 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 145.92 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Flaches Versandformat mit regelmäßigen Abrufen und niedriger Rüstbelastung. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K13_0201_310x220x200_B

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 310 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAS15C. | Q13 |
| Breite_mm | 220 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAS15C. | Q13 |
| Hoehe_mm | 200 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAS15C. | Q13 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q13 |
| Wellenart | B | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q13 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q13 |
| Katalogpreis_Referenz | 1.36 | EUR/Stück | Öffentlicher Katalog | RAJA CAS15C. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q13 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 0.82 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q13 |
| Anzahl_Kunden | 48 | Kunden/Jahr | Modellannahme | Dritter Bestseller im flachen Versandsegment mit hoher Kundenbreite. 48 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 10 | pro Jahr | Modellannahme | 10 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 480000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 48 Kunden × 10 Bestellungen je Kunde × 1000 Stück = 480000 Stück im Modelljahr. | Modell |
| Marge_Pct | 30 | % vom Umsatz | Modellannahme | 30 % Deckungsbeitrag als Annahme für wiederkehrende Standardaufträge und gute Auslastung. | Modell |
| Ruestkosten_Index | 2 | Index 1 bis 10 | Modellannahme | Geringe relative Rüstbelastung durch gebündelte wiederkehrende Aufträge. | Modell |
| Hauptkunde_Anteil_Pct | 10 | % Variantenumsatz | Modellannahme | 10 % als plausible Umsatzkonzentration bei 48 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 393.6 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | Dritter Bestseller im flachen Versandsegment mit hoher Kundenbreite. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K14_0201_310x220x200_BC

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 310 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAD05E. | Q14 |
| Breite_mm | 220 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAD05E. | Q14 |
| Hoehe_mm | 200 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAD05E. | Q14 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q14 |
| Wellenart | BC | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q14 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q14 |
| Katalogpreis_Referenz | 1.92 | EUR/Stück | Öffentlicher Katalog | RAJA CAD05E. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q14 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 1.15 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q14 |
| Anzahl_Kunden | 10 | Kunden/Jahr | Modellannahme | BC-Alternative zu K13 für Kunden mit erhöhtem Schutzbedarf. 10 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 6 | pro Jahr | Modellannahme | 6 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 60000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 10 Kunden × 6 Bestellungen je Kunde × 1000 Stück = 60000 Stück im Modelljahr. | Modell |
| Marge_Pct | 23 | % vom Umsatz | Modellannahme | 23 % Deckungsbeitrag als Annahme für den jeweiligen Mengenmix und Preisdruck. Kein veröffentlichter RAJA-Kostenwert. | Modell |
| Ruestkosten_Index | 4 | Index 1 bis 10 | Modellannahme | Mittlere Rüstbelastung durch kleinere Lose und zusätzliche Formatwechsel. | Modell |
| Hauptkunde_Anteil_Pct | 25 | % Variantenumsatz | Modellannahme | 25 % als plausible Umsatzkonzentration bei 10 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 69 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Standard | Kategorie | Modellannahme | BC-Alternative zu K13 für Kunden mit erhöhtem Schutzbedarf. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K15_0201_310x220x250_B

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 310 | mm | Öffentlicher Katalog | Innenlänge laut RAJA CAS15B. | Q15 |
| Breite_mm | 220 | mm | Öffentlicher Katalog | Innenbreite laut RAJA CAS15B. | Q15 |
| Hoehe_mm | 250 | mm | Öffentlicher Katalog | Innenhöhe laut RAJA CAS15B. | Q15 |
| FEFCO_Typ | 0201 | Code | Öffentlicher Katalog | FEFCO 0201 laut RAJA-Produktseite derselben Artikelnummer. | Q15 |
| Wellenart | B | Code | Öffentlicher Katalog | Exakte Wellenart laut RAJA-Produktseite derselben Artikelnummer. | Q15 |
| Druck | ohne | Ausführung | Standardausführung als Annahme | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Q15 |
| Katalogpreis_Referenz | 1.49 | EUR/Stück | Öffentlicher Katalog | RAJA CAS15B. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q15 |
| Sonderfaktor | 1 | Faktor | Modellannahme | Faktor 1 für die unbedruckte Referenzausführung. | Modell |
| Preis_EUR | 0.89 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q15 |
| Anzahl_Kunden | 3 | Kunden/Jahr | Modellannahme | Drei verbliebene Kunden rufen den Auslaufkarton ab. | Modell |
| Bestellungen_pro_Kunde | 2 | pro Jahr | Modellannahme | 2 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 1000 | Stück/Auftrag | Modellannahme | 1000 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 6000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 3 Kunden × 2 Bestellungen je Kunde × 1000 Stück = 6000 Stück im Modelljahr. | Modell |
| Marge_Pct | 10 | % vom Umsatz | Modellannahme | 10 % Deckungsbeitrag bei Restabrufen und geringer Auslastung. | Modell |
| Ruestkosten_Index | 6 | Index 1 bis 10 | Modellannahme | Mittlere Rüstbelastung durch kleinere Lose und zusätzliche Formatwechsel. | Modell |
| Hauptkunde_Anteil_Pct | 65 | % Variantenumsatz | Modellannahme | 65 % als plausible Umsatzkonzentration bei 3 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 5.34 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Auslauf | Kategorie | Modellannahme | Fiktiver Auslauf im Modellunternehmen. Letzte Restabrufe eines alten Kundenprodukts. RAJA führt den Referenzartikel weiter im Katalog. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K16_0201_295x210x55_E

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 295 | mm | Synthetischer Testfall | Fiktive Zukunftsvariante mit E-Welle und einfarbigem Logo. 500 im Modelljahr verkaufte Pilotkartons für Musterhefte. Serienanlauf im Folgejahr. | Modell |
| Breite_mm | 210 | mm | Synthetischer Testfall | Breite für das angenommene Packgut und dessen Einsatz gewählt. | Modell |
| Hoehe_mm | 55 | mm | Synthetischer Testfall | Höhe für das angenommene Packgut einschließlich Einsatz gewählt. | Modell |
| FEFCO_Typ | 0201 | Code | Synthetischer Testfall | Bauart als Faltkarton mit Boden- und Deckelklappen für den Testfall festgelegt. | Modell |
| Wellenart | E | Code | Synthetischer Testfall | Vorgegebene Wellenart des Sonderfalls übernommen. | Modell |
| Druck | 1-farbig | Ausführung | Synthetischer Testfall | Einfarbiges Kundenlogo für die Pilotserie der Musterhefte. | Modell |
| Katalogpreis_Referenz | 1.16 | EUR/Stück | Öffentlicher Katalog | RAJA CAS14. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q16 |
| Sonderfaktor | 1.25 | Faktor | Modellannahme | 25 % Zuschlag für Sonderformat und einfarbigen Druck der Pilotserie. | Modell |
| Preis_EUR | 0.87 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q16 |
| Anzahl_Kunden | 2 | Kunden/Jahr | Modellannahme | Zwei Testkunden erproben die Zukunftsvariante. | Modell |
| Bestellungen_pro_Kunde | 1 | pro Jahr | Modellannahme | Ein Pilotabruf je Testkunde. | Modell |
| Mittlere_Bestellmenge | 250 | Stück/Auftrag | Modellannahme | 250 Stück als durchschnittliche Bestellmenge für diesen Fall. Kunden und Aufträge können um diesen Mittelwert streuen. | Modell |
| Absatz_Stk | 500 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 2 Kunden × 1 Bestellungen je Kunde × 250 Stück = 500 Stück im Modelljahr. | Modell |
| Marge_Pct | 8 | % vom Umsatz | Modellannahme | 8 % Deckungsbeitrag in der Pilotphase wegen Anlaufaufwand. Zukunftsschutz soll diesen Fall erkennbar beeinflussen. | Modell |
| Ruestkosten_Index | 8 | Index 1 bis 10 | Modellannahme | Hohe Rüstbelastung durch Anlauf oder seltene Formatwechsel mit kleinen Losen. | Modell |
| Hauptkunde_Anteil_Pct | 60 | % Variantenumsatz | Modellannahme | 60 % als plausible Umsatzkonzentration bei 2 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 0.435 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Zukunft | Kategorie | Modellannahme | Fiktive Zukunftsvariante mit E-Welle und einfarbigem Logo. 500 im Modelljahr verkaufte Pilotkartons für Musterhefte. Serienanlauf im Folgejahr. | Modell |
| Variantenbildung_Schritt | Druck | Prozessschritt | Modellannahme | Der kundenspezifische Logo-Druck erzeugt die endgültige Pilotvariante. | Modell |

### K17_0201_460x165x110_EB

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 460 | mm | Synthetischer Testfall | Fiktive schmale Sondergröße für Ersatzteilsets. 800 Stück als Kleinserie. Breiterer Standardkarton mit geändertem Einsatz wäre eine Alternative. | Modell |
| Breite_mm | 165 | mm | Synthetischer Testfall | Breite für das angenommene Packgut und dessen Einsatz gewählt. | Modell |
| Hoehe_mm | 110 | mm | Synthetischer Testfall | Höhe für das angenommene Packgut einschließlich Einsatz gewählt. | Modell |
| FEFCO_Typ | 0201 | Code | Synthetischer Testfall | Bauart als Faltkarton mit Boden- und Deckelklappen für den Testfall festgelegt. | Modell |
| Wellenart | EB | Code | Synthetischer Testfall | Vorgegebene Wellenart des Sonderfalls übernommen. | Modell |
| Druck | ohne | Ausführung | Synthetischer Testfall | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Modell |
| Katalogpreis_Referenz | 1.92 | EUR/Stück | Öffentlicher Katalog | RAJA CAD05E. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q17 |
| Sonderfaktor | 1.4 | Faktor | Modellannahme | 40 % Zuschlag für Sonderformat und sehr kleine Fertigungslose. | Modell |
| Preis_EUR | 1.61 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q17 |
| Anzahl_Kunden | 4 | Kunden/Jahr | Modellannahme | Fiktive schmale Sondergröße für Ersatzteilsets. 800 Stück als Kleinserie. Breiterer Standardkarton mit geändertem Einsatz wäre eine Alternative. 4 kaufende Kunden als angenommene Nachfragebreite. | Modell |
| Bestellungen_pro_Kunde | 2 | pro Jahr | Modellannahme | 2 durchschnittliche Bestellungen je Kunde und Jahr passend zur Nachfragehäufigkeit des Falls. | Modell |
| Mittlere_Bestellmenge | 100 | Stück/Auftrag | Modellannahme | 100 Stück je Bestellung bilden sehr kleine Sonderlose ab. | Modell |
| Absatz_Stk | 800 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 4 Kunden × 2 Bestellungen je Kunde × 100 Stück = 800 Stück im Modelljahr. | Modell |
| Marge_Pct | 28 | % vom Umsatz | Modellannahme | 28 % Deckungsbeitrag bei hochpreisigen Ersatzteilsets. Der separate Rüstindex bildet die trotzdem hohe Komplexität ab. | Modell |
| Ruestkosten_Index | 9 | Index 1 bis 10 | Modellannahme | Sehr hohe Rüstbelastung durch kleine Sonderlose. Modularisierung soll als mögliche Empfehlung auftreten. | Modell |
| Hauptkunde_Anteil_Pct | 40 | % Variantenumsatz | Modellannahme | 40 % als plausible Umsatzkonzentration bei 4 Kunden gewählt. Größter Anteil liegt mindestens bei 100 geteilt durch Kundenzahl. | Modell |
| Umsatz_TEUR | 1.288 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Sonderlocke | Kategorie | Modellannahme | Fiktive schmale Sondergröße für Ersatzteilsets. 800 Stück als Kleinserie. Breiterer Standardkarton mit geändertem Einsatz wäre eine Alternative. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |

### K18_0201_345x265x185_BC

| Feld | Wert | Einheit | Herkunft | Begründung | Quelle |
| --- | --- | --- | --- | --- | --- |
| Laenge_mm | 345 | mm | Synthetischer Testfall | Fiktive Sondergröße für ein schweres Antriebsmodul eines einzigen Großkunden. Vorgegebener Schaumstoffeinsatz erfordert das Innenmaß und BC-Welle. Hohe Abrufe und ausgehandelter niedriger Deckungsbeitrag. | Modell |
| Breite_mm | 265 | mm | Synthetischer Testfall | Breite für das angenommene Packgut und dessen Einsatz gewählt. | Modell |
| Hoehe_mm | 185 | mm | Synthetischer Testfall | Höhe für das angenommene Packgut einschließlich Einsatz gewählt. | Modell |
| FEFCO_Typ | 0201 | Code | Synthetischer Testfall | Bauart als Faltkarton mit Boden- und Deckelklappen für den Testfall festgelegt. | Modell |
| Wellenart | BC | Code | Synthetischer Testfall | Vorgegebene Wellenart des Sonderfalls übernommen. | Modell |
| Druck | ohne | Ausführung | Synthetischer Testfall | Unbedruckte Grundausführung für den Vergleich ausgewählt. Individuelle Druckoptionen sind zusätzliche Ausführungen. | Modell |
| Katalogpreis_Referenz | 2.2 | EUR/Stück | Öffentlicher Katalog | RAJA CAD04D. Preisstaffel ab 200 Stück aus RAJA Deutschland September 2026. Bei Sondermaßen dient der Artikel nur als Preisanker. | Q18 |
| Sonderfaktor | 1.15 | Faktor | Modellannahme | 15 % Zuschlag für kundenspezifisches Format bei hohen Abrufmengen. | Modell |
| Preis_EUR | 1.52 (berechnet) | EUR/Stück | Abgeleitete Annahme | Katalogpreis × Herstellerpreis-Faktor in Annahmen!C6 × Sonderfaktor. Das Ergebnis wird auf zwei Nachkommastellen gerundet. | Q18 |
| Anzahl_Kunden | 1 | Kunden/Jahr | Modellannahme | Genau ein Großkunde kauft diese Sondergröße. | Modell |
| Bestellungen_pro_Kunde | 10 | pro Jahr | Modellannahme | Zehn geplante Abrufe des einen Großkunden im Modelljahr. | Modell |
| Mittlere_Bestellmenge | 28000 | Stück/Auftrag | Modellannahme | 28.000 Stück je Abruf aufgrund des hohen Jahresbedarfs des Großkunden. | Modell |
| Absatz_Stk | 280000 (berechnet) | Stück/Jahr | Abgeleitete Annahme | 1 Kunden × 10 Bestellungen je Kunde × 28000 Stück = 280000 Stück im Modelljahr. | Modell |
| Marge_Pct | 12 | % vom Umsatz | Modellannahme | 12 % Deckungsbeitrag wegen ausgehandeltem Großkundenpreis. Test auf Zielkonflikt zwischen Umsatz und Mindestmarge. | Modell |
| Ruestkosten_Index | 6 | Index 1 bis 10 | Modellannahme | Mittlere Rüstbelastung durch die gesonderte Formateinstellung und zusätzliche Maßprüfungen für den kundenspezifischen Einsatz. | Modell |
| Hauptkunde_Anteil_Pct | 100 | % Variantenumsatz | Modellannahme | 100 % da genau ein Kunde die Variante abnimmt. | Modell |
| Umsatz_TEUR | 425.6 (berechnet) | Tsd. EUR/Jahr | Berechnung | Absatz_Stk × gerundeter Herstellerpreis_EUR / 1000. Einheitliche Berechnung in Varianten!B. | Modell |
| Status | Sonderlocke | Kategorie | Modellannahme | Fiktive Sondergröße für ein schweres Antriebsmodul eines einzigen Großkunden. Vorgegebener Schaumstoffeinsatz erfordert das Innenmaß und BC-Welle. Hohe Abrufe und ausgehandelter niedriger Deckungsbeitrag. | Modell |
| Variantenbildung_Schritt | Zuschnitt | Prozessschritt | Modellannahme | Das exakte Format entsteht beim Zuschnitt aus der vorgegebenen Wellpappenqualität. | Modell |
