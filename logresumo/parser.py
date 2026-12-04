import re
from collections import namedtuple
from datetime import datetime

Registro = namedtuple("Registro", "momento nivel origem mensagem")

PADRAO = re.compile(
    r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (DEBUG|INFO|WARN|ERROR) (\S+) (.+)$"
)


def ler_linha(texto):
    achou = PADRAO.match(texto.strip())
    if not achou:
        return None
    try:
        momento = datetime.strptime(achou.group(1), "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None
    return Registro(momento, achou.group(2), achou.group(3), achou.group(4))


def ler_arquivo(caminho):
    registros = []
    invalidas = 0
    with open(caminho, encoding="utf-8") as arquivo:
        for texto in arquivo:
            if not texto.strip():
                continue
            registro = ler_linha(texto)
            if registro is None:
                invalidas += 1
            else:
                registros.append(registro)
    return registros, invalidas
