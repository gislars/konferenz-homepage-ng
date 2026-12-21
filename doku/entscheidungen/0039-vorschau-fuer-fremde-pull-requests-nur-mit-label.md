# 0039: Vorschau für Pull Requests von außen erst nach Label

- **Status:** angenommen
- **Datum:** 2026-12-18, nachgetragen am 2026-12-19
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0012](0012-oeffentliche-beta-vorschau.md)

## Kontext

Die Vorschau ([0012](0012-oeffentliche-beta-vorschau.md)) wird von einem Workflow mit Schreibrechten in den Branch `gh-pages` veröffentlicht und als Kommentar im Pull Request verlinkt. Pull Requests kann jeder öffnen, auch ohne Mitgliedschaft im Repository. Eine automatische Vorschau für alle würde fremde Inhalte unter der Adresse des Projekts veröffentlichen.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung). Erkennbare Alternativen: Vorschau für alle Pull Requests, oder gar keine Vorschau für Pull Requests von außen.

## Entscheidung

- Vorschauen gibt es automatisch für Mitglieder und Mitarbeitende des Repositorys.
- Bei Pull Requests von anderen erst, wenn ein Mitglied das Label `vorschau` setzt.
- Der veröffentlichende Workflow führt keinen Code aus dem Pull Request aus, er kopiert nur die fertig gebauten Dateien.

## Folgen

- Umsetzung: `.github/workflows/website-vorschau.yml` (Prüfung von Rolle und Label), `website-hugo.yml` startet auch beim Setzen eines Labels neu.
- Beschrieben in `doku/LIESMICH.md`, „So läuft eine Änderung“.
- Nachteil: Wer von außen beiträgt, wartet auf ein Mitglied, bevor es eine Vorschau gibt.
