---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"  # vollständiger Name, z. B. "Beispiel GmbH"
name: ""  # kurzer Name unter dem Logo; leer = title
stufe: ""  # Platin, Gold, Silber, Bronze, Medienpartner, Veranstalter oder Kooperation
logo: ""  # Pfad unter static/, z. B. "img/s/beispiel-gmbh.png" (make sponsor … LOGO=… trägt es selbst ein; Logo tauschen: make logo KURZ=… LOGO=…)
weight: 0  # freiwillig: Reihenfolge innerhalb der Stufe (10, 20, 30 …), kleinere Zahl weiter vorn; 0 oder leer = hinter denen mit Zahl, nach Namen
nav: sponsoren
kurz: ""  # ein Satz, der groß unter dem Namen steht
website: ""  # z. B. "https://www.beispiel.de/"
links:  # weitere Adressen des Sponsors; keine? dann "" stehen lassen
- text: ""
  url: ""
email: ""  # keine? dann "" stehen lassen
telefon: ""  # keine? dann "" stehen lassen
adresse:  # eine Zeile je Adresszeile; keine? dann "" stehen lassen
- ""
social:  # Social-Media-Kanäle (z. B. Mastodon, LinkedIn); keine? dann "" stehen lassen
- name: ""
  url: ""
stand: ""  # Standnummer in der Firmenausstellung, z. B. "12"
jobs:  # Stellenangebote vom Sponsor; für jede weitere Stelle die zwei Zeilen kopieren
- titel: ""
  url: ""
vortraege: []  # pretalx-Codes; make fahrplan schlägt vor, aktiv: true zeigt den Vortrag. Mit „# make fahrplan“
               # hält es den Eintrag aktuell; von Hand ändern: Kennzeichen löschen, zurück: wieder anfügen
dienstleister:  # Dienstleisterverzeichnis des FOSSGIS e.V.; aktiv: true zeigt das Open-Source-Engagement. Mit
                # „# make dienstleister“ hält es make dienstleister aktuell; von Hand ändern: Kennzeichen löschen
  name: ""  # make dienstleister schlägt vor
  aktiv: false
---

Beschreibung des Unternehmens in Markdown.
