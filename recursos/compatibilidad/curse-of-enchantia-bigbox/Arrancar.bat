@echo off
cd /d "%~dp0sistema"
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\dosbox.conf"
