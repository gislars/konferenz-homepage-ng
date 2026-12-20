#!/usr/bin/env python3
"""
Neue Sponsorendatei mit allen Feldern anlegen, auf Wunsch gleich mit Logo (make sponsor).

Aufruf im Jahrgangsordner:
    make sponsor NAME="Beispiel GmbH"
    make sponsor NAME="Beispiel GmbH" LOGO="~/Downloads/Logo Beispiel.png"
    make sponsor NAME="Alpha Geo GmbH und Beta Karten UG" KURZ="alpha-beta"
    (oder: python3 werkzeug/sponsor.py "Beispiel GmbH" --logo "~/Downloads/Logo Beispiel.png")

Aus dem Namen wird der Dateiname gebildet (content/sponsor/beispiel-gmbh.md, Profilseite /sponsor/beispiel-gmbh/):
klein, ohne Umlaute, Leer- und Sonderzeichen werden zu Bindestrichen. Ist der Name lang, gibt KURZ (--kurz) einen
kürzeren Dateinamen vor; der volle Name steht trotzdem im Feld title. Die Datei entsteht aus archetypes/sponsor.md,
der Name steht danach schon im Feld title.

Mit Logo wird es wie bei werkzeug/bild.py aufbereitet (verkleinert, Metadaten entfernt), unter dem Namen der
Sponsorendatei nach static/img/s/ gelegt (z. B. img/s/beispiel-gmbh.png) und im Feld logo eingetragen.
"""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from bild import bearbeiten, BILDENDUNGEN, kurzname, sauberer_name

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO_ORDNER = "img/s"
LOGO_ENDUNGEN = (*BILDENDUNGEN, ".svg")  # SVG wird unverändert kopiert


def feld_setzen(text, feld, wert):
    """Den Wert eines Feldes im Seitenkopf ersetzen, der Kommentar dahinter bleibt."""
    wert = wert.replace("\\", "\\\\").replace('"', '\\"')
    return re.sub(rf'^{feld}: ".*?"', lambda _: f'{feld}: "{wert}"', text, count=1, flags=re.MULTILINE)


def logo_pruefen(pfad, kurz):
    """Logodatei prüfen, bevor etwas angelegt wird; gibt (Quelle, Ziel unter static/) zurück."""
    quelle = os.path.abspath(os.path.expanduser(pfad))
    if not os.path.isfile(quelle):
        sys.exit(f"Logo nicht gefunden: {quelle}")
    if not quelle.lower().endswith(LOGO_ENDUNGEN):
        sys.exit(f"Das Logo muss ein Bild sein (erlaubt: {', '.join(LOGO_ENDUNGEN)}): {quelle}")
    ziel = f"{LOGO_ORDNER}/{sauberer_name(kurz + os.path.splitext(quelle)[1])}"
    if os.path.exists(os.path.join(PROJEKT, "static", ziel)):
        sys.exit(f"static/{ziel} gibt es schon. Anderen Namen wählen oder das Logo dort von Hand ersetzen.")
    return quelle, ziel


def main():
    """Datei anlegen, den Namen als title und auf Wunsch das Logo eintragen."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name", nargs="?", default="", help='Name des Sponsors, z. B. "Beispiel GmbH"')
    ap.add_argument("--logo", default="", help="Bilddatei mit dem Logo (PNG, JPG, WebP, GIF oder SVG)")
    ap.add_argument("--kurz", default="", help="kürzerer Dateiname statt des aus dem Namen gebildeten")
    a = ap.parse_args()
    name = a.name.strip()
    if not name:
        sys.exit('Bitte den Namen angeben, z. B.: make sponsor NAME="Beispiel GmbH"')
    kurz = kurzname(a.kurz.strip() or name)
    if not kurz:
        sys.exit(f"Aus „{name}“ lässt sich kein Dateiname bilden; bitte Buchstaben oder Ziffern verwenden.")
    datei = Path(PROJEKT, "content", "sponsor", f"{kurz}.md")
    rel = os.path.relpath(datei, PROJEKT)
    if datei.exists():
        sys.exit(f"{rel} gibt es schon. Diese Datei bearbeiten oder einen anderen Namen wählen.")
    # Logo vor dem Anlegen prüfen, damit bei einem Fehler keine halbe Arbeit liegen bleibt
    logo = logo_pruefen(a.logo, kurz) if a.logo.strip() else None

    r = subprocess.run(
        ["hugo", "new", "content", "--kind", "sponsor", f"sponsor/{kurz}.md", "--source", PROJEKT],
        check=False,
        capture_output=True,
        text=True,
    )
    if r.returncode or not datei.exists():
        sys.exit("Die Datei ließ sich nicht anlegen:\n" + (r.stderr or r.stdout))

    # Den Namen genau so eintragen, wie er angegeben wurde (die Vorlage bildet ihn sonst aus dem Dateinamen).
    text = feld_setzen(datei.read_text(encoding="utf-8"), "title", name)
    if logo:
        if logo[0].lower().endswith(".svg"):
            logo_rel, bericht = logo[1], "SVG, unverändert kopiert"
            shutil.copyfile(logo[0], os.path.join(PROJEKT, "static", logo_rel))
        else:
            logo_rel, bericht = bearbeiten(logo[0], logo[1], probe=False, neu=True)
        text = feld_setzen(text, "logo", logo_rel)
    datei.write_text(text, encoding="utf-8")

    print(f"Angelegt: {rel} (Profilseite /sponsor/{kurz}/)")
    if logo:
        print(f"Logo: static/{logo_rel} ({bericht}), im Feld logo eingetragen")
        print(f"Jetzt {rel} ausfüllen, mindestens stufe und website; dann: make pruefen")
    else:
        print(f"Jetzt {rel} ausfüllen, mindestens stufe, logo und website; dann: make pruefen")


if __name__ == "__main__":
    main()
