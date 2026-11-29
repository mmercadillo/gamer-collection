El 24 de agosto de 1995, Windows 95 cambió la forma de utilizar un PC doméstico. Recuperar hoy ese entorno significa algo más que arrancar un sistema operativo: implica recuperar sus controladores, sus medios extraíbles, sus API gráficas, el sonido de una Sound Blaster y las proporciones de los monitores para los que se diseñaron sus juegos.

Esta guía reconstruye **PCGA-WIN95 v1.0.0**, el entorno de referencia de PC Game Archive construido y validado el 29 de noviembre de 2026. El resultado es un ordenador virtual autónomo con Windows 95 OSR 2.5, DOSBox-X, S3 Trio32/64, 3dfx Voodoo, Sound Blaster 16, DirectX y acceso a imágenes de disquete y CD-ROM mixto. Su imagen maestra quedó congelada, comprimida, restaurada y verificada. No es una máquina virtual genérica ni una guía de instalación de un videojuego particular.

![Escritorio real de PCGA-WIN95 al finalizar la personalización](./img/17-escritorio-final.png)

**Qué podrás conseguir:** un Windows 95 que arranca con un BAT, conserva las proporciones de imagen 4:3 y admite cambios de CD sin reiniciar; una vía de mantenimiento independiente de Windows; y un procedimiento de conservación verificable. El objetivo no es maximizar la resolución ni acelerar indiscriminadamente el sistema, sino reproducir una plataforma histórica útil para el archivo.

> Alcance de la evidencia: los pasos recogen una sesión de construcción real, con sus cambios y correcciones. La receta editorial completa no ha sido repetida desde cero en una segunda sesión independiente. No se garantiza compatibilidad universal con juegos, otros anfitriones ni todos los formatos de imagen. El MASTER es interno; no se distribuyen Windows, claves, controladores comerciales, DirectX, imágenes de videojuegos ni la imagen del disco instalado.

## 1. Requisitos, materiales y seguridad

| Elemento | Referencia del laboratorio |
| --- | --- |
| Anfitrión | Windows x64; portabilidad probada entre dos directorios del mismo equipo |
| Emulador | DOSBox-X 2026.10.01, MinGW SDL2 x64 portable |
| Windows | Windows 95 OSR 2.5, inglés, 4.00.950 C (DXDIAG: build 1111 C) |
| Disco | Imagen FAT32 de aproximadamente 4 GB |
| CPU / RAM | Pentium MMX, 64 MB |
| Vídeo | S3 Trio32/64 PCI y 3dfx Voodoo Graphics |
| Audio | Sound Blaster 16 Vibra, MIDI, CD-DA |
| DirectX | 8.0, 4.08.00.0400 según DXDIAG |
| Herramientas de anfitrión | PowerShell, WinRAR, editor de imágenes BMP |

Reserva espacio suficiente para el disco virtual, sus copias de recuperación, el medio de instalación, los instaladores y una restauración completa. Con tres copias intermedias el consumo puede superar ampliamente los 16 GB. Utiliza un sistema de archivos anfitrión que admita archivos de más de 4 GB si amplías la imagen.

Descarga DOSBox-X desde su [sitio oficial](https://dosbox-x.com/) o sus [versiones oficiales](https://github.com/joncampbell123/dosbox-x/releases). Consulta la [guía oficial de Windows 95](https://dosbox-x.com/wiki/Guide:Installing-Windows-95). Usa medios de instalación y licencias legítimos de tu propiedad. Verifica procedencia y hashes, analiza los paquetes con la protección actual del anfitrión y no ejecutes instaladores antiguos directamente en él. Mantén Windows 95 aislado de Internet: el perfil de referencia deshabilita NE2000 y no requiere conexión. No habilites carpetas compartidas con datos personales.

La ISO utilizada tenía etiqueta `Win95_OSR25`, sistema CDFS y tamaño de 617.308.160 bytes. Se renombró como `win95-osr25.iso` sin alterar su contenido. Su SHA-256 es un identificador de la copia examinada, no una certificación de autenticidad o de licencia:

```text
EE30571C4A6F290EF3E261EE1A1EC5C3ECC39C9688B30133518F7193500B59C4
```

Consulta también el [estándar de preservación digital](/documentacion/preservacion/estandar-preservacion-digital/) y la [guía de Windows 3.1](/documentacion/tecnica/windows-31-dosbox-staging-portable/) si tu aplicación pertenece a una generación anterior.

## 2. Estructura portable y primer arranque de DOSBox-X

Crea `PCGA-WIN95` en una ubicación de trabajo. Desde PowerShell:

```powershell
New-Item -ItemType Directory -Path PCGA-WIN95
Set-Location PCGA-WIN95
'emulador','configuracion','discos','medios','drivers','herramientas','evidencias' |
    ForEach-Object { New-Item -ItemType Directory -Path $_ -Force }
```

Extrae todo el contenido de `mingw-build\mingw-sdl2` del paquete portable en `emulador`, no solo el ejecutable. Conserva las DLL, fuentes, shaders, archivos de idioma y documentación. Coloca la copia legítima de la ISO en `medios\win95-osr25.iso`.

```text
PCGA-WIN95/
  Arrancar.bat
  Mantenimiento.bat
  configuracion/
  discos/
  drivers/
  emulador/dosbox-x.exe
  evidencias/
  herramientas/
  medios/win95-osr25.iso
```

Crea `Arrancar.bat` en la raíz. El cambio de directorio de trabajo es esencial: todas las rutas de la configuración se resuelven desde `emulador`.

```bat
@echo off
setlocal
cd /d "%~dp0emulador"
dosbox-x.exe -conf "..\configuracion\win95.conf"
endlocal
```

Crea `configuracion\win95.conf` con el perfil de instalación siguiente. Mantén inicialmente `core=normal`, pantalla en ventana y el bloque `[autoexec]` vacío. Las opciones IDE/FDC facilitan el acceso a discos desde el sistema invitado; se conservan los valores probados en el laboratorio.

```ini
[sdl]
autolock=true
fullscreen=false

[dosbox]
title=PC Game Archive - Windows 95
machine=svga_s3
memsize=64

[video]
vmemsize=8
vesa modelist width limit=0
vesa modelist height limit=0

[dos]
ver=7.1
hard drive data rate limit=0
floppy drive data rate limit=0

[cpu]
cputype=pentium_mmx
core=normal

[sblaster]
sbtype=sb16vibra

[fdc, primary]
int13fakev86io=true

[ide, primary]
int13fakeio=true
int13fakev86io=true

[ide, secondary]
int13fakeio=true
int13fakev86io=true
cd-rom insertion delay=4000

[render]
scaler=none

[ne2000]
ne2000=false

[autoexec]
```

Arranca el BAT. Debes obtener la consola DOS interna de DOSBox-X, no el escritorio de Windows. Si se abre otra configuración, comprueba el nombre del fichero y el directorio de trabajo; no uses rutas absolutas en el perfil.

## 3. Creación del disco e instalación desde CD-ROM

En la consola de DOSBox-X (no en PowerShell ni en el DOS de Windows 95) ejecuta:

```dos
IMGMAKE ..\discos\win95.img -t hd_4gig
IMGMOUNT C ..\discos\win95.img
IMGMOUNT D ..\medios\win95-osr25.iso
XCOPY D:\WIN95 C:\WIN95 /I /E
C:
CD \WIN95
SETUP
```

La plantilla `hd_4gig` generó una imagen de 4.289.725.440 bytes con geometría indicada de 512 bytes/sector, 63 sectores, 130 cabezas y 1023 cilindros. Es una imagen FAT32 apropiada para OSR2; no reutilices esta receta sin adaptar el disco para ediciones anteriores que no soporten FAT32. La copia local `C:\WIN95` evita depender del CD para el acceso a los archivos de instalación durante los reinicios y posteriores adiciones de componentes. Si la copia falla, detente y comprueba la ruta y el medio; no continúes con un directorio incompleto.

## 4. Asistente de instalación y primer arranque

En la edición inglesa de referencia, utiliza `Custom` para seleccionar los componentes. Introduce tu propia licencia cuando corresponda; no reutilices identificadores de otras instalaciones. Selecciona la ubicación de instalación `C:\WINDOWS`.

![Pantalla de selección del tipo de instalación; elegir Custom](./img/01-tipo-instalacion.png)

- Permite la detección de hardware y selecciona la unidad CD-ROM; no es necesario configurar una tarjeta de red para este entorno aislado.
- Instala las opciones de accesibilidad, accesorios, herramientas de disco y todos los componentes multimedia. En la sesión se omitieron comunicaciones, fax y mensajería; el cálculo del asistente fue de unos 196,3 MB tras seleccionar los componentes.
- Selecciona teclado español si corresponde al teclado físico, aunque el sistema sea inglés. El nombre y organización pueden ser los que el usuario decida.
- Completa la copia de archivos y sigue las instrucciones de reinicio del instalador. No vuelvas a ejecutar SETUP desde el comienzo cuando lo que corresponde es arrancar el disco instalado.

![Detección de hardware durante el asistente](./img/02-deteccion-hardware.png)

![Selección de componentes de Windows 95 durante la instalación](./img/03-componentes.png)

![El asistente está preparado para copiar los archivos](./img/04-copia-archivos.png)

Cuando el instalador solicite reiniciar, cierra DOSBox-X cuando sea necesario y prepara el arranque desde la imagen IDE. Sustituye el `[autoexec]` vacío por:

```ini
[autoexec]
IMGMOUNT 0 empty -fs none -t floppy
IMGMOUNT 1 empty -fs none -t floppy -size 512,15,2,80
IMGMOUNT C ..\discos\win95.img -ide 1m
IMGMOUNT D empty -t iso -ide 2m
BOOT C:
```

Abre `Arrancar.bat` de nuevo. El sistema debe continuar la detección, configuración de dispositivos y finalización. Conserva la copia local `C:\WIN95`. En el laboratorio la primera finalización quedó en una pantalla negra tras DELTEMP y hubo que volver a iniciar DOSBox-X; otro arranque pareció detenerse temporalmente, pero acabó continuando. No se identificó la causa exacta del primer bloqueo. Si no progresa, comprueba que el BAT carga el perfil correcto y que `BOOT C:` apunta al disco de instalación; no interrumpas una escritura activa ni reinstales de inmediato.

OSR 2.5 completó la instalación de Internet Explorer 4 y Active Desktop (IE 4.72.2106.8 observado). El equipo mostraba canales promocionales de época. No es necesario conectarse para utilizar el escritorio o jugar. Comprueba en My Computer que existen C:, D: y las unidades de disquete previstas. En System Properties verifica Windows 95 C y 64 MB; no publiques Product ID ni claves.

![My Computer con las unidades del sistema invitado](./img/05-mi-pc.png)

## 5. Vídeo S3, pantalla y sonido inicial

En Control Panel > System > Device Manager comprueba que se detectan S3 Trio32/64 PCI, Sound Blaster 16/AWE32 compatible, puerto MPU-401, controladores IDE y CD-ROM ATAPI. En esta fase puede aparecer un dispositivo multimedia PCI sin controlador: corresponde al acelerador Voodoo y se resuelve en el capítulo 7.

![Administrador de dispositivos durante la configuración](./img/06-administrador-dispositivos.png)

En las propiedades de pantalla, Settings, selecciona 800 por 600 y High Color (16 bits). El monitor de referencia quedó como Super VGA 1280x1024. Confirma que el escritorio es legible y que al cambiar el modo no se pierde la imagen; utiliza los mecanismos de confirmación de Windows para revertir un modo no visible.

![Propiedades de pantalla durante la selección de modo; esta captura muestra un estado inicial, no el modo final](./img/07-configuracion-pantalla-inicial.png)

La S3 configura 8 MB en el emulador pero el controlador de Windows reconoce 4 MB. No es necesario intentar corregir esa diferencia para esta versión. La tarjeta 3dfx actúa como acelerador adicional, no sustituye el adaptador S3 del escritorio.

En Multimedia, comprueba reproducción de un WAV de los sonidos del sistema y un archivo MIDI local. En el laboratorio ambos fueron audibles. No presupongas que el sintetizador MIDI externo sea idéntico en otros equipos anfitriones. El backend MIDI exacto del anfitrión no quedó caracterizado.

## 6. Mantenimiento independiente y puntos de recuperación

Apaga Windows desde Start > Shut Down y cierra DOSBox-X antes de acceder a la imagen mediante otro proceso. Nunca abras el disco simultáneamente desde ambos BAT: una escritura concurrente puede corromperlo. Crea `Mantenimiento.bat` en la raíz:

```bat
@echo off
setlocal
cd /d "%~dp0emulador"
dosbox-x.exe -conf "..\configuracion\mantenimiento.conf"
endlocal
```

Crea `configuracion\mantenimiento.conf` con este contenido, cotejado con el fichero final del MASTER:

```ini
[sdl]
autolock=true
fullscreen=false
fullresolution=desktop
output=openglnb

[dosbox]
title=PC Game Archive - Windows 95
machine=svga_s3
memsize=64

[video]
vmemsize=8
vesa modelist width limit=0
vesa modelist height limit=0

[dos]
ver=7.1
hard drive data rate limit=0
floppy drive data rate limit=0

[cpu]
cputype=pentium_mmx
core=normal

[sblaster]
sbtype=sb16vibra

[fdc, primary]
int13fakev86io=true

[ide, primary]
int13fakeio=true
int13fakev86io=true

[ide, secondary]
int13fakeio=true
int13fakev86io=true
cd-rom insertion delay=4000

[render]
aspect=true
scaler=none

[ne2000]
ne2000=false

[autoexec]
IMGMOUNT C ..\discos\win95.img
MOUNT E ..\drivers
MOUNT F ..\herramientas
MOUNT G ..\evidencias
C:
```

Este modo no arranca Windows. Monta el disco C: como imagen FAT y expone únicamente tres directorios de intercambio del anfitrión: E: para controladores, F: para herramientas y G: para evidencias. Las unidades montadas con `MOUNT` pertenecen al DOS interno del emulador y no se ofrecen como discos compartidos al Windows arrancado con `BOOT`. Por eso transferimos ficheros aquí y reiniciamos después en modo normal. Cierra con `EXIT` cuando terminen las copias.

Desde PowerShell, con ambos procesos cerrados, conserva puntos de recuperación antes de cada cambio importante. Ejemplo antes de instalar 3dfx:

```powershell
Copy-Item -LiteralPath '.\discos\win95.img' -Destination '.\discos\win95-base-pre-3dfx.img'
Copy-Item -LiteralPath '.\configuracion\win95.conf' -Destination '.\configuracion\win95-base-pre-3dfx.conf'
```

Repite con sufijos `pre-directx` y `pre-optimizacion`. No sobrescribas un punto anterior: verifica si ya existe. Si necesitas recuperar, renombra primero el disco actual y copia el par histórico (imagen/configuración) a los nombres activos. Conserva los puntos fuera de la distribución de ejecución y verifica sus hashes antes de reutilizarlos.

## 7. Aceleración 3D: Voodoo Graphics

La guía oficial de DOSBox-X identifica el controlador de referencia 3dfx Voodoo Graphics 3.01.00 para Windows 95. Descarga el paquete desde la referencia oficial, comprueba su procedencia y extráelo en `drivers\3dfx`. No instales un controlador Voodoo2 elegido solo por similitud del nombre. El paquete examinado contenía 17 ficheros (4.623.749 bytes), incluido `voodoo.inf`, `mm3dfx.drv`, `glide2x.dll`, `glide3x.dll` y `3dfxOGL.dll`. Su README menciona DirectX 5 o superior, Glide 2.48.00.0455 y Glide3 3.04.00.0455; disponer de las bibliotecas no demuestra que las API funcionen en todos los juegos.

Desde `Mantenimiento.bat`:

```dos
XCOPY E:\3DFX C:\DRIVERS\3DFX /I /E
DIR C:\DRIVERS\3DFX
EXIT
```

Arranca normalmente. En Device Manager, localiza Other devices > PCI Multimedia Video Device, abre Properties > Driver > Update Driver, selecciona Other Locations y escribe `C:\DRIVERS\3DFX`. Si se solicita Insert Disk, confirma y proporciona de nuevo esa ruta como origen de los archivos. Reinicia Windows.

![Voodoo Graphics 3D Accelerator reconocido en el administrador de dispositivos](./img/08-voodoo-detectada.png)

El resultado esperado es Voodoo Graphics 3D Accelerator bajo Sound, video and game controllers, sin dispositivos desconocidos asociados. La configuración final no añade un bloque Voodoo explícito: se utilizó el dispositivo emulado disponible por defecto en la versión probada. Glide passthrough no es un requisito de esta instalación. No fuerces cambios de backend sin una prueba concreta.

## 8. DirectX: instalación y verificación

El objetivo es disponer de DirectDraw, Direct3D, DirectSound y DirectMusic sin sustituir indiscriminadamente componentes de Windows. El paquete usado se llamaba `directx8a.exe` (25.929.028 bytes), no el instalador web moderno. Su SHA-256 fue:

```text
0E338FF481E2EF0401BDD34FFEEB8A9BCC08D912105D3E7E2C7F39B01EC41FCD
```

El nombre sugiere DirectX 8.0a; DXDIAG y los binarios solo confirman 8.0, versión 4.08.00.0400. No se autenticó el origen del paquete ni se verificó criptográficamente que corresponda exactamente a 8.0a. No se ofrece descarga del instalador. El fichero carecía de firma verificable en el laboratorio y el usuario comunicó una comprobación con Defender sin amenazas. El análisis antivirus no garantiza autenticidad. Si no puedes obtener un paquete de procedencia fiable, conserva el entorno anterior y no lo ejecutes.

Con WinRAR u otra herramienta de extracción, inspecciona el paquete autoextraíble como archivo, sin ejecutarlo en el anfitrión. Extrae en `herramientas\directx\extraido`. Los nueve archivos observados fueron `bda.cab`, `bdant.cab`, `cfgmgr32.dll`, `directx.cab`, `dsetup.dll`, `dsetup32.dll`, `dxnt.cab`, `dxsetup.exe` y `setupapi.dll`. Conserva el original para reproducibilidad interna y realiza un punto de recuperación antes de instalar.

Desde el modo de mantenimiento:

```dos
XCOPY F:\DIRECTX\EXTRAIDO C:\TOOLS\DIRECTX /I /E
DIR C:\TOOLS\DIRECTX
EXIT
```

En Windows 95, Start > Run:

```text
C:\TOOLS\DIRECTX\DXSETUP.EXE
```

Completa el instalador, reinicia y abre `DXDIAG` desde Start > Run. Si no arranca o falla la instalación, no mezcles DLL de versiones distintas; recupera el punto anterior. El controlador de 3dfx instalado es `mm3dfx.drv` 4.10.01.0017 (DDI 5); DirectX 8 no transforma esa tarjeta en una GPU DirectX 8 completa.

### 8.1. DirectDraw y Direct3D

En Display 1 (S3) comprueba DirectDraw Enabled y ejecuta Test DirectDraw; las pruebas se completaron satisfactoriamente. Direct3D aparece Not Available en la S3, lo cual es esperado en esta configuración. En Display 2 (3dfx DirectX Driver) aparecen DirectDraw y Direct3D Enabled; ejecuta Test Direct3D y confirma que el cubo giratorio se ve correctamente. La prueba de DirectDraw en la segunda tarjeta no se ejecutó separadamente.

![DirectDraw habilitado en el adaptador S3](./img/09-directdraw-s3.png)

![Estado del controlador gráfico 3dfx durante las comprobaciones de DXDIAG](./img/10-directdraw-prueba.png)

![Prueba Direct3D satisfactoria en el acelerador 3dfx](./img/11-direct3d-validado.png)

### 8.2. DirectSound y DirectMusic

En Sound ejecuta Test DirectSound y responde a los avisos de reproducción. El laboratorio confirmó las pruebas y aceleración Full. En Music selecciona cada puerto de salida (Microsoft Synthesizer, MIDI Mapper, SB16 Music Synthesizer y Roland MPU-401) y ejecuta Test DirectMusic. Los cuatro fueron confirmados audibles. El puerto de entrada MPU-401 y el joystick no se validaron funcionalmente.

![Controlador Sound Blaster 16 y aceleración de sonido](./img/12-directsound.png)

![Pruebas DirectSound completadas correctamente](./img/13-directsound-validado.png)

![Puertos enumerados por DirectMusic](./img/14-directmusic.png)

## 9. Optimización del procesador sin perder estabilidad

No cambies todas las variables simultáneamente. Después de guardar el punto de recuperación `pre-optimizacion`, prueba primero:

```ini
[cpu]
cputype=pentium_mmx
core=dynamic_x86
```

En el laboratorio mejoró perceptiblemente la fluidez. Se probaron arranque, ventanas, Direct3D, DirectSound y apertura/cierre de MS-DOS Prompt con `DIR`. Las seis comprobaciones fueron correctas. Solo después se incorporó `cycles=max`:

```ini
[cpu]
cputype=pentium_mmx
core=dynamic_x86
cycles=max
```

Repite arranque, escritorio, aplicaciones, Direct3D, DirectSound, consola DOS y apagado. En la sesión las siete pruebas fueron satisfactorias. Si se observan problemas, retira primero `cycles=max`; si persisten, vuelve a `core=normal`. Algunos títulos sensibles a velocidad pueden necesitar un perfil de ciclos fijos. No cambies el MASTER por cada videojuego: aplica los ajustes en una copia de ejecución.

El informe final DXDIAG sigue estimando ~66 MHz. Esta cifra no es una medición de rendimiento y no permite afirmar equivalencia con un Pentium MMX físico a una frecuencia concreta. `cycles=max` adapta la carga al anfitrión y no garantiza idéntica velocidad en otros equipos. Los benchmarks y perfiles específicos quedan pendientes.

## 10. CD-ROM, ISO y BIN/CUE: inserción en caliente

La diferencia entre una ISO y una imagen BIN/CUE no es meramente la extensión. En un disco de modo mixto, la ISO de datos no representa las pistas CD-DA. Conserva la pareja BIN/CUE, con su estructura y nombres relativos originales. No montes el BIN por separado cuando el CUE describe varias pistas.

La configuración definitiva arranca con una unidad ATAPI D: sin medio:

```ini
IMGMOUNT D empty -t iso -ide 2m
```

### 10.1. Procedimiento correcto para DOSBox-X 2026.10.01

1. Con Windows iniciado, cierra las aplicaciones que usan el CD y detén el reproductor de audio si está activo.
2. Sal temporalmente de pantalla completa con F11 + F; Ctrl + F10 libera el ratón cuando está capturado.
3. Abre el menú **Drive > D: > Mount a disk or CD image file...** y selecciona la ISO o el CUE de la copia de trabajo.
4. Espera a que el invitado detecte el cambio de medio (retardo configurado de 4.000 ms; en la prueba se dieron unos diez segundos).
5. Abre My Computer > D: y comprueba el nuevo volumen. Para cambiar de disco, cierra primero los accesos al medio y vuelve al menú Drive. Si aparece un aviso del instalador, sigue sus instrucciones.

El mecanismo actualizado de montaje del menú Drive está descrito en las [notas de DOSBox-X 2026.06.02](https://dosbox-x.com/release-2026.06.02.html). No se necesita una ISO ficticia para inicializar la unidad.

### 10.2. Caso real: Lode Runner: The Legend Returns

Se utilizó una copia de la imagen mixta conservada por PC Game Archive: BIN de 558.096.672 bytes y CUE de 1.735 bytes, con 33 pistas (una MODE1/2352 y 32 AUDIO). El CUE empieza por `FILE "LODE_RUNNER_CD.BIN" BINARY`. Ambos ficheros deben permanecer juntos.

| Ensayo | Resultado observado |
| --- | --- |
| BIN/CUE premontado antes de BOOT | Datos y CD-DA correctos |
| Unidad vacía a ISO | Correcto |
| Unidad vacía a CUE desde DOS > Change current CD image | Fallo inicial, dispositivo no preparado |
| ISO a CUE y vuelta a ISO, repetido | Datos y audio correctos sin reiniciar |
| Unidad vacía a CUE desde Drive > D: > Mount a disk or CD image file | Montaje correcto comunicado |

![Volumen Lode_runner accesible tras sustituir una ISO por el CUE en caliente](./img/16-cd-mixto.png)

En CD Player (Start > Programs > Accessories > Multimedia), el disco premontado mostró 33 pistas y la pista 2 se reprodujo perfectamente. La reproducción también se confirmó después del intercambio ISO/CUE repetido. El montaje directo desde unidad vacía mediante Drive fue confirmado después; no consta una confirmación independiente del audio tras ese último escenario. No se diagnosticó un defecto interno del emulador: se encontró un procedimiento nativo satisfactorio. Por tanto, no hay que cambiar el comando de unidad vacía ni fabricar una ISO de bienvenida.

Protege las copias BIN y CUE contra escritura desde el anfitrión cuando sea posible. El laboratorio confirmó que los dos SHA-256 permanecieron intactos después de los cambios de medio:

```text
BIN 458D988AAD773A130C38B312D2BE51278A66C49C484278DE71BBF45DD94A0C62
CUE 3252E3A21509D8E02C31E7BD4E1B82D4F1F05A02517169CD65604D6557D3FBA0
```

La instalación de un juego multidisco real no formó parte de estas pruebas. El mecanismo de intercambio es útil para esos juegos, pero cada instalador puede requerir comprobaciones adicionales.

## 11. Disquetes: por qué leer puede modificar una imagen de preservación

La unidad A: queda inicialmente vacía (`IMGMOUNT 0 empty -fs none -t floppy`); B: se configura como unidad de geometría 512,15,2,80. Solo A: con una imagen RAW de 1,44 MB se validó funcionalmente. Para insertar, utiliza el menú de cambio de imagen de disquete de DOSBox-X, selecciona A: y la imagen; en la sesión se utilizó la opción de cambio de floppy del menú DOS. Abre My Computer > 3½ Floppy (A:). No uses formatos comprimidos como si fuesen RAW: una extensión `.IMA` por sí sola no basta.

### 11.1. Procedimiento seguro (antes de montar)

Trabaja sobre una copia, nunca sobre el máster. Desde PowerShell, con el emulador cerrado:

```powershell
$imagen = Get-Item -LiteralPath '.\medios\INDIANA_ATLANTIS_DISCO_01.IMA'
$esperado = (Get-FileHash -LiteralPath $imagen.FullName -Algorithm SHA256).Hash
$imagen | Select-Object Name,Length
$imagen.IsReadOnly = $true
Get-Item -LiteralPath $imagen.FullName | Select-Object Name,IsReadOnly
```

Compara primero `$esperado` con el registro de preservación de tu disquete. Para la copia examinada: 1.474.560 bytes, geometría nominal de 80 cilindros, dos caras y 18 sectores por pista de 512 bytes; SHA-256:

```text
8622A956CA89C413515361BA54DD176B4EF22394A08804ECE92A0E0C81F97CFC
```

Inserta la copia protegida y lee su directorio. No intentes escribir en ella; si un juego necesita guardar en disquete, utiliza un medio de trabajo independiente destinado expresamente a escrituras. Tras apagar Windows y cerrar el emulador, verifica:

```powershell
$actual = (Get-FileHash -LiteralPath $imagen.FullName -Algorithm SHA256).Hash
if ($actual -ne $esperado) { throw 'La imagen ha cambiado' }
'CORRECTO: imagen intacta'
```

![Acceso al primer disquete de Indiana Jones desde A:](./img/15-disquete.png)

### 11.2. Hallazgo experimental: diez bytes alterados

La primera prueba se hizo sin protección contra escritura. La imagen cambió aunque solo se había explorado el directorio. Se guardó la copia modificada, se recuperó el original y se compararon con `fc.exe /b`:

```text
00000003: 00 35
00000004: 00 28
00000005: 00 7D
00000006: 00 61
00000007: 00 28
00000008: 00 49
00000009: 00 48
0000000A: 00 43
00002632: 00 7D
00002633: 00 5D
```

Ocho bytes corresponden al campo OEM del sector de arranque (offset 3 a 10). Los tres últimos forman la firma ASCII `IHC`, compatible con el comportamiento histórico de seguimiento de volúmenes de Windows 9x documentado por Microsoft ([KB Q148637, copia histórica](https://jeffpar.github.io/kbarchive/kb/148/Q148637/)). Los dos bytes restantes son compatibles con el campo de fecha de último acceso en una entrada FAT12 del directorio raíz, suponiendo la geometría estándar; no se analizó la entrada completa para confirmarlo. No se observaron otras diferencias en la comparación binaria. Esto no demuestra qué componente ejecutó cada escritura, pero sí que la lectura sin protección puede alterar el medio.

Repetimos con el atributo de solo lectura de Windows anfitrión y el hash posterior permaneció idéntico. Esta protección está validada para la imagen, versión del emulador y procedimiento ensayados; no la des por garantizada para cualquier formato o aplicación. La expulsión en caliente y otras geometrías de disquete quedan pendientes. La regla general de PC Game Archive es conservar las imágenes maestras aisladas, utilizar copias de trabajo y comprobar su integridad antes y después de usarlas.

## 12. Fidelidad visual y configuración definitiva

Los monitores 4:3 eran habituales en la época de Windows 95. Se eligió mantener una imagen 800 × 600, 16 bits, a pantalla completa con bandas laterales en monitores panorámicos. No estirar la imagen es una decisión de preservación visual. El modo OpenGL sin filtrado bilineal mantiene la apariencia de los píxeles. No se han validado resoluciones panorámicas nativas ni shaders CRT adicionales.

Este es el contenido completo de `configuracion\win95.conf` de referencia (SHA-256 del fichero original CRLF registrado más adelante):

```ini
[sdl]
autolock=true
fullscreen=true
fullresolution=desktop
output=openglnb

[dosbox]
title=PC Game Archive - Windows 95
machine=svga_s3
memsize=64

[video]
vmemsize=8
vesa modelist width limit=0
vesa modelist height limit=0

[dos]
ver=7.1
hard drive data rate limit=0
floppy drive data rate limit=0

[cpu]
cputype=pentium_mmx
core=dynamic_x86
cycles=max

[sblaster]
sbtype=sb16vibra

[fdc, primary]
int13fakev86io=true

[ide, primary]
int13fakeio=true
int13fakev86io=true

[ide, secondary]
int13fakeio=true
int13fakev86io=true
cd-rom insertion delay=4000

[render]
aspect=true
scaler=none

[ne2000]
ne2000=false

[autoexec]
IMGMOUNT 0 empty -fs none -t floppy
IMGMOUNT 1 empty -fs none -t floppy -size 512,15,2,80
IMGMOUNT C ..\discos\win95.img -ide 1m
IMGMOUNT D empty -t iso -ide 2m
BOOT C:
```

Observa que la unidad D: vuelve a estar vacía. No dejes montado el medio de instalación ni los CD de prueba. F11 + F alterna entre ventana y pantalla completa. El rendimiento máximo no equivale a una frecuencia fija. Conserva esta configuración como base, y cambia parámetros de juegos solo en derivados.

## 13. Personalización opcional y reversible

El escritorio de referencia utiliza un fondo de PC Game Archive inspirado en el diseño de la época. No es necesario para la compatibilidad y puedes utilizar tu propia imagen. El BMP del escritorio debe medir 800 × 600 y puede ser de 24 bits sin compresión; Windows lo representa en el modo de color configurado. Con el entorno cerrado, guarda el BMP como `herramientas\PCGA.BMP` y transfiérelo desde mantenimiento:

```dos
COPY F:\PCGA.BMP C:\WINDOWS\PCGA.BMP
EXIT
```

En Windows, abre Display Properties > Background, elige el fichero y selecciona Center (centrado). No desinstales componentes para limpiar iconos: algunos programas antiguos dependen de bibliotecas compartidas. El escritorio final conserva elementos históricos del sistema.

![Escritorio final a 800 por 600 con el fondo de PC Game Archive](./img/17-escritorio-final.png)

### 13.1. Pantalla de arranque LOGO.SYS

Una pantalla personalizada es opcional. El formato utilizado por Windows 95 es un BMP de 320 × 400, 256 colores reales (8 bits), sin compresión. Se muestra con una relación de aspecto distinta a la del fichero almacenado. Si creas una imagen para mostrar en 4:3, comprímela horizontalmente al preparar el BMP de 320 × 400; no mantengas la proporción al redimensionarlo. La barra dibujada en el diseño de referencia es estática: no se implementó animación de paleta.

En nuestro primer intento, Paint guardó un BMP de 24 bits (384.054 bytes): Windows arrancó pero la pantalla permaneció negra. El segundo intento utilizó un BMP real de 8 bits (129.078 bytes) y se mostró correctamente. Comprueba la cabecera con PowerShell, no te fíes de la extensión:

```powershell
$b = [IO.File]::ReadAllBytes((Resolve-Path '.\herramientas\LOGO.BMP').Path)
[PSCustomObject]@{
  Firma = [Text.Encoding]::ASCII.GetString($b,0,2)
  Bytes = $b.Length
  Cabecera = [BitConverter]::ToUInt32($b,14)
  Ancho = [BitConverter]::ToInt32($b,18)
  Alto = [BitConverter]::ToInt32($b,22)
  Bits = [BitConverter]::ToUInt16($b,28)
  Compresion = [BitConverter]::ToUInt32($b,30)
  Offset = [BitConverter]::ToUInt32($b,10)
}
```

| Campo | BMP clásico validado |
| --- | --- |
| Firma | BM |
| Bytes | 129078 |
| Cabecera DIB | 40 |
| Ancho y alto | 320 y 400 |
| Bits | 8 |
| Compresión | 0 |
| Offset píxeles | 1078 |

Si Paint no genera ese formato, usa un editor que permita convertir explícitamente a paleta indexada de 256 colores y exportar BMP sin compresión. Verifica antes de instalar. Desde mantenimiento, comprueba `DIR C:\LOGO.SYS /A`; si existe un fichero anterior, consérvalo con otro nombre sin sobrescribir una copia previa. Luego:

```dos
COPY F:\LOGO.BMP C:\LOGO.SYS
DIR C:\LOGO.SYS
EXIT
```

Arranca y comprueba el logo. El arranque optimizado lo muestra muy brevemente; no introducimos un retardo artificial. Para volver al logo original, retira el fichero personalizado desde mantenimiento y restaura el anterior si existía. No modifiques IO.SYS ni MSDOS.SYS. La pantalla personalizada del laboratorio es un diseño editorial, no una edición oficial de Microsoft. No se distribuye el BMP de arranque con marcas de terceros.

## 14. Informe técnico y criterios de aceptación

En la sesión final se abrió `DXDIAG`, se seleccionó Save All Information y se guardó `C:\DXDIAG.TXT`. Tras apagar Windows, se extrajo desde mantenimiento:

```dos
COPY C:\DXDIAG.TXT G:\DXDIAG.TXT
EXIT
```

Los datos siguientes proceden del informe de las 15:46:48 del 29/11/2026, cotejado con el manifiesto del MASTER.

| Elemento | Resultado del informe |
| --- | --- |
| Windows | Microsoft Windows 95 4.0 build 1111 C, inglés |
| CPU / RAM | Pentium MMX ~66 MHz (estimación), 64 MB |
| DirectX / DXDIAG | 4.08.00.0400 |
| S3 | 4 MB, 800 x 600 16 bit, s3mm.drv 4.03.00.2030 |
| 3dfx | 8 MB, mm3dfx.drv 4.10.01.0017, DDI 5 |
| Sound Blaster | SB16.VXD 4.30.00.0000, Full, certificado según informe |
| DirectMusic | gm16.dls 1.00.16.0002, cuatro puertos de salida y MPU-401 de entrada |
| Input | No input devices detected; msjstick.drv activo para un dispositivo |

DXDIAG señaló `iac25_32.ax` versión 2.00.05.0047 como beta no soportada. El controlador SB16 también figura Beta Retail, aunque certificado según DXDIAG. No se reinstaló DirectX ni se sustituyeron DLL a ciegas porque las pruebas funcionales habían sido satisfactorias. Los campos de pruebas interactivas en el informe final están vacíos: sus resultados se documentan a partir de las comprobaciones anteriores, no de esos campos. No se deben confundir los mensajes No problems found con una prueba de ejecución completa.

| Capacidad | Estado de PCGA-WIN95 v1.0.0 |
| --- | --- |
| Inicio, escritorio y apagado | Probado |
| DirectDraw S3 | Probado |
| Direct3D 3dfx | Probado |
| WAV, DirectSound y cuatro salidas DirectMusic | Probado |
| CD-DA y datos en intercambio ISO/CUE | Probado |
| Montaje directo CUE desde unidad vacía | Probado; audio en ese escenario sin confirmación separada |
| Lectura IMA 1,44 MB, A: y solo lectura | Probado |
| Glide 2.x, Glide 3.x, OpenGL | Instalados los componentes; ejecución pendiente |
| DirectInput, joystick, MPU-401 entrada | Pendiente |
| DirectPlay/red | No probado; red deshabilitada |
| Videojuegos completos | No validados en esta sesión |

## 15. Congelación, manifiesto y empaquetado del MASTER

El MASTER se destina a custodia interna, no a ejecución diaria. Mantén los paquetes de construcción, las imágenes de recuperación y los medios de prueba en el archivo interno, aunque no se incluyan en la base congelada. La sesión final conservó en el MASTER el emulador íntegro, los dos BAT y perfiles, el disco, los instaladores y recursos de personalización, DXDIAG y la ISO de Windows. Los tres puntos de recuperación y los medios de videojuegos no aparecen en su manifiesto final: su custodia separada debe mantenerse y no se acredita mediante este manifiesto. No elimines datos históricos sin verificar otra copia.

Apaga el invitado, cierra los dos modos y no vuelvas a ejecutar la carpeta congelada. Desde su raíz, genera un inventario con rutas relativas y tamaño exacto. Este ejemplo excluye el propio CSV y detiene el proceso ante errores:

```powershell
$ErrorActionPreference = 'Stop'
$raiz = (Get-Location).Path
$manifest = Join-Path $raiz 'MANIFEST-SHA256.csv'
$inventario = Get-ChildItem -LiteralPath $raiz -Recurse -File -Force |
  Where-Object FullName -ne $manifest | Sort-Object FullName |
  ForEach-Object {
    [PSCustomObject]@{
      Ruta = $_.FullName.Substring($raiz.Length + 1)
      Bytes = $_.Length
      SHA256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
    }
  }
$inventario | Export-Csv -LiteralPath $manifest -NoTypeInformation -Encoding UTF8
$inventario | Measure-Object -Property Bytes -Sum
```

El paquete de referencia se creó con WinRAR, RAR5 y registro de recuperación del 5 %. Ajusta la ruta de WinRAR si tu instalación difiere. Desde la raíz de la plataforma, con el destino fuera de ella y sin un RAR previo:

```powershell
$rar = 'C:\Program Files\WinRAR\Rar.exe'
$paquete = Join-Path (Split-Path (Get-Location).Path -Parent) 'PCGA-WIN95-MASTER-1.0.0.rar'
if (Test-Path -LiteralPath $paquete) { throw 'El destino ya existe' }
& $rar a -ma5 -m5 -s -rr5p -r $paquete '.\*'
if ($LASTEXITCODE -ne 0) { throw 'Error al empaquetar' }
& $rar t $paquete
if ($LASTEXITCODE -ne 0) { throw 'Error de integridad RAR' }
$hash = (Get-FileHash -LiteralPath $paquete -Algorithm SHA256).Hash
"$hash  $([IO.Path]::GetFileName($paquete))" |
  Set-Content -LiteralPath "$paquete.sha256" -Encoding ASCII
```

El registro de recuperación no sustituye una copia independiente. El hash externo identifica exactamente el RAR, incluido su manifiesto; no prueba que los componentes sean auténticos o estén libres de defectos. Tampoco esperes obtener el mismo hash al reconstruir y comprimir desde cero: las escrituras del invitado, las marcas de tiempo y las versiones de herramientas pueden variar.

## 16. Restauración y comprobación de portabilidad

La verificación RAR no basta por sí sola. Restaura en un directorio nuevo y coteja los archivos con el manifiesto de la carpeta original, antes de ejecutar Windows. Este ejemplo parte de la carpeta original congelada y el RAR y variables del paso anterior; si abriste una nueva sesión, vuelve a definir `$rar` y `$paquete`.

```powershell
$destino = Join-Path (Split-Path (Get-Location).Path -Parent) 'PCGA-WIN95-VERIFICACION'
if (Test-Path -LiteralPath $destino) { throw 'El destino ya existe' }
New-Item -ItemType Directory -Path $destino | Out-Null
& $rar x $paquete "$destino\"
if ($LASTEXITCODE -ne 0) { throw 'Error al restaurar' }
$original = Get-FileHash -LiteralPath '.\MANIFEST-SHA256.csv'
$restaurado = Get-FileHash -LiteralPath (Join-Path $destino 'MANIFEST-SHA256.csv')
if ($original.Hash -ne $restaurado.Hash) { throw 'Manifiesto distinto' }
$lista = Import-Csv -LiteralPath '.\MANIFEST-SHA256.csv'
foreach ($e in $lista) {
  $p = Join-Path $destino $e.Ruta
  if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { throw "Falta: $($e.Ruta)" }
  if ((Get-Item -LiteralPath $p).Length -ne [long]$e.Bytes) { throw "Tamano: $($e.Ruta)" }
  if ((Get-FileHash -LiteralPath $p).Hash -ne $e.SHA256) { throw "SHA256: $($e.Ruta)" }
}
$esperados = @($lista.Ruta) + 'MANIFEST-SHA256.csv'
$extra = @(Get-ChildItem -LiteralPath $destino -Recurse -File -Force |
  Where-Object { $_.FullName.Substring($destino.Length + 1) -notin $esperados })
if ($extra.Count -ne 0) { throw 'Ficheros adicionales' }
"CORRECTO: $($lista.Count) ficheros verificados"
```

El laboratorio confirmó la restauración íntegra de los 191 ficheros inventariados y ausencia de adicionales (además del manifiesto). El ejemplo refuerza el cotejo verificando también el CSV restaurado. Solo después se arrancó la copia extraída:

```powershell
Set-Location $destino
.\Arrancar.bat
```

Se confirmaron ocho comprobaciones: arranque sin modificar rutas, logo, fondo, pantalla completa 4:3, teclado y ratón, sonido, apagado y modo de mantenimiento independiente. Esta prueba modifica el disco de la copia restaurada, no el RAR. No la utilices como sustituto del máster congelado. La portabilidad se probó entre directorios del mismo anfitrión, no en otra máquina.

Copia el RAR y su `.sha256` al almacenamiento de preservación y verifica de nuevo el hash del RAR en destino. Mantén además una copia en otro soporte. Si el valor no coincide, no reemplaces la copia buena. La sesión comunicó que la copia en el servidor de preservación se verificó correctamente. La custodia a largo plazo exige verificaciones periódicas y pruebas de restauración independientes.

## 17. Registro público del MASTER y derivación de entornos

| Atributo | Valor |
| --- | --- |
| Identificador | PCGA-WIN95-MASTER 1.0.0 |
| Fecha de cierre | 29/11/2026 |
| Paquete interno | PCGA-WIN95-MASTER-1.0.0.rar |
| Archivos inventariados | 191 (sin contar el propio manifiesto) |
| Bytes originales inventariados | 5.024.181.170 |
| Bytes comprimidos | 787.287.842 (750,82 MiB) |
| Restauración | Verificada por el laboratorio |
| Portabilidad local | Verificada por el laboratorio |
| Distribución | Uso interno, no descargable |

SHA-256 del RAR congelado:

```text
9408C1FB55D439C61A07A4BD6A8491C5167C21E87700F973CED11A8F65A53E5E
```

Huellas seleccionadas del manifiesto interno:

| Fichero | SHA-256 |
| --- | --- |
| `configuracion\mantenimiento.conf` | `48D9A3C0880AC601727F41ECC69721E045CB7E0F542C552FEF237665504D8AE5` |
| `configuracion\win95.conf` | `A0460060BCF6DC6159A1D0FB110764E79A9BC6A91E4B5AB650FF5FE27F94A7DC` |
| `discos\win95.img` | `E8B13FEC21C5CFF93C17F9834C6004903ED7D554914F47F5F1598EF97B19574A` |
| `emulador\dosbox-x.exe` | `072C1944635CCC545A816E128625E3405FEAB559021E4EF60B2D512F97F754C0` |
| `evidencias\DXDIAG.TXT` | `43A6EB9135D267F72B5FD8C285AF35193F0D428643D6F748B3AA9C86E8B4D228` |
| `herramientas\LOGO.BMP` | `AEA82C981DBBA98B2260F98421BC6632A6C77AFB9EC2727AD5286780F3F4D7B1` |
| `herramientas\PCGA.bmp` | `0E0284F5CA9B863994167A43FF659459334326B313D614440129CDA10F77DC71` |

Los dos perfiles, DXDIAG y LOGO.BMP disponibles durante la edición de esta guía coinciden byte a byte (por SHA-256) con el manifiesto. Los hashes de disco, instaladores y RAR son registros de las comprobaciones realizadas por el laboratorio, no recalculados aquí sobre los binarios no disponibles. El contenido textual de los bloques puede tener finales de línea diferentes al fichero original.

Para crear una futura plantilla de ejecución, extrae una copia nueva del MASTER y conserva `Arrancar.bat`, `configuracion\win95.conf`, el directorio `emulador` completo, `discos\win95.img` y un directorio `medios` vacío. No arranques directamente el archivo maestro ni copies configuraciones con rutas absolutas. Los instaladores, medios de prueba y modo de mantenimiento pueden mantenerse en un entorno separado. Este diseño de plantilla reducida es una propuesta de derivación: la sesión validó el MASTER restaurado, no un paquete PORTABLE independiente. Para cada juego crea una nueva copia, verifica el punto de partida y documenta solo los cambios específicos, sin modificar el MASTER.

## 18. Diagnóstico rápido y evolutivos

| Síntoma | Qué comprobar |
| --- | --- |
| No arranca DOSBox-X | Ejecutable, paquete completo, directorio de trabajo del BAT y perfil |
| Windows vuelve al instalador | Bloque autoexec, disco IDE y BOOT C: |
| Pantalla negra tras instalación | Dar tiempo a la detección; verificar perfil y fase; no interrumpir escrituras |
| Sin Direct3D en S3 | Seleccionar Display 2, 3dfx; confirmar controlador y ejecutar su prueba |
| Sonido entrecortado tras optimizar | Revertir primero cycles=max y después el núcleo dinámico si persiste |
| CUE no abre desde unidad vacía | Usar Drive > D: > Mount a disk or CD image file, comprobar BIN y ruta relativa |
| CD con datos pero sin música | Comprobar CUE y pistas AUDIO; probar CD Player, no convertir a ISO |
| IMA con tamaño extraño | Inspeccionar formato real; no asumir RAW; conservar original |
| SHA-256 de disquete cambia | Retener evidencia, restaurar copia y proteger contra escritura |
| Logo negro pero Windows arranca | Comprobar BMP 8 bits, 320 x 400, cabecera y compresión |
| No funciona al moverlo | Comprobar BAT, directorios, permisos y dependencias del anfitrión |

Pendientes para futuras versiones: pruebas reales de Glide 2.x y 3.x y OpenGL, DirectInput y joystick, benchmarks y perfiles por juego, validación en otros anfitriones, geometrías y expulsión de disquetes, confirmación aislada de CD-DA tras montaje directo desde unidad vacía, y creación de una plantilla PORTABLE reducida con validación independiente. No condicionan el cierre del MASTER, pero delimitan su alcance.

## 19. Referencias y metodología

- [DOSBox-X: instalación de Windows 95](https://dosbox-x.com/wiki/Guide:Installing-Windows-95): guía de referencia para instalación, disco y controlador 3dfx.
- [DOSBox-X: gestión de imágenes](https://github.com/joncampbell123/dosbox-x/wiki/Guide:Managing-image-files-in-DOSBox%E2%80%90X): conceptos de montaje; algunas instrucciones históricas pueden variar según versión.
- [Notas de versión DOSBox-X 2026.06.02](https://dosbox-x.com/release-2026.06.02.html): gestión de medios en invitados y montaje desde Drive.
- [Microsoft KB Q148637, archivo histórico](https://jeffpar.github.io/kbarchive/kb/148/Q148637/): modificación del sector de arranque de disquetes.
- [WinRAR](https://www.rarlab.com/): herramienta de empaquetado utilizada.
- [Estándar de guías de ejecución y compatibilidad](/documentacion/guias/estandar-guias-ejecucion-compatibilidad/) y [estándar de preservación](/documentacion/preservacion/estandar-preservacion-digital/): criterios de documentación de PC Game Archive.

Las capturas proceden de la sesión real del 29 de noviembre de 2026, seleccionadas y recortadas para evitar publicar identificadores de licencia y elementos del escritorio anfitrión. Las decisiones sobre los formatos, perfiles de CPU, medios y conservación se basan en las pruebas descritas; las recomendaciones adicionales y mejoras de scripts se identifican como tales. Windows 95, 3dfx y las restantes marcas pertenecen a sus titulares. PC Game Archive es un proyecto documental independiente.

Conservar los videojuegos físicos también significa conservar el conocimiento necesario para volver a ejecutarlos. Una imagen íntegra de un CD no sirve de mucho si se pierde la manera de leer sus pistas de audio; un disquete aparentemente intacto puede cambiar al abrirlo; una instalación que hoy funciona puede resultar irrecuperable mañana si no se conserva su configuración. **La plataforma es reproducible precisamente porque también se preservan las decisiones, los fallos y las soluciones.**
