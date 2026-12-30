; Autor: George Silva Alves
; Data: 15/03/2026
; Descricao: Instalador Inno Setup para distribuir o BGR em pasta do usuario.

#define MyAppName "BGR"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "George Silva Alves"
#define MyAppExeName "BGR.exe"
#define MyAppURL "https://github.com/"
#define MyAppAssocName MyAppName + " Project File"
#define MyAppAssocExt ".statblocks"
#define MyAppAssocKey StringChange(MyAppAssocName, " ", "") + MyAppAssocExt

[Setup]
AppId={{F5CBB820-A0B0-4CC5-8B1E-3B80D4D96E2D}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}
AppComments=Plataforma visual para pipelines analiticos em R com foco em reproducibilidade.
DefaultDirName={localappdata}\Programs\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
DisableWelcomePage=no
DisableReadyMemo=no
OutputDir=release
OutputBaseFilename=BGR-Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesInstallIn64BitMode=x64compatible
UninstallDisplayIcon={app}\{#MyAppExeName}
SetupLogging=yes
ChangesAssociations=yes
VersionInfoVersion={#MyAppVersion}
VersionInfoCompany={#MyAppPublisher}
VersionInfoDescription=BGR Setup
VersionInfoProductName={#MyAppName}
VersionInfoProductVersion={#MyAppVersion}

[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na area de trabalho"; GroupDescription: "Atalhos adicionais:"; Flags: unchecked
Name: "fileassoc"; Description: "Associar arquivos .statblocks ao BGR"; GroupDescription: "Integracao ao sistema:"; Flags: unchecked

[Files]
Source: "dist\BGR\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Dirs]
Name: "{app}\dados_usuario"
Name: "{app}\dados_usuario\data"
Name: "{app}\dados_usuario\projetos"
Name: "{app}\dados_usuario\exportacoes"
Name: "{app}\dados_usuario\logs"

[Registry]
Root: HKCU; Subkey: "Software\Classes\{#MyAppAssocExt}\OpenWithProgids"; ValueType: string; ValueName: "{#MyAppAssocKey}"; ValueData: ""; Flags: uninsdeletevalue; Tasks: fileassoc
Root: HKCU; Subkey: "Software\Classes\{#MyAppAssocKey}"; ValueType: string; ValueName: ""; ValueData: "{#MyAppAssocName}"; Flags: uninsdeletekey; Tasks: fileassoc
Root: HKCU; Subkey: "Software\Classes\{#MyAppAssocKey}\DefaultIcon"; ValueType: string; ValueName: ""; ValueData: "{app}\{#MyAppExeName},0"; Tasks: fileassoc
Root: HKCU; Subkey: "Software\Classes\{#MyAppAssocKey}\shell\open\command"; ValueType: string; ValueName: ""; ValueData: """{app}\{#MyAppExeName}"" ""%1"""; Tasks: fileassoc

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; WorkingDir: "{app}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; WorkingDir: "{app}"; Tasks: desktopicon
Name: "{autoprograms}\{#MyAppName}\Abrir Pasta de Dados"; Filename: "{app}\dados_usuario\data"; WorkingDir: "{app}"
Name: "{autoprograms}\{#MyAppName}\Desinstalar {#MyAppName}"; Filename: "{uninstallexe}"

[Code]
procedure CurStepChanged(CurStep: TSetupStep);
var
  FindRec: TFindRec;
  SourceDir: string;
  TargetDir: string;
begin
  if CurStep = ssInstall then
  begin
    SourceDir := ExpandConstant('{app}\_internal\data');
    TargetDir := ExpandConstant('{app}\dados_usuario\data');
    if DirExists(SourceDir) then
    begin
      if FindFirst(SourceDir + '\*', FindRec) then
      begin
        try
          repeat
            if ((FindRec.Attributes and FILE_ATTRIBUTE_DIRECTORY) = 0) then
            begin
              if not FileExists(TargetDir + '\' + FindRec.Name) then
                FileCopy(SourceDir + '\' + FindRec.Name, TargetDir + '\' + FindRec.Name, False);
            end;
          until not FindNext(FindRec);
        finally
          FindClose(FindRec);
        end;
      end;
    end;
  end;
end;

[Messages]
brazilianportuguese.BeveledLabel=George Silva Alves
english.BeveledLabel=George Silva Alves

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Executar BGR"; Flags: nowait postinstall skipifsilent
