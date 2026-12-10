# Leather Goddesses of Phobos! 2 — instalación y ejecución portable con DOSBox Staging

| Información | Detalle |
|---|---|
| Edición probada | Big Box para MS-DOS, 19 disquetes de 3,5 pulgadas (720 KiB) |
| Ficha | [Leather Goddesses of Phobos! 2](https://www.pcgamearchive.org/juegos/leather-goddesses-of-phobos-2-bigbox/) |
| Conservación | [Preservación digital de los 19 disquetes](https://www.pcgamearchive.org/documentacion/preservacion/leather-goddesses-of-phobos-2-bigbox/) |
| Última prueba | 10/12/2026 |
| Resultado | Funcional con emulación; interferencias localizadas en la voz en off de la introducción |

La edición conservada se instaló desde sus 19 imágenes sectoriales con el instalador original en castellano (versión de distribución 1.01). El juego se ejecuta en DOSBox Staging 0.83.0 sin parches ni Windows 3.1. La introducción, la música, el juego representativo y el guardado y recuperación de partidas se comprobaron en el laboratorio. Esta guía permite reproducir el entorno con medios propios; no se distribuyen archivos comerciales ni el paquete interno.

## 1. Requisitos y punto de partida

- Windows compatible con la distribución Windows de [DOSBox Staging](https://www.dosbox-staging.org/releases/windows/) 0.83.0. Las pruebas de instalación, compatibilidad, jugabilidad y portabilidad se realizaron sobre un único equipo anfitrión con Microsoft Windows 10 Pro 22H2 (64 bits), compilación 19045. No se registró el hardware exacto del equipo ni se realizaron pruebas en un segundo anfitrión.
- 19 copias de trabajo `LGOP2_DISCO_01.IMA` a `LGOP2_DISCO_19.IMA`, de 737.280 bytes cada una, con `SHA256SUMS.txt`. Comprobar las huellas contra el manifiesto de preservación. No trabajar sobre los maestros.
- El instalador solicita 15 MB libres; reservar espacio adicional para los medios y el runtime. La distribución de referencia ocupa 139.744.325 bytes en archivos.
- Runtime completo, con bibliotecas, recursos y licencias. Se utilizó una copia de la base interna PCGA-DOS-MASTER v1.0.0.

## 2. Preparar la distribución

```text
leather-goddesses-of-phobos-2-bigbox/
├── Arrancar.bat
├── MANIFEST-SHA256.csv (al congelar el portable)
├── medios/
│   ├── LGOP2_DISCO_01.IMA ... LGOP2_DISCO_19.IMA
│   └── SHA256SUMS.txt
└── sistema/
    ├── configuracion/
    │   ├── dosbox.conf
    │   └── instalacion.conf
    ├── discos/ (C: virtual; inicialmente vacío)
    ├── emulador/
    ├── drivers/
    ├── evidencias/
    └── herramientas/
```

Extrae el runtime en `sistema/emulador`. Para reproducir la base, crea allí `dosbox-staging.conf` vacío, crea `sistema/configuracion` y arranca desde `sistema` con `emulador\dosbox.exe --working-dir "."`. En la consola DOS genera la configuración con `CONFIG -wc configuracion\dosbox.conf` y cierra DOSBox. Conserva la configuración completa y aplica los valores siguientes; duplica el fichero como `instalacion.conf` antes de cambiar los bloques de arranque. No se necesita un sistema Windows invitado.

| Sección | Parámetro | Valor de referencia |
|---|---|---|
| sdl | output / fullscreen | opengl / on |
| dosbox | machine / memsize / automount | svga_s3 / 16 / off |
| render | shader / aspect | crt-auto / auto |
| cpu | core / cputype | auto / auto |
| cpu | cpu_cycles / cpu_cycles_protected | 3000 / 60000 |
| sblaster | sbtype / sbbase / irq / dma / hdma | sb16 / 220 / 7 / 1 / 5 |
| sblaster | sb_filter | modern |
| midi | mididevice | port |
| dos | xms / ems / umb / ver / keyboard_layout | on / on / on / 5.0 / es |
| mouse | builtin_dos_mouse_driver | on |

La selección de música FM no requiere ROM de Roland ni un dispositivo MIDI externo. Se mantuvo la configuración de referencia después de las pruebas de audio.

## 3. Configuración de instalación

Al final de `sistema/configuracion/instalacion.conf`, sustituye `[autoexec]` por el bloque siguiente. La instrucción `imgmount` debe ocupar una sola línea, con los 19 disquetes en orden y protección de escritura.

```ini
[autoexec]
@echo off
mount c ".\discos"
imgmount a "..\medios\LGOP2_DISCO_01.IMA" "..\medios\LGOP2_DISCO_02.IMA" "..\medios\LGOP2_DISCO_03.IMA" "..\medios\LGOP2_DISCO_04.IMA" "..\medios\LGOP2_DISCO_05.IMA" "..\medios\LGOP2_DISCO_06.IMA" "..\medios\LGOP2_DISCO_07.IMA" "..\medios\LGOP2_DISCO_08.IMA" "..\medios\LGOP2_DISCO_09.IMA" "..\medios\LGOP2_DISCO_10.IMA" "..\medios\LGOP2_DISCO_11.IMA" "..\medios\LGOP2_DISCO_12.IMA" "..\medios\LGOP2_DISCO_13.IMA" "..\medios\LGOP2_DISCO_14.IMA" "..\medios\LGOP2_DISCO_15.IMA" "..\medios\LGOP2_DISCO_16.IMA" "..\medios\LGOP2_DISCO_17.IMA" "..\medios\LGOP2_DISCO_18.IMA" "..\medios\LGOP2_DISCO_19.IMA" -t floppy -ro
a:
```

El lanzador establece `sistema` como directorio de trabajo. DOSBox Staging mostró un aviso de obsolescencia de `IMGMOUNT`, pero el montaje funcionó; se conserva la sintaxis efectivamente probada. El instalador se inicia manualmente con `INSTALL.EXE` desde A:.

## 4. Instalación desde los disquetes

1. Abre `Arrancar.bat`, elige 2 y confirma con S. Comprueba con `DIR` que A: contiene `INSTALL.EXE`, `INSTALL.DAT`, `DISK.ID`, `LGOPFILE.RED` y `LGOP2.001`.
2. Ejecuta `INSTALL.EXE`. El instalador en castellano indica una necesidad de 15 MB. Selecciona la unidad C: y acepta `C:\LGOP2` como destino.
3. Inicia la instalación. Cuando se solicite el siguiente disco, pulsa una vez Ctrl+F4 y sigue la indicación de la pantalla (en la solicitud observada, cualquier tecla salvo ESC; si pide Y, pulsa Y e INTRO). No avances más de un disco por solicitud.
4. Tras la copia, descompresión y verificación, selecciona **Ad-Lib, SoundBlaster, o compatible** para música y **SoundBlaster o Thunder Board** para sonido digital. Se utiliza la SB16 emulada A220, IRQ 7, DMA 1.
5. Al finalizar, pulsa INTRO. El comando original para iniciar es `LGOP2` desde `C:\LGOP2`. Cierra DOSBox con `EXIT` cuando regreses a la consola.

Si reinstalas sobre un entorno existente, conserva previamente la carpeta completa `sistema/discos/LGOP2` para proteger las partidas.

## 5. Configuración para jugar

En `sistema/configuracion/dosbox.conf`, utiliza:

```ini
[autoexec]
@echo off
mount c ".\discos"
c:
cd \LGOP2
cls
call LGOP2.BAT
exit
```

El lanzador original `LGOP2.BAT` llama al motor del juego (MADE.EXE); se utiliza sin sustituir el ejecutable. No se montan disquetes durante la ejecución ordinaria. Al terminar el juego se cierra DOSBox.

## 6. Lanzador en la raíz

Guarda este contenido como `Arrancar.bat` junto a `sistema` y `medios`. Es el lanzador validado en la sesión, con rutas relativas, directorio de trabajo propio y confirmación de reinstalación.

```bat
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
```

En la copia de referencia se retiraron los archivos residuales de Windows 3.1, capturas e históricos de una base reutilizada, el lanzador duplicado y el manifiesto heredado. Se conservaron los diez archivos instalados del juego y los componentes propios del runtime. No elimines bibliotecas ni recursos necesarios.

## 7. Jugar y conservar partidas

Elige 1 para jugar. La introducción muestra textos en castellano y arranca a pantalla completa. La partida guardada durante la prueba generó `sistema/discos/LGOP2/G12.SAV` (141.688 bytes). Se comprobó el guardado, cierre, nuevo arranque y recuperación en una copia temporal. Para respaldar tus partidas, copia los archivos SAV o toda la carpeta `LGOP2` con DOSBox cerrado. La opción 3 cierra el menú. Utiliza una copia mutable del portable para jugar.

## 8. Validación audiovisual y funcional

| Prueba | Resultado |
|---|---|
| Instalación original desde 19 disquetes | Correcta; instalador finalizado |
| Introducción y gráficos 2D | Correctos en el tramo observado |
| Música FM | Correcta |
| Voces digitalizadas | Correctas con limitaciones: ruido en voz en off inicial; voz femenina posterior clara |
| Interacción y juego representativo | Correctos según operador |
| Guardar, cerrar, arrancar y recuperar | Correcto |
| Menú, ejecución directa y acceso al instalador | Correctos |
| Traslado a otra ruta con espacios | Correcto en el mismo anfitrión |
| Otro anfitrión Windows | No probado |
| Campaña completa / gamepad | No probados |

Se investigaron las interferencias de la voz en off. Aumentar los ciclos de 3000 a 6000 y cambiar el filtro a `auto` no produjo mejora perceptible; emular Sound Blaster 2.0 empeoró el resultado. Durante el juego, la voz femenina se oyó correctamente. Se conservó la configuración SB16 original, sin incorporar cambios experimentales. El origen del ruido no está determinado; no se atribuye de forma concluyente a las grabaciones originales. No se acreditaron por separado todos los efectos sonoros ni una campaña completa.

## 9. Integridad, portabilidad y custodia

La copia de trabajo se trasladó a una ruta temporal con espacios y se probaron las tres opciones del lanzador. No se repitió la instalación completa desde el menú final: se verificaron el montaje y el directorio del primer disco. Las partidas de prueba no se incorporaron a la referencia congelada.

| Control | Resultado |
|---|---|
| Imágenes IMA después de las pruebas | 19/19 SHA-256 coincidentes; 14.008.320 bytes |
| Manifiesto global | 694 archivos, 139.644.065 bytes, rutas relativas |
| Cotejo del manifiesto antes del empaquetado | 694/694 correctos, cero discrepancias |
| Paquete interno v1.0.0 | RAR5, 59.391.729 bytes |
| Prueba de integridad interna del RAR | Correcta |
| SHA-256 de la copia en servidor | Coincidente |

Para congelar una copia propia, cierra el emulador, genera un manifiesto con rutas relativas, tamaños y SHA-256 (excluye el propio manifiesto), verifica sus entradas y comprime la carpeta. Calcula un SHA-256 externo del archivo comprimido y contrástalo al copiarlo. En este caso el manifiesto se situó en la raíz, excepción a la ubicación estándar en `sistema/`; no se reorganiza la referencia ya congelada. Quedan pendientes la extracción independiente del RAR final con cotejo de todos los archivos y arranque, la prueba en otro equipo y la acreditación de una copia de seguridad independiente. La portabilidad comprobada corresponde al mismo anfitrión.
