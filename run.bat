@echo off
setlocal

cd /d "%~dp0"

for %%I in ("%~dp0..\..") do set "WORKSPACE_ROOT=%%~fI"
set "PORTABLE_R=%WORKSPACE_ROOT%\_tools\R-4.6.2"
if exist "%PORTABLE_R%\bin\x64\Rscript.exe" (
  set "STATBLOCKS_PORTABLE_R_DIR=%PORTABLE_R%"
  set "R_LIBS_USER=%WORKSPACE_ROOT%\_tools\R-library\BGR"
  set "PATH=%PORTABLE_R%\bin\x64;%PORTABLE_R%\bin;%PATH%"
)
set "LC_ALL="
set "LC_CTYPE="

if not exist ".venv\Scripts\python.exe" (
  echo [ERRO] Ambiente virtual nao encontrado em .venv\Scripts\python.exe
  echo.
  echo Crie ou restaure o ambiente virtual e depois execute:
  echo   py -m venv .venv
  echo   .venv\Scripts\python.exe -m pip install -r requirements.txt
  echo.
  pause
  exit /b 1
)

echo Iniciando BGR...
".venv\Scripts\python.exe" "main.py"

if errorlevel 1 (
  echo.
  echo [ERRO] A aplicacao foi encerrada com falha.
  pause
  exit /b %errorlevel%
)

endlocal
