#!/usr/bin/env python3
"""
Python-Skripte und GitHub-Workflows prüfen: ruff, actionlint und zizmor (nur für die Entwicklung, optional).

Aufruf im Jahrgangsordner über make code-pruefen bzw. make code-formatieren (--formatieren).
Die Versionen stehen in pyproject.toml im Hauptordner unter [dependency-groups] entwicklung.
Genommen wird ein installiertes Werkzeug in genau dieser Version, sonst "uvx" aus uv, das es beim
ersten Aufruf lädt. Fehlt beides, gibt es einen Hinweis statt eines Fehlers: make pruefen braucht
keines dieser Werkzeuge.
"""

import argparse
import os
from pathlib import Path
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

    fehler = False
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
