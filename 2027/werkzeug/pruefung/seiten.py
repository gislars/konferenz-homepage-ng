"""Website mit Hugo bauen und die fertigen Seiten prüfen: Links, Anker, Bilder, HTML, Kalender, Testmodus."""

from collections import defaultdict
import glob
import html
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urljoin, urlparse

from pruefung.basis import ALT_OHNE_AUSSAGE, FREMDE_HOSTS, fund, funde, LINKTEXT_OHNE_AUSSAGE, PROJEKT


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


# Elemente, deren End-Tag Pflicht ist und die Abschnitte bilden; zerschnittene Abschnitte fallen hier auf
GERUEST = {
    "main",
    "section",
    "div",
    "details",
    "summary",
    "nav",
    "article",
    "aside",
    "header",
    "footer",
    "ul",
    "ol",
    "table",
}
LEERE_ELEMENTE = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Geruest(HTMLParser):
    """Findet End-Tags, die nicht zum offenen Element passen, und End-Tags leerer Elemente (z. B. </source>)."""

    def __init__(self):
        """Leerer Stapel offener Elemente, noch keine Fehler."""
        super().__init__()
        self.offen, self.fehler = [], []

    def handle_starttag(self, tag, attrs):
        """Element des Gerüsts öffnen."""
        if tag in GERUEST:
            self.offen.append(tag)

    def handle_endtag(self, tag):
        """End-Tag mit dem zuletzt geöffneten Element vergleichen."""
        if tag in LEERE_ELEMENTE:
            self.fehler.append(f"</{tag}> gibt es nicht, {tag} hat kein End-Tag; </{tag}> im Text löschen")
        elif tag in GERUEST:
            if not self.offen or self.offen[-1] != tag:
                offen = f"<{self.offen[-1]}>" if self.offen else "nichts"
                self.fehler.append(
                    f"</{tag}> schließt {offen}. Meist steht eine Überschrift (##, ###) in einem Shortcode oder ein "
                    "Shortcode gibt eine Überschrift aus"
                )
                # bis zum passenden Element aufräumen, damit ein Fehler nicht viele nach sich zieht
                if tag in self.offen:
                    while self.offen.pop() != tag:
                        pass
            else:
                self.offen.pop()


def pruefe_geruest(u, s):
    """HTML-Gerüst einer gebauten Seite: passt jedes End-Tag zum offenen Element?"""
    g = Geruest()
    g.feed(s)
    g.close()
    for f in g.fehler[:3]:
        fund(
            "Fehler",
            u,
            "html",
            f"HTML-Gerüst kaputt: {f}",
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
                f"aufnehmen lassen und in FREMDE_HOSTS in werkzeug/pruefung/basis.py eintragen",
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
        pruefe_geruest(u, s)
        for m in re.findall(r"<(?:span|div|p|b|i|strong|em)\b(?![^>]*\brole=)[^>]*\baria-label=[^>]*>", haupt):
            fund(
                "Fehler",
                u,
                "vorlesen",
                f'aria-label ohne role wird oft nicht vorgelesen: {m[:80]}; Zeichen mit aria-hidden="true" und '
                'Text in <span class="nur-vorlesen">…</span> daneben',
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
