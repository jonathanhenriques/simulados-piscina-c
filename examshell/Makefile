# Atalho para a versão Linux do simulador.
LINUX_DIR ?= ../../simulado-piscina-c

.PHONY: all help test re gradejustinstall grade clean fclean

all:
	@"$(LINUX_DIR)/exameshell"

help:
	@"$(LINUX_DIR)/exameshell" --help

test:
	@$(MAKE) -C "$(LINUX_DIR)" test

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
