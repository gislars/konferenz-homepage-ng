#!/usr/bin/env python3
"""
Prüft die Konferenz-Website: Quellen, gebaute Seiten, Handybreite und Kontraste.

Aufruf im Jahrgangsordner:   make pruefen      (oder: python3 werkzeug/pruefen.py)
Optionen:
  --schnell   ohne Chromium: keine Messung von Handy-Ansicht, Kontrast, Tippzielen, Schriftbild und Bildgrößen
  --streng    Warnungen zählen wie Fehler
  --stile     zusätzlich alle Kombinationen aus Schriftgröße, Schnitt und Farbe auf den fertigen Seiten auflisten
  --pretalx   nur der Abgleich mit pretalx (make pretalx-abgleich): Website bauen, dann Text und Einreichungsarten
              in pretalx damit vergleichen. Braucht Internet; die übrigen Prüfungen laufen ohne Netz.

Benötigt: hugo, python3 mit PyYAML und Pillow; für Handy und Kontrast Chromium oder Chrome.
Ergebnis: Liste der Funde; Rückgabewert 1, wenn es Fehler gibt.
"""

import argparse
from collections import defaultdict
import contextlib
from datetime import datetime
import glob
import html
import http.server
import json
import os
from pathlib import Path
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import tomllib
from urllib.parse import unquote, urljoin, urlparse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import yaml

import pretalx_text

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bild  # Bildregeln stehen in werkzeug/bild.py

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- Regeln, an einer Stelle
DATEINAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.[a-z0-9]+$")  # klein, Ziffern, Bindestrich
INHALT_NAME = re.compile(r"^([a-z0-9]+(-[a-z0-9]+)*|_index)\.md$")
# Höchstlänge des Sponsorentextes je Stufe in Zeichen (für Programmheft und Tagungsband); andere Stufen ohne Grenze
SPONSOR_TEXT_LAENGE = {"Platin": 2000, "Gold": 1050, "Silber": 700, "Bronze": 300}
SPONSOR_PLATZHALTER = "Beschreibung des Unternehmens in Markdown."  # letzte Zeile von archetypes/sponsor.md
SPONSOR_STUFEN = {"Platin", "Gold", "Silber", "Bronze", "Medienpartner", "Veranstalter", "Kooperation"}
NAV_OHNE_MENUE = {"start", "agb", "datenschutz"}  # Seiten, die nicht im Menü stehen
ALT_OHNE_AUSSAGE = re.compile(r"^(firmenlogo|logo|bild|foto|image|grafik)$", re.IGNORECASE)
LINKTEXT_OHNE_AUSSAGE = re.compile(r"^(hier|link|mehr|klicken sie hier|here|weiter)$", re.IGNORECASE)
HANDY_GROESSEN = (
    (320, 560),
    (320, 450),
    (375, 800),
    (915, 412),
)  # Breite × Höhe in px: schmal, niedrig im Hochformat (große Systemschrift), üblich, Querformat
HANDY_DETAIL = 375  # bei dieser Breite auch Kontrast, Tippziele und Schriftbild
KONTRAST_MIN, KONTRAST_GROSS = 4.5, 3.0
# Fremde Dienste, von denen die Website Skripte, Bilder, Videos oder Karten laden darf. Jeder hier muss in der
# Datenschutzerklärung (content/datenschutz.md) stehen. Neue Dienste nur nach Rücksprache eintragen.
FREMDE_HOSTS = {
    "pretalx.com": "Fahrplan-Widget (pretalx)",
    "pretix.eu": "Ticketshop-Widget (pretix)",
    "umap.openstreetmap.de": "Karte, lädt erst nach Klick (Shortcode karte)",
    "files.fossgis.de": "Dateien und Videos des FOSSGIS e.V.",
}

funde = []  # (stufe, ort, regel, text)


def zeilen(pfad):
    """Zeilen einer Textdatei mit Zeilenende, wie beim Lesen der Datei in einer Schleife."""
    with open(pfad, encoding="utf-8") as datei:
        return datei.readlines()


def fund(stufe, ort, regel, text):
    """Einen Fund (Fehler, Warnung oder Hinweis) für die Ausgabe merken."""
    funde.append((stufe, ort, regel, text))


def zeile(pfad, muster):
    """Erste Zeile in pfad, die muster enthält, als 'pfad:zeile'."""
    rel = os.path.relpath(pfad, PROJEKT)
    try:
        for n, z in enumerate(zeilen(pfad), 1):
            if muster in z:
                return f"{rel}:{n}"
    except (UnicodeDecodeError, FileNotFoundError):
        pass
    return rel


def doppelte_felder(text, versatz=0):
    """
    Schlüssel, die in einem YAML-Block mehrfach vorkommen: [(schluessel, [zeilen])].

    Hugo bricht daran ab, PyYAML nimmt stillschweigend den letzten Wert. Typischer Fall: eine Zeile neu
    geschrieben statt die vorhandene ausgefüllt.
    """
    erg = []

    def pruefen(knoten):
        if isinstance(knoten, yaml.MappingNode):
            gesehen = defaultdict(list)
            for k, v in knoten.value:
                gesehen[k.value].append(k.start_mark.line + 1 + versatz)
                pruefen(v)
            erg.extend((k, z) for k, z in gesehen.items() if len(z) > 1)
        elif isinstance(knoten, yaml.SequenceNode):
            for v in knoten.value:
                pruefen(v)

    with contextlib.suppress(yaml.YAMLError):  # Syntaxfehler meldet der Bau
        pruefen(yaml.compose(text, Loader=yaml.SafeLoader))
    return erg


def pruefe_doppelte_felder():
    """Doppelte Felder in Seitenköpfen (content/**/*.md) und Datendateien (data/*.yaml) mit verständlicher Meldung."""
    dateien = [(p, 1) for p in glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)]
    dateien += [(p, 0) for p in glob.glob(f"{PROJEKT}/data/*.yaml")]
    for p, versatz in sorted(dateien):
        text = Path(p).read_text(encoding="utf-8")
        if versatz:
            m = re.match(r"---\n(.*?\n)---\n", text, re.DOTALL)
            if not m:
                continue
            text = m.group(1)
        for k, zeilen in doppelte_felder(text, versatz):
            fund(
                "Fehler",
                f"{os.path.relpath(p, PROJEKT)}:{zeilen[-1]}",
                "doppelt-feld",
                f"„{k}:“ steht {len(zeilen)}-mal (Zeilen {', '.join(map(str, zeilen))}). Jedes Feld darf nur einmal "
                "vorkommen: "
                f"den Wert in die vorhandene Zeile schreiben und die zusätzliche löschen. Hugo bricht sonst ab.",
            )


def kopfdaten(pfad):
    """Seitenkopf (Front Matter) einer Markdown-Datei als dict, oder None."""
    s = Path(pfad).read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", s, re.DOTALL)
    return (yaml.safe_load(m.group(1)) or {}) if m else None


def seitendatei(seite):
    """Pfad der Markdown-Datei zu einer Seite (seite.md oder seite/_index.md), oder None."""
    for p in (f"content/{seite}.md", f"content/{seite}/_index.md"):
        if os.path.exists(os.path.join(PROJEKT, p)):
            return os.path.join(PROJEKT, p)
    return None


# ---------------------------------------------------------------- Quellen
def felder_pruefen(eintrag, ort, regel, pflicht, erlaubt, name="Eintrag"):
    """Meldet fehlende und unbekannte Felder (Tippfehler). Gibt True zurück, wenn alle Pflichtfelder da sind."""
    if not isinstance(eintrag, dict):
        fund("Fehler", ort, regel, f"{name} ist keine Liste von „feld: wert“; Einrückung prüfen")
        return False
    for f in sorted(set(eintrag) - erlaubt):
        fund("Fehler", ort, regel, f"unbekanntes Feld „{f}:“; erlaubt: {', '.join(sorted(erlaubt))}")
    fehlt = sorted(f for f in pflicht if eintrag.get(f) in (None, ""))
    if fehlt:
        fund("Fehler", ort, regel, f"{name}: {', '.join(f + ':' for f in fehlt)} fehlt")
    return not fehlt


# ---------------------------------------------------------------- Einheitliches Schriftbild in den Quellen
CSS_FREI = re.compile(r"(?<![-\w])(font-size|color|font-weight|font-style|font-family)\s*:\s*([^;}]+)")
CSS_ERLAUBT = {
    "font-size": re.compile(r"^var\(--text-(xs|s|m|l|xl|xxl|xxxl)\)$|^inherit$"),
    "color": re.compile(r"^var\(--(ink|stone|orange-text|surface|hinweis-text|auf-orange|overlay-text)\)$|^inherit$"),
    "font-weight": re.compile(r"^(400|700)$"),
    "font-style": re.compile(r"^normal$"),
    "font-family": re.compile(r"^var\(--font-sans\)$|^inherit$"),
}
FARBE_FEST = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(rgb|hsl)a?\(")
UMBRUCH_HART = re.compile(r"overflow-wrap\s*:\s*anywhere|word-break\s*:\s*break-all")
UMBRUCH_ERLAUBT = (".steckbrief dd",)  # lange Adressen und E-Mails dürfen überall umbrechen
INHALT_STIL = re.compile(r'<(font|b|i|u|big|small)\b|\sstyle="(?![^"]*--pretalx)|\*\*\*[^*\n]+\*\*\*')


def pruefe_gestaltung():
    """Schriftgrößen, -farben und -schnitte nur aus der Skala in site.css; im Inhalt keine eigenen Stile."""
    p = f"{PROJEKT}/assets/css/site.css"
    css = re.sub(
        r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), Path(p).read_text(encoding="utf-8"), flags=re.DOTALL
    )
    ohne_root = re.sub(r":root(?:\[[^\]]*\])?\s*\{[^}]*\}", lambda m: "\n" * m.group(0).count("\n"), css)
    # Schriftgrößen der Skala in rem, damit eine größere Grundschrift im Browser mitwächst
    for n, z in enumerate(css.split("\n"), 1):
        for name, wert in re.findall(r"(--text-\w+)\s*:\s*([^;}]+)", z):
            if not re.fullmatch(r"\d*\.?\d+rem", wert.strip()):
                fund(
                    "Fehler",
                    f"assets/css/site.css:{n}",
                    "gestaltung",
                    f"{name}: {wert.strip()} bitte in rem angeben (16 px = 1rem), damit die im Browser eingestellte "
                    "Schriftgröße wirkt",
                )
    for n, z in enumerate(ohne_root.split("\n"), 1):
        for name, roh in CSS_FREI.findall(z):
            wert = roh.strip()
            if not CSS_ERLAUBT[name].match(wert):
                fund(
                    "Fehler",
                    f"assets/css/site.css:{n}",
                    "gestaltung",
                    f"{name}: {wert} ist kein Wert der Skala; erlaubt: {CSS_ERLAUBT[name].pattern}",
                )
        if FARBE_FEST.search(z):
            fund(
                "Fehler",
                f"assets/css/site.css:{n}",
                "gestaltung",
                f"feste Farbe „{FARBE_FEST.search(z).group(0)}…“; als Variable in :root anlegen und mit var(--…) "
                "verwenden",
            )
        if UMBRUCH_HART.search(z) and not z.strip().startswith(UMBRUCH_ERLAUBT):
            fund(
                "Fehler",
                f"assets/css/site.css:{n}",
                "gestaltung",
                "zerreißt Wörter mitten im Wort (auch in Tabellen); overflow-wrap: break-word verwenden, anywhere nur "
                "für lange Adressen",
            )
    for wurzel, _, dateien in os.walk(f"{PROJEKT}/content"):
        for d in dateien:
            if d.endswith(".md"):
                pd = os.path.join(wurzel, d)
                for n, z in enumerate(zeilen(pd), 1):
                    m = INHALT_STIL.search(z)
                    if m:
                        fund(
                            "Warnung",
                            f"{os.path.relpath(pd, PROJEKT)}:{n}",
                            "gestaltung",
                            f"„{m.group(0).strip()}“: eigene Gestaltung im Text; **fett** oder *kursiv* in Markdown "
                            "verwenden, alles andere regelt site.css",
                        )


def inhaltspfade():
    """Pfade aller Seiten wie in Hugos .Path: content/sponsor/bkg.md -> /sponsor/bkg, _index.md -> Ordner."""
    pfade = set()
    for wurzel, _, dateien in os.walk(f"{PROJEKT}/content"):
        for d in dateien:
            if d.endswith(".md"):
                rel = os.path.relpath(os.path.join(wurzel, d), f"{PROJEKT}/content")[:-3]
                rel = "/" + (rel.removesuffix("_index")).rstrip("/")
                pfade.add(rel if rel != "" else "/")
    return pfade


def pruefe_entwuerfe():
    """
    Vorbereitete, noch unsichtbare Texte ({{< entwurf >}} … {{< /entwurf >}}) als Hinweis auflisten.

    So werden sie nicht vergessen.
    """
    for p in sorted(glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)):
        text = Path(p).read_text(encoding="utf-8")
        auf, zu = text.count("{{< entwurf >}}"), text.count("{{< /entwurf >}}")
        if auf != zu:
            fund(
                "Fehler",
                os.path.relpath(p, PROJEKT),
                "entwurf",
                f"{auf}× {{{{< entwurf >}}}}, aber {zu}× {{{{< /entwurf >}}}}; beide Zeilen gehören zusammen",
            )
            continue
        for m in re.finditer(r"\{\{< entwurf >\}\}(.*?)\{\{< /entwurf >\}\}", text, re.DOTALL):
            fragen = [f.rstrip(".") for f in re.findall(r"^#+ (.+)$", m.group(1), re.MULTILINE)]
            zeilennr = text[: m.start()].count("\n") + 1
            fund(
                "Hinweis",
                f"{os.path.relpath(p, PROJEKT)}:{zeilennr}",
                "entwurf",
                f"noch nicht veröffentlicht: {'; '.join(fragen) or 'Text'}. Zum Veröffentlichen ausfüllen und die "
                f"Zeilen {{{{< entwurf >}}}} / {{{{< /entwurf >}}}} löschen",
            )


def pruefe_ueberschriften():
    """
    Erste Überschrift, die direkt nach dem Seitenkopf den Seitentitel wiederholt.

    Beispiel: Titel „Rahmenprogramm“, darunter „Rahmenprogramm und Social Events“. Die Stufen selbst prüft die
    Regel ueberschrift im fertigen HTML.
    """
    for p in sorted(glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)):
        if "/bausteine/" in p:
            continue  # Bausteine stehen mitten in anderen Seiten
        text = Path(p).read_text(encoding="utf-8")
        kopf = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        if not kopf:
            continue
        m = re.search(r'^title:\s*"?(.*?)"?\s*$', kopf.group(1), re.MULTILINE)
        titel = (m.group(1) if m else "").strip().lower()
        rest = re.sub(r"<!--.*?-->", "", text[kopf.end() :], flags=re.DOTALL).lstrip()
        m = re.match(r"(#{2,6}) (.+?)(?:\s*\{#.*\})?\s*$", rest.split("\n", 1)[0])
        if titel and m and m.group(2).strip().lower().startswith(titel):
            nr = text[: kopf.end() + text[kopf.end() :].find(m.group(0))].count("\n") + 1
            fund(
                "Warnung",
                f"{os.path.relpath(p, PROJEKT)}:{nr}",
                "ueberschriften",
                f"„{m.group(2)}“ wiederholt den Seitentitel „{m.group(2)[: len(titel)]}“; Überschrift löschen, "
                f"der Text darunter wird zur Einleitung",
            )


DATUMSFELDER = {"date", "publishdate", "pubdate", "published", "expirydate", "unpublishdate"}


def pruefe_freischaltung():
    """Freischalten nur von Hand (doku/entscheidungen/0015): ein Bereich mit cascade/draft, keine Datumsfelder."""
    for p in sorted(glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)):
        kd = kopfdaten(p) or {}
        rel = os.path.relpath(p, PROJEKT)
        cascade = kd.get("cascade")
        cascade = cascade[0] if isinstance(cascade, list) and cascade else cascade
        cascade = cascade if isinstance(cascade, dict) else {}
        for feld in list(kd) + list(cascade):
            if str(feld).lower() in DATUMSFELDER:
                fund(
                    "Warnung",
                    zeile(p, f"{feld}:"),
                    "freischalten",
                    f"„{feld}:“ hat keine Wirkung: Seiten werden nicht nach Datum, sondern von Hand freigeschaltet. "
                    "Feld löschen; noch nicht zeigen mit „draft: true“ (ganzer Bereich: „cascade:“ mit „draft: true“ "
                    "darunter)",
                )
        if os.path.basename(p) != "_index.md":
            continue
        unterseiten = [d for d in glob.glob(os.path.join(os.path.dirname(p), "**", "*.md"), recursive=True) if d != p]
        if cascade.get("draft") is True:
            ordner = os.path.relpath(os.path.dirname(p), f"{PROJEKT}/content")
            fund(
                "Hinweis",
                rel,
                "freischalten",
                f"Bereich /{ordner}/ ist noch nicht veröffentlicht ({len(unterseiten) + 1} Seiten, Menüpunkt "
                "ausgeblendet). "
                "Zum Freischalten die Zeilen „cascade:“ und „draft: true“ löschen",
            )
        elif kd.get("draft") is True and unterseiten:
            fund(
                "Fehler",
                zeile(p, "draft:"),
                "freischalten",
                f"„draft: true“ blendet nur diese Seite aus, die {len(unterseiten)} Unterseiten bleiben ohne Menü "
                "erreichbar. "
                "Für den ganzen Bereich stattdessen schreiben: „cascade:“ und darunter eingerückt „  draft: true“",
            )


def pruefe_einbettungen():
    """
    Fremde Widgets, Karten und Videos müssen in <div class="einbettung"> stehen.

    Sonst verbreitern sie die Seite (z. B. der pretalx-Fahrplan). Beim Prüfen werden fremde Dienste nicht
    geladen, deshalb hier im Quelltext.
    """
    for pd in sorted(glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)):
        text = Path(pd).read_text(encoding="utf-8")
        for m in re.finditer(r"<(pretalx-schedule|iframe|video)\b", text):
            davor = text[: m.start()]
            auf = davor.rfind('<div class="einbettung">')
            if auf < 0 or "</div>" in davor[auf:]:
                n = davor.count("\n") + 1
                fund(
                    "Warnung",
                    f"{os.path.relpath(pd, PROJEKT)}:{n}",
                    "einbettung",
                    f'<{m.group(1)}> steht nicht in <div class="einbettung"> … </div>; auf dem Handy kann es dann die '
                    "ganze Seite seitlich verbreitern",
                )


def pruefe_offline():
    """Bauen kommt ohne Internet aus (ADR 0058): keine Vorlage und kein Shortcode lädt beim Bau Daten aus dem Netz."""
    for pd in sorted(glob.glob(f"{PROJEKT}/layouts/**/*.*", recursive=True)):
        for n, z in enumerate(zeilen(pd), 1):
            if re.search(r"\b(resources\.GetRemote|getJSON|getCSV)\b", z):
                fund(
                    "Fehler",
                    f"{os.path.relpath(pd, PROJEKT)}:{n}",
                    "offline",
                    "lädt beim Bau Daten aus dem Netz; Bauen muss ohne Internet gehen (ADR 0058). Daten mit einem "
                    "eigenen make-Befehl holen und als Kopie im Repository ablegen, wie make fahrplan",
                )


def pruefe_fragen():
    """Shortcode {{< frage "Titel" >}} … {{< /frage >}}: vollständig, mit Titel, jede Adresse nur einmal pro Seite."""
    for p in sorted(glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)):
        text = Path(p).read_text(encoding="utf-8")
        rel = os.path.relpath(p, PROJEKT)
        auf = list(re.finditer(r"\{\{<\s*frage\b(.*?)>\}\}", text))
        zu = len(re.findall(r"\{\{<\s*/frage\s*>\}\}", text))
        if len(auf) != zu:
            fund(
                "Fehler",
                rel,
                "fragen",
                f"{len(auf)}× {{{{< frage … >}}}}, aber {zu}× {{{{< /frage >}}}}; jede Frage endet mit einer eigenen "
                f"Zeile {{{{< /frage >}}}}",
            )
        anker = defaultdict(list)
        for m in auf:
            nr = text[: m.start()].count("\n") + 1
            angaben = re.findall(r'"([^"]*)"', m.group(1))
            if not angaben or not angaben[0].strip():
                fund("Fehler", f"{rel}:{nr}", "fragen", 'Titel fehlt; so schreiben: {{< frage "Titel der Frage" >}}')
                continue
            a = (
                angaben[1]
                if len(angaben) > 1
                else re.sub(r"[^\w\s-]", "", angaben[0].lower()).strip().replace(" ", "-")
            )
            anker[a].append(nr)
        for a, nrn in anker.items():
            if len(nrn) > 1:
                fund(
                    "Fehler",
                    f"{rel}:{nrn[0]}",
                    "fragen",
                    f"zwei Fragen mit derselben Adresse #{a} (Zeilen {', '.join(map(str, nrn))}); Titel unterscheiden "
                    "oder eine eigene Adresse als zweite Angabe angeben",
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
        felder_pruefen(e, wo, "bildungszeit", {"land"}, {"land", "status", "bescheid"}, "Bildungszeit")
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
        if status == "anerkannt" and not bescheid:
            fund("Hinweis", wo, "bildungszeit", f"{land} ist anerkannt, aber ohne Bescheid zum Herunterladen")
    for land in BUNDESLAENDER:
        if land not in gesehen:
            fund("Warnung", ort, "bildungszeit", f'{land} fehlt; mit status: "" eintragen, wenn der Stand offen ist')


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


PERSON_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
PERSON_TELEFON = re.compile(r"(?<![\w/.-])(\+\d{2}[\s\d()/-]{6,}\d|0\d{2,5}[\s/-]\d{3,}[\s\d-]*\d)(?![\w/.-])")
PLATZHALTER = re.compile(
    r"@(beispiel\.de|example\.(org|com)|(\w+\.)?fossgis\.de)$|^\+49 30 123456$|^noreply@", re.IGNORECASE
)


def pruefe_personendaten():
    """Projektregel: keine persönlichen Daten in Doku und Code (siehe CONTRIBUTING.md, ADR 0010)."""
    dateien = [f"{PROJEKT}/LIESMICH.md", f"{PROJEKT}/REFERENZ.md", f"{PROJEKT}/Makefile", f"{PROJEKT}/hugo.toml"]
    dateien += glob.glob(f"{PROJEKT}/werkzeug/*.py") + glob.glob(f"{PROJEKT}/layouts/**/*.html", recursive=True)
    dateien += glob.glob(f"{os.path.dirname(PROJEKT)}/.github/workflows/website-*.yml")
    dateien += glob.glob(f"{os.path.dirname(PROJEKT)}/doku/**/*.md", recursive=True)
    dateien += [
        f"{os.path.dirname(PROJEKT)}/README.md",
        f"{os.path.dirname(PROJEKT)}/CONTRIBUTING.md",
        f"{PROJEKT}/AUFGABEN.md",
    ]
    for pd in dateien:
        if not os.path.isfile(pd):
            continue
        for n, z in enumerate(zeilen(pd), 1):
            for m in list(PERSON_EMAIL.finditer(z)) + list(PERSON_TELEFON.finditer(z)):
                wert = m.group(0).strip()
                if not PLATZHALTER.search(wert):
                    fund(
                        "Fehler",
                        f"{os.path.relpath(pd, os.path.dirname(PROJEKT))}:{n}",
                        "personendaten",
                        f"„{wert}“ sieht nach persönlichen Daten aus; in Doku und Code nur Platzhalter "
                        "(info@beispiel.de, +49 30 123456)",
                    )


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


# ---------------------------------------------------------------- pretalx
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


# ---------------------------------------------------------------- Bauen
def bauen(ziel, port, pfad):
    """Website mit Hugo wie für die echte Website bauen; False, wenn der Bau abbricht."""
    cmd = [
        "hugo",
        "--source",
        PROJEKT,
        "--destination",
        os.path.join(ziel, pfad.strip("/")),
        "--baseURL",
        f"http://127.0.0.1:{port}{pfad}",
        "--noBuildLock",
        "--cleanDestinationDir",
        "--printPathWarnings",
        "--panicOnWarning",
        "--cacheDir",
        os.path.join(ziel, ".cache"),
        "--environment",
        "production",
    ]  # wie die echte Website (make bauen), unabhängig von HUGO_ENVIRONMENT
    r = subprocess.run(cmd, check=False, capture_output=True, text=True)
    # Doppelte Felder sind schon mit verständlicher Meldung erkannt (doppelt-feld); Hugos eigene Meldung dazu
    # („mapping key … already defined“) würde dieselbe Ursache nur noch einmal unverständlich nennen.
    doppelt_erkannt = any(f[2] == "doppelt-feld" for f in funde)
    unerklaert = 0
    for roh in (r.stdout + r.stderr).splitlines():
        if re.search(r"\b(WARN|ERROR)\b", roh):
            if doppelt_erkannt and "already defined" in roh:
                continue
            z = roh.strip()  # verschachtelte Vorlagenfehler: die Ursache steht am Ende, also Anfang und Ende zeigen
            fund("Fehler", "hugo", "bauen", z if len(z) <= 400 else f"{z[:120]} … {z[-280:]}")
            unerklaert += 1
    if r.returncode and doppelt_erkannt and not unerklaert:
        fund(
            "Hinweis",
            "hugo",
            "bauen",
            "die Website ließ sich wegen der doppelten Felder nicht bauen, deshalb sind die fertigen Seiten "
            "(Links, Handy, Kontrast …) nicht geprüft; nach dem Beheben make pruefen wiederholen",
        )
        return False
    if r.returncode:
        fund("Fehler", "hugo", "bauen", f"Bau abgebrochen (Rückgabewert {r.returncode})")
        return False
    return True


# ---------------------------------------------------------------- Gebaute Seiten
def pruefe_mail(kontakt=None):
    """
    Kontaktadressen kommen nur über den Shortcode mail in den Text.

    E-Mail-Adressen stehen in data/konferenz.yaml (kontakt:). Eine Adresse aus kontakt:, die fest im Text
    steht (auch ohne mailto:), ist eine doppelte Angabe: Fehler. Andere mailto:-Links: Hinweis.
    """
    if kontakt is None:
        kontakt = (yaml.safe_load(Path(f"{PROJEKT}/data/konferenz.yaml").read_text(encoding="utf-8")) or {}).get(
            "kontakt"
        ) or {}
    adressen = {str(v).lower(): k for k, v in kontakt.items() if v}
    for pd in sorted(glob.glob(f"{PROJEKT}/content/**/*.md", recursive=True)):
        for n, z in enumerate(zeilen(pd), 1):
            fest = [a for a in adressen if a in z.lower()]
            for a in fest:
                fund(
                    "Fehler",
                    f"{os.path.relpath(pd, PROJEKT)}:{n}",
                    "mail",
                    f"{a} steht fest im Text, gepflegt wird sie in data/konferenz.yaml (kontakt: {adressen[a]}); "
                    f'stattdessen {{{{< mail an="{adressen[a]}" >}}}} schreiben',
                )
            if fest:
                continue
            if "mailto:" in z:
                fund(
                    "Hinweis",
                    f"{os.path.relpath(pd, PROJEKT)}:{n}",
                    "mail",
                    'E-Mail-Adresse fest im Text; besser {{< mail an="orga" betreff="…" >}} (Adressen unter kontakt: '
                    "in data/konferenz.yaml)",
                )


def fremde_hosts(s):
    """Hosts, von denen eine gebaute Seite selbst etwas lädt (keine Links): src, Karten, Stylesheets, Skripte."""
    urls = re.findall(r'\s(?:src|data-src|data-karte|poster)="(https?://[^"]+)"', s)
    urls += [
        h
        for tag in re.findall(r"<link\b[^>]*>", s)
        if re.search(r'rel="(?:stylesheet|preload|modulepreload)"', tag)
        for h in re.findall(r'href="(https?://[^"]+)"', tag)
    ]
    for skript in re.findall(r"<script\b[^>]*>(.*?)</script>", s, re.DOTALL):
        urls += re.findall(r'"(https?://[^"]+\.(?:js|css))"', skript.replace("\\/", "/"))
    return {urlparse(html.unescape(u)).hostname for u in urls}


def pruefe_testmodus(ziel):
    """
    Testparameter (?phase=, ?cfp=, ?heute=) und Test-Umschalter wirken nur lokal und in der Beta-Vorschau.

    Siehe layouts/partials/testmodus.html. Gebaut wird hier wie die echte Website: Dort darf keine Seite
    URL-Parameter auswerten.
    """
    verboten = re.compile(r'location\.search|URLSearchParams|class="test-umschalter"')
    for f in sorted(glob.glob(f"{ziel}/**/*.html", recursive=True)):
        m = verboten.search(Path(f).read_text(encoding="utf-8"))
        if m:
            fund(
                "Fehler",
                "/" + os.path.relpath(f, ziel),
                "testmodus",
                f"„{m.group(0)}“ steht in der echten Website; Testparameter und Test-Umschalter nur mit "
                'if partial "testmodus.html" . ausgeben (nur lokal und in der Beta-Vorschau)',
            )


def pruefe_kalender(ziel):
    """
    Kalenderdateien (.ics) nach RFC 5545: Zeilenenden, Zeilenlänge, Pflichtangaben je Termin.

    Die Datei des Rahmenprogramms entsteht in layouts/partials/rahmenprogramm-ics.html; Fehler hier
    entstehen in der Vorlage, nicht in den Daten.
    """
    vorlage = "layouts/partials/rahmenprogramm-ics.html"
    for f in glob.glob(f"{ziel}/**/*.ics", recursive=True):
        name = os.path.relpath(f, ziel)
        roh = Path(f).read_bytes()
        if roh.count(b"\n") != roh.count(b"\r\n"):
            fund(
                "Fehler",
                vorlage,
                "kalender",
                f"{name}: Zeilen müssen mit CRLF enden, sonst lesen manche Kalender die Datei nicht",
            )
        if any(len(z) > 75 for z in roh.split(b"\r\n")):
            fund("Fehler", vorlage, "kalender", f"{name}: Zeilen länger als 75 Byte; Faltung in der Vorlage prüfen")
        text = roh.decode("utf-8", "replace").replace("\r\n ", "")
        zeilen = [z for z in text.split("\r\n") if z]
        if not zeilen or zeilen[0] != "BEGIN:VCALENDAR" or zeilen[-1] != "END:VCALENDAR":
            fund(
                "Fehler", vorlage, "kalender", f"{name}: muss mit BEGIN:VCALENDAR beginnen und mit END:VCALENDAR enden"
            )
        if text.count("BEGIN:VEVENT") != text.count("END:VEVENT"):
            fund("Fehler", vorlage, "kalender", f"{name}: BEGIN:VEVENT und END:VEVENT passen nicht zusammen")
        uids = []
        for ev in text.split("BEGIN:VEVENT")[1:]:
            felder = {z.split(":", 1)[0].split(";", 1)[0] for z in ev.split("END:VEVENT")[0].split("\r\n") if ":" in z}
            for pflicht in ("UID", "DTSTAMP", "DTSTART", "SUMMARY"):
                if pflicht not in felder:
                    fund("Fehler", vorlage, "kalender", f"{name}: ein Termin ohne {pflicht}")
            uids += re.findall(r"\r\nUID:([^\r]+)", ev)
        for u in sorted({u for u in uids if uids.count(u) > 1}):
            fund(
                "Fehler",
                "data/rahmenprogramm.yaml",
                "kalender",
                f"{name}: UID {u} doppelt; Kalender zeigen dann nur einen der Termine. "
                "Ursache sind meist zwei Einträge mit gleichem Anker (auch „name-2“ für den 2. Termin eines Eintrags)",
            )


def pruefe_html(ziel, port, pfad):
    """Gebaute Seiten prüfen: Links, Anker, Überschriften, Bilder und Barrierefreiheit im HTML."""
    basis = f"http://127.0.0.1:{port}"
    seiten = {}
    for f in glob.glob(f"{ziel}/**/*.html", recursive=True):
        u = "/" + os.path.relpath(f, ziel).replace("index.html", "")
        s = Path(f).read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in s:  # Weiterleitung (aliases im Seitenkopf), keine eigene Seite
            continue
        seiten[u] = (s, set(re.findall(r'\sid="([^"]+)"', s)))
    beschreibungen = defaultdict(list)
    for u, (s, _ids) in sorted(seiten.items()):
        haupt = s[s.find("<main") : s.rfind("</main>")] if "<main" in s else s
        for roh in re.findall(r'(?:href|src)="([^"]*)"', s):
            h = html.unescape(roh)
            if not h.strip():
                fund(
                    "Fehler",
                    u,
                    "link",
                    'Link ohne Ziel (href=""); meist zeigt eine Vorlage auf eine Seite, die nicht veröffentlicht ist',
                )
                continue
            if h.startswith(("mailto:", "data:", "tel:", "?")):
                continue
            x = urlparse(urljoin(basis + u, h))
            if x.netloc != f"127.0.0.1:{port}":
                continue
            p = unquote(x.path)
            if p not in seiten and not os.path.isfile(ziel + p):
                fund("Fehler", u, "link", f"Ziel fehlt: {h}")
            elif x.fragment and p in seiten and unquote(x.fragment) not in seiten[p][1]:
                fund("Fehler", u, "link", f"Sprungmarke fehlt: {h}")
        for host in sorted(h for h in fremde_hosts(s) if h and h not in FREMDE_HOSTS):
            fund(
                "Fehler",
                u,
                "fremd",
                f"lädt Inhalte von {host}; dabei erfährt der Dienst die IP-Adresse der Besuchenden. "
                f"Erlaubt sind nur {', '.join(sorted(FREMDE_HOSTS))}. Wenn der Dienst gewollt ist: in die "
                "Datenschutzerklärung "
                f"aufnehmen lassen und in FREMDE_HOSTS in werkzeug/pruefen.py eintragen",
            )
        if not re.search(r'<html[^>]*\blang="', s):
            fund("Fehler", u, "html", "Sprache fehlt (<html lang>)")
        beschr = re.search(r'<meta name="description" content="([^"]*)"', s)
        if not beschr or len(beschr.group(1)) < 40:
            fund(
                "Warnung",
                u,
                "suchmaschine",
                "Seitenbeschreibung fehlt oder ist kürzer als 40 Zeichen; „description:“ in den Seitenkopf schreiben",
            )
        elif len(html.unescape(beschr.group(1))) > 170:
            fund("Warnung", u, "suchmaschine", "Seitenbeschreibung länger als 170 Zeichen; Suchmaschinen kürzen sie")
        elif u != pfad:
            beschreibungen[beschr.group(1)].append(u)
        doppelt = sorted(
            {i for i in re.findall(r'\sid="([^"]+)"', s) if len(re.findall(rf'\sid="{re.escape(i)}"', s)) > 1}
        )
        if doppelt:
            fund("Fehler", u, "html", f"id mehrfach: {', '.join(doppelt)}")
        for m in re.findall(r"<img\b[^>]*>", haupt):
            alt = re.search(r'\balt="([^"]*)"', m)
            if not alt:
                fund("Fehler", u, "alt-text", f"Bild ohne alt: {m[:80]}")
            elif ALT_OHNE_AUSSAGE.match(alt.group(1).strip()):
                fund("Warnung", u, "alt-text", f'alt="{alt.group(1)}" sagt nichts über das Bild')
        for m in re.findall(r"<iframe\b[^>]*>", s):
            if "title=" not in m:
                fund("Fehler", u, "einbettung", f"iframe ohne title: {m[:80]}")
        for m in re.findall(r"<a\b[^>]*>([^<]*)</a>", haupt):
            if LINKTEXT_OHNE_AUSSAGE.match(html.unescape(m).strip()):
                fund("Warnung", u, "linktext", f"Linktext „{m.strip()}“ sagt nicht, wohin er führt")
        ebenen = [int(e) for e in re.findall(r"<h([1-6])\b", haupt)]
        for a, b in zip(ebenen, ebenen[1:], strict=False):
            if b > a + 1:
                fund("Warnung", u, "ueberschrift", f"Überschrift springt von h{a} auf h{b}")
                break
        for ebene, inhalt in re.findall(r"<h([1-6])\b[^>]*>(.*?)</h\1>", s, re.DOTALL):
            if not html.unescape(re.sub(r"<[^>]+>", "", inhalt)).strip():
                fund(
                    "Fehler",
                    u,
                    "ueberschrift",
                    f"leere Überschrift h{ebene}; Text ergänzen oder die Überschrift entfernen",
                )
        if 'target="_blank"' in haupt or "target='_blank'" in haupt:
            fund(
                "Fehler",
                u,
                "neuer-tab",
                'Link öffnet einen neuen Tab (target="_blank"); Links bleiben im Tab (ADR 0022), target entfernen',
            )
        if 'class="sprunglink"' not in s or 'id="inhalt"' not in s:
            fund(
                "Fehler",
                u,
                "sprunglink",
                'Link „Zum Inhalt“ oder id="inhalt" fehlt (layouts/_default/baseof.html); nötig für Tastatur und '
                "Screenreader",
            )
        adressen = re.findall(r"<a\b[^>]*>\s*((?:https?://|www\.)[^<]*)</a>", haupt)
        if (
            adressen
        ):  # Hinweis, weil eine ausgeschriebene Adresse manchmal gewollt ist (z. B. Streitschlichtung in den AGB)
            fund(
                "Hinweis",
                u,
                "linktext",
                f"{len(adressen)}× Adresse als Linktext (z. B. „{html.unescape(adressen[0])[:50]}“); Screenreader "
                "lesen sie Zeichen für Zeichen. Besser sprechend: [Name der Seite](https://…)",
            )
    for orte in beschreibungen.values():
        if len(orte) > 1:
            fund(
                "Warnung",
                orte[0],
                "suchmaschine",
                f"gleiche Seitenbeschreibung auf {len(orte)} Seiten: {', '.join(orte[1:4])}; jede Seite braucht ihre "
                "eigene",
            )
    return sorted(seiten)


# ---------------------------------------------------------------- Handy und Kontrast mit Chromium
MESSUNG = r"""
<!doctype html><meta charset="utf-8"><pre id="ergebnis">läuft</pre>
<script>
const SEITEN = __SEITEN__, GROESSEN = __GROESSEN__, DETAIL = __DETAIL__, MIN = __MIN__, GROSS = __GROSS__;
function lum(c){
  const v=c.match(/[\d.]+/g).slice(0,3).map(x=>{x/=255;return x<=0.03928?x/12.92:Math.pow((x+0.055)/1.055,2.4)});
  return 0.2126*v[0]+0.7152*v[1]+0.0722*v[2];
}
function farbe(c){const a=c.match(/[\d.]+/g).map(Number);return [a[0],a[1],a[2],a.length>3?a[3]:1];}
function hintergrund(el){ // halbtransparente Flächen auf den Untergrund rechnen
  const schichten=[];
  for(let e=el;e;e=e.parentElement){const cs=getComputedStyle(e);const f=farbe(cs.backgroundColor);
    if(f[3]>0) schichten.push(f); if(f[3]>=0.99) break;
    if(cs.backgroundImage!=='none' && !schichten.length) return null;}
  let [r,g,b]=[255,255,255];
  for(const [r2,g2,b2,a] of schichten.reverse()){r=r2*a+r*(1-a);g=g2*a+g*(1-a);b=b2*a+b*(1-a);}
  return `rgb(${Math.round(r)}, ${Math.round(g)}, ${Math.round(b)})`;}
async function messen(seite, breite, hoehe){
  const f=document.createElement('iframe'); f.style.cssText=`width:${breite}px;height:${hoehe}px;border:0`;
  f.src=seite; document.body.appendChild(f); await new Promise(r=>{f.onload=r; setTimeout(r,8000)});
  await new Promise(r=>setTimeout(r,200));
  const d=f.contentDocument, erg={zuBreit:null, kontrast:[], klein:[], stile:[], hoehe:hoehe};
  // Wo beginnt der Inhalt? Steht davor zu viel (Kopf, Menü), sieht man nach dem Seitenwechsel nur das Menü
  const m=d.querySelector('main'); erg.inhaltOben=m?Math.round(m.getBoundingClientRect().top):null;
  // Kopfzeile (ADR 0031): im Hochformat mitlaufend, im Querformat statisch; Sprungziele nicht unter dem Kopf
  const leiste=d.querySelector('.leiste'), w=f.contentWindow, warte=()=>new Promise(r=>setTimeout(r,50));
  if(leiste && breite<=900){
    erg.kopf={pos:getComputedStyle(leiste).position, soll:hoehe>=breite};
    if(erg.kopf.soll && d.documentElement.scrollHeight>2*hoehe){
      w.scrollTo(0,d.documentElement.scrollHeight/2); await warte();
      const k=d.querySelector('.menue__knopf'), r=k&&k.getBoundingClientRect();
      erg.kopf.knopfSichtbar=!!r&&r.height>0&&r.top>=0&&r.bottom<=hoehe;
      erg.kopf.h=Math.round(leiste.getBoundingClientRect().height);
      erg.kopf.verdeckt=[];
      for(const a of d.querySelectorAll('.toc--handy a[href^="#"]')){
        const z=d.getElementById(decodeURIComponent(a.hash.slice(1))); if(!z)continue;
        z.scrollIntoView(); await warte();
        const t=Math.round(z.getBoundingClientRect().top), u=Math.round(leiste.getBoundingClientRect().bottom);
        if(t<u-1) erg.kopf.verdeckt.push(`„${a.textContent.trim().slice(0,30)}“ (${t} px, Kopf bis ${u} px)`);
      }
      w.scrollTo(0,0); await warte();
    }
  }
  if(d.documentElement.scrollWidth>breite+1){
    const grund=[];
    for(const e of d.querySelectorAll('img, table, iframe, video, pre, svg, pretalx-schedule'))
      if(e.getBoundingClientRect().width>breite) grund.push(e.tagName.toLowerCase()+' '
        +(e.getAttribute('src')||'').split('/').pop()+' '+Math.round(e.getBoundingClientRect().width)+' px');
    // Innerstes Element, das über den rechten Rand ragt, mit seinem Text (z. B. eine zu lange Preisangabe)
    if(!grund.length){
      const raus=[...d.body.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();
        return r.width>0&&r.right>breite+1&&getComputedStyle(e).position!=='fixed';});
      for(const e of raus.filter(e=>!raus.some(k=>k!==e&&e.contains(k))).slice(0,2))
        grund.push('„'+e.textContent.trim().replace(/\s+/g,' ').slice(0,60)+'“ ragt über den Rand');
    }
    if(!grund.length){
      const w=d.createTreeWalker(d.body,NodeFilter.SHOW_TEXT); let lang='';
      while(w.nextNode()){ if(/^(SCRIPT|STYLE|NOSCRIPT)$/.test(w.currentNode.parentElement.tagName)) continue;
        for(const t of w.currentNode.textContent.split(/\s+/)) if(t.length>lang.length) lang=t; }
      if(lang.length>22) grund.push('langes Wort „'+lang.slice(0,60)+'“');
    }
    erg.zuBreit={breite:d.documentElement.scrollWidth, elemente:grund.slice(0,3)};
  }
  if(breite===DETAIL){
    // Bilder: alle laden (auch loading="lazy"), dann ausgelieferte mit angezeigter Breite vergleichen
    for(const i of d.images) i.loading='eager';
    await Promise.all([...d.images].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r; setTimeout(r,4000)})));
    erg.bilder=[];
    for(const i of d.images){
      const r=i.getBoundingClientRect(), quelle=i.currentSrc||i.src;
      if(!r.width||!i.naturalWidth||/\.svg($|\?)/i.test(quelle))continue;
      if(i.naturalWidth>300&&i.naturalWidth>3*r.width) erg.bilder.push(
        `${decodeURIComponent(quelle.split('/').pop())}: ${i.naturalWidth} px ausgeliefert, `
        +`${Math.round(r.width)} px angezeigt`);
    }
    // Kontrast hell und dunkel (Dunkelmodus: data-farbe="dunkel", Farben in site.css);
    // danach wieder hell für das Schriftbild
    const gesehen=new Set();
    for(const modus of ['hell','dunkel']){
      d.documentElement.dataset.farbe=modus;
      for(const e of d.querySelectorAll('body *')){
        if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;
        const r=e.getBoundingClientRect(); if(!r.width||!r.height)continue;
        const cs=getComputedStyle(e); if(cs.visibility==='hidden'||+cs.opacity===0)continue;
        const bg=hintergrund(e); if(!bg)continue;
        const l1=lum(cs.color),l2=lum(bg),k=(Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);
        const px=parseFloat(cs.fontSize),gross=px>=24||(px>=18.66&&+cs.fontWeight>=700);
        if(k<(gross?GROSS:MIN)){const key=modus+cs.color+bg+gross;if(gesehen.has(key))continue;gesehen.add(key);
          erg.kontrast.push(`${modus==='dunkel'?'im Dunkelmodus ':''}${k.toFixed(2)}:1 bei ${e.tagName.toLowerCase()}`
            +`${e.className?'.'+String(e.className).split(' ')[0]:''} „${e.textContent.trim().slice(0,30)}“`
            +` (${cs.color} auf ${bg})`);}
      }
    }
    d.documentElement.dataset.farbe='hell';
    // Schriftbild: Größe, Schnitt, Farbe jedes sichtbaren Textes (ohne fremde Widgets)
    const rs=getComputedStyle(d.documentElement), skala={}, farben={};
    // Stufen in Pixeln, wie der Browser sie aus rem ausrechnet (gleich gerundet wie die gemessenen Texte)
    for(const n of ['xs','s','m','l','xl','xxl','xxxl']){if(!rs.getPropertyValue('--text-'+n).trim())continue;
      const t=d.createElement('i');t.style.fontSize=`var(--text-${n})`;d.body.appendChild(t);
      skala[Math.round(parseFloat(getComputedStyle(t).fontSize)*10)/10]=n;t.remove();}
    for(const n of ['ink','stone','orange-text','surface','hinweis-text','auf-orange']){
      const v=rs.getPropertyValue('--'+n).trim();
      if(v){
        const t=d.createElement('i');t.style.color=v;d.body.appendChild(t);
        farben[getComputedStyle(t).color]=n;t.remove();
      }
    }
    erg.skala=Object.keys(skala); erg.farben=Object.values(farben);
    for(const e of d.querySelectorAll('body *')){
      if(e.closest('pretalx-schedule, pretix-widget, iframe, noscript, script, style, .foto-nachweis'))continue;
      if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;
      const r=e.getBoundingClientRect(); if(!r.width||!r.height)continue;
      const cs=getComputedStyle(e); if(cs.visibility==='hidden')continue;
      const px=Math.round(parseFloat(cs.fontSize)*10)/10;
      erg.stile.push({px, w:+cs.fontWeight>=600?'fett':'normal', st:cs.fontStyle==='italic'?'kursiv':'',
        farbe:farben[cs.color]||cs.color,
        ok_px: px in skala, ok_farbe: cs.color in farben,
        wo: e.tagName.toLowerCase()
          +(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/)[0]:''),
        text:e.textContent.trim().replace(/\s+/g,' ').slice(0,30)});
    }
    for(const e of d.querySelectorAll('a, button, input, summary')){
      const r=e.getBoundingClientRect(); if(!r.width||getComputedStyle(e).display==='inline')continue;
      if(r.height<24||r.width<24) erg.klein.push(
        `${e.tagName.toLowerCase()} „${e.textContent.trim().slice(0,30)}“ `
        +`${Math.round(r.width)}×${Math.round(r.height)} px`);
    }
  }
  f.remove(); return erg;
}
(async()=>{const alle={};for(const s of SEITEN){for(const [b,h] of GROESSEN){alle[s+'@'+b]=await messen(s,b,h);}}
document.getElementById('ergebnis').textContent=JSON.stringify(alle);})();
</script>
"""


def chromium():
    """Pfad zu Chromium oder Chrome, oder None."""
    for n in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome"):
        if shutil.which(n):
            return shutil.which(n)
    return None


def pruefe_browser(ziel, port, seiten, stile_zeigen=False):
    """Seiten in Chromium messen: Handy-Ansicht, Kontrast, Tippziele und Schriftgrößen."""
    prog = chromium()
    if not prog:
        fund(
            "Hinweis",
            "chromium",
            "handy",
            "Chromium/Chrome nicht gefunden: Handy-Ansicht, Kontrast, Tippziele und gemessene Schriftgrößen "
            "wurden NICHT geprüft. Für reine Textänderungen reicht das; bei Änderungen an CSS oder "
            "layouts/ Chromium oder Google Chrome installieren (z. B. sudo apt install chromium). Auf GitHub läuft die "
            "volle Prüfung.",
        )
        return
    seiten = [s for s in seiten if not s.endswith(("404.html",))]
    harness = (
        MESSUNG.replace("__SEITEN__", json.dumps(seiten))
        .replace("__GROESSEN__", json.dumps(HANDY_GROESSEN))
        .replace("__DETAIL__", str(HANDY_DETAIL))
        .replace("__MIN__", str(KONTRAST_MIN))
        .replace("__GROSS__", str(KONTRAST_GROSS))
    )
    Path(ziel, "_messung.html").write_text(harness, encoding="utf-8")
    profil = tempfile.mkdtemp(prefix="pruefen-chromium-")
    cmd = [
        prog,
        "--headless",
        "--disable-gpu",
        f"--user-data-dir={profil}",
        "--window-size=1200,900",
        "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1",  # fremde Dienste nicht laden
        "--virtual-time-budget=600000",
        "--dump-dom",
        f"http://127.0.0.1:{port}/_messung.html",
    ]
    if os.environ.get("CI"):
        cmd.insert(1, "--no-sandbox")
    try:
        r = subprocess.run(cmd, check=False, capture_output=True, text=True, timeout=600)
    finally:
        shutil.rmtree(profil, ignore_errors=True)
    m = re.search(r'<pre id="ergebnis">(.*?)</pre>', r.stdout, re.DOTALL)
    if not m or m.group(1).strip() == "läuft":
        fund("Fehler", "chromium", "handy", "Messung lieferte kein Ergebnis")
        return
    breit = defaultdict(list)
    for schluessel, e in json.loads(html.unescape(m.group(1))).items():
        seite, breite = schluessel.rsplit("@", 1)
        if e["zuBreit"]:
            breit[seite].append((breite, e["zuBreit"]))
    for seite, liste in breit.items():
        b, z = liste[0]
        fund(
            "Fehler",
            seite,
            "handy",
            f"auf {' und '.join(x for x, _ in liste)} px breitem Bildschirm seitlich verschiebbar ({z['breite']} px); "
            f"Ursache: {'; '.join(z['elemente'])}",
        )
    for schluessel, e in json.loads(html.unescape(m.group(1))).items():
        seite, breite = schluessel.rsplit("@", 1)
        oben, hoehe = e.get("inhaltOben"), e.get("hoehe")
        # Nur bei üblicher Höhe: Auf sehr niedrigen Bildschirmen (große Systemschrift) füllen
        # Kopfzeile und Ticketstatus der Startseite
        # zwangsläufig mehr als die Hälfte; das ist gewollt, der Status ist dort die wichtigste Angabe
        if oben is not None and hoehe and hoehe >= 500 and oben > hoehe / 2:
            fund(
                "Warnung",
                seite,
                "handy",
                f"auf {breite}×{hoehe} px beginnt der Inhalt erst bei {oben} px (unter der Bildschirmmitte); "
                "vor <main> steht zu viel, z. B. Menü, Hinweise oder Status (layouts/partials/leiste.html, "
                "baseof.html)",
            )
        kopf = e.get("kopf")
        if kopf and hoehe:
            css = "assets/css/site.css, Block „Handy im Hochformat“"
            if kopf["soll"] and kopf["pos"] != "sticky":
                fund(
                    "Fehler",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px läuft die Kopfzeile nicht mit (position: {kopf['pos']}); "
                    f"dann muss man auf langen Seiten für das Menü zurückscrollen ({css})",
                )
            elif not kopf["soll"] and kopf["pos"] in ("sticky", "fixed"):
                fund(
                    "Fehler",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px (Querformat) läuft die Kopfzeile mit und nimmt zu viel Höhe weg ({css})",
                )
            if kopf.get("knopfSichtbar") is False:
                fund(
                    "Fehler",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px ist der Menüknopf nach dem Scrollen nicht mehr zu sehen ({css})",
                )
            if kopf.get("h") and kopf["h"] > 0.15 * hoehe:
                fund(
                    "Warnung",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px ist die mitlaufende Kopfzeile {kopf['h']} px hoch "
                    f"(mehr als 15 % der Höhe); Kopfzeile schmaler halten (layouts/partials/leiste.html)",
                )
            for v in kopf.get("verdeckt", [])[:3]:
                fund(
                    "Fehler",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px landet das Sprungziel {v} unter der Kopfzeile; "
                    f"--kopf-h bzw. scroll-padding-top vergrößern ({css})",
                )
        for k in e["kontrast"]:
            fund("Fehler", seite, "kontrast", f"Kontrast {k}; nötig {KONTRAST_MIN}:1, große Schrift {KONTRAST_GROSS}:1")
        for k in e["klein"][:3]:
            fund("Warnung", seite, "tippziel", f"Tippziel kleiner als 24 px: {k}")
        for b in e.get("bilder", [])[:3]:
            fund(
                "Warnung",
                seite,
                "bild",
                f"Bild viel größer als angezeigt ({b}); in Vorlagen über layouts/partials/bild.html einbinden, "
                "sonst die Datei mit make bilder bzw. werkzeug/bild.py verkleinern",
            )
    schriftbild([e for e in json.loads(html.unescape(m.group(1))).items() if e[1].get("stile")], stile_zeigen)


def schriftbild(messungen, zeigen=False):
    """Einheitliche Gestaltung: jede Schriftgröße aus --text-*, jede Schriftfarbe aus der Palette in site.css."""
    kombis = defaultdict(lambda: [0, set()])
    abweichung = defaultdict(set)
    for schluessel, e in messungen:
        seite = schluessel.rsplit("@", 1)[0]
        for st in e["stile"]:
            k = (st["px"], st["w"], st["st"], st["farbe"])
            kombis[k][0] += 1
            kombis[k][1].add(f"{st['wo']} „{st['text']}“")
            if e["skala"] and not st["ok_px"]:
                abweichung[(st["wo"], f"Schriftgröße {st['px']} px")].add(seite)
            if e["farben"] and not st["ok_farbe"]:
                abweichung[(st["wo"], f"Schriftfarbe {st['farbe']}")].add(seite)
    for (wo, was), seiten in sorted(abweichung.items()):
        fund(
            "Fehler",
            min(seiten) + (f" (+{len(seiten) - 1} Seiten)" if len(seiten) > 1 else ""),
            "gestaltung",
            f"{wo}: {was} gehört nicht zur Skala in assets/css/site.css (--text-*, Farben --ink, --stone, "
            "--orange-text, in Hinweis-Boxen --hinweis-text)",
        )
    if zeigen:  # --stile: alle Kombinationen auflisten
        print("Schriftbild aller Seiten (Größe, Schnitt, Farbe: Anzahl, Beispiele)")
        for (px, w, st, farbe), (n, bsp) in sorted(kombis.items(), key=lambda x: (-x[0][0], x[0][1:])):
            print(f"  {px:>5} px {w:6} {st:6} {farbe:22} {n:5}×  " + "; ".join(sorted(bsp)[:3]))


# ---------------------------------------------------------------- Ausgabe
class StillerHandler(http.server.SimpleHTTPRequestHandler):
    """Webserver für die gebauten Seiten, ohne Ausgabe je Anfrage."""

    def log_message(self, *a):
        """Keine Zeile je Anfrage ausgeben."""
        pass


def ausgabe(streng):
    """Funde sortiert ausgeben; Rückgabewert 1, wenn es Fehler gibt (mit streng auch bei Warnungen)."""
    reihenfolge = {"Fehler": 0, "Warnung": 1, "Hinweis": 2}
    # gleiche Meldung auf vielen Seiten zusammenfassen
    gruppen = defaultdict(list)
    for st, ort, regel, text in funde:
        gruppen[(st, regel, text)].append(ort)
    zeilen = sorted(gruppen.items(), key=lambda g: (reihenfolge[g[0][0]], g[0][1], g[1][0]))
    for (st, regel, text), orte in zeilen:
        ort = orte[0] if len(orte) == 1 else f"{orte[0]} und {len(orte) - 1} weitere"
        print(f"{st.upper():8} {regel:13} {ort}: {text}")
    zahl = {s: sum(1 for (st, _, _) in gruppen if st == s) for s in reihenfolge}  # je ausgegebene Zeile
    print(f"\n{zahl['Fehler']} Fehler, {zahl['Warnung']} Warnungen, {zahl['Hinweis']} Hinweise")
    return 1 if zahl["Fehler"] or (streng and zahl["Warnung"]) else 0


def main():
    """Alle Prüfungen ausführen; Aufruf über make pruefen (mit --pretalx: make pretalx-abgleich)."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--schnell", action="store_true", help="ohne Chromium")
    ap.add_argument("--streng", action="store_true", help="Warnungen zählen als Fehler")
    ap.add_argument(
        "--stile",
        action="store_true",
        help="alle verwendeten Kombinationen aus Schriftgröße, Schnitt und Farbe auflisten",
    )
    ap.add_argument(
        "--pretalx",
        action="store_true",
        help="nur Text und Einreichungsarten in pretalx mit der Website vergleichen (braucht Internet)",
    )
    a = ap.parse_args()

    soll = Path(PROJEKT, ".hugo-version").read_text(encoding="utf-8").strip()
    ist = re.search(
        r"v(\d+\.\d+\.\d+)", subprocess.run(["hugo", "version"], check=False, capture_output=True, text=True).stdout
    )
    if not ist or ist.group(1) != soll:
        fund(
            "Warnung",
            ".hugo-version",
            "hugo",
            f"Hugo {ist.group(1) if ist else '?'} installiert, das Projekt nutzt {soll}",
        )

    daten = {
        "konferenz": yaml.safe_load(Path(f"{PROJEKT}/data/konferenz.yaml").read_text(encoding="utf-8")),
        "team": yaml.safe_load(Path(f"{PROJEKT}/data/team.yaml").read_text(encoding="utf-8")),
        "rahmenprogramm": yaml.safe_load(Path(f"{PROJEKT}/data/rahmenprogramm.yaml").read_text(encoding="utf-8")),
        "formate": yaml.safe_load(Path(f"{PROJEKT}/data/formate.yaml").read_text(encoding="utf-8")) or [],
        "hinweise": yaml.safe_load(Path(f"{PROJEKT}/data/hinweise.yaml").read_text(encoding="utf-8")) or [],
        "bildungszeit": yaml.safe_load(Path(f"{PROJEKT}/data/bildungszeit.yaml").read_text(encoding="utf-8")) or []
        if os.path.exists(f"{PROJEKT}/data/bildungszeit.yaml")
        else [],
    }
    if not a.pretalx:
        pruefe_quellen(daten)
        pruefe_hinweise(daten["hinweise"], str((daten["konferenz"] or {}).get("konferenz_ende", "")))
        pruefe_bildungszeit(daten["bildungszeit"])
        pruefe_sponsorseiten()
        pruefe_doppelte_felder()
        pruefe_entwuerfe()
        pruefe_ueberschriften()
        pruefe_freischaltung()
        pruefe_fragen()
        pruefe_einbettungen()
        pruefe_offline()
        pruefe_mail()
        pruefe_personendaten()
        pruefe_gestaltung()

    pfad = urlparse(tomllib.loads(Path(f"{PROJEKT}/hugo.toml").read_text(encoding="utf-8"))["baseURL"]).path or "/"
    ziel = tempfile.mkdtemp(prefix="pruefen-")
    try:

        def handler(*x, **kw):
            return StillerHandler(*x, directory=ziel, **kw)

        with socketserver.TCPServer(("127.0.0.1", 0), handler) as server:
            port = server.server_address[1]
            threading.Thread(target=server.serve_forever, daemon=True).start()
            gebaut = bauen(ziel, port, pfad)
            if gebaut and a.pretalx:
                pruefe_pretalx(ziel, port, pfad, daten)  # nur hier geht die Prüfung ins Netz (ADR 0058)
            elif gebaut:
                seiten = pruefe_html(ziel, port, pfad)
                pruefe_kalender(ziel)
                pruefe_testmodus(ziel)
                if not a.schnell:
                    pruefe_browser(ziel, port, seiten, a.stile)
            server.shutdown()
    finally:
        shutil.rmtree(ziel, ignore_errors=True)
    sys.exit(ausgabe(a.streng))


if __name__ == "__main__":
    main()
