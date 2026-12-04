from datetime import datetime

from logresumo.parser import ler_arquivo, ler_linha


def test_le_linha_valida():
    registro = ler_linha("2026-12-01 10:15:32 ERROR pagamento Timeout no gateway")
    assert registro.momento == datetime(2026, 12, 1, 10, 15, 32)
    assert registro.nivel == "ERROR"
    assert registro.origem == "pagamento"
    assert registro.mensagem == "Timeout no gateway"


def test_linha_fora_do_formato_retorna_none():
    assert ler_linha("texto qualquer") is None
    assert ler_linha("2026-12-01 10:15:32 FATAL api falha") is None


def test_data_impossivel_retorna_none():
    assert ler_linha("2026-02-30 10:00:00 INFO api ok") is None


def test_arquivo_conta_linhas_invalidas_e_ignora_em_branco(tmp_path):
    caminho = tmp_path / "a.log"
    caminho.write_text(
        "2026-12-01 10:00:00 INFO api ok\n\nlixo\n2026-12-01 10:01:00 WARN api lento\n",
        encoding="utf-8",
    )
    registros, invalidas = ler_arquivo(str(caminho))
    assert len(registros) == 2
    assert invalidas == 1
