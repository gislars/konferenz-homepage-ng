#!/usr/bin/env python3
"""
Person im Team eintragen, auf Wunsch gleich mit Foto, oder das Foto einer Person tauschen (make team).

Aufruf im Jahrgangsordner:
    make team NAME="Vorname Nachname" ROLLE="Programmkomitee" FOTO="~/Downloads/IMG_2041.jpg"
    make team NAME="Vorname Nachname" ROLLE="LOC" LINK="https://www.beispiel.de/"
    make team NAME="Vorname Nachname" FOTO="~/Downloads/foto-neu.jpg"   (Person steht schon drin: Foto tauschen)
    (oder: python3 werkzeug/team.py "Vorname Nachname" --rolle "LOC" --foto ~/Downloads/foto.jpg)

Das Foto wird wie bei werkzeug/bild.py aufbereitet (verkleinert, Ort und Kameradaten entfernt) und unter dem Namen
der Person nach static/team/img/ gelegt (z. B. team/img/vorname-nachname.jpg). Ein neuer Eintrag kommt in
data/team.yaml ans Ende der Personen, vor die Zeile „# Teams“ (Teams wie die Videoaufzeichnung bleiben unten).
Steht die Person schon drin, wird nur das Foto getauscht und im Feld foto eingetragen; das alte Foto wird
gelöscht, wenn es keine andere Datei mehr nutzt (Git hebt es auf).
Ohne Foto erscheint das Konferenzlogo. Rolle, Link, Reihenfolge ändern oder Person entfernen: von Hand in
data/team.yaml. Alles wird geprüft, bevor etwas geschrieben wird.
"""

import argparse
import os
from pathlib import Path
import re
import sys

from gemeinsam import feld_setzen, noch_benutzt, PROJEKT, yaml_text
import yaml

from bild import bearbeiten, BILDENDUNGEN, lesbar, sauberer_name

DATEI = os.path.join(PROJEKT, "data", "team.yaml")
MARKE = "# Teams"  # Zeile in data/team.yaml, vor der neue Personen eingefügt werden


def foto_pruefen(pfad):
    """Fotodatei prüfen, bevor etwas geschrieben wird; gibt den vollen Pfad zurück."""
    quelle = os.path.abspath(os.path.expanduser(pfad))
    if not os.path.isfile(quelle):
        sys.exit(f"Foto nicht gefunden: {quelle}")
    if not quelle.lower().endswith(BILDENDUNGEN):
        sys.exit(f"Das Foto muss ein Bild sein (erlaubt: {', '.join(BILDENDUNGEN)}): {quelle}")
    lesbar(quelle)
    return quelle


def eintrag_finden(zeilen, name):
    """Anfang und Ende (exklusiv) des Eintrags mit diesem Namen, egal ob mit oder ohne Anführungszeichen."""
    for i, z in enumerate(zeilen):
        if not z.startswith("- name:"):
            continue
        try:
            wert = (yaml.safe_load(z[2:]) or {}).get("name")
        except yaml.YAMLError:
            continue
        if str(wert).strip() == name:
            ende = i + 1
            while ende < len(zeilen) and zeilen[ende].startswith("  "):
                ende += 1
            return i, ende
    return None, None


def foto_tauschen(zeilen, von, bis, name, quelle):
    """Neues Foto ablegen, im Eintrag eintragen und das alte aufräumen."""
    block = "".join(zeilen[von:bis])
    alt = (yaml.safe_load(block) or [{}])[0].get("foto") or ""
    ziel = "team/img/" + sauberer_name(name + os.path.splitext(quelle)[1])
    foto, bericht = bearbeiten(quelle, ziel, False, neu=True)
    neu_block = feld_setzen(block, "foto", foto, einzug="  ")
    if neu_block is None:  # noch kein Feld foto: nach rolle (sonst nach name) einfügen
        teil = zeilen[von:bis]
        nach = next((k + 1 for k, z in enumerate(teil) if z.startswith("  rolle:")), 1)
        teil.insert(nach, f"  foto: {yaml_text(foto)}\n")
        neu_block = "".join(teil)
    neu_text = "".join(zeilen[:von]) + neu_block + "".join(zeilen[bis:])
    Path(DATEI).write_text(neu_text, encoding="utf-8")
    print(f"Foto: static/{foto}  ({bericht}), eingetragen bei {name} in data/team.yaml")
    alt_pfad = os.path.join(PROJEKT, "static", alt) if alt else ""
    if alt and alt != foto and os.path.isfile(alt_pfad):
        andere = noch_benutzt(alt, DATEI) or ("data/team.yaml" if alt in neu_text else None)
        if andere:
            print(f"Das alte Foto static/{alt} bleibt, {andere} nutzt es noch.")
        else:
            os.remove(alt_pfad)
            print(f"Altes Foto static/{alt} gelöscht (Git hebt es auf).")
    print("Weiter: make pruefen, dann ansehen unter /team/")


def main():
    """Eintrag in data/team.yaml einfügen oder das Foto einer eingetragenen Person tauschen."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name", nargs="?", default="", help='Name, wie er auf der Seite steht, z. B. "Vorname Nachname"')
    ap.add_argument("--rolle", default="", help="Rolle, kurz; mehrere mit Komma")
    ap.add_argument("--foto", default="", help="Foto (JPG, PNG, WebP), z. B. vom Handy")
    ap.add_argument("--link", default="", help="Website oder Profil (freiwillig)")
    a = ap.parse_args()
    name, rolle, link, foto = a.name.strip(), a.rolle.strip(), a.link.strip(), a.foto.strip()
    if not name:
        sys.exit('Bitte NAME angeben, z. B.: make team NAME="Vorname Nachname" ROLLE="LOC" FOTO=~/foto.jpg')
    text = Path(DATEI).read_text(encoding="utf-8")
    zeilen = text.splitlines(keepends=True)

    von, bis = eintrag_finden(zeilen, name)
    if von is not None:
        if not foto:
            sys.exit(
                f'{name} steht schon in data/team.yaml. Foto tauschen: make team NAME="{name}" FOTO=…; '
                "Rolle und Link dort von Hand ändern."
            )
        if rolle or link:
            sys.exit(
                f"{name} steht schon in data/team.yaml; make team tauscht dann nur das Foto. "
                "Ohne ROLLE und LINK aufrufen und beides von Hand in data/team.yaml ändern."
            )
        foto_tauschen(zeilen, von, bis, name, foto_pruefen(foto))
        return

    if not rolle:
        sys.exit(
            f'{name} steht noch nicht im Team. Bitte auch ROLLE angeben, z. B.: make team NAME="{name}" ROLLE="LOC"'
        )
    if link and not link.startswith(("https://", "http://")):
        sys.exit(f"LINK muss mit https:// beginnen: {link}")
    quelle = foto_pruefen(foto) if foto else ""

    # alles geprüft, jetzt schreiben: erst das Foto, dann der Eintrag
    foto_rel = ""
    if quelle:
        ziel = "team/img/" + sauberer_name(name + os.path.splitext(quelle)[1])
        foto_rel, bericht = bearbeiten(quelle, ziel, False, neu=True)
        print(f"Foto: static/{foto_rel}  ({bericht})")
    eintrag = f"- name: {yaml_text(name)}\n  rolle: {yaml_text(rolle)}\n"
    if foto_rel:
        eintrag += f"  foto: {yaml_text(foto_rel)}\n"
    if link:
        eintrag += f"  link: {yaml_text(link)}\n"
    marke = next((i for i, z in enumerate(zeilen) if re.match(re.escape(MARKE) + r"\b", z)), None)
    if marke is None:
        text = text.rstrip("\n") + "\n\n" + eintrag
    else:
        text = "".join(zeilen[:marke]) + eintrag + "\n" + "".join(zeilen[marke:])
    Path(DATEI).write_text(text, encoding="utf-8")
    print(f"{name} steht jetzt in data/team.yaml" + ("" if marke is None else " (am Ende der Personen)"))
    if not foto_rel:
        print(f'Ohne Foto erscheint das Konferenzlogo. Foto nachtragen: make team NAME="{name}" FOTO=…')
    print("Weiter: make pruefen, dann ansehen unter /team/")


if __name__ == "__main__":
    main()
