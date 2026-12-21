PYTHON ?= python3
ZIP ?= $(HOME)/Downloads/update.zip
export ZIP
.PHONY: next zip apply finish preview site downloads books
next zip apply finish:
	@clear
	@$(PYTHON) tools/round.py $@
preview:
	hugo server --disableFastRender -p 8888
# Build the publication files using the existing production pipeline.
books:
	$(MAKE) -C build

# Copy only the two public editions; never copy build intermediates.
# Override source paths if the local build uses different output names.
EPUB_FILE ?=
PRINT_PDF ?=
downloads:
	$(PYTHON) tools/publish_downloads.py "$(EPUB_FILE)" "$(PRINT_PDF)"

site: downloads
	hugo
