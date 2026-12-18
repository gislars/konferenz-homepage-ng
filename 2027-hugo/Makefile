# Befehle für die Konferenz-Website. Aufruf im Jahrgangsordner (z. B. 2027-hugo): make pruefen
.PHONY: hilfe vorschau pruefen pruefen-schnell bilder sponsor fahrplan fahrplan-ansehen bauen hugo-version hugo-installieren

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

pruefen:          ## alle Prüfungen: Regeln, Links, Handy, Kontrast, Barrierefreiheit
	python3 werkzeug/pruefen.py

pruefen-schnell:  ## Prüfungen ohne Browser (Handy und Kontrast fehlen)
	python3 werkzeug/pruefen.py --schnell

bilder:           ## Bilder in static/ auf die Bildregeln bringen (verkleinern, umbenennen)
	python3 werkzeug/bild.py static

sponsor:          ## neue Sponsorendatei mit allen Feldern anlegen: make sponsor NAME=beispiel
	@test -n "$(NAME)" || { echo "Bitte den Namen angeben, z. B.: make sponsor NAME=beispiel"; exit 1; }
	@test ! -e content/sponsor/$(NAME).md || { echo "content/sponsor/$(NAME).md gibt es schon"; exit 1; }
	hugo new content --kind sponsor sponsor/$(NAME).md
	@echo "Jetzt content/sponsor/$(NAME).md ausfüllen, dann: make pruefen"

fahrplan:         ## Fahrplan aus pretalx holen, Vorträge von Sponsoren vorschlagen (aktiv: false)
	python3 werkzeug/fahrplan.py

fahrplan-ansehen: ## wie fahrplan, zeigt die Vorschläge nur an und ändert nichts
	python3 werkzeug/fahrplan.py --ansehen

bauen: hugo-version ## fertige Seite nach public/ bauen
	hugo --minify --noBuildLock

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
