"""Sponsorenseiten in content/sponsor/: Felder, Logos, Texte, Vorträge und Dienstleisterangaben."""

from collections import defaultdict
import os
from pathlib import Path
import re

from pruefung.basis import (
    felder_pruefen,
    fund,
    kopfdaten,
    PROJEKT,
    SPONSOR_PLATZHALTER,
    SPONSOR_STUFEN,
    SPONSOR_TEXT_LAENGE,
    zeile,
)

SPONSOR_FELDER = {
    "title",
    "name",
    "stufe",
    "logo",
    "weight",
    "draft",
    "build",
    "nav",
    "description",
    "kurz",
    "website",
    "links",
    "email",
    "telefon",
    "adresse",
    "social",
    "stand",
    "vortraege",
    "jobs",
    "dienstleister",
}
URL = re.compile(r"^https?://\S+$")
VORTRAG_FELDER = {"code", "aktiv", "titel", "art", "beginn", "raum"}  # titel bis raum trägt make fahrplan ein
DIENSTLEISTER_FELDER = {"name", "aktiv", "betreut", "unterstuetzt"}  # betreut, unterstuetzt: make dienstleister


def pruefe_sponsor_vortraege(k, pd):
    """vortraege: code und aktiv; ein aktiver Vortrag erscheint erst mit titel und beginn (make fahrplan)."""
    codes = set()
    for e in k.get("vortraege") or []:
        if not isinstance(e, dict) or not {"code", "aktiv"} <= set(e) or set(e) - VORTRAG_FELDER:
            fund(
                "Fehler",
                zeile(pd, "vortraege:"),
                "sponsor",
                f"vortraege: jeder Eintrag braucht code und aktiv, dazu nur titel, art, beginn, raum; gefunden: {e}",
            )
            continue
        wo = zeile(pd, f"code: {e['code']}")
        if not isinstance(e["aktiv"], bool):
            fund("Fehler", wo, "sponsor", f"vortraege: aktiv bei {e['code']} muss true oder false sein")
        if e["code"] in codes:
            fund("Fehler", wo, "sponsor", f"vortraege: {e['code']} steht doppelt")
        codes.add(e["code"])
        if e.get("beginn") and not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", str(e["beginn"])):
            fund("Fehler", wo, "sponsor", f'vortraege: beginn bei {e["code"]} als "JJJJ-MM-TT SS:MM"')
        if e["aktiv"] is True and not (e.get("titel") and e.get("beginn")):
            fund(
                "Warnung",
                wo,
                "sponsor",
                f"vortraege: {e['code']} ist aktiv, aber ohne titel und beginn; erscheint erst nach make fahrplan "
                "(braucht Internet)",
            )


def pruefe_sponsor_dienstleister(k, pd):
    """dienstleister: name und aktiv; betreut und unterstuetzt sind Listen mit titel und url."""
    dl = k.get("dienstleister")
    if dl is None:
        return
    wo = zeile(pd, "dienstleister:")
    if (
        not isinstance(dl, dict)
        or not {"name", "aktiv"} <= set(dl)
        or set(dl) - DIENSTLEISTER_FELDER
        or not isinstance(dl["aktiv"], bool)
    ):
        fund(
            "Fehler",
            wo,
            "sponsor",
            "dienstleister: braucht name und aktiv (true oder false), dazu nur betreut und unterstuetzt; "
            f"gefunden: {dl}",
        )
        return
    if dl["aktiv"] and not dl["name"]:
        fund(
            "Fehler", wo, "sponsor", "dienstleister: aktiv: true, aber kein name; den Namen aus …/firma/NAME eintragen"
        )
    for f in ("betreut", "unterstuetzt"):
        liste = dl.get(f)
        if liste is not None and (
            not isinstance(liste, list) or any(not isinstance(p, dict) or set(p) != {"titel", "url"} for p in liste)
        ):
            fund("Fehler", wo, "sponsor", f"dienstleister: {f} ist eine Liste mit je titel und url")
    if dl["aktiv"] and dl["name"] and "betreut" not in dl and "unterstuetzt" not in dl:
        fund(
            "Warnung",
            wo,
            "sponsor",
            "dienstleister: aktiv, aber ohne Projekte; Abschnitt „Open Source“ erscheint erst nach make dienstleister "
            "(braucht Internet)",
        )


def pruefe_sponsorseiten():
    """Sponsoren, Medienpartner, Veranstalter und Kooperationspartner: je eine Datei content/sponsor/<name>.md."""
    staende = defaultdict(list)
    for d in sorted(os.listdir(f"{PROJEKT}/content/sponsor")):
        if not d.endswith(".md") or d == "_index.md":
            continue
        pd = f"{PROJEKT}/content/sponsor/{d}"
        ort = os.path.relpath(pd, PROJEKT)
        k = kopfdaten(pd) or {}
        felder_pruefen(k, ort, "sponsor", {"title", "stufe", "logo", "website"}, SPONSOR_FELDER, "Seitenkopf")
        text = Path(pd).read_text(encoding="utf-8").split("---", 2)[-1]
        # Länge wie im Programmheft: ohne Markdown-Zeichen und Link-Adressen, Leerzeichen zählen mit
        lesbar = re.sub(r"\s+", " ", re.sub(r"[*_#>`]|\]\([^)]*\)|\[", "", text)).strip()
        grenze = SPONSOR_TEXT_LAENGE.get(k.get("stufe"))
        if grenze and len(lesbar) > grenze:
            fund(
                "Warnung",
                ort,
                "sponsor",
                f"der Text hat {len(lesbar)} Zeichen, für {k['stufe']} sind höchstens {grenze} vorgesehen "
                "(Programmheft und Tagungsband); kürzen oder mit dem Sponsor klären",
            )
        if SPONSOR_PLATZHALTER in text:
            fund(
                "Warnung",
                zeile(pd, SPONSOR_PLATZHALTER),
                "sponsor",
                f"„{SPONSOR_PLATZHALTER}“ ist der Platzhalter der Vorlage und erscheint so auf der Website; durch den "
                "Text des Sponsors ersetzen oder löschen, wenn er erst später kommt",
            )
        if k.get("stufe") and k["stufe"] not in SPONSOR_STUFEN:
            fund(
                "Fehler",
                zeile(pd, "stufe:"),
                "sponsor",
                f"stufe „{k['stufe']}“ unbekannt; erlaubt: {', '.join(sorted(SPONSOR_STUFEN))}",
            )
        if k.get("logo") and not os.path.isfile(f"{PROJEKT}/static/{k['logo']}"):
            fund("Fehler", zeile(pd, "logo:"), "sponsor", f"Logo static/{k['logo']} fehlt")
        if k.get("weight") not in (None, "") and (
            not isinstance(k["weight"], int) or isinstance(k["weight"], bool) or k["weight"] < 0
        ):
            fund(
                "Fehler",
                zeile(pd, "weight:"),
                "sponsor",
                "weight: eine ganze Zahl ab 0 (Reihenfolge innerhalb der Stufe, kleinere Zahl weiter vorn;"
                " 0 = nach Namen)",
            )
        if "draft" in k and k["draft"] is not True:
            fund(
                "Fehler",
                zeile(pd, "draft:"),
                "sponsor",
                "draft: nur „draft: true“ (noch nicht zeigen); zum Aufnehmen die Zeile löschen",
            )
        if "build" in k and k["build"] != {"render": "never"}:
            fund(
                "Fehler",
                zeile(pd, "build:"),
                "sponsor",
                "build: nur in der Form „build:“ / „  render: never“ (keine eigene Profilseite)",
            )
        ohne_profil = k.get("build") == {"render": "never"}
        if ohne_profil and set(k) & {
            "kurz",
            "links",
            "email",
            "telefon",
            "adresse",
            "social",
            "stand",
            "vortraege",
            "jobs",
            "dienstleister",
        }:
            fund(
                "Warnung",
                ort,
                "sponsor",
                "ohne eigene Profilseite (render: never) werden Kontakt, Stand, Vorträge und Jobs nirgends gezeigt",
            )
        if ohne_profil and Path(pd).read_text(encoding="utf-8").split("---", 2)[-1].strip():
            fund(
                "Warnung",
                ort,
                "sponsor",
                "ohne eigene Profilseite (render: never) wird der Text unter dem Seitenkopf nirgends gezeigt",
            )
        for f in ("website",):
            if k.get(f) and not URL.match(str(k[f])):
                fund("Fehler", zeile(pd, f"{f}:"), "sponsor", f"{f}: „{k[f]}“ muss mit https:// beginnen")
        if k.get("email") and not re.fullmatch(r"[^@\s<>]+@[^@\s<>]+\.[a-z]{2,}", str(k["email"]), re.IGNORECASE):
            fund(
                "Fehler",
                zeile(pd, "email:"),
                "sponsor",
                f"email: „{k['email']}“ ist keine E-Mail-Adresse (ohne <>, ohne mailto:)",
            )
        if k.get("adresse") is not None and not (
            isinstance(k["adresse"], list) and all(isinstance(z, str) for z in k["adresse"])
        ):
            fund("Fehler", zeile(pd, "adresse:"), "sponsor", 'adresse: eine Liste von Zeilen, z. B. - "Musterstraße 1"')
        if k.get("stand") is not None and not isinstance(k["stand"], (str, int)):
            fund("Fehler", zeile(pd, "stand:"), "sponsor", 'stand: die Standnummer, z. B. stand: "12"')
        if k.get("stand") and not k.get("draft"):
            staende[str(k["stand"])].append(d)
        if k.get("stufe") == "Bronze" and k.get("stand"):
            fund(
                "Warnung",
                zeile(pd, "stand:"),
                "sponsor",
                "Bronze-Sponsor mit Standnummer: laut Sponsoringbroschüre ist im Bronzepaket kein Ausstellerstand "
                "buchbar. "
                'Stufe oder Standnummer prüfen (stand: "" lässt den Stand weg).',
            )
        pruefe_sponsor_vortraege(k, pd)
        pruefe_sponsor_dienstleister(k, pd)
        for f, teile in (("links", ("text", "url")), ("social", ("name", "url")), ("jobs", ("titel", "url"))):
            if k.get(f) is None:  # Feld gelöscht oder leer gelassen: erscheint einfach nicht
                continue
            if not isinstance(k[f], list):
                fund(
                    "Fehler",
                    zeile(pd, f"{f}:"),
                    "sponsor",
                    f"{f}: muss eine Liste sein (jeder Eintrag beginnt mit „- {teile[0]}:“)",
                )
                continue
            for e in k[f]:
                if not isinstance(e, dict) or set(e) != set(teile):
                    fund(
                        "Fehler",
                        zeile(pd, f"{f}:"),
                        "sponsor",
                        f"{f}: jeder Eintrag braucht genau {teile[0]} und {teile[1]}, gefunden: {e}",
                    )
                elif not any(e.values()):
                    continue  # leerer Platzhalter aus der Vorlage
                elif not all(e.values()):
                    fund(
                        "Fehler",
                        zeile(pd, f"{f}:"),
                        "sponsor",
                        f"{f}: {teile[0]} und {teile[1]} ausfüllen (oder beide leer lassen), gefunden: {e}",
                    )
                elif not URL.match(str(e["url"])):
                    fund(
                        "Fehler",
                        zeile(pd, str(e["url"])),
                        "sponsor",
                        f"{f}: url „{e['url']}“ muss mit https:// beginnen",
                    )
        if str(k.get("website", "")).startswith("http://"):
            fund(
                "Hinweis",
                zeile(pd, "website:"),
                "sponsor",
                f"website „{k['website']}“ nutzt http://; gibt es die Seite auch mit https://?",
            )
    for nr, liste in sorted(staende.items()):
        if len(liste) > 1:
            fund(
                "Warnung",
                f"content/sponsor/{liste[0]}",
                "sponsor",
                f"stand: {nr} steht bei {', '.join(liste)}; jede Standnummer gibt es nur einmal",
            )
