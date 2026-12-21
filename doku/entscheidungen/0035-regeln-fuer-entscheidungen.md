# 0035: Regeln für Status, Änderungen und Umfang der Entscheidungen

- **Status:** angenommen
- **Datum:** 2026-12-19
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0001](0001-entscheidungen-als-adr.md)

## Kontext

[0001](0001-entscheidungen-als-adr.md) legt fest, dass angenommene Entscheidungen nicht umgeschrieben, sondern abgelöst werden. Eine unabhängige Prüfung aller Entscheidungen am 2026-12-19 fand Lücken in dieser Regel:

- Die Vorlage kannte nur „abgelöst durch“ als Ganzes. Tatsächlich werden Entscheidungen oft nur **ergänzt** (0006 durch 0023) oder nur in einzelnen Punkten geändert; das war nicht geregelt und wurde nicht immer auf beiden Seiten vermerkt.
- Neue Festlegungen landeten als „Nachtrag“ in angenommenen Dateien (0029), statt als neue Entscheidung.
- Manche Dateien fassen mehrere unabhängige Entscheidungen zusammen (0019, 0021, 0025). Will man später nur einen Punkt ändern, lässt sich das kaum sauber ablösen.
- Konkrete Pixelwerte und Farben in Entscheidungen veralten mit jedem Designschritt und erzwingen formal neue Entscheidungen.
- Verweise auf umbenannte Dateien mussten in angenommenen Entscheidungen nachgezogen werden; ob das erlaubt ist, war offen.
- Wer entschieden hat, stand nirgends; einzelne Dateien sprachen von „Vorgabe des Nutzers“.
- Nummern werden auf verschiedenen Branches vergeben; ohne Hinweis entstehen scheinbare Lücken in der Übersicht.
- 0001 verlangt für offene technische Entscheidungen den Status „vorgeschlagen“; tatsächlich stehen offene Punkte des Redesigns in `doku/redesign.md` (abgeschlossen, im Git-Verlauf).

Worauf es ankommt: Die Regeln müssen ohne Werkzeug und ohne Vorwissen anwendbar sein, und die Geschichte einer Entscheidung soll nachvollziehbar bleiben (vgl. Nygard, MADR).

## Möglichkeiten

1. **So lassen:** keine Arbeit, aber die Lücken bleiben und wachsen.
2. **Ein Werkzeug wie adr-tools oder ein vollständiges MADR-Schema übernehmen:** sauber, aber zusätzliche Felder und Werkzeuge, die das Orgateam nicht braucht (wie schon in 0001 abgewogen).
3. **Die bestehende Vorlage um wenige Felder und Regeln erweitern.**

## Entscheidung

Möglichkeit 3.

- **Status** kennt zusätzlich „ergänzt durch NNNN“ (die alte Entscheidung gilt weiter, die neue fügt etwas hinzu) und „teilweise abgelöst durch NNNN (Punkt …)“. Die neue Entscheidung nennt die alte in der Zeile **„Ergänzt / löst ab“**. Beide Seiten werden immer vermerkt, auch in der Übersicht.
- **Was an einer angenommenen Entscheidung geändert werden darf:** nur die Statuszeile und redaktionelle Korrekturen, die nichts an der Entscheidung ändern: Links und Pfade nach Umbenennungen, Tippfehler, neutrale Umformulierungen, die Kopfzeilen „Entschieden von“, „Ergänzt / löst ab“ und „Überprüfen bei“, ein Hinweis, dass Möglichkeiten oder Begründung nicht festgehalten sind. Alles andere ist eine neue Entscheidung.
- **Keine Nachträge** mit neuen Festlegungen. Bestehende Nachträge werden als eigene Entscheidung ausgelagert.
- **Eine Entscheidung je Datei.** Ergebnisse eines Reviews werden mehrere kleine Entscheidungen, keine Sammeldatei. Bestehende Sammeldateien bleiben; wird ein einzelner Punkt geändert, gilt „teilweise abgelöst (Punkt …)“.
- **Prinzip statt Maß:** Pixelwerte, Farben und ähnliche Designwerte stehen im Code (`assets/css/site.css`); die Entscheidung nennt das Prinzip (z. B. „Platin größer als Gold“). In älteren Entscheidungen genannte Werte beschreiben den Stand bei der Annahme.
- **Entschieden von:** eine Rolle, nie ein Name ([0010](0010-keine-personendaten-in-doku-und-code.md)), in der Regel „Orgateam“.
- **Überprüfen bei:** ausdrücklich vorläufige Entscheidungen nennen den Anlass, zu dem sie neu angesehen werden (z. B. „Redesign 2028“).
- **Möglichkeiten** sind Pflicht für neue Entscheidungen. Bei nachgetragenen Entscheidungen steht dort, dass sie nicht festgehalten sind.
- **Nummern auf anderen Branches:** Wird eine Nummer auf einem anderen Branch vergeben, steht sie in der Übersicht als „reserviert (Branch …)“, bis sie angenommen oder verworfen ist.
- **Offene Punkte:** Was erst mit dem Redesign entschieden wird, bleibt in `doku/redesign.md` (abgeschlossen, im Git-Verlauf). Eine Entscheidung mit Status „vorgeschlagen“ entsteht, sobald ein Punkt konkret zur Entscheidung ansteht. Das präzisiert die letzte Folge von [0001](0001-entscheidungen-als-adr.md).

## Folgen

- Vorlage `0000-vorlage.md` und `README.md` sind angepasst.
- Ältere Entscheidungen haben einen nachgetragenen Hinweis zu fehlenden Möglichkeiten und ergänzte Statuszeilen.
- Der Nachtrag in 0029 steht jetzt als [0036](0036-kein-ticketknopf-in-der-handy-kopfzeile.md).
- Nachteil: Eine Änderung kostet eine eigene kleine Datei, auch wenn sie nur einen Satz betrifft. Dafür bleibt nachvollziehbar, was wann galt.
