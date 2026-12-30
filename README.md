# BGR — Block Graphic R

Aplicação desktop para montar e executar pipelines de análise de dados em R usando blocos visuais. Permite carregar tabelas, transformar dados, criar gráficos e análises estatísticas, inspecionar resultados por etapa e exportar artefatos reprodutíveis.

## Recursos

- Editor visual de pipelines e geração de script R.
- Entradas CSV, TSV, TXT, XLSX, JSON, SQLite, APIs JSON e Google Sheets.
- Blocos de filtro, seleção, junção, agrupamento e transformação de dados.
- Gráficos, estatística descritiva e testes estatísticos.
- Prévia das tabelas de entrada e de transformação, além de gráficos e resultados estatísticos.
- Exportação de scripts, tabelas, gráficos e pacotes de reprodução.
- Exemplos locais executáveis com dados distribuídos no projeto.

## Requisitos

- Windows, Linux ou macOS;
- Python 3.10 ou superior;
- R com `Rscript` disponível no `PATH` ou uma distribuição R portátil;
- pacotes R necessários ao fluxo escolhido. O BGR identifica dependências ausentes durante a execução e pode instalá-las.

Para planilhas Google públicas, use `Public (no sign-in)`. Para planilhas privadas, selecione `OAuth (private)` no bloco e autentique a conta Google quando solicitado.

## Instalação e execução no Windows

Abra um terminal na pasta do projeto e execute:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\run.bat
```

O aplicativo cria `dados_usuario/` na primeira inicialização. Bases de exemplo ficam em `dados_usuario/data/`; pipelines salvos, exportações e logs ficam em suas respectivas subpastas.

## Uso rápido

1. Abra **Ajuda > Exemplos** ou adicione um bloco de entrada pela biblioteca.
2. Escolha uma base e conecte as transformações, análises ou gráficos.
3. Clique em **Run** para executar o pipeline.
4. Selecione um bloco para consultar sua tabela, gráfico ou saída estatística no painel inferior.
5. Salve o pipeline ou exporte os resultados em `dados_usuario/`.

Para os detalhes da interface, formatos de entrada, saídas e exemplos, consulte [`docs/manual.md`](docs/manual.md).

## Dados distribuídos

As bases de exemplo incluem dados de botânica (`botany_iris.csv`), meio ambiente (`environment_airquality.csv`), odontologia (`dentistry_toothgrowth.csv`), criminologia (`criminology_usarrests.csv`), agronomia (`agronomy_plantgrowth.csv`), ecologia (`ecology_co2.csv`), geologia (`geology_faithful.csv`), zootecnia (`animal_chickweight.csv`) e outros conjuntos.

## Testes

Com as dependências instaladas:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## Documentação e UML

- Manual: [`docs/manual.md`](docs/manual.md)
- Projeto de software e planejamento: [`docs/projeto_software_bgr_scrum_kanban.md`](docs/projeto_software_bgr_scrum_kanban.md)
- Diagramas PlantUML: [`docs/uml/`](docs/uml/)

## Gerar executável para Windows

```bat
build_exe.bat
```

O processo prepara `dist/BGR/` e um pacote portátil em `release/`. Os diretórios `build/`, `dist/`, `release/`, `.venv/` e `dados_usuario/` são artefatos locais e não fazem parte do código-fonte publicado.
