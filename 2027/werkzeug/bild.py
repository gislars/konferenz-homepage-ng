#!/usr/bin/env python3
"""
Bringt Bilder auf die Bildregeln der Website: Größe, Dateigröße, Dateiname.

Neues Bild aufnehmen (verkleinern, sauber benennen, ablegen):
    python3 werkzeug/bild.py ~/Downloads/Foto Max.JPG --nach static/team/img
Alle Bilder unter static/ prüfen und anpassen (make bilder):
    python3 werkzeug/bild.py static
Nur anzeigen, was passieren würde:
    python3 werkzeug/bild.py static --probe

Was passiert:
  * zu große Bilder werden verkleinert (Grenzen in REGELN), Fotos als JPEG komprimiert
  * Metadaten (Kamera, GPS-Ort) werden entfernt, die Drehung aus dem Foto übernommen
  * Dateinamen werden klein geschrieben, Umlaute ersetzt, Leer- und Unterstriche zu Bindestrichen
  * wird eine Datei umbenannt, passen sich alle Verweise in content/, data/, assets/ und layouts/ an
"""

import argparse
import glob
import io
import os
from pathlib import Path
import re
import shutil
import sys

from PIL import Image, ImageOps

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Bildregeln: Ordner unter static/ -> (längste Seite in Pixeln, Bezeichnung). Der erste passende Eintrag gilt.
REGELN = [
    ("team/img/", 600, "Teamfoto, wird 180 px groß gezeigt"),
    ("img/s/", 1200, "Sponsorenlogo"),
    ("", 2000, "Bild"),
]
FOTO_ORDNER = ("team/img/",)  # hier werden PNG-Fotos ohne Transparenz zu JPEG
KB_ZIEL = 300  # darüber warnt make pruefen
KB_GRENZE = 1000  # darüber ist es ein Fehler
JPEG_QUALITAET = 82
BILDENDUNGEN = (".jpg", ".jpeg", ".png", ".webp", ".gif")
VERWEIS_ORDNER = ("content", "data", "assets", "layouts")


def regel(rel):
    """Zielgröße in Pixeln und Name der Regel für einen Pfad unter static/."""
    for ordner, px, name in REGELN:
        if rel.startswith(ordner):
            return px, name
    return REGELN[-1][1:]


def sauberer_name(name):
    """Dateiname nach den Bildregeln: klein, ohne Umlaute und Sonderzeichen."""
    stamm, endung = os.path.splitext(name)
    stamm = stamm.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("é", "e"), ("è", "e")):
        stamm = stamm.replace(a, b)
    stamm = re.sub(r"[^a-z0-9]+", "-", stamm).strip("-") or "bild"
    endung = endung.lower().replace(".jpeg", ".jpg")
    return stamm + endung


def ist_foto(img):
    """Keine Transparenz und viele Farben: als JPEG speichern."""
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        alpha = img.convert("RGBA").getchannel("A")
        if alpha.getextrema()[0] < 255:
            return False
    farben = img.convert("RGB").resize((200, 200)).getcolors(200 * 200)
    return farben is None or len(farben) > 4000


def bearbeiten(quelle, ziel_rel, probe):
    """Verkleinert quelle und speichert nach static/ziel_rel. Gibt den tatsächlichen relativen Pfad zurück."""
    px, art = regel(ziel_rel)
    img = Image.open(quelle)
    img = ImageOps.exif_transpose(img)
    groesser = max(img.size) > px
    if groesser:
        img.thumbnail((px, px), Image.LANCZOS)
    stamm, endung = os.path.splitext(ziel_rel)
    if ziel_rel.startswith(FOTO_ORDNER) and endung in (".png", ".gif", ".webp") and ist_foto(img):
        endung = ".jpg"  # Foto ohne Transparenz: JPEG ist viel kleiner
    puffer = io.BytesIO()
    if endung == ".jpg":
        img.convert("RGB").save(puffer, "JPEG", quality=JPEG_QUALITAET, optimize=True, progressive=True)
    elif endung == ".webp":
        img.save(puffer, "WEBP", quality=JPEG_QUALITAET)
    else:
        img.save(puffer, "PNG", optimize=True)
        if puffer.tell() > min(KB_ZIEL * 1024, os.path.getsize(quelle)):  # Logos vertragen eine Farbpalette gut
            palette = io.BytesIO()
            img.convert("RGBA").quantize(256, method=Image.Quantize.FASTOCTREE).save(palette, "PNG", optimize=True)
            if palette.tell() < puffer.tell():
                puffer = palette
    neu_rel = stamm + endung
    alt_kb = os.path.getsize(quelle) // 1024
    neu_kb = puffer.tell() // 1024
    # nicht verkleinert und kaum kleiner: Datei unverändert lassen (höchstens umbenennen)
    if (
        not groesser
        and neu_kb >= alt_kb * 0.9
        and endung == os.path.splitext(quelle)[1].lower().replace(".jpeg", ".jpg")
    ):
        return ziel_rel, None
    bericht = f"{art}: {img.size[0]}×{img.size[1]} px, {alt_kb} → {neu_kb} KB"
    if not probe:
        os.makedirs(os.path.dirname(f"{PROJEKT}/static/{neu_rel}"), exist_ok=True)
        Path(f"{PROJEKT}/static/{neu_rel}").write_bytes(puffer.getvalue())
    return neu_rel, bericht


def verweise_ersetzen(alt_rel, neu_rel, probe):
    """Ersetzt alt_rel durch neu_rel in allen Textdateien des Projekts. Gibt die Anzahl geänderter Dateien zurück."""
    n = 0
    for ordner in VERWEIS_ORDNER:
        for p in glob.glob(f"{PROJEKT}/{ordner}/**/*", recursive=True):
            if not os.path.isfile(p) or not p.endswith((".md", ".yaml", ".yml", ".csv", ".html", ".toml", ".css")):
                continue
            s = Path(p).read_text(encoding="utf-8")
            neu = re.sub(rf"(?<![\w.-]){re.escape(alt_rel)}(?![\w.-])", neu_rel, s)
            if neu != s:
                n += 1
                if not probe:
                    Path(p).write_text(neu, encoding="utf-8")
    return n


def main():
    """Bilder auf die Bildregeln bringen; Aufruf über make bilder."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pfade", nargs="+", help="Bilddateien oder Ordner")
    ap.add_argument("--nach", help="Zielordner unter static/ für neue Bilder, z. B. static/team/img")
    ap.add_argument("--probe", action="store_true", help="nur anzeigen, nichts ändern")
    a = ap.parse_args()

    dateien = []
    for p in a.pfade:
        if os.path.isdir(p):
            dateien += [f for f in glob.glob(f"{p}/**/*", recursive=True) if f.lower().endswith(BILDENDUNGEN)]
        elif p.lower().endswith(BILDENDUNGEN):
            dateien.append(p)
        else:
            sys.exit(f"Kein Bild: {p}")
    static = os.path.join(PROJEKT, "static")
    for datei in sorted(dateien):
        quelle = os.path.abspath(datei)
        if a.nach:
            ziel_ordner = os.path.relpath(os.path.abspath(a.nach), static)
            if ziel_ordner.startswith(".."):
                sys.exit("--nach muss ein Ordner unter static/ sein")
            alt_rel = None
        elif quelle.startswith(static + os.sep):
            ziel_ordner = os.path.dirname(os.path.relpath(quelle, static))
            alt_rel = os.path.relpath(quelle, static)
        else:
            sys.exit(f"{quelle} liegt nicht unter static/; mit --nach einen Zielordner angeben")
        ziel_rel = os.path.join(ziel_ordner, sauberer_name(os.path.basename(quelle))).lstrip("./")
        if (
            alt_rel != ziel_rel
            and os.path.exists(f"{static}/{ziel_rel}")
            and alt_rel is not None
            and os.path.abspath(f"{static}/{ziel_rel}") != quelle
            and ziel_rel.lower() != alt_rel.lower()
        ):
            print(f"ÜBERSPRUNGEN {alt_rel}: {ziel_rel} gibt es schon")
            continue
        neu_rel, bericht = bearbeiten(quelle, ziel_rel, a.probe)
        umbenannt = alt_rel is not None and neu_rel != alt_rel
        if not bericht and not umbenannt:
            continue
        zeile = f"{alt_rel or quelle} → {neu_rel}" if umbenannt or not alt_rel else alt_rel
        if bericht:
            zeile += f"  ({bericht})"
        if umbenannt:
            n = verweise_ersetzen(alt_rel, neu_rel, a.probe)
            zeile += f"; Verweise in {n} Datei(en) angepasst"
            if not a.probe and os.path.abspath(f"{static}/{neu_rel}") != quelle:
                if not bericht:  # nur umbenennen
                    shutil.move(quelle, f"{static}/{neu_rel}")
                else:
                    os.remove(quelle)
        print(("PROBE " if a.probe else "") + zeile)
    if a.nach and not a.probe:
        print("Fertig. Pfad für Markdown oder Daten: der Teil nach static/, z. B. " + neu_rel)


if __name__ == "__main__":
    main()
