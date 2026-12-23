#!/usr/bin/env python3
"""
Prüft die Konferenz-Website: Quellen, gebaute Seiten, Handybreite und Kontraste.

Aufruf im Jahrgangsordner:   make pruefen      (oder: python3 werkzeug/pruefen.py)
Optionen:
  --schnell   ohne Chromium: keine Messung von Handy-Ansicht, Kontrast, Tippzielen, Schriftbild und Bildgrößen
  --streng    Warnungen zählen wie Fehler
  --stile     zusätzlich alle Kombinationen aus Schriftgröße, Schnitt und Farbe auf den fertigen Seiten auflisten
  --pretalx   nur der Abgleich mit pretalx (make pretalx-abgleich): Website bauen, dann Text und Einreichungsarten
              in pretalx damit vergleichen. Braucht Internet; die übrigen Prüfungen laufen ohne Netz.

Benötigt: hugo, python3 mit PyYAML und Pillow; für Handy und Kontrast Chromium oder Chrome.
Ergebnis: Liste der Funde; Rückgabewert 1, wenn es Fehler gibt.

Diese Datei liest die Optionen und ruft die Prüfungen in fester Reihenfolge auf. Die Prüfungen selbst stehen
nach Bereichen in werkzeug/pruefung/ (Übersicht in pruefung/__init__.py).
"""

import argparse
import http.server
import os
from pathlib import Path
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import tomllib
from urllib.parse import urlparse

import yaml

from pruefung.basis import ausgabe, fund, PROJEKT
from pruefung.browser import pruefe_browser
from pruefung.daten import pruefe_bildungszeit, pruefe_hinweise, pruefe_karte, pruefe_quellen
from pruefung.inhalte import (
    pruefe_doppelte_felder,
    pruefe_einbettungen,
    pruefe_entwuerfe,
    pruefe_fragen,
    pruefe_freischaltung,
    pruefe_gestaltung,
    pruefe_mail,
    pruefe_offline,
    pruefe_personendaten,
    pruefe_ueberschriften,
)
from pruefung.pretalx import pruefe_pretalx
from pruefung.seiten import bauen, pruefe_html, pruefe_kalender, pruefe_testmodus
from pruefung.sponsoren import pruefe_sponsorseiten


class StillerHandler(http.server.SimpleHTTPRequestHandler):
    """Webserver für die gebauten Seiten, ohne Ausgabe je Anfrage."""

    def log_message(self, *a):
        """Keine Zeile je Anfrage ausgeben."""
        pass


def main():
    """Alle Prüfungen ausführen; Aufruf über make pruefen (mit --pretalx: make pretalx-abgleich)."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--schnell", action="store_true", help="ohne Chromium")
    ap.add_argument("--streng", action="store_true", help="Warnungen zählen als Fehler")
    ap.add_argument(
        "--stile",
        action="store_true",
        help="alle verwendeten Kombinationen aus Schriftgröße, Schnitt und Farbe auflisten",
    )
    ap.add_argument(
        "--pretalx",
        action="store_true",
        help="nur Text und Einreichungsarten in pretalx mit der Website vergleichen (braucht Internet)",
    )
    a = ap.parse_args()

    soll = Path(PROJEKT, ".hugo-version").read_text(encoding="utf-8").strip()
    ist = re.search(
        r"v(\d+\.\d+\.\d+)", subprocess.run(["hugo", "version"], check=False, capture_output=True, text=True).stdout
    )
    if not ist or ist.group(1) != soll:
        fund(
            "Warnung",
            ".hugo-version",
            "hugo",
            f"Hugo {ist.group(1) if ist else '?'} installiert, das Projekt nutzt {soll}",
        )

    daten = {
        "konferenz": yaml.safe_load(Path(f"{PROJEKT}/data/konferenz.yaml").read_text(encoding="utf-8")),
        "team": yaml.safe_load(Path(f"{PROJEKT}/data/team.yaml").read_text(encoding="utf-8")),
        "rahmenprogramm": yaml.safe_load(Path(f"{PROJEKT}/data/rahmenprogramm.yaml").read_text(encoding="utf-8")),
        "formate": yaml.safe_load(Path(f"{PROJEKT}/data/formate.yaml").read_text(encoding="utf-8")) or [],
        "hinweise": yaml.safe_load(Path(f"{PROJEKT}/data/hinweise.yaml").read_text(encoding="utf-8")) or [],
        "bildungszeit": yaml.safe_load(Path(f"{PROJEKT}/data/bildungszeit.yaml").read_text(encoding="utf-8")) or []
        if os.path.exists(f"{PROJEKT}/data/bildungszeit.yaml")
        else [],
    }
    if not a.pretalx:
        pruefe_quellen(daten)
        pruefe_hinweise(daten["hinweise"], str((daten["konferenz"] or {}).get("konferenz_ende", "")))
        pruefe_bildungszeit(daten["bildungszeit"])
        pruefe_karte((daten["konferenz"] or {}).get("ort"))
        pruefe_sponsorseiten()
        pruefe_doppelte_felder()
        pruefe_entwuerfe()
        pruefe_ueberschriften()
        pruefe_freischaltung()
        pruefe_fragen()
        pruefe_einbettungen()
        pruefe_offline()
        pruefe_mail()
        pruefe_personendaten()
        pruefe_gestaltung()

    pfad = urlparse(tomllib.loads(Path(f"{PROJEKT}/hugo.toml").read_text(encoding="utf-8"))["baseURL"]).path or "/"
    ziel = tempfile.mkdtemp(prefix="pruefen-")
    try:

        def handler(*x, **kw):
            return StillerHandler(*x, directory=ziel, **kw)

        with socketserver.TCPServer(("127.0.0.1", 0), handler) as server:
            port = server.server_address[1]
            threading.Thread(target=server.serve_forever, daemon=True).start()
            gebaut = bauen(ziel, port, pfad)
            if gebaut and a.pretalx:
                pruefe_pretalx(ziel, port, pfad, daten)  # nur hier geht die Prüfung ins Netz (ADR 0058)
            elif gebaut:
                seiten = pruefe_html(ziel, port, pfad)
                pruefe_kalender(ziel)
                pruefe_testmodus(ziel)
                if not a.schnell:
                    pruefe_browser(ziel, port, seiten, a.stile)
            server.shutdown()
    finally:
        shutil.rmtree(ziel, ignore_errors=True)
    sys.exit(ausgabe(a.streng))


if __name__ == "__main__":
    main()
