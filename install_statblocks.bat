@echo off
setlocal EnableExtensions
set "SRC=%~dp0BGR"
set "DEST=%LOCALAPPDATA%\Programs\BGR"
if not exist "%SRC%\BGR.exe" (
  echo Pasta de origem invalida: %SRC%
  exit /b 1
)
if exist "%DEST%" rmdir /s /q "%DEST%"
mkdir "%DEST%"
xcopy "%SRC%\*" "%DEST%\" /E /I /Y >nul
if not exist "%DEST%\dados_usuario\data" mkdir "%DEST%\dados_usuario\data"
if not exist "%DEST%\dados_usuario\projetos" mkdir "%DEST%\dados_usuario\projetos"
if not exist "%DEST%\dados_usuario\exportacoes" mkdir "%DEST%\dados_usuario\exportacoes"
if not exist "%DEST%\dados_usuario\logs" mkdir "%DEST%\dados_usuario\logs"
if exist "%DEST%\_internal\data" xcopy "%DEST%\_internal\data\*" "%DEST%\dados_usuario\data\" /E /I /Y >nul
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ws=New-Object -ComObject WScript.Shell; $d=$ws.CreateShortcut([System.IO.Path]::Combine($env:USERPROFILE,'Desktop','BGR.lnk')); $d.TargetPath=[System.IO.Path]::Combine($env:LOCALAPPDATA,'Programs','BGR','BGR.exe'); $d.WorkingDirectory=[System.IO.Path]::Combine($env:LOCALAPPDATA,'Programs','BGR'); $d.Save(); $s=$ws.CreateShortcut([System.IO.Path]::Combine($env:APPDATA,'Microsoft','Windows','Start Menu','Programs','BGR.lnk')); $s.TargetPath=$d.TargetPath; $s.WorkingDirectory=$d.WorkingDirectory; $s.Save()"
echo BGR instalado em %DEST%
echo Execute: "%DEST%\BGR.exe"
endlocal
