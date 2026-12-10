@echo off
setlocal
cd /d "%~dp0"
title PC Game Archive - Leather Goddesses of Phobos 2

:MENU
cls
echo ================================================
echo               PC GAME ARCHIVE
echo        Leather Goddesses of Phobos 2
echo ================================================
echo.
echo   1. Jugar
echo   2. Instalacion original (19 disquetes)
echo   3. Salir
echo.
echo ================================================
echo.
choice /C 123 /N /M "Selecciona una opcion [1-3]: "
if errorlevel 3 goto SALIR
if errorlevel 2 goto INSTALAR
if errorlevel 1 goto JUGAR

:JUGAR
pushd "%~dp0sistema"
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\dosbox.conf"
popd
goto MENU

:INSTALAR
cls
echo ATENCION: La reinstalacion puede sobrescribir
echo archivos del videojuego instalado.
echo.
choice /C SN /N /M "Deseas continuar? [S/N]: "
if errorlevel 2 goto MENU
pushd "%~dp0sistema"
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\instalacion.conf"
popd
goto MENU

:SALIR
endlocal
exit /b
