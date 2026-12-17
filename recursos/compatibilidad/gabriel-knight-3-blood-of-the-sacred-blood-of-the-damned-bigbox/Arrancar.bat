@echo off
cd /d "%~dp0sistema"
emulador\86Box.exe -P "%~dp0sistema" -C "%~dp0sistema\configuracion\86box.cfg"
