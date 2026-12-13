Windows 98 Segunda edición permite reconstruir un entorno de ejecución para videojuegos de finales de los noventa con hardware emulado y controladores de época. Esta guía independiente documenta **PCGA-WIN98SE MASTER v1.1.0**, construido sobre una instalación limpia de Windows 98 SE y validado con su DirectX original, 6.1a (4.06.03.0518).

La [guía de la versión 1.0.0](/documentacion/tecnica/windows-98-se-dosbox-x-portable/) permanece disponible y válida como alternativa con DirectX 9.0c. No se sustituye ni se invalida su procedimiento. Ambas referencias se conservan de forma independiente.

## 1. Objetivo y criterio de compatibilidad

Una actualización general de DirectX puede introducir diferencias de bibliotecas, interfaces y comportamiento de controladores que afecten a juegos desarrollados para versiones anteriores. Una versión más reciente no garantiza una compatibilidad superior con todos los títulos. Tampoco se presupone que DirectX 6.1a sea suficiente para todos ellos.

La nueva base conserva el DirectX que instala Windows 98 SE de forma nativa, sin instalar redistribuibles adicionales ni intentar degradar una instalación previamente actualizada. Los requisitos de cada videojuego determinarán las actualizaciones necesarias, exclusivamente sobre una copia de trabajo. El máster nunca se modifica para satisfacer un requisito particular.

## 2. Materiales y estructura

| Componente | Referencia |
| --- | --- |
| Sistema invitado | Windows 98 SE español, 4.10.2222 A |
| Emulador | DOSBox-X 2026.10.01 MinGW SDL2 x64, heredado de la base anterior |
| Procesador y memoria | Pentium MMX, 128 MB |
| Gráfica y sonido | Perfil heredado S3, Voodoo Graphics y Sound Blaster 16 |
| Controlador 3dfx | Driver Kit 3.01.00 |
| DirectX | 6.1a (4.06.03.0518), nativo |
| Herramientas anfitrión | PowerShell y WinRAR |

Se parte de una copia independiente de la estructura portable anterior, conservando el emulador, las configuraciones y los lanzadores. El disco de sistema se recrea; no se reutiliza el Windows instalado con DirectX 9.0c. Para construir la estructura desde cero, crea estos directorios y coloca en ellos el paquete portable de DOSBox-X, el kit 3dfx y el medio de instalación propio de Windows:

```powershell
New-Item -ItemType Directory -Path PCGA_WIN98SE_MASTER_v1.1.0
Set-Location PCGA_WIN98SE_MASTER_v1.1.0
'configuracion','discos','drivers','emulador','evidencias','herramientas','medios' |
    ForEach-Object { New-Item -ItemType Directory -Path $_ }
```

La ISO utilizada por la base se denomina `medios/WIN98SE_ES.iso`. El kit 3dfx se encuentra en `drivers/3dfx`. Utiliza medios y licencias propios; no se distribuyen binarios comerciales ni claves. Mantén Windows 98 aislado de Internet.

## 3. Crear una imagen nueva e instalar Windows 98 SE

Con DOSBox-X cerrado y trabajando únicamente sobre la copia candidata, retira la imagen de sistema anterior. Si partes de cero, no hay imagen que retirar. Desde la raíz del entorno abre DOSBox-X y ejecuta en su consola DOS:

```dos
IMGMAKE ".\discos\WIN98SE.img" -t hd_8gig
```

El comando de creación se ejecutó en esta experiencia. El siguiente perfil inicial y la secuencia de instalación desde los archivos del CD reproducen la receta de construcción ya documentada para la v1.0.0; se ofrecen como procedimiento reproducible, no como una transcripción de cada comando de la nueva sesión. Se confirmó la finalización de la instalación limpia, pero no se registró íntegramente la secuencia exacta de arranque del instalador.

Crea `configuracion/win98se.conf` con el perfil inicial si no dispones de la estructura anterior. En caso de reutilizarla, deja temporalmente vacía la sección de arranque automático y utiliza el núcleo normal para instalar.

```ini
[sdl]
autolock=true
fullscreen=false

[dosbox]
title=PCGA_WIN98SE
machine=svga_s3
memsize=128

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
cycles=max

[sblaster]
sbtype=sb16vibra
sbbase=220
irq=7
dma=1
hdma=5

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

Arranca desde PowerShell:

```powershell
.\emulador\dosbox-x.exe -conf .\configuracion\win98se.conf
```

Desde DOSBox-X:

```dos
IMGMOUNT C ".\discos\WIN98SE.img"
IMGMOUNT D ".\medios\WIN98SE_ES.iso" -t iso
DIR C:\
DIR D:\WIN98
C:
MD C:\WIN98
COPY D:\WIN98\*.* C:\WIN98\
DIR C:\WIN98\*.EXE
CD \WIN98
INSTALAR.EXE
```




La instalación directa desde CD también es posible; la receta de construcción conserva los CAB en `C:\WIN98` para disponer de ellos al instalar componentes y liberar la unidad óptica para los videojuegos. No omitas las comprobaciones iniciales del instalador. Utiliza `C:\WINDOWS`, instalación típica, idioma y teclado españoles, y tu licencia original. Usa `PCGA_WIN98SE` como nombre del equipo.

Tras la copia inicial de archivos, cuando el instalador solicite el primer reinicio y antes de continuar, cierra DOSBox-X y añade a `[autoexec]`:

```ini
[autoexec]
IMGMOUNT 0 empty -fs none -t floppy
IMGMOUNT 1 empty -fs none -t floppy -size 512,15,2,80
IMGMOUNT C ".\discos\WIN98SE.img" -ide 1m
IMGMOUNT D empty -t iso -ide 2m
BOOT C:
```

Arranca con el mismo comando de PowerShell y termina la detección de hardware. Las unidades extraíbles se declaran de antemano; la compatibilidad efectiva de cambio de medios y CD-DA en este perfil queda pendiente de pruebas con juegos.

**No instales ningún redistribuible de DirectX al terminar Windows.** La instalación de DirectX 6.1a forma parte del propio sistema operativo. No se requieren herramientas de desinstalación ni de reversión de versiones.

## 4. Modo de mantenimiento

Crea `configuracion/mantenimiento.conf`:

```ini
[sdl]
autolock=false
fullscreen=false

[dosbox]
title=PCGA_WIN98SE - Mantenimiento
machine=svga_s3
memsize=128

[dos]
ver=7.1

[cpu]
core=normal
cputype=pentium_mmx
cycles=max

[autoexec]
IMGMOUNT C ".\discos\WIN98SE.img"
MOUNT E ".\drivers"
MOUNT F ".\herramientas"
C:
```

Crea `Mantenimiento.bat`:

```bat
@echo off
cd /d "%~dp0"
emulador\dosbox-x.exe -conf configuracion\mantenimiento.conf
```

Este modo no ejecuta `BOOT C:`. Permite acceder a FAT32 desde DOSBox-X y transferir archivos sin compartir directorios del anfitrión durante el uso normal de Windows. E: corresponde a los controladores y F: a las herramientas. No montes directorios personales ni arranques Windows simultáneamente sobre la imagen.

## 5. Instalar el controlador 3dfx

Se utiliza el kit 3.01.00 de Voodoo Graphics conservado en la base anterior. Su INF identifica PCI VEN_121A, DEV_0001. La instalación completa incorpora los componentes del controlador, en lugar de limitarse a copiar DLL aisladas. Los datos de identificación del kit proceden de su registro histórico; las versiones individuales de las DLL no se volvieron a cotejar en esta sesión.

Apaga Windows, cierra el emulador y abre `Mantenimiento.bat`. Transfiere el kit al disco virtual:

```dos
MD C:\DRIVERS
MD C:\DRIVERS\3DFX
XCOPY E:\3DFX\*.* C:\DRIVERS\3DFX\ /S /E
DIR C:\DRIVERS\3DFX
EXIT
```

Arranca Windows mediante `Arrancar.bat`. Abre Mi PC → Propiedades → Administrador de dispositivos → Dispositivos de sonido, vídeo y juegos → 3Dfx Voodoo → Propiedades → Controlador → Actualizar controlador. Indica `C:\DRIVERS\3DFX`, desactiva la búsqueda en Windows Update y selecciona Voodoo Graphics 3D Accelerator de 3dfx Interactive. Completa la instalación y reinicia. No sustituyas los controladores S3 ni Sound Blaster por rutina.

## 6. Validación de DirectX nativo

Desde Inicio → Ejecutar, introduce `dxdiag`. En Mostrar 2 ejecuta la prueba Direct3D de Voodoo y realiza la prueba DirectDraw. Comprueba DirectSound en Sonido y DirectMusic en Música. Las cuatro pruebas fueron confirmadas satisfactoriamente por el operador después de instalar 3dfx y reiniciar, sin actualizar DirectX.

| Prueba | Resultado |
| --- | --- |
| Direct3D (Voodoo) | Correcto |
| DirectDraw | Correcto |
| DirectSound | Correcto |
| DirectMusic | Correcto |

![DXDIAG de la v1.1.0: Windows 98 SE, Pentium MMX, 128 MB y DirectX 6.1a](./img/01-dxdiag-directx-61a.png)

La pestaña Sistema acredita Windows 98 4.10.2222 A, idioma español, equipo PCGA_WIN98SE, Pentium MMX, 128 MB y DirectX 6.1a (4.06.03.0518). Los resultados de las pruebas se registran a partir de la confirmación del operador; la captura acredita la identificación del sistema, no constituye por sí sola un informe de todas las pruebas.

## 7. Configuración de ejecución portable

Conserva las secciones de hardware y arranque descritas anteriormente. El perfil final de ejecución heredado de la base anterior emplea:

```ini
[sdl]
autolock=true
fullscreen=true
fullresolution=desktop
showmenu=false

[cpu]
cputype=pentium_mmx
core=dynamic_x86
cycles=max

[render]
aspect=true
scaler=none
```

El lanzador `Arrancar.bat`, situado en la raíz, utiliza rutas relativas:

```bat
@echo off
cd /d "%~dp0"
emulador\dosbox-x.exe -conf configuracion\win98se.conf -fullscreen -nomenu
```

El modo de mantenimiento permanece separado del arranque habitual. Los perfiles se reproducen a partir de la configuración de referencia heredada, no de una nueva extracción de los archivos del RAR. No se ha acreditado en esta sesión un traslado independiente a otro anfitrión.

## 8. Empaquetado, integridad y custodia

Con Windows apagado y DOSBox-X cerrado, comprime la carpeta completa con WinRAR fuera de la raíz del entorno. El archivo definitivo es `PCGA_WIN98SE_MASTER_v1.1.0.rar`. Desde PowerShell, situado en el directorio que contiene el RAR:

```powershell
$archivo = Get-Item -LiteralPath '.\PCGA_WIN98SE_MASTER_v1.1.0.rar'
$sha256 = Get-FileHash -LiteralPath $archivo.FullName -Algorithm SHA256
"$($sha256.Hash) *$($archivo.Name)" |
    Set-Content -LiteralPath "$($archivo.FullName).sha256" -Encoding ASCII
Get-Content -LiteralPath "$($archivo.FullName).sha256"
```

La v1.1.0 utiliza la huella externa del paquete; no se generó un manifiesto interno nuevo. Conserva el RAR y su fichero `.rar.sha256` juntos en `ENTORNOS_BASE/WIN98SE/`, sin sobrescribir la versión anterior. Calcula el SHA-256 del RAR en destino y compara con el original:

```powershell
Get-FileHash -LiteralPath '.\PCGA_WIN98SE_MASTER_v1.1.0.rar' -Algorithm SHA256 |
    Format-List
```

| Registro | Resultado |
| --- | --- |
| Paquete | PCGA_WIN98SE_MASTER_v1.1.0.rar |
| Fichero externo | PCGA_WIN98SE_MASTER_v1.1.0.rar.sha256 |
| SHA-256 | `61B2392B730965A4AB1AC853965C5B78FACB86C8C849F7F861C238C4C3E188C0` |
| Custodia | Confirmada; SHA-256 idéntico en origen y servidor |

## 9. Alcance y utilización futura

La base queda formalizada y custodiada con DirectX nativo y las cuatro pruebas multimedia satisfactorias. No se ha acreditado una restauración y arranque específicos desde el nuevo RAR, una copia de seguridad independiente, ni pruebas funcionales de Glide, OpenGL, CD-DA o en otros anfitriones. No se afirma compatibilidad universal ni mejora cuantitativa de rendimiento.

Para utilizarla, verifica la huella del RAR y extrae una copia independiente. Instala cada juego y sus dependencias únicamente en esa copia. Si exige otra versión de DirectX, registra la versión instalada y repite las pruebas pertinentes. Conserva el máster intacto y utiliza la versión 1.0.0 como alternativa cuando resulte apropiada.

## Referencias técnicas

- [Guía de instalación de Windows 98 de DOSBox-X](https://dosbox-x.com/wiki/Guide:Installing-Windows-98).
- [Sitio oficial de DOSBox-X](https://dosbox-x.com/).
