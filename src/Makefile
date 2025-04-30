PYTHON = python3
PIP = pip3
VENV_PATH = venv/bin/activate

# Phony cíle (neodpovídají skutečným souborům)
.PHONY: all install test doc clean run pack help

# Výchozí cíl
all: install test doc

# Instalace závislostí
install:
	$(PIP) install -r requirements.txt

# Spuštění testů
test:
	$(PYTHON) -m pytest tests/

# Generování dokumentace pomocí Sphinx nebo Doxygen
doc:
	doxygen Doxyfile

# Vyčištění nepotřebných souborů
clean:
	find . -name '__pycache__' -exec rm -rf {} +
	find . -name '*.pyc' -exec rm -f {} +
	rm -rf build dist *.egg-info
	rm -rf *.o program docs/

# Spuštění programu
run:
	$(PYTHON) gui.py

# Spustenie profilingu
stddev:
	$(PYTHON) stddev.py < data.txt

# Zabalení projektu do archivu
pack:
	tar czf project.tar.gz .

# Nápověda k dostupným příkazům
help:
	@echo "Dostupné příkazy:"
	@echo "  make all    - Instalace, testy a dokumentace"
	@echo "  make install - Instalace závislostí"
	@echo "  make test   - Spuštění testů"
	@echo "  make doc    - Generování dokumentace"
	@echo "  make clean  - Vyčištění nepotřebných souborů"
	@echo "  make run    - Spuštění programu"
	@echo "  make pack   - Zabalení projektu do archivu"
