# Für das Redesign vorgemerkt

Änderungen, die erst mit dem neuen Design umgesetzt werden, damit Daten und Vorlagen nicht zweimal umgebaut werden. Ist ein Punkt erledigt, hier löschen und, wenn nötig, eine Entscheidung in `entscheidungen/` festhalten.

Befunde und Empfehlungen zum Platzhalter-Layout stehen im [Layout-Review vom 2026-12-18](reviews/2026-12-18-layout-review.md), zu Aufbau, Auffindbarkeit und Inhalten im [UX-Review vom 2026-12-18](reviews/2026-12-18-ux-review.md).

- **Konferenzwoche mit Datum je Tag** statt Reihenfolge; Art des Tages statt `haupt: true/false` ([0016](entscheidungen/0016-konferenzdaten-ohne-darstellung.md)).
- **Tickets und Leistungen** über das Zwei-Spalten-Modell (`vor_ort` / `online`) hinaus, z. B. Leistungen je Ticket ([0016](entscheidungen/0016-konferenzdaten-ohne-darstellung.md)).
- **Menü mit Hugo-Menüs** (`pageRef`, Untermenüs, `IsMenuCurrent`) statt der Liste `menue` in `data/konferenz.yaml`. Das Freischalten nach Planungsstand (0014) muss erhalten bleiben: Seiten, die noch Entwurf sind, erscheinen nicht im Menü ([0019](entscheidungen/0019-schema-und-aufteilung-der-konferenzdaten.md)).
- **Beta-Vorschau über `config/vorschau/`** (z. B. `params.beta = true`) statt `hugo.Environment` in `layouts/partials/kopf.html` und `beta-hinweis.html`. Funktioniert neben der bestehenden `hugo.toml` ([0019](entscheidungen/0019-schema-und-aufteilung-der-konferenzdaten.md)).

Aus dem [Layout-Review](reviews/2026-12-18-layout-review.md) (Kennungen wie dort):

- **Seitengerüst für das Handy** (K1, W1, W3, K-9): Kopfzeile mit Name, Datum und Menü-Knopf statt der Seitenleiste vor dem Inhalt; Menü als `<header>`, nur Hinweise und Platin-Logos als `<aside>`. „Auf dieser Seite“ an den Anfang des Inhalts (auf dem Handy aufklappbar) statt in die Seitenleiste; die Leiste darf nicht selbst scrollen müssen. Suchfeld erst nach der Einleitung.
- **Preistabelle auf dem Handy als Karten** je Ticket („Vor Ort: 385 €“, „Online: 100 €“). Bis dahin scrollt sie unter etwa 400 px waagerecht, weil lange Wörter wie „Freiwilligendienstleistende“ die erste Spalte breit halten (K2).
- **Sponsorenstufen als echte Überschriften** (`h2`/`h3`) statt `<dt>` im Verzeichnis; Logogröße je Stufe nach der Antwort der Orga in `OFFENE-FRAGEN.md` (K-6).
- **Eigene Programm-Übersicht?** Klären, ob die Programmseite zusätzlich eine schlanke Übersicht (Tage, Tracks, Highlights) aus `data/fahrplan.json` bekommt, die ohne JavaScript und auf dem Handy funktioniert; das pretalx-Widget bliebe darunter unverändert (0013). Wäre eine neue Entscheidung (Review, Abschnitt 4, Punkt 6).
- **Menü in allen Phasen gleich**, auch in der Konferenzwoche (entschieden, [0020](entscheidungen/0020-menue-in-allen-phasen-gleich.md)). Stattdessen hebt der Inhalt, vor allem die Startseite, die wichtigste Aufgabe der Phase hervor: vor dem Verkauf „Termin merken / Call for Papers“, im Verkauf „Ticket kaufen“, in der Konferenzwoche „Fahrplan, Anfahrt, WLAN, Raumplan“, danach „Videos“ (Review, Abschnitt 4, Punkt 2).
- **Sponsorenseite:** „Auf der FOSSGIS“ (Stand, Vorträge, Stellen) vor den Firmentext (W6).
- **Typo-Skala in `rem`** mit festem Verhältnis, `--text-l` streichen oder deutlich absetzen; h2 und h3 klar unterscheidbar (W9).
- **Bilder automatisch verkleinern** über Hugos Bildverarbeitung in `logo-src.html` (1×/2× der Anzeigegröße, `width`/`height`, Startfoto mit `srcset` und `fetchpriority="high"`) (W7). Dann auch `make pruefen` melden lassen, wenn ein Bild viel größer ausgeliefert als angezeigt wird.
- **Optik:** Konferenzwoche bündig (K-1), Inhaltsspalte und linker Rand (K-2), größere Abstände in der Fußzeile (K-12), Druck-Stylesheet (K-13), niedrigere Karte auf dem Handy mit Link „Karte groß öffnen“ (K-14), `<time>` für Zeitangaben (K-11).
- **Musterseite** mit allen Bausteinen und Zuständen (leer, lang, abgesagt, ausgebucht, Phasen), Dunkelmodus und `prefers-reduced-motion` vor dem Design entscheiden (Abschnitt 4 des Reviews).

Aus dem [UX-Review](reviews/2026-12-18-ux-review.md) (Kennungen wie dort). Reine Inhaltsfragen für die Orga (Verhaltenskodex, Barrierefreiheit vor Ort, Helfen, Widersprüche in Texten) stehen nur dort.

- **Vor dem Redesign entschieden:** Phase `woche` ([0023](entscheidungen/0023-phase-konferenzwoche.md), S1) und Fristen als Daten ([0024](entscheidungen/0024-fristen-als-daten.md), D1) sind umgesetzt; die Startseite zeigt in der Konferenzwoche schon einen eigenen Abschnitt, den das Redesign gestalten soll. Menübenennung (S3) bleibt, Räume als Daten (O3, D6) erst, wenn Geodaten der Gebäude und Räume vorliegen ([0025](entscheidungen/0025-menue-und-raeume-bleiben.md)).
- **Navigation:** Weg „Vortragen“ auf der Startseite in der Einreichungszeit, umschaltbar über die Fristen `cfp_start`/`cfp_ende` (S2); Brotkrümel und automatische Liste der Unterseiten statt „Zurück“-Links im Text, zusammen mit den Hugo-Menüs (S4); Kontakt in der Fußzeile, Shortcode für Kontaktadressen (S5); Anker „Sponsor werden“ (S7); Hinweise bei Suche ohne Treffer, seitenweite Suche prüfen (S8); `naechste_konferenz`, letzte Jahrgänge in der Fußzeile, ab 2028 `aliases` für alte PHP-Adressen (S9).
- **FAQ neu ordnen:** „Zugang“ in „Vor Ort“ und „Online teilnehmen“ teilen, Aussteller-Inhalte nach `/sponsoren/`, Antworten kurz mit Link auf die Fachseite (S6, D4).
- **Bausteine für die Konferenzwoche:** Seite „Vor Ort“ als Spickzettel (O4), Kasten „Online dabei?“ (O5), Nachlese mit Schalter `videos_online`, Feedback und Ausblick (O7), Kalender-Export für das Rahmenprogramm (T6). Keine eigene Jetzt-Ansicht und kein Offline-Modus, als ADR festhalten (T7).
- **Fremde Inhalte:** Karte erst nach Klick, ohne `allow="geolocation"`, zusammen mit K-14; erlaubte fremde Hosts in `make pruefen` (T1).
- **Kleinere Technik:** `lang="en"` für englische Teile (T2), Video mit Untertiteln (T3), Favicon und Web-Manifest (T4), Bedienelemente erst mit JavaScript einblenden (T5).
- **Englische Kurzseite** `/en/` aus `konferenz.yaml`, keine Vollübersetzung (O8). Wäre eine neue Entscheidung.
