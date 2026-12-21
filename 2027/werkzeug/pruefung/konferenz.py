"""data/konferenz.yaml: Felder nach dem Schema, Sponsorenanzeige, Fristen, Konferenzwoche und Listen."""

from collections import defaultdict
from datetime import datetime
import glob
import json
import os
from pathlib import Path
import re

from PIL import Image

from pruefung.basis import felder_pruefen, fund, kopfdaten, PROJEKT, seitendatei, zeile, zeilen

# Erlaubte Felder und Pflichtfelder von data/konferenz.yaml stehen nur im Schema (auch für Editoren wie VS Code).
KONFERENZ_SCHEMA = json.loads(Path(f"{PROJEKT}/werkzeug/konferenz.schema.json").read_text(encoding="utf-8"))


def schema_felder(teil):
    """(Pflichtfelder, erlaubte Felder) eines Objekts im Schema."""
    return set(teil.get("required", [])), set(teil.get("properties", {}))


KONFERENZ_LISTEN = {
    n: schema_felder(t["items"]) for n, t in KONFERENZ_SCHEMA["properties"].items() if t.get("type") == "array"
}
# Blöcke mit festen Feldern (ort, foto, links); fristen hat frei wählbare Namen und wird in pruefe_fristen geprüft
KONFERENZ_BLOECKE = {
    n: schema_felder(t)
    for n, t in KONFERENZ_SCHEMA["properties"].items()
    if t.get("type") == "object" and "properties" in t
}


def pruefe_konferenz_felder(k):
    """Oberste Felder und Blöcke (ort, foto, links) von data/konferenz.yaml gegen das Schema prüfen."""
    pd = f"{PROJEKT}/data/konferenz.yaml"
    pflicht, erlaubt = schema_felder(KONFERENZ_SCHEMA)
    for f in sorted(set(k) - erlaubt):
        fund("Fehler", zeile(pd, f"{f}:"), "daten", f"unbekanntes Feld „{f}:“; erlaubt: {', '.join(sorted(erlaubt))}")
    fehlt = sorted(f for f in pflicht if k.get(f) in (None, ""))
    if fehlt:
        fund("Fehler", "data/konferenz.yaml", "daten", f"{', '.join(f + ':' for f in fehlt)} fehlt")
    for block, (pflicht, erlaubt) in KONFERENZ_BLOECKE.items():
        if block in k:
            felder_pruefen(k[block], zeile(pd, f"{block}:"), "daten", pflicht, erlaubt, name=block)
    # Aus dem Logo entstehen das Symbol für den Startbildschirm und das Web-Manifest (layouts/partials/manifest.html)
    logo = f"{PROJEKT}/static/{k.get('logo') or ''}"
    if k.get("logo") and not os.path.isfile(logo):
        fund("Fehler", zeile(pd, "logo:"), "daten", f"Logo static/{k['logo']} fehlt")
    elif k.get("logo"):
        if os.path.splitext(logo)[1].lower() not in (".png", ".jpg", ".jpeg", ".webp"):
            fund(
                "Warnung",
                zeile(pd, "logo:"),
                "daten",
                "Logo ist kein PNG, JPEG oder WebP; dann fehlen das Symbol für den Startbildschirm "
                "und das Web-Manifest",
            )
        else:
            b, h = Image.open(logo).size
            if b != h or b < 512:
                fund(
                    "Warnung",
                    zeile(pd, "logo:"),
                    "daten",
                    f"Logo ist {b}×{h} px; für das Symbol auf dem Startbildschirm (Web-Manifest) "
                    "quadratisch und mindestens 512×512 px, sonst wird es beschnitten oder unscharf",
                )


SPONSOREN_ZEIGEN = {
    "platin_leiste": "Logos der Platinsponsoren in der Seitenleiste",
    "stellen": "Stellenangebote",
    "dienstleister": "Open Source aus der Dienstleisterliste",
    "vortraege": "Vorträge",
    "stand": "Standnummern",
}


def pruefe_sponsoren_zeigen(k):
    """sponsoren_zeigen: nur true/false; bei false nennen, was in den Sponsordateien steht und deshalb fehlt."""
    pd = f"{PROJEKT}/data/konferenz.yaml"
    zeigen = k.get("sponsoren_zeigen") or {}
    if not isinstance(zeigen, dict):
        return
    for f, wert in zeigen.items():
        if f in SPONSOREN_ZEIGEN and not isinstance(wert, bool):
            fund("Fehler", zeile(pd, f"  {f}:"), "daten", f"sponsoren_zeigen: {f}: nur true oder false")
    aus = [f for f in SPONSOREN_ZEIGEN if zeigen.get(f) is False]
    if not aus:
        return
    betroffen = defaultdict(list)
    for d in sorted(glob.glob(f"{PROJEKT}/content/sponsor/*.md")):
        if d.endswith("_index.md"):
            continue
        s = kopfdaten(d) or {}
        name = os.path.splitext(os.path.basename(d))[0]
        hat = {
            "platin_leiste": s.get("stufe") == "Platin",
            "stellen": any(isinstance(j, dict) and j.get("url") for j in s.get("jobs") or []),
            "dienstleister": isinstance(s.get("dienstleister"), dict)
            and bool(s["dienstleister"].get("name"))
            and s["dienstleister"].get("aktiv") is True,
            "vortraege": any(isinstance(v, dict) and v.get("aktiv") is True for v in s.get("vortraege") or []),
            "stand": bool(s.get("stand")),
        }
        for f in aus:
            if hat[f]:
                betroffen[f].append(name)
    for f in aus:
        if betroffen[f]:
            namen = betroffen[f]
            fund(
                "Hinweis",
                zeile(pd, f"  {f}:"),
                "daten",
                f"{SPONSOREN_ZEIGEN[f]} ausgeblendet (sponsoren_zeigen: {f}: false), eingetragen bei "
                f"{len(namen)} {'Sponsor' if len(namen) == 1 else 'Sponsoren'}: "
                f"{', '.join(namen[:3])}{' …' if len(namen) > 3 else ''}; "
                "zum Anzeigen auf true setzen",
            )


LINK_IM_TEXT = re.compile(r"\]\(|<a\s", re.IGNORECASE)
MONATE = [
    "Januar",
    "Februar",
    "März",
    "April",
    "Mai",
    "Juni",
    "Juli",
    "August",
    "September",
    "Oktober",
    "November",
    "Dezember",
]
# Feste Datumsangaben im Text: „04.03.2027“, „1. November 2026“, „Januar 2027“
DATUM_IM_TEXT = re.compile(
    rf"(?<![\d.])\d{{1,2}}\.\d{{1,2}}\.20\d\d(?!\d)|(?<![\w])(?:\d{{1,2}}\.\s*)?(?:{'|'.join(MONATE)})\s+20\d\d(?!\d)"
)
FRISTEN_FOLGE = [
    ("cfp_start", "cfp_ende"),
    ("cfp_ende", "voting_start"),
    ("voting_start", "voting_ende"),
    ("voting_ende", "cfp_benachrichtigung"),
]


def pruefe_fristen(k):
    """
    fristen: in data/konferenz.yaml prüfen (ADR 0024).

    Namen und Datumsformat, ungenutzte Fristen, Datumsangaben, die fest im Text stehen.
    """
    pd = f"{PROJEKT}/data/konferenz.yaml"
    fristen = k.get("fristen") or {}
    if not isinstance(fristen, dict):
        fund(
            "Fehler",
            zeile(pd, "fristen:"),
            "fristen",
            'fristen: je Zeile Name und Datum, z. B.  cfp_ende: "2026-11-01"',
        )
        return
    texte = {p: Path(p).read_text(encoding="utf-8") for p in glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)}
    alle = "".join(texte.values())
    vorlagen = "".join(
        Path(p).read_text(encoding="utf-8") for p in glob.glob(f"{PROJEKT}/layouts/**/*.html", recursive=True)
    )
    fest = {}  # Schreibweisen der Fristen, die im Text nicht fest stehen sollen
    for name, wert in fristen.items():
        ort = zeile(pd, f"{name}:")
        if not re.fullmatch(r"[a-z][a-z0-9_]*", str(name)):
            fund("Fehler", ort, "fristen", f"Name „{name}“: nur Kleinbuchstaben, Ziffern und _, z. B. cfp_ende")
        try:
            d = datetime.strptime(str(wert), "%Y-%m-%d")
            fest.update(
                {
                    f"{d:%d.%m.%Y}": name,
                    f"{d.day}. {MONATE[d.month - 1]} {d.year}": name,
                    f"{d:%d}. {MONATE[d.month - 1]} {d.year}": name,
                }
            )
        except ValueError:
            try:
                datetime.strptime(str(wert), "%Y-%m")
                if name in ("cfp_start", "cfp_ende"):
                    fund(
                        "Warnung",
                        ort,
                        "fristen",
                        f"{name}: nur der Monat ({wert}); dann gilt der Call for Participation nie als offen: "
                        "Menüpunkt, Weg „Vortragen“ und Knopf „Vortrag einreichen“ erscheinen nicht. Mit Tag "
                        'eintragen, z. B. "2026-10-01"',
                    )
            except ValueError:
                fund(
                    "Fehler",
                    ort,
                    "fristen",
                    f'{name}: „{wert}“ ist kein Datum; "JJJJ-MM-TT" oder, wenn nur der Monat feststeht, "JJJJ-MM" in '
                    "Anführungszeichen",
                )
        n = re.escape(str(name))
        # genutzt im Shortcode frist, in zeitraum ab="…" usw. oder als Zeitangabe in zeitleiste („bis name |“)
        if f'"name" "{name}"' not in vorlagen and not re.search(  # z. B. feedback_ende in layouts/index.html
            rf'frist "{n}"|(?:ab|bis|vor|nach)="{n}"|^\s*(?:vom|bis|ab|am) (?:\S+ bis )?{n}\b|^\s*vom {n} bis ',
            alle,
            re.MULTILINE,
        ):
            fund(
                "Hinweis",
                ort,
                "fristen",
                f'Frist „{name}“ steht in keinem Text; verwenden mit {{{{% frist "{name}" %}}}} oder Zeile löschen',
            )
    # Fristen, die aufeinander folgen müssen (z. B. nach Verlängerung des Call for Participation)
    for vorher, nachher in FRISTEN_FOLGE:
        a, b = str(fristen.get(vorher, "")), str(fristen.get(nachher, ""))
        if len(a) == len(b) == 10 and b < a:
            fund(
                "Warnung",
                zeile(pd, f"{nachher}:"),
                "fristen",
                f"{nachher} ({b}) liegt vor {vorher} ({a}); hängt die eine Frist von der anderen ab, beide anpassen "
                "(Reihenfolge: cfp_start, cfp_ende, voting_start, voting_ende, cfp_benachrichtigung)",
            )
    for p, text in sorted(texte.items()):
        rel = os.path.relpath(p, PROJEKT)
        uebrig = []
        for n, z in enumerate(text.splitlines(), 1):
            if z.startswith("Stand"):  # „Stand der AGB: …“ ist ein festes Datum mit Absicht
                continue
            for wert, name in fest.items():
                if wert in z:
                    fund(
                        "Warnung",
                        f"{rel}:{n}",
                        "fristen",
                        f'„{wert}“ steht schon in data/konferenz.yaml (fristen: {name}); {{{{% frist "{name}" %}}}} '
                        "schreiben",
                    )
            uebrig += [m for m in DATUM_IM_TEXT.findall(z) if m not in fest]
        if uebrig:
            fund(
                "Hinweis",
                rel,
                "fristen",
                f"{len(uebrig)}× festes Datum im Text (z. B. „{uebrig[0]}“); wenn es eine Frist der Konferenz ist, "
                f'in data/konferenz.yaml unter fristen: eintragen und {{{{% frist "name" %}}}} schreiben',
            )


WOCHENTAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def eintrag_zeile(liste, i):
    """Zeile des i-ten Eintrags (ab 0) der Liste „liste:“ in data/konferenz.yaml, als 'pfad:zeile'."""
    pd = f"{PROJEKT}/data/konferenz.yaml"
    drin, n = False, -1
    for nr, z in enumerate(zeilen(pd), 1):
        if re.match(rf"^{liste}:", z):
            drin = True
        elif drin and re.match(r"^\S", z) and not z.startswith("#"):
            break
        elif drin and re.match(r"^\s*- ", z):
            n += 1
            if n == i:
                return f"data/konferenz.yaml:{nr}"
    return zeile(pd, f"{liste}:")


def pruefe_woche(k, beginn, ende):
    """
    Konferenzwoche: jedes datum gültig, in der Konferenzwoche und aufsteigend.

    Erster und letzter Tag passen zu konferenz_beginn und konferenz_ende.
    """
    tage = []
    for i, w in enumerate(k.get("woche") or []):
        if not isinstance(w, dict) or w.get("datum") in (None, ""):
            continue  # fehlendes Pflichtfeld meldet pruefe_konferenz_listen
        ort = eintrag_zeile("woche", i)
        try:
            d = datetime.strptime(str(w["datum"]), "%Y-%m-%d")
        except ValueError:
            fund("Fehler", ort, "woche", f'datum: „{w["datum"]}“ bitte als "JJJJ-MM-TT" in Anführungszeichen angeben')
            continue
        if not beginn <= d <= ende:
            fund(
                "Fehler",
                ort,
                "woche",
                f"datum: {d:%d.%m.%Y} liegt nicht zwischen konferenz_beginn und konferenz_ende "
                f"({beginn:%d.%m.}–{ende:%d.%m.%Y}); noch vom Vorjahr?",
            )
        elif tage and d <= tage[-1]:
            fund(
                "Fehler",
                ort,
                "woche",
                f"datum: {d:%d.%m.} kommt doppelt vor oder steht vor dem Tag davor; die Tage bitte nach Datum ordnen",
            )
        tage.append(d)
    wo = zeile(f"{PROJEKT}/data/konferenz.yaml", "woche:")
    if tage and tage[0] != beginn:
        fund("Fehler", wo, "woche", f"der erste Tag ({tage[0]:%d.%m.}) muss konferenz_beginn sein ({beginn:%d.%m.})")
    if tage and tage[-1] != ende:
        fund("Fehler", wo, "woche", f"der letzte Tag ({tage[-1]:%d.%m.}) muss konferenz_ende sein ({ende:%d.%m.})")


def pruefe_konferenz_listen(k, beginn=None, ende=None):
    """Felder und Werte der Listen in data/konferenz.yaml (Tippfehler, Preise als Text, art, seite/anker, Links)."""
    for liste, (pflicht, erlaubt) in KONFERENZ_LISTEN.items():
        eintraege = k.get(liste) or []
        if not isinstance(eintraege, list):
            fund(
                "Fehler",
                zeile(f"{PROJEKT}/data/konferenz.yaml", f"{liste}:"),
                liste,
                f"„{liste}:“ muss eine Liste sein (Einträge mit „- “)",
            )
            continue
        for i, e in enumerate(eintraege):
            ort = eintrag_zeile(liste, i)
            if not felder_pruefen(e, ort, liste, pflicht, erlaubt) and not isinstance(e, dict):
                continue
            # Extras mit Verknüpfung zu einem Termin: Tag und Link kommen aus dem Rahmenprogramm
            if liste == "extras" and "rahmenprogramm" in e and set(e) & {"wann", "seite", "anker"}:
                fund(
                    "Fehler",
                    ort,
                    liste,
                    "rahmenprogramm: Tag und Link kommen aus dem Termin in data/rahmenprogramm.yaml; "
                    "bitte löschen: " + ", ".join(sorted(set(e) & {"wann", "seite", "anker"})),
                )
            # Preise und Texte: keine Zahlen (0 erschiene als „nicht enthalten“),
            # keine Links in Texten, die selbst Link sind
            for f in ("vor_ort", "online", "preis") if liste in ("tickets", "extras") else ():
                if isinstance(e.get(f), (int, float)) and not isinstance(e.get(f), bool):
                    fund(
                        "Fehler",
                        ort,
                        liste,
                        f'{f}: {e[f]} bitte als Text in Anführungszeichen schreiben, z. B. {f}: "{e[f]} €"',
                    )
            if liste == "leistungen":
                for f in ("vor_ort", "online"):
                    if f in e and e[f] is not None and not isinstance(e[f], (bool, str)):
                        fund(
                            "Fehler",
                            ort,
                            liste,
                            f"{f}: nur true (enthalten), false (nicht enthalten) oder ein Text in Anführungszeichen",
                        )
            if liste == "woche" and e.get("art") not in (None, "konferenz", "workshops", "community"):
                fund(
                    "Fehler",
                    ort,
                    liste,
                    f"art: {e.get('art')} gibt es nicht; erlaubt: konferenz (Haupttag mit Vorträgen), workshops oder "
                    "community",
                )
            if e.get("anker") and not e.get("seite"):
                fund("Fehler", ort, liste, "anker: braucht auch seite: (die Seite, auf der die Sprungmarke steht)")
            if liste != "menue" and e.get("seite") and not seitendatei(e["seite"]):  # menue prüft pruefe_quellen
                fund(
                    "Fehler",
                    ort,
                    liste,
                    f"seite: {e['seite']} gibt es nicht in content/ (Dateiname ohne .md, z. B. anmeldung oder "
                    "rahmenprogramm/exkursionen)",
                )
            als_link = {"tickets": "hinweis", "leistungen": "text", "extras": "name"}.get(liste)
            if liste == "menue" or (als_link and e.get("seite")):
                feld = "text" if liste == "menue" else als_link
                if LINK_IM_TEXT.search(str(e.get(feld) or "")):
                    fund(
                        "Fehler",
                        ort,
                        liste,
                        f"{feld}: enthält einen Link, wird aber selbst schon als Link angezeigt; den Link im Text "
                        "entfernen",
                    )
            for feld, wert in e.items():
                if isinstance(wert, str) and re.search(r"\]\(#", wert):
                    fund(
                        "Fehler",
                        ort,
                        liste,
                        f"{feld}: Sprungmarke im Text („(#…)“); stattdessen seite: und anker: verwenden, dann prüft "
                        "make pruefen das Ziel",
                    )
            if liste == "tickets" and e.get("vor_ort_frei_waehlbar") and e.get("vor_ort"):
                fund(
                    "Fehler",
                    ort,
                    liste,
                    "vor_ort und vor_ort_frei_waehlbar schließen sich aus; vor_ort löschen (der Betrag „0–…“ wird aus "
                    "dem regulären Preis berechnet)",
                )
            if liste == "tickets" and e.get("art") not in (None, "", "regulaer", "ermaessigt"):
                fund(
                    "Fehler",
                    ort,
                    liste,
                    f"art: {e.get('art')} gibt es nicht; erlaubt: regulaer, ermaessigt oder weglassen",
                )
            # wann: Wochentag und Datum müssen zur Konferenzwoche passen (sonst steht dort meist noch das Vorjahr)
            if liste == "extras" and isinstance(e.get("wann"), str) and beginn and ende:
                for tag, monat in re.findall(r"(?<![\d.])(\d{1,2})\.(\d{1,2})\.(?!\d)", e["wann"]):
                    try:
                        d = datetime(beginn.year, int(monat), int(tag))
                    except ValueError:
                        fund("Fehler", ort, liste, f"wann: „{tag}.{monat}.“ ist kein gültiges Datum")
                        continue
                    if not beginn <= d <= ende:
                        fund(
                            "Fehler",
                            ort,
                            liste,
                            f"wann: {tag}.{monat}. liegt nicht in der Konferenzwoche ({beginn:%d.%m.}–{ende:%d.%m.}); "
                            "noch vom Vorjahr?",
                        )
                    genannt = [w for w in WOCHENTAGE if w in e["wann"]]
                    if len(genannt) == 1 and genannt[0] != WOCHENTAGE[d.weekday()]:
                        fund(
                            "Fehler",
                            ort,
                            liste,
                            f"wann: der {tag}.{monat}.{beginn.year} ist ein {WOCHENTAGE[d.weekday()]}, nicht "
                            f"{genannt[0]}",
                        )
    tickets = [t for t in (k.get("tickets") or []) if isinstance(t, dict)]
    arten = [t.get("art") for t in tickets]
    ort = zeile(f"{PROJEKT}/data/konferenz.yaml", "tickets:")
    if arten.count("regulaer") != 1:
        fund(
            "Fehler",
            ort,
            "tickets",
            f"genau ein Ticket braucht „art: regulaer“ (gefunden: {arten.count('regulaer')}); sein Preis steht oben "
            "auf der Anmeldeseite",
        )
    if arten.count("ermaessigt") > 1:
        fund("Fehler", ort, "tickets", "höchstens ein Ticket darf „art: ermaessigt“ haben")
    if k.get("woche") and not any(isinstance(w, dict) and w.get("art") == "konferenz" for w in k["woche"]):
        fund(
            "Warnung",
            zeile(f"{PROJEKT}/data/konferenz.yaml", "woche:"),
            "woche",
            "kein Tag mit „art: konferenz“; der Text „Mittwoch bis Freitag“ (haupttage_text) bleibt dann leer",
        )
    for feld, wert in (
        ("beschreibung", k.get("beschreibung")),
        ("alt", (k.get("foto") or {}).get("alt") if isinstance(k.get("foto"), dict) else None),
    ):
        if LINK_IM_TEXT.search(str(wert or "")) or re.search(r"\*\*|__", str(wert or "")):
            fund(
                "Warnung",
                zeile(f"{PROJEKT}/data/konferenz.yaml", f"{feld}:"),
                "daten",
                f"{'foto.alt' if feld == 'alt' else feld}: wird nicht als Markdown angezeigt (Suchmaschinen bzw. "
                "Alternativtext); bitte ohne Links und Formatierung",
            )
