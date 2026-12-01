# Öffentliche Referenzquellen

Hier steht jede öffentliche Quelle, aus der Werte in unsere Datensätze übernommen werden, mit Adresse und Abrufdatum.

| Nr. | Quelle | Adresse | Abgerufen | Was wir daraus verwenden | Hinweise |
| --- | --- | --- | --- | --- | --- |
| Q1 | RAJA (Rajapack) Hauptkatalog Deutschland, Ausgabe September 2026, Seite 46 und Nachbarseiten: Wellpapp-Faltkartons | https://interactive.rajapack.de/Raja-General/46-Rajapack-DE-GENERAL-Septembre-2026.html#/page/46 | 12.11.2026 (Jonas Flütebonies) | Artikelnummer, Innenmaße (L × B × H), ein- oder zweiwellig | Rajapack ist ein Händler. Die Katalogpreise sind Listenpreise für kleine Mengen und keine Herstellerpreise. |

## Regeln

- Aus der Quelle stammen nur Produktmerkmale (Maße, Ausführung). Absatz, Umsatz, Marge, Kundenzahl und Rüstaufwand sind erfunden und bleiben SYNTHETIC.
- Die Artikelnummer steht im Datensatz im Feld `Referenz_Artikelnr`.
- Annahmen bei der Übernahme (zum Beispiel einwellig = B-Welle, zweiwellig = BC-Welle, Umrechnung vom Listenpreis auf einen Herstellerpreis) werden hier ergänzt, sobald sie festgelegt sind.
- Unser fiktives Unternehmen ist nicht Rajapack und wird nicht so genannt.


## Kartonagen-Daten (Jonas, Stand 01.12.2026, Vorlage v0.4)

Die Quellen der 18 Varianten (RAJA-Katalog DE 09/2026 und RAJA-Produktseiten CH, Abruf 30.11.2026) stehen vollständig in `data/kartonagen/QUELLEN_KARTONAGEN.md`. Diese Datei wird aus dem Blatt „Annahmen“ der Vorlage `data/eingang/VARIANTEN_VORLAGE_v0.4.xlsx` erzeugt.
