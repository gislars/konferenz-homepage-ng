"""
Gemeinsame Hilfen für die Skripte in werkzeug/ (kein eigener Aufruf).

Hier steht, was mehrere Skripte gleich machen müssen: Seitenkopf lesen, Sponsordateien auswählen, ein Feld
ändern, ohne Kommentare zu verlieren, JSON laden. So laufen die Skripte nicht auseinander.
"""

import glob
import json
import os
from pathlib import Path
import re
import sys
import urllib.request

import yaml

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Stufen ohne eigene Profilseite und ohne Vorträge oder Open-Source-Angaben
OHNE_PROFIL = ("Veranstalter", "Kooperation", "Medienpartner")


def laden(url, befehl):
    """JSON von einer Adresse laden (braucht Internet); befehl steht im User-Agent, z. B. "make fahrplan"."""
    anfrage = urllib.request.Request(url, headers={"User-Agent": f"FOSSGIS-Konferenzwebsite ({befehl})"})
    with urllib.request.urlopen(anfrage, timeout=60) as antwort:
        return json.load(antwort)


def seitenkopf(pfad):
    """
    Text, Treffer und Felder des Seitenkopfs einer Markdown-Datei: (text, m, felder).

    m.group(1) ist der Kopf ohne die Zeilen „---“. Fehlt der Kopf oder ist er kein gültiges YAML, endet das
    Skript mit einer Meldung in Klartext. Windows-Zeilenenden liest Python schon als Zeilenende.
    """
    rel = os.path.relpath(pfad, PROJEKT)
    text = Path(pfad).read_text(encoding="utf-8-sig")  # -sig: Markierung (BOM) am Dateianfang überlesen
    m = re.match(r"---\n(.*?\n)---\n", text, re.DOTALL)
    if not m:
        sys.exit(
            f"{rel}: Der Seitenkopf fehlt oder ist nicht abgeschlossen. Die Datei muss mit einer Zeile „---“ "
            "beginnen, der Kopf endet mit der nächsten Zeile „---“ (Vorlage: archetypes/sponsor.md)."
        )
    try:
        felder = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as fehler:
        stelle = getattr(fehler, "problem_mark", None)
        zeile = f" in Zeile {stelle.line + 2}" if stelle else ""
        sys.exit(
            f"{rel}: Der Seitenkopf hat einen Fehler{zeile} (z. B. fehlendes Anführungszeichen). make pruefen hilft."
        )
    return text, m, felder


def sponsordateien(ohne=OHNE_PROFIL):
    """
    Alle Sponsoren mit eigener Profilseite als (pfad, text, m, felder), nach Dateiname sortiert.

    Ohne die Stufen in ohne, ohne Entwürfe (draft: true) und ohne Dateien mit build: render: never.
    """
    for pfad in sorted(glob.glob(f"{PROJEKT}/content/sponsor/*.md")):
        if pfad.endswith("_index.md"):
            continue
        text, m, sk = seitenkopf(pfad)
        if sk.get("stufe") in ohne or sk.get("draft") or (sk.get("build") or {}).get("render") == "never":
            continue
        yield pfad, text, m, sk


def yaml_text(wert):
    """Text für YAML in Anführungszeichen."""
    return '"' + str(wert).replace("\\", "\\\\").replace('"', '\\"') + '"'


def feld_setzen(text, feld, wert, einzug=""):
    """
    Den Wert der ersten Zeile „EINZUG feld: …“ im Text ersetzen; der Kommentar dahinter bleibt.

    Gibt den neuen Text zurück oder None, wenn die Zeile fehlt. Der Wert steht danach in Anführungszeichen.
    """
    muster = re.compile(
        rf'^({re.escape(einzug)}{re.escape(feld)}:)[ \t]*(?:"(?:[^"\\\n]|\\.)*"|[^#\n]*?)([ \t]*#.*)?$', re.MULTILINE
    )
    m = muster.search(text)
    if not m:
        return None
    kommentar = m.group(2) or ""
    return text[: m.start()] + f"{m.group(1)} {yaml_text(wert)}{kommentar}" + text[m.end() :]


def noch_benutzt(pfad, ausser):
    """Nennt eine andere Datei in content/ oder data/ den Pfad noch? Gibt sie zurück oder None."""
    for p in glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True) + glob.glob(f"{PROJEKT}/data/*.yaml"):
        if os.path.abspath(p) != os.path.abspath(ausser) and pfad in Path(p).read_text(encoding="utf-8"):
            return os.path.relpath(p, PROJEKT)
    return None
