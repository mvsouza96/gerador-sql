# Gerador de SQL

Versão pública e limpa do gerador que criei com o Claude no meu trabalho de QA para montar scripts de INSERT, UPDATE e DELETE sem escrever tudo na mão.

A ideia é simples: automatizar o repetitivo, revisar com calma e só depois rodar. Nenhum dado interno ou de cliente está neste repositório, só exemplos genéricos.

## Como funciona

As funções em `gerador_sql.py` recebem tabela, colunas e valores e devolvem o script pronto para revisão:

- `gerar_insert(tabela, valores)` — monta um INSERT
- `gerar_update(tabela, valores, condicao)` — monta um UPDATE com WHERE obrigatório
- `gerar_delete(tabela, condicao)` — monta um DELETE com WHERE obrigatório

UPDATE e DELETE sem condição são recusados de propósito: em QA, script sem WHERE é acidente esperando para acontecer.

## Exemplo

```python
from gerador_sql import gerar_insert, gerar_update, gerar_delete

print(gerar_insert("usuarios", {"nome": "Ana", "email": "ana@exemplo.com"}))
print(gerar_update("usuarios", {"email": "ana.nova@exemplo.com"}, "id = 1"))
print(gerar_delete("usuarios", "id = 1"))
```

## Testes

```bash
python -m unittest test_gerador_sql.py
```

---

Automatizar o repetitivo. Testar o que importa.
