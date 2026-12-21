#!/usr/bin/env python3
"""
Stand der Bildungszeit für ein Bundesland eintragen, auf Wunsch mit Anerkennungsbescheid (make bildungszeit).

Aufruf im Jahrgangsordner:
    make bildungszeit LAND=Thüringen BESCHEID="~/Downloads/Bescheid Thüringen.pdf"
    make bildungszeit LAND=Hessen STATUS=abgelehnt
    (oder: python3 werkzeug/bildungszeit.py Thüringen --bescheid ~/Downloads/bescheid.pdf)

Mit BESCHEID wird das PDF nach static/data/ kopiert (Name: Datum von heute, „bescheid-bildungszeit“ und das Land,
z. B. data/2027-01-15-bescheid-bildungszeit-thueringen.pdf) und das Land auf „anerkannt“ gesetzt.
Mit STATUS nur den Stand ändern: anerkannt, beantragt, abgelehnt, kein_antrag oder leer (erscheint nirgends).
Geändert wird nur der Eintrag des Landes in data/bildungszeit.yaml; die Seite /anmeldung/bildungszeit/ baut ihre
Listen daraus. Alles wird geprüft, bevor etwas geschrieben wird. Danach: make pruefen.
"""

import argparse
import datetime
import os
from pathlib import Path
import shutil
import sys

from gemeinsam import feld_setzen, PROJEKT

from bild import kurzname

DATEI = os.path.join(PROJEKT, "data", "bildungszeit.yaml")
STATUS = ("anerkannt", "beantragt", "abgelehnt", "kein_antrag", "leer")  # leer: Feld leer, erscheint nirgends
STATUS_TEXT = "anerkannt, beantragt, abgelehnt, kein_antrag oder leer"


def block_finden(zeilen, land):
    """Zeilennummern (von, bis) des Eintrags zum Land; Groß-/Kleinschreibung und ue/ü egal."""
    gesucht = kurzname(land)
    starts = [i for i, z in enumerate(zeilen) if z.startswith("- land:")]
    namen = []
    for n, i in enumerate(starts):
        name = zeilen[i].split(":", 1)[1].strip().strip('"')
        namen.append(name)
        if kurzname(name) == gesucht:
            ende = starts[n + 1] if n + 1 < len(starts) else len(zeilen)
            return i, ende, name
    sys.exit(f"Bundesland „{land}“ gibt es in data/bildungszeit.yaml nicht. Möglich: {', '.join(namen)}")


def feld(block, name, wert, land):
    """Das Feld im Eintrag des Landes setzen; fehlt die Zeile, mit Meldung enden (noch ist nichts geschrieben)."""
    neu = feld_setzen(block, name, wert, einzug="  ")
    if neu is None:
        sys.exit(f"Im Eintrag „{land}“ fehlt die Zeile „  {name}:“; bitte in data/bildungszeit.yaml ergänzen.")
    return neu


def main():
    """Eintrag des Landes ändern und den Bescheid ablegen."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("land", nargs="?", default="", help="Bundesland, z. B. Thüringen")
    ap.add_argument("--status", default=None, help=STATUS_TEXT)
    ap.add_argument("--bescheid", default="", help="PDF mit dem Anerkennungsbescheid")
    a = ap.parse_args()
    if not a.land.strip():
        sys.exit(
            "Bitte ein Bundesland angeben, z. B.: make bildungszeit LAND=Thüringen BESCHEID=~/Downloads/bescheid.pdf"
        )
    bescheid = a.bescheid.strip()
    status = a.status.strip() if a.status is not None and (a.status.strip() or not bescheid) else None
    if status is None and not bescheid:
        sys.exit(f"Bitte STATUS=… ({STATUS_TEXT}) oder BESCHEID=… (PDF) angeben.")
    if status is None:
        status = "anerkannt"
    status = status or "leer"  # STATUS= ohne Wert heißt leer
    if status not in STATUS:
        sys.exit(f"STATUS „{status}“ gibt es nicht; möglich: {STATUS_TEXT}")
    if bescheid and status != "anerkannt":
        sys.exit("Ein Bescheid gehört nur zu STATUS=anerkannt.")

    vorher = Path(DATEI).read_text(encoding="utf-8")
    zeilen = vorher.splitlines(keepends=True)
    von, bis, land = block_finden(zeilen, a.land.strip())

    quelle = ziel = ""
    if bescheid:
        quelle = os.path.abspath(os.path.expanduser(bescheid))
        if not os.path.isfile(quelle):
            sys.exit(f"Bescheid nicht gefunden: {quelle}")
        if not quelle.lower().endswith(".pdf"):
            sys.exit(f"Der Bescheid muss ein PDF sein: {quelle}")
        ziel = f"data/{datetime.date.today():%Y-%m-%d}-bescheid-bildungszeit-{kurzname(land)}.pdf"

    # erst alles im Speicher ändern; fehlt eine Zeile, endet das Skript, bevor etwas geschrieben ist
    block = "".join(zeilen[von:bis])
    alt = next(
        (z.split(":", 1)[1].strip().strip('"') for z in zeilen[von:bis] if z.strip().startswith("bescheid:")), ""
    )
    wert = "" if status == "leer" else status
    block = feld(block, "status", wert, land)
    if ziel:
        block = feld(block, "bescheid", ziel, land)
    elif status != "anerkannt":
        block = feld(block, "bescheid", "", land)
    neu_text = "".join(zeilen[:von]) + block + "".join(zeilen[bis:])
    if neu_text == vorher and not ziel:
        print(f"{land} steht schon auf „{status}“; nichts geändert.")
        return

    if ziel:
        pfad = os.path.join(PROJEKT, "static", ziel)
        ersetzt = os.path.exists(pfad)
        os.makedirs(os.path.dirname(pfad), exist_ok=True)
        shutil.copyfile(quelle, pfad)
        print(f"Bescheid: static/{ziel}" + ("  (ersetzt die vorhandene Datei)" if ersetzt else ""))
    Path(DATEI).write_text(neu_text, encoding="utf-8")
    neu = ziel or (alt if status == "anerkannt" else "")
    print(
        f"{land}: {'(leer, erscheint nirgends)' if status == 'leer' else status}"
        + (f", Bescheid static/{neu}" if neu else "")
    )
    if alt and alt != neu:
        print(f"Der alte Bescheid static/{alt} wird nicht mehr verlinkt; löschen, wenn er nicht mehr gebraucht wird.")
    if status == "anerkannt" and not neu:
        print("Noch ohne Bescheid: sobald das PDF da ist, mit BESCHEID=… nachtragen.")
    print("Weiter: make pruefen, dann ansehen unter /anmeldung/bildungszeit/")


if __name__ == "__main__":
    main()
