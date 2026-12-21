"""
Zwischenspeicher für make fahrplan und make dienstleister (nicht in Git, siehe .gitignore).

Was einmal heruntergeladen wurde, liegt in zwischenspeicher/ und wird wieder verwendet, bis jemand die
Datei löscht oder mit DOWNLOAD=1 neu lädt. Stammt die Datei von einer anderen Adresse (z. B. aus dem
Vorjahr mitkopiert), wird neu geladen. Ohne Internet wird eine vorhandene Datei verwendet.
"""

import datetime
import json
import os

ORDNER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "zwischenspeicher")


def alter_text(geladen):
    """„am 10.02.2027 um 14:02 (vor 3 Tagen)“ aus einem Zeitpunkt im ISO-Format."""
    zeit = datetime.datetime.fromisoformat(geladen)
    tage = (datetime.datetime.now() - zeit).days
    vor = "heute" if tage == 0 else "gestern" if tage == 1 else f"vor {tage} Tagen"
    return f"am {zeit:%d.%m.%Y} um {zeit:%H:%M} ({vor})", tage


def holen(name, quelle, laden, download, befehl):
    """
    Daten aus dem Zwischenspeicher oder, wenn nötig, mit laden() aus dem Netz holen und ablegen.

    name: Dateiname ohne Endung; quelle: Adresse; laden: Funktion ohne Argumente, die die Daten lädt
    (darf sie schon kürzen); download: True = immer neu laden; befehl: z. B. "make fahrplan" für die Hinweise.
    """
    pfad = os.path.join(ORDNER, f"{name}.json")
    gespeichert = None
    if os.path.exists(pfad):
        with open(pfad, encoding="utf-8") as datei:
            gespeichert = json.load(datei)
        if gespeichert.get("quelle") != quelle:
            print(f"Zwischenspeicher stammt von {gespeichert.get('quelle')}, lade neu.")
            gespeichert = None
    if gespeichert and not download:
        text, tage = alter_text(gespeichert["geladen"])
        print(f"Aus dem Zwischenspeicher (zwischenspeicher/{name}.json), geladen {text}.")
        if tage >= 1:
            print("Achtung, älter als ein Tag.")
        print(f"Aktuellen Stand holen: {befehl} DOWNLOAD=1\n")
        return gespeichert["daten"]

    print(f"Lade {quelle} …")
    try:
        daten = laden()
    except Exception as fehler:
        if not gespeichert:
            raise
        text, _ = alter_text(gespeichert["geladen"])
        print(f"Nicht erreichbar ({fehler}); verwende den Zwischenspeicher, geladen {text}.\n")
        return gespeichert["daten"]
    os.makedirs(ORDNER, exist_ok=True)
    with open(pfad, "w", encoding="utf-8") as datei:
        jetzt = datetime.datetime.now().isoformat(timespec="minutes")
        json.dump({"quelle": quelle, "geladen": jetzt, "daten": daten}, datei, ensure_ascii=False)
    print(f"Abgelegt in zwischenspeicher/{name}.json (nicht in Git); bis zum Löschen oder DOWNLOAD=1 verwendet.\n")
    return daten
