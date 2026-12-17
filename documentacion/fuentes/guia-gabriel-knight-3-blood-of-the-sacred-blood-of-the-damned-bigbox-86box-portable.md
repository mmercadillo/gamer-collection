# Gabriel Knight 3 — instalación y ejecución con Windows 98 SE y 86Box

| Información | Detalle |
|---|---|
| Edición probada | Gabriel Knight 3: Blood of the Sacred, Blood of the Damned — Big Box, tres CD-ROM |
| Ficha | [Gabriel Knight 3](https://www.pcgamearchive.org/juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/) |
| Conservación | [Preservación digital de los tres CD-ROM](https://www.pcgamearchive.org/documentacion/preservacion/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/) |
| Última prueba | 16/12/2026 |
| Resultado | Funcional con limitaciones de audio: visualización y fluidez satisfactorias; no validado de principio a fin |
| Portabilidad | Comprobada mediante traslado en el mismo anfitrión; no acreditada entre ordenadores |

Gabriel Knight 3 se instaló desde las imágenes obtenidas de la edición física conservada por PC Game Archive. Frente a la ejecución directa en Windows actuales, esta solución reproduce un PC de finales de los noventa con Windows 98 SE, una tarjeta S3 y una aceleradora 3dfx Voodoo2. No es una ejecución nativa ni una garantía de funcionamiento con cualquier PC moderno.

La guía documenta los resultados de la sesión del laboratorio, proporciona los parámetros reproducibles y distingue las limitaciones funcionales de las dependencias del equipo físico. La visualización y la fluidez del juego fueron plenamente satisfactorias; el audio funciona, pero su calidad no es perfecta. No se distribuye el portable interno, las imágenes comerciales, Windows ni sus ROM.

## 1. Requisitos y entorno anfitrión

La etiqueta de esta edición especifica Windows 95/98, Pentium 166 (Pentium 233 sin aceleración 3D), 32 MB de RAM, CD-ROM 4x, color de 16 bits, tarjeta PCI de vídeo con 4 MB y tarjeta de sonido compatible con Windows. Son requisitos del equipo de la época, no del PC anfitrión que ejecuta 86Box.

| Componente del anfitrión | Equipo probado |
|---|---|
| Sistema operativo | Microsoft Windows 10 Pro 22H2, compilación 19045, 64 bits |
| Procesador | AMD Ryzen 5 PRO 4650U con Radeon Graphics |
| Memoria | 16 GB de RAM |
| Emulador | 86Box 6.0, build 9001 |
| Otros sistemas y equipos | No ensayados |

La configuración de referencia parte del entorno [Windows 98 SE con 86Box: configuración y aceleración 3dfx](https://www.pcgamearchive.org/documentacion/tecnica/windows-98-se-86box-portable/). Utiliza una copia de ese entorno, no el máster congelado.

## 2. Perfil específico de Gabriel Knight 3

El perfil de ejecución de Gabriel Knight 3 utiliza el fichero `sistema/configuracion/86box.cfg`. Si partes del entorno Windows 98 SE de referencia, ajusta la máquina a los valores indicados en esta tabla, en particular el Pentium II Deschutes a 233,33 MHz y los cuatro hilos de renderizado de la Voodoo2.

| Componente | Configuración validada |
|---|---|
| Invitado | Windows 98 SE |
| Placa | ABIT BX6, Intel 440BX |
| CPU | Pentium II Deschutes, 233,33 MHz; multiplicador 3,5 |
| CPU/FPU/PIT | Dynarec habilitado, FPU interna, PIT 1 |
| RAM invitada | 128 MB (131.072 KiB) |
| Vídeo primario | S3 ViRGE/GX2 AGP, 4 MB; BIOS stealth3d_4000_agp |
| 3D | 3dfx Voodoo2 12 MB; framebuffer 4 MB y dos unidades de textura de 4 MB |
| Render 3dfx | 4 hilos |
| Audio | Sound Blaster 16; FM ymfm, base 220h, IRQ 7, DMA 1/5 |
| Entrada | Teclado y ratón PS/2 |
| Disco virtual | WIN98SE.img, IDE 0:0, geometría 63/16/16000, perfil 1997_5400rpm |
| CD-ROM | ATAPI, IDE 1:0 |
| Visualización | qt_software, relación 4:3, DPI 0, redimensionado habilitado |
| Ganancia de sonido | 10 |

No extrapoles los requisitos del Pentium emulado al procesador moderno. La emulación de la CPU, el vídeo 2D y la Voodoo2 impone una carga adicional sobre el anfitrión. Los cuatro hilos de render son un ajuste del perfil ensayado, no un mínimo universal.

## 3. Preparar los medios y el entorno portable

Se verificaron los seis archivos BIN/CUE (dos por CD-ROM) contra las huellas SHA-256 del expediente de preservación, con coincidencia 6/6. Utiliza copias de trabajo, conserva los tres discos y evita modificar los maestros. Los nombres de los ficheros deben coincidir con las referencias internas de sus CUE.

Estructura de la distribución (se muestran los ficheros principales):

```text
gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/
├── Arrancar.bat
├── medios/
│   ├── DISCO_01/GABRIEL_KNIGHT_3_DISCO_01.bin y .cue
│   ├── DISCO_02/GABRIEL_KNIGHT_3_DISCO_02.bin y .cue
│   └── DISCO_03/GABRIEL_KNIGHT_3_DISCO_03.bin y .cue
└── sistema/
    ├── configuracion/
    │   ├── 86box.cfg
    │   └── nvr/
    ├── discos/WIN98SE.img
    └── emulador/86Box.exe
```

Guarda el fichero `86box.cfg` en `sistema/configuracion/`. Los valores siguientes constituyen el perfil de referencia. Los CD-ROM y el disco duro se referencian mediante rutas relativas a la ubicación del fichero; no cambies la estructura de carpetas. El CD 1 queda montado y los CD 2 y 3 aparecen en el historial para seleccionarlos cuando los solicite el juego. Los campos `host_cpu` y `uuid` son metadatos de la máquina que 86Box administra; no es necesario copiar los identificadores del equipo del laboratorio.

```ini
[Machine]
cpu_family = pentium2_deschutes
cpu_multi = 3.5
cpu_speed = 233333333
cpu_use_dynarec = 1
fpu_type = internal
machine = bx6
mem_size = 131072
pit_mode = 1

[Video]
gfxcard = virge_gx2_agp
voodoo = 1

[S3 ViRGE/GX2 AGP]
bios = stealth3d_4000_agp
memory = 4

[Input devices]
keyboard_type = keyboard_ps2
mouse_type = ps2

[Sound]
fm_driver = ymfm
sndcard = sb16

[Sound Blaster 16 #1]
base = 0220
irq = 7
dma = 1
dma16 = 5

[Floppy and CD-ROM drives]
cdrom_01_ide_channel = 1:0
cdrom_01_image_history_01 = ../../medios/DISCO_03/GABRIEL_KNIGHT_3_DISCO_03.cue
cdrom_01_image_history_02 = ../../medios/DISCO_02/GABRIEL_KNIGHT_3_DISCO_02.cue
cdrom_01_image_path = ../../medios/DISCO_01/GABRIEL_KNIGHT_3_DISCO_01.cue
cdrom_01_parameters = 1, atapi
fdd_01_type = 35_2hd
fdd_02_type = none

[Hard disks]
hdd_01_fn = ../../sistema/discos/WIN98SE.img
hdd_01_ide_channel = 0:0
hdd_01_parameters = 63, 16, 16000, 0, ide
hdd_01_speed = 1997_5400rpm

[General]
dpi_scale = 0
emu_build_num = 9001
force_43 = 1
sound_gain = 10
vid_renderer = qt_software
vid_resize = 1

[3Dfx Voodoo Graphics]
type = 2
framebuffer_memory = 4
texture_memory = 4
render_threads = 4
```

## 4. Lanzador portable

Crea `Arrancar.bat` en la raíz de la distribución, junto a las carpetas `sistema` y `medios`. Su contenido definitivo es:

```bat
@echo off
cd /d "%~dp0sistema"
emulador\86Box.exe -P "%~dp0sistema" -C "%~dp0sistema\configuracion\86box.cfg"
```

- `%~dp0` obtiene la ruta de la carpeta que contiene el BAT, con la barra final.
- `cd /d` establece `sistema` como directorio de trabajo, incluso si la carpeta está en otra unidad.
- `emulador\86Box.exe` inicia el emulador; `-P` señala la carpeta del entorno y `-C` identifica su fichero de configuración.
- Las comillas permiten utilizar rutas con espacios; no es necesario modificar el BAT al trasladar la carpeta completa.

[Descargar Arrancar.bat](/recursos/compatibilidad/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/Arrancar.bat) · [Descargar 86box.cfg](/recursos/compatibilidad/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/86box.cfg)

## 5. Instalación y ejecución

1. Ejecuta `Arrancar.bat` desde la carpeta raíz para iniciar Windows 98 SE.
2. Comprueba que arranca el invitado y que se reconocen la tarjeta S3, la Voodoo2 y la Sound Blaster 16.
3. Monta el CUE del primer CD-ROM en la unidad ATAPI de 86Box. Desde Windows 98 SE abre el CD-ROM e inicia su instalador original.
4. Continúa la instalación y selecciona los CUE correspondientes cuando el instalador o el juego soliciten otro disco. No extraigas conversiones ISO ni alteres las imágenes de preservación.
5. Inicia el juego desde el acceso instalado en el invitado. Si vas a trasladar la distribución, cierra Windows y el emulador antes de copiar la carpeta completa.
6. Comprueba la respuesta de la cámara, la interacción con objetos y personajes, las transiciones y el guardado. Cierra, vuelve a arrancar y recupera una partida.

## 6. Resultados de la prueba

| Subsistema | Estado | Alcance |
|---|---|---|
| Instalación original | Correcto | Juego instalado desde las imágenes BIN/CUE |
| Arranque e introducción | Correcto | Arranque comprobado; introducción original capturada (15/12) |
| Gráficos 3D y movimiento de cámara | Correcto | Visualización plenamente satisfactoria en la prueba representativa bajo el perfil S3/Voodoo2 |
| Interacción y transiciones | Correcto | Prueba del operador durante la partida |
| Guardado y recuperación | Correcto | Guardar y recuperar partida comprobados |
| Segundo arranque y traslado | Correcto | Arranque desde copia en otra ruta, mismo PC |
| Fluidez y rendimiento | Correcto | Fluidez plenamente satisfactoria durante la prueba representativa; sin mediciones instrumentales ni validación sostenida |
| Audio | Correcto con limitaciones | Funciona, pero la calidad sonora no es perfecta; no se ha caracterizado el defecto ni aislado su causa |
| Recorrido completo del juego y todos los cambios de CD | No probado exhaustivamente | No equivale a completar la aventura |
| Otro equipo anfitrión | No probado | Sin validación cruzada |

La introducción original es consultable en la ficha del juego. Una captura audiovisual o una sesión funcional no certifican por sí solas todo el motor, todos los recursos ni la ausencia de incidencias posteriores.

## 7. Carencias de ejecución y dependencia del anfitrión

**Carencia de audio observada:** la visualización y la fluidez fueron plenamente satisfactorias durante las pruebas. Sin embargo, aunque el audio funciona, la calidad sonora no es perfecta. Es una limitación real de la experiencia en el entorno probado. No se dispone de una caracterización precisa de las anomalías ni se ha aislado el origen; no se atribuye al juego, a la emulación de Sound Blaster 16 o a la salida del anfitrión sin evidencia. Tampoco se presupone que un anfitrión más potente resuelva el problema.

**Resultado funcional acotado:** la prueba representativa fue satisfactoria, pero no se completó el juego de principio a fin. No hay un banco de medidas de FPS, velocidad sostenida de emulación, latencia o consumo de CPU/GPU, ni comparación normalizada entre ventana y pantalla completa. No se atribuye al juego un defecto de rendimiento no observado ni se certifica una fluidez equivalente al hardware original.

**Dependencia del equipo:** 86Box emula el hardware histórico sobre los recursos del PC actual. La capacidad del anfitrión para mantener la velocidad solicitada, la ejecución del renderizado de la Voodoo2 y el audio puede cambiar con la CPU, la carga, los controladores y el backend de vídeo y sonido. El equipo probado (Ryzen 5 PRO 4650U, 16 GB, Windows 10 Pro 22H2 x64) constituye una referencia experimental, no unos requisitos mínimos. El uso de cuatro hilos de Voodoo2 fue validado en ese equipo; no implica que sea el ajuste óptimo en cualquier otro.

**Salida de audio:** no fijes el parámetro `sound_output_device` en `86box.cfg` a un dispositivo específico de otro ordenador. Usar la salida disponible en el anfitrión facilita el traslado del entorno, pero no garantiza una calidad de sonido perfecta.

**Rutas y configuración:** conserva la estructura de carpetas para que funcionen las rutas relativas de los discos. Deja que 86Box gestione los valores propios del equipo, como `host_cpu` y `uuid`.

**Portabilidad no universal:** el traslado, el arranque y la recuperación de partidas se comprobaron en una segunda ubicación del mismo anfitrión; no en un segundo ordenador, ni en Windows 11 ni en otra arquitectura. La carpeta debe estar completa y ser escribible para guardar partidas y actualizar la configuración. Las rutas relativas facilitan su traslado, no garantizan la compatibilidad del runtime o el rendimiento en otro equipo.

Para validar un nuevo anfitrión, mantener inicialmente el mismo perfil, verificar las rutas y los medios, arrancar, probar una secuencia representativa con audio y cambios de escenario, guardar y cargar; registrar el equipo y las métricas de rendimiento antes de alterar los MHz, el renderizado o los hilos. Todo ajuste posterior debe probarse sobre una copia de trabajo.

## 8. Conclusión

Gabriel Knight 3 es funcional en la prueba representativa del laboratorio mediante Windows 98 SE y 86Box, con visualización y fluidez plenamente satisfactorias, pero con calidad de audio mejorable. La portabilidad de carpeta está comprobada en el equipo de referencia. La dependencia del anfitrión y la ausencia de una validación exhaustiva impiden clasificarlo como una solución universal o completamente certificada.
