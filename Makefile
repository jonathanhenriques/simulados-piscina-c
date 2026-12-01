PYTHON ?= python3

.PHONY: all help test catalogo

all:
	@$(PYTHON) -B -m piscina

help:
	@$(PYTHON) -B -m piscina --help

test:
	@$(PYTHON) -B -m piscina.controle --check
	@$(PYTHON) -B -m unittest discover -s tests -v

catalogo:
	@$(PYTHON) -B -m piscina.controle
