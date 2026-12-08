Windows XP amplía el laboratorio de PC Game Archive a una generación de videojuegos y aplicaciones de 32 bits que ya no siempre puede ejecutarse directamente en sistemas actuales. Esta guía recoge la construcción del quinto entorno base del archivo, **PCGA-WINXP MASTER v1.0.0**, formalizado el 8 de diciembre de 2026 con QEMU, un disco virtual QCOW2 y dos lanzadores portables.

![Primer escritorio de Windows XP durante la instalación](./img/02-escritorio.png)

> Alcance: videojuegos que no requieren aceleración 3D por hardware. DirectDraw por software y DirectSound comprobados. La portabilidad se verificó entre carpetas del mismo anfitrión, no entre equipos físicos diferentes. La guía recoge operaciones confirmadas por el operador; no constituye una segunda reconstrucción independiente. Utiliza medios y licencias propios. Mantén Windows XP aislado de Internet.

## 1. Materiales y perfil de referencia

| Componente | Referencia |
| --- | --- |
| Invitado | Windows XP Professional SP3 español, 32 bits, compilación 2600.xpsp_sp3_qfe.111025-1623 |
| Emulador | QEMU-3dfx-arch 10.1.2-2, build 10.1.2.r612.4e6c782, UCRT64 |
| Anfitrión de prueba | Windows x64, AMD Ryzen 5 PRO 4650U |
| CPU invitada | Modelo Pentium III con extensiones adicionales en el perfil definitivo, 1 CPU, TCG |
| RAM | 1.024 MB |
| Disco | QCOW2, 20 GiB, IDE, NTFS |
| Vídeo | VGA estándar QEMU, controlador QBochs x86 1.02.0.0 |
| Audio | Intel AC97, controlador nativo de XP, DirectSound anfitrión |
| DirectX | 9.0c, 4.09.0000.0904 |
| Entrada | Ratón PS/2, teclado emulado |
| Red | Deshabilitada |
| Herramientas | PowerShell, Dependencies, mkisofs incluido en QEMU, WinRAR |

Fuentes de los componentes: [distribución QEMU-3dfx-arch](https://github.com/kharovtobi/qemu-3dfx-arch/releases), [QBochs](https://github.com/qemus/qemu-bochs), [MSYS2](https://www.msys2.org/). Selecciona las versiones indicadas, no sustituyas automáticamente por la última publicación. Reserva espacio para el paquete extraído, el disco y las copias temporales. No se distribuyen binarios, claves ni imágenes comerciales en esta guía.

## 2. Crear la estructura y preparar el medio

Desde el directorio padre, en PowerShell:

```powershell
New-Item -ItemType Directory -Path PCGA_WINXP
Set-Location PCGA_WINXP
'configuracion','discos','drivers','emulador','evidencias','herramientas','medios' |
    ForEach-Object { New-Item -ItemType Directory -Path $_ }
```

Conserva los siete directorios, aunque alguno permanezca vacío. Extrae el paquete completo de QEMU en `emulador`, con `qemu-system-i386.exe` directamente dentro. Conserva Dependencies en `herramientas/Dependencies`. Copia el medio de instalación a `medios/WinXP_PROF_SP3.iso`.

| Medio examinado | Valor |
| --- | --- |
| Nombre | WinXP_PROF_SP3.iso |
| Tamaño | 707.788.800 bytes |
| SHA-256 | `3753E8C1B347677B26CB295334A9BFBE0E9C22FE3E1B32DA1C313CC1E46357C4` |

```powershell
Get-Item .\medios\WinXP_PROF_SP3.iso
Get-FileHash .\medios\WinXP_PROF_SP3.iso -Algorithm SHA256
```

La huella identifica la copia utilizada, no certifica que sea una distribución original de Microsoft ni su licencia. Su procedencia exacta no fue acreditada. Para reproducir la guía utiliza un medio autorizado de XP SP3 x86; no es necesario que tenga esta misma huella si se trata de otra edición legítima compatible.

## 3. Preparar QEMU y comprobar sus dependencias

Desde la raíz, verifica los ejecutables antes de crear el disco:

```powershell
foreach ($exe in @('qemu-system-i386.exe','qemu-system-x86_64.exe','qemu-img.exe')) {
    & ".\emulador\$exe" --version
    Write-Host "$exe : $LASTEXITCODE"
}
```

El paquete utilizado contenía ejecutables de anfitrión x64; `qemu-system-i386.exe` emula un invitado x86. En esta distribución el primer intento terminó con `0xC0000135` debido a dos dependencias ausentes. El análisis de importaciones mediante Dependencies permitió localizar `libngtcp2-16.dll` y `libngtcp2_crypto_ossl-0.dll`.

Se recuperaron del paquete UCRT64 de MSYS2 `mingw-w64-ucrt-x86_64-ngtcp2-1.17.0-1-any.pkg.tar.zst` (20/10/2025). Extrae el paquete con una herramienta compatible con TAR y Zstandard y copia únicamente esas dos DLL desde su directorio `ucrt64/bin` a `emulador`. No instales MSYS2 en el anfitrión ni copies bibliotecas de arquitecturas o entornos de compilación distintos.

```powershell
# Sustituye la ruta por la carpeta real donde has extraido el paquete.
$bin = Read-Host 'Ruta del directorio ucrt64/bin extraido'
Copy-Item (Join-Path $bin 'libngtcp2-16.dll') .\emulador\
Copy-Item (Join-Path $bin 'libngtcp2_crypto_ossl-0.dll') .\emulador\
foreach ($exe in @('qemu-system-i386.exe','qemu-system-x86_64.exe','qemu-img.exe')) {
    & ".\emulador\$exe" --version
    if ($LASTEXITCODE -ne 0) { throw "No funciona $exe" }
}
```

Los tres ejecutables devolvieron código 0 tras incorporar las bibliotecas. El emulador quedó operativo sin instalación deliberada de componentes en el anfitrión. La prueba no acredita ausencia de todas las dependencias del sistema anfitrión ni compatibilidad universal. Se utiliza TCG, sin activar Hyper-V ni WHPX.

## 4. Crear el disco virtual

```powershell
.\emulador\qemu-img.exe create -f qcow2 .\discos\winxp.qcow2 20G
.\emulador\qemu-img.exe info .\discos\winxp.qcow2
.\emulador\qemu-img.exe check .\discos\winxp.qcow2
```

La capacidad virtual es 21.474.836.480 bytes; los clústeres son de 64 KiB. QCOW2 crece según se escriben datos. No es una imagen sectorial del medio original; es el disco de ejecución del sistema invitado.

## 5. Instalar Windows XP

Crea `Mantenimiento.bat` en la raíz con este perfil inicial. El arranque único desde CD permite que los reinicios de instalación continúen desde el disco duro. Se emplea el monitor en la consola anfitriona para poder operar sin depender de combinaciones de teclas dentro de SDL.

```bat
@echo off
setlocal
cd /d "%~dp0"
title PC Game Archive - Windows XP - Mantenimiento

"%~dp0emulador\qemu-system-i386.exe" ^
    -name "PCGA Windows XP - Mantenimiento" ^
    -machine pc ^
    -accel tcg ^
    -cpu pentium3 ^
    -smp 1 ^
    -m 1024 ^
    -rtc base=localtime ^
    -display sdl ^
    -monitor stdio ^
    -vga std ^
    -audiodev dsound,id=audio0 ^
    -device AC97,audiodev=audio0 ^
    -nic none ^
    -drive file=discos/winxp.qcow2,format=qcow2,if=ide,index=0 ^
    -drive file=medios/WinXP_PROF_SP3.iso,media=cdrom,format=raw,if=ide,index=2,readonly=on ^
    -boot order=c,once=d,menu=on

if errorlevel 1 pause
endlocal
```

Ejecuta ` .\Mantenimiento.bat` desde PowerShell. En la instalación de XP, selecciona el disco IDE de aproximadamente 20.474 MB, crea una única partición y formatéala en NTFS (rápido, al tratarse de una imagen virtual nueva). Completa la instalación en español con tus datos y licencia autorizados. No conectes el invitado a Internet.

![Reconocimiento del disco IDE en el instalador](./img/01-instalacion.png)

Después del primer escritorio, comprueba la versión con `winver` y abre el Administrador de dispositivos. El audio AC97 fue reconocido de forma nativa (`ac97intc.sys`, versión 5.10.0000.3523). No fue necesaria una instalación adicional de DirectX para obtener DirectX 9.0c.

Apaga XP normalmente. En `Mantenimiento.bat`, sustituye `-boot order=c,once=d,menu=on` por `-boot order=c,menu=on`. Antes de instalar controladores, puedes preservar la instalación limpia como punto de recuperación fuera de la futura base congelada:

```powershell
Copy-Item .\discos\winxp.qcow2 .\discos\winxp_pre_drivers.qcow2
Get-FileHash .\discos\winxp*.qcow2 -Algorithm SHA256
```

No copies imágenes con el emulador abierto. Ambas huellas coincidieron en la sesión real.

## 6. Instalar el controlador gráfico QBochs

El adaptador VGA estándar presenta el identificador PCI `VEN_1234&DEV_1111&SUBSYS_11001AF4&REV_02`. Se utilizó QBochs x86 1.02.0.0 (20/08/2026), cuyo INF incluye el identificador correspondiente. En la sesión se obtuvo la compilación x86 de los artefactos de GitHub Actions de QBochs. Su disponibilidad histórica puede variar; no se ha cotejado de nuevo la descarga. Conserva los dos archivos en `drivers/QBochs/x86/`.

| Archivo | SHA-256 de la copia utilizada |
| --- | --- |
| qbochs.inf | `B16C6C006F8B87CC5AD2031B3C589ECB5D50DF7059C7C4531C6A07D29766A73B` |
| qbochs.sys | `66D6EA7BF8B0CD3CB80B2B8CF5CE6306648F4D66D8836C67B676F7F6C4024F55` |

```powershell
Get-FileHash .\drivers\QBochs\x86\* -Algorithm SHA256
.\emulador\extra\mkisofs\mkisofs.exe -J -R -V QBOCHS -o .\medios\QBochs.iso .\drivers\QBochs\x86
```

Arranca `Mantenimiento.bat`. En la consola del monitor de QEMU (no en el símbolo del sistema invitado):

```text
info block
change ide1-cd0 medios/QBochs.iso
```

`info block` permitió identificar `ide1-cd0` como la unidad de CD. Si el nombre difiere en otra configuración, usa el identificador que muestre el monitor. Dentro de XP, abre Administrador de dispositivos, selecciona el adaptador de pantalla, actualiza el controlador manualmente y elige «Utilizar disco». Selecciona `D:\qbochs.inf` (ajusta la letra si es distinta). No utilices un controlador destinado a otra tarjeta ni fuerces un identificador incompatible.

En Propiedades de pantalla selecciona una resolución soportada y color de 32 bits. Se comprobó el modo 1024 × 600 a 60 Hz en DXDIAG; el controlador también produjo una captura nativa de 1280 × 768. No se exige una resolución fija para todos los juegos. Si el escalado de la ventana produce distorsiones, vuelve a ajustar la resolución invitada y restaura la ventana.

![DXDIAG reconoce el adaptador QBochs y muestra la ausencia de aceleración gráfica](./img/03-qbochs.png)

![Información del sistema en DXDIAG, capturada directamente desde el framebuffer QBochs](./img/04-escritorio-qbochs.png)

## 7. Sonido, DirectDraw y optimización de la interfaz

Ejecuta `dxdiag` desde Inicio > Ejecutar. En Pantalla, pulsa Probar DirectDraw y completa las pruebas visuales. En Sonido, pulsa Probar DirectSound y confirma las muestras audibles. En la sesión ambas pruebas se superaron, también después de consolidar el entorno. DirectDraw funciona por software; que la prueba sea satisfactoria no implica aceleración por hardware. AC97 usa el controlador nativo del invitado.

![DXDIAG reconoce el audio Intel AC97 y su controlador ac97intc.sys](./img/05-sonido-ac97.png)

Para mejorar la respuesta del escritorio y del ratón al pasar sobre menús y ventanas, abre `sysdm.cpl`, pestaña Opciones avanzadas > Rendimiento > Configuración, selecciona «Ajustar para obtener el mejor rendimiento» y aplica. Se observó una mejora clara de fluidez. Mantén el ratón PS/2 predeterminado. No se dispone de una medición cuantitativa de latencia o FPS.

## 8. Lanzadores definitivos y uso de medios

Apaga el invitado. Sustituye el lanzador de mantenimiento por el perfil definitivo y crea el de ejecución. Se mantienen los parámetros de CPU adicionales probados en la sesión: no describen un Pentium III físico real; son el modelo y las extensiones que se solicitaron a QEMU. El anfitrión de referencia es x64.

`Arrancar.bat`:

```bat
@echo off
setlocal
cd /d "%~dp0"
title PC Game Archive - Windows XP

"%~dp0emulador\qemu-system-i386.exe" ^
    -name "PCGA Windows XP" ^
    -machine pc ^
    -accel tcg ^
    -cpu pentium3,+sse2,+sse3,+ssse3,+sse4.1,+sse4.2,+popcnt ^
    -smp 1 ^
    -m 1024 ^
    -rtc base=localtime ^
    -display sdl ^
    -full-screen ^
    -monitor none ^
    -vga std ^
    -audiodev dsound,id=audio0 ^
    -device AC97,audiodev=audio0 ^
    -nic none ^
    -drive file=discos/winxp.qcow2,format=qcow2,if=ide,index=0 ^
    -drive media=cdrom,if=ide,index=2 ^
    -boot order=c

if errorlevel 1 pause
endlocal
```

`Mantenimiento.bat`:

```bat
@echo off
setlocal
cd /d "%~dp0"
title PC Game Archive - Windows XP - Mantenimiento

"%~dp0emulador\qemu-system-i386.exe" ^
    -name "PCGA Windows XP - Mantenimiento" ^
    -machine pc ^
    -accel tcg ^
    -cpu pentium3,+sse2,+sse3,+ssse3,+sse4.1,+sse4.2,+popcnt ^
    -smp 1 ^
    -m 1024 ^
    -rtc base=localtime ^
    -display sdl ^
    -monitor stdio ^
    -vga std ^
    -audiodev dsound,id=audio0 ^
    -device AC97,audiodev=audio0 ^
    -nic none ^
    -drive file=discos/winxp.qcow2,format=qcow2,if=ide,index=0 ^
    -drive file=medios/WinXP_PROF_SP3.iso,media=cdrom,format=raw,if=ide,index=2,readonly=on ^
    -boot order=c,menu=on

if errorlevel 1 pause
endlocal
```

Guarda ambos BAT con codificación ASCII en la raíz. El directorio de trabajo se obtiene de `%~dp0`; todas las rutas de imágenes son relativas a él. El modo normal arranca a pantalla completa con CD vacío, mientras que mantenimiento mantiene una consola interactiva y monta el instalador en modo solo lectura. En mantenimiento puedes montar otros medios con `change ide1-cd0 medios/nombre.iso`. No arranques simultáneamente ambos modos contra el mismo QCOW2.

Atajos SDL: `Ctrl+Alt+F` alterna ventana y pantalla completa; `Ctrl+Alt+G` libera o captura la entrada. Una vez liberada, puedes cambiar a una aplicación del anfitrión. Utiliza el apagado normal del invitado; el monitor `system_powerdown` solicita apagado ACPI si se necesita recuperar el control. Los atajos se indican como controles de SDL; no se registró una prueba independiente de cada combinación.

## 9. Consolidación y validación de portabilidad

La base contiene el disco principal, los siete directorios obligatorios, ambos lanzadores, el paquete completo de QEMU, Dependencies, el controlador QBochs, evidencias y las ISO de instalación y del controlador. No instales juegos en la referencia. Archiva fuera de la base las copias de recuperación y los materiales temporales de construcción. Conserva el instalador de Windows en `medios`.

Con el emulador cerrado, traslada la copia temporal de instalación limpia a una carpeta de construcción independiente, si la creaste:

```powershell
if (Test-Path .\discos\winxp_pre_drivers.qcow2) {
    $archivo = '..\PCGA_WINXP_CONSTRUCCION\discos'
    New-Item -ItemType Directory -Path $archivo -Force | Out-Null
    Move-Item .\discos\winxp_pre_drivers.qcow2 $archivo
}
```

Comprueba el disco y copia el directorio completo a otra ubicación para validar su portabilidad:

```powershell
.\emulador\qemu-img.exe check .\discos\winxp.qcow2
$origen = (Get-Location).Path
$destino = Join-Path $env:TEMP ('PCGA_WINXP_PRUEBA_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
Copy-Item -LiteralPath $origen -Destination $destino -Recurse -ErrorAction Stop
Set-Location $destino
.\Arrancar.bat
```

Apaga XP y, desde la copia, prueba ` .\Mantenimiento.bat`. Comprueba escritorio, entrada, sonido, arranque en pantalla completa, mantenimiento y acceso a medios. El operador confirmó ambos lanzadores en una carpeta diferente del mismo equipo. No confundas traslado de ruta con prueba en otro anfitrión. Regresa a la raíz original antes de congelarla.

## 10. Congelar, empaquetar y custodiar el MASTER

No vuelvas a arrancar el disco original tras generar el manifiesto. Windows modifica el QCOW2 durante el uso. Desde la raíz original y con QEMU cerrado:

```powershell
.\emulador\qemu-img.exe check .\discos\winxp.qcow2
if ($LASTEXITCODE -ne 0) { throw 'Error de integridad QCOW2' }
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
Get-FileHash .\discos\winxp.qcow2 -Algorithm SHA256
```

El manifiesto excluye su propio fichero. Desde el directorio padre crea un RAR nuevo, con los siete subdirectorios y sin incluir copias de construcción. El comando usado fue:

```powershell
Set-Location ..
$rar = 'C:\Program Files\WinRAR\Rar.exe'
$paquete = 'PCGA_WINXP_MASTER_v1.0.0.rar'
if (Test-Path $paquete) { throw 'El paquete ya existe' }
& $rar a -r -m5 $paquete 'PCGA_WINXP'
if ($LASTEXITCODE -ne 0) { throw 'Error de empaquetado' }
& $rar t $paquete
if ($LASTEXITCODE -ne 0) { throw 'Error de integridad del RAR' }
$f = Get-Item $paquete
$hash = (Get-FileHash $f.FullName -Algorithm SHA256).Hash
"$hash  $($f.Name)" | Set-Content "$($f.FullName).sha256" -Encoding ASCII
```

Extrae el paquete en una ubicación independiente y verifica cada tamaño y hash antes de arrancar la copia:

```powershell
$destino = Join-Path $env:TEMP ('PCGA_WINXP_RESTAURACION_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
New-Item -ItemType Directory -Path $destino | Out-Null
& $rar x -y (Get-Item $paquete).FullName "$destino\"
if ($LASTEXITCODE -ne 0) { throw 'Error de extraccion' }
Set-Location (Join-Path $destino 'PCGA_WINXP')
$manifest = Import-Csv .\MANIFEST-SHA256.csv
$errores = @()
$verificados = 0
foreach ($entrada in $manifest) {
    if (-not (Test-Path -LiteralPath $entrada.Ruta -PathType Leaf)) {
        $errores += "Ausente: $($entrada.Ruta)"
        continue
    }
    $archivo = Get-Item -LiteralPath $entrada.Ruta
    $hash = (Get-FileHash -LiteralPath $entrada.Ruta -Algorithm SHA256).Hash
    if ($archivo.Length -ne [int64]$entrada.Bytes -or $hash -ne $entrada.SHA256) {
        $errores += "Integridad: $($entrada.Ruta)"
    } else { $verificados++ }
}
$extraidos = @(Get-ChildItem -Recurse -File -Force).Count
[PSCustomObject]@{
    ArchivosEsperados = $manifest.Count
    ArchivosExtraidos = $extraidos
    ArchivosVerificados = $verificados
    Errores = $errores.Count
    IntegridadCorrecta = ($errores.Count -eq 0 -and $verificados -eq $manifest.Count -and $extraidos -eq ($manifest.Count + 1))
} | Format-List
$errores
```

| Registro | Resultado |
| --- | --- |
| Fecha | 08/12/2026 |
| Archivo | PCGA_WINXP_MASTER_v1.0.0.rar |
| Tamaño RAR | 2.169.725.366 bytes |
| Tamaño total sin comprimir | 4.911.209.868 bytes |
| Manifiesto | 1.055 registros, 127.010 bytes |
| Restauración | 1.056 archivos extraídos, 1.055 cotejados, 0 errores |
| SHA-256 RAR | `B563504464F3FC7AB1E452BD7A254A5274AB7A1F427944F703F3129E3602AEF6` |
| SHA-256 disco congelado | `5A5B6AF7AA9A97D4FC7A9444EBD7F10701D27E56C5E782B34CEC98FFBF48AD0A` |

El operador confirmó `IntegridadCorrecta=True` y la custodia del RAR y su `.sha256` en el servidor privado. Verifica siempre el SHA-256 del paquete en destino; no se ha aportado el resultado de ese cotejo específico. No se confirmó por separado el arranque desde la extracción final, aunque sí desde la copia trasladada anterior.

## 11. Alcance y reutilización por videojuego

| Capacidad | Estado |
| --- | --- |
| Arranque, pantalla completa, mantenimiento, traslado local | Confirmados |
| DirectDraw por software y DirectSound | Pruebas DXDIAG superadas |
| Aceleración gráfica 3D por hardware | Fuera del alcance de esta versión |
| Otros anfitriones, CD-DA y juegos concretos | Requieren validación específica |
| Restauración | Extracción y cotejo de todos los archivos inventariados confirmados |

Verifica el paquete, extrae una copia independiente y trabaja siempre sobre esa copia. Instala el videojuego desde sus soportes preservados y registra los cambios y las pruebas efectivas. No modifiques el máster congelado. Los nuevos derivados siguen el estándar de guías vigente de PC Game Archive; la base maestra conserva sus siete directorios. La compatibilidad no es universal: selecciona otro entorno cuando los requisitos de la pieza lo exijan.
