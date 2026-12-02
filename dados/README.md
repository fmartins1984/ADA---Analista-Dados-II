# Dados

## Fonte
Microdados do Censo Escolar da Educação Básica 2025 (INEP), versão 2.
Página oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar

## Como obter
1. Baixe o arquivo ZIP dos microdados 2025 no site do INEP.
2. Extraia e copie para `dados/bruto/` as tabelas usadas no projeto:
   - `Tabela_Escola_2025_V2.csv`
   - `Tabela_Matricula_2025_V2.csv`
   - `Tabela_Docente_2025_V2.csv`
3. (Opcional) Confira a integridade com o arquivo `md5_microdados_ed_basica_2025.txt` que vem no ZIP.

Os arquivos brutos **não são versionados** (cada um passa de 100 MB). Estão ignorados pelo `.gitignore`.

## Leitura
Arquivos separados por `;`, encoding `latin-1`:

```python
pd.read_csv(caminho, sep=";", encoding="latin-1", usecols=colunas, low_memory=False)
```

## Recorte
UF = DF (`SG_UF == "DF"`). Chave de ligação entre tabelas: `CO_ENTIDADE`.

## Saídas
`dados/tratado/` guarda a base já limpa, em formato parquet, gerada pelo notebook.
Esses arquivos são pequenos e podem ser versionados.

## Dicionário de dados
Está no ZIP do INEP (`dicionário_dados_educação_básica.xlsx`). Confirmem lá o significado
dos códigos (`TP_DEPENDENCIA`, `TP_LOCALIZACAO`, `TP_SITUACAO_FUNCIONAMENTO`).
