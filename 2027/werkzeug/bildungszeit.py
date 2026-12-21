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
Listen daraus. Danach: make pruefen.
"""

import argparse
import datetime
import os
from pathlib import Path
import re
import shutil
import sys

from bild import kurzname

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATEI = os.path.join(PROJEKT, "data", "bildungszeit.yaml")
STATUS = ("anerkannt", "beantragt", "abgelehnt", "kein_antrag", "")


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


def feld_setzen(zeilen, von, bis, feld, wert):
    """Das Feld im Eintrag ersetzen (Zeile „  feld: …“)."""
    for i in range(von, bis):
        if re.match(rf"^\s+{feld}:", zeilen[i]):
            zeilen[i] = f'  {feld}: "{wert}"\n'
            return
    sys.exit(f"Im Eintrag fehlt die Zeile „{feld}:“; bitte in data/bildungszeit.yaml ergänzen.")


def main():
    """Eintrag des Landes ändern und den Bescheid ablegen."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("land", nargs="?", default="", help="Bundesland, z. B. Thüringen")
    ap.add_argument("--status", default=None, help="anerkannt, beantragt, abgelehnt, kein_antrag oder leer")
    ap.add_argument("--bescheid", default="", help="PDF mit dem Anerkennungsbescheid")
    a = ap.parse_args()
    if not a.land.strip():
        sys.exit(
            "Bitte ein Bundesland angeben, z. B.: make bildungszeit LAND=Thüringen BESCHEID=~/Downloads/bescheid.pdf"
        )
    bescheid = a.bescheid.strip()
    status = a.status.strip() if a.status is not None and (a.status.strip() or not bescheid) else None
    if status is None and not bescheid:
        sys.exit("Bitte STATUS=… (anerkannt, beantragt, abgelehnt, kein_antrag) oder BESCHEID=… (PDF) angeben.")
    if status is None:
        status = "anerkannt"
    if status not in STATUS:
        sys.exit(f"STATUS „{status}“ gibt es nicht; möglich: anerkannt, beantragt, abgelehnt, kein_antrag")
    if bescheid and status != "anerkannt":
        sys.exit("Ein Bescheid gehört nur zu STATUS=anerkannt.")

    vorher = Path(DATEI).read_text(encoding="utf-8")
    zeilen = vorher.splitlines(keepends=True)
    von, bis, land = block_finden(zeilen, a.land.strip())

    ziel = ""
    if bescheid:
        quelle = os.path.abspath(os.path.expanduser(bescheid))
        if not os.path.isfile(quelle):
            sys.exit(f"Bescheid nicht gefunden: {quelle}")
        if not quelle.lower().endswith(".pdf"):
            sys.exit(f"Der Bescheid muss ein PDF sein: {quelle}")
        ziel = f"data/{datetime.date.today():%Y-%m-%d}-bescheid-bildungszeit-{kurzname(land)}.pdf"
        pfad = os.path.join(PROJEKT, "static", ziel)
        ersetzt = os.path.exists(pfad)
        os.makedirs(os.path.dirname(pfad), exist_ok=True)
        shutil.copyfile(quelle, pfad)
        print(f"Bescheid: static/{ziel}" + ("  (ersetzt die vorhandene Datei)" if ersetzt else ""))

    alt = next(
        (z.split(":", 1)[1].strip().strip('"') for z in zeilen[von:bis] if z.strip().startswith("bescheid:")), ""
    )
    feld_setzen(zeilen, von, bis, "status", status)
    if ziel:
        feld_setzen(zeilen, von, bis, "bescheid", ziel)
    elif status != "anerkannt":
        feld_setzen(zeilen, von, bis, "bescheid", "")
    if "".join(zeilen) == vorher and not ziel:
        print(f"{land} steht schon auf „{status}“; nichts geändert.")
        return
    Path(DATEI).write_text("".join(zeilen), encoding="utf-8")
    neu = ziel or (alt if status == "anerkannt" else "")
    print(f"{land}: {status or '(leer, erscheint nirgends)'}" + (f", Bescheid static/{neu}" if neu else ""))
    if alt and alt != neu:
        print(f"Der alte Bescheid static/{alt} wird nicht mehr verlinkt; löschen, wenn er nicht mehr gebraucht wird.")
    if status == "anerkannt" and not neu:
        print("Noch ohne Bescheid: sobald das PDF da ist, mit BESCHEID=… nachtragen.")
    print("Weiter: make pruefen, dann ansehen unter /anmeldung/bildungszeit/")


if __name__ == "__main__":
    main()
