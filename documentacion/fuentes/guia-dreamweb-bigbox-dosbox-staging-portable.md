# DreamWeb — instalación y ejecución portable con DOSBox Staging

| Información | Detalle |
|---|---|
| Edición probada | Española Big Box, MS-DOS, cinco disquetes de 3,5 pulgadas |
| Ficha | [DreamWeb (Big Box)](https://www.pcgamearchive.org/juegos/dreamweb-bigbox/) |
| Conservación | [Preservación digital de DreamWeb](https://www.pcgamearchive.org/documentacion/preservacion/dreamweb-bigbox/) |
| Última prueba | 07/12/2026 |
| Resultado | Instalación, juego en castellano, música, efectos y persistencia de partidas validados |

DreamWeb puede ejecutarse con su instalador y ejecutable originales mediante DOSBox Staging 0.83.0, sin parches ni instalación de Windows 3.1. Esta guía permite construir un entorno propio con los medios de instalación que se posean legítimamente. No contiene archivos comerciales ni ofrece el paquete de juego para descarga.

## 1. Requisitos y punto de partida

- Windows compatible con la distribución Windows de [DOSBox Staging](https://www.dosbox-staging.org/releases/windows/), versión 0.83.0. Prueba realizada en un único anfitrión Windows del laboratorio; no se registró nuevamente la compilación ni se evaluó otro equipo.
- Cinco imágenes IMA de trabajo, `DREAMWEB_DISCO_01.IMA` a `DREAMWEB_DISCO_05.IMA`, de 1.474.560 bytes cada una. Comprobarlas con las huellas del documento de preservación. No modificar las imágenes maestras; la configuración probada monta copias de trabajo, no los originales.
- Espacio para el emulador, los medios y el juego instalado. El instalador exige 22.528 KB libres en C:; la distribución completa de referencia ocupa aproximadamente 257 MiB sin comprimir.
- Copia del runtime completo de DOSBox Staging, incluidos sus recursos. PCGA utilizó su base interna PCGA-DOS-MASTER v1.0.0.

## 2. Preparar la distribución

```text
dreamweb-bigbox/
├── Arrancar.bat
├── medios/
│   ├── DREAMWEB_DISCO_01.IMA ... DREAMWEB_DISCO_05.IMA
│   └── SHA256SUMS.txt
└── sistema/
    ├── configuracion/
    │   ├── dosbox.conf
    │   └── instalacion.conf
    ├── discos/          (C: virtual; inicialmente vacío)
    ├── emulador/        (distribución completa de DOSBox Staging)
    ├── drivers/
    ├── evidencias/
    ├── herramientas/
    └── MANIFEST-SHA256.csv  (al congelar el paquete)
```

Extrae el emulador en `sistema/emulador`. Para reproducir el modo portable de la base, crea allí un archivo vacío `dosbox-staging.conf`, inicia el runtime desde `sistema` y genera la configuración con `CONFIG -wc configuracion\dosbox.conf` en la consola DOS (crea previamente `configuracion`). Cierra el emulador. Usa la configuración completa generada, ajustando los valores de la tabla y conservando el resto de valores predeterminados. Copia el fichero a `instalacion.conf` antes de establecer los dos bloques de arranque.

| Sección | Parámetro | Valor probado |
|---|---|---|
| sdl | output / fullscreen | opengl / on |
| dosbox | machine / memsize / automount | svga_s3 / 16 / off |
| render | shader / aspect / integer_scaling | crt-auto / auto / auto |
| cpu | core / cputype | auto / auto |
| cpu | cpu_cycles / cpu_cycles_protected | 3000 / 60000 |
| sblaster | sbtype / sbbase / irq / dma / hdma | sb16 / 220 / 7 / 1 / 5 |
| sblaster | oplmode | auto |
| dos | xms / ems / umb / ver / keyboard_layout | on / on / on / 5.0 / es |
| mouse | builtin_dos_mouse_driver / mouse_capture | on / onclick |

No se aplicaron ajustes específicos de CPU, vídeo o audio respecto a la base. Se conservó MIDI `port`; no se comprobó un dispositivo MIDI externo ni se requiere recomendar uno para el procedimiento probado.

## 3. Configuración de instalación

Al final de `sistema/configuracion/instalacion.conf`, sustituye `[autoexec]` por el bloque siguiente. La instrucción `imgmount` debe ocupar una sola línea.

```ini
[autoexec]
@echo off
mount c ".\discos"
imgmount a "..\medios\DREAMWEB_DISCO_01.IMA" "..\medios\DREAMWEB_DISCO_02.IMA" "..\medios\DREAMWEB_DISCO_03.IMA" "..\medios\DREAMWEB_DISCO_04.IMA" "..\medios\DREAMWEB_DISCO_05.IMA" -t floppy
a:
cls
INSTALL.EXE
```

El lanzador establece `sistema` como directorio de trabajo: `discos` corresponde a C: y `../medios` contiene los cinco disquetes virtuales de A:. Mantén la numeración y el orden.

## 4. Configuración para jugar

Al final de `sistema/configuracion/dosbox.conf`, utiliza:

```ini
[autoexec]
@echo off
mount c ".\discos"
c:
cd \DREAMWEB
cls
DREAMWEB /I7
exit
```

El instalador ofrece el parámetro `/I7` para seleccionar la IRQ 7, coherente con la Sound Blaster 16 emulada. El juego no necesita montar A: para la ejecución ordinaria. `exit` cierra DOSBox al terminar el juego.

## 5. Lanzador en la raíz

Guarda el siguiente contenido como `Arrancar.bat`, junto a `sistema` y `medios`. Es el lanzador empleado en la distribución validada; no necesita rutas absolutas.

```bat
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
```

## 6. Instalación paso a paso

1. Haz doble clic en `Arrancar.bat` y elige 2. Confirma la instalación con S. Si ya hay partidas, copia `sistema/discos/DREAMWEB` antes de reinstalar.
2. El instalador original en castellano comprueba memoria convencional, EMS y espacio libre. En la prueba mostró 633 KB frente a 590 KB requeridos, 14.912 KB EMS frente a 3.072 KB y 256.000 KB libres frente a 22.528 KB.
3. Mantén `C:\DREAMWEB` como destino y pulsa Instalar.
4. Cada vez que solicite el siguiente disquete, pulsa Ctrl+F4 y confirma en el instalador. Continúa hasta que informe de instalación completa.
5. Pulsa OK y cierra DOSBox si queda en la consola. Volverás al menú.

## 7. Jugar y conservar partidas

Elige 1 en el lanzador. La introducción y el juego arrancan a pantalla completa con sonido. Guarda y recupera las partidas mediante las funciones propias del juego. Para respaldarlas sin conocer el nombre exacto de cada archivo de guardado, copia toda la carpeta `sistema/discos/DREAMWEB` con el juego cerrado. La opción 3 termina el menú.

## 8. Resultado de las pruebas

| Prueba | Resultado |
|---|---|
| Instalación original, cinco discos y cambios de soporte | Correcto |
| Introducción, gráficos 2D y textos en castellano | Correcto |
| Música y efectos, ratón, juego representativo | Correcto, confirmación del operador |
| Guardar, cerrar, arrancar y recuperar partida | Correcto |
| Menú y arranque directo | Correcto |
| Traslado a otra ubicación del mismo anfitrión | Correcto en la estructura de trabajo |
| Reinstalación completa en copia temporal | Correcto en la estructura de trabajo |
| Distribución final: arranque y acceso al instalador con rutas nuevas | Correcto |
| ZIP: extracción y cotejo de 1.851 archivos | Correcto; cero diferencias |

El alcance corresponde a una prueba representativa, no a una campaña completa. No se verificaron otro equipo físico, Windows 11 específicamente, preservación de partidas tras reinstalar, ni una ejecución posterior a la extracción del ZIP final. El cambio de estructura final se comprobó arrancando el juego y abriendo el instalador, sin repetir la instalación completa. Las pruebas de compatibilidad no acreditan por sí mismas identidad sectorial con todos los originales.

## 9. Empaquetar una copia propia

Cierra el juego y conserva una copia independiente de la carpeta completa. Un manifiesto CSV con rutas relativas a la raíz, tamaños y SHA-256 permite verificar el contenido; excluye el propio manifiesto. Genera el ZIP, calcula su SHA-256 externo y contrasta el inventario al extraerlo en otra ubicación. Los archivos mutables pueden cambiar cuando se juega; conserva una referencia congelada y usa otra copia para jugar.

La distribución de referencia del laboratorio se validó por tamaño y hash de los 1.851 archivos inventariados tras extraer el ZIP (1.852 archivos incluyendo el manifiesto). El resultado de esta guía es reproducible con medios propios; PC Game Archive no publica los binarios comerciales.
