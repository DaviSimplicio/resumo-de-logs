import argparse
import sys

from logresumo.parser import ler_arquivo
from logresumo.resumo import formatar, resumir


def principal(argumentos=None):
    analisador = argparse.ArgumentParser(prog="logresumo")
    analisador.add_argument("arquivo")
    analisador.add_argument("--topo", type=int, default=5)
    opcoes = analisador.parse_args(argumentos)
    try:
        registros, invalidas = ler_arquivo(opcoes.arquivo)
    except OSError as erro:
        print("Nao foi possivel ler o arquivo " + str(erro), file=sys.stderr)
        return 2
    print(formatar(resumir(registros, invalidas, opcoes.topo)))
    return 0


if __name__ == "__main__":
    sys.exit(principal())
