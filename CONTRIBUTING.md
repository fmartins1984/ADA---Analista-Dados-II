# Combinados de Git do grupo

O histórico do repositório vale nota: todos os integrantes precisam ter commits, no mínimo 15 no total,
com mensagens descritivas e pelo menos uma branch além da `main`. Comecem cedo e façam commits pequenos.

## Primeiro dia (Fábio faz, os outros clonam)
O repositório já foi criado no GitHub com um commit inicial (só o README). Por isso **não use `git init`**: clone e copie os arquivos.
```bash
git clone https://github.com/fmartins1984/ADA---Analista-Dados-II.git
cd ADA---Analista-Dados-II
```
Copie para dentro da pasta clonada o conteúdo do zip (inclusive o `.gitignore`, que é um arquivo oculto), substituindo o README.
Depois faça commits pequenos, por exemplo:
```bash
git add .gitignore requirements.txt
git commit -m "chore: adiciona .gitignore e requirements.txt"
git add dados
git commit -m "docs: documenta origem e leitura dos dados"
git add notebooks
git commit -m "feat: cria esqueleto do notebook com as seções da rubrica"
git add README.md CONTRIBUTING.md CRONOGRAMA.md
git commit -m "docs: adiciona README, combinados de Git e cronograma"
git push origin main
```
No GitHub, adicione os colegas em Settings > Collaborators. Eles precisam aceitar o convite por e-mail.

## Fluxo de trabalho
1. `git checkout main && git pull`
2. `git checkout -b feat/nome-da-tarefa`
3. Trabalhe e faça commits pequenos.
4. `git push -u origin feat/nome-da-tarefa`
5. Abra um Pull Request no GitHub e peça revisão de outra pessoa.
6. Depois do merge, volte para a `main` e atualize (`git pull`).

## Mensagens de commit
Formato: `tipo: descrição no imperativo`.

| Tipo | Quando usar | Exemplo |
|---|---|---|
| `feat` | nova etapa da análise | `feat: adiciona diagnóstico de faltantes` |
| `fix` | correção | `fix: corrige conferência de linhas após o merge` |
| `docs` | README e textos | `docs: preenche seção de limitações` |
| `chore` | organização | `chore: adiciona requirements.txt` |
| `refactor` | reorganizar código | `refactor: move leitura para função` |

Evite `update`, `ajustes`, `teste`.

## Divisão do grupo (3 pessoas)

Fábio, Francisco e Juscelino, nesta ordem. Se o grupo preferir trocar, basta ajustar os nomes nas colunas.

| | Fábio: Dados e qualidade | Francisco: Limpeza e integração | Juscelino: Análise e conclusões |
|---|---|---|---|
| **Branch** | `feat/leitura-diagnostico` | `feat/limpeza-merge` | `feat/analise-conclusoes` |
| **Seções do notebook** | 1 (base e perguntas) e 2 (diagnóstico) | 3 (limpeza e transformação) | 4 (análise exploratória) e 5 (conclusões) |
| **Pandas** | leitura com `usecols`, `info`, faltantes, duplicados | tratamento do `88888` e de faltantes, `map`/`apply`, `np.where`/`np.select`, `cut`/`qcut`, `merge` entre Escola, Matrícula e Docente | `groupby` com agregação múltipla, `pivot_table`, segundo `merge` com uma tabela auxiliar de rótulos |
| **NumPy** | z-score e IQR por grupo (rede e localização) para os outliers | cálculo vetorizado das colunas derivadas | normalização ou simulação para a análise |
| **Leitura e gravação** | função de leitura do DF (`sep=";"`, `latin-1`) | grava a base tratada em parquet (`dados/tratado/`) | lê o parquet e justifica o formato no README |
| **Perguntas** | define a lista final de perguntas com o grupo | pergunta 5 (escolas ativas sem matrícula) | perguntas 1 a 4 |
| **Gráficos** | faltantes por coluna e boxplot por grupo | antes e depois do tratamento do `88888` | os 4 gráficos da análise, cada um com leitura em texto |
| **README** | base, como reproduzir | decisões de tratamento | achados, limitações, próximos passos |
| **Apresentação** | 3 min: a base (1) e o estado inicial (2) | 3 min: decisões de tratamento (2) e achado da pergunta 5 (1) | 4 min: achados com gráficos (3) e limitações e próximos passos (1) |

Todos falam, como o enunciado exige.

### Pontos que o grupo faz junto
- Fechar as 3 a 5 perguntas finais **antes** de qualquer análise.
- Revisar os pull requests em rodízio: Francisco revisa Fábio, Juscelino revisa Francisco, Fábio revisa Juscelino.
- Ensaiar a apresentação e cronometrar os 10 minutos.

### Ordem de trabalho (dependências)
1. **Fábio** abre o repositório e entrega primeiro a função de leitura do DF. Os outros dependem dela.
2. **Francisco** começa pelo diagnóstico do `88888` e pelo `merge` assim que a leitura estiver na `main`.
3. **Juscelino** monta a tabela auxiliar de rótulos (dependência e localização) e prepara os gráficos com a base bruta, trocando pela base tratada quando Francisco entregar o parquet.

### Meta de commits
No mínimo 15 no total, ou seja, **5 por pessoa** (5 de cada um). Façam commits pequenos e frequentes, um por etapa concluída.

## Notebook
- Sempre rodar **Restart & Run All** antes de commitar.
- O notebook deve ser commitado **com as saídas executadas**.
- Notebooks são JSON e geram conflito fácil. Cada pessoa trabalha num rascunho próprio
  (`notebooks/rascunho_fabio.ipynb`, etc.) e, ao terminar sua seção, copia as células para `analise.ipynb`
  num pull request separado. Façam `git pull` antes e mesclem um PR de cada vez.
- No fim, apaguem os rascunhos para o repositório ficar só com `analise.ipynb`.

## Nunca commitar
- CSVs brutos do INEP (já ignorados).
- Senhas, tokens ou arquivos `.env`.
- Pastas `.ipynb_checkpoints/` e `__pycache__/`.
