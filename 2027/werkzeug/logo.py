#!/usr/bin/env python3
"""
Logo eines Sponsors oder Partners tauschen (make logo).

Aufruf im Jahrgangsordner:
    make logo KURZ=beispiel-gmbh LOGO="~/Downloads/Logo neu.png"
    (oder: python3 werkzeug/logo.py beispiel-gmbh --logo ~/Downloads/logo.png)

KURZ ist der Dateiname der Sponsorendatei ohne .md (content/sponsor/beispiel-gmbh.md). Das neue Logo wird wie
bei werkzeug/bild.py aufbereitet (SVG unverändert), als static/img/s/KURZ.png (bzw. .jpg, .svg …) abgelegt und
im Feld logo eingetragen. Das alte Logo wird gelöscht, wenn es keine andere Datei mehr nutzt (Git hebt es auf).
"""

import argparse
import difflib
import glob
import os
from pathlib import Path
import re
import shutil
import sys

from sponsor import LOGO_ENDUNGEN, LOGO_ORDNER

from bild import bearbeiten, kurzname, sauberer_name

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def noch_benutzt(pfad, ausser):
    """Nennt eine andere Datei in content/ oder data/ den Pfad noch?"""
    for p in glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True) + glob.glob(f"{PROJEKT}/data/*.yaml"):
        if os.path.abspath(p) != os.path.abspath(ausser) and pfad in Path(p).read_text(encoding="utf-8"):
            return os.path.relpath(p, PROJEKT)
    return None


def main():
    """Neues Logo ablegen, eintragen und das alte aufräumen."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kurz", nargs="?", default="", help="Dateiname der Sponsorendatei ohne .md, z. B. beispiel-gmbh")
    ap.add_argument("--logo", default="", help="neues Logo (PNG, JPG, WebP, GIF oder SVG)")
    a = ap.parse_args()
    kurz = kurzname(a.kurz.strip().removesuffix(".md").split("/")[-1])
    if not kurz or not a.logo.strip():
        sys.exit('Bitte KURZ und LOGO angeben, z. B.: make logo KURZ=beispiel-gmbh LOGO="~/Downloads/Logo neu.png"')
    datei = Path(PROJEKT, "content", "sponsor", f"{kurz}.md")
    if not datei.exists():
        alle = [Path(p).stem for p in glob.glob(f"{PROJEKT}/content/sponsor/*.md") if not p.endswith("_index.md")]
        tipp = difflib.get_close_matches(kurz, alle, n=3, cutoff=0.4)
        sys.exit(
            f"content/sponsor/{kurz}.md gibt es nicht."
            + (f" Gemeint: {', '.join(tipp)}?" if tipp else f" Vorhanden: {', '.join(sorted(alle))}")
        )
    quelle = os.path.abspath(os.path.expanduser(a.logo.strip()))
    if not os.path.isfile(quelle):
        sys.exit(f"Logo nicht gefunden: {quelle}")
    if not quelle.lower().endswith(LOGO_ENDUNGEN):
        sys.exit(f"Das Logo muss ein Bild sein (erlaubt: {', '.join(LOGO_ENDUNGEN)}): {quelle}")

    text = datei.read_text(encoding="utf-8")
    # logo: "img/s/x.png"  # Kommentar  – auch ohne Anführungszeichen (ältere Dateien)
    m = re.search(r'^logo:[ \t]*"?([^"#\n]*?)"?[ \t]*(#.*)?$', text, flags=re.MULTILINE)
    if not m:
        sys.exit(f'In content/sponsor/{kurz}.md fehlt die Zeile logo: ""; bitte aus archetypes/sponsor.md ergänzen.')
    alt = m.group(1).strip()
    ziel = f"{LOGO_ORDNER}/{sauberer_name(kurz + os.path.splitext(quelle)[1])}"
    if quelle.lower().endswith(".svg"):
        neu, bericht = ziel, "SVG, unverändert kopiert"
        shutil.copyfile(quelle, os.path.join(PROJEKT, "static", neu))
    else:
        neu, bericht = bearbeiten(quelle, ziel, False, neu=True)
    kommentar = f"  {m.group(2)}" if m.group(2) else ""
    datei.write_text(text[: m.start()] + f'logo: "{neu}"{kommentar}' + text[m.end() :], encoding="utf-8")
    print(f"Logo: static/{neu}  ({bericht}), eingetragen in content/sponsor/{kurz}.md")

    alt_pfad = os.path.join(PROJEKT, "static", alt) if alt else ""
    if alt and alt != neu and os.path.isfile(alt_pfad):
        andere = noch_benutzt(alt, datei)
        if andere:
            print(f"Das alte Logo static/{alt} bleibt, {andere} nutzt es noch.")
        else:
            os.remove(alt_pfad)
            print(f"Altes Logo static/{alt} gelöscht (Git hebt es auf).")
    stufe = re.search(r'^stufe:[ \t]*"?([^"#\n]*?)"?[ \t]*(#.*)?$', text, flags=re.MULTILINE)
    if stufe and stufe.group(1).strip() in ("Veranstalter", "Kooperation"):
        print("Weiter: make pruefen, dann ansehen auf der Startseite (Veranstalter und Partner stehen oben)")
    else:
        print("Weiter: make pruefen, dann ansehen unter /sponsoren/")


if __name__ == "__main__":
    main()
