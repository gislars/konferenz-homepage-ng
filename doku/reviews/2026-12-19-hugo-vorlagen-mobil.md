# Hugo-Vorlagen für die Handy-Ansicht: Recherche für das Redesign

Stand: 2026-12-19, überarbeitet nach Abgleich mit [ADR 0029](../entscheidungen/0029-handy-kopfzeile-und-menue.md). Zweck: Vorbilder aus anderen Hugo-Themes für die Handy-Ansicht sammeln. Ergänzt das [Mobil-Review](2026-12-18-mobil-review.md) und [`redesign.md`](../redesign.md).

## 1. Ergebnis in Kürze

- Hugo kennt keine eigenen „mobilen Themes“. Auf themes.gohugo.io sind praktisch alle Themes responsiv; das Schlagwort „Responsive“ vergeben die Autoren selbst.
- **Ein fertiges Theme übernehmen passt nicht** zu diesem Projekt: eigene Layouts, Shortcodes und `data/konferenz.yaml`, Farben und Schriftgrößen nur über unsere CSS-Variablen (Regel `gestaltung`). Die meisten Themes bringen Bootstrap oder Tailwind mit. Das einzige Konferenz-Theme im offiziellen Verzeichnis ist an Sessionize gebunden, nicht an pretalx.
- **Das Handy-Menü ist schon gelöst.** ADR 0029 setzt dasselbe Muster um wie **Ananke**, das Standard-Theme von Hugo. Der einzige Unterschied: Unser Knopf zeigt nur das Wort „Menü“, ohne Symbol. Das ist eher ein Vorteil, weil das Wort eindeutig ist.
- **Neu für das Redesign** ist vor allem ein zweiter, phasenabhängiger Knopf auf der Startseite (Abschnitt 4) und, mit Einschränkungen, eine grobe Programmübersicht aus Daten.

## 2. Vorgehen

Demos im eingebauten Browser bei 412×915 (Handy-Emulation wie im Mobil-Review), je Startseite und eine Unterseite. Gemessen per Skript: Beginn der Überschrift, seitlicher Überlauf, Kopfzeile (statisch oder sticky), Menüknopf (Element, Beschriftung, `aria-expanded`, Größe), Landmarks, übertragene Datenmenge nach Art. Bei Ananke zusätzlich das ausgelieferte HTML (Verhalten ohne JavaScript) und Escape im offenen Menü. Nicht geprüft: echte Geräte, Screenreader, Querformat.

Das Messskript erkennt Menüknöpfe an Beschriftung, Klasse oder ID. Knöpfe, die nur als Symbol gebaut sind, findet es nicht immer (siehe Hugo Book).

## 3. Übersicht

| Vorlage | Art | Überschrift beginnt bei | Menü auf dem Handy | Kopf | Schriften | Auffällig |
|---|---|---|---|---|---|---|
| **Ananke** | Standard-Theme von Hugo | 206 px (mit Suchfeld im Kopf) | `<button>` „Menu“ mit Symbol, 85×44 px, `aria-expanded`, `aria-controls`; im HTML `hidden`, ohne JavaScript ist das Menü offen; Escape schließt, Fokus zurück auf den Knopf | statisch | 65 KB | gleiches Muster wie ADR 0029 |
| **Event-Theme (Medialesson)** | Konferenz, Sessionize, **AGPL-3.0** | 178 px | Checkbox mit `<label>` (ohne `aria-expanded`) | sticky, mit Knopf „Jetzt registrieren“ | 655 KB | Startseite und Programm als Anschauung, Menü nicht |
| **DevOpsDays** (devopsdays.org) | echte Konferenzreihe mit Hugo | 142 px | Bootstrap-Knopf (nur Symbol, `aria-label`), **zwei** Menüknöpfe übereinander (Reihe und Veranstaltung) | statisch | 269 KB | kein `<main>`, kein `<header>`; Sponsorenstufen als graue Bänder |
| **Relearn** | Doku-Theme mit Schwerpunkt Barrierefreiheit | 62 px | `<button>` „Menu“ (Text versteckt), 32×32 px, `aria-expanded` | statisch | 467 KB | Sprunglink vorhanden; Knopf unter 44 px |
| **Hextra** | Doku-Theme, Tailwind | 146 px | `<button aria-label="Menu">`, 32×32 px, `aria-expanded` | statisch | 0 KB (Systemschrift) | aufklappbare Abschnitte im Menü |
| **Doks** | Doku-Theme, Bootstrap | 106 px | drei Symbol-Knöpfe (Suche, Abschnitt, Hauptmenü), ≈ 24×40 px, ohne `aria-expanded` | statisch | 29 KB | schwer zu unterscheiden |
| **Hugo Book** | schlankes Doku-Theme | 50 px | hat einen Menüknopf als Symbol; das Messskript hat ihn wahrscheinlich nicht erkannt | statisch | 0 KB | seitlicher Überlauf (438 px) durch Codezeilen |

Zum Vergleich unsere Seite mit ADR 0029: Die Überschrift beginnt bei 412×915 je nach Seite bei etwa 160–185 px (`/standort/`: 159 px), also so früh wie bei Ananke oder früher. Vor ADR 0029 waren es 912 px (Mobil-Review, M1). Schriftdateien laden wir keine (Helvetica bzw. Arial aus dem System), und Menü, Fußzeile und „Auf dieser Seite“ halten 44 px ein. Die Punkte, in denen die Doku-Themes schwächeln (Knopfgröße, Schriften), betreffen uns also nicht.

## 4. Was sich übernehmen lässt

**Lizenz:** Übernommen werden nur Ideen, kein Code. Das gilt besonders für das Event-Theme, das unter AGPL-3.0 steht.

### Startseite: zweiter Knopf je Phase

Datum, Ort und Hauptknopf im ersten Bildschirm (Event-Theme, DevOpsDays) haben wir auf dem Handy schon: Kopfzeile mit Ort und Datum, auf der Startseite darunter der Ticketstatus mit Knopf. Wirklich neu ist nur der **zweite Knopf für die jeweils zweite Zielgruppe** (Event-Theme: „Sprecher:in werden“, DevOpsDays: „Sponsor werden“). Bei uns abhängig von der Phase, z. B. „Vortrag einreichen“ während des Call for Papers, sonst „Sponsor werden“. In `redesign.md` vorgemerkt.

### Programm aus Daten: nur als grobe Übersicht

Das Event-Theme baut die Programmseite aus Daten (Sessionize-JSON): Filter als Knöpfe für Tag und Track, darunter je Zeitfenster eine Karte, ohne Widget und ohne seitlichen Überlauf. Die Idee steht schon in `redesign.md` („Eigene Programm-Übersicht?“), `data/fahrplan.json` liefert `make fahrplan`.

Haken: Nach [ADR 0015](../entscheidungen/0015-veroeffentlichen-von-hand.md) wird nur von Hand gebaut. Eine Übersicht aus Daten veraltet bei jeder Programmänderung, bis jemand neu baut, und gerade in der Konferenzwoche ändert sich viel. Sie taugt deshalb nur als grobe Übersicht (Tage, Tracks, Highlights), deren Angaben sich selten ändern, nicht als Ersatz für das pretalx-Widget (0013) und nicht mit Uhrzeiten und Räumen je Vortrag.

### Ticketknopf in der Kopfzeile (entschieden: nein, Nachtrag zu ADR 0029)

ADR 0029 lässt offen, ob der Ticketknopf in den Phasen `shop` und `woche` zusätzlich klein in die Kopfzeile kommt. Das Event-Theme macht genau das, allerdings mit einem mitlaufenden Kopf, den ADR 0029 verworfen hat.

**Empfehlung: nein**, aus diesen Gründen:

- **Platz:** Die Kopfzeile trägt schon Logo, Name, Ort, Datum und „Menü“. Bei 320 px Breite passt ein zweiter Knopf mit 44 px Höhe nur, wenn Ort oder Datum wegfallen.
- **Wirkung:** Ohne mitlaufenden Kopf ist der Knopf nur am Seitenanfang zu sehen. Auf der Startseite steht dort schon der Ticketstatus mit Knopf; auf Unterseiten will man an dieser Stelle den Inhalt sehen.
- **Klarheit:** Zwei gleich wichtige Knöpfe nebeneinander konkurrieren; „Menü“ soll eindeutig der Weg zu allem sein.
- **Ausreichend:** Der Ticketstatus steht auf jeder Unterseite nach dem Inhalt (ADR 0029), und „Anmeldung“ ist im Menü.

Wenn die Orga es trotzdem will: als Textlink „Tickets“ statt Knopf, nur in `shop` und `woche`, und ab einer Mindestbreite (z. B. 360 px). Entschieden am 2026-12-19: nein, festgehalten als Nachtrag in ADR 0029.

### Was man vermeiden sollte

- **Event-Theme:** Menü als Checkbox ohne `aria-expanded`, Countdown, mitlaufender Kopf mit Knopf, 655 KB Schriften.
- **DevOpsDays:** zwei Menüknöpfe untereinander (Reihe und Veranstaltung), kein `<main>` und kein `<header>`. Bei uns gibt es nur ein Menü; Links zu fossgis.de oder früheren Jahrgängen gehören in die Fußzeile.
- **Doku-Themes:** Menüknöpfe nur als Symbol und unter 44 px (Relearn, Hextra, Doks).

### Kleinere Anregungen

- **Sponsorenseite (Event-Theme):** ein Logo je Zeile in einem Rahmen, Überschrift je Gruppe. Einfach, aber ohne Größenabstufung; unsere Lösung nach 0027 und 0028 geht weiter.
- **Hugo Book:** Codeblöcke und lange Wörter lösen seitlichen Überlauf aus (bei uns: Preistabelle, R2; gelöst durch Silbentrennung und seitliches Scrollen mit Schatten, Karten verworfen).

## 5. Empfehlung

1. Kein Theme einbinden. Das Redesign bleibt bei eigenen Layouts.
2. Das Handy-Menü nach ADR 0029 beibehalten; es entspricht dem besten gefundenen Vorbild (Ananke).
3. Auf der Startseite einen zweiten, phasenabhängigen Knopf vorsehen (in `redesign.md` vorgemerkt).
4. Eine Programmübersicht aus `data/fahrplan.json` nur als grobe Übersicht ohne Uhrzeiten und Räume, weil von Hand gebaut wird (0015).
5. Keinen Ticketknopf in die Kopfzeile; so entschieden und als Nachtrag in ADR 0029 festgehalten.

## Quellen

- Hugo-Themes-Verzeichnis: <https://themes.gohugo.io/>
- Ananke: <https://themes.gohugo.io/themes/ananke/>, Demo <https://gohugo-ananke.github.io/>
- Event-Theme (Medialesson): <https://themes.gohugo.io/themes/hugo-theme-event/>, Demo <https://medialesson.github.io/hugo-theme-event-demo/>
- DevOpsDays: <https://devopsdays.org/>, Quelltext <https://github.com/devopsdays/devopsdays-web>
- Relearn: <https://mcshelby.github.io/hugo-theme-relearn/>
- Hextra: <https://imfing.github.io/hextra/>
- Doks: <https://doks.thulite.io/>
- Hugo Book: <https://book.alxs.dev/>
- Weitere responsive Themes, nicht im Detail geprüft: PaperMod, Monochrome, Hugo Narrow, Blowfish, Congo (alle über das Themes-Verzeichnis).
