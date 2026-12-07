@echo off
setlocal
cd /d "%~dp0sistema"
title PC Game Archive - DreamWeb (1994)
color 0B

:MENU
cls
echo ==================================================
echo                  PC GAME ARCHIVE
echo ==================================================
echo.
echo                  DREAMWEB (1994)
echo                   Edicion Big Box
echo.
echo --------------------------------------------------
echo.
echo   [1] Jugar a DreamWeb
echo   [2] Instalar DreamWeb desde los disquetes
echo   [3] Salir
echo.
echo --------------------------------------------------
echo                 pcgamearchive.org
echo ==================================================
echo.
choice /c 123 /n /m "Selecciona una opcion: "
if errorlevel 3 goto SALIR
if errorlevel 2 goto INSTALAR
if errorlevel 1 goto JUGAR

:JUGAR
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\dosbox.conf"
goto MENU

:INSTALAR
cls
echo ==================================================
echo              INSTALACION DE DREAMWEB
echo ==================================================
echo.
echo ATENCION: La reinstalacion puede sobrescribir
echo archivos del juego y partidas guardadas.
echo.
echo Utiliza Ctrl+F4 cuando se solicite otro disquete.
echo.
choice /c SN /n /m "Deseas continuar? (S/N): "
if errorlevel 2 goto MENU
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\instalacion.conf"
goto MENU

:SALIR
endlocal
exit /b 0
