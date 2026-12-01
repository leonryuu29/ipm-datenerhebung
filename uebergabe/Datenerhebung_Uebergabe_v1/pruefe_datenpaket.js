/*
 * Konsistenzprüfung für ein Datenpaket (JSON) – JavaScript-Fassung von pruefe_json.py.
 * Teilprojekt Daten, IPM Gruppe 6. Gleiche Regeln wie die Python-Fassung, ohne Bibliotheken.
 *
 * Im Browser (ohne Build-Schritt):
 *   <script src="pruefe_datenpaket.js"></script>
 *   const schema = await (await fetch("datenpaket_v1.schema.json")).json();
 *   const ergebnis = Datenpruefung.pruefe(daten, schema);
 *   // { ok: true/false, fehler: [...], hinweise: [...] }
 *
 * In Node (Kommandozeile):
 *   node pruefe_datenpaket.js datenpaket.json      -> Exit-Code 0 = bestanden, 1 = Fehler
 *
 * Unterstützt genau die JSON-Schema-Schlüssel, die datenpaket_v1.schema.json verwendet:
 * type, properties, required, additionalProperties (false), items, minItems, enum, const,
 * pattern, minimum, maximum, minLength, format "date".
 */
(function (global) {
    "use strict";

    var UMSATZ_TOLERANZ_REL = 0.02;
    var UMSATZ_TOLERANZ_ABS = 0.1;   // Tsd. EUR
    var AUFTRAG_TOLERANZ_REL = 0.02; // Summe Aufträge vs. Absatz_Stk
    var ANTEIL_TOLERANZ_PP = 2.0;    // Prozentpunkte beim Hauptkunden-Anteil

    function istZahl(x) { return typeof x === "number" && isFinite(x); }
    function istObjekt(x) { return x !== null && typeof x === "object" && !Array.isArray(x); }
    function text(x) { return JSON.stringify(x); }

    function passtTyp(wert, typ) {
        switch (typ) {
            case "object": return istObjekt(wert);
            case "array": return Array.isArray(wert);
            case "string": return typeof wert === "string";
            case "boolean": return typeof wert === "boolean";
            case "number": return istZahl(wert);
            case "integer": return istZahl(wert) && Math.floor(wert) === wert;
            default: return true;
        }
    }

    function gleich(a, b) { return text(a) === text(b); }

    function istDatum(s) {
        var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
        if (!m) return false;
        var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
        return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
    }

    // Gibt eine Liste {pfad: [...], meldung} zurück
    function validiere(wert, schema, pfad, aus) {
        if (schema.type !== undefined && !passtTyp(wert, schema.type)) {
            aus.push({ pfad: pfad, meldung: text(wert) + " ist nicht vom Typ " + text(schema.type) });
        }
        if (schema.const !== undefined && !gleich(wert, schema.const)) {
            aus.push({ pfad: pfad, meldung: text(schema.const) + " erwartet, gefunden " + text(wert) });
        }
        if (schema.enum !== undefined && !schema.enum.some(function (e) { return gleich(e, wert); })) {
            aus.push({ pfad: pfad, meldung: text(wert) + " ist nicht erlaubt, erlaubt: " + schema.enum.map(text).join(", ") });
        }
        if (typeof wert === "string") {
            if (schema.minLength !== undefined && Array.from(wert).length < schema.minLength) {
                aus.push({ pfad: pfad, meldung: text(wert) + " ist zu kurz" });
            }
            if (schema.pattern !== undefined && !new RegExp(schema.pattern).test(wert)) {
                aus.push({ pfad: pfad, meldung: text(wert) + " passt nicht zum Muster " + text(schema.pattern) });
            }
            if (schema.format === "date" && !istDatum(wert)) {
                aus.push({ pfad: pfad, meldung: text(wert) + " ist kein Datum (JJJJ-MM-TT)" });
            }
        }
        if (istZahl(wert)) {
            if (schema.minimum !== undefined && wert < schema.minimum) {
                aus.push({ pfad: pfad, meldung: wert + " ist kleiner als das Minimum " + schema.minimum });
            }
            if (schema.maximum !== undefined && wert > schema.maximum) {
                aus.push({ pfad: pfad, meldung: wert + " ist größer als das Maximum " + schema.maximum });
            }
        }
        if (Array.isArray(wert)) {
            if (schema.minItems !== undefined && wert.length < schema.minItems) {
                aus.push({ pfad: pfad, meldung: "mindestens " + schema.minItems + " Zeile(n) nötig" });
            }
            if (schema.items) {
                wert.forEach(function (w, i) { validiere(w, schema.items, pfad.concat([i]), aus); });
            }
        }
        if (istObjekt(wert)) {
            var props = schema.properties || {};
            (schema.required || []).forEach(function (r) {
                if (!(r in wert)) aus.push({ pfad: pfad, meldung: text(r) + " ist ein Pflichtfeld" });
            });
            if (schema.additionalProperties === false) {
                var fremd = Object.keys(wert).filter(function (k) { return !(k in props); });
                if (fremd.length) aus.push({ pfad: pfad, meldung: "nicht erlaubte Felder: " + fremd.map(text).join(", ") });
            }
            Object.keys(props).forEach(function (k) {
                if (k in wert) validiere(wert[k], props[k], pfad.concat([k]), aus);
            });
        }
        return aus;
    }

    function ort(pfad, daten) {
        if (!pfad.length) return "Datei";
        var block = pfad[0];
        if (pfad.length > 1 && typeof pfad[1] === "number") {
            var s = block + ", Zeile " + (pfad[1] + 1);
            var zeile = Array.isArray(daten[block]) ? daten[block][pfad[1]] : null;
            if (istObjekt(zeile) && typeof zeile.Variante === "string") s += " (" + zeile.Variante + ")";
            if (pfad.length > 2) s += ", Feld " + pfad[2];
            return s;
        }
        return block + (pfad.length > 1 ? ", Feld " + pfad[1] : "");
    }

    function ids(zeilen, feld) {
        return Array.isArray(zeilen) ? zeilen.filter(istObjekt).map(function (z) { return z[feld]; }) : [];
    }

    function pruefe(daten, schema) {
        var fehler = [], hinweise = [];
        if (typeof daten === "string") {
            try { daten = JSON.parse(daten); } catch (e) {
                return { ok: false, fehler: ["Keine gültige JSON-Datei: " + e.message], hinweise: [] };
            }
        }

        // 1. Schema
        validiere(daten, schema, [], []).sort(function (a, b) {
            return a.pfad.map(String).join("\u0000") < b.pfad.map(String).join("\u0000") ? -1 : 1;
        }).forEach(function (e) {
            fehler.push(ort(e.pfad, istObjekt(daten) ? daten : {}) + ": " + e.meldung);
        });
        if (!istObjekt(daten)) return { ok: false, fehler: fehler, hinweise: hinweise };

        // 2. Eindeutige Kennungen
        [["varianten", "Variante"], ["kunden", "Kunde_ID"], ["kosten", "Variante"], ["auftraege", "Auftrag_ID"]].forEach(function (bf) {
            var werte = ids(daten[bf[0]], bf[1]), zaehl = {};
            werte.forEach(function (w) { if (w !== undefined && w !== null) zaehl[w] = (zaehl[w] || 0) + 1; });
            Object.keys(zaehl).sort().forEach(function (w) {
                if (zaehl[w] > 1) fehler.push(bf[0] + ": " + bf[1] + " " + w + " kommt " + zaehl[w] + "-mal vor, muss eindeutig sein.");
            });
        });

        // 3. Verweise zwischen den Blöcken
        var varianten = new Set(ids(daten.varianten, "Variante"));
        var kunden = new Set(ids(daten.kunden, "Kunde_ID"));
        ["kosten", "stueckliste", "arbeitsplan", "auftraege"].forEach(function (block) {
            (daten[block] || []).forEach(function (z, i) {
                if (istObjekt(z) && z.Variante !== undefined && z.Variante !== null && !varianten.has(z.Variante)) {
                    fehler.push(block + ", Zeile " + (i + 1) + ": Variante " + z.Variante + " gibt es im Block varianten nicht.");
                }
            });
        });
        ["auftraege", "kundenanforderungen"].forEach(function (block) {
            (daten[block] || []).forEach(function (z, i) {
                if (istObjekt(z) && z.Kunde_ID !== undefined && z.Kunde_ID !== null && !kunden.has(z.Kunde_ID)) {
                    fehler.push(block + ", Zeile " + (i + 1) + ": Kunde " + z.Kunde_ID + " gibt es im Block kunden nicht.");
                }
            });
        });

        // 4. Fachliche Hinweise
        var mitKosten = new Set(ids(daten.kosten, "Variante"));
        var ohne = Array.from(varianten).filter(function (v) { return !mitKosten.has(v); }).map(String).sort();
        if (ohne.length) hinweise.push("Varianten ohne Zeile im Block kosten: " + ohne.join(", ") + ".");
        (daten.varianten || []).forEach(function (v, i) {
            if (!istObjekt(v)) return;
            var u = v.Umsatz_TEUR, a = v.Absatz_Stk, p = v.Preis_EUR;
            if (istZahl(u) && istZahl(a) && istZahl(p)) {
                var erwartet = a * p / 1000;
                if (Math.abs(erwartet - u) > Math.max(UMSATZ_TOLERANZ_ABS, UMSATZ_TOLERANZ_REL * u)) {
                    hinweise.push("varianten, Zeile " + (i + 1) + " (" + v.Variante + "): Umsatz_TEUR = " + u +
                        ", aber Absatz × Preis / 1000 = " + erwartet.toFixed(1) + ".");
                }
            }
            if (v.Anzahl_Kunden === 1 && v.Hauptkunde_Anteil_Pct !== undefined && v.Hauptkunde_Anteil_Pct !== null && v.Hauptkunde_Anteil_Pct !== 100) {
                hinweise.push("varianten, Zeile " + (i + 1) + " (" + v.Variante + "): nur ein Kunde, aber Hauptkunde_Anteil_Pct = " + v.Hauptkunde_Anteil_Pct + ".");
            }
        });
        var bildend = {};
        (daten.arbeitsplan || []).forEach(function (z) {
            if (istObjekt(z) && z.Variantenbildend === true) bildend[z.Variante] = (bildend[z.Variante] || 0) + 1;
        });
        Object.keys(bildend).sort().forEach(function (vid) {
            if (bildend[vid] > 1) hinweise.push("arbeitsplan: Variante " + vid + " hat " + bildend[vid] + " variantenbildende Schritte, erwartet ist einer.");
        });

        var menge = {}, jeKunde = {};
        (daten.auftraege || []).forEach(function (z) {
            if (istObjekt(z) && istZahl(z.Menge_Stk)) {
                menge[z.Variante] = (menge[z.Variante] || 0) + z.Menge_Stk;
                jeKunde[z.Variante] = jeKunde[z.Variante] || {};
                jeKunde[z.Variante][z.Kunde_ID] = (jeKunde[z.Variante][z.Kunde_ID] || 0) + z.Menge_Stk;
            }
        });
        (daten.varianten || []).forEach(function (v) {
            if (!istObjekt(v) || !(v.Variante in menge)) return;
            var vid = v.Variante, summe = menge[vid], absatz = v.Absatz_Stk;
            if (istZahl(absatz) && absatz > 0 && Math.abs(summe - absatz) > AUFTRAG_TOLERANZ_REL * absatz) {
                hinweise.push("auftraege: Summe Menge_Stk für " + vid + " = " + summe + ", aber Absatz_Stk = " + absatz + ".");
            }
            var kundenN = Object.keys(jeKunde[vid]).length;
            if (istZahl(v.Anzahl_Kunden) && Math.floor(v.Anzahl_Kunden) === v.Anzahl_Kunden && kundenN !== v.Anzahl_Kunden) {
                hinweise.push("auftraege: " + vid + " hat Aufträge von " + kundenN + " Kunden, aber Anzahl_Kunden = " + v.Anzahl_Kunden + ".");
            }
            var anteil = v.Hauptkunde_Anteil_Pct;
            if (istZahl(anteil) && summe > 0) {
                var werte = Object.keys(jeKunde[vid]).map(function (k) { return jeKunde[vid][k]; });
                var groesster = Math.max.apply(null, werte) / summe * 100;
                if (Math.abs(groesster - anteil) > ANTEIL_TOLERANZ_PP) {
                    hinweise.push("auftraege: größter Kunde von " + vid + " hat " + groesster.toFixed(1) + " %, aber Hauptkunde_Anteil_Pct = " + anteil + ".");
                }
            }
        });
        if (istObjekt(daten.meta) && daten.meta.kennzeichnung === "SYNTHETIC") {
            hinweise.push("meta: Daten sind als SYNTHETIC (erfunden) gekennzeichnet.");
        }
        return { ok: fehler.length === 0, fehler: fehler, hinweise: hinweise };
    }

    var api = { pruefe: pruefe };
    if (typeof module !== "undefined" && module.exports) module.exports = api;
    global.Datenpruefung = api;

    // Kommandozeile (nur Node)
    if (typeof require !== "undefined" && typeof module !== "undefined" && require.main === module) {
        var fs = require("fs"), path = require("path");
        var datei = process.argv[2];
        if (!datei) { console.log("Aufruf: node pruefe_datenpaket.js <datenpaket.json>"); process.exit(2); }
        var orte = [__dirname, path.join(__dirname, "..", "schema")];
        var namen = ["datenpaket_v1.schema.json", "datenpaket_v1.0.schema.json"];
        var schemaPfad = null;
        orte.forEach(function (o) { namen.forEach(function (n) { if (!schemaPfad && fs.existsSync(path.join(o, n))) schemaPfad = path.join(o, n); }); });
        if (!schemaPfad) { console.log("Schema-Datei datenpaket_v1.schema.json nicht gefunden."); process.exit(2); }
        var inhalt;
        try { inhalt = fs.readFileSync(datei, "utf8"); } catch (e) { console.log("NICHT BESTANDEN – Datei nicht gefunden: " + datei); process.exit(1); }
        var erg = pruefe(inhalt, JSON.parse(fs.readFileSync(schemaPfad, "utf8")));
        if (erg.ok) console.log("OK – " + datei + " besteht die Prüfung.");
        else {
            console.log("NICHT BESTANDEN – " + erg.fehler.length + " Fehler in " + datei + ":");
            erg.fehler.forEach(function (f) { console.log("  FEHLER   " + f); });
        }
        erg.hinweise.forEach(function (h) { console.log("  Hinweis  " + h); });
        process.exit(erg.ok ? 0 : 1);
    }
})(typeof window !== "undefined" ? window : globalThis);
