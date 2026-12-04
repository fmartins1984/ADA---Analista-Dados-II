# Infraestrutura e equipe das escolas do Distrito Federal (Censo Escolar 2025)

Projeto final do curso Análise Dados II: análise exploratória de dados com Python, NumPy, Pandas e Git.

## Integrantes
| Nome | GitHub |
|---|---|
| Fábio | [fmartins1984](https://github.com/fmartins1984) |
| Francisco | [psmarcelovieira](https://github.com/psmarcelovieira/)|
| Juscelino | [juniorjpereira](https://github.com/juniorjpereira) |

## Sobre a base
- **Fonte:** Microdados do Censo Escolar da Educação Básica 2025, INEP (versão 2).
- **Recorte:** escolas do Distrito Federal (`SG_UF == "DF"`).
- **Tabelas usadas:** Escola, Matrícula e Docente, ligadas por `CO_ENTIDADE`.
- **Unidade de análise:** a escola. Os microdados são agregados por estabelecimento, sem dados individuais de pessoas.
- **Recorte temporal:** ano de referência 2025.
- Detalhes de obtenção e leitura em [`dados/README.md`](dados/README.md).

## Perguntas
> Rascunho. Definir a versão final **antes** de iniciar a análise.

1. A razão aluno por docente é diferente entre a rede pública e a privada, e varia dentro de cada rede?
2. Escolas públicas e privadas diferem em infraestrutura (laboratório de informática, internet, salas climatizadas)?
3. A infraestrutura e a presença de profissionais de apoio acompanham o tamanho da escola?
4. Escolas rurais estão em desvantagem em relação às urbanas?
5. Quem são as escolas em atividade sem matrícula registrada?

## Estrutura do repositório
```
ADA---Analista-Dados-II/
├── README.md
├── CONTRIBUTING.md        <- combinados de Git do grupo
├── requirements.txt
├── .gitignore
├── notebooks/
│   └── analise.ipynb      <- análise do início ao fim
└── dados/
    ├── README.md          <- origem, como baixar, como ler
    ├── bruto/             <- CSVs do INEP (ignorados pelo Git)
    └── tratado/           <- base limpa em parquet
```

## Como reproduzir
```bash
git clone https://github.com/fmartins1984/ADA---Analista-Dados-II.git
cd ADA---Analista-Dados-II

python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux/Mac

pip install -r requirements.txt
```
Depois:
1. Baixe os dados conforme [`dados/README.md`](dados/README.md) e coloque em `dados/bruto/`.
2. Abra `notebooks/analise.ipynb` no VS Code e execute todas as células em ordem.

## Principais decisões de tratamento
_Preencher ao longo do projeto. Para cada decisão: o que foi feito, quantas linhas foram afetadas e por quê._

## Principais achados
_Preencher ao final, em linguagem de negócio._

## Limitações
_Preencher ao final. O que esta análise não permite afirmar._

## Próximos passos
_Preencher ao final._

## Referências
- INEP. Microdados do Censo Escolar da Educação Básica 2025. Manual do Usuário, versão 2.
- INEP. Dicionário de dados da Educação Básica 2025.
