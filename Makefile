PYTHON ?= python3
ZIP ?= $(HOME)/Downloads/update.zip
export ZIP
.PHONY: next zip apply finish preview site
next zip apply finish:
	@clear
	@$(PYTHON) tools/round.py $@
preview:
	hugo server --disableFastRender -p 8888
site:
	hugo
