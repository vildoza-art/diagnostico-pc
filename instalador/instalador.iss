; Instalador de "Diagnóstico de PC y juegos" (Inno Setup 6). Lo compila GitHub (publicar.yml) o construir_instalador.bat.
; Trae su propio Python (carpeta runtime, con tkinter, pystray y Pillow): la PC no necesita tener Python instalado.
#ifndef MyAppVersion
  #define MyAppVersion "0.0.0"
#endif
#define MyAppName "Diagnóstico de PC y juegos"

[Setup]
AppId={{A5492B13-0779-4385-96BC-2D8850F3E240}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher=Vildoza
DefaultDirName={autopf}\DiagnosticoPC
DisableDirPage=yes
DisableProgramGroupPage=yes
PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=salida
OutputBaseFilename=Instalar_DiagnosticoPC_v{#MyAppVersion}
SetupIconFile=icono.ico
UninstallDisplayIcon={app}\icono.ico
UninstallDisplayName={#MyAppName}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
MinVersion=10.0.17763
CloseApplications=yes

[Languages]
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "escritorio"; Description: "Crear un acceso directo en el escritorio"; GroupDescription: "Accesos directos:"

[Files]
Source: "diagnostico_bios.pyw"; DestDir: "{app}"; Flags: ignoreversion
Source: "runtime\*"; DestDir: "{app}\runtime"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "icono.ico"; DestDir: "{app}"; Flags: ignoreversion
Source: "instalado.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "LEEME - Diagnostico de PC y juegos.txt"; DestDir: "{app}"; Flags: ignoreversion skipifsourcedoesntexist
Source: "LICENSE"; DestDir: "{app}"; DestName: "LICENCIA.txt"; Flags: ignoreversion skipifsourcedoesntexist

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\runtime\pythonw.exe"; Parameters: """{app}\diagnostico_bios.pyw"""; WorkingDir: "{app}"; IconFilename: "{app}\icono.ico"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\runtime\pythonw.exe"; Parameters: """{app}\diagnostico_bios.pyw"""; WorkingDir: "{app}"; IconFilename: "{app}\icono.ico"; Tasks: escritorio

[Run]
Filename: "{app}\runtime\pythonw.exe"; Parameters: """{app}\diagnostico_bios.pyw"""; WorkingDir: "{app}"; Description: "Abrir {#MyAppName}"; Flags: postinstall nowait skipifsilent

[UninstallRun]
Filename: "{sys}\schtasks.exe"; Parameters: "/Delete /TN DiagnosticoPC /F"; Flags: runhidden; RunOnceId: "QuitarInicio"

[UninstallDelete]
Type: filesandordirs; Name: "{app}\runtime"
Type: files; Name: "{app}\*.nuevo"

[Code]
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if CurUninstallStep = usPostUninstall then
    MsgBox('Se quitó el programa. Tus informes y ajustes quedaron en C:\DiagnosticoPC: si no los querés, borrá esa carpeta a mano.',
           mbInformation, MB_OK);
end;
