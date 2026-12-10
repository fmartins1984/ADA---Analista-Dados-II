"""Leitura das tabelas do Censo Escolar 2025 (INEP) filtradas por UF.

Uso no notebook (a partir da pasta notebooks/):

    import sys
    sys.path.append("..")
    from src.carregar_dados import carregar_escola, carregar_matricula, carregar_docente
"""
from pathlib import Path

import pandas as pd

UF = "DF"
PASTA_BRUTO = Path(__file__).resolve().parent.parent / "dados" / "bruto"

# Colunas escolhidas (descrições no dicionário de dados do INEP)
COLUNAS_ESCOLA = [
    "CO_ENTIDADE",                    # código da escola (chave de ligação)
    "NO_ENTIDADE",                    # nome da escola
    "SG_UF",                          # sigla da UF
    "NO_MUNICIPIO",                   # município
    "TP_DEPENDENCIA",                 # 1 Federal, 2 Estadual, 3 Municipal, 4 Privada
    "TP_LOCALIZACAO",                 # 1 Urbana, 2 Rural
    "TP_SITUACAO_FUNCIONAMENTO",      # 1 Em atividade, 2 Paralisada, 3 Extinta (ano do Censo), 4 Extinta em anos anteriores
    "IN_INTERNET",                    # 0 Não, 1 Sim
    "IN_LABORATORIO_INFORMATICA",     # 0 Não, 1 Sim
    "IN_BIBLIOTECA",                  # 0 Não, 1 Sim
    "QT_SALAS_UTILIZADAS",            # salas de aula utilizadas (dentro e fora do prédio)
    "QT_SALAS_UTILIZA_CLIMATIZADAS",  # salas climatizadas
    "QT_SALAS_UTILIZADAS_ACESSIVEIS", # salas com acessibilidade
    "QT_DESKTOP_ALUNO",               # computadores de mesa em uso pelos alunos
    "QT_PROF_PSICOLOGO",              # psicólogos escolares
    "QT_PROF_BIBLIOTECARIO",          # bibliotecários e auxiliares
    "QT_EQUIP_TV",                    # aparelhos de televisão
    "IN_INTERNET_APRENDIZAGEM",
    "IN_INTERNET_ALUNOS",
    "QT_PROF_ASSIST_SOCIAL",
]
COLUNAS_MATRICULA = ["CO_ENTIDADE", "QT_MAT_BAS", "QT_MAT_INF", "QT_MAT_FUND", "QT_MAT_MED"]
COLUNAS_DOCENTE = ["CO_ENTIDADE", "QT_DOC_BAS"]


def _achar_arquivo(prefixo: str, pasta: Path = PASTA_BRUTO) -> Path:
    """Acha o CSV pelo início do nome, sem diferenciar maiúsculas (V2 ou v2)."""
    candidatos = [p for p in pasta.glob("*.csv") if p.name.lower().startswith(prefixo.lower())]
    if not candidatos:
        raise FileNotFoundError(
            f"Não achei '{prefixo}*.csv' em {pasta}. "
            "Baixe os microdados do INEP e copie o arquivo para dados/bruto/ (veja dados/README.md)."
        )
    return sorted(candidatos)[0]


def ler_tabela(prefixo: str, colunas: list, uf: str = UF) -> pd.DataFrame:
    """Lê uma tabela do Censo (sep=';', latin-1), só com as colunas pedidas, e filtra a UF."""
    colunas_lidas = list(dict.fromkeys(colunas + ["SG_UF"]))  # SG_UF é necessária para o filtro
    df = pd.read_csv(
        _achar_arquivo(prefixo),
        sep=";",
        encoding="latin-1",
        usecols=colunas_lidas,
        low_memory=False,
    )
    df = df[df["SG_UF"] == uf].copy()
    return df[colunas].reset_index(drop=True)


def carregar_escola(uf: str = UF) -> pd.DataFrame:
    return ler_tabela("Tabela_Escola_2025", COLUNAS_ESCOLA, uf)


def carregar_matricula(uf: str = UF) -> pd.DataFrame:
    return ler_tabela("Tabela_Matricula_2025", COLUNAS_MATRICULA, uf)


def carregar_docente(uf: str = UF) -> pd.DataFrame:
    return ler_tabela("Tabela_Docente_2025", COLUNAS_DOCENTE, uf)
