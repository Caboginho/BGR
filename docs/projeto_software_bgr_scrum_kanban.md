# Projeto de Software BGR

Autor: George Silva Alves  
Perfil no documento: engenheiro de software responsavel pela solucao  
Curso: Ciencia da Computacao - DCET/UESC  
Metodologia de gestao: Scrum + Kanban

## 1. Apresentacao do projeto

O BGR, sigla para Block Graphic R, e um software desktop para construcao visual, execucao e reproducao de pipelines analiticos baseados em R. O produto foi concebido para unir interface orientada a blocos, execucao estatistica e geracao de artefatos reprodutiveis, com foco em ensino, experimentacao e uso academico.

Neste documento, o software e tratado no tom de projeto de software completo. Assim, a perspectiva adotada e a de engenharia: definicao do produto, arquitetura, requisitos, casos de uso, planejamento, cronograma, custos, riscos e backlog evolutivo. A implementacao existente e considerada a base real do projeto, ja materializada no codigo-fonte.

## 2. Contexto e problema

Ferramentas analiticas tradicionais exigem que o usuario domine comandos textuais, conheca bibliotecas estatisticas e compreenda a ordem de execucao dos procedimentos. Em ambientes de ensino, isso cria uma barreira adicional: o estudante precisa aprender simultaneamente o raciocinio estatistico e a sintaxe da ferramenta.

O BGR busca resolver esse problema oferecendo:

- montagem visual de fluxos em formato DAG;
- integracao com o ecossistema R;
- exibicao de resultados por contexto do bloco selecionado;
- exportacao de codigo e pacote reproduzivel;
- suporte a cenarios academicos

## 3. Objetivos do projeto

### 3.1 Objetivo geral

Projetar e consolidar um software visual para analise de dados em R que permita importar, transformar, analisar, visualizar e exportar resultados de forma reproduzivel.

### 3.2 Objetivos especificos

- Disponibilizar editor visual de pipelines orientado a blocos.
- Traduzir o grafo visual para script R executavel.
- Integrar fontes tabulares locais e remotas.
- Oferecer blocos de transformacao, estatistica, visualizacao e exportacao.
- Permitir extensao por pacotes R e auto-blocos.
- Apoiar cenarios de ensino e documentacao academica.

## 4. Escopo

### 4.1 Escopo funcional contemplado

- entrada de dados por CSV, TXT, TSV, XLSX, JSON, SQL, API e Google Sheets;
- transformacoes tabulares;
- graficos estatisticos e exploratorios;
- testes e modelos estatisticos basicos;
- preview de script, tabelas, graficos e logs;
- exportacao de script R, RMarkdown, CSV, PDF, PNG, imagem do pipeline e pacote ZIP;
- exemplos guiados;
- estrutura externa de trabalho do usuario;
- sincronizacao e geracao de blocos a partir de pacotes R.

### 4.2 Fora do escopo da versao atual

- colaboracao em rede;
- versao web ou mobile;
- marketplace externo de plugins;
- persistencia corporativa em banco dedicado;
- modelagem visual ampla de estruturas nao tabulares complexas.

## 5. Stakeholders

- Patrocinador academico: contexto de orientacao e banca.
- Responsavel tecnico: George Silva Alves.
- Usuario final primario: estudante e pesquisador em ambiente academico.
- Usuario final secundario: docente, orientador ou demonstrador de metodos.

## 6. Visao arquitetural

O software foi estruturado em modulos com separacao de responsabilidades:

- `ui`: composicao da interface e interacoes visuais;
- `controllers`: coordenacao entre eventos e servicos;
- `services`: regras operacionais do produto;
- `pipeline`: geracao de script e traducao do DAG;
- `blocks`: definicao dos nos;
- `execution`: integracao com runtime R;
- `ai_assistant`: apoio local a perfil de dados e interpretacao.

Essa organizacao favorece manutencao, teste e expansao do produto.

## 7. Funcionalidades implementadas

### 7.1 Checklist do produto

#### Entradas

- [x] Load CSV
- [x] Load TXT
- [x] Load TSV
- [x] Load XLSX
- [x] Load Excel
- [x] Load JSON
- [x] Load SQL
- [x] Load API
- [x] Load Google Sheets

#### Transformacoes

- [x] Filter
- [x] Select Columns
- [x] Remove NA
- [x] Group By
- [x] Mutate
- [x] Arrange
- [x] Join
- [x] Pivot Longer
- [x] Pivot Wider

#### Graficos

- [x] Scatter Plot
- [x] Histogram
- [x] Box Plot
- [x] Bar Chart
- [x] Line Plot
- [x] Heatmap
- [x] Pie Chart
- [x] Bubble Plot
- [x] Pairs Plot
- [x] Violin Plot
- [x] Density Plot

#### Estatistica

- [x] Descriptive Statistics
- [x] Linear Regression
- [x] Correlation
- [x] T-Test
- [x] ANOVA
- [x] PCA
- [x] Chi-Square
- [x] K-Means
- [x] Time Series

#### Exportacao e reproducao

- [x] Script R reprodutivel
- [x] Pacote ZIP reproduzivel
- [x] RMarkdown
- [x] PNG
- [x] PDF
- [x] CSV
- [x] Imagem do pipeline

#### Plataforma

- [x] Salvar e abrir pipelines
- [x] Templates
- [x] Manual embutido
- [x] Exemplos
- [x] Internacionalizacao basica
- [x] Temas
- [x] Auto-blocos por pacotes R
- [x] Testes automatizados do nucleo

## 8. Casos de uso

### UC01 - Montar pipeline visual

- Ator: Usuario.
- Resultado esperado: pipeline montado no canvas e pronto para validacao.

### UC02 - Importar dados

- Ator: Usuario.
- Resultado esperado: tabela ou fonte de dados conectada ao fluxo.

### UC03 - Transformar dados

- Ator: Usuario.
- Resultado esperado: conjunto de dados enriquecido, filtrado ou reorganizado.

### UC04 - Executar analise e visualizacao

- Ator: Usuario.
- Resultado esperado: script executado e resultados exibidos.

### UC05 - Exportar artefatos

- Ator: Usuario.
- Resultado esperado: produtos reprodutiveis gravados em disco.

### UC06 - Estender o sistema com pacotes R

- Ator: Usuario avancado.
- Resultado esperado: novos blocos disponiveis no catalogo.

## 9. Requisitos funcionais

- RF01: o sistema deve permitir montar pipelines com blocos conectados.
- RF02: o sistema deve representar o fluxo como grafo aciclico dirigido.
- RF03: o sistema deve importar dados de multiplas fontes.
- RF04: o sistema deve executar transformacoes tabulares.
- RF05: o sistema deve executar analises estatisticas.
- RF06: o sistema deve gerar visualizacoes.
- RF07: o sistema deve traduzir o pipeline em script R.
- RF08: o sistema deve apresentar resultados em paineis de preview.
- RF09: o sistema deve exportar artefatos reproduziveis.
- RF10: o sistema deve salvar e restaurar sessoes.
- RF11: o sistema deve prover exemplos de uso.
- RF12: o sistema deve suportar extensao por pacotes R.

## 10. Requisitos nao funcionais

- RNF01: arquitetura modular com responsabilidades separadas.
- RNF02: execucao nao bloqueante para fluxos pesados.
- RNF03: preservacao de dados do usuario em area externa ao binario.
- RNF04: geracao de artefatos reproduziveis.
- RNF05: cobertura minima de testes do nucleo do produto.

## 11. Estado técnico verificado

- Corrigidos em 27/12/2026: previews de entradas SQL e API JSON, reconhecimento de SQL como entrada tabular e caminhos relativos do R independentes da pasta de onde a aplicação foi iniciada.
- Planilhas públicas do Google Sheets agora oferecem prévia e perfil de colunas. Para planilhas privadas, selecione `OAuth (private)`; a prévia tabular aparece depois que o fluxo é executado.
- Validação em 27/12/2026: 17 testes automatizados e 18 exemplos integrados com R executados com sucesso, incluindo o exemplo de comparação de grupos e SQL/API local.

## 12. Backlog de evolucao

### 12.1 Expansao funcional

- suporte a mais pacotes R alem de `stats` e `ggplot2`;
- blocos para vetores, listas, matrizes e estruturas compostas;
- blocos adicionais de transformacao como `summarise`, `distinct`, `rename`, `slice`, `separate` e `unite`;
- maior flexibilidade de configuracao para auto-blocos;
- mais validacoes contextuais de schema e tipo.

### 12.2 Ecossistema de produto

- distribuicao de extensoes;
- biblioteca de templates versionados;
- empacotamento de blocos por dominio;
- politica de compatibilidade entre versoes e pacotes.

### 12.3 Trilha didatica

- modos guiados por nivel de usuario;
- testes de aprendizagem e verificacao de entendimento;
- explicacoes estatisticas mais profundas;
- relatorios academicos semi-automaticos.

## 13. Metodologia de gestao

O projeto adota `Scrum + Kanban` como metodologia de referencia:

- Scrum para organizacao do backlog, metas de iteracao e entregas por incremento.
- Kanban para controle visual do fluxo, limitacao de trabalho em progresso e manutencao evolutiva.

### 13.1 Estrutura de backlog

- Epic 1: nucleo visual e modelagem de pipeline.
- Epic 2: execucao R e preview.
- Epic 3: exportacao e reproducao.
- Epic 4: modularizacao arquitetural.
- Epic 5: auto-blocos e extensibilidade.
- Epic 6: consolidacao academica, validacao e empacotamento.

## 14. Cronograma do proximo semestre

O cronograma abaixo organiza o semestre letivo de agosto a novembro como fase de consolidacao final do projeto, documentacao, validacao e preparacao de entrega academica.

| Mes       | Foco principal                                            | Entregas esperadas    |
| ---       | ---                                                       | ---                   |
| Agosto    | Revisao arquitetural e fechamento do projeto de software  | consolidacao de requisitos, UML, backlog, riscos, versao do projeto de software |
| Setembro  | Validacao tecnica e refinamento documental                | revisao de fluxos de dados, ampliacao de testes, capturas e evidencias  |
| Outubro   | Consolidacao academica e demonstracao                     | redacao final do TCC, alinhamento com ABNT/UESC, anexos, relatorios, roteiro de apresentacao|
| Novembro  | Entrega e defesa                                          | versao final do TCC, versao final do projeto, executavel, pacote de demonstracao e apresentacao para banca |

## 15. Orcamento estimado do projeto

Como projeto de software, o BGR deve considerar custo de trabalho tecnico, infraestrutura e empacotamento, ainda que parte da execucao tenha ocorrido em contexto academico individual.

### 15.1 Premissas

- Responsavel tecnico principal: 1 engenheiro de software.
- Janela de consolidacao: 4 meses.
- Carga media estimada: 20 horas por semana.
- Total estimado: 320 horas.
- Valor de referencia por hora: R$ 45,00.

### 15.2 Estimativa de custo

| Item                                      | Base de calculo       | Valor estimado    |
| ---                                       | ---                   | ---              |
| Engenharia de software                    | 320 h x R$ 45,00      | R$ 14.400,00      |
| Testes, empacotamento e instalador        | custo complementar    | R$ 1.200,00       |
| Infraestrutura local, energia e internet  | 4 meses               | R$ 800,00         |
| Reserva para ajustes finais e imprevistos | contingencia          | R$ 1.600,00       |
| Total estimado                            |                       | R$ 18.000,00      |

### 15.3 Observacao

O orcamento acima expressa o custo de referencia de engenharia do produto. Em contexto academico, parte desse custo pode nao representar desembolso direto, mas continua sendo relevante como medida de esforco tecnico agregado.

## 16. Riscos do projeto

| Risco                                     | Impacto     | Mitigacao                                                   |
| ---                                       | ---         | ---                                                         |
| Mudancas tardias de escopo                | alto        | congelamento de baseline e controle por backlog             |
| Dependencias externas do ecossistema R    | medio       | cache local, instalacao automatica e validacao antecipada   |
| Lacunas em fontes remotas de dados        | medio       | priorizacao de testes e refinamento de preview/contexto     |
| Prazo academico reduzido                  | alto        | cronograma mensal com entregas objetivas                    |

## 17. Artefatos UML

- `docs/uml/diagrama_casos_uso_bgr.puml`
- `docs/uml/diagrama_componentes_bgr.puml`
- `docs/uml/diagrama_classes_bgr.puml`
- `docs/uml/diagrama_sequencia_execucao_bgr.puml`
- `docs/uml/diagrama_atividade_fluxo_bgr.puml`

