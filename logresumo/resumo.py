import re
from collections import Counter


def normalizar(mensagem):
    return re.sub(r"\d+", "#", mensagem)


def resumir(registros, invalidas=0, topo=5):
    por_nivel = Counter(r.nivel for r in registros)
    erros = [r for r in registros if r.nivel == "ERROR"]
    mais_comuns = Counter(normalizar(r.mensagem) for r in erros).most_common(topo)
    por_hora = Counter(r.momento.strftime("%Y-%m-%d %H:00") for r in erros)
    por_origem = Counter(r.origem for r in erros).most_common(topo)
    return {
        "total": len(registros),
        "invalidas": invalidas,
        "por_nivel": dict(por_nivel),
        "erros_mais_comuns": mais_comuns,
        "erros_por_origem": por_origem,
        "erros_por_hora": dict(sorted(por_hora.items())),
    }


def formatar(resumo):
    linhas = [
        "Linhas lidas " + str(resumo["total"]),
        "Linhas ignoradas " + str(resumo["invalidas"]),
        "Por nivel",
    ]
    for nivel in ("ERROR", "WARN", "INFO", "DEBUG"):
        if nivel in resumo["por_nivel"]:
            linhas.append("  " + nivel + " " + str(resumo["por_nivel"][nivel]))
    linhas.append("Erros mais comuns")
    for mensagem, quantidade in resumo["erros_mais_comuns"]:
        linhas.append("  " + str(quantidade) + "x " + mensagem)
    linhas.append("Erros por origem")
    for origem, quantidade in resumo["erros_por_origem"]:
        linhas.append("  " + origem + " " + str(quantidade))
    linhas.append("Erros por hora")
    for hora, quantidade in resumo["erros_por_hora"].items():
        linhas.append("  " + hora + " " + str(quantidade))
    return "\n".join(linhas)
