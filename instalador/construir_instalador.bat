@echo off
setlocal
cd /d "%~dp0"
title Construir instalador - Diagnostico de PC y juegos
echo.
echo  Construir el instalador de "Diagnostico de PC y juegos"
echo  ------------------------------------------------------
echo.

for %%F in (diagnostico_bios.pyw icono.ico instalador.iss instalado.txt) do (
  if not exist "%%F" (
    echo  Falta el archivo %%F en esta carpeta.
    echo  Pone diagnostico_bios.pyw y el LEEME junto a este .bat y volve a ejecutarlo.
    echo  (Lo normal es que el instalador lo arme GitHub solo; este .bat es para armarlo en tu PC.)
    goto :fin
  )
)

call :buscar_iscc
if defined ISCC goto :compilar

echo  Para armar el instalador hace falta Inno Setup 6 - gratis para uso personal, sitio oficial jrsoftware.org
where winget >nul 2>nul
if errorlevel 1 (
  echo  No encontre winget. Bajalo e instalalo desde https://jrsoftware.org/isdl.php y volve a ejecutar este archivo.
  start "" "https://jrsoftware.org/isdl.php"
  goto :fin
)
choice /C SN /M "  Instalarlo ahora con winget"
if errorlevel 2 goto :fin
winget install --id JRSoftware.InnoSetup -e -s winget --accept-package-agreements --accept-source-agreements
call :buscar_iscc
if not defined ISCC (
  echo  No pude encontrar Inno Setup despues de instalarlo. Cerra esta ventana y volve a ejecutar el archivo.
  goto :fin
)

:compilar
if not exist "runtime\python.exe" (
  echo  Armando el Python portatil que va dentro del instalador...
  python "%~dp0..\tools\armar_runtime.py" runtime
  if errorlevel 1 (
    echo  No se pudo armar el Python portatil. Hace falta Python 3.10 o mas nuevo instalado en esta PC.
    goto :fin
  )
)
set "VER="
for /f "tokens=3" %%v in ('findstr /b /c:"VERSION = " diagnostico_bios.pyw') do set "VER=%%~v"
if not defined VER (
  echo  No pude leer la version del programa en diagnostico_bios.pyw.
  goto :fin
)
echo  Version del programa: %VER%
echo  Compilando con: %ISCC%
"%ISCC%" /Q /DMyAppVersion=%VER% instalador.iss
if errorlevel 1 (
  echo.
  echo  Fallo la compilacion. Mandame lo que aparece arriba.
  goto :fin
)
echo.
echo  Listo: salida\Instalar_DiagnosticoPC_v%VER%.exe
start "" explorer "%~dp0salida"
goto :fin

:buscar_iscc
set "ISCC="
for %%P in ("%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" "%ProgramFiles%\Inno Setup 6\ISCC.exe" "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" "%ProgramFiles%\Inno Setup 7\ISCC.exe" "%LOCALAPPDATA%\Programs\Inno Setup 7\ISCC.exe") do (
  if exist %%P set "ISCC=%%~P"
)
exit /b 0

:fin
echo.
pause
