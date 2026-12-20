# Gesamtreview Branch `redesign` gegen `main` (2026-12-20)

Sechs unabhängige Prüfungen (Architektur, Entwicklung, Sicherheit, Performance, QA, Anforderungen), danach konsolidiert: Befunde
nachgeprüft, Doppeltes zusammengelegt, Unbelegtes entfernt. Geprüft wurden `git diff main` und alle neuen Dateien (54 geänderte,
22 neue Dateien). Geändert wurde dabei nichts.

## Gesamtbild

- Bau ohne Warnung, `make pruefen` mit Chromium: 0 Fehler, 0 Warnungen. Gegenüber `main` fehlt keine Seite und kein interner Link.
- Alles, was in `doku/redesign.md` als umgesetzt markiert ist, stimmt im Code; Verworfenes ist vollständig entfernt.
- Keine ausnutzbare Sicherheitslücke (URL-Parameter, Suche, `localStorage`, iCal, Manifest geprüft). Keine persönlichen Daten in
  Doku, Werkzeugen oder Vorlagen.
- Deutlich schneller als `main`: Startseite 260 statt 1138 KB übertragen, kein Aufblitzen beim Dunkelmodus, CLS praktisch 0,
  `make pruefen` rund 6 s.

## Fehler

| # | Schwere | Wo | Problem | Lösung |
|---|---|---|---|---|
| F1 | Medium | `layouts/shortcodes/mail.html:11` | Die eigene Fehlermeldung bei unbekanntem `an=` bricht selbst ab: `collections.Keys` gibt es in Hugo 0.172 nicht (nachgeprüft). Das Orgateam sieht eine unverständliche Template-Meldung. | Schlüssel per `range` sammeln. |
| F2 | Medium | `layouts/shortcodes/karte.html:14`, `assets/css/site.css` (`.knopf`) | Knopf „Karte hier anzeigen“ hat `hidden`, `.knopf { display: inline-block }` hebt das auf: ohne JavaScript sichtbar, aber wirkungslos. | Globale Regel `[hidden] { display: none !important; }`, Einzelregeln entfallen. |
| F3 | Medium | `werkzeug/pruefen.py` (Formate), `shortcodes/formate.html`, `formate-mit-ticket.html` | `ticket:` wird nicht geprüft. `ticket: true` (ohne Anführungszeichen) zeigt „Ticket: true“, und das Format fällt still aus der Ticketregel auf CfP und Anmeldung. | Nur `"ja"`/`"nein"` zulassen, sonst Fehler mit Hinweis. |
| F4 | Medium | `werkzeug/pruefen.py:897` | Hugo-Fehler werden auf die ersten 300 Zeichen gekürzt; bei verschachtelten Vorlagen steht die Ursache am Ende und fehlt. | Ende der Meldung zeigen bzw. Teil nach dem letzten `": "`. |
| F5 | Medium | `content/rahmenprogramm/exkursionen.md:21`, `content/anmeldung/bildungszeit.md:76`; Regel `pruefe_mail` | Orga-Adresse steht fest im Text (Grundsatz „einmal definieren“); die Prüfung sucht nur `mailto:`. AGB und Datenschutz ebenso, dort ggf. bewusst fest (Rechtstext). | Auf `{{< mail an="orga" >}}` umstellen, Regel auf Adressen aus `kontakt:` erweitern. |
| F6 | Low | `assets/css/site.css:351` | Kommentar „Namen nicht trennen …“ hängt an `.farbwahl[hidden]`, gehört zu `.fuss__traeger`. | Kommentar zurückverschieben. |
| F7 | Low | `werkzeug/pruefen.py` (Termine), `shortcodes/rahmenprogramm.html:8` | Uhrzeit ohne führende Null (`9:30`) wird angenommen, sortiert aber als Text nach `18:30`. | Form `HH:MM` verlangen. |
| F8 | Low | `layouts/_default/baseof.html:13`, `layouts/partials/kopf.html:30` | `cfp_start`/`cfp_ende` nur als Monat: CfP gilt nie als offen, Menüpunkt und Weg „Vortragen“ fehlen still, `zeitraum` wertet denselben Monat aber aus. | Warnung, dass diese Fristen einen Tag brauchen. |
| F9 | Low | `werkzeug/pruefen.py` (Termine) | `termine:` als Einzelwert ohne Liste: Prüfung wandelt still um, Hugo bricht ab (schon auf `main`). | Liste verlangen. |
| F10 | Low | `layouts/partials/rahmenprogramm-ics.html:43–49` | Faltung nach 24 Zeichen auch bei kurzen Zeilen; `range seq 200` kürzt Texte über 4800 Zeichen still (derzeit max. 523). Doppelte UID wird der Vorlage statt den Daten zugeschrieben. | Nach Bytes falten, Grenze aus Länge; UID-Meldung auf `data/rahmenprogramm.yaml`. |
| F11 | Low | Doku | Veraltet: `CLAUDE.md:42` (Handy-Kopfzeile „nicht mitlaufend, mit Ort“), `doku/redesign.md:38` und `redesign-grundlagen.md:34` („Menü in allen Phasen gleich“ gegen `nur_cfp`), `doku/informationsarchitektur.md:64` (CfP unter Programm), `2027/OFFENE-FRAGEN.md:63` (Knopf „Menü“), `redesign.md:54` (Dunkelmodus offen), `redesign.md:59` (`links.mail` statt `kontakt.orga`), `redesign.md:7` (Datum). | Angleichen. |

## Zu entscheiden

| # | Wo | Frage |
|---|---|---|
| E1 | `doku/redesign.md:7` | Vor dem Merge nach `main` die Entscheidungen als ADRs festhalten (u. a. CfP-Menüpunkt löst 0020 teilweise ab, mitlaufende Kopfzeile ergänzt 0029, „einmal definieren“ ergänzt 0016, Dunkelmodus, Kalender, Manifest). Für den Commit im Branch nicht nötig. |
| E2 | `data/konferenz.yaml` (`nur_cfp`), `content/callforpapers.md` | Nach `cfp_ende` verschwinden Menüpunkt und Weg „Vortragen“; Community-Voting (2.–15.11.) und Academic-Track-Fristen (bis 21.12.) sind dann kaum zu finden. Menüpunkt länger zeigen (z. B. bis `voting_ende` oder eigene Frist)? |
| E3 | `content/datenschutz.md`; `FREMDE_HOSTS` in `werkzeug/pruefen.py` | Datenschutzerklärung nennt uMap, pretalx-Widget, `files.fossgis.de` und die Speicherung der Farbwahl im Browser nicht (Rechtstext, Orgateam). Optional prüft `make pruefen`, dass jeder Host aus `FREMDE_HOSTS` dort steht. |
| E4 | `2027/AUFGABEN.md`, `werkzeug/pruefen.py` (pretalx-Abgleich) | Für 2027 läuft live noch die PHP-Seite; ein aus Hugo erzeugter CfP-Text verlinkt Hugo-Anker. Abgleich und `make pretalx-text` erst ab dem ersten Hugo-Jahrgang (2028) oder mit Hinweis? Der Hinweis in `make pruefen` erscheint sonst dauerhaft. |
| E5 | `layouts/partials/kopf.html:19–31` | `?cfp=` und `?heute=` wirken auch auf der veröffentlichten Seite (geteilte Links können einen falschen Stand zeigen; `?phase=` gab es schon). Nur in Vorschau und Beta auswerten? |

## Optimierungen (keine Fehler, später)

- **Architektur:** Fristwerte in einem Partial statt doppelt (`frist-datum.html`, `frist-text.html`; `storno_ende` nur in einem); Datumsbereich in `zeitleiste.html` über Zeichenketten statt wie in `konferenz.html` über Datumswerte; Terminliste des Rahmenprogramms einmal berechnen statt in `rahmenprogramm.html` und `rahmenprogramm-ics.html`; `links.einreichen` ableiten statt `…pretalx }}cfp` viermal; „Vorträge, Workshops und Lightning Talks“ in `wege.html` fest aufgezählt; `pretalx_text.py` hängt an CSS-Klassennamen (Kommentar oder `data-`-Attribute); Sonderfall Sponsoren in `unterseiten.html` fest im Code; `pruefen.py` (1300 Zeilen) nach Themen aufteilen, `formate.yaml` per Schema prüfen.
- **Inhalt „einmal definieren“ (schon auf `main`):** „audiMAX Heidelberg“ in `callforpapers.md:7`, Telefonnummer doppelt, „10 Stunden“ dreimal.
- **Doku Orgateam:** `doku/betrieb.md` (neues Jahr) nennt `data/formate.yaml` nicht; in `REFERENZ.md` je ein Absatz zur Kalenderdatei (`zeitangabe` „19–22 Uhr“ bestimmt das Ende) und zu Logos im Dunkelmodus (PNG/SVG statt JPEG).
- **Performance:** Unverkleinerte Bilder werden zusätzlich unter `/static/…` veröffentlicht (10 Dateien, 613 KB Deployment, zwei Adressen für das Startfoto); Inline-Scripts außer dem im `<head>` als eine Datei; `platin.html` und weitere per `partialCached`; Logo-Varianten als WebP.
- **Tests:** Browser-Messung nur in der heutigen Phase; zusätzlich Startseite mit `?phase=woche|nach` und `?cfp=offen` (ohne Funde nachgeholt); Manifest selbst prüfen.
- **Dunkelmodus:** ohne JavaScript immer hell; `theme-color` für dunkel fehlt.
- **Härtung:** `karte` nur mit `https://`-Adresse, iframe mit `referrerpolicy="no-referrer"`; `next` der pretalx-API nur auf demselben Host folgen; Regel gegen `<script>`/`on…=` in `content/`.
- **Aufräumen:** `pretalx_text.py` (ungenutzter Parameter `einzug`, Import mitten in der Funktion, Dateien ohne `with`).

## Widersprüche zwischen den Prüfungen

- Architektur empfahl REQUEST CHANGES wegen fehlender ADRs, die übrigen APPROVE WITH COMMENTS. Die ADRs werden nach der Projektregel erst beim Merge nach `main` angelegt (E1); für den Commit im Branch sind sie kein Hindernis, für den Merge schon.
- Feste Orga-Adresse: Architektur Medium, Anforderungen Low. Eingestuft als Medium, weil „einmal definieren“ ausdrücklich oberstes Ziel ist und die Prüfung die Lücke nicht meldet.

## Empfehlung

**REQUEST CHANGES** für den Merge nach `main`: F1–F5 beheben (klein), F6–F11 mitnehmen, E1–E5 entscheiden.
Für den Commit im Branch `redesign` spricht nach Behebung von F1–F6 nichts dagegen.

## Umsetzung (2026-12-20)

F1–F11 behoben. E5 umgesetzt: Testparameter und Test-Umschalter nur lokal und in der Beta (`layouts/partials/testmodus.html`), nachgewiesen durch die Regel `testmodus` in `make pruefen` (Bau wie die echte Website). Bei F2 wurde der Menüknopf, der sich auf das Überschreiben von `hidden` verließ, auf CSS umgestellt. E4 erledigt ohne Änderung: Der Branch entwickelt den Nachfolger der bisherigen Website; Anleitung und Abgleich gelten für den Betrieb mit Hugo, der Hinweis in `make pruefen` ist bis dahin erwartet. E2 entschieden ohne Änderung: Der Menüpunkt „Call for Participation“ erscheint genau von `cfp_start` bis `cfp_ende`, wie angegeben (Nutzerentscheidung). E1 (ADRs beim Merge) offen. E3 verschoben (2026-12-20): Rechtstext, Entscheidung bei Orgateam oder Vorstand; steht in `2027/OFFENE-FRAGEN.md`, ergänzt um die gespeicherte Farbwahl.
