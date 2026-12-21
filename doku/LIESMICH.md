# Konferenz-Website: Anleitung für das Orgateam

Für alle, die Inhalte der Konferenz-Website ändern: Texte, Termine, Sponsoren, FAQ. Vorwissen ist nicht nötig; Begriffe stehen im [Glossar](#glossar).

- **Wie mache ich …?** [AUFGABEN.md](AUFGABEN.md)
- **Nachschlagen:** [REFERENZ.md](REFERENZ.md)
- **Fragen:** konferenz-orga@fossgis.de oder im Pull Request

## So ist die Website aufgebaut

Jeder Jahrgang hat einen eigenen Ordner, z. B. `2027`. Alle Pfade beziehen sich auf diesen Ordner, und alle Befehle laufen dort; `make` zeigt die Übersicht.

| Was | Wo |
|---|---|
| Texte der Seiten | `content/`, z. B. `/standort/` = `content/standort.md` |
| Datum, Preise, Fristen, Links, Menü | `data/konferenz.yaml` |
| Rahmenprogramm, Team, Hinweise | `data/rahmenprogramm.yaml`, `data/team.yaml`, `data/hinweise.yaml` |
| Sponsoren | eine Datei je Sponsor in `content/sponsor/` |
| Bilder und PDFs | `static/` |

Jede Angabe steht nur an einer Stelle. Im Text steht stattdessen ein Shortcode, z. B. `{{% wert "datum" %}}`. Die Kommentare in den Dateien erklären jedes Feld.

## So läuft eine Änderung

1. **Ändern:** kleine Texte im Browser, alles andere am eigenen Rechner.
2. **Pull Request stellen:** schlägt die Änderung auf GitHub vor.
3. **Prüfen lassen:** GitHub prüft automatisch und schreibt einen Link zur Vorschau in den Pull Request.
4. **Übernehmen:** Ist der Haken grün und passt die Vorschau, mergt jemand mit Schreibrechten.

Keine persönlichen Daten in Anleitungen, Kommentare oder Beispiele schreiben, nur Platzhalter wie „Vorname Nachname“ oder `info@beispiel.de`.

### Im Browser

1. Auf GitHub die Datei öffnen und oben rechts auf den Stift klicken.
2. Text ändern, „Commit changes …“, dann „Create a new branch … and start a pull request“ wählen.
3. „Create pull request“ klicken.

### Am eigenen Rechner (Linux)

Einmal einrichten:

```bash
sudo apt install git gh make curl python3-yaml python3-pil chromium-browser   # Debian: chromium
git config --global user.name "Vorname Nachname"
git config --global user.email "info@beispiel.de"
gh auth login
git clone https://github.com/gislars/konferenz-homepage-ng.git
cd konferenz-homepage-ng/JAHR
make hugo-installieren && hash -r
```

Jede Änderung:

```bash
git switch main && git pull
git switch -c faq-ergaenzt          # eigener Branch, Name frei
make vorschau                        # Vorschau unter http://localhost:1313/JAHR/, Ende mit Strg+C
# Datei ändern, dann in einem zweiten Terminal:
make pruefen                         # muss „0 Fehler“ melden
git add -A && git commit -m "FAQ ergänzt"
git push -u origin faq-ergaenzt      # zeigt den Link zum Pull Request
```

## Wenn etwas nicht klappt

`make pruefen` nennt Ort und Lösung, z. B.:

```
FEHLER   link          /2027/faq/: Ziel fehlt: /2027/anmeldng/
```

`FEHLER` muss behoben werden, `WARNUNG` sollte, `HINWEIS` dient zur Kontrolle.

| Problem | Lösung |
|---|---|
| falsche Hugo-Version | `make hugo-installieren`, dann `hash -r` |
| Port 1313 belegt | Es läuft schon eine Vorschau; dort Strg+C |
| Meldung zu YAML | Einrückung nur mit Leerzeichen; Text mit `:` oder `#` in Anführungszeichen |
| `git push` abgewiesen | Schreibrechte beim Orgateam erfragen |

## Glossar

| Begriff | Bedeutung |
|---|---|
| Beta-Vorschau | aktueller Stand auf GitHub Pages, mit Leiste „Beta-Entwicklung“ |
| Seitenkopf | Block zwischen den beiden `---` am Anfang einer Datei |
| Shortcode | `{{% … %}}` oder `{{< … >}}` im Text; die Website setzt dort z. B. ein Datum ein |
| Textbaustein | Text in `content/bausteine/`, der auf mehreren Seiten erscheint |
| Frist | benannter Termin unter `fristen:` in `data/konferenz.yaml` |
| Phase | `vor`, `shop`, `woche` oder `nach`; die Website wechselt sie selbst nach Datum |
| Freischalten | Seite von Hand sichtbar machen: Zeile `draft: true` löschen |
