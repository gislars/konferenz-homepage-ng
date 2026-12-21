"""Grundlagen der Prüfung: Projektordner, Regeln an einer Stelle, Funde sammeln und ausgeben, Hilfen zum Lesen."""

from collections import defaultdict
import os
from pathlib import Path
import re

import yaml

# Jahrgangsordner (z. B. 2027/); diese Datei liegt in werkzeug/pruefung/
PROJEKT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ---------------------------------------------------------------- Regeln, an einer Stelle
DATEINAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.[a-z0-9]+$")  # klein, Ziffern, Bindestrich
INHALT_NAME = re.compile(r"^([a-z0-9]+(-[a-z0-9]+)*|_index)\.md$")
# Höchstlänge des Sponsorentextes je Stufe in Zeichen (für Programmheft und Tagungsband); andere Stufen ohne Grenze
SPONSOR_TEXT_LAENGE = {"Platin": 2000, "Gold": 1050, "Silber": 700, "Bronze": 300}
SPONSOR_PLATZHALTER = "Beschreibung des Unternehmens in Markdown."  # letzte Zeile von archetypes/sponsor.md
# Stufen wie in layouts/partials/stufen.html (dort Reihenfolge, Anzeigetext und wo sie erscheinen)
SPONSOR_STUFEN = {"Platin", "Gold", "Silber", "Bronze", "Medienpartner", "Veranstalter", "Kooperation"}
NAV_OHNE_MENUE = {"start", "agb", "datenschutz"}  # Seiten, die nicht im Menü stehen
ALT_OHNE_AUSSAGE = re.compile(r"^(firmenlogo|logo|bild|foto|image|grafik)$", re.IGNORECASE)
LINKTEXT_OHNE_AUSSAGE = re.compile(r"^(hier|link|mehr|klicken sie hier|here|weiter)$", re.IGNORECASE)
HANDY_GROESSEN = (
    (320, 560),
    (320, 450),
    (375, 800),
    (915, 412),
)  # Breite × Höhe in px: schmal, niedrig im Hochformat (große Systemschrift), üblich, Querformat
HANDY_DETAIL = 375  # bei dieser Breite auch Kontrast, Tippziele und Schriftbild
KONTRAST_MIN, KONTRAST_GROSS = 4.5, 3.0
# Fremde Dienste, von denen die Website Skripte, Bilder, Videos oder Karten laden darf. Jeder hier muss in der
# Datenschutzerklärung (content/datenschutz.md) stehen. Neue Dienste nur nach Rücksprache eintragen.
FREMDE_HOSTS = {
    "pretalx.com": "Fahrplan-Widget (pretalx)",
    "pretix.eu": "Ticketshop-Widget (pretix)",
    "umap.openstreetmap.de": "Karte, lädt erst nach Klick (Shortcode karte)",
    "files.fossgis.de": "Dateien und Videos des FOSSGIS e.V.",
}
# ---------------------------------------------------------------- Funde
funde = []  # (stufe, ort, regel, text)


def zeilen(pfad):
    """Zeilen einer Textdatei mit Zeilenende, wie beim Lesen der Datei in einer Schleife."""
    with open(pfad, encoding="utf-8") as datei:
        return datei.readlines()


def fund(stufe, ort, regel, text):
    """Einen Fund (Fehler, Warnung oder Hinweis) für die Ausgabe merken."""
    funde.append((stufe, ort, regel, text))


def zeile(pfad, muster):
    """Erste Zeile in pfad, die muster enthält, als 'pfad:zeile'."""
    rel = os.path.relpath(pfad, PROJEKT)
    try:
        for n, z in enumerate(zeilen(pfad), 1):
            if muster in z:
                return f"{rel}:{n}"
    except (UnicodeDecodeError, FileNotFoundError):
        pass
    return rel


def kopfdaten(pfad):
    """Seitenkopf (Front Matter) einer Markdown-Datei als dict, oder None."""
    s = Path(pfad).read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", s, re.DOTALL)
    return (yaml.safe_load(m.group(1)) or {}) if m else None


def seitendatei(seite):
    """Pfad der Markdown-Datei zu einer Seite (seite.md oder seite/_index.md), oder None."""
    for p in (f"content/{seite}.md", f"content/{seite}/_index.md"):
        if os.path.exists(os.path.join(PROJEKT, p)):
            return os.path.join(PROJEKT, p)
    return None


def inhaltspfade():
    """Pfade aller Seiten wie in Hugos .Path: content/sponsor/bkg.md -> /sponsor/bkg, _index.md -> Ordner."""
    pfade = set()
    for wurzel, _, dateien in os.walk(f"{PROJEKT}/content"):
        for d in dateien:
            if d.endswith(".md"):
                rel = os.path.relpath(os.path.join(wurzel, d), f"{PROJEKT}/content")[:-3]
                rel = "/" + (rel.removesuffix("_index")).rstrip("/")
                pfade.add(rel if rel != "" else "/")
    return pfade


def felder_pruefen(eintrag, ort, regel, pflicht, erlaubt, name="Eintrag"):
    """Meldet fehlende und unbekannte Felder (Tippfehler). Gibt True zurück, wenn alle Pflichtfelder da sind."""
    if not isinstance(eintrag, dict):
        fund("Fehler", ort, regel, f"{name} ist keine Liste von „feld: wert“; Einrückung prüfen")
        return False
    for f in sorted(set(eintrag) - erlaubt):
        fund("Fehler", ort, regel, f"unbekanntes Feld „{f}:“; erlaubt: {', '.join(sorted(erlaubt))}")
    fehlt = sorted(f for f in pflicht if eintrag.get(f) in (None, ""))
    if fehlt:
        fund("Fehler", ort, regel, f"{name}: {', '.join(f + ':' for f in fehlt)} fehlt")
    return not fehlt


def ausgabe(streng):
    """Funde sortiert ausgeben; Rückgabewert 1, wenn es Fehler gibt (mit streng auch bei Warnungen)."""
    reihenfolge = {"Fehler": 0, "Warnung": 1, "Hinweis": 2}
    # gleiche Meldung auf vielen Seiten zusammenfassen
    gruppen = defaultdict(list)
    for st, ort, regel, text in funde:
        gruppen[(st, regel, text)].append(ort)
    zeilen = sorted(gruppen.items(), key=lambda g: (reihenfolge[g[0][0]], g[0][1], g[1][0]))
    for (st, regel, text), orte in zeilen:
        ort = orte[0] if len(orte) == 1 else f"{orte[0]} und {len(orte) - 1} weitere"
        print(f"{st.upper():8} {regel:13} {ort}: {text}")
    zahl = {s: sum(1 for (st, _, _) in gruppen if st == s) for s in reihenfolge}  # je ausgegebene Zeile
    print(f"\n{zahl['Fehler']} Fehler, {zahl['Warnung']} Warnungen, {zahl['Hinweis']} Hinweise")
    return 1 if zahl["Fehler"] or (streng and zahl["Warnung"]) else 0
