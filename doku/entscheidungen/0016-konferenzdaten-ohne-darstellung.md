# 0016: Konferenzdaten beschreiben Inhalt, nicht Darstellung

- **Status:** angenommen, ergänzt durch [0053](0053-konferenzwoche-mit-datum-und-art.md) (Tage mit Datum und Art)
- **Datum:** 2026-12-18

## Kontext

Ein Review von `data/konferenz.yaml` aus Sicht eines neuen Orgateam-Mitglieds hat gezeigt: Die Struktur hing eng an der jetzigen Darstellung. Bedeutung steckte in der Reihenfolge (erstes Ticket = regulärer Preis, zweites = ermäßigt), Links waren Sprungmarken im Text (`#Kostenfrei`), Markdown wirkte nur in manchen Feldern, Tippfehler in Feldnamen blieben unbemerkt, und Wochentage und Preise standen zusätzlich fest in Vorlagen und Texten. Ein neues Jahr oder ein neues Design hätte viele versteckte Stellen berührt.

## Möglichkeiten

Nicht einzeln festgehalten; Grundlage sind die Befunde des Reviews im Kontext, jeweils umsetzen oder lassen (siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- **Bedeutung steht in Feldern, nicht in der Reihenfolge:** Tickets haben `art: regulaer` bzw. `art: ermaessigt`. Abgeleitete Angaben werden berechnet (Preisspanne „0–…“ über `vor_ort_frei_waehlbar`, Wochentext, Haupttage, Wochentag des letzten Tages).
- **Links auf Stellen der Website** über `seite:` und `anker:`, nicht als Sprungmarke im Text. Ein noch nicht veröffentlichtes Ziel erscheint als Text ohne Link ([0015](0015-veroeffentlichen-von-hand.md)).
- **Markdown einheitlich** in allen Texten der Listen `woche`, `tickets`, `leistungen`, `extras` sowie in `dank`, `veranstalter`, `jobboerse`. Keine Links in Texten, die selbst ein Link werden, und im Menü. Ohne Markdown bleiben Felder, die nicht als Text erscheinen (`beschreibung` für Suchmaschinen, `foto_alt`).
- **Keine festen Wochen- oder Preisangaben in Vorlagen und Texten;** sie kommen aus `konferenz.yaml` (`{{% wert … %}}`).
- **Jedes Feld wird geprüft:** `make pruefen` kennt für jede Liste die erlaubten Felder und meldet Tippfehler, Preise als Zahl, ungültige `art`, fehlende Seiten, Sprungmarken im Text und ein `extras.wann`, das nicht zur Konferenzwoche passt.

## Folgen

- Ein neues Design kann die Darstellung ändern (z. B. Karten statt Tabelle), ohne die Daten anzufassen, solange es bei den Spalten „vor Ort“ und „online“ bleibt.
- Noch an die Darstellung gekoppelt und **erst mit dem Redesign** zu ändern, damit die Daten nicht zweimal umgebaut werden:
  - `woche` hängt an der Reihenfolge (kein Datum je Tag; ein freier Tag in der Mitte ist nicht ausdrückbar), `haupt` ist ein Ja/Nein statt einer Art des Tages.
  - `tickets` und `leistungen` folgen dem Zwei-Spalten-Modell (`vor_ort` / `online`); Leistungen je Ticket oder eine dritte Teilnahmeart verlangen eine neue Struktur.
