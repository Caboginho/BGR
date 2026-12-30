# Manual da Aplicação BGR

Autor: George Silva Alves  
Curso: Ciência da Computação - DCET/UESC  
Matrícula: dados acadêmicos omitidos

![Visão geral da interface](images/visao_geral.png)

## 1. Objetivo

O BGR é uma aplicação desktop para construção, execução e reprodução de pipelines analíticos baseados em R por meio de blocos visuais. A aplicação reúne blocos de entrada de dados, transformações, gráficos, estatística e exportação.

## 2. Preparação

No Windows, use `run.bat` depois de instalar as dependências Python e o R descritos no `README.md`. O primeiro uso prepara a pasta de dados do usuário e copia as bases distribuídas para `dados_usuario/data/`.

## 3. Estrutura da interface

- lateral esquerda: busca, categorias e biblioteca de blocos
- centro: canvas para montagem do DAG analítico
- lateral direita: propriedades, guia de uso e visão textual do pipeline
- painel inferior: `R Script`, `Gráficos`, `Tabelas` e `Terminal/Logs`

Os painéis laterais e inferior podem ser fechados pelo próprio dock. Quando um painel é fechado, os painéis próximos se reajustam automaticamente no layout.

## 4. Estrutura de dados do usuário

### Desenvolvimento

- `data/`: bases distribuídas com o projeto
- `dados_usuario/data/`: bases externas e bases copiadas para o ambiente do usuário

### Executável e instalação

Ao instalar ou abrir o executável, o BGR cria:

- `dados_usuario/data/`
- `dados_usuario/projetos/`
- `dados_usuario/exportacoes/`
- `dados_usuario/logs/`

Use `Arquivo > Abrir Pasta de Dados do Usuário` para abrir essa estrutura no explorador.

## 5. Como carregar arquivos

Nos blocos de entrada, é possível usar:

- apenas o nome do arquivo, por exemplo `botany_iris.csv`
- um caminho relativo, por exemplo `dados_usuario/data/minha_base.db`
- um caminho absoluto, por exemplo `C:/Bases/estudo.xlsx`

Prioridade de busca para nomes simples:

1. `dados_usuario/data/`
2. `data/`
3. caminho absoluto informado

Para entradas por SQL, informe o driver, o caminho do banco e a consulta. A prévia lê bancos SQLite locais. Para uma API JSON, use o caminho de um JSON local ou uma URL HTTP que retorne JSON. A entrada SQL e as APIs JSON também exibem uma tabela de prévia.

No bloco Google Sheets, escolha `Public (no sign-in)` para planilhas compartilhadas publicamente. Para uma planilha privada, escolha `OAuth (private)`; o R solicitará a autenticação Google e a tabela ficará disponível após executar o fluxo. A prévia imediata funciona para planilhas públicas.

## 6. Fluxo de uso recomendado

1. Adicione um bloco de entrada por duplo clique na biblioteca lateral.
2. Escolha o arquivo ou fonte de dados.
3. Adicione transformações, se necessário.
4. Adicione blocos estatísticos e ou gráficos.
5. Conecte as portas compatíveis.
6. Ajuste os parâmetros no painel de propriedades.
7. Clique em `Run`.
8. Selecione cada bloco para atualizar o contexto do painel inferior.

## 7. Contexto do painel inferior

- bloco de entrada: mostra a tabela original
- bloco de transformação: mostra a tabela transformada naquele ponto
- bloco de gráfico: mostra o gráfico correspondente
- bloco estatístico: mostra a saída textual em `Terminal/Logs`

## 8. Exemplos prontos

Os exemplos do sistema ficam em `Ajuda > Exemplos`.

Cobertura principal dos exemplos:

- `iris`: dispersão e regressão
- `ToothGrowth`: ANOVA, T-Test, Box Plot e Violin Plot
- `PlantGrowth`: barras, pizza e densidade
- `USArrests`: correlação, PCA, K-Means e Heatmap
- `ChickWeight`: filtro, ordenação e série temporal
- `CO2`: `pivot longer`, `group by`, `mutate` e `pivot wider`
- entradas reais em `TSV`, `TXT`, `XLSX`, `JSON` e `SQL`
- exemplos de exportação e visualização

![Fluxo de exemplo](images/fluxo_exemplo.png)

## 9. Exportação

As exportações manuais usam `dados_usuario/exportacoes/` como pasta padrão:

- script R reprodutível
- pacote `.zip` reprodutível
- `RMarkdown`
- imagem do pipeline
- `PNG`, `PDF` e `CSV` 

## 10. Bases reais distribuídas

- Botânica: `data/botany_iris.csv`
- Engenharia automotiva: `data/automotive_mtcars.csv`
- Meio ambiente: `data/environment_airquality.csv`
- Odontologia: `data/dentistry_toothgrowth.csv`
- Criminologia: `data/criminology_usarrests.csv`
- Agronomia: `data/agronomy_plantgrowth.csv`
- Zootecnia: `data/animal_chickweight.csv`
- Ecologia vegetal: `data/ecology_co2.csv`
- Geologia: `data/geology_faithful.csv`
- Sociologia e transporte: `data/sociology_titanic.csv`

## 11. Uso acadêmico do BGR

O BGR foi consolidado para uso em demonstração, ensino, documentação metodológica e produção acadêmica. O sistema favorece:

- relatórios de experimentos
- reprodução de etapas metodológicas
- ensino de estatística aplicada

## 12. Observações operacionais

- `output/` é temporário e é limpo ao fechar o programa
- projetos salvos devem ficar em `dados_usuario/projetos/`
- exportações definitivas devem ficar em `dados_usuario/exportacoes/`
- logs de erro ficam em `dados_usuario/logs/`
