#!/usr/bin/env python3
"""
Herausfinden, in welcher Datei ein Text der Website steht (make finden).

Aufruf im Jahrgangsordner:
    make finden TEXT="Garderobe"
    make finden TEXT="Tippfehler im Satz"
    (oder: python3 werkzeug/finden.py "Garderobe")

Sucht ohne Rücksicht auf Groß- und Kleinschreibung in den Texten (content/), Daten (data/) und zuletzt in den
Vorlagen (layouts/: Startseite, Fußzeile, Seitenleiste) und zeigt Datei, Zeile und, bei Texten, die Adresse
der Seite. Bei einer Meldung „Tippfehler auf der Seite …“ ein paar Wörter aus dem Satz nehmen, nicht den ganzen
Absatz (Links und Formatierung stehen in der Datei anders da).
"""

import argparse
import glob
import os
from pathlib import Path
import re

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def adresse(rel):
    """Adresse der Seite zu einer Datei in content/, z. B. content/anmeldung/_index.md -> /anmeldung/."""
    if not rel.startswith("content/") or rel.startswith("content/bausteine/"):
        return ""
    pfad = rel.removeprefix("content").removesuffix(".md")
    pfad = re.sub(r"/_?index$", "", pfad)
    return pfad.rstrip("/") + "/"


def main():
    """Treffer ausgeben, Texte vor Daten."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("text", nargs="?", default="", help="ein paar Wörter, wie sie auf der Seite stehen")
    a = ap.parse_args()
    gesucht = " ".join(a.text.split())
    if len(gesucht) < 3:
        # kein Fehler: make soll nicht „Fehler 1“ melden, nur weil die Suche zu kurz war
        print('Bitte ein paar Wörter angeben (mindestens 3 Zeichen), z. B.: make finden TEXT="Garderobe"')
        return
    # Leerraum und Zeilenumbrüche in der Datei zählen wie ein Leerzeichen
    muster = re.compile(r"\s+".join(re.escape(w) for w in gesucht.split()), re.IGNORECASE)
    dateien = (
        sorted(glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True))
        + sorted(glob.glob(f"{PROJEKT}/data/*.yaml"))
        + sorted(glob.glob(f"{PROJEKT}/layouts/**/*.html", recursive=True))
    )
    treffer = 0
    for p in dateien:
        rel = os.path.relpath(p, PROJEKT)
        text = Path(p).read_text(encoding="utf-8")
        zeilen = sorted({text.count("\n", 0, m.start()) + 1 for m in muster.finditer(text)})
        for zeile in zeilen:
            inhalt = text.splitlines()[zeile - 1].strip()
            seite = adresse(rel)
            zusatz = f"  (Seite {seite})" if seite else ""
            if rel.startswith("layouts/"):
                zusatz = "  (Vorlage: Änderung mit dem Orgateam absprechen, siehe CONTRIBUTING.md)"
            print(f"{rel}:{zeile}{zusatz}")
            print(f"    {inhalt[:150]}{'…' if len(inhalt) > 150 else ''}")
            treffer += 1
    if not treffer:
        print(f"„{gesucht}“ steht in keiner Datei in content/, data/ oder layouts/.")
        print("- Weniger Wörter nehmen: ein Link oder **fett** steht in der Datei anders da als auf der Seite.")
        print("- Einen Wortteil nehmen: „aufge“ findet auch „aufgebaut“, „Aufbau“ findet es nicht.")
        print(
            "- Datum, Preise, Fristen und Zahlen wie die Helferstunden stehen in data/konferenz.yaml "
            "(z. B. 2027-03-09)."
        )
        return
    print(f"{treffer} Treffer. Die Datei bearbeiten, dann: make pruefen")


if __name__ == "__main__":
    main()
