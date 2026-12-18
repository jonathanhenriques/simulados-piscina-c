"""Encaminha o comando antigo para o simulador Linux atual."""
import os
import sys
from pathlib import Path


def main():
    launcher = Path(__file__).resolve().parents[3] / "simulado-piscina-c" / "exameshell"
    try:
        os.execv(launcher, [str(launcher), *sys.argv[1:]])
    except FileNotFoundError:
        raise SystemExit(f"Simulador Linux não encontrado em {launcher}.") from None


if __name__ == "__main__":
    main()
