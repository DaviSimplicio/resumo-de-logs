from logresumo.parser import ler_linha
from logresumo.resumo import formatar, normalizar, resumir


def registros(*linhas):
    return [ler_linha(linha) for linha in linhas]


def test_normalizar_troca_numeros():
    assert normalizar("Produto 77 sem saldo") == "Produto # sem saldo"


def test_agrupa_erros_parecidos_e_conta_por_nivel():
    dados = registros(
        "2026-12-01 10:00:00 ERROR estoque Produto 77 sem saldo",
        "2026-12-01 10:30:00 ERROR estoque Produto 91 sem saldo",
        "2026-12-01 11:00:00 ERROR pagamento Timeout",
        "2026-12-01 11:05:00 INFO api ok",
    )
    resumo = resumir(dados)
    assert resumo["por_nivel"] == {"ERROR": 3, "INFO": 1}
    assert resumo["erros_mais_comuns"][0] == ("Produto # sem saldo", 2)
    assert resumo["erros_por_origem"][0] == ("estoque", 2)
    assert resumo["erros_por_hora"] == {"2026-12-01 10:00": 2, "2026-12-01 11:00": 1}


def test_topo_limita_a_lista():
    dados = registros(
        "2026-12-01 10:00:00 ERROR a erro um",
        "2026-12-01 10:00:01 ERROR b erro dois",
        "2026-12-01 10:00:02 ERROR c erro tres",
    )
    assert len(resumir(dados, topo=2)["erros_mais_comuns"]) == 2


def test_sem_erros_gera_resumo_vazio_sem_quebrar():
    resumo = resumir(registros("2026-12-01 10:00:00 INFO api ok"))
    assert resumo["erros_mais_comuns"] == []
    assert "Erros por hora" in formatar(resumo)
