# Resumo de Logs

Programa de linha de comando em Python que lê um arquivo de log e mostra um resumo do que deu errado.

## Problema

Em suporte técnico é comum receber um arquivo de log com milhares de linhas e precisar descobrir rápido quais erros se repetem, em qual serviço e em que horário. Ler linha por linha não escala. O programa agrupa e conta.

## Como funciona

Cada linha deve ter data, hora, nível, origem e mensagem, nesta ordem, separados por espaço. Os níveis aceitos são DEBUG, INFO, WARN e ERROR.

Linhas fora desse formato, ou com data impossível, não derrubam o programa. Elas são contadas como ignoradas e aparecem no resumo. Linhas em branco não contam.

Para agrupar erros parecidos, os números da mensagem são trocados por um sinal de jogo da velha. Assim "Produto 77 sem saldo" e "Produto 91 sem saldo" viram o mesmo erro.

O resumo mostra o total de linhas, as ignoradas, a contagem por nível, os erros mais comuns, os erros por origem e os erros por hora.

## Requisitos

Python 3.10 ou superior. O pytest só é necessário para rodar os testes.

## Execução

```
pip install -r requirements.txt
python -m logresumo.cli exemplos/exemplo.log
python -m logresumo.cli exemplos/exemplo.log --topo 3
```

O código de saída é 0 em caso de sucesso e 2 quando o arquivo não pode ser lido.

## Testes

```
python -m pytest -q
```

São 10 testes. Cobrem a leitura de linha válida e inválida, data impossível, contagem de linhas ignoradas, agrupamento de erros parecidos, limite do topo, resumo sem erros e a linha de comando, incluindo arquivo inexistente.

## Exemplo de uso

Resultado real da execução com o arquivo de exemplo.

```
Linhas lidas 7
Linhas ignoradas 1
Por nivel
  ERROR 4
  WARN 1
  INFO 2
Erros mais comuns
  2x Timeout ao chamar gateway apos # segundos
  2x Produto # sem saldo
Erros por origem
  pagamento 2
  estoque 2
Erros por hora
  2026-12-01 10:00 2
  2026-12-01 11:00 2
```

## Decisões

Usei só a biblioteca padrão. O arquivo é lido linha por linha, sem carregar tudo em texto único, e os registros ficam em memória para o resumo. A leitura, o resumo e a linha de comando ficam em arquivos separados para testar cada parte sozinha.

## Limitações

Aceita só um formato de linha. Mensagens com várias linhas, como rastros de exceção, aparecem como linhas ignoradas. Os registros ficam todos em memória, então arquivos de vários gigabytes seriam um problema. Não trata fuso horário.

## Próximos passos

Permitir configurar o formato da linha, filtrar por período e ler o arquivo em fluxo, sem guardar todos os registros.
