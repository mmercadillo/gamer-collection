Windows 98 Second Edition representa una etapa en la que convivían los juegos de DOS, las aplicaciones de Windows de 16 y 32 bits, DirectX y las aceleradoras 3dfx. Recuperar este entorno permite conservar no solo los soportes físicos, sino también las condiciones técnicas necesarias para volver a utilizar una parte importante del catálogo.

Esta guía documenta la construcción real de **PCGA-WIN98SE MASTER v1.0.0**, realizada el 3 de diciembre de 2026. El entorno arranca directamente a pantalla completa, conserva la proporción 4:3 y dispone de un modo de mantenimiento independiente. La imagen maestra fue comprimida, cotejada tras la extracción y custodiada con su huella SHA-256.

![Escritorio de Windows 98 SE durante la sesión de instalación](./img/01-escritorio.png)

> Alcance: las pruebas se realizaron en un único anfitrión. La receta recoge las operaciones comunicadas por el operador, no una segunda reconstrucción independiente. No se distribuyen el sistema operativo, sus claves, los controladores, DirectX ni el disco virtual. Utiliza medios y licencias propios; mantén el invitado antiguo aislado de Internet.

## 1. Materiales y perfil de referencia

| Componente | Referencia |
| --- | --- |
| Invitado | Windows 98 Segunda edición español, 4.10.2222 A |
| Emulador | DOSBox-X 2026.10.01, MinGW SDL2 x64 portable |
| CPU / RAM | Pentium MMX / 128 MB |
| Disco | RAW FAT32, 8.414.461.440 bytes |
| Gráfica | S3 Trio32/64 PCI, escritorio 800 × 600, 16 bits |
| Aceleradora | Voodoo Graphics, kit 3.01.00, 8 MB reconocidos |
| Audio | Sound Blaster 16 Plug and Play |
| DirectX | 9.0c, 4.09.0000.0904 |
| Herramientas | PowerShell, WinRAR |

Consulta la [guía oficial de DOSBox-X para Windows 98](https://dosbox-x.com/wiki/Guide:Installing-Windows-98), el [sitio oficial del emulador](https://dosbox-x.com/) y nuestra [guía de Windows 95](/documentacion/tecnica/windows-95-dosbox-x-portable/). Reutilizamos los binarios del entorno Windows 95 en lugar de introducir una versión diferente. El ejecutable medía 25.869.824 bytes. Se necesita un sistema de archivos anfitrión que admita imágenes superiores a 4 GB y espacio para el disco, las copias temporales y una restauración completa.

## 2. Crear la estructura y verificar el medio

Desde el directorio padre, no desde una carpeta que ya tenga ese nombre:

```powershell
New-Item -ItemType Directory -Path PCGA_WIN98SE
Set-Location PCGA_WIN98SE
'configuracion','discos','drivers','emulador','evidencias','herramientas','medios' |
    ForEach-Object { New-Item -ItemType Directory -Path $_ }
```

Conserva los siete directorios, aunque alguno permanezca vacío. Copia el paquete completo de DOSBox-X en `emulador` y la ISO de instalación en `medios`. No copies el disco virtual ni la configuración de Windows 95.

| Dato del medio | Valor |
| --- | --- |
| Nombre original | Microsoft Windows 98 SE - Español.iso |
| Nombre normalizado | WIN98SE_ES.iso |
| Tamaño | 619.915.264 bytes |
| SHA-256 | `156A3ACADE01F1C1A5A658FC24916922EAAD3FC1E7F57B5E6D38D59556334978` |

```powershell
Get-FileHash -LiteralPath '.\medios\Microsoft Windows 98 SE - Español.iso' -Algorithm SHA256
Rename-Item -LiteralPath '.\medios\Microsoft Windows 98 SE - Español.iso' -NewName 'WIN98SE_ES.iso'
Get-FileHash .\medios\WIN98SE_ES.iso -Algorithm SHA256
```

En la sesión real falló el montaje con el nombre original. El renombrado ASCII resolvió la incidencia y ambas huellas coincidieron. Se recomienda evitar caracteres no ASCII y espacios en los nombres de imágenes. La huella identifica la copia examinada, no demuestra por sí sola su autenticidad ni su licencia. No se realizó una nueva lectura de un CD físico.

## 3. Crear el disco virtual

Desde la raíz del entorno, ejecuta ` .\emulador\dosbox-x.exe` en PowerShell. En el DOS interno:

```dos
IMGMAKE ".\discos\WIN98SE.img" -t hd_8gig
```

En la sesión se utilizó la ruta absoluta equivalente. La geometría obtenida fue 1023 cilindros, 255 cabezas, 63 sectores por pista y 512 bytes por sector. La imagen FAT32 ocupa exactamente 8.414.461.440 bytes.

Cierra el emulador. Crea `configuracion/win98se.conf` con el siguiente perfil inicial; la sección de arranque se incorporará después de la primera fase de instalación.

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

El núcleo normal se utiliza durante la instalación. NE2000 queda deshabilitada. El perfil reproduce las instrucciones de la sesión, no es una extracción byte a byte del fichero final.

## 4. Instalación desde el disco virtual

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

![Montaje de la ISO y listado de su directorio WIN98](./img/03-medio.png)

![Ejecutables copiados a C: e instalador localizado](./img/02-instaladores.png)

![Asistente de instalación iniciado desde C:](./img/04-instalacion.png)

La instalación directa desde CD también es posible, pero se eligió conservar los CAB en `C:\WIN98` para disponer de ellos al instalar componentes y liberar la unidad óptica para los videojuegos. No se omitieron las comprobaciones iniciales del instalador. Utiliza `C:\WINDOWS`, instalación típica, idioma y teclado españoles, y tu licencia original. La identificación final del equipo que muestra DXDIAG es `PCGAWIN98SE`.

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

## 5. Validar Windows y sus controladores nativos

En Mi PC, Propiedades, verifica Windows 98 Segunda edición 4.10.2222 A y 128 MB. En Administrador de dispositivos se reconocieron S3 Trio32/64 PCI, Voodoo, Creative Sound Blaster 16 Plug and Play, CD-ROM ATAPI y puerto de juegos. No se observaron conflictos en los dispositivos desplegados.

![Hardware detectado automáticamente](./img/05-dispositivos.png)

En Propiedades de pantalla, Configuración, se confirmó 800 × 600 con 16 bits de color. La S3 mostró 4 MB en DXDIAG pese a los 8 MB configurados en el emulador; se conservó el perfil funcional. La Voodoo mostró 8 MB. No se sustituyeron S3 ni SB16.

![Configuración de pantalla](./img/06-pantalla.png)

Ejecuta `dxdiag`. La versión inicial fue DirectX 6.1a (4.06.03.0518). Ejecuta DirectDraw en ambos adaptadores, Direct3D en Voodoo, DirectSound y DirectMusic. Las cinco pruebas fueron satisfactorias, según el operador. Direct3D no estaba disponible en la S3: la aceleradora secundaria es la encargada de esa función.

![DirectDraw de S3 antes de la actualización](./img/07-s3.png)

![Voodoo con controlador original de Windows](./img/08-voodoo-nativa.png)

![Sound Blaster 16 en DXDIAG](./img/09-sonido.png)

![DirectMusic y sintetizador Microsoft](./img/10-musica.png)

Apaga Windows y cierra el emulador. Conserva una copia de seguridad fuera de la raíz, cotejando original y copia:

```powershell
Copy-Item -LiteralPath .\discos\WIN98SE.img -Destination ..\WIN98SE_DX61A_BACKUP.img
Get-FileHash .\discos\WIN98SE.img -Algorithm SHA256
Get-FileHash ..\WIN98SE_DX61A_BACKUP.img -Algorithm SHA256
```

Ambas huellas coincidieron. No arranques nunca las dos copias simultáneamente ni copies una imagen que esté abierta.

## 6. Modo de mantenimiento y transferencia de archivos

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

## 7. Actualizar a DirectX 9.0c

Se reutilizó el redistribuible `directx-9-0c-directx_9c_redist.exe`, de 35.113.704 bytes. Windows anfitrión confirmó firma Authenticode válida de Microsoft Corporation. Los metadatos 6.00.2600.0000 pertenecen al autoextractor, no a la versión instalada de DirectX. SHA-256:

```text
F74473FA200866A193445618E64A3B15633511D4E683DA988FCD20A3213AEFF5
```

No todas las revisiones posteriores de DirectX 9.0c son compatibles con Windows 98. Esta distribución concreta sí se instaló y probó. Extrae el paquete con WinRAR en `herramientas/DIRECTX/EXTRAIDO`, conservando el original en `herramientas/DIRECTX`. No instales DirectX antiguo en el anfitrión.

Apaga Windows, abre `Mantenimiento.bat` y transfiere los archivos:

```dos
MD C:\TOOLS
MD C:\TOOLS\DIRECTX
XCOPY F:\DIRECTX\EXTRAIDO\*.* C:\TOOLS\DIRECTX\ /S /E
DIR C:\TOOLS\DIRECTX\DXSETUP.EXE
EXIT
```

Arranca el invitado y ejecuta `C:\TOOLS\DIRECTX\DXSETUP.EXE` desde Inicio, Ejecutar. Finaliza el asistente y reinicia. DXDIAG confirmó DirectX 9.0c (4.09.0000.0904). Repite las cinco pruebas anteriores: todas fueron satisfactorias. No se instalaron versiones intermedias de DirectX. La actualización del runtime no añade al hardware Voodoo capacidades 3D modernas.

![DirectX 9.0c instalado](./img/11-directx.png)

## 8. Evaluar el núcleo dinámico

Con Windows apagado y DOSBox-X cerrado, conserva una copia externa de `win98se.conf`. Cambia únicamente `core=normal` a `core=dynamic_x86` en el perfil de arranque. Mantén el Pentium MMX, `cycles=max` y 128 MB. Arranca Windows y repite las cinco pruebas multimedia. Todas fueron satisfactorias; DXDIAG siguió estimando unos 60 MHz. No se ha medido una mejora cuantitativa del rendimiento: se evaluará con videojuegos. El modo de mantenimiento sigue usando el núcleo normal.

Conserva `core=normal` como alternativa si un título presenta problemas.

## 9. Incorporar el controlador original de 3dfx

DXDIAG funcionaba con la Voodoo nativa, pero no había DLL de Glide en `C:\WINDOWS\SYSTEM`. Se reutilizó el kit 3.01.00 de PCGA-WIN95, compatible con Windows 95/98 y DOS. El INF identifica PCI VEN_121A, DEV_0001 (Voodoo Graphics), aunque el README contiene menciones inconsistentes a Voodoo2. No es un paquete Voodoo2 seleccionado al azar.

| Componente | Versión |
| --- | --- |
| Driver Kit | 3.01.00 |
| Glide 2 | 2.48.00.0455 |
| Glide 3 | 3.04.00.0455 |
| DirectX Driver Release | 2.17 |
| DirectX Driver | 4.10.01.0017 (README) |
| OpenGL ICD | 1.0.0.0438 |

El INF sustituye componentes gráficos, añade entradas de registro y el panel 3dfx, e incorpora Glide y OpenGL; por ello se utilizó la instalación completa, en vez de copiar DLL aisladas. La emulación nativa de Voodoo no necesita wrappers externos por defecto.

Apaga el invitado y cierra el emulador. Haz una segunda copia de seguridad con DirectX 9.0c y verifica sus hashes antes de continuar:

```powershell
Copy-Item -LiteralPath .\discos\WIN98SE.img -Destination ..\WIN98SE_DX90C_BACKUP.img
Get-FileHash .\discos\WIN98SE.img -Algorithm SHA256
Get-FileHash ..\WIN98SE_DX90C_BACKUP.img -Algorithm SHA256
Copy-Item -LiteralPath ..\PCGA-WIN95\drivers\3dfx -Destination .\drivers\3dfx -Recurse
```

Desde `Mantenimiento.bat`:

```dos
MD C:\DRIVERS
MD C:\DRIVERS\3DFX
XCOPY E:\3DFX\*.* C:\DRIVERS\3DFX\ /S /E
DIR C:\DRIVERS\3DFX
EXIT
```

En Windows 98 SE, abre Mi PC, Propiedades, Administrador de dispositivos, Dispositivos de sonido, vídeo y juegos, 3Dfx Voodoo. En Controlador, Actualizar controlador, indica `C:\DRIVERS\3DFX`; desactiva Windows Update y selecciona Voodoo Graphics 3D Accelerator de 3dfx Interactive. Reinicia. No modifiques S3 ni Sound Blaster.

![Controlador de 3dfx instalado](./img/12-controlador.png)

Comprueba desde una ventana de MS-DOS:

```dos
DIR C:\WINDOWS\SYSTEM\GLIDE*.DLL
DIR C:\WINDOWS\GLIDE2X.OVL
DIR C:\WINDOWS\SYSTEM\3DFXOGL.DLL
DIR C:\WINDOWS\SYSTEM\FXMEMMAP.VXD
```

| Biblioteca | Bytes confirmados |
| --- | --- |
| GLIDE2X.DLL | 216.064 |
| GLIDE3X.DLL | 244.224 |
| GLIDE2X.OVL | 195.815 |
| 3DFXOGL.DLL | 961.024 |
| FXMEMMAP.VXD | 8.072 |

![Bibliotecas Glide instaladas](./img/13-glide.png)

![Componentes adicionales de 3dfx](./img/14-componentes.png)

En DXDIAG, Pantalla 2, se reconoció `mm3dfx.drv`, fecha 29/04/1999, 8 MB, DDI 5 y sin aceleración AGP ni certificación WHQL. Las pruebas DirectDraw y Direct3D fueron satisfactorias. No se intentó resolver las advertencias propias de un controlador histórico no certificado.

![Validación de Direct3D y DirectDraw tras instalar el kit](./img/15-dxdiag-final.png)

## 10. Evidencias y configuración portable final

Guarda la información de DXDIAG en `C:\DXDIAG.TXT`. Apaga Windows, abre el modo de mantenimiento y copia el fichero al anfitrión:

```dos
MOUNT G ".\evidencias"
COPY C:\DXDIAG.TXT G:\DXDIAG.TXT
EXIT
```

El informe final obtenido medía 27.354 bytes (sustituyó al anterior de 27.542 bytes). Se conserva en el máster privado; no se incluye aquí un informe no facilitado al editor ni identificadores de producto de Windows.

En `win98se.conf`, conserva las demás secciones y deja:

```ini
[sdl]
autolock=true
fullscreen=true
fullresolution=desktop
showmenu=false
```

```ini
[cpu]
cputype=pentium_mmx
core=dynamic_x86
cycles=max
```

```ini
[render]
aspect=true
scaler=none
```

Crea `Arrancar.bat` en la raíz:

```bat
@echo off
cd /d "%~dp0"
emulador\dosbox-x.exe -conf configuracion\win98se.conf -fullscreen -nomenu
```

Se confirmó el arranque automático a pantalla completa sin menús y con proporción original 4:3. Mantén el modo de mantenimiento en ventana. Las rutas relativas y `cd /d "%~dp0"` permiten trasladar el entorno completo sin editar las configuraciones. Con Windows apagado y el emulador cerrado, copia el directorio a otra ubicación y prueba ambos lanzadores, sonido y apagado. El operador confirmó el resultado satisfactorio en el mismo anfitrión.

## 11. Congelar, verificar y custodiar el MASTER

No vuelvas a arrancar la referencia una vez generado el manifiesto: Windows modifica el disco al ejecutarse. Desde la raíz, con el emulador cerrado:

```powershell
$raiz = (Get-Location).Path
Get-ChildItem -LiteralPath $raiz -Recurse -File -Force |
    Where-Object { $_.FullName -ne (Join-Path $raiz 'MANIFEST-SHA256.csv') } |
    Sort-Object FullName |
    ForEach-Object {
        [PSCustomObject]@{
            Ruta = $_.FullName.Substring($raiz.Length + 1)
            Bytes = $_.Length
            SHA256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
        }
    } | Export-Csv -LiteralPath .\MANIFEST-SHA256.csv -NoTypeInformation -Encoding UTF8
```

El manifiesto excluye su propio fichero. Se inventariaron 189 archivos y el CSV medía 20.881 bytes. Comprime la carpeta completa con WinRAR (RAR sólido, mejor compresión, sin contraseña ni volúmenes, verificación habilitada), fuera del directorio original. Conserva los siete subdirectorios. Genera el fichero externo de integridad:

```powershell
$rar = Get-Item -LiteralPath '..\PCGA_WIN98SE_MASTER_v1.0.0.rar'
$hash = Get-FileHash -LiteralPath $rar.FullName -Algorithm SHA256
'{0}  {1}' -f $hash.Hash, $rar.Name |
    Set-Content -LiteralPath ($rar.FullName + '.sha256') -Encoding ASCII
```

Extrae el RAR en una ubicación independiente. Antes de arrancar la copia, coteja el manifiesto:

```powershell
$manifest = Import-Csv .\MANIFEST-SHA256.csv
$errores = @(
    foreach ($archivo in $manifest) {
        if (-not (Test-Path -LiteralPath $archivo.Ruta -PathType Leaf)) {
            "NO ENCONTRADO: $($archivo.Ruta)"
            continue
        }
        $fichero = Get-Item -LiteralPath $archivo.Ruta
        $hash = Get-FileHash -LiteralPath $archivo.Ruta -Algorithm SHA256
        if ($fichero.Length -ne [long]$archivo.Bytes -or $hash.Hash -ne $archivo.SHA256) {
            "ERROR DE INTEGRIDAD: $($archivo.Ruta)"
        }
    }
)
"Archivos comprobados: $($manifest.Count)"
"Errores detectados: $($errores.Count)"
$errores
```

El operador confirmó la restauración y el cotejo sin incidencias. Copia el RAR y su `.sha256` a la custodia privada `ENTORNOS_BASE/WIN98SE/` y verifica de nuevo el hash del RAR en destino.

| Registro | Resultado |
| --- | --- |
| Fecha | 03/12/2026 |
| Archivo | PCGA_WIN98SE_MASTER_v1.0.0.rar |
| Tamaño | 838.885.319 bytes |
| Archivos inventariados | 189 (190 con el manifiesto) |
| SHA-256 del RAR | `50BF3C9F594427C72068827122A147B4AC040AB74B478817A1FFCE91FFE7417E` |
| SHA-256 del disco congelado | `F8327FDEC4F5EEE1971CBE8636396F5D5FA8794C7B830ECC40D4857080BB766C` |
| Custodia | Coincidencia de huella en PCGA-MASTER-01 confirmada por el operador |

## 12. Alcance de las pruebas y próximos usos

| Capacidad | Estado |
| --- | --- |
| Arranque, pantalla completa, 4:3, mantenimiento | Validado en el mismo anfitrión, incluida copia trasladada |
| DirectDraw S3 / Voodoo y Direct3D Voodoo | Validados con DirectX original, 9.0c y núcleo dinámico; Voodoo vuelto a probar tras cambiar el driver |
| DirectSound y DirectMusic | Validados antes y después de DirectX y del cambio de núcleo |
| Glide 2/3, Glide DOS y OpenGL | Bibliotecas instaladas, funcionamiento con juegos pendiente |
| CD-DA y cambio efectivo de medios | Pendientes de validación específica |
| Restauración | Extracción y cotejo confirmados; arranque específico de la copia extraída no confirmado expresamente |
| Otros anfitriones, rendimiento y copia independiente | Pendientes |

La finalidad de la base es reutilizarla sin reinstalar el sistema para cada pieza. Para preservar un videojuego, verifica el RAR, extrae una copia independiente, instala desde los soportes preservados, realiza las pruebas pertinentes y registra los cambios. El MASTER permanece intacto. Los componentes comerciales se custodian privadamente; la guía es pública y reproducible a partir de materiales propios.
