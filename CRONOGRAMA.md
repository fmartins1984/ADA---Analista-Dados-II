# Cronograma (entrega em 17/12/2026)

Premissa: 17/12 (quinta) é a data da entrega do repositório e da apresentação. Se a apresentação for antes,
encurtem as etapas a partir da linha de 11/12.

| Data | Fábio | Francisco | Juscelino | Marco do grupo |
|---|---|---|---|---|
| Ter 01 e Qua 02/12 | Cria o repositório público, adiciona os colegas, faz o 1º commit com a estrutura | Clona, cria o ambiente e baixa os dados | Clona, cria o ambiente e baixa os dados | **Perguntas finais fechadas** (reunião de 30 min) |
| Qui 03/12 | PR com a função de leitura do DF (`usecols`, `latin-1`) | Revisa o PR | Começa a tabela auxiliar de rótulos | Leitura na `main` |
| Sex 04 e Sáb 05/12 | Diagnóstico completo (seção 2): dimensões, tipos, faltantes, duplicados, outliers por grupo | Investiga o `88888` e as 41 escolas ativas sem matrícula | Prototipa gráficos com a base bruta | **PR do diagnóstico aberto** |
| Seg 07 e Ter 08/12 | Revisa o PR de Francisco, escreve README (base e reprodução) | Limpeza (seção 3), 3+ colunas derivadas, `merge` com conferência de linhas | Termina a tabela auxiliar e o segundo `merge` | |
| Qua 09/12 | Revisa o PR de Juscelino | **Entrega parquet tratado em `dados/tratado/`** e abre PR | Troca para a base tratada | **Base tratada na `main`** |
| Qui 10 e Sex 11/12 | Revisa o que faltar | Documenta decisões de tratamento no README | Análise (seção 4): `groupby`, `pivot_table`, NumPy, 4 gráficos com leitura | **Prazo interno: análise pronta** |
| Sáb 12 e Dom 13/12 | Folga ou ajustes | Folga ou ajustes | Conclusões (seção 5) | Reserva |
| Seg 14/12 | Todos: **Restart & Run All**, notebook commitado com saídas, README completo | | | **Código congelado** |
| Ter 15/12 | Slides ou roteiro e 1º ensaio cronometrado (10 min + 2 de perguntas) | | | |
| Qua 16/12 | 2º ensaio e conferência final do checklist de Git | | | **Checklist fechado** |
| Qui 17/12 | Entrega e apresentação | | | |

## Checklist final de Git (conferir em 16/12)
- [ ] Repositório público com README preenchido
- [ ] Os 3 integrantes com commits (mínimo 5 cada, 15 no total)
- [ ] Mensagens descritivas (`feat:`, `fix:`, `docs:`)
- [ ] Pelo menos uma branch além da `main`
- [ ] `.gitignore` sem `.ipynb_checkpoints`, `__pycache__` ou credenciais
- [ ] Notebook commitado com as saídas executadas
- [ ] Rascunhos apagados, só `analise.ipynb` em `notebooks/`

## Pontos de atenção
- Sábados e domingos são reserva, não conta como tempo de trabalho. Se alguém estiver indisponível numa semana, avisem o grupo.
- Se a base tratada atrasar, o prazo de Juscelino aperta, porque ele depende do parquet. Por isso o 09/12 é o marco mais crítico.
