#!/usr/bin/env python3
"""
Fahrplan aus pretalx holen und Vorträge von Sponsoren vorschlagen.

Aufruf im Jahrgangsordner:  make fahrplan        (oder: python3 werkzeug/fahrplan.py)
                            make fahrplan-ansehen (nur anzeigen, nichts schreiben)

Was passiert:
1. Der öffentliche Fahrplan wird geladen und als schlanke Kopie abgelegt (data/fahrplan.json)
   (Titel, Art, Beginn, Raum, Link je Vortrag). Die Website wird daraus gebaut, ohne Netz.
2. Für jeden Sponsor wird gesucht, ob der vollständige Firmenname in der Biografie einer vortragenden
   Person steht. Nur solche eindeutigen Treffer werden vorgeschlagen.
3. Neue Vorschläge werden im Seitenkopf der Sponsorenseite unter "vortraege:" mit "aktiv: false"
   eingetragen, mit dem Titel als Kommentar. Den Beleg (wer, welche Stelle der Biografie) zeigt nur die
   Ausgabe im Terminal; persönliche Daten landen nicht im Repo. Auf der Website erscheint ein Vortrag erst,
   wenn die Konferenzorga "aktiv: true" setzt. Abgelehnte Vorschläge bleiben mit "aktiv: false"
   stehen und werden nicht noch einmal vorgeschlagen.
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
RECHTSFORM = re.compile(r"\s*(\(.*\)|-\s.*|GmbH.*|e\.\s?V\.|ltd\.?|AG|SA|KG)\s*$", re.IGNORECASE)


def laden(url):
    """JSON von einer Adresse laden (braucht Internet)."""
    anfrage = urllib.request.Request(url, headers={"User-Agent": "FOSSGIS-Konferenzwebsite (make fahrplan)"})
    with urllib.request.urlopen(anfrage, timeout=60) as antwort:
        return json.load(antwort)


def fahrplan_kopie(roh, quelle):
    """Schlanke Kopie des pretalx-Fahrplans: Vorträge und Personen mit den Angaben, die die Website braucht."""
    konf = roh["schedule"]["conference"]
    vortraege, personen = {}, {}
    for tag in konf["days"]:
        for raum, liste in tag["rooms"].items():
            for v in liste:
                vortraege[v["code"]] = {
                    "titel": v["title"],
                    "art": v.get("type") or "",
                    "beginn": v["date"][:16].replace("T", " "),
                    "dauer": v.get("duration") or "",
                    "raum": raum,
                    "url": v["url"],
                }
                personen[v["code"]] = v.get("persons") or []
    kopf = {
        "quelle": quelle,
        "version": str(roh["schedule"].get("version", "")),
        "abgerufen": datetime.date.today().isoformat(),
    }
    return kopf, dict(sorted(vortraege.items(), key=lambda x: (x[1]["beginn"], x[0]))), personen


def seitenkopf(pfad):
    """Text, Treffer und Felder des Seitenkopfs einer Markdown-Datei."""
    text = Path(pfad).read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?\n)---\n", text, re.DOTALL)
    return text, m, yaml.safe_load(m.group(1)) or {}


def namen(kopf):
    """Firmennamen, nach denen gesucht wird: name und title aus dem Seitenkopf, auch ohne Rechtsform."""
    erg = set()
    for n in (kopf.get("name"), kopf.get("title")):
        if n:
            erg.add(n.strip())
            erg.add(RECHTSFORM.sub("", n).strip())
    return sorted((n for n in erg if len(n) >= 5), key=len, reverse=True)


def beleg(text, m):
    """Kurzer Ausschnitt um einen Treffer in der Biografie, als Beleg für die Ausgabe."""
    a, b = max(0, m.start() - 35), min(len(text), m.end() + 35)
    return re.sub(r"\s+", " ", ("…" if a else "") + text[a:b] + ("…" if b < len(text) else "")).replace("#", "")


def eintragen(text, m, neu):
    """Neue Zeilen ans Ende des Blocks vortraege: im Seitenkopf hängen, alles andere bleibt unverändert."""
    zeilen = m.group(1).split("\n")[:-1]
    start = next((i for i, z in enumerate(zeilen) if z.startswith("vortraege:")), None)
    if start is None:
        zeilen += ["vortraege:"] + neu
    else:
        zeilen[start] = zeilen[start].replace(
            "vortraege: []", "vortraege:", 1
        )  # leere Liste aufmachen, Kommentar bleibt
        ende = start + 1
        while ende < len(zeilen) and (zeilen[ende].startswith((" ", "-", "#")) or not zeilen[ende].strip()):
            ende += 1
        zeilen[ende:ende] = neu
    return "---\n" + "\n".join(zeilen) + "\n---\n" + text[m.end() :]


def main():
    """Fahrplan holen und Sponsoren Vorträge vorschlagen; Aufruf über make fahrplan."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ansehen", action="store_true", help="nur anzeigen, keine Datei ändern")
    a = ap.parse_args()

    k = yaml.safe_load(Path(f"{PROJEKT}/data/konferenz.yaml").read_text(encoding="utf-8"))
    quelle = k["links"]["pretalx"].rstrip("/") + "/schedule/export/schedule.json"
    print(f"Lade {quelle} …")
    try:
        roh = laden(quelle)
    except Exception as fehler:
        sys.exit(f"Fahrplan nicht erreichbar: {fehler}")
    kopf, vortraege, personen = fahrplan_kopie(roh, quelle)
    print(f"{len(vortraege)} Beiträge, Fahrplan-Version {kopf['version']}\n")

    if not a.ansehen:
        with open(f"{PROJEKT}/data/fahrplan.json", "w", encoding="utf-8") as f:
            hinweis = (
                'Automatisch erzeugt mit "make fahrplan". '
                "Nicht von Hand ändern, beim nächsten Lauf wird die Datei ersetzt."
            )
            json.dump({"hinweis": hinweis, **kopf, "vortraege": vortraege}, f, ensure_ascii=False, indent=1)
            f.write("\n")

    summe = 0
    for d in sorted(os.listdir(f"{PROJEKT}/content/sponsor")):
        if not d.endswith(".md") or d == "_index.md":
            continue
        pfad = f"{PROJEKT}/content/sponsor/{d}"
        text, m, sk = seitenkopf(pfad)
        # nur Sponsoren mit eigener Profilseite, nicht Veranstalter und Kooperationspartner, keine Entwürfe
        if (
            sk.get("stufe") in ("Veranstalter", "Kooperation")
            or sk.get("draft")
            or (sk.get("build") or {}).get("render") == "never"
        ):
            continue
        bekannt = {str(e.get("code")) for e in sk.get("vortraege") or [] if isinstance(e, dict)}
        rx = re.compile(r"(?<!\w)(" + "|".join(map(re.escape, namen(sk))) + r")(?!\w)", re.IGNORECASE)
        neu, anzeige = [], []
        for code, v in vortraege.items():
            if code in bekannt:
                continue
            for p in personen[code]:
                treffer = rx.search(p.get("biography") or "")
                if treffer:
                    titel = v["titel"].replace("#", "")
                    # im Repo nur der Titel; der Beleg (Name, Biografie) erscheint nur in der Ausgabe im Terminal
                    neu += [f"- code: {code}", f"  aktiv: false  # Vorschlag: {titel}"]
                    anzeige.append(
                        f"  {code}  {v['beginn']}  {v['titel'][:60]}\n         Beleg: {p.get('public_name')}: "
                        f"{beleg(p['biography'], treffer)}"
                    )
                    break
        fehlen = sorted(c for c in bekannt if c not in vortraege)
        if anzeige or fehlen:
            print(f"{sk.get('name') or sk.get('title')}  ({os.path.relpath(pfad, PROJEKT)})")
            print("\n".join(anzeige))
            for c in fehlen:
                print(f"  {c}  steht nicht mehr im Fahrplan (abgesagt?); Eintrag prüfen")
            print()
        summe += len(anzeige)
        if neu and not a.ansehen:
            Path(pfad).write_text(eintragen(text, m, neu), encoding="utf-8")

    if a.ansehen:
        print(f"{summe} neue Vorschläge. Nichts geschrieben (--ansehen).")
    else:
        print(f'{summe} neue Vorschläge eingetragen, alle mit "aktiv: false".')
        print('Jetzt prüfen und bei passenden Vorträgen "aktiv: true" setzen; Vorschau: make vorschau')


if __name__ == "__main__":
    main()
