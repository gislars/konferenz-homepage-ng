#!/usr/bin/env python3
"""
Text für den Call for Participation in pretalx, erzeugt aus der CfP-Seite der Website (make pretalx-text).

Die Website führt: Der Text wird nur in content/callforpapers.md, data/formate.yaml und content/bausteine/
gepflegt. Dieses Skript baut die Website, nimmt den Inhalt der CfP-Seite und schreibt ihn als Markdown nach
pretalx-cfp.md. Den Inhalt der Datei in pretalx einfügen: Einstellungen → Call for Participation → Text.

Weggelassen wird, was nur auf der Website Sinn ergibt: Kästen, die vom Datum abhängen (zeitraum), der Knopf
„Jetzt bei pretalx einreichen“, „Auf dieser Seite“ und der Stand in der Zeitleiste („vorbei“, „läuft“).
Aufklappbare Einträge werden zu normalen Absätzen, Links zeigen auf die Website.

make pretalx-abgleich nutzt klartext() und pretalx_klartext(), um den Text in pretalx mit der Website zu vergleichen.
"""

import argparse
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from urllib.parse import urljoin

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEITE = "callforpapers"
LEER = {"br", "img", "hr", "input", "meta", "link", "source", "wbr"}
WEGLASSEN_KLASSEN = {"zeitraum", "knopf", "zeitleiste__stand", "test-umschalter", "fragen-werkzeug", "toc"}


class Knoten:
    """Element im HTML-Baum mit Tag, Attributen und Kindern."""

    def __init__(self, tag, attrs, eltern=None):
        """Element anlegen; Kinder kommen beim Einlesen dazu."""
        self.tag, self.attrs, self.eltern, self.kinder = tag, dict(attrs), eltern, []

    def klassen(self):
        """Klassen des Elements als Menge."""
        return set((self.attrs.get("class") or "").split())


class Baum(HTMLParser):
    """Liest HTML in einen Baum aus Knoten ein."""

    def __init__(self):
        """Leeren Baum mit Wurzelknoten anlegen."""
        super().__init__(convert_charrefs=True)
        self.wurzel = Knoten("wurzel", {})
        self.akt = self.wurzel

    def handle_starttag(self, tag, attrs):
        """Neues Element unter dem aktuellen anhängen."""
        k = Knoten(tag, attrs, self.akt)
        self.akt.kinder.append(k)
        if tag not in LEER:
            self.akt = k

    def handle_endtag(self, tag):
        """Zum Elternelement des geschlossenen Elements zurückgehen."""
        k = self.akt
        while k is not self.wurzel and k.tag != tag:
            k = k.eltern
        if k is not self.wurzel:
            self.akt = k.eltern

    def handle_data(self, data):
        """Text als Kind des aktuellen Elements anhängen."""
        self.akt.kinder.append(data)


def finde(k, pruefung):
    """Ersten Knoten im Baum, für den die Prüfung zutrifft, oder None."""
    if isinstance(k, Knoten):
        if pruefung(k):
            return k
        for c in k.kinder:
            r = finde(c, pruefung)
            if r:
                return r
    return None


def weg(k):
    """Ob ein Knoten im Text für pretalx wegfällt (Navigation, Skripte, Seitenleiste …)."""
    return isinstance(k, Knoten) and (
        k.tag in ("script", "style", "nav", "h1", "aside", "template") or k.klassen() & WEGLASSEN_KLASSEN
    )


class Markdown:
    """Wandelt den Baum der CfP-Seite in Markdown für pretalx um."""

    def __init__(self, seiten_url):
        """Umwandlung für eine Seite; Links werden gegen deren Adresse aufgelöst."""
        self.url = seiten_url

    def inline(self, kinder):
        """Kinder eines Elements als Markdown-Text in einer Zeile."""
        teile = []
        for c in kinder:
            if isinstance(c, str):
                teile.append(re.sub(r"\s+", " ", c))
            elif weg(c):
                continue
            elif c.tag == "br":
                teile.append(" ")
            elif c.tag in ("strong", "b"):
                teile.append(f"**{self.inline(c.kinder).strip()}**")
            elif c.tag in ("em", "i"):
                teile.append(f"*{self.inline(c.kinder).strip()}*")
            elif c.tag == "code":
                teile.append(f"`{self.inline(c.kinder).strip()}`")
            elif c.tag == "a":
                text = self.inline(c.kinder).strip()
                href = c.attrs.get("href") or ""
                if href and not href.startswith(("mailto:", "tel:")):
                    href = urljoin(self.url, href)
                teile.append(f"[{text}]({href})" if href else text)
            else:
                teile.append(self.inline(c.kinder))
        return "".join(teile)

    def bloecke(self, kinder, einzug=""):
        """Gibt eine Liste von Absätzen (Strings) zurück."""
        aus, zeile = [], []

        def zeile_fertig():
            t = self.inline(zeile).strip()
            if t:
                aus.append(t)
            zeile.clear()

        for c in kinder:
            if isinstance(c, str) or (c.tag in ("a", "strong", "b", "em", "i", "code", "span", "br") and not weg(c)):
                zeile.append(c)
                continue
            zeile_fertig()
            if weg(c):
                continue
            if c.tag in ("h2", "h3", "h4", "h5"):
                aus.append("#" * int(c.tag[1]) + " " + self.inline(c.kinder).strip())
            elif c.tag == "p":
                t = self.inline(c.kinder).strip()
                if t:
                    aus.append(t)
            elif c.tag in ("ul", "ol"):
                aus.append(self.liste(c))
            elif c.tag == "dl":
                punkte, dt = [], ""
                for d in c.kinder:
                    if isinstance(d, Knoten) and d.tag == "dt":
                        dt = self.inline(d.kinder).strip()
                    elif isinstance(d, Knoten) and d.tag == "dd":
                        punkte.append(f"- **{dt}:** " + self.inline(d.kinder).strip())
                aus.append("\n".join(punkte))
            elif c.tag == "details":
                summary = finde(c, lambda k: k.tag == "summary")
                if summary:
                    titel = finde(summary, lambda k: "frage__titel" in k.klassen())
                    eck = finde(summary, lambda k: "formate__eckdaten" in k.klassen())
                    t = "**" + self.inline(titel.kinder if titel else summary.kinder).strip() + "**"
                    if eck:
                        t += " (" + self.inline(eck.kinder).strip() + ")"
                    aus.append(t)
                aus += self.bloecke([d for d in c.kinder if not (isinstance(d, Knoten) and d.tag == "summary")])
            elif c.tag == "table":
                aus.append(self.tabelle(c))
            else:
                aus += self.bloecke(c.kinder)
        zeile_fertig()
        return aus

    def liste(self, k, einzug=""):
        """Liste als Markdown, auch verschachtelt und als Zeitleiste."""
        zeilen, nr = [], 0
        zeitleiste = "zeitleiste" in k.klassen()
        for li in k.kinder:
            if not (isinstance(li, Knoten) and li.tag == "li"):
                continue
            nr += 1
            marke = f"{nr}. " if k.tag == "ol" and not zeitleiste else "- "
            if zeitleiste:
                wann = finde(li, lambda x: "zeitleiste__wann" in x.klassen())
                was = finde(li, lambda x: "zeitleiste__was" in x.klassen())
                zeilen.append(f"{einzug}- **{self.inline(wann.kinder).strip()}:** {self.inline(was.kinder).strip()}")
                continue
            inline_teile = [c for c in li.kinder if isinstance(c, str) or c.tag not in ("ul", "ol", "p", "div")]
            text = self.inline(inline_teile).strip()
            for c in li.kinder:
                if isinstance(c, Knoten) and c.tag == "p":
                    text = (text + " " + self.inline(c.kinder).strip()).strip()
            zeilen.append(einzug + marke + text)
            zeilen.extend(
                self.liste(c, einzug + "    ") for c in li.kinder if isinstance(c, Knoten) and c.tag in ("ul", "ol")
            )
        return "\n".join(zeilen)

    def tabelle(self, k):
        """Tabelle als Markdown-Tabelle."""
        reihen = [
            [self.inline(z.kinder).strip() for z in tr.kinder if isinstance(z, Knoten) and z.tag in ("th", "td")]
            for tr in self._alle(k, "tr")
        ]
        if not reihen:
            return ""
        aus = ["| " + " | ".join(reihen[0]) + " |", "|" + "---|" * len(reihen[0])]
        aus += ["| " + " | ".join(r) + " |" for r in reihen[1:]]
        return "\n".join(aus)

    def _alle(self, k, tag):
        for c in k.kinder:
            if isinstance(c, Knoten):
                if c.tag == tag:
                    yield c
                yield from self._alle(c, tag)


def markdown(html_text, seiten_url):
    """Inhalt der CfP-Seite (gebautes HTML) als Markdown für pretalx."""
    b = Baum()
    b.feed(html_text)
    inhalt = finde(b.wurzel, lambda k: k.tag == "div" and "inhalt" in k.klassen()) or finde(
        b.wurzel, lambda k: k.tag == "main"
    )
    if not inhalt:
        raise ValueError('Inhalt der CfP-Seite nicht gefunden (<div class="inhalt"> oder <main>)')
    return "\n\n".join(t for t in Markdown(seiten_url).bloecke(inhalt.kinder) if t.strip()) + "\n"


def woerter(text):
    """Wörter eines Textes, klein geschrieben, ohne Satzzeichen und Markdown; zum Vergleich."""
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return re.findall(r"\w+", text.lower())


def klartext(md):
    """Wörter eines Markdown-Textes zum Vergleichen, ohne Nummern nummerierter Listen."""
    return woerter(
        re.sub(r"(?m)^\s*\d+\.\s+", "", md)
    )  # Nummern nummerierter Listen erscheinen in pretalx nicht als Text


def pretalx_klartext(html_text):
    """Wörter des CfP-Textes auf der öffentlichen pretalx-Seite, ohne Überschrift, Knöpfe und Fristhinweis."""
    m = re.search(r"(?s)<main[^>]*>(.*?)</main>", html_text)
    if not m:
        return None
    t = m.group(1)
    t = re.sub(r'(?s)<div class="?page-heading"?>.*?</div>', "", t, count=1)
    t = re.sub(r'(?s)<div class="?url-links"?>.*', "", t)
    t = re.sub(r"(?s)<p>\s*<strong>\s*Einreichungen (?:waren|sind|können)[^<]*</strong>\s*(?:</p>)?\s*$", "", t.strip())
    t = re.sub(r"<[^>]+>", " ", t)
    import html as h

    return woerter(h.unescape(t))


def bauen():
    """Baut die Website in einen temporären Ordner; gibt (Ordner, URL der CfP-Seite) zurück."""
    basis = tomllib.loads(Path(PROJEKT, "hugo.toml").read_text(encoding="utf-8"))["baseURL"]
    ziel = tempfile.mkdtemp(prefix="pretalx-text-")
    r = subprocess.run(
        [
            "hugo",
            "--source",
            PROJEKT,
            "--destination",
            ziel,
            "--noBuildLock",
            "--quiet",
            "--cacheDir",
            os.path.join(ziel, ".cache"),
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    if r.returncode:
        shutil.rmtree(ziel, ignore_errors=True)
        sys.exit("Die Website lässt sich nicht bauen:\n" + (r.stderr or r.stdout))
    return ziel, urljoin(basis, SEITE + "/")


def main():
    """Text für pretalx erzeugen und als pretalx-cfp.md speichern; Aufruf über make pretalx-text."""
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    ziel, url = bauen()
    try:
        datei = os.path.join(ziel, SEITE, "index.html")
        if not os.path.isfile(datei):
            sys.exit(f"Die CfP-Seite /{SEITE}/ wurde nicht gebaut (draft: true in content/{SEITE}.md?).")
        md = markdown(Path(datei).read_text(encoding="utf-8"), url)
    finally:
        shutil.rmtree(ziel, ignore_errors=True)
    aus = os.path.join(PROJEKT, "pretalx-cfp.md")
    Path(aus).write_text(md, encoding="utf-8")
    print(f"Geschrieben: {os.path.relpath(aus)} ({len(md.splitlines())} Zeilen)")
    print("Den ganzen Inhalt in pretalx einfügen: Einstellungen → Call for Participation → Text.")
    print("Danach zeigt make pretalx-abgleich keinen Unterschied mehr an.")


if __name__ == "__main__":
    main()
