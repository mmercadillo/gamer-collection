Esta guía explica cómo construir desde cero cuatro máquinas virtuales independientes para ejecutar software y videojuegos clásicos de PC en un ordenador actual: Windows 95 OSR2, Windows 98 SE básico, Windows 98 SE con aceleración 3D y Windows XP Professional SP3. Se basa en las pruebas realizadas en el laboratorio de PC Game Archive el 20 de diciembre de 2026.

El objetivo no es instalar todos los componentes históricos en una única máquina, sino conservar bases limpias, recuperables y adaptables a cada juego. VirtualBox debe estar instalado en el anfitrión; los archivos OVA permiten trasladar el invitado, pero no convierten el hipervisor en una aplicación portable sin instalación.

## 1. Elegir el entorno adecuado

| Perfil | Uso previsto | Resultado de referencia |
| --- | --- | --- |
| Windows 95 OSR2 | Software y juegos 2D de mediados de los noventa | Escritorio, vídeo VMDisp9x y lectura de disquete; sin 3D acreditado |
| Windows 98 SE básico | Software Win9x, vídeo 2D, máxima sencillez | Instalación, arranque y controlador VMDisp9x |
| Windows 98 SE 3D | Juegos DirectDraw, Direct3D y OpenGL de la época | DirectDraw y Direct3D probados; OpenGL 4.1 con SVGA3D |
| Windows XP SP3 | Juegos y programas XP de uso 2D | Guest Additions, DirectDraw, DirectSound y pantalla completa; Direct3D no disponible |

Usa primero el perfil básico apropiado para los requisitos del programa. La variante 3D de Windows 98 incorpora una pila gráfica distinta; no es una actualización obligatoria. Los juegos que exigen aceleración 3D en XP, una Voodoo física emulada, Glide específico, CD de audio con múltiples pistas o una CPU de época pueden necesitar otro entorno. No se presupone que una prueba de diagnóstico positiva garantice la ejecución de todos los juegos.

### Qué se ha probado y qué no

El anfitrión del laboratorio es Windows 10 Pro 22H2 x64, compilación 19045, sobre AMD Ryzen 5 PRO 4650U con Radeon Graphics y 16 GB de RAM. Se investigó VirtualBox 7.x (rama 7.2; número de compilación del hipervisor no conservado en las evidencias disponibles). El preajuste de SoftGPU usado fue VirtualBox 7.1.8 y posteriores. El controlador de Guest Additions de XP sí muestra una versión concreta en DxDiag, indicada más adelante. Los parámetros no recuperados de la sesión aparecen como propuestas de construcción, no como una transcripción de una máquina exportada.

## 2. Material necesario y organización

- Un anfitrión x86-64 compatible con VT-x (Intel) o AMD-V (AMD), con virtualización habilitada en UEFI/BIOS; espacio suficiente para máquinas, instantáneas y exportaciones. Como referencia práctica, 8 GB de RAM o más y un SSD resultan convenientes.
- [Oracle VirtualBox](https://www.virtualbox.org/wiki/Downloads), edición para el anfitrión. Instala el programa base desde su distribuidor oficial, con los controladores firmados que necesita. No hace falta Extension Pack para este procedimiento. Registra la versión exacta desde Ayuda > Acerca de o con VBoxManage.
- Medios de instalación obtenidos legítimamente: Windows 95 OSR2, Windows 98 SE y Windows XP Professional SP3 de 32 bits; claves y licencias que correspondan a esos medios. No se distribuyen en esta guía.
- [Patcher9x 0.9.91](https://github.com/JHRobotics/patcher9x/releases), imagen arrancable IMA para los problemas de CPU de Win9x. No es un actualizador de XP.
- [VMDisp9x](https://github.com/JHRobotics/vmdisp9x/releases), paquete de controlador 2D para Windows 9x. La descarga mostrada en la sesión es `vmdisp9x-1.2025.0.119b-driver-2d.ima` (también se ofrece en IMG y ZIP); utiliza la variante 2D, no la compilación 3D para el perfil básico.
- [SoftGPU v0.8.2025.53-preview](https://github.com/JHRobotics/softgpu/releases/tag/v0.8.2025.53-preview), paquete de instalación para Windows 98 SE 3D que integra VMDisp9x, componentes DirectX y OpenGL. Es una versión preliminar; conserva el instalador exacto empleado.
- ISO de Guest Additions correspondiente a la versión instalada de VirtualBox para XP; no se utiliza en Windows 95 ni 98.

Organiza los archivos antes de empezar. Ejemplo en el anfitrión:

```text
PCGA-VirtualBox/
  medios/          ISO de instalación originales y disquetes de arranque
  controladores/   Patcher9x, VMDisp9x, SoftGPU, controladores de audio
  maquinas/        carpetas de VM con VDI y configuración .vbox
  exportaciones/   OVA de bases limpias
  evidencias/      configuraciones, hashes, registros y capturas
  trabajo/         medios derivados para instalar juegos
```

No modifiques las imágenes maestras de los juegos ni los medios de instalación originales. Una imagen de disquete arrancable contiene código de arranque y archivos DOS; una ISO contiene un sistema de archivos óptico. No cambies una extensión arbitrariamente para hacer pasar un ZIP o ejecutable por un disco virtual. Si un paquete de controladores se distribuye en ZIP, extráelo en el anfitrión y prepara una ISO de datos con una herramienta de autoría; si existe una ISO o IMA oficial adecuada, utiliza esa.

En PowerShell, registra el anfitrión y el ejecutable:

```powershell
Get-CimInstance Win32_OperatingSystem |
  Select-Object Caption, Version, BuildNumber, OSArchitecture
Get-CimInstance Win32_Processor |
  Select-Object Name, VirtualizationFirmwareEnabled
$vb = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe'
& $vb --version
```

Conserva el resultado junto con la fecha. Ajusta la ruta si VirtualBox se instaló en otro directorio. Un anfitrión ARM no reproduce automáticamente este procedimiento x86.

## 3. Rendimiento del anfitrión: AMD-V frente a Hyper-V/NEM

El primer problema observado fue una lentitud muy acusada de VirtualBox sobre Windows 10. El registro de arranque de la VM indicaba que el acceso directo a AMD-V no estaba disponible y que VirtualBox utilizaba el hipervisor de Windows mediante NEM.

Fragmentos diagnósticos del registro real:

```text
HM: HMR3Init: Attempting fall back to NEM: AMD-V is not available
NEM: WHvCapabilityCodeHypervisorPresent is TRUE
NEMR3Init: Snail execution mode is active!
```

Esto no demuestra que AMD-V esté deshabilitado en firmware: Hyper-V puede estar utilizando esas extensiones. En el laboratorio QEMU utiliza WHPX y conviene conservarlo. En lugar de desinstalar Hyper-V, se creó una entrada de arranque adicional de Windows que inicia el mismo sistema anfitrión sin lanzar el hipervisor de Microsoft. El arranque normal conserva Hyper-V para QEMU.

### 3.1. Comprobar antes de intervenir

1. Cierra las máquinas virtuales completamente.
2. En Administrador de tareas > Rendimiento > CPU, comprueba el estado de virtualización del firmware.
3. Ejecuta `msinfo32` en el anfitrión y consulta si se detecta un hipervisor.
4. Abre el registro VBox.log de la máquina (en el administrador de VirtualBox, selecciona la VM y abre Registros; también está en su carpeta Logs). Busca `NEM`, `Snail execution mode`, `AMD-V`, `VT-x` y `nested paging`. Comprueba qué motor se utilizó realmente en ese arranque.

Si el motor directo funciona y el rendimiento es adecuado, no cambies nada.

### 3.2. Crear el perfil de arranque opcional

Modificar el BCD afecta al arranque del anfitrión. Hazlo solo en un ordenador administrado por ti y con autorización. Comprueba previamente que tienes copia de seguridad y acceso a los medios de recuperación, incluida la clave de recuperación de BitLocker si procede. En equipos corporativos o con funciones de seguridad obligatorias no alteres esta configuración sin el administrador. No desactives Secure Boot ni protecciones de forma indiscriminada. El arranque alternativo puede impedir el funcionamiento de WSL2, Windows Sandbox, WHPX y ciertas protecciones basadas en virtualización; usa el perfil normal para el trabajo cotidiano.

Inicia primero Windows desde su entrada normal. En Símbolo del sistema (CMD) abierto como administrador, no dentro de una VM:

```bat
bcdedit /enum
bcdedit /export "%USERPROFILE%\Desktop\BCD-PCGA-backup"
bcdedit /copy {current} /d "Windows 10 - VirtualBox (AMD-V)"
```

El último comando devuelve un identificador nuevo entre llaves. Anótalo. En la línea siguiente sustituye {GUID_NUEVO} por ese identificador completo, sin escribir literalmente el marcador. No apliques el cambio a {current} ni a {default}:

```bat
bcdedit /set {GUID_NUEVO} hypervisorlaunchtype Off
bcdedit /enum
```

Comprueba que la entrada de uso normal conserva `hypervisorlaunchtype Auto` o su comportamiento original, y que solo la copia nueva tiene `Off`. Si el menú no da tiempo suficiente para elegir, puedes establecer, por ejemplo, 10 segundos mediante `bcdedit /timeout 10`; esto cambia el tiempo global del menú. Mantén la entrada normal como predeterminada. Reinicia y selecciona expresamente el perfil alternativo.

### 3.3. Verificar el efecto y volver atrás

Arranca una VM, abre el registro de esa sesión y comprueba que el modo NEM lento ya no aparece como motor activo. En el laboratorio se confirmó ejecución directa AMD-V con paginación anidada (Nested Paging) y una mejora muy apreciable de la respuesta gráfica y general, sin un benchmark cuantitativo.

Para volver a QEMU-WHPX, reinicia y elige la entrada normal. No hay que deshacer los cambios en cada VM. Si deseas eliminar la entrada alternativa, arranca primero en el perfil normal, comprueba su identificador con `bcdedit /enum` y ejecuta `bcdedit /delete {GUID_NUEVO}` únicamente sobre la copia creada. Conserva el BCD exportado para recuperación, no lo importes rutinariamente sobre un sistema que funciona.

El BCD pertenece al anfitrión; una OVA no contiene ni modifica esas entradas. En otro PC será necesario comprobar el motor de virtualización de nuevo.

Referencias: [BCDEdit: agregar entradas](https://learn.microsoft.com/es-es/windows-hardware/drivers/devtest/adding-boot-entries), [opciones de BCDEdit](https://learn.microsoft.com/es-es/windows-hardware/drivers/devtest/bcdedit--set) y [limitaciones conocidas de VirtualBox](https://docs.oracle.com/en/virtualization/virtualbox/7.1/user/KnownIssues.html).

## 4. Crear las máquinas virtuales

Crea una máquina distinta por perfil, preferiblemente en la carpeta maquinas. En VirtualBox > Nueva, especifica el nombre, sistema Windows y versión de 32 bits indicada; si el asistente ofrece una instalación desatendida, omítela. Se utilizará el instalador original.

Los siguientes valores son un punto de partida reproducible. En los bloques DOS, el texto anterior a > identifica la unidad o carpeta actual: escribe únicamente el comando que sigue. Los 128 MB del Win98 básico, 512 MB del perfil 3D, 2048 MB y 128 MB de vídeo de XP están acreditados. Los tamaños recomendados de disco y valores no registrados son propuestas para crear una VM nueva.

| Ajuste | Win95 OSR2 | Win98 SE básico | Win98 SE 3D | WinXP SP3 |
| --- | --- | --- | --- | --- |
| RAM | 64 MB (propuesta) | 128 MB | 512 MB | 2048 MB |
| CPU | 1 | 1 | 1 | 1 inicial |
| Chipset | PIIX3 | PIIX3 | PIIX3 | PIIX3 |
| Firmware | BIOS (sin EFI) | BIOS | BIOS | BIOS |
| Controladora disco | IDE PIIX4 | IDE PIIX4 | IDE PIIX4 | IDE PIIX4 |
| Disco VDI dinámico | 2 GB | 8 GB | 20 GB | 20 GB |
| Gráficos | VBoxVGA | VBoxVGA | VMSVGA | VBoxVGA |
| VRAM | 16 MB (propuesta) | 16 MB (propuesta) | 128 MB | 128 MB |
| Aceleración 3D | No | No | Sí | No |
| Ratón | PS/2 | PS/2 | PS/2 | PS/2 |
| Audio inicial | SB16 | AC97 o SB16 | AC97 | AC97 |
| Red / USB | Desactivados | Desactivados | Desactivados | Desactivados |

Para XP se manejaron configuraciones de uno y dos procesadores en la sesión; comienza con uno, conserva el número con el que instalaste el sistema y anota el perfil real antes de exportar. No se afirma cuál quedó almacenado.

Una vez creada la máquina, con ella apagada:

1. Sistema > Placa base: BIOS tradicional, chipset PIIX3, ratón PS/2. En Win9x deshabilita I/O APIC; no alteres este ajuste tras instalar XP, pues influye en la HAL que instala Windows.
2. Sistema > Procesador: fija la cantidad de CPU y deja el límite de ejecución al 100 %. Mantén la paginación anidada si está disponible. Si los controles aparecen bloqueados por Hyper-V, verifica el paso anterior.
3. Almacenamiento: conecta el VDI vacío a IDE primario (dispositivo 0), una unidad de CD/DVD al IDE secundario y, para Win9x, añade una controladora de disquete con una unidad. Monta la imagen ISO en la unidad óptica y la IMA de arranque en la disquetera cuando haga falta.
4. Pantalla: selecciona el controlador y los valores de la tabla. VBoxVGA es la controladora heredada para los perfiles 2D. Para VMSVGA 3D sigue la sección 7.
5. Audio: elige un controlador y su driver de invitado compatible, habilita salida, deshabilita entrada si no se necesita. SB16 es una opción de época para Win95; AC97 puede requerir controlador adicional en Win98/XP. Si el dispositivo no aparece reconocido, revisa la elección antes de instalar drivers.
6. Red: desactiva todos los adaptadores. Desactiva carpetas compartidas, portapapeles bidireccional, arrastrar y soltar, acceso remoto y USB no necesario.

Estos sistemas están fuera de soporte: no los conectes a Internet. Para transferir instaladores usa una ISO de datos preparada en el anfitrión, con archivos de procedencia conocida y previamente comprobados. No conectes discos físicos del anfitrión al invitado.

![Ajustes de almacenamiento: controlador de disquete e IDE en Windows 98 SE.](./img/01-almacenamiento.webp)

**Figura 01.** Ajustes de almacenamiento: controlador de disquete e IDE en Windows 98 SE. [Abrir captura a tamaño original](./img/01-almacenamiento.webp).

![Placa base: 128 MB, PIIX3 y ratón PS/2 del Win98 SE básico.](./img/02-placa-base.webp)

**Figura 02.** Placa base: 128 MB, PIIX3 y ratón PS/2 del Win98 SE básico. [Abrir captura a tamaño original](./img/02-placa-base.webp).

### Comprobación del soporte

Una IMA de 1,44 MB normalmente mide 1.474.560 bytes. No confundas el tamaño comprimido de una descarga con el tamaño de la imagen extraída. Una ISO no debe montarse como disquete. Si VirtualBox rechaza un archivo IMA, comprueba que es una imagen de disco sin comprimir; vuelve a extraer la distribución original si es necesario. Comprueba el tamaño y hash en el anfitrión con:

```powershell
Get-Item '.\medios\patcher9x-0.9.91-boot.ima' |
  Select-Object Name, Length
Get-FileHash '.\medios\patcher9x-0.9.91-boot.ima' -Algorithm SHA256
```

Un hash propio documenta la integridad del archivo que usas; no es una prueba de autenticidad si no se coteja con información fiable del editor.

## 5. Windows 98 SE básico, paso a paso

### 5.1. Instalar el sistema

Si el CD original es arrancable, inicia desde él; si no, arranca mediante un disquete de inicio de Windows 98 con soporte CD-ROM. En Configuración > Sistema > Orden de arranque coloca el soporte correspondiente antes del disco duro. Identifica las letras reales de las unidades con `DIR`; algunos disquetes de arranque crean un RAM drive y desplazan el CD a E:.

Si utilizas un VDI vacío y el instalador no lo prepara, ejecuta FDISK desde el disquete, habilita discos grandes (FAT32) en Win98, crea la partición primaria DOS y márcala activa. Reinicia desde el mismo soporte. Formatea únicamente C: de la máquina virtual, comprobando que es el VDI de trabajo nuevo. No formatees otros medios.

```dos
A:\>FDISK
```

Tras reiniciar:

```dos
A:\>FORMAT C:
A:\>D:
D:\>DIR
D:\>CD WIN98
D:\WIN98>SETUP
```

Si WIN98 está en otra letra o SETUP.EXE en otra ruta, usa la que muestre DIR. Puedes copiar los archivos de instalación a C:\WIN98 antes de ejecutar SETUP si quieres facilitar futuras peticiones de CAB; los originales deben quedar intactos. Concede espacio suficiente.

Sigue el asistente, elige instalación típica, idioma y zona horaria, introduce tu clave autorizada y reinicia cuando se solicite. Cuando se hayan copiado los archivos, evita iniciar otra instalación desde CD. Si el primer arranque falla con error de protección de Windows o se bloquea, pasa al parche de CPU. No reinstales de inmediato.

### 5.2. Patcher9x: corrección TLB para CPUs modernas

En el equipo de referencia se utilizó Patcher9x 0.9.91 para corregir el problema de invalidación TLB en el Windows 98 SE instalado. Apaga la VM y, si el entorno ya contiene datos, toma una instantánea o copia consistente con la máquina apagada.

Monta `patcher9x-0.9.91-boot.ima` en el controlador de disquete y arranca desde él. La consola del disquete es FreeDOS. Comprueba que PATCH9X.EXE está presente y que C:\WINDOWS\SYSTEM existe.

```dos
A:\>DIR PATCH*.EXE
A:\>DIR C:\WINDOWS\SYSTEM
A:\>PATCH9X -h
A:\>PATCH9X -select tlb C:\WINDOWS\SYSTEM
```

El nombre del ejecutable DOS es PATCH9X (sin «er»). Si se ejecuta con el nombre equivocado aparecerá «Comando o nombre de archivo no válido». No introduzcas el comando desde el anfitrión ni desde una carpeta que no existe.

En el menú de Patcher9x selecciona la estrategia 2, que modifica directamente los archivos del sistema, incluido VMM32.VXD. Revisa la lista de modificaciones propuestas antes de confirmar con Y. En la prueba de Win98 se identificó un único archivo (VMM32.VXD). No apliques otros parches sin una necesidad comprobada; si el destino no contiene una instalación de Windows, vuelve al instalador antes de parchear. Expulsa la IMA y arranca desde C:. Completa la detección de hardware de Windows.

![Patcher9x: selección de estrategia de parcheo directo.](./img/03-patcher-menu.webp)

**Figura 03.** Patcher9x: selección de estrategia de parcheo directo. [Abrir captura a tamaño original](./img/03-patcher-menu.webp).

![Resultado previo a confirmar: VMM32.VXD identificado para el parche TLB.](./img/04-patcher-tlb.webp)

**Figura 04.** Resultado previo a confirmar: VMM32.VXD identificado para el parche TLB. [Abrir captura a tamaño original](./img/04-patcher-tlb.webp).

![Continuación del asistente de Windows 98 tras corregir el problema de arranque.](./img/05-windows98-instalacion.webp)

**Figura 05.** Continuación del asistente de Windows 98 tras corregir el problema de arranque. [Abrir captura a tamaño original](./img/05-windows98-instalacion.webp).

Consulta las opciones de la versión concreta en [Patcher9x](https://github.com/JHRobotics/patcher9x). Si una actualización posterior reemplaza archivos del núcleo, vuelve a evaluar el parche. Ante un fallo, restaura la instantánea anterior; el programa también incluye una opción de reversión, pero no sustituye a la copia de seguridad.

### 5.3. Instalar VMDisp9x para escritorio 2D

El adaptador VGA estándar de Windows limita resolución y colores. Para la variante básica no hace falta SoftGPU:

1. En el anfitrión descarga `vmdisp9x-1.2025.0.119b-driver-2d.ima` de la publicación de VMDisp9x, o su alternativa ZIP 2D, con soporte VBoxVGA. Conserva la versión y hash de ese archivo. Si se ofrece una IMA de controlador, móntala en la disquetera de la VM; si tienes el ZIP, extrae el contenido y prepara una ISO de datos.
2. En Windows, botón derecho en el escritorio > Propiedades > Configuración > Avanzada > Adaptador > Cambiar (o Administrador de dispositivos > Adaptadores de pantalla > Propiedades > Controlador > Actualizar controlador).
3. Elige mostrar la lista de controladores o utilizar un disco. Apunta a la carpeta que contiene los archivos INF y selecciona el adaptador VBox VGA PCI de JHRobotics correspondiente al hardware VBoxVGA. No elijas VMware SVGA ni un driver 3D.
4. Acepta la instalación del controlador de origen comprobado. Reinicia.
5. Ajusta inicialmente a 800 × 600 o 1024 × 768 y 16 bits; prueba 32 bits si hace falta. Verifica que los cambios persisten tras reiniciar. Distingue el cambio de tamaño de la ventana del cambio de resolución del invitado.
6. Comprueba el Administrador de dispositivos y reproduce un sonido del sistema. Si AC97 aparece sin controlador, monta el controlador Win98 compatible con la tarjeta emulada, usa el asistente de actualización y reinicia. No uses drivers del audio físico del anfitrión.

La imagen de controlador utilizada durante el proceso de laboratorio incluía INF y archivos del adaptador. Las capturas de detección de nuevo hardware muestran una fase de instalación; no equivalen a una certificación 3D.

![Medio de instalación de VMDisp9x montado en la máquina Win9x.](./img/06-vmdisp9x-disco.webp)

**Figura 06.** Medio de instalación de VMDisp9x montado en la máquina Win9x. [Abrir captura a tamaño original](./img/06-vmdisp9x-disco.webp).

Cierra Windows mediante Inicio > Apagar y verifica un arranque en frío. Deja el sistema básico sin wrappers 3D ni juegos. Si el sonido, el mecanismo de cambio de CD o la disquetera son esenciales para un juego, somételos a las pruebas de la sección 9 antes de elegir este entorno.

## 6. Windows 95 OSR2 paso a paso

El procedimiento comparte el almacenamiento IDE y el controlador VMDisp9x 2D con Windows 98, pero requiere prestar especial atención al arranque DOS y al error de velocidad de CPU. El perfil del laboratorio utiliza OSR2 y no el Windows 95 inicial: no extrapoles directamente estos pasos a otras revisiones.

### 6.1. Preparar disco, fuente de instalación y letra de CD

Crea la máquina con un VDI nuevo de 2 GB, IDE, VBoxVGA y un solo procesador. Monta un disquete DOS/Windows 95 arrancable con soporte de CD-ROM, y el CD original. Si el disquete no tiene un driver de CD y MSCDEX, DOS no asignará ninguna letra a la unidad óptica.

Arranca, ejecuta FDISK, crea una partición primaria DOS activa, reinicia y formatea únicamente C: del VDI recién creado. Para 2 GB puede utilizarse FAT16. OSR2 también admite FAT32 cuando el disquete y la versión de FDISK son compatibles. No emplees herramientas de un DOS antiguo para manipular una partición FAT32 que no entiende.

Comprueba las letras con DIR. En la sesión, la ausencia temporal de una unidad óptica correctamente inicializada provocó errores de unidad no válida. Una señal positiva es que el controlador ATAPI y MSCDEX anuncien una letra asignada; el ejemplo de referencia usa D:.

![DOS: controlador de CD-ROM y MSCDEX asignan una unidad óptica.](./img/07-cd-dos.webp)

**Figura 07.** DOS: controlador de CD-ROM y MSCDEX asignan una unidad óptica. [Abrir captura a tamaño original](./img/07-cd-dos.webp).

Es práctico copiar los archivos CAB a la unidad local antes de instalar; evita depender de la disquetera o de la letra de CD durante las fases intermedias.

```dos
A:\>DIR D:\WIN95
A:\>MD C:\WIN95
A:\>COPY D:\WIN95\*.* C:\WIN95
A:\>C:
C:\>CD WIN95
C:\WIN95>SETUP
```

Comprueba el listado de origen y destino, especialmente SETUP.EXE y los CAB. Si el CD utiliza E:, cambia todas las referencias D: por E:. Si quedan subcarpetas necesarias en tu medio, cópialas también con XCOPY /S cuando esté disponible. No ejecutes FORMAT ni SETUP hasta verificar que C: pertenece a la VM nueva.

Si el asistente falla durante «Analyzing Your Computer» con un error SUWIN, vuelve a arrancar con una versión de DOS compatible con la distribución, verifica los CAB copiados y repite desde la fuente local. No des por hecho que todo error SUWIN tiene idéntica causa. Si utilizas específicamente el disquete FreeDOS de Patcher9x como arranque del instalador, el autor documenta SETUP /NM como alternativa para evitar su comprobación de memoria; no se necesita de forma rutinaria.

### 6.2. Corregir el error IOS de CPU rápida

En una fase del montaje de Win95 se observó «While initializing device IOS: Windows protection error». Utiliza Patcher9x 0.9.91 cuando exista el sistema instalado. Como antes, arranca con su IMA desde A:, verifica C:\WINDOWS\SYSTEM y ejecuta:

```dos
A:\>PATCH9X -select speed C:\WINDOWS\SYSTEM
```

Selecciona estrategia 2, verifica los ficheros propuestos y acepta solo cuando correspondan a esa instalación. El parche speed engloba las correcciones de velocidad para controladores de sistema y red. La prueba de Win95 identificó tres archivos a modificar. Retira el disquete, arranca desde C: y finaliza el instalador.

![Error de protección IOS durante el primer arranque.](./img/08-win95-ios.webp)

**Figura 08.** Error de protección IOS durante el primer arranque. [Abrir captura a tamaño original](./img/08-win95-ios.webp).

![Patcher9x: resultado de inspección de los archivos del sistema Windows 95.](./img/09-win95-patcher.png)

**Figura 09.** Patcher9x: resultado de inspección de los archivos del sistema Windows 95. [Abrir captura a tamaño original](./img/09-win95-patcher.png).

Si el asistente solicita los CAB de Windows 95, escribe C:\WIN95 (si conservaste allí la copia) en vez de insistir con una unidad que DOS o Windows no reconoce. Reinicia cuando complete la detección.

### 6.3. Red y disquetera

Mantén la red desactivada en la configuración de VirtualBox. En el invitado, si aparecen mensajes de VNETSUP.VXD, VREDIR.VXD o un aviso de biblioteca de red por una instalación incompleta, comprueba Panel de control > Red y elimina componentes de red que no se necesitan mediante el propio panel, o reinstálalos desde los CAB si el software los exige en un entorno aislado. No elimines VXD ni claves del Registro a ciegas; tras aplicar el cambio reinicia y verifica que no reaparecen avisos.

Durante el montaje, Windows 95 detectó un controlador de disquete con código 27 y no podía leer A: aunque la imagen estuviese montada. Primero verifica que la disquetera existe y que la IMA es válida. Con los medios conectados correctamente, revisa en Administrador de dispositivos > Controladoras de disquete > Standard Floppy Disk Controller > Propiedades > Recursos. La captura de configuración básica 0 de esta VM muestra E/S 03F2–03F5, IRQ 6 y DMA 2, sin conflictos. Usa estos valores como referencia de este hardware virtual; no los impongas a otra controladora. Si hay conflicto, usa una configuración básica de recursos que coincida con el hardware virtual, sin forzar valores sobre otros dispositivos. Si el controlador ha quedado en estado defectuoso, elimina únicamente ese dispositivo y reinicia para que Windows lo redetecte. Conserva un punto de recuperación antes de modificarlo.

No atribuyas el error solo a la imagen: en el laboratorio llegó a fallar el acceso dentro del invitado y posteriormente se obtuvo un listado funcional de A:. Verifica con DIR A: en DOS y abriendo archivos de prueba en Windows. Es posible instalar VMDisp9x por CD de datos aunque la disquetera siga sin funcionar.

![Código 27 del controlador de disquete: diagnóstico del invitado.](./img/10-win95-floppy-error.png)

**Figura 10.** Código 27 del controlador de disquete: diagnóstico del invitado. [Abrir captura a tamaño original](./img/10-win95-floppy-error.png).

![Recursos del controlador de disquete: configuración básica 0, E/S 03F2-03F5, IRQ 6, DMA 2.](./img/10b-win95-floppy-recursos.png)

**Figura 10b.** Recursos de la controladora de disquete sin conflictos. [Abrir captura a tamaño original](./img/10b-win95-floppy-recursos.png).

![Lectura funcional de los archivos de un disquete posteriormente.](./img/11-win95-floppy-ok.png)

**Figura 11.** Lectura funcional de los archivos de un disquete posteriormente. [Abrir captura a tamaño original](./img/11-win95-floppy-ok.png).

### 6.4. Controlador gráfico

Instala el mismo tipo de VMDisp9x para VBoxVGA 2D que en la sección 5.3 mediante Actualizar controlador > Utilizar disco. Selecciona VBox VGA PCI Adapter, reinicia y ajusta a 1024 × 768 y High Color (16 bits), o comienza en 800 × 600 si la aplicación es más antigua. En Windows 95 el cambio de profundidad de color puede requerir reinicio.

![Propiedades de pantalla de Windows 95: 1024 × 768 y High Color.](./img/12-win95-resolucion.png)

**Figura 12.** Propiedades de pantalla de Windows 95: 1024 × 768 y High Color. [Abrir captura a tamaño original](./img/12-win95-resolucion.png).

![Controlador VBox VGA PCI de JHRobotics, función DirectDraw.](./img/13-win95-vmdisp9x.png)

**Figura 13.** Controlador VBox VGA PCI de JHRobotics, función DirectDraw. [Abrir captura a tamaño original](./img/13-win95-vmdisp9x.png).

En este momento se acredita el reconocimiento del driver, no un test completo de DirectDraw/Direct3D. Comprueba audio, medios y arranque en frío según la sección 9. Mantén esta base libre de SoftGPU, versiones de DirectX adicionales y software específico de juegos, salvo lo que necesites documentar.

## 7. Windows 98 SE con aceleración 3D mediante SoftGPU

Este perfil se construye en una máquina independiente. Puedes clonar de forma completa tu instalación limpia de Win98 SE (antes de instalar el controlador 2D, idealmente), o comenzar desde cero siguiendo la sección 5, incluido Patcher9x. No conviertas el máster básico in situ.

### 7.1. Configurar el adaptador y la memoria

Con el invitado apagado, asigna 512 MB de RAM y una CPU. Usa VMSVGA con 128 MB de memoria gráfica y activa Aceleración 3D. La memoria base de 512 MB es una referencia importante para SoftGPU/vGPU10: Win98 puede tener problemas con cantidades mayores sin tratamiento adicional. No se necesita aumentar la memoria indiscriminadamente.

VirtualBox puede impedir elegir VMSVGA o activar 3D para el tipo de SO Windows 98. En ese caso, el procedimiento del desarrollador de SoftGPU propone cambiar únicamente la etiqueta de tipo a «Other Linux (32-bit)» después de crear la máquina Windows 98 (no reinstala Linux), para permitir el ajuste en el administrador. Revisa que no haya cambiado almacenamiento, firmware, audio ni otros componentes. Otra opción es emplear VBoxManage con la VM apagada, desde PowerShell del anfitrión:

```powershell
$vb = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe'
$vm = 'PCGA_VBOX_WIN98SE_3D_MASTER_v1.0.0'
& $vb modifyvm $vm --memory=512 --cpus=1 --graphicscontroller=vmsvga --vram=128 --accelerate-3d=on
& $vb showvminfo $vm
```

Ajusta el nombre exacto de tu VM; sintaxis de referencia de [VBoxManage 7.2](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html). Los controles deben quedar como en el perfil 3D, y la ejecución del anfitrión debe ser directa cuando sea posible. No uses VBoxVGA para intentar reproducir el resultado SVGA3D; son dispositivos gráficos diferentes.

### 7.2. Instalación de la pila gráfica

Descarga la ISO de SoftGPU release v0.8.2025.53-preview. Inicia el invitado, monta la ISO y abre softgpu.exe. La aplicación identifica el hardware: en este caso VMware SVGA II (virtualizado por VirtualBox). El paquete incorpora VMDisp9x, Mesa para Win9x, WineD3D y otros componentes. Conserva el preajuste de VirtualBox que corresponda a tu versión. En las capturas del laboratorio se seleccionó «VirtualBox 7.1.8 and newer».

Para una instalación limpia, instala primero MSVCRT si el instalador lo solicita, y DirectX 9 incluido en el paquete. Reinicia cada vez que lo requiera y vuelve a ejecutar SoftGPU. No fuerces una copia de DLL antigua sobre una más reciente sin verificar sus requisitos. Tras las dependencias, instala el controlador y las bibliotecas de Wine/OpenGlide del paquete según el preajuste elegido. En el perfil registrado se usó DirectDraw/DX7 HAL, DX8 Wine y DX9 Wine; Apply compatibility fixes estaba activado. No se habilitó el hack SSE/AVX ni resoluciones superiores a Full HD. Las casillas de dependencias aparecen desmarcadas al final porque ya se habían instalado, no porque deban omitirse al empezar.

![SoftGPU 0.8.2025.53: preajuste VirtualBox 7.1.8 y posterior, HAL y Wine.](./img/14-softgpu.png)

**Figura 14.** SoftGPU 0.8.2025.53: preajuste VirtualBox 7.1.8 y posterior, HAL y Wine. [Abrir captura a tamaño original](./img/14-softgpu.png).

Selecciona Install, espera la copia del driver y reinicia. La ruta usada como referencia fue C:\drivers\SG25.53. Cuando el invitado arranque, establece un modo 32 bits (True Color), inicialmente 800 × 600 o 1024 × 768; se llegó a 1920 × 1080 en el laboratorio. Trabajar a una resolución moderada para software de época puede facilitar rendimiento y aspecto.

### 7.3. Diagnóstico de DirectX y OpenGL

En Inicio > Ejecutar, escribe dxdiag. En Sistema comprueba Windows 98 SE y DirectX 9.0c; en Pantalla comprueba «VMWare SVGA-II PCI Adapter» de JHRobotics y ejecuta Probar DirectDraw y Probar Direct3D. Las pruebas deben terminar correctamente, no basta con ver «Habilitado». La captura de referencia muestra:

| Campo | Resultado |
| --- | --- |
| Adaptador | VMWare SVGA-II PCI Adapter |
| Controlador | vmwsmini.drv 4.2025.0000.0119 |
| Memoria gráfica aproximada visible | 120 MB |
| Resolución | 1920 × 1080, 32 bits |
| DirectDraw / Direct3D | Habilitados; pruebas satisfactorias según registro |
| Texturas AGP | No disponible |

![DxDiag: sistema Windows 98 SE y DirectX 9.0c.](./img/15b-win98-3d-sistema.png)

**Figura 15b.** Información del sistema Windows 98 SE 3D y DirectX. [Abrir captura a tamaño original](./img/15b-win98-3d-sistema.png).

![DxDiag: DirectDraw y Direct3D habilitados y adaptador de JHRobotics.](./img/15-win98-3d-dxdiag.png)

**Figura 15.** DxDiag: DirectDraw y Direct3D habilitados y adaptador de JHRobotics. [Abrir captura a tamaño original](./img/15-win98-3d-dxdiag.png).

Desde SoftGPU, pulsa GLChecker (o ejecuta glchecker.exe del directorio tools del medio) y abre sus propiedades. Verifica el renderizador, no solo el número de versión OpenGL. La prueba real dio:

- OpenGL 4.1 (Compatibility Profile), Mesa 9x 23.1.9.138.
- GLSL 4.10.
- Renderer: SVGA3D; Implementor: VMware, Inc.

![GLChecker: OpenGL 4.1, Mesa 9x y renderizador SVGA3D.](./img/16-win98-opengl.webp)

**Figura 16.** GLChecker: OpenGL 4.1, Mesa 9x y renderizador SVGA3D. [Abrir captura a tamaño original](./img/16-win98-opengl.webp).

SVGA3D identifica la ruta de aceleración gráfica virtual de este procedimiento. No es una tarjeta 3dfx física ni un paso directo de la GPU al invitado. Un resultado llvmpipe o softpipe indica renderizado por software; Generic indica que no se cargó la implementación esperada. Si obtienes esos códigos, revisa VMSVGA, 128 MB de VRAM, 3D habilitado, modo de color de 32 bits, controladores de GPU del anfitrión y la versión/preajuste de SoftGPU. No declares aceleración 3D por hardware en ese estado.

Si deseas estudiar problemas de compatibilidad específicos de vGPU9/vGPU10, consulta la guía del desarrollador. Es una variante de diagnóstico, no un cambio obligatorio al perfil validado; realiza los experimentos en una copia de trabajo.

[Configuración VirtualBox de SoftGPU](https://github.com/JHRobotics/softgpu/blob/main/vbox.md) y [manual de SoftGPU](https://github.com/JHRobotics/softgpu/blob/main/softgpu.md).

## 8. Windows XP Professional SP3 paso a paso

Este sistema se instala como perfil independiente, sin aplicar Patcher9x ni SoftGPU. El perfil elegido para XP busca un escritorio 2D estable, no soporte para juegos Direct3D. No se recomienda instalar Guest Additions antiguos de otro hipervisor ni degradar VirtualBox para buscar un soporte 3D histórico sin una evaluación separada.

### 8.1. Instalación

Crea una máquina virtual Windows XP (32 bits) con 2048 MB y los parámetros de la tabla de sección 4. Monta tu ISO original de Windows XP Professional SP3 x86 en la unidad óptica IDE. Arranca mediante el CD y, cuando aparezca el instalador de texto:

1. Acepta los términos si se corresponden con tu licencia.
2. Selecciona el espacio sin particionar del VDI nuevo, crea una partición y formatéala en NTFS. No selecciones ningún soporte físico.
3. Deja que se copien los archivos y que reinicie; no presiones una tecla para volver a iniciar el CD al pasar a la fase gráfica.
4. Completa región, teclado, nombre del equipo, clave y cuentas locales. No introduzcas datos personales innecesarios. Respeta la activación del sistema; no utilices cracks ni procedimientos para eludirla.
5. Mantén la red desconectada. Retira el medio al finalizar y deja el disco duro como primera opción de arranque.

El proceso puede aparentar lentitud, particularmente en el motor NEM. Si se bloquea, comprueba actividad de disco y registro antes de interrumpir. Evita cambiar la controladora IDE o HAL/APIC después de instalar XP. Si necesitas cambiar hardware decisivo, construye una instalación nueva.

![Primer arranque de Windows XP.](./img/17-xp-arranque.webp)

**Figura 17.** Primer arranque de Windows XP. [Abrir captura a tamaño original](./img/17-xp-arranque.webp).

### 8.2. Guest Additions y sonido

En la ventana de la VM, Dispositivos > Insertar imagen de CD de las Guest Additions. En el invitado abre la unidad de CD y ejecuta VBoxWindowsAdditions.exe (o VBoxWindowsAdditions-x86.exe si se precisa identificar explícitamente la arquitectura). Usa Guest Additions de la versión del hipervisor que has instalado; no mezcles controladores de otras versiones. Acepta solo advertencias de controladores de procedencia comprobada y reinicia al terminar.

Si el asistente parece detenido, verifica el registro antes de cancelar. Las capturas de la sesión contienen actividad del instalador de Guest Additions durante las fases de copia y registro, y finalmente VirtualBox Graphics Adapter y VirtualBox Guest Device reconocidos. Comprueba en Administrador de dispositivos que ambos figuran sin error; no necesita instalar SoftGPU.

![Administrador de dispositivos de XP con VirtualBox Graphics Adapter.](./img/18-xp-adaptador.webp)

**Figura 18.** Administrador de dispositivos de XP con VirtualBox Graphics Adapter. [Abrir captura a tamaño original](./img/18-xp-adaptador.webp).

![Dispositivos del sistema: VirtualBox Guest Device instalado.](./img/19-xp-guest-device.webp)

**Figura 19.** Dispositivos del sistema: VirtualBox Guest Device instalado. [Abrir captura a tamaño original](./img/19-xp-guest-device.webp).

Si aparece un dispositivo de audio no reconocido, instala desde un medio de datos el controlador AC97 compatible con XP de la controladora emulada. Comprueba audio desde el panel de sonido y dxdiag. Desactivar y reactivar entrada/salida de audio puede ser útil solo si el driver ya se instaló correctamente; no confundas el volumen de XP con el del anfitrión.

Prueba Ver > Modo a pantalla completa (la combinación habitual de VirtualBox es tecla anfitrión + F; la tecla anfitrión por defecto suele ser Ctrl derecho). Para salir utiliza la misma combinación. Mantén el aspecto original para juegos 4:3 y evita cambiar la resolución del invitado durante una escena. En Win9x, sin Guest Additions, el redimensionado automático puede no estar disponible: selecciona resolución fija y escala la ventana desde VirtualBox.

### 8.3. DirectX: conservar XP limpio

En Inicio > Ejecutar > dxdiag, comprueba Sistema, Pantalla y Sonido. El invitado de referencia muestra Windows XP Professional 5.1 compilación 2600 en español, 2048 MB, DirectX 9.0c (4.09.0000.0904) y VirtualBox Graphics Adapter con VBoxDisp.dll versión 7.02.0024.25303, 128 MB de vídeo.

![Sistema XP: DirectX 9.0c y 2048 MB de memoria.](./img/20-xp-dxdiag-sistema.webp)

**Figura 20.** Sistema XP: DirectX 9.0c y 2048 MB de memoria. [Abrir captura a tamaño original](./img/20-xp-dxdiag-sistema.webp).

![Pantalla XP: DirectDraw habilitado; Direct3D y texturas AGP no disponibles.](./img/21-xp-dxdiag-pantalla.webp)

**Figura 21.** Pantalla XP: DirectDraw habilitado; Direct3D y texturas AGP no disponibles. [Abrir captura a tamaño original](./img/21-xp-dxdiag-pantalla.webp).

Realiza la prueba de DirectDraw y reproduce las pruebas de DirectSound. El laboratorio confirmó ambas y la utilización a pantalla completa. El botón de prueba Direct3D aparece deshabilitado: no es un fallo de instalación que haya que corregir con un redistribuible. La aceleración Direct3D de las Guest Additions modernas depende de un controlador WDDM disponible desde Vista. XP no lo utiliza.

No instales de forma preventiva DirectX End-User Runtimes (June 2010). El sistema ya incorpora DirectX 9.0c; el redistribuible agrega bibliotecas auxiliares concretas que algunos juegos sí necesitan (por ejemplo D3DX). Instálalo únicamente en un derivado cuando el juego lo requiera, desde un paquete legítimo, y registra el cambio. No va a habilitar Direct3D en este perfil.

[Guest Additions de VirtualBox 7.2](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/guestadditions.html).

## 9. Pruebas de aceptación: no basta con llegar al escritorio

Realiza esta batería en cada máquina antes de convertirla en referencia. Anota por separado «correcto», «fallo», «no disponible», «no probado» y las condiciones. No marques «correcto» por ausencia de un error visible.

| Prueba | Cómo comprobarla |
| --- | --- |
| Arranque en frío | Apagar con el menú de Windows; dos arranques desde disco sin ISO o IMA de instalación |
| Hardware | Administrador de dispositivos: localizar avisos; justificar cualquier dispositivo omitido |
| Gráficos 2D | Cambiar resolución y profundidad; ejecutar DirectDraw si dxdiag permite la prueba |
| Gráficos 3D | Solo perfil Win98 3D: pruebas Direct3D y GLChecker con renderizador SVGA3D |
| Sonido | Reproducir WAV local; en DXDiag, pruebas DirectSound cuando estén disponibles |
| Ratón y teclado | Capturar/liberar ratón, comprobar teclas, desplazamientos y pantalla completa |
| Disquete | Insertar una IMA de prueba, DIR A:, abrir archivo; expulsar, volver a montar |
| CD-ROM | Montar una ISO de datos, abrir un archivo, sustituir por una segunda ISO y comprobar el nuevo volumen |
| Persistencia | Guardar un archivo de prueba en C:, apagar, arrancar y leerlo |
| Rendimiento | Escribir la duración, resolución y carga de una prueba representativa; comprobar que no se degrada |
| Aislamiento | Sin adaptadores de red, sin compartición activa, sin medios de instalación conectados |

Para cambio de CD, usa Dispositivos > Unidades ópticas > Elegir archivo de disco y monta la segunda imagen en la misma unidad, sin apagar el invitado. En Win9x puede ser necesario cerrar el Explorador o el programa que mantiene abierta la unidad. Si el juego usa pistas CD-DA, un ISO de datos no reproduce esa estructura: no conviertas ni elimines pistas del máster BIN/CUE. La capacidad de cambio de CD, disquete y audio CD-DA debe verificarse específicamente con el juego. No se acredita CD-DA en los cuatro perfiles de esta guía.

Cuando se pruebe un juego, utiliza una copia de la base. Instala desde los originales o copias autorizadas y verifica al menos introducción, audio, control durante una sesión prolongada, cambios de disco si existen, guardado y carga tras reiniciar. Una pantalla de inicio correcta no acredita jugabilidad completa.

## 10. Exportar, versionar y preservar una base OVA

La exportación es una instantánea de distribución del disco y configuración del invitado. No es una imagen maestra del soporte físico del juego, ni reemplaza los originales ni garantiza la portabilidad de todos los ajustes propietarios de VirtualBox.

### 10.1. Preparar la referencia

1. Conserva un invitado limpio, sin juegos, cuentas personales, archivos de prueba innecesarios ni medios de instalación introducidos.
2. Apaga Windows con su menú (estado Powered Off, no Saved ni Paused). Comprueba configuración, pruebas y versión del hipervisor.
3. Desde el anfitrión, guarda la configuración de texto completa. Registra también el perfil BCD utilizado y el modo de ejecución, pero recuerda que no se guardan en la OVA.

```powershell
$vb = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe'
$vm = 'PCGA_VBOX_WIN98SE_MASTER_v1.0.0'
New-Item -ItemType Directory -Force '.\evidencias' | Out-Null
& $vb --version | Set-Content '.\evidencias\virtualbox-version.txt'
& $vb showvminfo $vm --machinereadable |
  Set-Content '.\evidencias\perfil-win98se.txt'
& $vb getextradata $vm enumerate |
  Set-Content '.\evidencias\extradata-win98se.txt'
```

Adapta los nombres a cada perfil. Los parámetros privados (rutas, identificadores, nombre de equipo) se conservan en el registro interno, no se publican sin revisión.

### 10.2. Exportar e importar

En VirtualBox Manager elige Archivo > Exportar servicio virtualizado (Export Appliance), selecciona una sola VM, formato OVA (archivo único), y destino dentro de exportaciones. Usa un nombre que identifique plataforma, variante y versión. No incluyas ISO adjuntas. Si el asistente ofrece manifiesto, puedes activarlo; no sustituye a un SHA-256 externo de todo el archivo.

También puedes exportar desde PowerShell con la VM apagada:

```powershell
$vb = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe'
$vm = 'PCGA_VBOX_WIN98SE_MASTER_v1.0.0'
New-Item -ItemType Directory -Force '.\exportaciones' | Out-Null
& $vb export $vm --output ".\exportaciones\$vm.ova"
if ($LASTEXITCODE -ne 0) { throw 'Fallo al exportar la VM' }
```

No exportes una VM en ejecución. OVA/OVF no reproduce el historial de instantáneas: exporta el estado actual. Si necesitas conservar instantáneas o configuraciones adicionales, guarda también una copia completa y consistente de la carpeta de VM apagada, además del OVA.

### 10.3. SHA-256 y custodia

Ejemplo para calcular y almacenar un hash independiente y verificar la copia de destino. Sustituye la ruta de servidor por una carpeta propia existente, con espacio y permisos suficientes.

```powershell
$file = Get-Item '.\exportaciones\PCGA_VBOX_WIN98SE_MASTER_v1.0.0.ova'
$sha = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash
"$sha  $($file.Name)" | Set-Content -Encoding ASCII ($file.FullName + '.sha256')
$file | Select-Object Name, Length
$sha

$destino = 'F:\PCGA\ENTORNOS_BASE'
Copy-Item -LiteralPath $file.FullName -Destination $destino
Copy-Item -LiteralPath ($file.FullName + '.sha256') -Destination $destino
$copia = Join-Path $destino $file.Name
$hashCopia = (Get-FileHash -LiteralPath $copia -Algorithm SHA256).Hash
if ($hashCopia -ne $sha) { throw 'La copia no coincide' }
'Coincidencia SHA-256 confirmada'
```

No sobrescribas un máster anterior: crea primero un destino nuevo por versión. Si una sola copia reside en un servidor, no equivale a una estrategia de copias de seguridad independiente. Conserva al menos otra copia en un medio distinto y verifica periódicamente su hash.

### 10.4. Restauración real

Desde Archivo > Importar (o Import en Inicio) selecciona la OVA verificada y asigna una carpeta y nombre distintos a los de la máquina original. Comprueba el tamaño del disco, sistema, CPU, RAM, IDE, adaptador gráfico, 3D, audio, red y puertos. Los discos de la importación pueden quedar en VMDK o VDI según la opción seleccionada. No abras ni registres dos copias de un mismo VDI directamente con UUID coincidente. Si la importación pierde ajustes específicos, restáuralos conforme a la ficha de perfil y anota la diferencia.

Arranca la copia y repite los tests de la sección 9, en especial 3D para Win98 3D. Verifica apagado y segundo arranque. Guarda el registro del ensayo y, si es posible, prueba en un segundo anfitrión. Hasta entonces solo está acreditada la creación de OVA, no su restauración funcional.

[Importación y exportación de máquinas en VirtualBox](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html).

### 10.5. Referencias de PC Game Archive

Tres exportaciones fueron identificadas con tamaño y almacenamiento en servidor comunicados por el operador. Se dispone de un SHA-256 completo para dos de ellas. Los hashes completos identifican exclusivamente esos archivos; quien cree su propio entorno obtendrá hashes distintos. La guía no contiene ni ofrece las OVA.

| Archivo | Bytes |
| --- | ---: |
| PCGA_VBOX_WIN98SE_MASTER_v1.0.0.ova | 395477504 |
| PCGA_VBOX_WIN98SE_3D_MASTER_v1.0.0.ova | 384697856 |
| PCGA_VBOX_WIN95_OSR2_MASTER_v1.0.0.ova | 312844800 |

```text
WIN98SE básico
A2B8F85B4563F6D535583086026ED55CF4647DBC42E6A4E620E3A0DE0F243A19

WIN95 OSR2
0EC66B9C7900F420D854FF889708062C950A64977ABA13C6F1FCC96D50DBA1D0
```

El SHA-256 de WIN98SE 3D queda pendiente de cotejo: la transcripción recuperada tenía 63 caracteres y no es un SHA-256 completo. No se publica como válido.

Para XP se identificó la VM PCGA_VBOX_WINXP_SP3_MASTER_v1.0.0 y se planificó la exportación PCGA_VBOX_WINXP_SP3_MASTER_v1.0.0.ova. No se dispone aquí de confirmación inequívoca de tamaño, SHA-256 y cotejo final de ese archivo. No se publica un hash inventado.

La estrategia de versiones es independiente por perfil: por ejemplo, una corrección de un controlador de la base 3D puede generar v1.0.1 sin sustituir el Win98 básico. Antes de promover un nuevo máster, completa las pruebas, exporta con nombre nuevo, verifica custodia y registra exactamente qué ha cambiado.

## 11. Diagnóstico rápido de problemas

| Síntoma | Comprobar primero | Acción |
| --- | --- | --- |
| VM extremadamente lenta | VBox.log, NEM, motor activo | Perfil de arranque alternativo solo si es seguro; repetir diagnóstico |
| Error al montar IMA | Formato, tamaño, archivo comprimido | Extraer el medio real; montarlo como disquete |
| DOS no encuentra D: | driver CD y MSCDEX, RAM drive | Identificar letra real; usar disquete con soporte CD-ROM |
| SETUP solicita CAB | Ruta del medio de instalación | Copiar CAB a C:\WIN95 o C:\WIN98 y señalar esa carpeta |
| SUWIN en Win95 | Medio, DOS de arranque y archivos copiados | Comprobar integridad y fuente; no repetir cambios indiscriminadamente |
| Windows protection error IOS | CPU rápida, Win95 instalado | Patcher9x speed sobre la copia local |
| Error de Windows 98 por TLB | Núcleo Win98 instalado | Patcher9x tlb desde IMA |
| Fallo de lectura A: / código 27 | Imagen, controlador y recursos | Revisar IRQ/DMA, redetectar dispositivo; repetir prueba |
| Solo 16 colores | Adaptador y controlador VGA | Instalar VMDisp9x adecuado al perfil |
| SoftGPU muestra llvmpipe | 3D, VMSVGA, VRAM, preajuste | Revisar pila gráfica; no declarar aceleración hardware |
| XP sin Direct3D | DxDiag y adaptador instalado | Limitación del perfil; DirectX June 2010 no añade aceleración |
| XP no arranca tras cambiar controladora | IDE y HAL/APIC | Volver al perfil original; no reparar a ciegas |
| OVA importada con rendimiento distinto | Motor, configuración, driver y host | Comparar showvminfo y registros; repetir pruebas |

## 12. Matriz de alcance y próximas pruebas

| Función | Win95 | Win98 básico | Win98 3D | XP SP3 |
| --- | --- | --- | --- | --- |
| Instalación y escritorio | Confirmado | Confirmado | Confirmado | Confirmado |
| Driver gráfico específico | VMDisp9x 2D | VMDisp9x 2D | VMDisp9x 3D | Guest Additions |
| DirectDraw | Driver identificado; test pendiente | Test completo pendiente | Correcto | Correcto |
| Direct3D | No acreditado | No acreditado | Correcto en pruebas DXDiag | No disponible |
| OpenGL acelerado | No acreditado | No acreditado | 4.1, SVGA3D | No acreditado |
| DirectSound | Pendiente | Pendiente | Pendiente | Correcto |
| Disquete | Lectura observada tras incidencia | Medio de instalación leído | Pendiente | Pendiente |
| CD-DA, Glide y DirectInput | Pendiente | Pendiente | Pendiente | Pendiente |
| OVA en servidor | Comunicada | Comunicada | Comunicada | Datos de custodia no acreditados aquí |
| Arranque de OVA restaurada / segundo anfitrión | Pendiente | Pendiente | Pendiente | Pendiente |
| Juegos concretos | Pendiente | Pendiente | Pendiente | Pendiente |

Las pruebas actuales muestran que VirtualBox complementa los entornos ya existentes en PC Game Archive. La elección final corresponde a cada juego y a sus requisitos, no al sistema operativo en abstracto. Mantener la base 2D y la base 3D por separado evita introducir dependencias que puedan perjudicar programas antiguos. La reutilización de una OVA debe respetar las licencias y requiere una instalación compatible de VirtualBox en destino.

## 13. Fuentes técnicas y versiones

- [Oracle VirtualBox: descargas oficiales](https://www.virtualbox.org/wiki/Downloads) y [manual de VirtualBox 7.2](https://docs.oracle.com/en/virtualization/virtualbox/7.2/).
- [Patcher9x: código, documentación y releases](https://github.com/JHRobotics/patcher9x) (0.9.91).
- [VMDisp9x: controlador de pantalla Windows 9x](https://github.com/JHRobotics/vmdisp9x).
- [SoftGPU 0.8.2025.53-preview](https://github.com/JHRobotics/softgpu/releases/tag/v0.8.2025.53-preview) y [configuración específica para VirtualBox](https://github.com/JHRobotics/softgpu/blob/main/vbox.md).
- [Microsoft Learn: opciones de edición del BCD](https://learn.microsoft.com/es-es/windows-hardware/drivers/devtest/bcdedit--set).
- Evidencias originales del laboratorio PC Game Archive, sesión del 20/12/2026: registros VBox.log, capturas de configuración, instalación y diagnóstico, y resultados comunicados por el operador. Las capturas incluidas son reales y seleccionadas por su valor técnico; las fases intermedias aparecen identificadas.

Consulta los requisitos de licencia de cada componente y registra sus versiones y hashes. Los enlaces a fuentes externas no incluyen una copia del sistema ni de las herramientas. Esta guía describe un procedimiento técnico reproducible, no distribuye máquinas preinstaladas.
