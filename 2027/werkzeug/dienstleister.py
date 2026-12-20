#!/usr/bin/env python3
"""
Open-Source-Engagement der Sponsoren aus dem Dienstleisterverzeichnis des FOSSGIS e.V. holen.

Aufruf im Jahrgangsordner:  make dienstleister          (oder: python3 werkzeug/dienstleister.py)
                            make dienstleister-ansehen  (nur anzeigen, nichts schreiben)

Was passiert (wie bei make fahrplan):
1. Das Verzeichnis (QUELLE) wird geladen. Ein Sponsor gilt als gefunden, wenn seine Adresse unter
   "website:" zur selben Domain gehört wie der Eintrag im Verzeichnis. Nur solche eindeutigen Treffer
   werden vorgeschlagen.
2. Neue Vorschläge werden im Seitenkopf der Sponsorenseite unter "dienstleister:" mit "aktiv: false"
   eingetragen. Auf der Website erscheint das Engagement erst, wenn die Konferenzorga "aktiv: true" setzt.
   Ein abgelehnter Vorschlag bleibt mit "aktiv: false" stehen und wird nicht noch einmal vorgeschlagen.
3. Für alle eingetragenen Sponsoren wird eine schlanke Kopie abgelegt (data/dienstleister.json):
   Name, Link zum Eintrag und die Projekte, die die Firma betreut (Maintainer) oder unterstützt
   (Contributor oder ohne Angabe). Projekte, die sie nur einsetzt (User), zählen nicht als Engagement.
   Die Website wird daraus gebaut, ohne Netz.
"""

import argparse
import datetime
import json
import os
from pathlib import Path
import re
import sys
import urllib.request

import yaml

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUELLE = "https://dienstleister.fossgis.de/api/companies.json"
EINTRAG = "https://dienstleister.fossgis.de/firma/"
ROLLE = {"maintainer": "betreut", "contributor": "unterstuetzt", None: "unterstuetzt", "": "unterstuetzt"}


def laden(url):
    """JSON von einer Adresse laden (braucht Internet)."""
    anfrage = urllib.request.Request(url, headers={"User-Agent": "FOSSGIS-Konferenzwebsite (make dienstleister)"})
    with urllib.request.urlopen(anfrage, timeout=60) as antwort:
        return json.load(antwort)


def domain(url):
    """Domain einer Adresse ohne Schema und „www.“, zum Vergleichen."""
    return re.sub(r"^(https?://)?(www\.)?", "", str(url or "").strip().lower()).split("/")[0]


def seitenkopf(pfad):
    """Text, Treffer und Felder des Seitenkopfs einer Markdown-Datei."""
    text = Path(pfad).read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?\n)---\n", text, re.DOTALL)
    return text, m, yaml.safe_load(m.group(1)) or {}


def eintragen(text, m, neu):
    """Den Block dienstleister: im Seitenkopf ersetzen (oder anhängen), alles andere bleibt unverändert."""
    zeilen = m.group(1).split("\n")[:-1]
    start = next((i for i, z in enumerate(zeilen) if z.startswith("dienstleister:")), None)
    if start is None:
        zeilen += neu
    else:
        ende = start + 1
        while ende < len(zeilen) and zeilen[ende].startswith((" ", "#")):
            ende += 1
        zeilen[start:ende] = neu
    return "---\n" + "\n".join(zeilen) + "\n---\n" + text[m.end() :]


def kopie(firma):
    """Schlanke Kopie eines Eintrags aus dem Dienstleisterverzeichnis (nur die Projekte mit Rolle)."""
    projekte = []
    for p in firma.get("projects") or []:
        rolle = ROLLE.get(p.get("type"))
        if rolle and p.get("title"):
            projekte.append({"titel": p["title"], "url": p.get("link") or "", "rolle": rolle})
    return {
        "titel": firma.get("title") or firma["name"],
        "url": EINTRAG + firma["name"],
        "projekte": sorted(projekte, key=lambda p: (p["rolle"], p["titel"].lower())),
    }


def main():
    """Dienstleisterliste holen und Sponsoren Projekte vorschlagen; Aufruf über make dienstleister."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ansehen", action="store_true", help="nur anzeigen, keine Datei ändern")
    a = ap.parse_args()

    print(f"Lade {QUELLE} …")
    try:
        firmen = {f["name"]: f for f in laden(QUELLE) if f.get("name")}
    except Exception as fehler:
        sys.exit(f"Dienstleisterverzeichnis nicht erreichbar: {fehler}")
    nach_domain = {}
    for f in firmen.values():
        nach_domain.setdefault(domain(f.get("link")), []).append(f["name"])
    print(f"{len(firmen)} Einträge im Verzeichnis\n")

    gebraucht, summe, ohne = set(), 0, []
    for d in sorted(os.listdir(f"{PROJEKT}/content/sponsor")):
        if not d.endswith(".md") or d == "_index.md":
            continue
        pfad = f"{PROJEKT}/content/sponsor/{d}"
        text, m, sk = seitenkopf(pfad)
        # nur Sponsoren mit eigener Profilseite, keine Partner, keine Entwürfe
        if (
            sk.get("stufe") in ("Veranstalter", "Kooperation", "Medienpartner")
            or sk.get("draft")
            or (sk.get("build") or {}).get("render") == "never"
        ):
            continue
        anzeige = sk.get("name") or sk.get("title")
        ort = os.path.relpath(pfad, PROJEKT)
        dl = sk.get("dienstleister") if isinstance(sk.get("dienstleister"), dict) else {}
        if dl.get("name"):
            gebraucht.add(dl["name"])
            if dl["name"] not in firmen:
                print(f"{anzeige}  ({ort})\n  „{dl['name']}“ steht nicht mehr im Verzeichnis; Eintrag prüfen\n")
            continue
        treffer = nach_domain.get(domain(sk.get("website")), []) if sk.get("website") else []
        if len(treffer) != 1:
            ohne.append(anzeige)
            continue
        name = treffer[0]
        f = kopie(firmen[name])
        gebraucht.add(name)
        summe += 1
        print(f"{anzeige}  ({ort})\n  Vorschlag: {f['titel']}, {f['url']}")
        for rolle, wort in (("betreut", "betreut"), ("unterstuetzt", "unterstützt")):
            titel = [p["titel"] for p in f["projekte"] if p["rolle"] == rolle]
            if titel:
                print(f"  {wort}: {', '.join(titel)}")
        if not f["projekte"]:
            print("  (keine Projekte als Maintainer oder Contributor angegeben)")
        print()
        if not a.ansehen:
            neu = [
                "dienstleister:  # Eintrag im Dienstleisterverzeichnis des FOSSGIS e.V.; aktiv: true zeigt das "
                "Open-Source-Engagement",
                f"  name: {name}",
                f"  aktiv: false  # Vorschlag von make dienstleister: {f['titel'].replace('#', '')}",
            ]
            Path(pfad).write_text(eintragen(text, m, neu), encoding="utf-8")

    if ohne:
        print(f"Nicht im Verzeichnis gefunden (andere Domain oder kein Eintrag): {', '.join(ohne)}")
        print(
            "Passt doch ein Eintrag, unter dienstleister: den Namen aus der Adresse …/firma/NAME von Hand eintragen.\n"
        )

    if a.ansehen:
        print(f"{summe} neue Vorschläge. Nichts geschrieben (--ansehen).")
        return
    with open(f"{PROJEKT}/data/dienstleister.json", "w", encoding="utf-8") as datei:
        hinweis = (
            'Automatisch erzeugt mit "make dienstleister". '
            "Nicht von Hand ändern, beim nächsten Lauf wird die Datei ersetzt."
        )
        json.dump(
            {
                "hinweis": hinweis,
                "quelle": QUELLE,
                "abgerufen": datetime.date.today().isoformat(),
                "firmen": {n: kopie(firmen[n]) for n in sorted(gebraucht) if n in firmen},
            },
            datei,
            ensure_ascii=False,
            indent=1,
        )
        datei.write("\n")
    print(f'{summe} neue Vorschläge eingetragen, alle mit "aktiv: false"; data/dienstleister.json aktualisiert.')
    print('Jetzt prüfen und bei passenden Einträgen "aktiv: true" setzen; Vorschau: make vorschau')


if __name__ == "__main__":
    main()
