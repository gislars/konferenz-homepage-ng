"""
Die Prüfungen von make pruefen, nach Bereichen. Aufgerufen werden sie aus werkzeug/pruefen.py.

basis.py      Projektordner, Regeln an einer Stelle (Dateinamen, Handygrößen, Kontrast, erlaubte fremde Dienste),
              Funde sammeln (fund) und ausgeben, Hilfen wie zeile() für „Datei:Zeile“, kopfdaten() und inhaltspfade()
inhalte.py    Texte in content/ und site.css: doppelte Felder, Entwürfe, Überschriften, Freischaltung,
              Einbettungen, Fragen, E-Mail-Adressen, persönliche Daten in Doku und Code, Schriftbild im CSS
daten.py      Dateinamen, Seitenköpfe, Menü und data/ (Team, Formate, Rahmenprogramm, Hinweise, Bildungszeit);
              ruft für data/konferenz.yaml die Prüfungen in konferenz.py auf
konferenz.py  data/konferenz.yaml: Felder nach konferenz.schema.json, Sponsorenanzeige, Fristen, Woche, Listen
sponsoren.py  Sponsorenseiten in content/sponsor/
seiten.py     Website mit Hugo bauen, dann die fertigen Seiten: Links, Anker, Bilder, HTML, Kalender, Testmodus
browser.py    Messungen in Chromium (fehlen mit --schnell): Handy-Ansicht, Kontrast, Tippziele, Schriftbild
pretalx.py    Abgleich mit pretalx (nur --pretalx, braucht Internet)

Neue Prüfung: als Funktion pruefe_… in das passende Modul, Funde mit fund(stufe, ort, regel, text) melden und
die Funktion in main() von pruefen.py aufrufen. Was mehrere Module brauchen, gehört nach basis.py.
"""
