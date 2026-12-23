#!/usr/bin/env python3
"""
Umrisse der Bundesländer für die Karte auf /anmeldung/bildungszeit/ aus OSM-Daten erzeugen (make bildungszeit-karte).

Aufruf im Jahrgangsordner:
    make bildungszeit-karte
    make bildungszeit-karte GRENZEN=~/Downloads/bundeslaender.geojson.gz KUESTE=~/Downloads/coastlines-split-4326.zip

Ohne Angaben entsteht die Karte aus den Auszügen in werkzeug/geodaten/ (bundeslaender.geojson, kueste.geojson).
Mit GRENZEN und KUESTE werden vorher diese Auszüge erneuert. Das Skript lädt nichts aus dem Internet; die Dateien:
    GRENZEN  die 16 Bundesländer (admin_level 4) als GeoJSON in WGS84, z. B. von osm-boundaries.com
    KUESTE   Küstenlinien der Welt, coastlines-split-4326.zip von osmdata.openstreetmap.de

Die Küste ist nötig, weil die Landesgrenzen in OSM bis ins Meer reichen (Küstenmeer).

Ergebnis ist assets/karten/bundeslaender.json: je Land ein SVG-Pfad, dazu die Landfläche zum Zuschneiden.
Die Farben kommen erst beim Bauen aus data/bildungszeit.yaml (layouts/shortcodes/bildungszeit-karte.html); das
Skript ist also nur nötig, wenn sich Grenzen oder der Konferenzort ändern. Einheit im Ergebnis: 1 = 1 km, y nach unten.

Stehen in data/konferenz.yaml unter ort breite und laenge, bekommt auch der FOSSGIS-Kompass seinen Platz:
    1. am Ort selbst, wenn er dort ganz ins Bundesland passt
    2. sonst an der nächsten Stelle im selben Bundesland, an der er ganz hineinpasst
    3. ist das Land dafür zu klein (z. B. Stadtstaaten), an der nächsten freien Stelle außerhalb Deutschlands
Verdeckt der Kompass den Ort dann nicht mehr, führt eine Linie zu einem Punkt am Ort.
"""

import argparse
from collections import defaultdict
import gzip
import json
import math
import os
from pathlib import Path
import struct
import sys
import zipfile

from gemeinsam import PROJEKT
import yaml

ZIEL = os.path.join(PROJEKT, "assets", "karten", "bundeslaender.json")
GEODATEN = os.path.join(PROJEKT, "werkzeug", "geodaten")
GRENZEN = os.path.join(GEODATEN, "bundeslaender.geojson")
KUESTE = os.path.join(GEODATEN, "kueste.geojson")
QUELLE = "© OpenStreetMap-Mitwirkende, ODbL 1.0, https://www.openstreetmap.org/copyright"
LAENDER = (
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
# Rahmen (West, Süd, Ost, Nord) um Deutschland, an dem die Küstenlinie zur Landfläche geschlossen wird; der Auszug
# der Küste ist etwas größer, damit jede Linie über den Rahmen hinausläuft
RAHMEN = (5.7, 46.5, 15.2, 55.2)
AUSZUG = (5.4, 46.2, 15.5, 55.5)
AUSZUG_TOLERANZ = 0.1  # km; so genau bleiben die Auszüge, die Karte wird danach gröber (--toleranz)
MIN_FLAECHE = 5  # km²; kleinere Inseln und Exklaven sind auf der Karte nicht zu erkennen
RAND = 4  # km Rand um die Karte
KOMPASS = 30  # km Radius des Kompasses auf der Karte
ABSTAND = 3  # km, die der Kompass mindestens von Grenzen und Küste entfernt bleibt
ABSTAND_GUT = 15  # km; so viel, wenn neben dem Ort genug Platz ist, damit das Bundesland klar zu erkennen ist
PUNKT = 6  # km Radius des Punkts am Konferenzort, wenn der Kompass daneben steht
RASTER = 4  # km Schrittweite bei der Suche nach einem Platz


def _hilfswinkel(breite):
    """Hilfsgröße der Kegelprojektion für eine Breite im Bogenmaß."""
    return math.tan(math.pi / 4 + breite / 2)


# Winkeltreue Kegelprojektion wie bei amtlichen Deutschlandkarten, auf der Kugel: Mittelpunkt 10,5° Ost, 51° Nord,
# längentreu bei 48° 40' und 53° 40'.
LAENGE_0 = 10.5
_B1, _B2 = math.radians(48 + 2 / 3), math.radians(53 + 2 / 3)
KEGEL_N = math.log(math.cos(_B1) / math.cos(_B2)) / math.log(_hilfswinkel(_B2) / _hilfswinkel(_B1))
KEGEL_F = 6371 * math.cos(_B1) * _hilfswinkel(_B1) ** KEGEL_N / KEGEL_N
KEGEL_R0 = KEGEL_F / _hilfswinkel(math.radians(51)) ** KEGEL_N


def projizieren(punkt):
    """Länge und Breite in Grad zu x, y in km (y nach unten)."""
    r = KEGEL_F / _hilfswinkel(math.radians(punkt[1])) ** KEGEL_N
    winkel = KEGEL_N * math.radians(punkt[0] - LAENGE_0)
    return r * math.sin(winkel), r * math.cos(winkel) - KEGEL_R0


def flaeche(ring):
    """Fläche eines Rings mit Vorzeichen."""
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1], strict=True)) / 2


def innerhalb(p, ringe):
    """Liegt der Punkt in der Fläche (gerade/ungerade, Löcher also ausgenommen)?"""
    drin = False
    for ring in ringe:
        for a, b in zip(ring, ring[1:] + ring[:1], strict=True):
            if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]:
                drin = not drin
    return drin


def vereinfachen(linie, toleranz):
    """Punkte weglassen, die weniger als toleranz abweichen (Douglas-Peucker); Anfang und Ende bleiben."""
    if len(linie) < 3:
        return linie
    if linie[0] == linie[-1]:  # geschlossen: am entferntesten Punkt teilen
        k = max(range(len(linie)), key=lambda i: math.dist(linie[0], linie[i]))
        if k == 0:
            return linie[:1]
        return vereinfachen(linie[: k + 1], toleranz)[:-1] + vereinfachen(linie[k:], toleranz)
    behalten, stapel = {0, len(linie) - 1}, [(0, len(linie) - 1)]
    while stapel:
        i, j = stapel.pop()
        (x1, y1), (x2, y2) = linie[i], linie[j]
        dx, dy = x2 - x1, y2 - y1
        laenge2 = dx * dx + dy * dy
        weit, k = 0, None
        for m in range(i + 1, j):
            x, y = linie[m]
            s = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / laenge2)) if laenge2 else 0
            d = math.hypot(x - x1 - s * dx, y - y1 - s * dy)
            if d > weit:
                weit, k = d, m
        if k is not None and weit > toleranz:
            behalten.add(k)
            stapel += [(i, k), (k, j)]
    return [linie[i] for i in sorted(behalten)]


def grenzen_lesen(pfad):
    """Bundesländer aus GeoJSON (auch .gz): {Land: [Polygon: [Ring: [Punkt]]]}, Ringe ohne doppelten Endpunkt."""
    try:
        roh = Path(pfad).read_bytes()
        daten = json.loads(gzip.decompress(roh) if roh[:2] == b"\x1f\x8b" else roh)
        laender = {}
        for f in daten["features"]:
            land, form = f["properties"].get("name"), f["geometry"]
            if land not in LAENDER:
                continue
            if land in laender:
                sys.exit(f"{pfad}: {land} kommt zweimal vor.")
            polygone = form["coordinates"] if form["type"] == "MultiPolygon" else [form["coordinates"]]
            laender[land] = [[[tuple(p[:2]) for p in ring[:-1]] for ring in polygon] for polygon in polygone]
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        sys.exit(f"{pfad} ist kein lesbares GeoJSON mit Flächen.")
    if fehlend := [land for land in LAENDER if land not in laender]:
        sys.exit(f"{pfad}: Es fehlen {', '.join(fehlend)} (Feld name).")
    if any(abs(x) > 180 or abs(y) > 90 for pp in laender.values() for r in pp[0] for x, y in r):
        sys.exit(f"{pfad}: Die Koordinaten sind nicht in Grad (WGS84, EPSG:4326).")
    return laender


def kueste_lesen(pfad):
    """Küstenlinien aus dem Auszug (GeoJSON)."""
    try:
        daten = json.loads(Path(pfad).read_text(encoding="utf-8"))
        return [[tuple(p) for p in f["geometry"]["coordinates"]] for f in daten["features"]]
    except (OSError, ValueError, KeyError, TypeError):
        sys.exit(f"{pfad} ist kein lesbares GeoJSON mit Linien.")


def kueste_aus_shapefile(pfad):
    """Linien im Ausschnitt AUSZUG aus lines.shp im ZIP lesen, ohne es zu entpacken (ausgepackt über 1 GB)."""
    west, sued, ost, nord = AUSZUG
    linien = []
    try:
        with zipfile.ZipFile(pfad) as z:
            name = next(n for n in z.namelist() if n.endswith("lines.shp"))
            with z.open(name) as shp:
                shp.read(100)
                while kopf := shp.read(8):
                    satz = shp.read(struct.unpack(">2i", kopf)[1] * 2)
                    x1, y1, x2, y2 = struct.unpack_from("<4d", satz, 4)
                    if x2 < west or x1 > ost or y2 < sued or y1 > nord:
                        continue
                    teile, anzahl = struct.unpack_from("<2i", satz, 36)
                    anfaenge = [*struct.unpack_from(f"<{teile}i", satz, 44), anzahl]
                    werte = struct.unpack_from(f"<{2 * anzahl}d", satz, 44 + 4 * teile)
                    alle = list(zip(werte[::2], werte[1::2], strict=True))
                    linien += [alle[a:b] for a, b in zip(anfaenge, anfaenge[1:], strict=False)]
    except (OSError, zipfile.BadZipFile, StopIteration, struct.error):
        sys.exit(f"{pfad} ist kein ZIP mit den Küstenlinien (lines.shp) von osmdata.openstreetmap.de.")
    if not linien:
        sys.exit(f"{pfad}: keine Küstenlinie an Nord- und Ostsee gefunden (Koordinaten in Grad?).")
    return linien


def grenzen_vereinfachen(laender, toleranz):
    """
    Grenzen vereinfachen, ohne dass zwischen Nachbarn Lücken entstehen.

    Nachbarn haben in OSM dieselben Punkte. Die Grenzen werden deshalb in Stücke zwischen zwei Verzweigungen
    zerlegt und jedes Stück nur einmal vereinfacht; alle Ringe behalten dieselben Punkte.
    """
    besitzer = defaultdict(set)  # Strecke -> Länder
    for land, polygone in laender.items():
        for ring in (r for polygon in polygone for r in polygon):
            for a, b in zip(ring, ring[1:] + ring[:1], strict=True):
                if a != b:
                    besitzer[min(a, b), max(a, b)].add(land)
    nachbarn = defaultdict(list)
    for a, b in besitzer:
        nachbarn[a].append(b)
        nachbarn[b].append(a)

    def wer(a, b):
        return besitzer[min(a, b), max(a, b)]

    knoten = {p for p, n in nachbarn.items() if len(n) != 2 or wer(p, n[0]) != wer(p, n[1])}
    offen, behalten = set(besitzer), set(knoten)
    # erst die Stücke zwischen Verzweigungen, dann geschlossene Ringe ohne Verzweigung (z. B. um Berlin)
    for start in [*sorted(knoten), *sorted(nachbarn)]:
        for zweiter in nachbarn[start]:
            if (min(start, zweiter), max(start, zweiter)) not in offen:
                continue
            stueck = [start, zweiter]
            offen.remove((min(start, zweiter), max(start, zweiter)))
            while stueck[-1] not in knoten and stueck[-1] != start:
                n = nachbarn[stueck[-1]]
                weiter = n[1] if n[0] == stueck[-2] else n[0]
                offen.remove((min(stueck[-1], weiter), max(stueck[-1], weiter)))
                stueck.append(weiter)
            in_grad = {projizieren(p): p for p in stueck}
            behalten.update(in_grad[p] for p in vereinfachen([projizieren(p) for p in stueck], toleranz))
    ergebnis = {}
    for land, polygone in laender.items():
        neu = [[[p for p in ring if p in behalten] for ring in polygon] for polygon in polygone]
        ergebnis[land] = [[r for r in polygon if len(r) > 2] for polygon in neu if len(polygon[0]) > 2]
    return ergebnis


def kuestenketten(kueste):
    """Küstenlinien an gemeinsamen Endpunkten verbinden, nur in Zeichenrichtung."""
    anfang = defaultdict(list)
    for i, linie in enumerate(kueste):
        anfang[linie[0]].append(i)
    endet = {linie[-1] for linie in kueste}
    offen, ketten = set(range(len(kueste))), []
    for i in sorted(offen, key=lambda i: (kueste[i][0] in endet, i)):  # Linien, an denen keine andere endet, zuerst
        if i not in offen:
            continue
        offen.remove(i)
        kette = list(kueste[i])
        while kette[0] != kette[-1] and (j := next((j for j in anfang[kette[-1]] if j in offen), None)) is not None:
            offen.remove(j)
            kette += kueste[j][1:]
        ketten.append(kette)
    return ketten


def am_rahmen(p):
    """Position eines Punkts auf dem Rahmen, gegen den Uhrzeigersinn ab der Ecke Südwest (0 bis 4)."""
    west, sued, ost, nord = RAHMEN
    x, y = (p[0] - west) / (ost - west), (p[1] - sued) / (nord - sued)
    return min((abs(y), x), (abs(x - 1), 1 + y), (abs(y - 1), 3 - x), (abs(x), 4 - y))[1] % 4


def zuschneiden(linie):
    """Teile der Linie innerhalb des Rahmens; Schnittpunkte mit dem Rahmen kommen dazu."""
    west, sued, ost, nord = RAHMEN
    teile, teil = [], []
    for (x1, y1), (x2, y2) in zip(linie, linie[1:], strict=False):
        dx, dy, von, bis = x2 - x1, y2 - y1, 0.0, 1.0
        for p, q in ((-dx, x1 - west), (dx, ost - x1), (-dy, y1 - sued), (dy, nord - y1)):
            if p < 0:
                von = max(von, q / p)
            elif p > 0:
                bis = min(bis, q / p)
            elif q < 0:
                bis = -1
        if von >= bis:
            if teil:
                teile.append(teil)
            teil = []
            continue
        if not teil or von > 0:
            if teil:
                teile.append(teil)
            teil = [(x1 + von * dx, y1 + von * dy) if von > 0 else (x1, y1)]
        teil.append((x1 + bis * dx, y1 + bis * dy) if bis < 1 else (x2, y2))
        if bis < 1:
            teile.append(teil)
            teil = []
    return [*teile, teil] if teil else teile


def landflaeche(kueste):
    """
    Aus der Küstenlinie geschlossene Landflächen bilden.

    In OSM liegt das Land immer links der Küstenlinie. Wo sie den Rahmen verlässt, geht es deshalb auf dem Rahmen
    gegen den Uhrzeigersinn weiter bis zur nächsten Stelle, an der eine Küste hereinkommt.
    """
    ringe, stuecke = [], []
    for kette in kuestenketten(kueste):
        teile = zuschneiden(kette)
        if kette[0] == kette[-1]:
            if len(teile) == 1 and teile[0][0] == teile[0][-1]:
                ringe.append(kette[:-1])
                continue
            if len(teile) > 1 and teile[0][0] == teile[-1][-1]:  # Insel am Rahmen: Anfang und Ende gehören zusammen
                teile[0] = teile.pop() + teile[0][1:]
        stuecke += teile
    west, sued, ost, nord = RAHMEN
    for teil in stuecke:
        for p in (teil[0], teil[-1]):
            if min(abs(p[0] - west), abs(p[0] - ost), abs(p[1] - sued), abs(p[1] - nord)) > 1e-6:
                sys.exit(f"Die Küstenlinie hat eine Lücke bei {p[1]:.5f}, {p[0]:.5f}; bitte die Daten prüfen.")
    ecken = [(0, (west, sued)), (1, (ost, sued)), (2, (ost, nord)), (3, (west, nord))]
    offen = set(range(len(stuecke)))
    while offen:
        erstes = i = min(offen)
        ring = []
        while True:
            offen.discard(i)
            ring += stuecke[i]
            hier = am_rahmen(stuecke[i][-1])
            i = min({*offen, erstes}, key=lambda k: (am_rahmen(stuecke[k][0]) - hier) % 4)
            weit = (am_rahmen(stuecke[i][0]) - hier) % 4
            ring += [e for s, e in sorted((((n - hier) % 4), e) for n, e in ecken) if s < weit]
            if i == erstes:
                break
        ringe.append(ring)
    return ringe


def ort_lesen():
    """Breite und Länge des Konferenzorts aus data/konferenz.yaml; None, wenn sie fehlen."""
    ort = yaml.safe_load(Path(PROJEKT, "data", "konferenz.yaml").read_text(encoding="utf-8")).get("ort") or {}
    breite, laenge = ort.get("breite"), ort.get("laenge")
    if breite is None and laenge is None:
        return None
    if not all(isinstance(w, (int, float)) for w in (breite, laenge)):
        sys.exit("data/konferenz.yaml: unter ort bitte breite und laenge als Zahl angeben, z. B. breite: 51.5")
    return breite, laenge


def strecken(ringe, sichtbar):
    """Strecken der Ringe, von denen mindestens ein Ende sichtbar ist."""
    for ring in ringe:
        gut = [sichtbar(p) for p in ring]
        for i, b in enumerate(ring):
            if gut[i - 1] or gut[i]:
                yield ring[i - 1], b


def frei(p, linien, abstand):
    """Ist jede Linie mindestens abstand vom Punkt entfernt?"""
    for (x1, y1), (x2, y2) in linien:
        dx, dy = x2 - x1, y2 - y1
        laenge2 = dx * dx + dy * dy
        s = max(0, min(1, ((p[0] - x1) * dx + (p[1] - y1) * dy) / laenge2)) if laenge2 else 0
        if math.hypot(p[0] - x1 - s * dx, p[1] - y1 - s * dy) < abstand:
            return False
    return True


def kompass_setzen(ort, laender, land_ringe, rahmen):
    """Platz für den Kompass nach den drei Regeln oben suchen; rahmen ist der Ausschnitt (x0, y0, x1, y1)."""
    punkt = projizieren((ort[1], ort[0]))
    # Das Bundesland aus den genauen Grenzen, damit ein Ort dicht an der Grenze nicht im Nachbarland landet
    genau = {
        name: [[projizieren(p) for p in ring] for polygon in polygone for ring in polygon]
        for name, polygone in grenzen_lesen(GRENZEN).items()
    }
    land = next((name for name, ringe in genau.items() if innerhalb(punkt, ringe)), None)
    if not land:
        sys.exit(f"Der Konferenzort {ort[0]}, {ort[1]} liegt nicht in Deutschland; breite und laenge vertauscht?")

    def in_deutschland(p):
        return any(innerhalb(p, ringe) for ringe in laender.values())

    linien = [s for ringe in laender.values() for s in strecken(ringe, lambda p: innerhalb(p, land_ringe))]
    linien += strecken(land_ringe, in_deutschland)
    platz = KOMPASS + ABSTAND

    def im_land(p, abstand=ABSTAND):
        return innerhalb(p, laender[land]) and innerhalb(p, land_ringe) and frei(p, linien, KOMPASS + abstand)

    def gut_im_land(p):
        return im_land(p, ABSTAND_GUT)

    def ausserhalb(p):
        return frei(p, linien, platz) and not (innerhalb(p, land_ringe) and in_deutschland(p))

    ergebnis = {"breite": ort[0], "laenge": ort[1], "land": land, "radius": KOMPASS}
    x0, y0, x1, y1 = rahmen
    kompass = punkt if im_land(punkt) else None
    if not kompass:
        raster = [
            (x0 + platz + i * RASTER, y0 + platz + j * RASTER)
            for i in range(int((x1 - x0 - 2 * platz) / RASTER) + 1)
            for j in range(int((y1 - y0 - 2 * platz) / RASTER) + 1)
        ]
        raster.sort(key=lambda p: math.dist(p, punkt))
        # daneben: so weit weg, dass der Punkt am Ort zu sehen ist; sonst verdeckt der Kompass den Ort und steht für ihn
        daneben = [p for p in raster if math.dist(p, punkt) > platz + PUNKT]
        verdeckt = [p for p in raster if math.dist(p, punkt) < KOMPASS - PUNKT]
        kaum = [p for p in verdeckt if math.dist(p, punkt) < KOMPASS / 3]
        suche = (
            (im_land, kaum),
            (gut_im_land, daneben),
            (im_land, daneben),
            (im_land, verdeckt),
            (ausserhalb, daneben),
        )
        kompass = next((p for passt, stellen in suche for p in stellen if passt(p)), None)
        if not kompass:
            sys.exit("Für den Kompass ist auf der Karte kein Platz; KOMPASS im Skript verkleinern.")
    if math.dist(kompass, punkt) > KOMPASS:
        ergebnis["punkt"] = {"x": round(punkt[0] - x0, 1), "y": round(punkt[1] - y0, 1), "radius": PUNKT}
    return {**ergebnis, "x": round(kompass[0] - x0, 1), "y": round(kompass[1] - y0, 1)}


def pfad(ringe, x0, y0):
    """Ringe als SVG-Pfad mit relativen Koordinaten, eine Nachkommastelle."""
    teile = []
    for ring in ringe:
        ganz = [(round((x - x0) * 10), round((y - y0) * 10)) for x, y in ring]
        ganz = [p for i, p in enumerate(ganz) if i == 0 or p != ganz[i - 1]]
        zahlen = [f"{(b[0] - a[0]) / 10:g} {(b[1] - a[1]) / 10:g}" for a, b in zip(ganz, ganz[1:], strict=False)]
        teile.append(f"M{ganz[0][0] / 10:g} {ganz[0][1] / 10:g}l{' '.join(zahlen)}z".replace(" -", "-"))
    return "".join(teile)


def geojson_schreiben(pfad, objekte):
    """Objekte (Eigenschaften, Geometrietyp, Koordinaten) als GeoJSON, ein Objekt je Zeile, auf etwa 1 m gerundet."""

    def runden(k):
        return [round(k[0], 5), round(k[1], 5)] if isinstance(k[0], float) else [runden(t) for t in k]

    zeilen = [
        json.dumps(
            {"type": "Feature", "properties": e, "geometry": {"type": typ, "coordinates": runden(k)}},
            ensure_ascii=False,
            separators=(",", ":"),
        )
        for e, typ, k in objekte
    ]
    text = f'{{"type":"FeatureCollection","quelle":{json.dumps(QUELLE, ensure_ascii=False)},"features":[\n'
    text += ",\n".join(zeilen) + "\n]}\n"
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    Path(pfad).write_text(text, encoding="utf-8")
    print(f"{os.path.relpath(pfad, PROJEKT)}: {len(zeilen)} Objekte, {len(text.encode()) / 1024:.0f} KB")


def auszug_erneuern(grenzen, kueste):
    """Aus den großen Dateien nur das Nötige nach werkzeug/geodaten/ schreiben."""
    laender = grenzen_vereinfachen(grenzen_lesen(grenzen), AUSZUG_TOLERANZ)
    ringe = {land: [r for polygon in polygone for r in polygon] for land, polygone in laender.items()}
    linien = []
    ketten = kuestenketten(kueste_aus_shapefile(kueste))
    # In OSM liegt das Land links der Küstenlinie, in der Datei von osmdata.openstreetmap.de rechts. Erkennbar an den
    # Inseln: positive Fläche heißt hier im Uhrzeigersinn (y zeigt nach unten), also Land rechts; dann umdrehen.
    if sum(flaeche([projizieren(p) for p in k[:-1]]) for k in ketten if k[0] == k[-1]) > 0:
        ketten = [k[::-1] for k in ketten]
    for kette in ketten:
        projiziert = [projizieren(p) for p in kette]
        if kette[0] == kette[-1]:  # Insel: nur in Deutschland und groß genug
            if abs(flaeche(projiziert[:-1])) < MIN_FLAECHE / 5:
                continue
            if not any(innerhalb(p, r) for p in kette[:: max(1, len(kette) // 20)] for r in ringe.values()):
                continue
        in_grad = dict(zip(projiziert, kette, strict=True))
        linien.append([in_grad[p] for p in vereinfachen(projiziert, AUSZUG_TOLERANZ)])
    geojson_schreiben(
        GRENZEN,
        [
            ({"name": land}, "MultiPolygon", [[[*r, r[0]] for r in polygon] for polygon in laender[land]])
            for land in LAENDER
        ],
    )
    geojson_schreiben(KUESTE, [({}, "LineString", linie) for linie in linien])


def main():
    """Auf Wunsch die Auszüge erneuern, dann die Umrisse für die Karte schreiben."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grenzen", default="", help="Bundesländer als GeoJSON, auch .gz")
    ap.add_argument("--kueste", default="", help="coastlines-split-4326.zip")
    ap.add_argument("--toleranz", type=float, default=0.8, help="Vereinfachung der Karte in km (Vorgabe 0.8)")
    a = ap.parse_args()
    neu = [os.path.expanduser(p.strip()) for p in (a.grenzen, a.kueste) if p.strip()]
    if len(neu) == 1:
        sys.exit("Bitte GRENZEN und KUESTE zusammen angeben (Beispiel: python3 werkzeug/bildungszeit-karte.py --help).")
    for datei in neu or (GRENZEN, KUESTE):
        if not os.path.isfile(datei):
            sys.exit(f"Datei nicht gefunden: {datei}")
    if neu:
        auszug_erneuern(*neu)

    # Grenzen in km, je Land alle Ringe; ganz kleine Exklaven weglassen, die größte Fläche bleibt immer
    laender = {}
    for land, polygone in grenzen_vereinfachen(grenzen_lesen(GRENZEN), a.toleranz).items():
        ringe = [[projizieren(p) for p in ring] for polygon in polygone for ring in polygon]
        ringe.sort(key=lambda r: -abs(flaeche(r)))
        laender[land] = ringe[:1] + [r for r in ringe[1:] if abs(flaeche(r)) >= MIN_FLAECHE]

    # Landfläche: nur Inseln, die zu einem Bundesland gehören
    land_ringe = []
    for ring in landflaeche(kueste_lesen(KUESTE)):
        klein = vereinfachen([projizieren(p) for p in [*ring, ring[0]]], a.toleranz)[:-1]
        if len(klein) < 3 or abs(flaeche(klein)) < MIN_FLAECHE:
            continue
        if any(innerhalb(p, ringe) for p in klein for ringe in laender.values()):
            land_ringe.append(klein)

    if not innerhalb(projizieren((10.0, 51.0)), land_ringe):  # Punkt mitten in Deutschland
        sys.exit("Land und Meer sind vertauscht: Das Land muss links der Küstenlinie liegen.")

    # Ausschnitt: Grenzpunkte an Land und Küstenpunkte in Deutschland
    ecken = [p for ringe in laender.values() for r in ringe for p in r if innerhalb(p, land_ringe)]
    ecken += [p for r in land_ringe for p in r if any(innerhalb(p, ringe) for ringe in laender.values())]
    if not ecken:
        sys.exit("Küstenlinie und Landesgrenzen passen nicht zusammen; bitte die Daten prüfen.")
    x0, y0 = min(p[0] for p in ecken) - RAND, min(p[1] for p in ecken) - RAND
    breite, hoehe = max(p[0] for p in ecken) + RAND - x0, max(p[1] for p in ecken) + RAND - y0

    ergebnis = {
        "quelle": QUELLE,
        "breite": math.ceil(breite),
        "hoehe": math.ceil(hoehe),
        "land": pfad(land_ringe, x0, y0),
        "laender": {land: pfad(ringe, x0, y0) for land, ringe in sorted(laender.items())},
    }
    ort = ort_lesen()
    if ort:
        ergebnis["ort"] = kompass_setzen(ort, laender, land_ringe, (x0, y0, x0 + breite, y0 + hoehe))
    text = json.dumps(ergebnis, ensure_ascii=False, indent=1) + "\n"
    os.makedirs(os.path.dirname(ZIEL), exist_ok=True)
    Path(ZIEL).write_text(text, encoding="utf-8")
    print(f"{os.path.relpath(ZIEL, PROJEKT)}: 16 Bundesländer, {len(text.encode()) / 1024:.0f} KB")
    print("Weiter: make pruefen, dann ansehen unter /anmeldung/bildungszeit/")


if __name__ == "__main__":
    main()
