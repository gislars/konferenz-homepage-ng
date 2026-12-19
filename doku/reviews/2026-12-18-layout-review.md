# Layout-Review FOSSGIS-Konferenz 2027 (Hugo, vorläufige Gestaltung)

Stand: 2026-12-18. Geprüft wurden der Quelltext (`2027/layouts/`, `2027/assets/css/site.css`, `data/konferenz.yaml`, `hugo.toml`, ADRs 0001–0018) und die gerenderten Seiten. Dafür lief ein eigener `hugo server` auf Port 1414, inzwischen wieder beendet. Im Browser angesehen bei 1280×800 und 375×812 (Handy-Emulation): Startseite, Programm, Rahmenprogramm, Anmeldung (`?phase=shop`), Standort, Helfen, FAQ, Sponsoren, eine Sponsorenseite. Gemessen wurde per JavaScript im Browser (Positionen, Überschriften, Landmarks). Mit echtem Screenreader und echtem Gerät habe ich nicht getestet. Die Kontrastwerte habe ich für die Hauptfarben von Hand nachgerechnet. Im Repository wurde nichts geändert.

## 1. Kurzfazit

Das technische Fundament ist für ein ehrenamtlich gepflegtes Projekt ungewöhnlich sauber. Es gibt eine klare Typo-Skala über Variablen, keine Webfonts, wenig JavaScript, ausreichende Kontraste, `lang`, Fokusrahmen, einen Live-Status bei der Suche und eine bewusst einfache Pflege. Die größten Schwächen liegen im Seitengerüst, und die überstehen das Redesign: Auf dem Handy beginnt der Inhalt jeder Seite erst nach rund 890 px Seitenleiste. Es gibt keinen Sprunglink, und die Landmarks sind falsch zugeordnet. Die globale Regel `overflow-wrap: anywhere` zerreißt auf dem Handy Wörter mitten im Wort, am auffälligsten in der Preistabelle. Ohne JavaScript fehlen zentrale Teile der Startseite und der Seitenleiste. Auf Desktop mit üblicher Höhe ist „Auf dieser Seite“ in der Seitenleiste nicht sichtbar, und auf dem Handy fehlt es ganz.

## 2. Befunde

Legende: **[bleibt]** = betrifft Struktur/Verhalten, überdauert das Redesign. **[Platzhalter]** = betrifft vor allem die jetzige Optik.

### Kritisch

**K1. Handy: Inhalt beginnt erst nach etwa einer Bildschirmhöhe Seitenleiste** [bleibt]
- Dateien: `layouts/_default/baseof.html:9-10` (Leiste steht im DOM vor `<main>`), `assets/css/site.css:197-203` (unter 900 px wird die Leiste nur gestapelt; Menü, Hinweisbox und Ticketstatus bleiben voll sichtbar).
- Gemessen bei 375×812: `<h1>` der Startseite bei y = 1079, der Anmeldung bei y = 882, der FAQ bei y = 912, der Sponsorenseite bei y = 820. Auf keiner Seite ist beim Laden auch nur die Überschrift zu sehen.
- Warum relevant: Wer über Suchmaschine oder geteilten Link kommt (der Normalfall bei FAQ, Anfahrt, Sponsorenseite), sieht zuerst nur Menü und Hinweise und muss scrollen, bevor klar ist, dass die Seite stimmt. Auf dem Handy ist das der häufigste Besuch während der Konferenzwoche.
- Vorschlag: Auf dem Handy eine kompakte Kopfzeile mit Logo/Name, Datum und Menü-Knopf. Das Menü klappt auf (Disclosure-Button mit `aria-expanded`, ohne JS als `<details>` oder ganz ausgeklappt am Seitenende). Hinweisbox und Ticketstatus kommen unter das `<h1>` oder ans Seitenende. In der DOM-Reihenfolge sollte `<main>` früh stehen.

**K2. Wörter werden mitten im Wort umbrochen („Heidelber|g“, „Ermäßig|t“, „Beitrage|nde“)** [bleibt]
- Datei: `assets/css/site.css:23` (`body { overflow-wrap: anywhere; hyphens: auto; }`).
- Beleg: Preistabelle auf `/anmeldung/` bei 375 px. Spaltenkopf „Vor Ort in Heidelber / g“, Zeilenköpfe „Ermäßig / t“, „Beitrage / nde“, Hinweistext „Schüler:inn / en“, „Studierend / e“. Die Tabelle wird nie breiter als 335 px, deshalb greift `.tabelle-rahmen { overflow-x: auto }` (Zeile 138) gar nicht.
- Ursache: `anywhere` geht, anders als `break-word`, in die Mindestbreite ein. Tabellenspalten und Grid-Spalten schrumpfen deshalb auf einzelne Buchstaben. Ich vermute, dass die Regel eingeführt wurde, damit die Handy-Prüfung „nichts steht über“ grün wird. Belegt habe ich das nicht.
- Warum relevant: Die Preistabelle ist die wichtigste Entscheidungsgrundlage auf der Seite, mit der Geld verdient wird. So zerrissener Text ist schwer zu lesen, besonders für Menschen mit Leseschwäche, und wirkt fehlerhaft.
- Vorschlag: global `overflow-wrap: break-word` (ändert die Mindestbreite nicht), `anywhere` nur gezielt für lange URLs/E-Mails (`.steckbrief dd` hat es schon). Die Preistabelle auf dem Handy als Karten pro Ticket zeigen (Ticketname als Überschrift, darunter „Vor Ort: 385 €“, „Online: 100 €“) oder bewusst horizontal scrollen lassen.

### Wichtig

**W1. Kein Sprunglink, Landmarks falsch zugeordnet** [bleibt]
- Dateien: `layouts/_default/baseof.html:8-13`, `layouts/partials/leiste.html:3` (`<aside class="leiste">`), `layouts/partials/fuss.html` (Fußzeile steckt in `<main>`).
- Gemessene Landmarks: `aside`, `nav (Hauptmenü)`, `main`. Es gibt kein `banner`, und die Fußzeile ist kein `contentinfo`, weil `<footer>` in `<main>` liegt. Einen Link „Zum Inhalt“ gibt es nicht.
- Warum relevant: Tastaturnutzende müssen auf jeder Seite durch Logo, 8 Menüpunkte, Hinweisbox, Ticketknopf, „Auf dieser Seite“ und Platin-Logos tabben, im Schnitt 15–25 Tab-Schritte (WCAG 2.4.1). Screenreader-Nutzende finden das Menü in einem „ergänzenden Bereich“ statt im Seitenkopf, und Impressum/Datenschutz stehen im Hauptinhalt.
- Vorschlag: als erstes Element `<a class="sprung" href="#inhalt">Zum Inhalt</a>`, sichtbar bei Fokus. Die Leiste wird `<header>`. Nur Hinweise und Platin-Logos bleiben ggf. `<aside>`. `<footer>` kommt aus `<main>` heraus. `<main id="inhalt">`.

**W2. Ohne JavaScript fehlen Überschrift und Abschnitte** [bleibt]
- Dateien: `assets/css/site.css:39-45` (`.nur-phase { display:none }`, sichtbar erst mit `html[data-phase]`), gesetzt nur per Script in `layouts/partials/kopf.html:6-19`. Betroffen: `layouts/index.html:10-14` (das `<h2>` „Die Konferenzwoche“ besteht nur aus Phase-Spans und ist ohne JS **leer**), `index.html:21-50` (ganzer Abschnitt „Dabei sein“ fehlt), `leiste.html:131-144` (Ticketstatus und Knopf fehlen), `_default/anmeldung.html:14-16`.
- Warum relevant: Wenn das Script blockiert ist oder fehlschlägt (Firmen-Proxys, Reader-Modi, manche Vorschau-Crawler), sind Startseite und Anmeldung unvollständig, und es gibt eine leere Überschrift (WCAG 1.3.1 / 2.4.6).
- Vorschlag (verträglich mit ADR 0006): Beim Bau die zum Bauzeitpunkt gültige Phase als `data-phase` direkt ins `<html>` schreiben. Das Script korrigiert nur, wenn sich die Phase seitdem geändert hat. Dann gibt es ohne JS den Stand vom letzten Bau statt nichts. Die Überschrift „Die Konferenzwoche“ fest schreiben und nur das Präfix „So war“ phasenabhängig machen.

**W3. „Auf dieser Seite“ auf Desktop unsichtbar, auf dem Handy gar nicht da** [bleibt]
- Dateien: `assets/css/site.css:49` (Leiste `position: sticky; height: 100vh; overflow: auto`), `site.css:198` (`.leiste .toc { display: none }` unter 900 px).
- Gemessen auf `/faq/` bei 1280×800: Die Leiste ist 1459 px hoch bei 800 px Fensterhöhe, die TOC beginnt bei y = 796, also am unteren Rand. Ticketstatus und Platin-Sponsoren sind nur über einen eigenen Scrollbereich in der Leiste erreichbar. Auf dem Handy gibt es auf der 6150 px langen FAQ keine Seitennavigation.
- Warum relevant: Gerade lange Seiten (FAQ, Standort, Helfen, Anmeldung) brauchen die Übersicht. Ein Scrollbereich in einer festen Leiste ist für viele nicht auffindbar, und doppelte Scrollbalken sind auf Laptops verwirrend.
- Vorschlag: Die TOC nicht in die globale Leiste setzen, sondern an den Seitenanfang im Inhalt („Auf dieser Seite“, auf dem Handy als `<details>`). Auf breiten Schirmen kann sie zusätzlich als eigene sticky Spalte rechts stehen. Die globale Leiste wird kurz genug, dass sie nicht scrollen muss: Hinweisbox und Platin-Logos ziehen um.

**W4. Uneinheitliche Gliederung: erstes `##` verschwindet still, außer wenn davor ein HTML-Kommentar steht** [bleibt]
- Datei: `layouts/partials/aufbereiten.html:3-5` (entfernt ein `<h2>` am Textanfang, sobald es `<h3>` gibt), danach `:16-24` (Ebenen-Verschiebung).
- Beleg: Auf Helfen fehlt „Unterstützung der Konferenzorganisation und -umsetzung“ (`content/helfen.md:7`) in der Ausgabe ganz, ebenso „Standort, Infos zu Anreise und Übernachtung“ (`content/standort.md:7`). Auf Rahmenprogramm bleibt „Rahmenprogramm und Social Events“ stehen, nur weil `content/rahmenprogramm/_index.md:7` mit `<!-- … -->` beginnt und der reguläre Ausdruck mit `^\s*<h2` nicht mehr greift. Dort sind `<h2>` und die Tages-`<h3>` dann optisch gleich (beide 24 px mit oranger Linie, `site.css:80/107`), die Hierarchie ist nicht zu erkennen.
- Warum relevant: Die Orga sieht Text in der Datei, der auf der Website nicht erscheint, und das Ergebnis hängt von einer unsichtbaren Kleinigkeit ab. Das ist genau die Art „Gliederung nach Vermutung“, die ADR 0018 abschaffen will.
- Vorschlag: Feste Regel ohne Ausnahmen. `##` ist im Inhalt nicht vorgesehen, `make pruefen` meldet es, und der Titel kommt aus `title`. Oder `##` bleibt immer erhalten. In beiden Fällen bekommen h2 und h3 unterscheidbare Stufen.

**W5. FAQ-/Helfen-Fragen haben keine Überschriften-Semantik** [bleibt]
- Dateien: `layouts/_default/faq.html:15` (`<h3>` wird durch `<summary>` ersetzt), `layouts/shortcodes/frage.html:13`.
- Beleg: Die FAQ hat 55 Fragen, die Überschriftenliste enthält aber nur `h1` und 10 `h2`.
- Warum relevant: Screenreader-Nutzende springen gewöhnlich über Überschriften (Taste H) und finden einzelne Fragen so nicht. Sie müssen alle 55 Summary-Elemente einzeln durchgehen.
- Vorschlag: `<summary><h3 class="frage__titel">…</h3></summary>` (bzw. h2/h3 je nach Kontext). Das ist inzwischen gut unterstützt. Alternativ Überschrift plus Button mit `aria-expanded` (Disclosure-Pattern).

**W6. Sponsorenseite: das für Teilnehmende Wichtige steht ganz unten** [bleibt]
- Datei: `layouts/sponsor/single.html:22-47` (Firmentext zuerst, „Auf der FOSSGIS 2027“ mit Stand, Vorträgen, Jobs danach).
- Gemessen bei 375 px: `<h1>` bei y = 820, „Auf der FOSSGIS 2027“ bei y = 2744 von 5049. Bei 1280 px bei y = 1059, also unterhalb des ersten Bildschirms.
- Warum relevant: Wer auf der Konferenz einen Sponsor sucht, will Stand, Vortrag und Stellen. Für Sponsoren ist genau das der Mehrwert gegenüber ihrer eigenen Website.
- Vorschlag: Den Block „Auf der FOSSGIS“ direkt unter den Profilkopf oder in den Steckbrief setzen. Den langen Firmentext danach, ggf. gekürzt mit „Mehr über …“.

**W7. Bilder werden in Originalgröße ausgeliefert** [bleibt]
- Belege: `static/img/fossgis-logo-2027.png` 2000×2000 (70 KB) für 120 px Anzeige (`site.css:51`), `static/img/fossgisev-ohneverlauf.png` 2000×553 (158 KB), ein Sponsorenlogo in `static/img/s/` 1200×349 (152 KB) für 150–220 px breite Kacheln. Das Startfoto 1417×581 (147 KB) hat kein `srcset`/`sizes`, kein `width`/`height` (`layouts/index.html:4`) und keine `fetchpriority="high"`. Die uMap-Einbettung auf Standort lädt ohne `loading="lazy"`.
- Warum relevant: Auf mobilen Netzen am Konferenzort (volle WLANs) zählt jedes Kilobyte. Das Startfoto ist das größte sichtbare Element beim Laden (LCP) der Startseite.
- Vorschlag: Logos und Fotos über Hugo-Bildverarbeitung (`resources.Get … | Resize`/`Process "webp"`) in 1×/2× der Anzeigegröße ausliefern, mit `width`/`height`. Das ließe sich in `logo-src.html` zentral lösen, ohne dass die Orga etwas anders macht. Iframes mit `loading="lazy"`.

**W8. Einheitliches Öffnen in neuem Tab ohne Hinweis** [bleibt]
- Datei: `layouts/_default/_markup/render-link.html:3` (jeder `http`-Link bekommt `target="_blank"`). Dazu `sponsor/single.html:36,43,51,53,57`, `hinweise.html:15`. Auf einer der Sponsorenseiten sind es 24 solcher Links.
- Warum relevant: Unangekündigte neue Tabs brechen den Zurück-Knopf und verwirren Screenreader- und Handy-Nutzende (WCAG-Technik G201, Bezug 3.2.5).
- Vorschlag: `target="_blank"` weglassen (empfohlen) oder zumindest einen unsichtbaren Zusatz „(öffnet neuen Tab)“ und ein kleines Symbol ausgeben.

**W9. Typo-Skala am unteren Ende zu eng, Angaben in px** [bleibt]
- Datei: `assets/css/site.css:15`. `--text-m` 17 px und `--text-l` 18 px unterscheiden sich um 6 %, `--text-xl` ist 20 px. Eintragstitel (`h4`, 18 px), Preise und Fließtext sind damit praktisch gleich groß und nur durch Fettdruck unterscheidbar. Auf Standort sind `h3` (20 px) und Fließtext kaum gestaffelt.
- Dazu: Alle Größen sind in `px`. Eine im Browser eingestellte größere Grundschrift (Barrierefreiheits-Einstellung, nicht Zoom) wird ignoriert.
- Vorschlag: Skala in `rem` mit erkennbarem Verhältnis (z. B. 1,2: 0,8125 / 0,9375 / 1,0625 / 1,25 / 1,5 / 1,875 / 2,25 rem) und `--text-l` streichen oder deutlich absetzen. Die Rollenliste im Kopfkommentar (`site.css:6-12`) ist gut und sollte beibehalten werden.

### Klein

- **K-1 Startseite, Konferenzwoche nicht bündig** [Platzhalter] – `site.css:86`: `.haupt` bekommt `border-left` + `padding-left`, die Spalten der Haupttage stehen dadurch 15 px weiter rechts als Di und Sa (sichtbar bei 1280 px). Hervorhebung ohne Versatz, z. B. per `box-shadow: inset` oder Hintergrund, oder ein linker Rand bei allen Zeilen.
- **K-2 Linker Leerraum von 90 px und links ausgerichteter Inhalt** [Platzhalter] – `site.css:78`: Der Leerraum ist nur für die Schrittnummern (`site.css:124`) nötig. Auf breiten Bildschirmen bleibt rechts viel Leere. Im Redesign Inhaltsspalte und Rand bewusst festlegen.
- **K-3 Keine eigene 404-Seite, `/sponsor/` führt ins Leere** [bleibt] – `layouts/404.html` fehlt. Sponsorenseiten liegen unter `/sponsor/<name>/`, die Übersicht aber unter `/sponsoren/` (`content/sponsor/_index.md:6`). Wer in der Adresse eine Ebene hochgeht, landet auf Hugos ungestalteter „Page Not Found“. Vorschlag: 404-Seite mit Menü und Suche/Links; `aliases: ["/sponsor/"]` in `_index.md`.
- **K-4 Uneinheitliche Ziele im Sponsorenverzeichnis** [bleibt] – `layouts/partials/sponsorenliste.html:8`, `verzeichnis.html:11`: 15 Kacheln führen auf eine Profilseite, 7 (Veranstalter, Medienpartner) direkt auf fremde Websites, bei gleicher Optik. Externe Ziele kennzeichnen oder für alle eine (kurze) Profilseite.
- **K-5 Ungültiges Markup im Verzeichnis und in der Suche** [bleibt] – `verzeichnis.html:11`: `<figcaption>` steckt in `<a>` und ist damit nicht erstes/letztes Kind von `<figure>`. Einfacher als `<li><a><img alt=""><span>Name</span></a></li>`. `fragen-werkzeug.html:3`: der Löschen-`<button>` liegt in `<label>`; laut HTML darf ein Label nur sein eigenes Steuerelement enthalten. Den Button neben das Label setzen.
- **K-6 Sponsorenstufen kaum unterscheidbar** [teils Platzhalter] – `site.css:71, 91-99`: Die Stufe steht nur als 13-px-Label in Großbuchstaben. Platin und Bronze haben gleich große Logos (die Klasse `gross` gilt für alle Stufen). Sponsoren erwarten, dass man ihre Stufe sieht. Logogröße nach Stufe staffeln, Stufen als echte Überschriften (`h2`/`h3`) statt `<dt>`.
- **K-7 Platin-Sponsoren auf dem Handy ausgeblendet** [bleibt] – `site.css:202`. Sie stehen zwar auf der Startseite, auf Unterseiten aber nicht mehr. Das sollte eine bewusste Entscheidung sein (Sponsoring-Gegenleistung).
- **K-8 Programmseite** [Inhalt/IA] – `content/programm/_index.md:9-15`: `h1` „Programm“ und gleich danach `h2` „Programm FOSSGIS 2027“. Linktexte sind nackte URLs (Screenreader lesen sie Zeichen für Zeichen). Das Zeitplanbild hat nur `alt="Zeitplan Programm"` (`:23`), obwohl es Informationen trägt. Vorschlag: sprechende Linktexte („Fahrplan bei pretalx“), Bildtext mit Kernaussage oder Verweis „Inhalt wie im Fahrplan oben“. Das pretalx-Widget bleibt nach ADR 0013 unverändert; daran rüttelt dieser Punkt nicht.
- **K-9 Suchfeld vor der Einleitung** [bleibt] – `inhalt.html:8-11`, `faq.html:6-7`: Auf Helfen steht „Aufgaben durchsuchen“ über dem Einführungstext, bevor klar ist, worum es geht. Besser direkt über den aufklappbaren Einträgen bzw. nach der Einleitung.
- **K-10 Fest eingetragene Farben trotz Variablen-Regel** [Platzhalter] – `site.css:37` `rgba(0,0,0,.75)`, `site.css:151` `#f4f4f4`. Als Variablen anlegen (z. B. `--surface-alt`, `--overlay`) und prüfen, warum die Regel `gestaltung` das nicht meldet.
- **K-11 Zeitangaben ohne `<time>`** [bleibt] – `index.html:17`, `rahmenprogramm.html:30`, `sponsor/single.html:36`. Mit `<time datetime="2027-03-10T17:30">` werden Termine maschinenlesbar (Kalender, Screenreader, Suchmaschinen).
- **K-12 Fußzeilenlinks klein** [Platzhalter] – `site.css:193-194`: 17 px hoch, Abstand 15 px. Das erfüllt WCAG 2.5.8 (24 px inkl. Abstand), ist auf dem Handy aber knapp. Mehr Zeilenhöhe/Abstand.
- **K-13 Kein Druck-Stylesheet** [bleibt] – Anfahrt, Rahmenprogramm und Helfen werden gern gedruckt. `@media print`: Leiste, Hinweise, Knöpfe ausblenden, `details` aufklappen, Link-Ziele ausgeben.
- **K-14 uMap-Karte auf dem Handy** [bleibt] – `site.css:119`: 500 px hoher Iframe über die volle Breite. Er kann Wisch-Gesten abfangen („Scroll-Falle“). Auf dem Handy niedriger, mit Link „Karte groß öffnen“ und der Adresse als Text daneben (ist schon da).
- **K-15 Sehr lange Anker** [bleibt] – `frage.html:12`: z. B. `#freiwillig-helfende-ab-10-h-helfen-gibt-es-ein-kostenfreies-helferinnenticket`, mit Umlauten. Funktioniert, ist zum Weitergeben aber unhandlich. Die Orga kann schon jetzt eine kurze Adresse als zweite Angabe setzen; ggf. in der LIESMICH empfehlen.

## 3. Was gut gelöst ist

- **Gestaltungsregeln als Code:** Schriftgrößen nur über `--text-*` mit dokumentierten Rollen, Schnitt nur 400/700, Farben über Variablen, und `make pruefen` setzt das durch. Das ist eine sehr gute Basis für das Redesign, weil sich Skala und Farben zentral tauschen lassen.
- **Kontraste:** `--ink` auf Weiß, `--stone` #737373 (≈ 4,7:1), `--orange-text` #a85800 (≈ 5,2:1), dunkle Schrift auf orangem Knopf (≈ 4,6:1) erreichen AA. Orange als Fläche, dunkle Schrift darauf, Orange-Text nur in der dunkleren Variante: richtig gemacht.
- **Fokus und Tippziele:** sichtbare `:focus-visible`-Rahmen (3 px), Knöpfe mindestens 44 px hoch, Menüeinträge etwa 40 px hoch.
- **Aufklappbare Einträge:** nativer `<details>`/`<summary>` (tastaturbedienbar ohne JS), Deep-Links öffnen den Eintrag (`fragen-suche.html:105-110`), die Suche meldet die Trefferzahl über `aria-live`, und Esc leert die Suche. Der Shortcode `frage` (ADR 0017) ist robust und für die Orga verständlich.
- **Performance-Grundlage:** Systemschriften, eine minifizierte CSS-Datei mit SRI (15 KB), HTML-Seiten um 15 KB, pretalx/pretix werden nur geladen, wenn sie auf der Seite vorkommen (`phase-links.html:11-27`).
- **Anmeldeseite:** Die Eckdaten „Wann/Wo/Preise“ oben und der Wegweiser in drei Schritten sind eine sehr gute Informationsarchitektur. `<caption>`, `scope="col|row|rowgroup"` in der Preistabelle.
- **SEO/Teilen:** eigene `description` pro Seite, Open Graph, JSON-LD `Event` auf der Startseite, `noindex` für Vorschauen.
- `aria-current="page"` im Menü, `lang="de"`, Alternativtexte konsequent (dekorative Logos mit `alt=""` neben sichtbarem Namen).

## 4. Empfehlungen und Fragen für das Redesign

1. **Gerüst zuerst festlegen:** Kopfzeile (Marke, Datum, Menü, Ticket-Knopf) statt Seitenleiste, oder Seitenleiste nur auf breiten Schirmen. Inhaltsverzeichnis gehört zur Seite, nicht zum globalen Rahmen. Mobile-first entwerfen: Was muss auf 375×812 ohne Scrollen sichtbar sein? Vorschlag: Seitentitel, eine Zeile Kontext und die eine Hauptaktion.
2. **Primäre Aufgabe je Phase:** Vor dem Verkauf „Termin merken / CfP“, während des Verkaufs „Ticket kaufen“, in der Konferenzwoche „Fahrplan, Anfahrt, WLAN, Raumplan“, danach „Videos“. Sollte das Menü während der Konferenzwoche anders gewichtet sein (z. B. Programm und Standort zuerst)?
3. **Komponentenbibliothek:** Die vorhandenen Bausteine (Eckdaten, Wegweiser, Extras-Liste, Termin-Eintrag, aufklappbarer Eintrag, Steckbrief, Verzeichnis-Kachel, Hinweisbox, Blättern) einmal als Musterseite rendern (z. B. eine unveröffentlichte Seite `/muster/`). So lässt sich das Redesign an allen Zuständen prüfen (leer, lang, abgesagt, ausgebucht, Phase vor/shop/nach).
4. **Typo-Skala in `rem` mit festem Verhältnis**, Zeilenlänge um 65–75 Zeichen (ist schon da), klar unterscheidbare h2/h3-Stufen.
5. **Tabellen auf dem Handy:** Preise als Karten oder Liste. Generell: Keine Regel sollte Wörter zerreißen, um eine Überstand-Prüfung zu bestehen. Die Prüfung könnte stattdessen „Wort mitten im Wort umbrochen“ erkennen.
6. **Fahrplan:** ADR 0013 respektiert, das Widget bleibt unverändert. Zu klären ist, ob die Programmseite zusätzlich eine eigene, schlanke Übersicht (Tage, Tracks, Highlights mit Links) aus `data/fahrplan.json` bekommt, die ohne JS und auf dem Handy funktioniert. Das Widget bliebe darunter unverändert. Das wäre eine neue Entscheidung, kein Widerspruch zu 0013.
7. **Sponsoren:** Klären, welche Sichtbarkeit welche Stufe bekommt (Logogröße, Platzierung auf Unterseiten, Handy). Das ist eine vertragsnahe Frage für die Orga, nicht nur eine Designfrage.
8. **Fallbacks ohne JS** grundsätzlich mitdenken: Phase zum Bauzeitpunkt im HTML, Ticketshop-Link als normaler Link sichtbar (ist per `<noscript>` gelöst).
9. **Dunkelmodus, `prefers-reduced-motion`, Druck:** Nichts davon ist bisher vorgesehen. Der Dunkelmodus ist dank Farbvariablen billig zu haben. Er sollte aber vor dem Design entschieden werden, weil Logos auf dunklem Grund Freiflächen brauchen.
10. **Prüfung erweitern:** Sprunglink vorhanden, keine leeren Überschriften (deckt W2 ab), Bildgröße zu Anzeigegröße (W7), `target="_blank"` mit Hinweis (W8).

## Nicht geprüft

- Kein echter Screenreader-Test (NVDA/VoiceOver) und kein echtes Mobilgerät. Semantik und Landmarks sind aus dem DOM abgeleitet.
- pretalx- und pretix-Widgets selbst (fremder Code, ADR 0013) nicht auf Barrierefreiheit geprüft.
- `make pruefen` habe ich nicht laufen lassen; die Befunde stammen aus eigener Messung.
- Phasen „vor“ und „nach“ nur im Quelltext, im Browser nur „shop“ (Anmeldung) und die aktuelle Phase „vor“ (übrige Seiten).
