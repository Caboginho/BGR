# Autor: George Silva Alves
# Data: 14/03/2026
# Descricao: Instrucoes para configurar e executar o BGR.

## Visao geral
BGR - George Silva Alves.
O BGR e um editor visual de blocos para gerar scripts R a partir de um grafo.

Principais recursos:
- Editor visual com DAG (NodeGraphQt)
- Busca inteligente e sugestoes automaticas
- Execucao de pipeline com preview de grafico
- Exportacao de Script R Reprodutivel 
- Geracao automatica de blocos a partir de pacotes R
- Inicializacao automatica dos pacotes base do R ao iniciar o app
- Importacao de dados: CSV, TXT, TSV, XLSX, JSON, SQL
- Exportacao de tabelas: CSV, TXT, PDF
- Graficos em PDF (artefato final)

## Requisitos
- Python 3.10+ (testado com 3.13)
- R instalado com `Rscript` no PATH para executar os scripts

Pacotes R recomendados:
- readxl (XLSX)
- jsonlite (JSON)
- DBI e RSQLite (SQL)
- gridExtra (tabelas em PDF)

## Como rodar
1. Abra um terminal na pasta `statblocks`.
2. Crie e ative um ambiente virtual.
3. Instale as dependencias:
   `pip install -r requirements.txt`
4. Execute a aplicacao:
   `python main.py`

## Observacoes
- O botao `Run R` salva o script em `output/pipeline.R` e executa via `Rscript`.
- O botao `Export R` permite salvar o script em outro caminho.
- O botao `Exportar Script R Reprodutivel` gera um pipeline comentado.
- O botao `Gerar Blocos do Pacote` cria blocos automaticos a partir de funcoes do R.
- O botao `Executar Pipeline` gera `output/output.pdf` (grafico final) e `output/output.png` (preview).

## Executavel (opcional)
Ha um script simples para gerar um executavel com PyInstaller:
- `build_exe.bat`

Isso gera o executavel em `dist/BGR.exe`.
