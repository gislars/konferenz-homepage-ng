# Mobil-Review FOSSGIS-Konferenz 2027 (Hugo): Handy-Ansicht und Navigation

Stand: 2026-12-18. Anlass: Auf dem Handy des Nutzers (OnePlus 12, Chrome) steht nach jedem Seitenwechsel wieder das senkrechte Menü vor dem Inhalt. Ergänzt das [UX-Review](2026-12-18-ux-review.md), das [Layout-Review](2026-12-18-layout-review.md) und [`redesign.md`](../redesign.md).

Vorgehen: drei unabhängige Prüfungen ohne Vorgabe einer Lösung:

1. **Gerätetest** mit headless Chromium (Mobil-Emulation, Touch, Android-UA) bei 412×915 (OnePlus 12), 360×800, 375×667, 390×844, 320×568, 915×412 (quer) und 768×1024 (Tablet) auf elf Seiten. Messwerte und Screenshots lagen nur im temporären Arbeitsordner.
2. **Code-Review** von Vorlagen, CSS und JavaScript.
3. **Recherche** zu Richtlinien und Best Practices (Quellen unten).

Mit ✔ markierte Befunde wurden zusätzlich nachgemessen. Im Repository wurde dabei nichts geändert.

Kennungen: **M** = Handy (Mobil), **R** = Reflow und Überlauf, **B** = Bilder und Performance, **P** = Prüfwerkzeug.

## 1. Kurzfazit

Hugo kennt kein eigenes „mobiles Theme“; die Handy-Ansicht ist reines Responsive Design in Vorlagen und CSS. Unter 900 px wird die Desktop-Seitenleiste nur zu einem statischen Block **über** dem Inhalt: Logo, Name, acht Menüpunkte, Hinweis-Box und Ticketstatus belegen auf dem OnePlus 12 den ganzen ersten Bildschirm, auf jeder Seite. Es fehlt ein eigenes Kopf- und Menümuster für kleine Bildschirme, außerdem ein mobiles Inhaltsverzeichnis und ein Rückweg nach oben. Unabhängig davon läuft die Programmseite durch das pretalx-Widget seitlich über, auch am Desktop.

## 2. Befunde

### Kritisch

**M1. Inhalt beginnt erst unterhalb des ersten Bildschirms** ✔
- Gemessen bei 412×915 auf `/standort/`: die Überschrift steht bei **y = 912 px** (99,7 % der Höhe). Startseite 1095 px (120 %, mit Foto). iPhone SE 375×667: 137 %, 320 px Breite: 165 %, Tablet 768×1024: 86 %.
- Davor stehen Marke (≈ 214 px), Menü (≈ 325 px), Hinweis-Box (≈ 118 px), Ticketstatus (≈ 121 px).
- Ursache: `assets/css/site.css:223–231` (`@media (max-width: 900px)`) macht das Raster einspaltig und setzt `.leiste` statisch; in `layouts/_default/baseof.html` steht `leiste.html` vor `<main>`. Ein Menüknopf fehlt.
- Der Sprunglink „Zum Inhalt“ ist vorhanden, aber nur bei Tastaturfokus sichtbar; auf dem Touchscreen hilft er nicht.
- In `redesign.md` schon vorgemerkt („Kopfzeile mit Name, Datum und Menü-Knopf statt der Seitenleiste vor dem Inhalt“).

**R1. Programmseite: pretalx-Widget lässt die ganze Seite seitlich überlaufen** ✔
- Dokumentbreite 4250 px bei 1280 px Fenster (nachgemessen), 3890 px bei 768 px Tablet, 4250 px bei 915 px quer. Raumnamen und Zeitzone abgeschnitten. Verstößt gegen WCAG 1.4.10 (Reflow).
- Ursache: `content/programm/_index.md` (`<div class="einbettung"><pretalx-schedule …>`); `.einbettung` begrenzt den Überlauf nicht.
- Vorschlag: `.einbettung { overflow-x: auto; }` bzw. `pretalx-schedule { display: block; max-width: 100%; }`. Ändert nur den Rahmen, das Widget bleibt unverändert (ADR 0013).

**M2. Lange Seiten ohne Inhaltsverzeichnis und ohne Rückweg** ✔
- Seitenlängen bei 412 px: CfP 11 731 px, Team 10 416 px, FAQ 5 979 px, Anmeldung 5 741 px; die pretalx-Liste allein 50 928 px.
- „Auf dieser Seite“ ist auf dem Handy ausgeblendet (`site.css:224`, `.leiste .toc { display: none }`), obwohl es dort am nützlichsten wäre (CfP: 11 Einträge).
- Am Seitenende nur die Fußlinks; kein Hauptmenü, kein „Nach oben“.

### Wichtig

**M3. Handys im Querformat bekommen die Desktop-Ansicht**
- 915×412 liegt über 900 px: Seitenleiste 290 px breit, sticky mit eigener Scrollleiste (nur ≈ 4 Menüpunkte sichtbar), Inhalt ≈ 485 px. `height: 100vh` berücksichtigt die ein- und ausfahrende Adressleiste nicht.
- Vorschlag: Handy-Layout zusätzlich bei geringer Höhe (`(max-height: 500px)`), `100dvh` mit `100vh` als Rückfall.

**M4. Hauptmenü liegt in `<aside>`, kein `<header>`**
- Screenreader melden die Navigation im Bereich „ergänzend“; ein Landmark `banner` fehlt. Vorschlag: Marke und Menü in `<header>`, nur Hinweise, Status und Platin-Logos in `<aside>`.

**R2. Preistabelle auf der Anmeldeseite abgeschnitten ohne Hinweis** ✔
- 412 px: Tabelle 390 px im Rahmen von 372 px; „Livestream“ abgeschnitten. 320 px: Spalte „Online“ ganz verdeckt. Der Rahmen ist scrollbar und benannt, zeigt aber nicht, dass es weitergeht.
- Vorschlag: Erläuterungen (`small`) unter die Zeile, erste Spalte schmaler, oder sichtbarer Hinweis am Rand.

**M5. Programm auf dem Handy: sehr lange Liste und viele externe Bilder**
- Listenansicht des Widgets ≈ 50 900 px hoch, ≈ 120 Avatar-Anfragen an pretalx.com. Vorschlag: Link „Fahrplan bei pretalx“ hervorheben, darunter „Nach oben“.

**M6. Team-Seite: ein Porträt pro Zeile**
- `.tile.team` fest 180 px; zwei passen in 372 px nicht. 35 Kacheln in 35 Zeilen. Vorschlag: `repeat(auto-fill, minmax(140px, 1fr))`.

**B1. Unnötig große Bilder und fehlende Bildmaße**
- Leisten-Logo 2000×2000 px (72 KB) für 120 px; Startseiten-Logos 2000 px breit (80–162 KB) für 130–179 px; Foto ohne `srcset`; zusammen ≈ 670 KB Bilder auf der Startseite.
- Platin-Logos sind auf dem Handy ausgeblendet, werden aber geladen (kein `loading="lazy"`).
- `width`/`height` fehlen meist (Layoutsprünge). Vorschlag: Hugo-Bildverarbeitung (`Resize`/`Process`, Bilder unter `assets/`), Maße setzen.

**P1. `make pruefen` erkennt das Problem nicht**
- `werkzeug/pruefen.py` misst bei 320 und 375 px Überlauf, Tippziele und Schrift, nicht aber, wo der Inhalt beginnt; kein Querformat, keine Prüfung der Dokumentbreite mit geladenen Widgets.
- Vorschlag: Warnung, wenn `main` bei 375 px tiefer als ≈ 300 px beginnt; zusätzlich ≈ 915×412 messen.

### Klein

- **Tippziele:** kein klarer Verstoß gegen WCAG 2.5.8 (24 px). Unter den Empfehlungen von Android (48 dp) und Apple (44 pt) liegen Menüpunkte (≈ 41 px), Fußlinks (≈ 17 px hoch), Schritt-Links (≈ 26 px). Vorschlag: `min-height: 44px` für Menü- und Fußlinks.
- **`aria-current="page"` auch auf Unterseiten** des Menüpunkts; genauer wäre dort `aria-current="true"`.
- **Konferenzwoche** auf dem Handy dreizeilig je Tag (≈ 714 px); zweispaltig (Datum | Art und Detail) spart ≈ 40 %.
- **Karte** (uMap) fest 500 px hoch; Wischgesten nicht geprüft. Schon vorgemerkt (K-14).
- **Breakpoints** verstreut (900, 700, 1000, 700) und in px; zusammenlegen, ggf. in `em`.
- **h1** 36 px auch bei 320 px; auf dem Handy eine Stufe kleiner möglich.

### In Ordnung

Viewport-Meta erlaubt Zoom; bei 320–412 px kein seitlicher Überlauf außer R1/R2; aktuelle Seite markiert (`aria-current` plus Farbe); Fließtext 17 px, Zeilenlänge begrenzt; FAQ mit Suche und gut tippbaren Fragen; Ausstellertabelle passt bei 320 px; Sponsorenprofil mobil gut gelöst; pretix-Widget bleibt in der Spalte; das Phasen-Skript ist klein und blockiert kaum, ohne JavaScript funktioniert alles.

## 3. Richtlinien und Best Practices (Recherche)

Kennzeichnung: [Richtlinie] normativ, [Studie] empirisch, [Fachmeinung] anerkannte Praktiker.

- **Menüknopf ab etwa fünf Punkten** [Studie]: Bis vier bis fünf Punkte sichtbar zeigen, darüber verstecken; versteckte Navigation wird seltener genutzt, daher Knopf deutlich beschriften („Menü“) und wichtige Ziele zusätzlich im Inhalt verlinken. NN/g: <https://www.nngroup.com/articles/hamburger-menus/>, <https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/>, <https://www.nngroup.com/articles/menu-design/>.
- **Disclosure-Navigation** [Richtlinie, Muster]: `<nav>` mit Liste, echter `<button aria-expanded>`, aktuelle Seite `aria-current="page"`, kein `role="menu"`, Escape schließt. W3C APG: <https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/>.
- **Ohne JavaScript offen** [Richtlinie/Fachmeinung]: Menü im HTML offen, Knopf `hidden`; erst das Skript blendet den Knopf ein und klappt zu. Knopf im `<nav>`, erster Link folgt direkt. GOV.UK Service navigation: <https://design-system.service.gov.uk/components/service-navigation/>; Pickering: <https://www.smashingmagazine.com/2017/11/building-accessible-menu-systems/>.
- **`<details>`/`<summary>` als Menüknopf: eher nicht** [Fachmeinung, Tests]: Zustand und Rolle werden von mehreren Screenreadern nicht angesagt, Sprachsteuerung scheitert, kein Escape; Desktop-„immer offen“ nur mit Tricks. <https://cloudfour.com/thinks/a-details-element-as-a-burger-menu-is-not-accessible/>, <https://adrianroselli.com/2019/04/details-summary-are-not-insert-control-here.html>.
- **WCAG 2.2 AA** [Richtlinie]: 2.4.1 (ein auf-/zuklappbares Menü genügt, Technik SCR28), 1.3.2/2.4.3 (DOM-Reihenfolge = sichtbare Reihenfolge, eingeklappte Links nicht fokussierbar), 2.5.8 (≥ 24 px, empfohlen 44–48), 1.4.10 (320 px ohne waagrechtes Scrollen; fixe Elemente bei Zoom statisch), 2.4.11 (Sticky-Kopf darf Fokus nicht verdecken, `scroll-padding-top`). <https://www.w3.org/WAI/WCAG22/Understanding/>.
- **Sticky-Kopf** [Richtlinie/Erfahrung]: Nutzen auf kurzen Seiten gering, Risiko bei Zoom und Querformat; nicht sticky ist wartungsärmer.
- **Hugo** [Doku]: `site.Menus` mit `.IsMenuCurrent`/`.HasMenuCurrent` gilt nur für Hugo-Menüs; das Menü dieses Projekts steht in `data/konferenz.yaml` (0016), dort per Vergleich von `RelPermalink` bzw. `.IsAncestor`. Bildverarbeitung nur für Bilder unter `assets/` oder Page-Ressourcen. <https://gohugo.io/templates/menu/>, <https://gohugo.io/content-management/image-processing/>.
- **Rechtlicher Rahmen** [Sekundärquellen, keine Rechtsberatung]: BFSG verweist über EN 301 549 auf WCAG 2.1 AA; Ausnahmen für Kleinstunternehmen. Ob der Ticketverkauf des Vereins betroffen ist, ist offen. WCAG 2.2 AA deckt 2.1 AA ab.
- **Konferenzseiten** [nur Meinung, keine belastbare Studie gefunden]: Datum, Ort und der Haupt-Knopf (Tickets bzw. phasenabhängig) gehören in den ersten Bildschirm, aber nur auf der Startseite; auf Unterseiten nur eine schmale Kopfleiste.

## 4. Empfehlung für das Handy-Menü

Code-Review und Recherche kommen unabhängig voneinander zum selben Ergebnis:

1. **Leiste aufteilen:** `<header>` mit Marke und `<nav>` vor `<main>`; `<aside>` mit Hinweisen, Ticketstatus und Platin-Logos **nach** dem Inhalt. Am Desktop per Grid weiter links als Seitenleiste.
2. **Unter 900 px:** schmale Kopfzeile (Logo klein, Kurzname, Datum, Knopf „Menü“, ≥ 44 px), **nicht sticky**. Menü als Disclosure: `<button aria-expanded>` im `<nav>`, etwa 15 Zeilen JavaScript, Escape schließt. Ohne JavaScript ist das Menü offen (die Klasse `js` setzt das vorhandene Skript in `kopf.html`, kein Aufblitzen).
3. **„Auf dieser Seite“** an den Anfang von `<main>`, auf dem Handy aufklappbar.
4. **Rückweg:** am Seitenende „Nach oben“ bzw. das Menü im Fuß wiederholen.
5. **Querformat:** Handy-Layout auch bei geringer Höhe.
6. **Ticketstatus:** auf der Startseite als eine Zeile mit Knopf direkt unter dem Kopf; auf Unterseiten nicht vor dem Inhalt. Ob er in Verkauf und Konferenzwoche als kleiner Knopf in die Kopfzeile soll, ist zu entscheiden.

Alternative ohne JavaScript: oben nur „Menü ↓“ als Sprung zum `<nav>`, das im DOM nach dem Inhalt steht. Robust, aber ungewohnt; am Desktop kommt der Fokus erst nach dem Inhalt ins Menü.

Nicht empfohlen: Umsortieren nur per CSS (`order`, `display: contents`; widerspricht WCAG 1.3.2/2.4.3), Tab-Bar unten (für 3–5 Ziele gedacht), `<details>` als Menüknopf, Sticky-Kopf.

Die Umsetzung braucht eine neue ADR (Muster, JavaScript-Umfang, Verzicht auf sticky) und eine Prüfregel nach P1, damit das Problem nicht wiederkommt.

## 5. Umsetzung (2026-12-19)

| Befund | Stand |
|---|---|
| M1, M2, M3, M4 | umgesetzt nach Abschnitt 4 (ADR 0029): Kopfzeile mit Knopf „Menü“, „Auf dieser Seite“ aufklappbar, „Nach oben zum Menü“, Querformat (bis 500 px Höhe) mit Handy-Ansicht, `<header>`; Überschrift bei 412 × 915 jetzt bei 185 statt 912 px |
| R1 | umgesetzt: `.einbettung` scrollt selbst; Programmseite 1265 statt 4250 px breit |
| R2 | umgesetzt: Preistabelle passt bei 412 px; bei 320 px zeigt ein Schatten an der Kante, dass es weitergeht |
| M5 | Fahrplan-Link steht schon zuoberst, Rückweg über „Nach oben“; die Liste selbst kommt von pretalx (unverändert, ADR 0013) |
| M6 | umgesetzt: zwei Porträts nebeneinander, Teamseite etwa halb so lang |
| B1 | Bildmaße und `loading="lazy"` umgesetzt; Bilder sind schon durch `make bilder` begrenzt, Hugo-Bildverarbeitung daher nicht nötig |
| P1 | umgesetzt: Querformat 915 × 412 gemessen, Warnung bei spätem Inhaltsbeginn, Regel `einbettung` |
| Klein | Tippziele in Menü, Fuß und „Auf dieser Seite“ 44 px; `aria-current="true"` auf Unterseiten; Konferenzwoche zweispaltig; h1 auf dem Handy 30 px. Breakpoints: 900 px (Grundgerüst), 700 px (Inhalte), 1000 px (Sponsorenprofil) bleiben, zusammenlegen erst mit dem Redesign |
| Karte (K-14) | unverändert, vorgemerkt fürs Redesign |

## 6. Nicht geprüft

Echte Geräte (OnePlus 12, iOS Safari mit Safe-Area und 100vh-Verhalten), Screenreader (TalkBack, VoiceOver), Ladezeiten im echten Netz, Wischgesten in der Karte, Inhalte des pretix-Widgets, Schriftvergrößerung bzw. 200 % Zoom, die Beta-Vorschau mit Hinweisleiste.
