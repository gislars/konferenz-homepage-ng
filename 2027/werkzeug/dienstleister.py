#!/usr/bin/env python3
"""
Open-Source-Engagement der Sponsoren aus dem Dienstleisterverzeichnis des FOSSGIS e.V. holen.

Aufruf im Jahrgangsordner:  make dienstleister          (oder: python3 werkzeug/dienstleister.py)
                            make dienstleister-ansehen  (nur anzeigen, nichts schreiben)
                            make dienstleister DOWNLOAD=1 (Verzeichnis neu herunterladen)

Was passiert (wie bei make fahrplan):
1. Das Verzeichnis (links.dienstleister in data/konferenz.yaml) wird geladen (braucht Internet). Ein Sponsor
   gilt als gefunden, wenn seine Adresse unter "website:" zur selben Domain gehört wie der Eintrag im
   Verzeichnis. Das Verzeichnis liegt danach in zwischenspeicher/dienstleister.json (nicht in Git) und wird
   verwendet, bis jemand die Datei löscht oder DOWNLOAD=1 angibt. Nur eindeutige Treffer werden
   vorgeschlagen, mit "aktiv: false". Auf der Website erscheint das Engagement erst, wenn die Konferenzorga
   "aktiv: true" setzt. Ein abgelehnter Vorschlag bleibt mit "aktiv: false" stehen und wird nicht noch
   einmal vorgeschlagen.
2. Unter "dienstleister:" trägt das Werkzeug die Projekte ein, die die Firma betreut (Maintainer, Feld
   betreut) oder mit entwickelt (Contributor oder ohne Angabe, Feld unterstuetzt); was sie nur einsetzt
   (User), zählt nicht. Es kennzeichnet den Block mit "# make dienstleister, DATUM" hinter dem Namen (Datum
   der letzten Änderung) und hält ihn dann aktuell. Fehlt das Kennzeichen, wurde der Block von Hand
   geändert: dann bleibt er, wie er ist, und Abweichungen erscheinen nur im Terminal. Ein Block ohne
   betreut und unterstuetzt (z. B. von Hand mit name und aktiv angelegt) wird ausgefüllt.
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
import zwischenspeicher

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROLLE = {"maintainer": "betreut", "contributor": "unterstuetzt", None: "unterstuetzt", "": "unterstuetzt"}
AUTO = ("betreut", "unterstuetzt")  # Felder, die make dienstleister einträgt
KENNZEICHEN = "make dienstleister"
KOPF = [  # wie in archetypes/sponsor.md
    "dienstleister:  # Dienstleisterverzeichnis des FOSSGIS e.V.; aktiv: true zeigt das Open-Source-Engagement. Mit",
    "                # „# make dienstleister“ hält es make dienstleister aktuell; von Hand ändern: Kennzeichen löschen",
]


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


def projekte(firma):
    """Projekte einer Firma aus dem Verzeichnis, nach Rolle: {"betreut": [...], "unterstuetzt": [...]}."""
    erg = {f: [] for f in AUTO}
    for p in firma.get("projects") or []:
        rolle = ROLLE.get(p.get("type"))
        if rolle and p.get("title"):
            erg[rolle].append({"titel": p["title"], "url": p.get("link") or ""})
    return {f: sorted(liste, key=lambda p: p["titel"].lower()) for f, liste in erg.items()}


def auto_zeilen(proj):
    """Die Zeilen betreut und unterstuetzt, je Projekt eine Zeile."""
    zeilen = []
    for f in AUTO:
        if not proj[f]:
            zeilen.append(f"  {f}: []")
            continue
        zeilen.append(f"  {f}:")
        zeilen.extend(
            f"  - {{titel: {json.dumps(p['titel'], ensure_ascii=False)}, url: {json.dumps(p['url'])}}}" for p in proj[f]
        )
    return zeilen


def block(zeilen):
    """Anfang und Ende (exklusiv) des Blocks dienstleister: im Seitenkopf, oder (None, None)."""
    start = next((i for i, z in enumerate(zeilen) if z.startswith("dienstleister:")), None)
    if start is None:
        return None, None
    ende = start + 1
    while ende < len(zeilen) and (zeilen[ende].startswith((" ", "#")) or not zeilen[ende].strip()):
        ende += 1
    return start, ende


def gleich(alt, neu):
    """Projektlisten vergleichen (Titel und Adresse)."""

    def norm(liste):
        return [(str(p.get("titel")), str(p.get("url"))) for p in liste or [] if isinstance(p, dict)]

    return all(norm(alt.get(f)) == norm(neu[f]) for f in AUTO)


def block_pflegen(zeilen, start, ende, name, proj, heute, meldungen):
    """Bestehenden Block aktualisieren, wenn er automatisch gepflegt wird; sonst nur vergleichen."""
    teil = zeilen[start:ende]
    alt = (yaml.safe_load("\n".join(teil)) or {}).get("dienstleister") or {}
    namenszeile = next((i for i, z in enumerate(teil) if re.match(r"\s+name:", z)), None)
    kommentar = teil[namenszeile].partition("#")[2] if namenszeile is not None else ""
    hat_auto = any(f in alt for f in AUTO)
    if hat_auto and KENNZEICHEN not in kommentar:
        if not gleich(alt, proj):
            meldungen.append("  von Hand gepflegt; das Verzeichnis nennt andere Projekte (make dienstleister-ansehen)")
        return zeilen
    datum = re.search(r"make dienstleister, (\d{4}-\d\d-\d\d)", kommentar)
    datum = datum.group(1) if datum and hat_auto and gleich(alt, proj) else heute
    neu, i = [teil[0]], 1
    while i < len(teil):
        z = teil[i]
        if re.match(r"\s+(" + "|".join(AUTO) + r"):", z):
            i += 1
            while i < len(teil) and teil[i].startswith("  -"):  # Projektzeilen gehören zum Feld davor
                i += 1
            continue
        if i == namenszeile:
            z = f"  name: {name}  # {KENNZEICHEN}, {datum}"
        neu.append(re.sub(r"(aktiv: \w+\s*# Vorschlag)( von make dienstleister)?:.*$", r"\1", z))
        i += 1
    return zeilen[:start] + neu + auto_zeilen(proj) + zeilen[ende:]


def sponsor_pflegen(text, m, firmen, heute, meldungen, vorschlag):
    """Block dienstleister: pflegen oder einen neuen Vorschlag eintragen. Gibt (Text, Name oder None) zurück."""
    zeilen = m.group(1).split("\n")[:-1]
    start, ende = block(zeilen)
    sk = yaml.safe_load(m.group(1)) or {}
    dl = sk.get("dienstleister") if isinstance(sk.get("dienstleister"), dict) else {}
    if dl.get("name"):
        name = str(dl["name"])
        if name not in firmen:
            meldungen.append(f"  „{name}“ steht nicht mehr im Verzeichnis; Eintrag prüfen")
            return text, None
        zeilen = block_pflegen(zeilen, start, ende, name, projekte(firmen[name]), heute, meldungen)
        neuer = None
    else:
        if not vorschlag:
            return text, None
        name = vorschlag
        neu = [
            *KOPF,
            f"  name: {name}  # {KENNZEICHEN}, {heute}",
            "  aktiv: false  # Vorschlag",
            *auto_zeilen(projekte(firmen[name])),
        ]
        zeilen = zeilen + neu if start is None else zeilen[:start] + neu + zeilen[ende:]
        neuer = name
    return "---\n" + "\n".join(zeilen) + "\n---\n" + text[m.end() :], neuer


def pflegen(firmen, ansehen):
    """Alle Sponsordateien: Vorschläge suchen und Blöcke dienstleister: pflegen."""
    heute = datetime.date.today().isoformat()
    nach_domain = {}
    for f in firmen.values():
        nach_domain.setdefault(domain(f.get("link")), []).append(f["name"])
    summe, ohne = 0, []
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
        dl = sk.get("dienstleister") if isinstance(sk.get("dienstleister"), dict) else {}
        vorschlag = None
        if not dl.get("name"):
            treffer = nach_domain.get(domain(sk.get("website")), []) if sk.get("website") else []
            if len(treffer) != 1:
                ohne.append(sk.get("name") or sk.get("title"))
                continue
            vorschlag = treffer[0]
        meldungen = []
        neuer_text, neu = sponsor_pflegen(text, m, firmen, heute, meldungen, vorschlag)
        if neu:
            summe += 1
            proj = projekte(firmen[neu])
            meldungen.append(f"  Vorschlag: {firmen[neu].get('title') or neu}")
            for f, wort in (("betreut", "betreut"), ("unterstuetzt", "unterstützt")):
                if proj[f]:
                    meldungen.append(f"  {wort}: {', '.join(p['titel'] for p in proj[f])}")
            if not any(proj.values()):
                meldungen.append("  (keine Projekte als Maintainer oder Contributor angegeben)")
        if meldungen:
            print(f"{sk.get('name') or sk.get('title')}  ({os.path.relpath(pfad, PROJEKT)})")
            print("\n".join(meldungen) + "\n")
        if neuer_text != text and not ansehen:
            Path(pfad).write_text(neuer_text, encoding="utf-8")

    if ohne:
        print(f"Nicht im Verzeichnis gefunden (andere Domain oder kein Eintrag): {', '.join(ohne)}")
        print(
            "Passt doch ein Eintrag, unter dienstleister: den Namen aus der Adresse …/firma/NAME von Hand eintragen.\n"
        )
    if ansehen:
        print(f"{summe} neue Vorschläge. Nichts geschrieben (--ansehen).")
        return
    print(f'{summe} neue Vorschläge eingetragen, alle mit "aktiv: false"; Blöcke mit „# {KENNZEICHEN}“ aktuell.')
    print('Jetzt prüfen und bei passenden Einträgen "aktiv: true" setzen; Vorschau: make vorschau')


def main():
    """Dienstleisterliste holen und Sponsoren Projekte vorschlagen; Aufruf über make dienstleister."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ansehen", action="store_true", help="nur anzeigen, keine Datei ändern")
    ap.add_argument("--download", action="store_true", help="Verzeichnis neu herunterladen statt den Zwischenspeicher")
    a = ap.parse_args()

    k = yaml.safe_load(Path(f"{PROJEKT}/data/konferenz.yaml").read_text(encoding="utf-8"))
    quelle = k["links"]["dienstleister"].rstrip("/") + "/api/companies.json"
    try:
        liste = zwischenspeicher.holen("dienstleister", quelle, lambda: laden(quelle), a.download, "make dienstleister")
        firmen = {f["name"]: f for f in liste if f.get("name")}
    except Exception as fehler:
        sys.exit(f"Dienstleisterverzeichnis nicht erreichbar: {fehler}")
    print(f"{len(firmen)} Einträge im Verzeichnis\n")
    pflegen(firmen, a.ansehen)


if __name__ == "__main__":
    main()
