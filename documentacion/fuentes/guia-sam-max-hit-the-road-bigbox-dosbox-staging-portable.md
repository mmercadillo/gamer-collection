# Sam & Max Hit the Road — instalación y ejecución portable con DOSBox Staging

| Información | Detalle |
|---|---|
| Edición probada | Big Box española, MS-DOS, siete disquetes HD de 3,5 pulgadas; LucasArts / Erbe Software, ref. 3PC1375 |
| Ficha | [Sam & Max Hit the Road (Big Box)](https://www.pcgamearchive.org/juegos/sam-max-hit-the-road-bigbox/) |
| Conservación | [Preservación digital de los siete disquetes](https://www.pcgamearchive.org/documentacion/preservacion/sam-max-hit-the-road-bigbox/) |
| Última prueba | 28/12/2026 |
| Resultado | Funcional con emulación. Arranque automático, introducción, audio, juego y guardado/carga comprobados |

La edición en disquetes conservada por PC Game Archive se ha instalado mediante DOSBox Staging 0.83.0. El resultado es un entorno autónomo que conserva los medios de instalación y permite jugar con un doble clic, sin abrir la consola DOS ni instalar el juego en el Windows anfitrión. Esta guía describe el procedimiento para reproducirlo con medios propios; no incluye ni ofrece las imágenes del juego ni el paquete interno.

## 1. Identificar la edición y preparar los requisitos

- Entorno probado: Microsoft Windows 10 Pro 22H2 (64 bits), compilación 19045, sobre un único equipo anfitrión del laboratorio. No se registró el hardware exacto ni se probó Windows 11 u otro anfitrión.
- [DOSBox Staging para Windows](https://www.dosbox-staging.org/releases/windows/), versión 0.83.0, con sus archivos auxiliares, bibliotecas y recursos. En el laboratorio se utilizó una copia de PCGA-DOS-MASTER v1.0.0; no se arrancó el máster.
- Siete imágenes IMA de trabajo, `SAMNMAX_DISCO_01.IMA` a `SAMNMAX_DISCO_07.IMA`, de 1.474.560 bytes por imagen, 10.321.920 bytes en total. Comprueba los SHA-256 publicados en el documento de preservación antes de utilizar las copias.
- Requisitos originales de esta edición: MS-DOS 3.1 o superior, 286, VGA de 256 colores y disco duro. La caja indica 580 KB de memoria convencional libre (el README indica 570 K) y recomienda 2 MB de EMS. No confundir memoria convencional con RAM total emulada. El entorno probado configura 16 MB, XMS, EMS y UMB.
- Espacio suficiente para el runtime completo, las imágenes y el juego instalado. El paquete de referencia comprimido ocupa 55.449.904 bytes; reserva espacio adicional para su extracción y archivos de partida.

## 2. Estructura portable y configuración base

Prepara el directorio de trabajo con esta distribución. La raíz contiene únicamente el lanzador y las dos carpetas técnicas principales. No utilices el máster de conservación para instalar o jugar.

```text
sam-max-hit-the-road-bigbox/
├── Arrancar.bat
├── medios/
│   ├── SAMNMAX_DISCO_01.IMA ... SAMNMAX_DISCO_07.IMA
│   └── SHA256SUMS.txt (manifiesto de los medios)
└── sistema/
    ├── configuracion/
    │   └── dosbox.conf
    ├── discos/ (C: virtual; inicialmente vacío)
    ├── emulador/
    └── MANIFEST-SHA256.csv (al congelar el portable)
```

Extrae la distribución completa de DOSBox Staging en `sistema/emulador`. Para reproducir la base portable, crea en esa carpeta un fichero vacío llamado `dosbox-staging.conf`. Desde `sistema`, inicia `emulador\dosbox.exe --working-dir "."` y, desde la consola DOS, genera la configuración con `CONFIG -wc configuracion\dosbox.conf` (la carpeta `configuracion` debe existir). Después cierra DOSBox y conserva el resto de parámetros de la configuración generada.

Estos son los valores relevantes de la configuración efectiva cotejada tras restaurar el paquete.

| Sección | Parámetro | Valor |
|---|---|---|
| sdl | output / fullscreen / fullscreen_mode | opengl / on / standard |
| dosbox | machine / memsize / automount | svga_s3 / 16 / off |
| render | shader / aspect / integer_scaling | crt-auto / auto / auto |
| render | brightness / contrast | 45 / 65 |
| cpu | core / cputype | auto / auto |
| cpu | cpu_cycles / cpu_cycles_protected | 3000 / 60000 |
| mouse | mouse_capture / builtin_dos_mouse_driver | onclick / on |
| mixer | rate / blocksize / prebuffer | 48000 / 1024 / 25 |
| mixer | compressor / denoiser | on / on |
| sblaster | sbtype / sbbase / irq / dma / hdma | sb16 / 220 / 7 / 1 / 5 |
| sblaster | sb_filter / oplmode | modern / auto |
| midi | mididevice / mpu401 | port / intelligent |
| dos | xms / ems / umb / ver / keyboard_layout | on / on / on / 5.0 / es |

El controlador de ratón DOS integrado y la tarjeta Sound Blaster 16 emulada proporcionan el entorno de interacción y audio de referencia. Se confirmó la reproducción de audio; no se acreditó el modo exacto de música seleccionado dentro del instalador ni una prueba con dispositivos MIDI externos.

### Voces y diferencias entre la edición en disquetes y la edición CD-ROM

En la edición Big Box española de siete disquetes que conserva PC Game Archive, el operador confirmó que la introducción grabada contiene voces digitalizadas, mientras que los diálogos del tramo de juego representativo aparecen mediante texto. **Es el comportamiento original de la edición en disquetes, no un fallo de DOSBox ni de la Sound Blaster emulada.** No es necesario modificar la configuración de sonido por esta diferencia.

La edición en CD-ROM, conocida como *Talkie*, incorpora voces en los diálogos a lo largo de la aventura. La versión en disquetes reserva las voces grabadas para la introducción; el resto de conversaciones se presenta en pantalla como texto. Esta distinción coincide con las descripciones externas de [MobyGames (reseña de la versión DOS)](https://www.mobygames.com/game/745/sam-max-hit-the-road/user-review/2681528/) y [Retro Archives (comparación con la edición CD-ROM)](https://retroarchives.fr/sam-max-hit-the-road/), consultadas el 28/12/2026. La observación de la edición española es evidencia propia del laboratorio; la comparación con el CD-ROM es documental y no implica que PC Game Archive haya probado esa edición.

## 3. Instalar desde los siete disquetes

Para una instalación nueva, separa el arranque de instalación del arranque de juego. Guarda una copia de la configuración como `sistema/configuracion/instalacion.conf` y utiliza en ella el bloque inicial que se empleó para situarse en A:. La instrucción `imgmount` debe ocupar una sola línea.

```ini
[autoexec]
@echo off
mount c ".\discos"
imgmount a "..\medios\SAMNMAX_DISCO_01.IMA" "..\medios\SAMNMAX_DISCO_02.IMA" "..\medios\SAMNMAX_DISCO_03.IMA" "..\medios\SAMNMAX_DISCO_04.IMA" "..\medios\SAMNMAX_DISCO_05.IMA" "..\medios\SAMNMAX_DISCO_06.IMA" "..\medios\SAMNMAX_DISCO_07.IMA" -t floppy
a:
cls
```

1. Comprueba que `sistema/discos` está vacío si partes de una instalación nueva. Desde la carpeta `sistema`, ejecuta `emulador\dosbox.exe --working-dir "." -conf "configuracion\instalacion.conf"`. Debes llegar a A: con los siete disquetes en el orden indicado.
2. En la consola DOS, ejecuta `DIR` para comprobar que el primer disco contiene `INSTALL.EXE` y el fragmento `SAMNMAX.001`. Inicia `INSTALL.EXE` y selecciona la instalación en el disco duro virtual, `C:\SAMNMAX`.
3. Sigue las instrucciones del instalador. Para los cambios de disquete de DOSBox Staging, usa Ctrl+F4 cuando se solicite el siguiente soporte y confirma según la pantalla. No avances dos discos por una sola solicitud. El laboratorio confirmó que el juego quedó instalado; no se conserva una transcripción individual de cada solicitud de disco.
4. Si necesitas ajustar el sonido, el README original indica ejecutar `INSTALL` y abrir la opción de configuración de tarjetas de sonido. Utiliza un modo compatible con la SB16 emulada (puerto 220, IRQ 7, DMA 1), respetando las opciones que ofrezca el programa. No se documentó la selección exacta efectuada en esta sesión.
5. Comprueba que el fichero `C:\SAMNMAX\SAMNMAX.EXE` existe. Cierra DOSBox antes de configurar el arranque directo.

El montaje probado utiliza las copias de trabajo y no incorpora el parámetro `-ro`. No montes las imágenes maestras originales. No reinstales sobre una partida existente sin respaldar previamente la carpeta `sistema/discos/SAMNMAX`. La separación de configuración descrita permite preparar una instalación propia sin comprometer el arranque ordinario; la reinstalación desde el paquete congelado no se ha repetido.

## 4. Configurar el arranque automático del juego

En `sistema/configuracion/dosbox.conf`, sustituye la sección `[autoexec]` completa por la configuración final validada. Mantiene montados los siete disquetes de trabajo.

```ini
[autoexec]
@echo off
mount c ".\discos"
imgmount a "..\medios\SAMNMAX_DISCO_01.IMA" "..\medios\SAMNMAX_DISCO_02.IMA" "..\medios\SAMNMAX_DISCO_03.IMA" "..\medios\SAMNMAX_DISCO_04.IMA" "..\medios\SAMNMAX_DISCO_05.IMA" "..\medios\SAMNMAX_DISCO_06.IMA" "..\medios\SAMNMAX_DISCO_07.IMA" -t floppy
c:
cd \SAMNMAX
cls
SAMNMAX.EXE
exit
```

En vez de quedar en A: a la espera de un comando, DOSBox entra en `C:\SAMNMAX` y ejecuta el juego original. Al terminar el juego, la orden `exit` cierra el emulador.

## 5. Lanzador en el directorio raíz

Crea `Arrancar.bat` junto a `sistema` y `medios`, con el contenido exacto del lanzador validado:

```bat
@echo off
cd /d "%~dp0sistema"
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\dosbox.conf"
```

`%~dp0` localiza la carpeta del BAT con independencia de la ruta desde la que se inicie. Así se mantiene `sistema` como directorio de trabajo y las rutas `discos`, `configuracion` y `../medios` se resuelven sin depender de un directorio fijo del anfitrión.

Para jugar, haz doble clic en `Arrancar.bat`: no hay menú ni comandos adicionales. Si quieres conservar tus partidas, respalda la carpeta `sistema/discos/SAMNMAX` con DOSBox cerrado. Utiliza una copia mutable del paquete para jugar.

## 6. Validación funcional y alcance

| Prueba | Resultado |
|---|---|
| Instalación y ejecutable original | Correctos |
| Arranque e introducción | Correctos |
| Reproducción de audio | Correcta |
| Voces de la introducción | Audibles, correctas según la grabación del operador |
| Diálogos durante el juego | Textos, sin voces en el tramo probado; comportamiento de la edición en disquetes |
| Jugabilidad y controles | Correctos, sin incidencias notificadas |
| Guardado y recuperación de partidas | Correctos según confirmación global del operador |
| Lanzador en raíz y arranque automático | Correctos |
| Traslado a otro directorio | Correcto, mismo anfitrión |
| Arranque y juego desde el RAR restaurado | Correctos |
| Campaña completa, joystick/gamepad, MIDI externo y otros anfitriones | No probados |

Las pruebas se realizaron en la edición española de siete disquetes, no en la edición CD-ROM ni en otras reediciones. La validación audiovisual y funcional es representativa: se acreditaron las voces de la introducción y el diálogo textual durante el juego; no se han certificado individualmente todos los efectos, canciones ni escenas. Tampoco se verificó la instalación nativa en versiones de Windows actuales.

## 7. Integridad, restauración y custodia

Tras comprobar el funcionamiento y trasladar una copia a otra ruta, se cerró DOSBox y se congeló la referencia v1.0.0.

| Control | Resultado |
|---|---|
| Manifiesto global `sistema/MANIFEST-SHA256.csv` | 899 archivos, rutas relativas, tamaños y SHA-256 |
| Archivos totales (incluido el manifiesto) | 900 |
| Paquete de referencia | RAR, 55.449.904 bytes |
| Extracción y cotejo de archivos | 900/900 presentes; 899/899 verificados; 0 discrepancias |
| Funcionamiento tras la extracción | Correcto |
| SHA-256 del paquete en el servidor | Coincidente, verificado el 28/12/2026 |

Para verificar tu propia distribución, genera el manifiesto relativo a la raíz excluyendo el propio CSV, comprime con el emulador cerrado y calcula el SHA-256 del paquete. Extrae una copia independiente y coteja los archivos por tamaño y SHA-256 antes de arrancarla. Verifica también el SHA-256 del paquete en el destino de custodia. La referencia de este caso quedó restaurada, probada y custodiada en el servidor del archivo. No se acredita una copia de seguridad independiente ni una validación en otro ordenador.
