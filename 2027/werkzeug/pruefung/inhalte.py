"""Texte in content/ und Gestaltung in site.css: Felder, Entwürfe, Überschriften, Adressen, Schriftbild."""

from collections import defaultdict
import contextlib
import glob
import os
from pathlib import Path
import re

import yaml

from pruefung.basis import fund, kopfdaten, PROJEKT, zeile, zeilen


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
        for k, nummern in doppelte_felder(text, versatz):
            fund(
                "Fehler",
                f"{os.path.relpath(p, PROJEKT)}:{nummern[-1]}",
                "doppelt-feld",
                f"„{k}:“ steht {len(nummern)}-mal (Zeilen {', '.join(map(str, nummern))}). Jedes Feld darf nur einmal "
                "vorkommen: "
                f"den Wert in die vorhandene Zeile schreiben und die zusätzliche löschen. Hugo bricht sonst ab.",
            )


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


PERSON_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
PERSON_TELEFON = re.compile(r"(?<![\w/.-])(\+\d{2}[\s\d()/-]{6,}\d|0\d{2,5}[\s/-]\d{3,}[\s\d-]*\d)(?![\w/.-])")
PLATZHALTER = re.compile(
    r"@(beispiel\.de|example\.(org|com)|(\w+\.)?fossgis\.de)$|^\+49 30 123456$|^noreply@", re.IGNORECASE
)


def pruefe_personendaten():
    """Projektregel: keine persönlichen Daten in Doku und Code (siehe CONTRIBUTING.md, ADR 0010)."""
    dateien = [f"{PROJEKT}/Makefile", f"{PROJEKT}/hugo.toml", *glob.glob(f"{PROJEKT}/archetypes/*.md")]
    dateien += glob.glob(f"{PROJEKT}/werkzeug/*.py") + glob.glob(f"{PROJEKT}/layouts/**/*.html", recursive=True)
    dateien += glob.glob(f"{os.path.dirname(PROJEKT)}/.github/workflows/website-*.yml")
    # doku/reviews/ liegt nur lokal (.gitignore) und wird nicht geprüft
    dateien += [
        d for d in glob.glob(f"{os.path.dirname(PROJEKT)}/doku/**/*.md", recursive=True) if "/reviews/" not in d
    ]
    dateien += [f"{os.path.dirname(PROJEKT)}/{name}" for name in ("README.md", "CONTRIBUTING.md", "CLAUDE.md")]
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
