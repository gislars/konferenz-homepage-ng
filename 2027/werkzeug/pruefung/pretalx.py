"""Abgleich mit pretalx: Einreichungsarten und CfP-Text (nur mit --pretalx, braucht Internet, ADR 0058)."""

import json
import os
from pathlib import Path
import re
import urllib.request

import pretalx_text
from pruefung.basis import fund, PROJEKT, zeile


def pretalx_laden(url):
    """Text von einer Adresse bei pretalx laden (braucht Internet, nur für make pretalx-abgleich)."""
    anfrage = urllib.request.Request(url, headers={"User-Agent": "FOSSGIS-Konferenzwebsite (make pruefen)"})
    with urllib.request.urlopen(anfrage, timeout=15) as antwort:
        return antwort.read().decode("utf-8")


def pruefe_pretalx(ziel, port, pfad, daten):
    """
    Die Website führt: vergleicht die Einreichungsarten und den CfP-Text in pretalx mit der Website.

    Nur mit --pretalx (make pretalx-abgleich). Unterschiede sind Hinweise; ist pretalx nicht erreichbar, ein Fehler.
    """
    basis = (daten["konferenz"].get("links") or {}).get("pretalx") or ""
    m = re.match(r"(https?://[^/]+)/([^/]+)/?$", basis)
    if not m:
        return
    host, slug = m.groups()
    datei = f"{PROJEKT}/data/formate.yaml"
    try:
        arten, url = [], f"{host}/api/events/{slug}/submission-types/"
        while url:
            d = json.loads(pretalx_laden(url))
            arten += d.get("results", [])
            url = d.get("next")
        cfp_html = pretalx_laden(f"{host}/{slug}/cfp")
    except Exception as e:
        fund(
            "Fehler",
            "pretalx",
            "pretalx",
            f"pretalx nicht erreichbar ({e.__class__.__name__}); Internetverbindung prüfen und make pretalx-abgleich "
            "wiederholen",
        )
        return

    # Einreichungsarten: Name und Standarddauer
    def name(a):
        n = a.get("name")
        return next(iter(n.values()), "") if isinstance(n, dict) else str(n)

    in_pretalx = {name(a): a.get("default_duration") for a in arten if not a.get("requires_access_code")}
    zugeordnet = set()
    for f in daten["formate"]:
        if not isinstance(f, dict):
            continue
        namen = f.get("pretalx", f.get("name"))
        namen = namen if isinstance(namen, list) else [namen]
        minuten = f.get("minuten")
        minuten = minuten if isinstance(minuten, list) else [minuten]
        ort = zeile(datei, f'name: "{f.get("name")}"')
        for i, n in enumerate(namen):
            zugeordnet.add(n)
            if n not in in_pretalx:
                fund(
                    "Hinweis",
                    ort,
                    "pretalx",
                    f"Einreichungsart „{n}“ gibt es in pretalx nicht (dort: {', '.join(sorted(in_pretalx))}); Namen in "
                    "„pretalx:“ angleichen oder die Art in pretalx anlegen",
                )
            elif i < len(minuten) and in_pretalx[n] != minuten[i]:
                fund(
                    "Hinweis",
                    ort,
                    "pretalx",
                    f"„{n}“: Website {minuten[i]} Minuten, pretalx {in_pretalx[n]} Minuten; die Website führt, also in "
                    "pretalx die Standarddauer ändern (oder hier, falls die Website falsch ist)",
                )
    for n in sorted(set(in_pretalx) - zugeordnet):
        fund(
            "Hinweis",
            datei,
            "pretalx",
            f"Einreichungsart „{n}“ gibt es in pretalx, aber nicht in data/formate.yaml; Format ergänzen oder in "
            "pretalx entfernen",
        )

    # Ausschreibungstext
    seite = os.path.join(ziel, pfad.strip("/"), pretalx_text.SEITE, "index.html")
    if not os.path.isfile(seite):
        return
    soll = pretalx_text.klartext(
        pretalx_text.markdown(Path(seite).read_text(encoding="utf-8"), f"http://127.0.0.1:{port}{pfad}")
    )
    ist = pretalx_text.pretalx_klartext(cfp_html)
    if ist is None or soll == ist:
        return
    i = next((i for i, (a, b) in enumerate(zip(soll, ist, strict=False)) if a != b), min(len(soll), len(ist)))
    fund(
        "Hinweis",
        f"{host}/{slug}/cfp",
        "pretalx",
        f"der CfP-Text in pretalx weicht von der Website ab, ab „{' '.join(ist[max(0, i - 3) : i + 5])} …“ "
        f"(Website: „{' '.join(soll[max(0, i - 3) : i + 5])} …“); make pretalx-text ausführen und pretalx-cfp.md in "
        "pretalx einfügen "
        f"(Einstellungen → Call for Participation → Text)",
    )
