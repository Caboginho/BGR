@echo off
REM Autor: George Silva Alves
REM Data: 15/03/2026
REM Descricao: Gera pacote executavel portavel e instalador do BGR.

setlocal EnableExtensions EnableDelayedExpansion
cd /d "%~dp0"

set "APP_NAME=BGR"
set "APP_VERSION=1.0.0"
set "DIST_DIR=dist\%APP_NAME%"
set "RELEASE_DIR=release"
set "PYTHON=py"
set "PYINSTALLER_CMD="

if exist ".venv\Scripts\python.exe" (
    set "PYTHON=.venv\Scripts\python.exe"
)
if exist ".venv\Scripts\pyinstaller.exe" (
    set "PYINSTALLER_CMD=.venv\Scripts\pyinstaller.exe"
)

echo.
echo [1/7] Preparando ambiente de build...
if not exist "main.py" (
    echo main.py nao encontrado na raiz do projeto.
    goto :erro
)
if not exist "StatBlocks.spec" (
    echo StatBlocks.spec nao encontrado na raiz do projeto.
    goto :erro
)
if not exist "StatBlocksInstaller.iss" (
    echo StatBlocksInstaller.iss nao encontrado na raiz do projeto.
    goto :erro
)
if not defined PYINSTALLER_CMD (
    "%PYTHON%" -m PyInstaller --version >nul 2>nul
    if errorlevel 1 (
        echo PyInstaller nao encontrado neste ambiente.
        echo Instale com: .venv\Scripts\pip install pyinstaller
        goto :erro
    )
)

echo.
echo [2/7] Limpando artefatos antigos...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist "%RELEASE_DIR%" rmdir /s /q "%RELEASE_DIR%"
mkdir "%RELEASE_DIR%"
if errorlevel 1 goto :erro

echo.
echo [3/7] Gerando executavel com PyInstaller...
if defined PYINSTALLER_CMD (
    "%PYINSTALLER_CMD%" --noconfirm --clean StatBlocks.spec
) else (
    "%PYTHON%" -m PyInstaller --noconfirm --clean StatBlocks.spec
)
if errorlevel 1 goto :erro
if not exist "%DIST_DIR%\%APP_NAME%.exe" (
    echo Executavel principal nao foi gerado em %DIST_DIR%\%APP_NAME%.exe
    goto :erro
)

if not exist "%DIST_DIR%\output" mkdir "%DIST_DIR%\output"
if not exist "%DIST_DIR%\output\plots" mkdir "%DIST_DIR%\output\plots"
if not exist "%DIST_DIR%\output\tables" mkdir "%DIST_DIR%\output\tables"
if not exist "%DIST_DIR%\output\stats" mkdir "%DIST_DIR%\output\stats"
if not exist "%DIST_DIR%\dados_usuario\data" mkdir "%DIST_DIR%\dados_usuario\data"
if not exist "%DIST_DIR%\dados_usuario\projetos" mkdir "%DIST_DIR%\dados_usuario\projetos"
if not exist "%DIST_DIR%\dados_usuario\exportacoes" mkdir "%DIST_DIR%\dados_usuario\exportacoes"
if not exist "%DIST_DIR%\dados_usuario\logs" mkdir "%DIST_DIR%\dados_usuario\logs"
if exist "%DIST_DIR%\_internal\data" xcopy "%DIST_DIR%\_internal\data\*" "%DIST_DIR%\dados_usuario\data\" /E /I /Y >nul

echo.
echo [4/7] Criando manifesto de distribuicao...
(
    echo BGR - Block Graphic R - Pacote de Distribuicao
    echo Versao: %APP_VERSION%
    echo Autor: George Silva Alves
    echo.
    echo Este pacote inclui:
    echo - Aplicacao Python empacotada com PyInstaller
    echo - Dados de exemplo
    echo - Manual e assets do projeto
    echo - Cache de blocos automaticos
    echo - Pasta externa dados_usuario criada automaticamente ao lado do executavel
    echo - Estrutura dados_usuario\data, dados_usuario\projetos, dados_usuario\exportacoes e dados_usuario\logs
    echo - Menu e botao para abrir a pasta de dados do usuario
    echo.
    echo Como carregar novas bases:
    echo - Coloque arquivos em dados_usuario\data ao lado do executavel
    echo - Nos blocos de entrada, informe apenas o nome do arquivo
    echo - Caminhos absolutos tambem sao aceitos
    echo - Voce tambem pode abrir a pasta pelo menu Arquivo ou pela barra superior
    echo.
    echo Como organizar seus arquivos:
    echo - dados_usuario\data: bases de dados e arquivos de entrada
    echo - dados_usuario\projetos: pipelines salvos
    echo - dados_usuario\exportacoes: arquivos exportados manualmente
    echo - output: arquivos temporarios da sessao, limpos ao fechar
    echo.
    echo Requisito de execucao R:
    echo - Este pacote foi configurado para embutir automaticamente um R portavel
    echo - Se necessario, defina STATBLOCKS_PORTABLE_R_DIR manualmente antes do build
) > "%DIST_DIR%\LEIA-ME-EXECUTAVEL.txt"

if not defined STATBLOCKS_PORTABLE_R_DIR (
    for /f "usebackq delims=" %%I in (`powershell -NoProfile -Command ^
        "$cmd = Get-Command Rscript -ErrorAction SilentlyContinue; " ^
        "if ($cmd) { " ^
        "  $p = [System.IO.Path]::GetDirectoryName($cmd.Source); " ^
        "  if (Test-Path (Join-Path $p 'x64\\Rscript.exe')) { Split-Path $p -Parent } else { Split-Path $cmd.Source -Parent | Split-Path -Parent } " ^
        "} else { " ^
        "  $bases = @($env:ProgramFiles, ${env:ProgramFiles(x86)}, $env:LOCALAPPDATA) | Where-Object { $_ }; " ^
        "  $encontrado = $null; " ^
        "  foreach ($base in $bases) { " ^
        "    $items = Get-ChildItem -Path $base -Filter Rscript.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1; " ^
        "    if ($items) { $encontrado = $items.FullName; break } " ^
        "  } " ^
        "  if ($encontrado) { " ^
        "    $p = Split-Path $encontrado -Parent; " ^
        "    if (Test-Path (Join-Path $p 'x64\\Rscript.exe')) { Split-Path $p -Parent } else { Split-Path $p -Parent } " ^
        "  } " ^
        "}"`) do (
        set "STATBLOCKS_PORTABLE_R_DIR=%%I"
    )
)

if defined STATBLOCKS_PORTABLE_R_DIR (
    if exist "%STATBLOCKS_PORTABLE_R_DIR%" (
        echo.
        echo [5/7] Copiando R portavel de "%STATBLOCKS_PORTABLE_R_DIR%"...
        xcopy "%STATBLOCKS_PORTABLE_R_DIR%" "%DIST_DIR%\portable_r\" /E /I /Y >nul
        if errorlevel 1 goto :erro
        set "USER_R_LIB="
        for /f "usebackq delims=" %%I in (`powershell -NoProfile -Command ^
            "$base = Join-Path $env:LOCALAPPDATA 'R\\win-library'; " ^
            "if (Test-Path $base) { Get-ChildItem -Path $base -Directory | Sort-Object Name -Descending | Select-Object -First 1 -ExpandProperty FullName }"`) do (
            set "USER_R_LIB=%%I"
        )
        if defined USER_R_LIB if exist "!USER_R_LIB!" (
            echo [5/7] Copiando biblioteca adicional do usuario de "!USER_R_LIB!"...
            if not exist "%DIST_DIR%\portable_r\library_user" mkdir "%DIST_DIR%\portable_r\library_user"
            xcopy "!USER_R_LIB!\*" "%DIST_DIR%\portable_r\library_user\" /E /I /Y >nul
            if errorlevel 1 goto :erro
        )
        echo [5/7] Garantindo pacotes R essenciais dentro do bundle...
        set "BUNDLED_RSCRIPT=%DIST_DIR%\portable_r\bin\x64\Rscript.exe"
        if not exist "!BUNDLED_RSCRIPT!" set "BUNDLED_RSCRIPT=%DIST_DIR%\portable_r\bin\Rscript.exe"
        if not exist "!BUNDLED_RSCRIPT!" (
            echo Rscript do bundle nao encontrado em !BUNDLED_RSCRIPT!
            goto :erro
        )
        if not exist "%DIST_DIR%\portable_r\library_user" mkdir "%DIST_DIR%\portable_r\library_user"
        "%PYTHON%" "tools\install_bundled_r_packages.py" "!BUNDLED_RSCRIPT!" "%CD%\%DIST_DIR%\portable_r\library_user"
        if errorlevel 1 goto :erro
    ) else (
        echo.
        echo [5/7] Falha: STATBLOCKS_PORTABLE_R_DIR aponta para pasta inexistente.
        goto :erro
    )
) else (
    if /I "%STATBLOCKS_ALLOW_EXTERNAL_R%"=="1" (
        echo.
        echo [5/7] R portavel nao encontrado. Build seguira dependente de R externo por opcao explicita.
    ) else (
        echo.
        echo [5/7] Falha: nao foi possivel localizar um R para embutir.
        echo Defina STATBLOCKS_PORTABLE_R_DIR com a raiz de uma instalacao do R
        echo ou use STATBLOCKS_ALLOW_EXTERNAL_R=1 para aceitar dependencia externa.
        goto :erro
    )
)

echo.
echo [6/7] Gerando pacote portavel ZIP...
"%PYTHON%" -c "import shutil, pathlib; src=pathlib.Path(r'%DIST_DIR%'); dst=pathlib.Path(r'%RELEASE_DIR%\\%APP_NAME%-portable'); shutil.make_archive(str(dst), 'zip', root_dir=str(src))"
if errorlevel 1 goto :erro
if not exist "%RELEASE_DIR%\%APP_NAME%-portable.zip" (
    echo ZIP portavel nao foi gerado.
    goto :erro
)

echo.
echo [7/7] Tentando gerar instalador...
set "ISCC_CMD="
for %%I in (ISCC.exe) do set "ISCC_CMD=%%~$PATH:I"
if not defined ISCC_CMD if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" set "ISCC_CMD=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if not defined ISCC_CMD if exist "%ProgramFiles%\Inno Setup 6\ISCC.exe" set "ISCC_CMD=%ProgramFiles%\Inno Setup 6\ISCC.exe"
if not defined ISCC_CMD if exist "%LOCALAPPDATA%\Programs\Inno\ISCC.exe" set "ISCC_CMD=%LOCALAPPDATA%\Programs\Inno\ISCC.exe"
if not defined ISCC_CMD if exist "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" set "ISCC_CMD=%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"
if defined ISCC_CMD (
    "%ISCC_CMD%" StatBlocksInstaller.iss
    if errorlevel 1 goto :erro
) else (
    echo Inno Setup nao encontrado. Instalador .exe nao foi gerado.
    echo Instale o Inno Setup e rode novamente este script para criar o Setup.
)

echo.
echo Build concluido.
echo - Pasta executavel: %DIST_DIR%
echo - ZIP portavel: %RELEASE_DIR%\%APP_NAME%-portable.zip
if exist "%RELEASE_DIR%\BGR-Setup.exe" echo - Instalador: %RELEASE_DIR%\BGR-Setup.exe
goto :fim

:erro
echo.
echo Falha ao gerar o pacote do BGR.
exit /b 1

:fim
endlocal
