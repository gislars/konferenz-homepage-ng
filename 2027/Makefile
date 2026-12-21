# Befehle für die Konferenz-Website. Aufruf im Jahrgangsordner (z. B. 2027): make pruefen
.PHONY: hilfe vorschau vorschau-entwuerfe pruefen bilder sponsor bildungszeit team logo finden fahrplan fahrplan-ansehen dienstleister dienstleister-ansehen pretalx-text pretalx-abgleich bauen hugo-version hugo-installieren code-pruefen code-formatieren

# Pfad des Jahrgangs aus hugo.toml, z. B. /2027/
PFAD := $(shell sed -nE 's|^baseURL = "https?://[^/]+(/[^"]*)"|\1|p' hugo.toml)

# Das Projekt braucht genau die Hugo-Version aus .hugo-version
HUGO_SOLL := $(shell cat .hugo-version)
HUGO_IST := $(shell hugo version 2>/dev/null | sed -nE 's/^hugo v([0-9.]+).*/\1/p')
HUGO_LADEN := $(HOME)/.cache/hugo-laden

hilfe:            ## diese Übersicht
	@grep -E '^[a-z-]+:.*## ' Makefile | sed -E 's/:[^#]*## /\t/'

vorschau: hugo-version ## Vorschau unter http://localhost:1313/<jahr>/, aktualisiert sich beim Speichern
	hugo server --baseURL http://localhost:1313$(PFAD) --appendPort=false --noBuildLock

vorschau-entwuerfe: hugo-version ## wie vorschau, zeigt auch Verborgenes (draft: true, {{< entwurf >}}) mit Markierung
	hugo server --buildDrafts --environment entwuerfe --baseURL http://localhost:1313$(PFAD) --appendPort=false --noBuildLock

pruefen:          ## alle Prüfungen: Regeln, Links, Handy, Kontrast, Barrierefreiheit
	python3 werkzeug/pruefen.py

bilder:           ## Bilder in static/ auf die Bildregeln bringen (verkleinern, umbenennen)
	python3 werkzeug/bild.py static

sponsor:          ## neue Sponsorendatei anlegen, auf Wunsch mit Logo: make sponsor NAME="Beispiel GmbH" LOGO=~/Downloads/logo.png
	@python3 werkzeug/sponsor.py '$(subst ','\'',$(NAME))' --logo '$(subst ','\'',$(LOGO))' --kurz '$(subst ','\'',$(KURZ))'

bildungszeit:     ## Stand der Bildungszeit eintragen: make bildungszeit LAND=Thüringen BESCHEID=~/Downloads/bescheid.pdf (oder STATUS=abgelehnt)
	@python3 werkzeug/bildungszeit.py '$(subst ','\'',$(LAND))' --bescheid '$(subst ','\'',$(BESCHEID))' $(if $(STATUS),--status '$(STATUS)')

team:             ## Person ins Team eintragen, mit Foto: make team NAME="Vorname Nachname" ROLLE="LOC" FOTO=~/Downloads/foto.jpg
	@python3 werkzeug/team.py '$(subst ','\'',$(NAME))' --rolle '$(subst ','\'',$(ROLLE))' --foto '$(subst ','\'',$(FOTO))' --link '$(subst ','\'',$(LINK))'

logo:             ## Logo eines Sponsors tauschen: make logo KURZ=beispiel-gmbh LOGO=~/Downloads/logo-neu.png
	@python3 werkzeug/logo.py '$(subst ','\'',$(KURZ))' --logo '$(subst ','\'',$(LOGO))'

finden:           ## Datei zu einem Text der Website finden: make finden TEXT="ein paar Wörter"
	@python3 werkzeug/finden.py '$(subst ','\'',$(TEXT))'

fahrplan:         ## Vorträge von Sponsoren aus pretalx vorschlagen (aktiv: false) und aktuell halten; neu laden: DOWNLOAD=1
	python3 werkzeug/fahrplan.py $(if $(DOWNLOAD),--download)

fahrplan-ansehen: ## wie fahrplan, zeigt die Vorschläge nur an und ändert nichts
	python3 werkzeug/fahrplan.py --ansehen $(if $(DOWNLOAD),--download)

dienstleister:    ## Open-Source-Engagement aus dem Dienstleisterverzeichnis vorschlagen und aktuell halten; neu laden: DOWNLOAD=1
	python3 werkzeug/dienstleister.py $(if $(DOWNLOAD),--download)

dienstleister-ansehen: ## wie dienstleister, zeigt die Vorschläge nur an und ändert nichts
	python3 werkzeug/dienstleister.py --ansehen $(if $(DOWNLOAD),--download)

pretalx-text:     ## CfP-Text für pretalx aus der Website erzeugen (pretalx-cfp.md), dann in pretalx einfügen
	python3 werkzeug/pretalx_text.py

pretalx-abgleich: ## CfP-Text und Einreichungsarten in pretalx mit der Website vergleichen (braucht Internet)
	python3 werkzeug/pruefen.py --pretalx

# Im Git-Klon bekommt jede Seite das Datum ihres letzten Commits (lastmod in der Sitemap); ohne Git (z. B. ZIP) fehlt es nur.
GITINFO := $(if $(shell git rev-parse --is-inside-work-tree 2>/dev/null),--enableGitInfo)

bauen: hugo-version ## fertige Seite nach public/ bauen (alte Dateien dort werden entfernt)
	hugo --minify --noBuildLock --cleanDestinationDir --environment production $(GITINFO)

hugo-version:     ## prüfen, ob die richtige Hugo-Version installiert ist
	@if [ "$(HUGO_IST)" != "$(HUGO_SOLL)" ]; then \
		echo "Gefunden: Hugo $(or $(HUGO_IST),keins) unter $$(command -v hugo). Das Projekt braucht Hugo $(HUGO_SOLL)."; \
		echo "Installieren: make hugo-installieren"; \
		echo "Schon installiert? Im offenen Terminal 'hash -r' eingeben oder ein neues Terminal öffnen."; \
		exit 1; \
	fi

hugo-installieren: ## Hugo aus .hugo-version nach ~/.local/bin laden (offizielles Release, mit Prüfsumme)
	@set -e; V=$(HUGO_SOLL); U=https://github.com/gohugoio/hugo/releases/download/v$$V; \
	mkdir -p $(HUGO_LADEN) $(HOME)/.local/bin; cd $(HUGO_LADEN); \
	curl -sSfLO $$U/hugo_extended_$${V}_linux-amd64.tar.gz; \
	curl -sSfLO $$U/hugo_$${V}_checksums.txt; \
	grep " hugo_extended_$${V}_linux-amd64.tar.gz$$" hugo_$${V}_checksums.txt | sha256sum -c; \
	tar -xzf hugo_extended_$${V}_linux-amd64.tar.gz -C $(HOME)/.local/bin hugo; \
	$(HOME)/.local/bin/hugo version; \
	echo "Fertig. Im offenen Terminal einmal 'hash -r' eingeben (oder ein neues Terminal öffnen)."

# Nur für die Entwicklung (CONTRIBUTING.md), daher ohne „##“ und nicht in der Übersicht.
# Werkzeuge und Versionen stehen in ../pyproject.toml; fehlen sie, gibt es nur einen Hinweis (kein Fehler).
code-pruefen:     # Python-Skripte (ruff) und GitHub-Workflows (actionlint, zizmor) prüfen
	@python3 werkzeug/code_pruefen.py

code-formatieren: # Python-Skripte mit ruff ordnen und alles automatisch Behebbare beheben
	@python3 werkzeug/code_pruefen.py --formatieren
