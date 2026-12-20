PYTHON ?= python3
.DEFAULT_GOAL := all
.PHONY: all paperback screen epub clean
all: paperback screen epub
# Both PDFs share a generated source and assets. Avoid parallel writers.
.NOTPARALLEL:
paperback screen epub:
	$(PYTHON) merge.py $@
clean:
	rm -rf out
