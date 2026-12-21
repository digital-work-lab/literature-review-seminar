QUARTO ?= quarto
PYTHON ?= python3
DOCKER_IMAGE ?= literature-review-seminar-decktape
# Number of slide decks exported to PDF at the same time
PDF_JOBS ?= 4

SITE_DIR := _site
PDF_HTML_DIR := _pdf-tmp
PDF_DIR := .build/pdf
PDF_HTML_STAMP := .build/pdf-html.stamp
DECKTAPE_STAMP := .build/decktape-image.stamp

SLIDES_QMD := $(wildcard slides/*.qmd)
SLIDES_PDF := $(patsubst slides/%.qmd,$(PDF_DIR)/%.pdf,$(SLIDES_QMD))
SLIDES_DEPS := _quarto.yml _quarto-pdf.yml course.yml slides/_metadata.yml scripts/decktape.sh \
	$(wildcard assets/*.css assets/*.scss assets/*.html)

# Do not keep incomplete PDFs when a step fails
.DELETE_ON_ERROR:

.PHONY: help all site pdfs test clean

help:
	@echo "Targets: all (site and slide PDFs), site, pdfs, test, clean"

# Website, slides, and slide PDFs.
# Rendering the site empties $(SITE_DIR), so the PDFs are added afterwards.
all:
	$(MAKE) site
	$(MAKE) --jobs=$(PDF_JOBS) pdfs
	cp $(SLIDES_PDF) $(SITE_DIR)/slides/
	mkdir -p $(SITE_DIR)/output
	@# Former URLs of the Marp PDFs
	cp $(SLIDES_PDF) $(SITE_DIR)/output/

site:
	$(QUARTO) render

# Slide PDFs (require Docker)
pdfs: $(SLIDES_PDF)

# All decks are rendered once; only the export to PDF runs in parallel.
$(PDF_HTML_STAMP): $(SLIDES_QMD) $(SLIDES_DEPS)
	$(QUARTO) render slides --profile pdf --output-dir "$(abspath $(PDF_HTML_DIR))"
	@mkdir -p "$(dir $@)"
	@touch "$@"

$(DECKTAPE_STAMP): Dockerfile
	docker build --tag $(DOCKER_IMAGE) .
	@mkdir -p "$(dir $@)"
	@touch "$@"

$(PDF_DIR)/%.pdf: slides/%.qmd $(SLIDES_DEPS) | $(PDF_HTML_STAMP) $(DECKTAPE_STAMP)
	@# Created here because Docker would create it as root
	@mkdir -p "$(dir $@)"
	docker run --rm \
	  --env HOST_UID="$$(id -u)" \
	  --env HOST_GID="$$(id -g)" \
	  --volume "$(CURDIR):/work" \
	  --workdir /work \
	  $(DOCKER_IMAGE) \
	  ./scripts/decktape.sh "$(PDF_HTML_DIR)/slides/$*.html" "$@"

test:
	$(PYTHON) -m unittest discover -s tests

clean:
	rm -rf $(SITE_DIR) $(PDF_HTML_DIR) .build .quarto
