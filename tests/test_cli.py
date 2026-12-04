from logresumo.cli import principal


def test_cli_imprime_resumo(tmp_path, capsys):
    caminho = tmp_path / "a.log"
    caminho.write_text(
        "2026-12-01 10:00:00 ERROR api falha 10\nlixo\n", encoding="utf-8"
    )
    codigo = principal([str(caminho)])
    saida = capsys.readouterr().out
    assert codigo == 0
    assert "Linhas ignoradas 1" in saida
    assert "1x falha #" in saida


def test_cli_arquivo_inexistente_retorna_2(tmp_path, capsys):
    codigo = principal([str(tmp_path / "nao_existe.log")])
    assert codigo == 2
    assert "Nao foi possivel ler" in capsys.readouterr().err
