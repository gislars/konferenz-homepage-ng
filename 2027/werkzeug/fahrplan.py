#!/usr/bin/env python3
"""
Fahrplan aus pretalx holen, Vorträge von Sponsoren vorschlagen und ihre Angaben aktuell halten.

Aufruf im Jahrgangsordner:  make fahrplan        (oder: python3 werkzeug/fahrplan.py)
                            make fahrplan-ansehen (nur anzeigen, nichts schreiben)
                            make fahrplan DOWNLOAD=1 (Fahrplan neu herunterladen)

Was passiert:
1. Der öffentliche Fahrplan wird geladen (braucht Internet) und in zwischenspeicher/fahrplan.json abgelegt
   (nicht in Git), nur mit den Angaben, die gebraucht werden. Liegt die Datei schon da, wird sie verwendet,
   bis jemand sie löscht oder DOWNLOAD=1 angibt.
2. Für jeden Sponsor wird gesucht, ob der Firmenname (mit oder ohne Rechtsform) in der Biografie einer
   vortragenden Person steht; Links in der Biografie zählen nicht. Treffer werden vorgeschlagen, mit
   "aktiv: false" und einem Hinweis: "Arbeitgeber laut Biografie" oder, wenn im selben Satz z. B.
   "früher", "zuvor" oder "bis 2020" steht, "prüfen: frühere Stelle?". Offene Vorschläge (aktiv: false,
   Kommentar nur "# Vorschlag") bekommen den Hinweis nachträglich. Den Beleg (wer, welche Stelle der
   Biografie) zeigt nur die Ausgabe im Terminal, für neue Vorschläge immer, für alle offenen (aktiv: false
   mit "# Vorschlag…") mit make fahrplan-ansehen; persönliche Daten landen nicht im Repo. Auf der Website
   erscheint ein Vortrag erst, wenn die Konferenzorga "aktiv: true" setzt. Abgelehnte Vorschläge bleiben mit
   "aktiv: false" ohne "# Vorschlag…" stehen und werden nicht noch einmal vorgeschlagen.
3. Unter "vortraege:" trägt das Werkzeug zu jedem Eintrag titel, art, beginn und raum ein, die die Website
   zeigt, und kennzeichnet ihn mit "# make fahrplan, DATUM" hinter dem Code (Datum der letzten Änderung).
   Einträge mit Kennzeichen hält es aktuell. Fehlt das Kennzeichen, wurde der Eintrag von Hand geändert:
   dann bleibt er, wie er ist, und Abweichungen vom Fahrplan erscheinen nur im Terminal. Ein Eintrag ohne
   titel bis raum (z. B. von Hand mit code und aktiv angelegt) wird ausgefüllt und bekommt das Kennzeichen.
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
RECHTSFORM = re.compile(r"\s*(\(.*\)|-\s.*|GmbH.*|e\.\s?V\.|ltd\.?|AG|SA|KG)\s*$", re.IGNORECASE)


def laden(url):
    """JSON von einer Adresse laden (braucht Internet)."""
    anfrage = urllib.request.Request(url, headers={"User-Agent": "FOSSGIS-Konferenzwebsite (make fahrplan)"})
    with urllib.request.urlopen(anfrage, timeout=60) as antwort:
        return json.load(antwort)


AUTO = ("titel", "art", "beginn", "raum")  # Felder, die make fahrplan einträgt
KENNZEICHEN = "make fahrplan"
KOPF = [  # wie in archetypes/sponsor.md
    "vortraege:  # pretalx-Codes; make fahrplan schlägt vor, aktiv: true zeigt den Vortrag. Mit „# make fahrplan“",
    "            # hält es den Eintrag aktuell; von Hand ändern: Kennzeichen löschen, zurück: wieder anfügen",
]


def fahrplan_kopie(roh):
    """Vorträge (code → titel, art, beginn, raum) und vortragende Personen (nur Name und Biografie)."""
    vortraege, personen = {}, {}
    for tag in roh["schedule"]["conference"]["days"]:
        for raum, liste in tag["rooms"].items():
            for v in liste:
                vortraege[v["code"]] = {
                    "titel": v["title"],
                    "art": v.get("type") or "",
                    "beginn": v["date"][:16].replace("T", " "),
                    "raum": raum,
                }
                personen[v["code"]] = [
                    {"public_name": p.get("public_name") or "", "biography": p.get("biography") or ""}
                    for p in v.get("persons") or []
                ]
    return dict(sorted(vortraege.items(), key=lambda x: (x[1]["beginn"], x[0]))), personen


def auto_zeilen(v):
    """Die Zeilen titel bis raum eines Eintrags; Werte als Text in Anführungszeichen."""
    return [f"  {f}: {json.dumps(v[f], ensure_ascii=False)}" for f in AUTO]


def block(zeilen, name):
    """Anfang und Ende (exklusiv) des Blocks name: im Seitenkopf, oder (None, None)."""
    start = next((i for i, z in enumerate(zeilen) if z.startswith(f"{name}:")), None)
    if start is None:
        return None, None
    ende = start + 1
    while ende < len(zeilen) and (zeilen[ende].startswith((" ", "-", "#")) or not zeilen[ende].strip()):
        ende += 1
    return start, ende


def eintraege(zeilen):
    """Zeilen eines Blocks in Einträge teilen, die mit „- “ beginnen; davor stehende Zeilen bleiben vorn."""
    vorn, liste = [], []
    for z in zeilen:
        if z.startswith("- "):
            liste.append([z])
        elif liste:
            liste[-1].append(z)
        else:
            vorn.append(z)
    return vorn, liste


def eintrag_pflegen(eintrag, vortraege, heute, meldungen, hinweise):
    """Einen Eintrag unter vortraege: aktualisieren, wenn er automatisch gepflegt wird; sonst nur vergleichen."""
    m = re.match(r"- code: *(\S+)\s*(#.*)?$", eintrag[0])
    if not m:
        return eintrag
    code, kommentar = m.group(1), m.group(2) or ""
    if code in hinweise:  # offener Vorschlag ohne Hinweis: Hinweis ergänzen
        eintrag = [re.sub(r"^(  aktiv: false\s*# Vorschlag)\s*$", rf"\1, {hinweise[code]}", z) for z in eintrag]
    werte = yaml.safe_load("\n".join(eintrag)) or [{}]
    alt = werte[0] if isinstance(werte, list) and isinstance(werte[0], dict) else {}
    hat_auto = any(f in alt for f in AUTO)
    v = vortraege.get(code)
    if v is None:
        meldungen.append(f"  {code}  steht nicht mehr im Fahrplan (abgesagt? Tippfehler?); Eintrag prüfen")
        return eintrag
    if hat_auto and KENNZEICHEN not in kommentar:
        anders = [f"{f} „{alt.get(f)}“ → „{v[f]}“" for f in AUTO if str(alt.get(f, "")) != v[f]]
        if anders:
            meldungen.append(f"  {code}  von Hand gepflegt, der Fahrplan sagt: {'; '.join(anders)}")
        return eintrag
    datum = re.search(r"make fahrplan, (\d{4}-\d\d-\d\d)", kommentar)
    gleich = hat_auto and all(str(alt.get(f, "")) == v[f] for f in AUTO)
    datum = datum.group(1) if datum and gleich else heute
    rest = []
    for z in eintrag[1:]:
        if re.match(r"\s+(" + "|".join(AUTO) + r"):", z):
            continue
        # früherer Vorschlag mit Titel im Kommentar: der Titel steht jetzt im Feld titel
        rest.append(re.sub(r"(aktiv: \w+\s*# Vorschlag):.*$", r"\1", z))
    return [f"- code: {code}  # {KENNZEICHEN}, {datum}", *rest, *auto_zeilen(v)]


def sponsor_pflegen(text, m, vortraege, neu, heute, meldungen, hinweise):
    """Block vortraege: im Seitenkopf pflegen und neue Vorschläge anhängen; der Rest bleibt unverändert."""
    zeilen = m.group(1).split("\n")[:-1]
    start, ende = block(zeilen, "vortraege")
    if start is None:
        if not neu:
            return text
        zeilen += KOPF
        start, ende = len(zeilen) - len(KOPF), len(zeilen)
    if neu:
        zeilen[start] = zeilen[start].replace("vortraege: []", "vortraege:", 1)  # leere Liste aufmachen
    vorn, liste = eintraege(zeilen[start + 1 : ende])
    gepflegt = [eintrag_pflegen(e, vortraege, heute, meldungen, hinweise) for e in liste]
    zeilen[start + 1 : ende] = vorn + [z for e in gepflegt for z in e] + neu
    return "---\n" + "\n".join(zeilen) + "\n---\n" + text[m.end() :]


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


VERGANGEN = re.compile(
    r"\b(früher|ehemal\w*|zuvor|vorher|damals|bis (19|20)\d\d|war|waren|previously|formerly|former|"
    r"used to|until (19|20)\d\d|was|were)\b",
    re.IGNORECASE,
)
JETZT = re.compile(r"\b(jetzt|aktuell|derzeit|heute|inzwischen|mittlerweile|currently|now)\b", re.IGNORECASE)
HINWEIS = {
    True: "Arbeitgeber laut Biografie",
    False: "prüfen: frühere Stelle?",
    None: "prüfen: Firma nicht in der Biografie",
}


def ohne_links(text):
    """Biografie ohne Adressen (https://…): ein Firmenname in einem Link ist kein Arbeitgeber."""
    return re.sub(r"\S*://\S+", lambda m: " " * len(m.group(0)), text)


def satz(text, m):
    """Der Satz um einen Treffer als (Teil vor dem Treffer, ganzer Satz); Punkt mit Leerzeichen trennt."""
    a = max(text.rfind(z, 0, m.start()) for z in (". ", ".\n", "\n\n", "! ", "? ")) + 1
    b = min((i for i in (text.find(z, m.end()) for z in (". ", ".\n", "\n\n")) if i >= 0), default=len(text))
    return text[a : m.start()], text[a:b]


def aktuell(bio, t):
    """
    Klingt der Satz um den Treffer nach heutigem Arbeitgeber?

    Nein, wenn er „früher“, „zuvor“, „bis 2020“ o. Ä. enthält, außer vor dem Treffer folgt darauf noch
    „jetzt“, „aktuell“ o. Ä. (früher A, jetzt bei X).
    """
    vorn, ganz = satz(bio, t)
    if not VERGANGEN.search(ganz):
        return True
    vergangen = [m.end() for m in VERGANGEN.finditer(vorn)]
    jetzt = [m.start() for m in JETZT.finditer(vorn)]
    return bool(vergangen and jetzt and max(jetzt) > max(vergangen))


def treffer_suchen(rx, personen):
    """
    Bester Treffer in den Biografien eines Vortrags: (Person, Treffer, aktueller Arbeitgeber?) oder None.

    Ein Treffer, der nach heutigem Arbeitgeber klingt, geht vor.
    """
    gefunden = []
    for p in personen:
        bio = ohne_links(p.get("biography") or "")
        gefunden += [(p, t, aktuell(bio, t)) for t in rx.finditer(bio)]
    return max(gefunden, key=lambda g: g[2], default=None)


def beleg(text, m):
    """Kurzer Ausschnitt um einen Treffer in der Biografie, als Beleg für die Ausgabe."""
    a, b = max(0, m.start() - 35), min(len(text), m.end() + 35)
    return re.sub(r"\s+", " ", ("…" if a else "") + text[a:b] + ("…" if b < len(text) else "")).replace("#", "")


def main():
    """Fahrplan holen und Sponsoren Vorträge vorschlagen; Aufruf über make fahrplan."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ansehen", action="store_true", help="nur anzeigen, keine Datei ändern")
    ap.add_argument("--download", action="store_true", help="Fahrplan neu herunterladen statt den Zwischenspeicher")
    a = ap.parse_args()

    k = yaml.safe_load(Path(f"{PROJEKT}/data/konferenz.yaml").read_text(encoding="utf-8"))
    quelle = k["links"]["pretalx"].rstrip("/") + "/schedule/export/schedule.json"

    def holen():
        roh = laden(quelle)
        vortraege, personen = fahrplan_kopie(roh)
        return {"version": str(roh["schedule"].get("version", "")), "vortraege": vortraege, "personen": personen}

    try:
        daten = zwischenspeicher.holen("fahrplan", quelle, holen, a.download, "make fahrplan")
    except Exception as fehler:
        sys.exit(f"Fahrplan nicht erreichbar: {fehler}")
    print(f"{len(daten['vortraege'])} Beiträge, Fahrplan-Version {daten['version']}\n")
    pflegen(daten["vortraege"], daten["personen"], a.ansehen)


def offene_vorschlaege(text):
    """Codes der Einträge, die noch auf Entscheidung warten: aktiv: false mit Kommentar „# Vorschlag…“."""
    return set(re.findall(r"^- code: *(\S+)[^\n]*\n(?:  [^\n]*\n)*?  aktiv: false\s*# Vorschlag", text, re.MULTILINE))


def belegzeile(code, v, hinweis, gefunden, personen, pretalx):
    """Ausgabe im Terminal: Vortrag, Hinweis und Beleg (wer, welche Stelle der Biografie) oder die Vortragenden."""
    kopf = f"  {code}  {v['beginn']}  {v['titel'][:60]}\n         {hinweis}: "
    if gefunden:
        p, treffer, _ = gefunden
        zeile = kopf + f"{p.get('public_name')}: {beleg(ohne_links(p['biography']), treffer)}"
        return zeile + (f"\n         nachlesen: {pretalx}/talk/{code}/" if hinweis.startswith("prüfen") else "")
    namen = ", ".join(p.get("public_name") or "?" for p in personen) or "keine Angabe"
    return kopf + f"{namen}; nachlesen: {pretalx}/talk/{code}/"


def pflegen(vortraege, personen, ansehen):
    """
    Alle Sponsordateien: Vorschläge suchen und Einträge unter vortraege: pflegen.

    Mit ansehen wird nichts geschrieben; dafür zeigt die Ausgabe auch die Belege der offenen Vorschläge.
    """
    heute = datetime.date.today().isoformat()
    k = yaml.safe_load(Path(f"{PROJEKT}/data/konferenz.yaml").read_text(encoding="utf-8"))
    pretalx = k["links"]["pretalx"].rstrip("/")
    summe = offen_summe = 0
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
        namen_rx = namen(sk)
        rx = (
            re.compile(r"(?<!\w)(" + "|".join(map(re.escape, namen_rx)) + r")(?!\w)", re.IGNORECASE)
            if namen_rx
            else None
        )
        offen = offene_vorschlaege(text)
        neu, anzeige, offen_anzeige, hinweise = [], [], [], {}
        for code, v in vortraege.items():
            gefunden = treffer_suchen(rx, personen.get(code, [])) if rx else None
            if code in bekannt:
                hinweise[code] = HINWEIS[gefunden[2] if gefunden else None]
                if ansehen and code in offen:
                    offen_anzeige.append(belegzeile(code, v, hinweise[code], gefunden, personen.get(code, []), pretalx))
                continue
            if not gefunden:
                continue
            hinweis = HINWEIS[gefunden[2]]
            # im Repo nur die Angaben aus dem Fahrplan und der Hinweis; der Beleg (Name, Biografie) nur im Terminal
            neu += [
                f"- code: {code}  # {KENNZEICHEN}, {heute}",
                f"  aktiv: false  # Vorschlag, {hinweis}",
                *auto_zeilen(v),
            ]
            anzeige.append(belegzeile(code, v, hinweis, gefunden, personen.get(code, []), pretalx))
        meldungen = []
        neuer_text = sponsor_pflegen(text, m, vortraege, neu, heute, meldungen, hinweise)
        if anzeige or offen_anzeige or meldungen:
            print(f"{sk.get('name') or sk.get('title')}  ({os.path.relpath(pfad, PROJEKT)})")
            if anzeige:
                print("\n".join(["  neu:", *anzeige]))
            if offen_anzeige:
                print("\n".join(["  noch offen:", *offen_anzeige]))
            if meldungen:
                print("\n".join(meldungen))
            print()
        summe += len(anzeige)
        offen_summe += len(offen_anzeige)
        if neuer_text != text and not ansehen:
            Path(pfad).write_text(neuer_text, encoding="utf-8")

    if ansehen:
        neu_text = "1 neuer Vorschlag" if summe == 1 else f"{summe} neue Vorschläge"
        print(f"{neu_text}, {offen_summe} noch offen. Nichts geschrieben (--ansehen).")
    else:
        anzahl = "1 neuer Vorschlag" if summe == 1 else f"{summe} neue Vorschläge"
        print(f'{anzahl} eingetragen, alle mit "aktiv: false"; Angaben mit „# {KENNZEICHEN}“ aktuell.')
        print('Jetzt prüfen und bei passenden Vorträgen "aktiv: true" setzen; „prüfen: frühere Stelle?“ zuerst')
        print(
            "in pretalx nachlesen. Belege zu allen offenen Vorschlägen: make fahrplan-ansehen. Vorschau: make vorschau"
        )


if __name__ == "__main__":
    main()
