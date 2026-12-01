# Adaptado para iniciar o simulado em português no Linux.
PYTHON ?= python3

.PHONY: all help test re gradejustinstall grade clean fclean

all:
	@$(PYTHON) -B -m piscina

help:
	@$(PYTHON) -B -m piscina --help

test:
	@$(PYTHON) -B -m unittest discover -s tests -v

re: fclean all

# Alvos de compilação do motor original para quem mantém o histórico do projeto.
gradejustinstall:
	@bash .system/launch.sh gradejustinstall

grade: clean
	@bash .system/launch.sh grade

clean:
	@rm -f .system/*.o
	@rm -rf .system/a.out.dSYM

fclean: clean
	@rm -f .system/a.out .system/readline_ok .system/.devmake.err
