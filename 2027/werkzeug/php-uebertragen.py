#!/usr/bin/env python3
"""
Überträgt die PHP-Seiten des Jahrgangs 2027 (Ordner 2027/ im alten Repository, Stand upstream/master) nach content/.

Aufruf im Jahrgangsordner (drei Angaben: altes Repository, Stand, Zielordner):
  python3 werkzeug/php-uebertragen.py <Pfad zum alten Repository> upstream/master content [kopieren]
Ohne "kopieren" werden fehlende Bilder und PDFs nur angezeigt, nicht nach static/ kopiert.
Die Kopfdaten (front matter) der vorhandenen Markdown-Dateien bleiben erhalten, der Text wird ersetzt.
Viele Seiten sind inzwischen für Hugo umgebaut (Shortcodes, Daten wie bei der Bildungszeit); nach dem Lauf
mit git diff nur die gewünschten Änderungen behalten. Ist content/ nicht committet, bricht das Skript ab.
Ein anderer Zielordner als content/ (z. B. /tmp/php) lässt content/ unberührt, zum Vergleichen.
Braucht pandoc und beautifulsoup4 mit lxml. Wird gelöscht, sobald die Hugo-Seite live ist.
"""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys

try:
    from bs4 import BeautifulSoup, Comment
except ImportError:
    sys.exit("Das Skript braucht beautifulsoup4 und lxml (z. B. pip install beautifulsoup4 lxml) und pandoc.")

_ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
_ap.add_argument("repo", help="Pfad zum alten Repository mit den PHP-Seiten")
_ap.add_argument("ref", help="Stand im alten Repository, z. B. upstream/master")
_ap.add_argument("ziel", help="Zielordner für die Markdown-Dateien, z. B. content")
_ap.add_argument("kopieren", nargs="?", choices=["kopieren"], help="fehlende Bilder und PDFs nach static/ kopieren")
_args = _ap.parse_args()
REPO, REF, ZIEL = _args.repo, _args.ref, _args.ziel
KOPIEREN = _args.kopieren is not None
PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(PROJEKT, "content")
if os.path.abspath(ZIEL) == CONTENT:
    _offen = subprocess.run(
        ["git", "-C", PROJEKT, "status", "--porcelain", "--", "content"], capture_output=True, text=True, check=False
    )
    if _offen.returncode or _offen.stdout.strip():
        sys.exit(
            "content/ hat Änderungen, die nicht committet sind (oder Git fehlt). Das Skript überschreibt die "
            "Seiten; erst committen, damit git diff danach zeigt, was es geändert hat."
        )

SPONSOR = {
    "104_bkg": "bkg",
    "103_camp2camp": "camptocamp",
    "002_dataport": "dataport",
    "205_Feelgood": "feelgood",
    "fossgis-ev": "fossgis-ev",
    "204_gbd": "gbd",
    "206_GIS-Consult": "gis-consult",
    "203_lutraconsulting": "lutra",
    "101_mundialis": "mundialis",
    "301_norBIT": "norbit",
    "102_OPENGis_CH": "opengis",
    "202_Quarticle": "quarticle",
    "207_sourcepole": "sourcepole",
    "201_terrestris": "terrestris",
    "001_wheregroup": "wheregroup",
}

# PHP-Datei -> (Markdown-Datei, Hugo-Adresse, Rücklink)
SEITEN = {
    "agb.php": ("agb.md", "/agb/", None),
    "datenschutz.php": ("datenschutz.md", "/datenschutz/", None),
    "callforpapers/index.php": ("callforpapers.md", "/callforpapers/", None),
    "helfen/index.php": ("helfen.md", "/helfen/", None),
    "standort/index.php": ("standort.md", "/standort/", None),
    "programm/index.php": ("programm/_index.md", "/programm/", None),
    "programm/APPs.php": ("programm/apps.md", "/programm/apps/", ("Zurück zum Programm", "/programm/")),
    "socialevents/index.php": ("rahmenprogramm/_index.md", "/rahmenprogramm/", None),
    "socialevents/exkursionen.php": (
        "rahmenprogramm/exkursionen.md",
        "/rahmenprogramm/exkursionen/",
        ("Zurück zum Rahmenprogramm", "/rahmenprogramm/"),
    ),
    "anmeldung/bildungszeit.php": (
        "anmeldung/bildungszeit.md",
        "/anmeldung/bildungszeit/",
        ("Zurück zur Anmeldung", "/anmeldung/"),
    ),
}
for php, md in SPONSOR.items():
    SEITEN[f"sponsor/{php}.php"] = (f"sponsor/{md}.md", f"/sponsor/{md}/", ("Zurück zu den Sponsoren", "/sponsoren/"))

ADRESSEN = {php: url for php, (_, url, _) in SEITEN.items()}
ADRESSEN.update(
    {
        "index.php": "/",
        "": "/",
        "faq.php": "/faq/",
        "anmeldung/index.php": "/anmeldung/",
        "team/team.php": "/team/",
        "sponsor/index.php": "/sponsoren/",
    }
)
ORDNER = {
    "programm": "programm/index.php",
    "socialevents": "socialevents/index.php",
    "helfen": "helfen/index.php",
    "standort": "standort/index.php",
    "anmeldung": "anmeldung/index.php",
    "callforpapers": "callforpapers/index.php",
    "team": "team/team.php",
    "sponsor": "sponsor/index.php",
}
SYMBOLE = {
    "linkedin-in": "LinkedIn",
    "linkedin": "LinkedIn",
    "x-twitter": "X (Twitter)",
    "twitter": "X (Twitter)",
    "github": "GitHub",
    "youtube": "YouTube",
    "xing": "Xing",
    "bluesky": "Bluesky",
    "mastodon": "Mastodon",
    "facebook": "Facebook",
    "facebook-f": "Facebook",
    "instagram": "Instagram",
    "gitlab": "GitLab",
    "rss": "Blog (RSS)",
    "openstreetmap": "OpenStreetMap",
    "reddit": "Reddit",
    "kununu": "kununu",
}
EINBETTEN = ("iframe", "video", "pretalx-schedule", "pretix-widget")
dateien_gebraucht = set()


def git_show(pfad):
    """Inhalt einer Datei aus dem alten Repository im eingestellten Stand."""
    return subprocess.run(
        ["git", "-C", REPO, "show", f"{REF}:2027/{pfad}"], capture_output=True, check=True
    ).stdout.decode("utf-8")


def ziel_adresse(href, seite):
    """Interne Adresse der alten Website in eine Hugo-Adresse umrechnen; sonst None."""
    h = href.strip()
    h = re.sub(r"^https?://(www\.)?fossgis-konferenz\.de/2027(?=[/#?]|$)", "", h)
    if re.match(r"^([a-z]+:|//)", h, re.IGNORECASE) or h.startswith("#"):
        return None
    frag = ""
    if "#" in h:
        h, frag = h.split("#", 1)
        frag = "#" + frag
    h = h.split("?")[0]
    if h.startswith("/"):
        h = re.sub(r"^/2027/?", "", h)
    else:
        # <base href> zeigt immer auf das Wurzelverzeichnis des Jahrgangs; "../" führt nicht darüber hinaus
        h = re.sub(r"^(\./|\.\./)+", "", h)
        h = re.sub(r"^2027/", "", h)
    h = h.strip("/") if not h.endswith(".php") else h
    if h in ORDNER:
        h = ORDNER[h]
    if h in ADRESSEN:
        return ADRESSEN[h] + frag
    for alt, neu in (("socialevents/", "rahmenprogramm/"), ("", "")):
        if h.startswith(alt) and re.search(r"\.(png|jpe?g|gif|svg|webp|pdf|mp4)$", h, re.IGNORECASE):
            dateien_gebraucht.add((h, neu + h[len(alt) :]))
            return "/" + neu + h[len(alt) :]
    return None


def umwandeln(php):
    """PHP-Seite aus dem alten Repository in Markdown umwandeln."""
    roh = git_show(php)
    roh = re.sub(r"<\?php.*?\?>", "", roh, flags=re.DOTALL)
    roh = re.sub(r"<a(\s[^>]*?)\s*/>", r"<a\1>", roh)  # fehlerhaftes <a … /> im Original
    soup = BeautifulSoup(roh, "lxml")
    for t in soup.find_all(["sup", "sub"]):  # Markdown kennt kein Hochstellen
        t.unwrap()
    for t in soup.find_all(["a", "iframe", "img", "source"]):  # //adresse -> https://adresse
        for attr in ("href", "src"):
            if t.get(attr, "").strip().startswith("//"):
                t[attr] = "https:" + t[attr].strip()
    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()
    body = soup.body
    for t in body.select("header.page-header, nav, div.hero, footer, script, style, noscript"):
        t.decompose()
    for a in body.find_all("a"):
        if a.get_text(strip=True).startswith("Zurück zur"):
            (a.find_parent("p") or a).decompose()
    # Sponsorenseiten: Logo als Bild, Bootstrap-Gerüst und h6-Kontaktblock auflösen
    # Text, der im Original nach </li> lose in der Liste steht, gehört zum vorherigen Punkt
    from bs4 import NavigableString

    for liste in body.find_all(["ul", "ol"]):
        for kind in list(liste.children):
            if getattr(kind, "name", None) == "li" or (isinstance(kind, NavigableString) and not kind.strip()):
                continue
            vorher = kind.find_previous_sibling("li")
            if vorher is not None:
                vorher.append(kind.extract())
    for img in body.select("img.sp-logo"):
        img.attrs = {"src": img["src"], "alt": img.get("alt", "")}
    for h6 in body.find_all("h6"):
        h6.name = "p"
    for t in body.find_all(["section", "div", "span", "font", "center"]):
        if t.name == "div" and t.find(EINBETTEN):
            continue
        t.unwrap()
    for i in body.find_all("i"):  # Symbole der Social-Links bekommen ihren Namen als Text
        art = next(
            (c[3:] for c in i.get("class", []) if c.startswith("fa-") and c not in ("fa-brands", "fa-solid")), None
        )
        if art and i.find_parent("a") and not i.find_parent("a").get_text(strip=True):
            i.replace_with(SYMBOLE.get(art, art.capitalize()))
    for a in body.find_all("a"):
        if not a.get_text(strip=True) and not a.find("img"):
            a.decompose()
            continue
        neu = ziel_adresse(a.get("href", ""), php)
        if neu is not None:
            a["href"] = neu
        h = a.get("href", "").strip()
        if h.startswith("mailto:"):  # kaputte Betreffzeilen im Original reparieren
            h = re.sub(r"\?\s+", "?", h)
            h = re.sub(r"%(?![0-9A-F]{2})", "_", h)
        a.attrs = {"href": h}
    for img in body.find_all("img"):
        neu = ziel_adresse(img.get("src", ""), php)
        if neu is not None:
            quelle = next(alt for alt, n in dateien_gebraucht if "/" + n == neu)
            if subprocess.run(
                ["git", "-C", REPO, "cat-file", "-e", f"{REF}:2027/{quelle}"], check=False, stderr=subprocess.DEVNULL
            ).returncode:
                print(f"Bild fehlt im Original, weggelassen: {php} -> {quelle}")
                dateien_gebraucht.discard((quelle, neu[1:]))
                (
                    img.find_parent("p")
                    if img.find_parent("p") and not img.find_parent("p").get_text(strip=True)
                    else img
                ).decompose()
                continue
            img["src"] = neu
    for t in body.find_all(["h1", "h2", "h3", "h4", "h5"]):
        if not t.get_text(strip=True):  # leere Überschriften dienten nur als orange Trennlinie
            t.decompose()
            continue
        if t.name == "h1":  # Seitentitel kommt aus title:, h1 im Text wird h2
            t.name = "h2"
        i = t.get("id") or t.get("ID")
        t.attrs = {"id": i} if i else {}
    # Einbettungen bleiben als HTML-Block erhalten
    platzhalter = {}
    for n, t in enumerate(body.find_all(EINBETTEN)):
        if t.find_parent(EINBETTEN):
            continue
        for k in ("width", "height", "frameborder", "style") if t.name == "iframe" else ():
            t.attrs.pop(k, None)
        if t.name == "iframe" and not t.get("title"):  # Pflicht für Screenreader
            t["title"] = "Karte mit den Konferenzorten" if "umap" in t.get("src", "") else "Eingebetteter Inhalt"
        key = f"EINBETTUNG{n}X"
        platzhalter[key] = f'<div class="einbettung">\n{t}\n</div>'
        ersatz = soup.new_tag("div")
        ersatz.string = key
        t.replace_with(ersatz)
    ids = {t["id"] for t in body.find_all(["h1", "h2", "h3", "h4", "h5"]) if t.get("id")}
    html = str(body)
    md = subprocess.run(
        [
            "pandoc",
            "-f",
            "html",
            "-t",
            "markdown_strict+pipe_tables+header_attributes+escaped_line_breaks-raw_html",
            "--wrap=none",
        ],
        input=html.encode(),
        capture_output=True,
        check=True,
    ).stdout.decode()
    for k, v in platzhalter.items():
        md = md.replace(k, v)
    md = re.sub(r"[ \t]+\n", "\n", md)
    # nur Sprungmarken behalten, die es im Original gab
    md = re.sub(r" \{#([^}]+)\}$", lambda m: m.group(0) if m.group(1) in ids else "", md, flags=re.MULTILINE)
    md = re.sub(r"^(\s*)([-*]|\d+\.)( {2,})(?=\S)", lambda m: m.group(1) + m.group(2) + " ", md, flags=re.MULTILINE)
    # Zeilenumbrüche (\\) ohne folgenden Text in derselben Absatzgruppe sind überflüssig
    md = re.sub(r"^\s*\\$\n?", "", md, flags=re.MULTILINE)
    md = re.sub(r"\\$(?=\n\s*(\n|$|[-*] |\d+\. |#))", "", md, flags=re.MULTILINE)
    md = re.sub(r"\\\Z", "", md.rstrip())
    md = re.sub(r"\n{3,}", "\n\n", md)
    # Leerzeilen zwischen einzeiligen Listenpunkten entfernen (sonst wird jeder Punkt ein Absatz)
    md = re.sub(r"^(- [^\n]*)\n\n(?=- )", r"\1\n", md, flags=re.MULTILINE)
    md = re.sub(r"^(- [^\n]*)\n\n(?=- )", r"\1\n", md, flags=re.MULTILINE)
    return md.strip() + "\n"


def kopfdaten(md_pfad):
    """Seitenkopf (Front Matter) einer Markdown-Datei in content/."""
    s = Path(CONTENT, md_pfad).read_text(encoding="utf-8")
    m = re.match(r"(---\n.*?\n---\n)", s, re.DOTALL)
    return m.group(1)


for php, (md, _url, zurueck) in SEITEN.items():
    text = umwandeln(php)
    if zurueck:
        text = f"[{zurueck[0]}]({zurueck[1]})\n\n" + text
    ziel = os.path.join(ZIEL, md)
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    kopf = kopfdaten(md)
    titel = re.search(r'^title: "?(.*?)"?$', kopf, re.MULTILINE).group(1)
    # Logos mit nichtssagendem Alternativtext bekommen den Namen der Firma
    text = re.sub(r"!\[(Firmenlogo|Logo|)\]", f"![Logo {titel}]", text)
    Path(ziel).write_text(kopf + "\n" + text, encoding="utf-8")

# benötigte Bilder und PDFs nach static/ kopieren, sofern sie dort fehlen
STATIC = os.path.join(PROJEKT, "static")
for alt, neu in sorted(dateien_gebraucht):
    ziel = os.path.join(STATIC, neu)
    if os.path.exists(ziel):
        continue
    daten = subprocess.run(["git", "-C", REPO, "show", f"{REF}:2027/{alt}"], check=False, capture_output=True)
    if daten.returncode:
        print("FEHLT IM ORIGINAL:", alt)
        continue
    print("kopiert:", neu) if KOPIEREN else print("würde kopieren:", neu)
    if KOPIEREN:
        os.makedirs(os.path.dirname(ziel), exist_ok=True)
        Path(ziel).write_bytes(daten.stdout)
