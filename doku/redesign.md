# Für das Redesign vorgemerkt

Änderungen, die erst mit dem neuen Design umgesetzt werden, damit Daten und Vorlagen nicht zweimal umgebaut werden. Ist ein Punkt erledigt, hier löschen und, wenn nötig, eine Entscheidung in `entscheidungen/` festhalten.

- **Konferenzwoche mit Datum je Tag** statt Reihenfolge; Art des Tages statt `haupt: true/false` ([0016](entscheidungen/0016-konferenzdaten-ohne-darstellung.md)).
- **Tickets und Leistungen** über das Zwei-Spalten-Modell (`vor_ort` / `online`) hinaus, z. B. Leistungen je Ticket ([0016](entscheidungen/0016-konferenzdaten-ohne-darstellung.md)).
- **Menü mit Hugo-Menüs** (`pageRef`, Untermenüs, `IsMenuCurrent`) statt der Liste `menue` in `data/konferenz.yaml`. Das Freischalten nach Planungsstand (0014) muss erhalten bleiben: Seiten, die noch Entwurf sind, erscheinen nicht im Menü ([0019](entscheidungen/0019-schema-und-aufteilung-der-konferenzdaten.md)).
- **Beta-Vorschau über `config/vorschau/`** (z. B. `params.beta = true`) statt `hugo.Environment` in `layouts/partials/kopf.html` und `beta-hinweis.html`. Funktioniert neben der bestehenden `hugo.toml` ([0019](entscheidungen/0019-schema-und-aufteilung-der-konferenzdaten.md)).
