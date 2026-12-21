#!/usr/bin/env python3
"""
Python-Skripte, Workflows und Doku prüfen: ruff, actionlint, zizmor und Links in der Doku (nur für die Entwicklung).

Aufruf im Jahrgangsordner über make code-pruefen bzw. make code-formatieren (--formatieren).
Die Versionen stehen in pyproject.toml im Hauptordner unter [dependency-groups] entwicklung.
Genommen wird ein installiertes Werkzeug in genau dieser Version, sonst "uvx" aus uv, das es beim
ersten Aufruf lädt. Fehlt beides, gibt es einen Hinweis statt eines Fehlers: make pruefen braucht
keines dieser Werkzeuge.
"""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib

JAHRGANG = Path(__file__).resolve().parent.parent
HAUPTORDNER = JAHRGANG.parent

# Werkzeug: (Paket bei PyPI, Programm, Stellen der Paketversion, die das Programm selbst nennt)
WERKZEUGE = {
    "ruff": ("ruff", "ruff", 3),
    "actionlint": ("actionlint-py", "actionlint", 3),  # Paket 1.7.12.25 enthält actionlint 1.7.12
    "zizmor": ("zizmor", "zizmor", 3),
}


def versionen():
    """Festgelegte Paketversionen aus pyproject.toml, z. B. {"ruff": "0.17.8"}."""
    with open(HAUPTORDNER / "pyproject.toml", "rb") as datei:
        gruppe = tomllib.load(datei)["dependency-groups"]["entwicklung"]
    return dict(eintrag.split("==", 1) for eintrag in gruppe)


def aufruf(name, paketversion):
    """Befehl für ein Werkzeug als Liste, oder None, wenn es weder passend installiert ist noch uvx da ist."""
    paket, programm, stellen = WERKZEUGE[name]
    soll = ".".join(paketversion.split(".")[:stellen])
    if shutil.which(programm):
        ist = subprocess.run([programm, "--version"], check=False, capture_output=True, text=True).stdout
        if soll in ist.split():
            return [programm]
    if shutil.which("uvx"):
        return ["uvx", "--from", f"{paket}=={paketversion}", programm]
    return None


LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
# make-Ziele nur in Code: am Anfang einer Befehlszeile (auch nach &&) oder am Anfang von `…`
# Verweise in Kommentaren von data/ und archetypes/, z. B. doku/AUFGABEN.md#team
VERWEIS = re.compile(r"(doku/[\w./-]+\.md)(?:#([\w\-äöüß]+))?")
MAKE_IM_BLOCK = re.compile(r"(?:^\s*|&&\s*)make ([a-z][a-z-]*[a-z])\b")
MAKE_IM_TEXT = re.compile(r"`make ([a-z][a-z-]*[a-z])\b")


def anker(ueberschrift):
    """Anker einer Überschrift wie auf GitHub: klein, ohne Satzzeichen, Leerzeichen als Bindestrich."""
    text = re.sub(r"[^\w\- ]", "", ueberschrift.strip().lower())
    return text.replace(" ", "-")


def anker_der_datei(pfad):
    """Alle Anker der Überschriften einer Markdown-Datei; gleiche Überschriften bekommen -1, -2 usw."""
    gesehen = {}
    ergebnis = set()
    im_code = False
    for zeile in pfad.read_text(encoding="utf-8").splitlines():
        if zeile.startswith("```"):
            im_code = not im_code
        m = re.match(r"#{1,6} (.+)", zeile)
        if m and not im_code:
            a = anker(m.group(1))
            n = gesehen.get(a, 0)
            gesehen[a] = n + 1
            ergebnis.add(a if n == 0 else f"{a}-{n}")
    return ergebnis


def doku_pruefen(github):
    """Links, Anker und make-Ziele in README, CONTRIBUTING und doku/ prüfen; gibt die Zahl der Funde zurück."""
    ziele = set(re.findall(r"^([a-z][a-z-]*):", (JAHRGANG / "Makefile").read_text(encoding="utf-8"), re.MULTILINE))
    dateien = [
        HAUPTORDNER / "README.md",
        HAUPTORDNER / "CONTRIBUTING.md",
        # doku/reviews/ liegt nur lokal (.gitignore) und wird nicht geprüft
        *sorted(p for p in (HAUPTORDNER / "doku").rglob("*.md") if "reviews" not in p.parts),
        *sorted((JAHRGANG / "data").glob("*.yaml")),
        *sorted((JAHRGANG / "archetypes").glob("*.md")),
    ]
    funde = 0
    for datei in dateien:
        rel = datei.relative_to(HAUPTORDNER)
        im_code = False
        for nr, zeile in enumerate(datei.read_text(encoding="utf-8").splitlines(), 1):
            if zeile.lstrip().startswith("```"):
                im_code = not im_code
            muster = MAKE_IM_BLOCK if im_code else MAKE_IM_TEXT
            # Entscheidungen beschreiben einen früheren Stand; dort dürfen entfernte Ziele stehen
            alt = "entscheidungen" in datei.parts
            meldungen = (
                []
                if alt
                else [f"make {z}: Ziel gibt es im Makefile nicht" for z in muster.findall(zeile) if z not in ziele]
            )
            if not im_code:
                for ziel in LINK.findall(re.sub(r"`[^`]*`", "", zeile)):
                    if re.match(r"[a-z]+:|/", ziel):
                        continue
                    pfad, _, marke = ziel.partition("#")
                    zieldatei = (datei.parent / pfad).resolve() if pfad else datei
                    if not zieldatei.exists():
                        meldungen.append(f"Link auf {pfad}: Datei gibt es nicht")
                    elif marke and zieldatei.suffix == ".md" and marke.lower() not in anker_der_datei(zieldatei):
                        meldungen.append(f"Link auf {ziel}: Anker gibt es nicht")
            if datei.suffix != ".md" or datei.parent.name == "archetypes":
                meldungen = []
                for pfad, marke in VERWEIS.findall(zeile):
                    zieldatei = HAUPTORDNER / pfad
                    if not zieldatei.exists():
                        meldungen.append(f"Verweis auf {pfad}: Datei gibt es nicht")
                    elif marke and marke.lower() not in anker_der_datei(zieldatei):
                        meldungen.append(f"Verweis auf {pfad}#{marke}: Anker gibt es nicht")
            for text in meldungen:
                funde += 1
                if github:
                    print(f"::error file={rel},line={nr}::{text}")
                else:
                    print(f"{rel}:{nr}: {text}")
    return funde


def main():
    """Alle Werkzeuge nacheinander laufen lassen; Rückgabewert 1, wenn eines etwas findet."""
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("--formatieren", action="store_true", help="Python-Skripte mit ruff ordnen und Behebbares beheben")
    ap.add_argument("--github", action="store_true", help="Funde als Anmerkungen für GitHub Actions ausgeben")
    a = ap.parse_args()

    soll = versionen()
    werkzeug = os.path.relpath(JAHRGANG / "werkzeug", HAUPTORDNER)
    befehle = {}
    fehlt = []
    for name in WERKZEUGE:
        befehl = aufruf(name, soll[WERKZEUGE[name][0]])
        if befehl:
            befehle[name] = befehl
        else:
            fehlt.append(f"{name} {soll[WERKZEUGE[name][0]]}")

    schritte = []
    if "ruff" in befehle:
        ruff = befehle["ruff"]
        if a.formatieren:
            schritte += [ruff + ["check", "--fix", werkzeug], ruff + ["format", werkzeug]]
        else:
            ausgabe = ["--output-format", "github"] if a.github else []
            schritte += [ruff + ["check", *ausgabe, werkzeug], ruff + ["format", "--check", werkzeug]]
    if not a.formatieren:
        if "actionlint" in befehle:
            schritte.append(befehle["actionlint"])
        if "zizmor" in befehle:
            ausgabe = ["--format", "github"] if a.github else []
            schritte.append(befehle["zizmor"] + ["--offline", *ausgabe, ".github/workflows"])

    print("→ Doku: Links, Anker und make-Ziele", flush=True)
    fehler = doku_pruefen(a.github) > 0 and not a.formatieren
    for befehl in schritte:
        print("→", " ".join(befehl), flush=True)
        fehler |= subprocess.run(befehl, check=False, cwd=HAUPTORDNER).returncode != 0

    if fehlt:
        print(
            f"\nNicht gefunden: {', '.join(fehlt)}. Am einfachsten uv installieren (https://docs.astral.sh/uv/), "
            "dann lädt dieser Befehl die Werkzeuge selbst. Für make pruefen ist keines davon nötig."
        )
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
