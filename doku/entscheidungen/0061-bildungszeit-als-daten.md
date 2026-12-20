# 0061: Bildungszeit als Daten je Bundesland

- **Status:** angenommen
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0044](0044-jede-angabe-nur-einmal-pflegen.md)

## Kontext

Bildungszeit war 2024–2027 eines der häufigsten Themen in der Repo-Historie (15 Commits): Ein Bundesland wechselt von „im Antrag“ zu „anerkannt“, ein Bescheid kommt als PDF dazu. Auf der Seite standen vier Listen von Hand. Ein Land musste aus der einen gelöscht und in die andere eingetragen werden; vergaß man das Löschen, stand es doppelt (beim Umbau standen Thüringen und Sachsen-Anhalt zugleich unter „anerkannt“ und „im Antrag“, Hamburg in keiner Liste). Das PDF musste von Hand umbenannt, nach `static/data/` kopiert und verlinkt werden.

## Möglichkeiten

1. **Text lassen, Anleitung verbessern:** keine Codeänderung, der Fehler „Land doppelt“ bleibt möglich.
2. **Daten je Land, Listen daraus erzeugt, dazu ein Befehl:** jedes Land genau einmal mit seinem Stand.

## Entscheidung

Möglichkeit 2. `data/bildungszeit.yaml` führt alle 16 Länder mit `status` (anerkannt, beantragt, abgelehnt, kein_antrag oder leer) und `bescheid`. Der Shortcode `{{% bildungszeit "…" %}}` erzeugt die Listen, alphabetisch. `make bildungszeit LAND=… BESCHEID=…` legt das PDF mit sauberem Namen ab und setzt das Land auf „anerkannt“; mit `STATUS=…` ändert es nur den Stand. Die Texte zwischen den Listen bleiben in der Markdown-Seite.

## Folgen

- Code: `data/bildungszeit.yaml`, `layouts/shortcodes/bildungszeit.html`, `werkzeug/bildungszeit.py`, Ziel `bildungszeit` im `Makefile`.
- `make pruefen`: jedes Land genau einmal, bekannter Status, Bescheid vorhanden und nur bei „anerkannt“. Die Vorjahresprüfung zählt Jahreszahlen am Anfang eines Dateinamens (`data/2026-05-20-…pdf`) nicht mehr mit.
- Anleitung: `AUFGABEN.md` (Bildungszeit), Zeile in `LIESMICH.md`, `REFERENZ.md`; offene Frage zu Sachsen-Anhalt und Hamburg.
- Ein Jahrgang übernimmt die Datei beim Kopieren; Stände des Vorjahres müssen dann geprüft werden.
