# 0011: Feste Hugo-Version pro Jahrgang

- **Status:** angenommen
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Hugo hat keine Langzeitversion; neue Versionen ändern gelegentlich Verhalten oder entfernen Funktionen. Lokal und auf GitHub soll dasselbe Ergebnis entstehen.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- Jeder Jahrgang legt die zu Beginn aktuelle Hugo-Version in `.hugo-version` fest. GitHub installiert genau diese; `make vorschau` und `make bauen` brechen mit Erklärung ab, wenn lokal eine andere läuft.
- Während des Jahres wird nur bei Bedarf aktualisiert, als eigener Pull Request.

## Folgen

`make hugo-installieren` lädt die passende Version mit Prüfsumme nach `~/.local/bin`, ohne das System-Paket zu ändern.
