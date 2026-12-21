# 0021: Sofort-Änderungen aus dem Layout-Review

- **Status:** angenommen
- **Datum:** 2026-12-18
- **Ergänzt / löst ab:** ergänzt [0006](0006-zeitabhaengiges-im-browser.md) (Phase schon beim Bau)

## Kontext

Ein Layout-Review des Platzhalter-Layouts (Bericht im Git-Verlauf) fand Punkte, die unabhängig vom künftigen Design stören: unsichtbar entfernte Überschriften, Inhalte, die ohne JavaScript leer bleiben, fehlender Sprunglink, zerrissene Wörter. Alles, was vom Design abhängt, steht in `doku/redesign.md` (abgeschlossen, im Git-Verlauf), Fragen an die Orga in `2027/OFFENE-FRAGEN.md`.

## Möglichkeiten

Nicht einzeln festgehalten; Grundlage sind die Befunde des Reviews im Kontext, jeweils sofort umsetzen oder ins Redesign schieben (siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- **`##` bleibt immer stehen.** Die Vorlage entfernt keine Überschrift mehr still; den Seitentitel nicht als `##` wiederholen.
- **Phase schon beim Bau:** `baseof.html` setzt `data-phase` nach dem Baudatum, das Script korrigiert nur noch (0006). Ohne JavaScript bleibt nichts leer.
- **Sprunglink „Zum Inhalt“** auf jeder Seite, Fußzeile außerhalb von `main`.
- **Fragentitel sind Überschriften** (`h3` in der FAQ, `h4` im Shortcode `frage`) innerhalb von `<summary>`.
- **Wörter nur an Wortgrenzen umbrechen** (`overflow-wrap: break-word`); `anywhere` nur für lange Adressen.
- **Feste Farben nur in `:root`.**
- `make pruefen` wacht darüber: Regeln `gestaltung` (feste Farbe, Umbruch), `ueberschrift` (leere Überschrift), `sprunglink`, `linktext` (Adresse als Linktext, nur Hinweis).

## Folgen

- Seiten sind ohne JavaScript, mit Tastatur und Screenreader besser nutzbar.
- Wer eine Überschrift schreibt, sieht sie auch auf der Seite.
- Die Preistabelle scrollt auf schmalen Handys weiter waagerecht, bis das Redesign sie als Karten zeigt.
