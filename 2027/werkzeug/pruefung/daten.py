"""Quelldateien: Dateinamen, Seitenköpfe, Menü und data/ (Team, Formate, Rahmenprogramm, Hinweise, Bildungszeit)."""

from collections import defaultdict
from datetime import datetime
import glob
import json
import os
from pathlib import Path
import re
import tomllib

from PIL import Image

import bild  # Bildregeln stehen in werkzeug/bild.py
from pruefung.basis import (
    ALT_OHNE_AUSSAGE,
    DATEINAME,
    felder_pruefen,
    fund,
    INHALT_NAME,
    inhaltspfade,
    kopfdaten,
    NAV_OHNE_MENUE,
    PROJEKT,
    seitendatei,
    zeile,
    zeilen,
)
from pruefung.konferenz import (
    eintrag_zeile,
    pruefe_fristen,
    pruefe_konferenz_felder,
    pruefe_konferenz_listen,
    pruefe_sponsoren_zeigen,
    pruefe_woche,
)

BUNDESLAENDER = (
    "Baden-Württemberg",
    "Bayern",
    "Berlin",
    "Brandenburg",
    "Bremen",
    "Hamburg",
    "Hessen",
    "Mecklenburg-Vorpommern",
    "Niedersachsen",
    "Nordrhein-Westfalen",
    "Rheinland-Pfalz",
    "Saarland",
    "Sachsen",
    "Sachsen-Anhalt",
    "Schleswig-Holstein",
    "Thüringen",
)


def pruefe_bildungszeit(eintraege):
    """data/bildungszeit.yaml: jedes Land genau einmal, bekannter Status, Bescheid nur bei anerkannt und vorhanden."""
    ort = "data/bildungszeit.yaml"
    if not isinstance(eintraege, list):
        fund("Fehler", ort, "bildungszeit", "muss eine Liste von Einträgen sein (jeder beginnt mit „- land:“)")
        return
    gesehen = set()
    for e in eintraege:
        if not isinstance(e, dict):
            fund("Fehler", ort, "bildungszeit", "jeder Eintrag beginnt mit „- land:“")
            continue
        land = str(e.get("land", ""))
        wo = zeile(f"{PROJEKT}/{ort}", f'land: "{land}"')
        felder_pruefen(e, wo, "bildungszeit", {"land"}, {"land", "status", "bescheid", "frist_wochen"}, "Bildungszeit")
        if land not in BUNDESLAENDER:
            fund("Fehler", wo, "bildungszeit", f"„{land}“ ist kein Bundesland; Schreibweise wie {BUNDESLAENDER[-1]}")
        elif land in gesehen:
            fund("Fehler", wo, "bildungszeit", f"{land} steht zweimal; jedes Land nur einmal, den Stand über status")
        gesehen.add(land)
        status = str(e.get("status") or "")
        bescheid = str(e.get("bescheid") or "")
        if status not in ("anerkannt", "beantragt", "abgelehnt", "kein_antrag", ""):
            fund(
                "Fehler",
                wo,
                "bildungszeit",
                f"status „{status}“ gibt es nicht; erlaubt sind anerkannt, beantragt, abgelehnt, kein_antrag",
            )
        if bescheid and status != "anerkannt":
            fund("Warnung", wo, "bildungszeit", f"{land}: bescheid steht nur bei anerkannt; hier wird er nicht gezeigt")
        if bescheid and not os.path.isfile(f"{PROJEKT}/static/{bescheid}"):
            fund(
                "Fehler",
                wo,
                "bildungszeit",
                f"bescheid „{bescheid}“ gibt es nicht unter static/; am einfachsten neu ablegen mit "
                f'make bildungszeit LAND={land} BESCHEID="~/Downloads/bescheid.pdf"',
            )
        frist = e.get("frist_wochen")
        if frist not in (None, "") and (type(frist) is not int or not 1 <= frist <= 26):
            fund(
                "Fehler",
                wo,
                "bildungszeit",
                f"{land}: frist_wochen „{frist}“ muss eine ganze Zahl von 1 bis 26 sein (ohne Anführungszeichen)",
            )
        if status == "anerkannt" and not bescheid:
            fund("Hinweis", wo, "bildungszeit", f"{land} ist anerkannt, aber ohne Bescheid zum Herunterladen")
    for land in BUNDESLAENDER:
        if land not in gesehen:
            fund("Warnung", ort, "bildungszeit", f'{land} fehlt; mit status: "" eintragen, wenn der Stand offen ist')


def pruefe_karte(ort):
    """Der Kompass auf der Bildungszeit-Karte steht am Konferenzort aus data/konferenz.yaml."""
    datei = Path(PROJEKT, "assets", "karten", "bundeslaender.json")
    if not datei.is_file():
        return
    ort = ort if isinstance(ort, dict) else {}
    karte = json.loads(datei.read_text(encoding="utf-8")).get("ort") or {}
    if any(ort.get(feld) != karte.get(feld) for feld in ("breite", "laenge")):
        fund(
            "Fehler",
            "data/konferenz.yaml",
            "bildungszeit",
            "ort: breite oder laenge geändert, der Kompass auf der Karte steht noch am alten Ort; "
            "bitte make bildungszeit-karte aufrufen",
        )


def pruefe_hinweise(hinweise, konferenz_ende=""):
    """data/hinweise.yaml: Felder, Zeitraum, Bilder und die Seitenangaben in nur und ausser."""
    ort = "data/hinweise.yaml"
    if not isinstance(hinweise, list):
        fund("Fehler", ort, "hinweise", "muss eine Liste von Einträgen sein (jeder beginnt mit „- titel:“)")
        return
    pfade = inhaltspfade()
    for i, h in enumerate(hinweise, 1):
        wo = zeile(f"{PROJEKT}/{ort}", f'titel: "{h.get("titel", "")}"') if isinstance(h, dict) else ort
        if not isinstance(h, dict):
            fund("Fehler", ort, "hinweise", f"Eintrag {i} ist kein Eintrag mit Feldern")
            continue
        felder_pruefen(
            h,
            wo,
            "hinweise",
            {"titel", "link"},
            {"titel", "link", "absender", "text", "linktext", "bild", "ab", "bis", "phase", "ausser", "nur"},
            "Hinweis",
        )
        if h.get("link") and not re.match(r"^(https?://|/)", str(h["link"])):
            fund("Fehler", wo, "hinweise", f"link „{h['link']}“ muss mit https:// oder / beginnen")
        for f in ("ab", "bis"):
            if f in h and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(h[f])):
                fund("Fehler", wo, "hinweise", f"{f}: „{h[f]}“ ist kein Datum der Form JJJJ-MM-TT")
        if "ab" in h and "bis" in h and str(h["ab"]) > str(h["bis"]):
            fund("Fehler", wo, "hinweise", "ab liegt nach bis")
        if "phase" in h:
            phasen = h["phase"] if isinstance(h["phase"], list) else [h["phase"]]
            falsch = [p for p in phasen if p not in ("vor", "shop", "woche", "nach")]
            if falsch or not phasen:
                fund(
                    "Fehler",
                    wo,
                    "hinweise",
                    f"phase: „{', '.join(map(str, falsch))}“ gibt es nicht; erlaubt sind vor, shop, woche, nach, "
                    "mehrere als Liste, z. B. phase: [shop, woche]",
                )
            if "ab" in h or "bis" in h:
                fund("Fehler", wo, "hinweise", "phase und ab/bis zusammen geht nicht; nur eins von beiden angeben")
        # ohne bis und ohne phase endet ein Hinweis mit der Konferenz (ADR 0060)
        bis = str(h["bis"]) if "bis" in h else ("" if "phase" in h else konferenz_ende)
        if "ab" in h and "bis" not in h and "phase" not in h and bis and str(h["ab"]) > bis:
            fund(
                "Fehler",
                wo,
                "hinweise",
                f"ab {h['ab']} liegt nach dem Konferenzende {bis}, ohne bis endet der Hinweis aber dort; "
                "bis eintragen, oder ab durch phase: nach ersetzen",
            )
        elif bis and bis < datetime.now().strftime("%Y-%m-%d"):
            fund(
                "Hinweis",
                wo,
                "hinweise",
                f"„{h.get('titel')}“ ist seit {bis} abgelaufen und wird nicht mehr gezeigt; Eintrag löschen?",
            )
        if h.get("bild") and not os.path.exists(f"{PROJEKT}/static/{h['bild']}"):
            fund("Fehler", wo, "hinweise", f"bild „{h['bild']}“ gibt es nicht unter static/")
        for f in ("ausser", "nur"):
            muster = h.get(f) or []
            if not isinstance(muster, list):
                fund("Fehler", wo, "hinweise", f'{f} muss eine Liste sein, z. B. {f}: ["/sponsor/*"]')
                continue
            for m in muster:
                rx = re.compile("^" + re.escape(str(m)).replace(r"\*", "[^/]*") + "$")
                if not str(m).startswith("/"):
                    fund("Fehler", wo, "hinweise", f'{f}: „{m}“ muss mit / beginnen, z. B. "/sponsor/*" oder "/faq"')
                elif not any(rx.match(p) for p in pfade):
                    fund(
                        "Warnung",
                        wo,
                        "hinweise",
                        f"{f}: „{m}“ passt auf keine Seite; Schreibweise wie unter content/ ohne .md, z. B. "
                        '"/sponsor/*"',
                    )


def pruefe_quellen(daten):
    """Quelldateien prüfen: Dateinamen, Daten in konferenz.yaml und den anderen Dateien in data/."""
    k = daten["konferenz"]
    # Dateinamen
    for p in glob.glob(f"{PROJEKT}/content/**/*", recursive=True):
        if os.path.isfile(p) and not INHALT_NAME.match(os.path.basename(p)):
            fund(
                "Warnung",
                os.path.relpath(p, PROJEKT),
                "dateiname",
                "nur Kleinbuchstaben, Ziffern und Bindestrich, Endung .md",
            )
    for p in glob.glob(f"{PROJEKT}/static/**/*", recursive=True):
        if os.path.isfile(p) and not DATEINAME.match(os.path.basename(p)):
            fund(
                "Warnung",
                os.path.relpath(p, PROJEKT),
                "dateiname",
                "nur Kleinbuchstaben, Ziffern und Bindestrich (werkzeug/bild.py benennt beim Verkleinern um)",
            )

    # Kopfdaten aller Seiten
    navs = {}
    for p in sorted(glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)):
        kd = kopfdaten(p)
        if kd is None:
            fund("Fehler", os.path.relpath(p, PROJEKT), "kopfdaten", "Datei beginnt nicht mit --- … ---")
            continue
        # Einträge ohne eigene Seite (build: render: never) erscheinen in keinem Menü und brauchen kein nav
        for feld in ("title",) if (kd.get("build") or {}).get("render") == "never" else ("title", "nav"):
            if not kd.get(feld):
                fund("Fehler", os.path.relpath(p, PROJEKT), "kopfdaten", f"Feld „{feld}:“ fehlt")
        navs[p] = kd.get("nav")

    # Menü
    menue_navs = set()
    for e in k.get("menue", []):
        p = seitendatei(e.get("seite", ""))
        if not p:
            fund(
                "Fehler",
                zeile(f"{PROJEKT}/data/konferenz.yaml", f"seite: {e.get('seite')}"),
                "menue",
                f"Seite „{e.get('seite')}“ gibt es nicht in content/",
            )
        else:
            menue_navs.add(navs.get(p))
    for p, nav in navs.items():
        if nav and nav not in menue_navs | NAV_OHNE_MENUE:
            fund(
                "Warnung",
                zeile(p, "nav:"),
                "kopfdaten",
                f"nav: {nav} passt zu keinem Menüpunkt; erlaubt: {', '.join(sorted(menue_navs | NAV_OHNE_MENUE))}",
            )

    # Team (data/team.yaml)
    datei = f"{PROJEKT}/data/team.yaml"
    for t in daten["team"]:
        ort = zeile(datei, f'name: "{t.get("name")}"') if isinstance(t, dict) else "data/team.yaml"
        felder_pruefen(t, ort, "team", pflicht={"name", "rolle"}, erlaubt={"name", "rolle", "foto", "link"})
        if isinstance(t, dict) and t.get("foto") and not os.path.isfile(f"{PROJEKT}/static/{t['foto']}"):
            fund("Fehler", ort, "team", f"Foto static/{t['foto']} fehlt")

    # Formate des Call for Participation (data/formate.yaml)
    datei = f"{PROJEKT}/data/formate.yaml"
    anker = set()
    for e in daten["formate"]:
        ort = zeile(datei, f'name: "{e.get("name")}"') if isinstance(e, dict) else "data/formate.yaml"
        if not felder_pruefen(
            e,
            ort,
            "formate",
            pflicht={"name", "anker", "minuten", "ticket", "text"},
            erlaubt={"name", "anker", "pretalx", "minuten", "ticket", "text"},
        ):
            continue
        if not isinstance(e["ticket"], str) or not e["ticket"].strip():
            fund(
                "Fehler",
                ort,
                "formate",
                'ticket: muss ein Text in Anführungszeichen sein: "ja", "nein" oder ein kurzer Text. '
                "Ohne Anführungszeichen werden yes, true oder on zu einem Wahrheitswert, und das Format fällt aus der "
                "Regel zum Gutscheincode",
            )
        minuten = e["minuten"] if isinstance(e["minuten"], list) else [e["minuten"]]
        if not all(isinstance(x, int) for x in minuten):
            fund(
                "Fehler",
                ort,
                "formate",
                "minuten: nur ganze Zahlen ohne „Min.“, z. B. minuten: 20 oder minuten: [90, 180]",
            )
        namen = e.get("pretalx", e["name"])
        if isinstance(namen, list) and len(namen) != len(minuten):
            fund(
                "Fehler",
                ort,
                "formate",
                f"pretalx: nennt {len(namen)} Einreichungsarten, minuten: hat {len(minuten)} Werte; je Art eine Dauer",
            )
        a = str(e["anker"])
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a):
            fund("Fehler", ort, "formate", f"anker „{a}“: nur Kleinbuchstaben, Ziffern und Bindestriche")
        if a in anker:
            fund("Fehler", ort, "formate", f"anker „{a}“ gibt es zweimal")
        anker.add(a)

    # Rahmenprogramm und Exkursionen (data/rahmenprogramm.yaml)
    datei = f"{PROJEKT}/data/rahmenprogramm.yaml"
    anker = set()
    for e in daten["rahmenprogramm"]:
        ort = zeile(datei, f'titel: "{e.get("titel")}"') if isinstance(e, dict) else "data/rahmenprogramm.yaml"
        if not felder_pruefen(
            e,
            ort,
            "rahmenprogramm",
            pflicht={"titel", "anker", "termine", "text"},
            erlaubt={
                "titel",
                "anker",
                "termine",
                "zeitangabe",
                "kurz",
                "text",
                "exkursion",
                "abgesagt",
                "hoehepunkt",
            },
        ):
            continue
        a = str(e["anker"])
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a):
            fund("Fehler", ort, "rahmenprogramm", f"anker „{a}“: nur Kleinbuchstaben, Ziffern und Bindestriche")
        if a in anker:
            fund(
                "Fehler",
                ort,
                "rahmenprogramm",
                f"anker „{a}“ gibt es zweimal (auch als Anker eines weiteren Termins, z. B. „name-2“)",
            )
        anker.add(a)
        if not isinstance(e["termine"], list) or not e["termine"]:
            fund(
                "Fehler",
                ort,
                "rahmenprogramm",
                'termine: als Liste in eckigen Klammern, auch bei einem Termin, z. B. termine: ["2027-03-10 15:30"]',
            )
            continue
        termine = e["termine"]
        # Weitere Termine bekommen auf der Seite und im Kalender die Anker „<anker>-2“, „<anker>-3“ …
        # (shortcodes/rahmenprogramm.html)
        for i in range(2, len(termine) + 1):
            if f"{a}-{i}" in anker:
                fund(
                    "Fehler",
                    ort,
                    "rahmenprogramm",
                    f"Anker „{a}-{i}“ gibt es doppelt: so heißt der {i}. Termin dieses Eintrags, aber auch ein anderer "
                    "Eintrag",
                )
            anker.add(f"{a}-{i}")
        for t in termine:
            # Uhrzeit immer zweistellig („09:30“), sonst sortiert die Seite „9:30“ nach „18:30“
            if not re.fullmatch(r"\d{4}-\d\d-\d\d( \d\d:\d\d)?", str(t)):
                fund(
                    "Fehler",
                    ort,
                    "rahmenprogramm",
                    f'Termin „{t}“: Form "JJJJ-MM-TT SS:MM" in Anführungszeichen, Uhrzeit zweistellig, z. B. '
                    '"2027-03-10 09:30"',
                )
                continue
            try:
                datetime.strptime(str(t), "%Y-%m-%d %H:%M" if len(str(t)) > 10 else "%Y-%m-%d")
            except ValueError:
                fund(
                    "Fehler",
                    ort,
                    "rahmenprogramm",
                    f'Termin „{t}“: kein gültiges Datum oder keine gültige Uhrzeit, z. B. "2027-03-10 15:30"',
                )
                continue
            if not str(k["konferenz_beginn"]) <= str(t)[:10] <= str(k["konferenz_ende"]):
                fund(
                    "Warnung",
                    ort,
                    "rahmenprogramm",
                    f"Termin {t} liegt außerhalb der Konferenz ({k['konferenz_beginn']} bis {k['konferenz_ende']})",
                )
        if "abgesagt" in e and not isinstance(e["abgesagt"], bool):
            fund("Fehler", ort, "rahmenprogramm", "abgesagt: nur true oder false")
        h = e.get("hoehepunkt")
        if "hoehepunkt" in e and not (isinstance(h, bool) or (isinstance(h, str) and h.strip())):
            fund(
                "Fehler",
                ort,
                "rahmenprogramm",
                "hoehepunkt: true (mit dem Titel) oder ein kurzer Text in Anführungszeichen, "
                'z. B. hoehepunkt: "Mapathon"',
            )
        if "exkursion" in e:
            felder_pruefen(
                e["exkursion"],
                ort,
                "rahmenprogramm",
                pflicht={"treffpunkt", "anmeldung"},
                erlaubt={"treffpunkt", "betreuung", "dauer", "anmeldung"},
                name="exkursion",
            )

    # Extras, die mit einem Termin verknüpft sind: den Termin muss es geben, abgesagt gehört er nicht mehr dazu
    termine = {str(e.get("anker")): e for e in daten["rahmenprogramm"] if isinstance(e, dict)}
    for i, x in enumerate(k.get("extras") or []):
        if not isinstance(x, dict):
            continue
        ziel = x.get("rahmenprogramm")
        if ziel is not None and str(ziel) not in termine:
            fund(
                "Fehler",
                eintrag_zeile("extras", i),
                "extras",
                f"rahmenprogramm: {ziel} gibt es in data/rahmenprogramm.yaml nicht (anker des Termins angeben)",
            )
        elif ziel is not None and termine[str(ziel)].get("abgesagt") is True:
            fund(
                "Warnung",
                eintrag_zeile("extras", i),
                "extras",
                f"der Termin „{ziel}“ ist abgesagt; das Extra aus der Liste löschen (und im Ticketshop schließen)",
            )
        # Von Hand auf einen Termin verlinkt und mit Tag: der Tag steht dann doppelt
        elif ziel is None and x.get("seite") == "rahmenprogramm" and str(x.get("anker")) in termine and x.get("wann"):
            fund(
                "Warnung",
                eintrag_zeile("extras", i),
                "extras",
                f"Tag steht schon beim Termin „{x.get('anker')}“; statt wann, seite und anker "
                f"„rahmenprogramm: {x.get('anker')}“ schreiben, dann zieht der Tag beim Verschieben mit",
            )

    # Bilder im Markdown: Alternativtext
    for p in glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True):
        for n, z in enumerate(zeilen(p), 1):
            for alt in re.findall(r"!\[([^\]]*)\]\(", z):
                if not alt.strip() or ALT_OHNE_AUSSAGE.match(alt.strip()):
                    fund(
                        "Warnung",
                        f"{os.path.relpath(p, PROJEKT)}:{n}",
                        "alt-text",
                        f"Bild braucht einen beschreibenden Text in ![…], nicht „{alt}“",
                    )

    # Bildgrößen
    for p in glob.glob(f"{PROJEKT}/static/**/*", recursive=True):
        if not re.search(r"\.(jpe?g|png|webp|gif)$", p, re.IGNORECASE):
            continue
        kb = os.path.getsize(p) // 1024
        try:
            b, h = Image.open(p).size
        except Exception:
            fund("Fehler", os.path.relpath(p, PROJEKT), "bild", "Bild lässt sich nicht öffnen")
            continue
        px, art = bild.regel(os.path.relpath(p, f"{PROJEKT}/static"))
        if kb > bild.KB_GRENZE or max(b, h) > px * 2:
            fund("Fehler", os.path.relpath(p, PROJEKT), "bild", f"{kb} KB, {b}×{h} px; „make bilder“ verkleinert es")
        elif kb > bild.KB_ZIEL or max(b, h) > px:
            fund(
                "Warnung",
                os.path.relpath(p, PROJEKT),
                "bild",
                f"{kb} KB, {b}×{h} px; Ziel für {art}: höchstens {bild.KB_ZIEL} KB und {px} px; „make bilder“",
            )

    # Dateien in static/, auf die nichts verweist: nur ein Hinweis, Ersatzversionen dürfen im Repository liegen
    texte = ""
    for ordner in bild.VERWEIS_ORDNER:
        for p in glob.glob(f"{PROJEKT}/{ordner}/**/*", recursive=True):
            if os.path.isfile(p) and p.endswith((".md", ".yaml", ".csv", ".html", ".css", ".toml")):
                texte += Path(p).read_text(encoding="utf-8")
    for p in glob.glob(f"{PROJEKT}/static/**/*", recursive=True):
        rel = os.path.relpath(p, f"{PROJEKT}/static")
        if os.path.isfile(p) and rel not in texte:
            fund(
                "Hinweis",
                f"static/{rel}",
                "unbenutzt",
                "wird derzeit auf keiner Seite verwendet (erlaubt, z. B. für einen späteren Austausch)",
            )

    pruefe_konferenz_felder(k)
    pruefe_sponsoren_zeigen(k)
    pruefe_fristen(k)

    # Jobbörse: Platzhalter der Vorlage dürfen nicht veröffentlicht werden
    pj = f"{PROJEKT}/content/jobboerse.md"
    if (
        os.path.exists(pj)
        and not (kopfdaten(pj) or {}).get("draft")
        and "TT.MM" in Path(pj).read_text(encoding="utf-8")
    ):
        fund(
            "Fehler",
            zeile(pj, "TT.MM"),
            "jobboerse",
            "die Jobbörse ist sichtbar, aber der Zeitraum ist noch „TT.MM.“; Daten eintragen, den Satz mit „TT.MM.“ "
            "löschen (gibt es keine digitale Jobbörse) oder wieder draft: true setzen",
        )

    # Datenfelder, die keine Vorlage benutzt
    vorlagen = "".join(
        Path(p).read_text(encoding="utf-8") for p in glob.glob(f"{PROJEKT}/layouts/**/*.html", recursive=True)
    )
    texte = "".join(
        Path(p).read_text(encoding="utf-8") for p in glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)
    )
    schluessel = list(k.keys()) + list((k.get("links") or {}).keys())
    for s in schluessel:
        if not re.search(rf"\.{re.escape(s)}\b", vorlagen) and not re.search(
            rf'wert "(links\.)?{re.escape(s)}"', texte
        ):
            fund(
                "Warnung",
                zeile(f"{PROJEKT}/data/konferenz.yaml", f"{s}:"),
                "daten",
                f"„{s}“ wird nirgends verwendet; entfernen oder verwenden",
            )

    # Datumsangaben und Konferenzwoche
    try:
        start_genau = len(str(k.get("shop_start", ""))) != 7  # "JJJJ-MM": Tag des Ticketstarts steht noch nicht fest
        start = datetime.strptime(str(k["shop_start"]), "%Y-%m-%d" if start_genau else "%Y-%m")
        beginn, ende = (datetime.strptime(str(k[f]), "%Y-%m-%d") for f in ("konferenz_beginn", "konferenz_ende"))
    except (KeyError, ValueError) as fehler:
        fund(
            "Fehler",
            "data/konferenz.yaml",
            "daten",
            'konferenz_beginn, konferenz_ende als "JJJJ-MM-TT" angeben, shop_start ebenso oder als "JJJJ-MM" '
            f"({fehler})",
        )
        pruefe_konferenz_listen(k)
    else:
        if not start < beginn <= ende:
            fund(
                "Fehler",
                zeile(f"{PROJEKT}/data/konferenz.yaml", "shop_start:"),
                "daten",
                "Reihenfolge stimmt nicht: shop_start < konferenz_beginn <= konferenz_ende",
            )
        basis = tomllib.loads(Path(f"{PROJEKT}/hugo.toml").read_text(encoding="utf-8")).get("baseURL", "")
        ordner = os.path.basename(PROJEKT)
        if f"/{beginn.year}/" not in basis:
            fund(
                "Fehler",
                zeile(f"{PROJEKT}/hugo.toml", "baseURL"),
                "jahr",
                f"baseURL {basis} passt nicht zu konferenz_beginn {beginn.year}",
            )
        if re.fullmatch(r"\d{4}", ordner) and ordner != str(beginn.year):
            fund(
                "Fehler",
                "data/konferenz.yaml",
                "jahr",
                f"Ordner {ordner} passt nicht zu konferenz_beginn {beginn.year}",
            )
        pruefe_woche(k, beginn, ende)
        pruefe_konferenz_listen(k, beginn, ende)

        # Werte aus data/konferenz.yaml, die in Texten noch fest stehen
        if not start_genau and datetime.now() >= start:
            fund(
                "Warnung",
                zeile(f"{PROJEKT}/data/konferenz.yaml", "shop_start:"),
                "daten",
                f"shop_start: der {start:%m/%Y} hat begonnen, aber der Tag des Ticketstarts fehlt; bis er als "
                '"JJJJ-MM-TT" eingetragen ist, zeigt die Website keinen Ticketshop',
            )
        fest = {
            f"{d:%d.%m.%Y}": n
            for d, n in ((start, "shop_start_text"), (beginn, "beginn_text"), (ende, "ende_text"))
            if d is not start or start_genau
        }
        # nur Links, die sich jedes Jahr ändern (mit Jahreszahl); Vereinskanäle u. Ä. dürfen auch im Text stehen
        fest.update(
            {
                w: f"links.{n}"
                for n, w in (k.get("links") or {}).items()
                if isinstance(w, str) and w.startswith("http") and str(beginn.year) in w
            }
        )
        for p in glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True):
            for n, z in enumerate(zeilen(p), 1):
                for wert, name in fest.items():
                    if wert in z:
                        fund(
                            "Warnung",
                            f"{os.path.relpath(p, PROJEKT)}:{n}",
                            "doppelt",
                            f'„{wert}“ steht schon in data/konferenz.yaml; {{{{% wert "{name}" %}}}} schreiben',
                        )

    # Feste Jahreszahlen in Vorlagen (gehören nach data/konferenz.yaml)
    for p in glob.glob(f"{PROJEKT}/layouts/**/*.html", recursive=True):
        for n, z in enumerate(zeilen(p), 1):
            for j in re.findall(r"(?<![\d.])20[1-3]\d(?!\d)", z):
                fund(
                    "Warnung",
                    f"{os.path.relpath(p, PROJEKT)}:{n}",
                    "jahr",
                    f"Jahreszahl {j} fest in der Vorlage; aus data/konferenz.yaml nehmen",
                )

    # Vorjahr in Inhalten und Daten (Hinweis für den Jahreswechsel)
    alt = str(int(str(k["konferenz_beginn"])[:4]) - 1)
    zaehler = defaultdict(int)
    for p in glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True) + glob.glob(f"{PROJEKT}/data/*.yaml"):
        for z in zeilen(p):
            # Jahr am Anfang eines Dateinamens (data/2026-05-20-bescheid….pdf) ist kein veralteter Text,
            # ebenso das Datum im Kennzeichen „# make fahrplan, 2026-12-21“
            text = re.sub(r"# make \w+, \d{4}-\d\d-\d\d", "", z)
            zaehler[os.path.relpath(p, PROJEKT)] += len(re.findall(rf"(?<![\d/]){alt}(?!\d)", text))
    for p, n in sorted(zaehler.items()):
        if n:
            fund("Hinweis", p, "vorjahr", f"{n}× „{alt}“; beim Jahreswechsel prüfen, ob das noch stimmt")
