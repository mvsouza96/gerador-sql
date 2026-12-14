"""Gerador simples de scripts SQL de INSERT, UPDATE e DELETE.

Versão pública, com exemplos genéricos. Os scripts gerados devem ser
revisados antes de rodar em qualquer banco.
"""


def _formatar_valor(valor):
    if valor is None:
        return "NULL"
    if isinstance(valor, bool):
        return "1" if valor else "0"
    if isinstance(valor, (int, float)):
        return str(valor)
    texto = str(valor).replace("'", "''")
    return f"'{texto}'"


def gerar_insert(tabela, valores):
    if not valores:
        raise ValueError("Informe pelo menos uma coluna para o INSERT.")
    colunas = ", ".join(valores.keys())
    dados = ", ".join(_formatar_valor(v) for v in valores.values())
    return f"INSERT INTO {tabela} ({colunas}) VALUES ({dados});"


def gerar_update(tabela, valores, condicao):
    if not valores:
        raise ValueError("Informe pelo menos uma coluna para o UPDATE.")
    if not condicao or not condicao.strip():
        raise ValueError("UPDATE sem WHERE não é gerado. Informe a condição.")
    atribuicoes = ", ".join(
        f"{coluna} = {_formatar_valor(valor)}" for coluna, valor in valores.items()
    )
    return f"UPDATE {tabela} SET {atribuicoes} WHERE {condicao};"


def gerar_delete(tabela, condicao):
    if not condicao or not condicao.strip():
        raise ValueError("DELETE sem WHERE não é gerado. Informe a condição.")
    return f"DELETE FROM {tabela} WHERE {condicao};"
