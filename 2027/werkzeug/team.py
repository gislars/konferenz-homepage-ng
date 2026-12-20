#!/usr/bin/env python3
"""
Person im Team eintragen, auf Wunsch gleich mit Foto (make team).

Aufruf im Jahrgangsordner:
    make team NAME="Vorname Nachname" ROLLE="Programmkomitee" FOTO="~/Downloads/IMG_2041.jpg"
    make team NAME="Vorname Nachname" ROLLE="LOC" LINK="https://www.beispiel.de/"
    (oder: python3 werkzeug/team.py "Vorname Nachname" --rolle "LOC" --foto ~/Downloads/foto.jpg)

Das Foto wird wie bei werkzeug/bild.py aufbereitet (verkleinert, Ort und Kameradaten entfernt) und unter dem Namen
der Person nach static/team/img/ gelegt (z. B. team/img/vorname-nachname.jpg). Der Eintrag kommt in data/team.yaml
ans Ende der Personen, vor die Zeile „# Teams“ (Teams wie die Videoaufzeichnung bleiben unten).
Ohne Foto erscheint das Konferenzlogo. Ändern oder entfernen: von Hand in data/team.yaml.
"""

import argparse
import os
from pathlib import Path
import sys

from bild import bearbeiten, BILDENDUNGEN, sauberer_name

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATEI = os.path.join(PROJEKT, "data", "team.yaml")
MARKE = "# Teams"  # Zeile in data/team.yaml, vor der neue Personen eingefügt werden


def wert(text):
    """Text für YAML in Anführungszeichen."""
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    """Foto aufbereiten und den Eintrag in data/team.yaml einfügen."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name", nargs="?", default="", help='Name, wie er auf der Seite steht, z. B. "Vorname Nachname"')
    ap.add_argument("--rolle", default="", help="Rolle, kurz; mehrere mit Komma")
    ap.add_argument("--foto", default="", help="Foto (JPG, PNG, WebP), z. B. vom Handy")
    ap.add_argument("--link", default="", help="Website oder Profil (freiwillig)")
    a = ap.parse_args()
    name, rolle, link = a.name.strip(), a.rolle.strip(), a.link.strip()
    if not name or not rolle:
        sys.exit('Bitte NAME und ROLLE angeben, z. B.: make team NAME="Vorname Nachname" ROLLE="LOC" FOTO=~/foto.jpg')
    if link and not link.startswith(("https://", "http://")):
        sys.exit(f"LINK muss mit https:// beginnen: {link}")
    text = Path(DATEI).read_text(encoding="utf-8")
    if f"- name: {wert(name)}" in text:
        sys.exit(f"{name} steht schon in data/team.yaml; dort von Hand ändern.")

    foto = ""
    if a.foto.strip():
        quelle = os.path.abspath(os.path.expanduser(a.foto.strip()))
        if not os.path.isfile(quelle):
            sys.exit(f"Foto nicht gefunden: {quelle}")
        if not quelle.lower().endswith(BILDENDUNGEN):
            sys.exit(f"Das Foto muss ein Bild sein (erlaubt: {', '.join(BILDENDUNGEN)}): {quelle}")
        ziel = "team/img/" + sauberer_name(name + os.path.splitext(quelle)[1])
        foto, bericht = bearbeiten(quelle, ziel, False, neu=True)
        print(f"Foto: static/{foto}  ({bericht})")

    eintrag = f"- name: {wert(name)}\n  rolle: {wert(rolle)}\n"
    if foto:
        eintrag += f"  foto: {wert(foto)}\n"
    if link:
        eintrag += f"  link: {wert(link)}\n"
    zeilen = text.splitlines(keepends=True)
    marke = next((i for i, z in enumerate(zeilen) if z.startswith(MARKE)), None)
    if marke is None:
        text = text.rstrip("\n") + "\n\n" + eintrag
    else:
        text = "".join(zeilen[:marke]) + eintrag + "\n" + "".join(zeilen[marke:])
    Path(DATEI).write_text(text, encoding="utf-8")
    print(f"{name} steht jetzt in data/team.yaml" + ("" if marke is None else " (am Ende der Personen)"))
    if not foto:
        print("Ohne Foto erscheint das Konferenzlogo (Foto nachtragen: siehe AUFGABEN.md, Team).")
    print("Weiter: make pruefen, dann ansehen unter /team/")


if __name__ == "__main__":
    main()
