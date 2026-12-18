# 0017: Aufklappbare Einträge per Shortcode `frage`

- **Status:** angenommen
- **Datum:** 2026-12-18

## Kontext

Auf der Helfen-Seite sind die Aufgaben aufklappbare Einträge mit Suche. Bisher entstanden sie aus Listenpunkten der Form `- **Titel**\` mit der Antwort darunter: Nach dem Bau suchte ein regulärer Ausdruck im fertigen HTML nach `<li><strong>…</strong> … </li>`. Ein regulärer Ausdruck kann verschachtelte Listen nicht auseinanderhalten. Enthielt eine Antwort eine eigene Liste, endete sie zu früh, und die Liste dahinter geriet durcheinander (Einträge mit Aufzählungspunkt außerhalb der Fragenliste). Außerdem wurden auf jeder dieser Seiten alle fett beginnenden Listenpunkte umgewandelt, auch solche, die keine Fragen sind, etwa eine Liste von Bundesländern. Hugo bietet für Listenpunkte keinen Render-Hook, mit dem sich das beim Umwandeln sauber lösen ließe.

## Möglichkeiten

1. **Listenpunkte wie bisher, Listen in Antworten verbieten:** gewohnte Schreibweise, aber keine Aufzählungen in Antworten, und die Umwandlung bleibt unsichtbare Magie.
2. **Definitionsliste (`Titel` / `: Antwort`):** kommt ohne Shortcode aus, Listen gehen; der Doppelpunkt am Zeilenanfang ist ungewohnt, und Einrückungsfehler fallen leicht durch.
3. **Shortcode `{{< frage "Titel" >}} … {{< /frage >}}`:** Hugo kennt Anfang und Ende genau, in der Antwort geht jedes Markdown; etwas mehr zu tippen, aber gleiche Form wie `entwurf` und `phase`.

## Entscheidung

Aufklappbare Einträge außerhalb der FAQ werden mit dem Shortcode `frage` geschrieben (Möglichkeit 3). Die Umwandlung von Listenpunkten entfällt; ein fett beginnender Listenpunkt bleibt ein normaler Listenpunkt. Die FAQ bleibt bei `##` Themenbereich und `###` Frage, weil dort Überschriften die Grenzen sauber festlegen.

## Folgen

- Shortcode in `layouts/shortcodes/frage.html`; die Adresse entsteht aus dem Titel, eine eigene geht als zweite Angabe.
- Suche und „Alle aufklappen“ (`layouts/partials/fragen-suche.html`) arbeiten mit jedem Element der Klasse `frage-eintrag`.
- `make pruefen` (Regel `fragen`) meldet ein fehlendes `{{< /frage >}}`, einen leeren Titel und doppelte Adressen auf einer Seite.
- Anleitung in der LIESMICH unter „Aufklappbare Einträge“.
