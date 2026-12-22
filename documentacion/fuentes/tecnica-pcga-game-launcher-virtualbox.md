Este procedimiento describe cómo preparar un entorno de jugabilidad específico para una edición física de PC mediante una OVA de VirtualBox y PCGA Game Launcher v0.3.2. Complementa la [guía de creación de las máquinas maestras de Windows 95, 98 SE y XP](../windows-95-98-xp-virtualbox/) y el [estándar de guías de ejecución y compatibilidad](../../guias/estandar-guias-ejecucion-compatibilidad/). No sustituye a sus procedimientos de preservación ni modifica una base maestra.

**Alcance de la validación (22/12/2026):** Blade Runner Jewel Case y Gabriel Knight 3 Big Box, sobre el perfil de Windows 98 SE 3D. Otros perfiles y títulos son candidatos, no resultados garantizados. VirtualBox 7.2.24 r175303 (Qt 6.8.0) sobre Windows; el anfitrión identificado en el laboratorio es Windows 10 Pro 22H2 x64, compilación 19045. No se dispone de una nueva transcripción de inventario del anfitrión para esta sesión. El lanzador utiliza Windows PowerShell 5.1 y Windows Forms; no requiere VBScript ni un ejecutable propio compilado.

## 1. Prerrequisitos y elección de base

- Haber cerrado la preservación de la edición y la custodia verificada de sus másteres. Trabajar con copias verificadas, no modificar los volcados originales ni la OVA maestra.
- Contar con VirtualBox instalado y operativo en el anfitrión, con espacio suficiente para la importación, el disco virtual y la exportación.
- Disponer del software, los medios del juego y sus licencias correspondientes. Esta guía no proporciona OVA, sistemas operativos, juegos ni imágenes de CD.
- Tener la copia validada de PCGA Game Launcher v0.3.2, formada por `Jugar.cmd`, `PCGA-Launcher.ps1`, `juego.json` y `LEEME.md`. El paquete del lanzador no se ofrece como descarga pública en esta publicación.
- Elegir la base adecuada según los requisitos. Para los casos de Windows 98 probados se utilizó `PCGA_VBOX_WIN98SE_3D_MASTER_v1.0.0.ova`. El perfil 2D queda como alternativa si la pila 3D presenta incompatibilidades. No presupongas que los juegos de Windows XP con aceleración 3D funcionarán en el perfil disponible.

Registra los datos del propio anfitrión y la versión de VirtualBox:

```powershell
Get-CimInstance Win32_OperatingSystem |
    Select-Object Caption, Version, BuildNumber, OSArchitecture
$VBox = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe'
& $VBox --version
```

Ajusta la ruta de VBoxManage si VirtualBox está instalado en otro lugar.

## 2. Importar la base e instalar el juego

1. Importa una copia de la OVA maestra desde el administrador de VirtualBox. Pon a la máquina el nombre exacto de la edición: `<slug>-vbox`.
2. Arranca Windows y comprueba su funcionamiento antes de instalar el juego.
3. Monta la imagen del primer soporte del juego y ejecuta el instalador original desde el sistema invitado. Si el soporte tiene varias pistas en BIN/CUE, selecciona el CUE y conserva sus BIN asociados en la disposición original. No conviertas los másteres a ISO por comodidad.
4. Si el juego admite instalación completa, valora esa opción atendiendo a sus requisitos. En Blade Runner se utilizó la instalación completa.
5. Completa los pasos y cambios de disco solicitados. Instala componentes adicionales únicamente si el juego los requiere y registra sus versiones.

No confundas la instalación completa con una instalación que no necesita discos. Algunos ejecutables siguen solicitando el soporte original al iniciar o avanzar en la partida.

Consulta la configuración real de almacenamiento de la máquina apagada:

```powershell
$VM = 'blade-runner-jewelcase-vbox'
& $VBox showvminfo $VM --machinereadable
```

En Blade Runner la configuración observada fue:

| Parámetro | Valor |
| --- | --- |
| Sistema invitado instalado | Windows 98 SE, perfil 3D |
| RAM / VRAM | 512 MB / 128 MB |
| Procesador virtual | 1 CPU |
| Controladora gráfica | VMSVGA, aceleración 3D activada |
| Controladora de almacenamiento | IDE (PIIX4) |
| Disco duro virtual | IDE, puerto 0, dispositivo 0 |
| Unidad óptica | IDE, puerto 0, dispositivo 1 |
| Ratón | PS/2 |

El campo `ostype` que informó VirtualBox era `Other Linux (32-bit)`, pese a que el Windows invitado era Windows 98 SE. Es un dato de clasificación del perfil, no evidencia de que se ejecutara Linux. Se mantuvo la configuración funcional sin cambiar este metadato. En otras máquinas comprueba los datos reales; no copies la posición de la unidad óptica sin verificarlos.

## 3. Validar la jugabilidad antes de optimizar

Instala y juega primero con la máquina sin modificar los ajustes gráficos ya validados de la base. Comprueba el arranque, las cinemáticas, el sonido, la respuesta del ratón y/o teclado, la fluidez, el guardado y la carga, los cambios de soporte cuando corresponda y un nuevo arranque. Anota cualquier incidencia. No des por completada una aventura si solo se ha realizado juego representativo.

En Blade Runner el operador confirmó un funcionamiento satisfactorio. El problema observado más adelante fue de presentación en la pantalla anfitriona, no de instalación o jugabilidad: cuando el juego cambiaba a 640 × 480, la imagen quedaba centrada y pequeña.

## 4. Ajustar la visualización y el arranque automático

Primero examina las opciones propias del juego. En `Blade.ini` no se observaron campos de resolución o escalado. Se mantuvo el archivo intacto. A continuación:

1. Cierra el videojuego y configura el escritorio invitado a 640 × 480 en Propiedades de pantalla (valor específico de Blade Runner). Conserva una profundidad de color compatible y comprueba el resultado.
2. Prueba la pantalla completa de VirtualBox (Host + F; en el equipo de prueba, Ctrl derecho + F) y el factor uniforme de escala. No estires una imagen 4:3 para llenar un monitor 16:9.
3. Prueba la fluidez y precisión del ratón después de los ajustes.
4. Copia el acceso directo que abre el videojuego correctamente a la carpeta Programas > Inicio del menú Inicio de Windows 98 SE. Verifica las propiedades del acceso directo y su directorio de trabajo.
5. Apaga Windows normalmente, monta el CD inicial y prueba un nuevo arranque. Confirma que el juego se abre solo.

El lanzador aplica al iniciar el factor de escala de VirtualBox para la VM concreta. El cálculo usa el menor cociente entre anchura del monitor/anchura del invitado y altura del monitor/altura del invitado, redondeado hacia abajo a pasos de 0,01. El parámetro `display.maxScale` puede imponer un límite si un título o un equipo lo necesita; `null` deja que el cálculo aproveche la pantalla. Utiliza la resolución física de la pantalla principal y recurre a sus dimensiones lógicas si no puede obtenerla. Es importante que VirtualBox use esa pantalla; una asignación manual a otra puede requerir un ajuste.

| Monitor anfitrión | Factor teórico para 640 × 480 | Imagen resultante |
| --- | --- | --- |
| 1366 × 768 | 1,60 (160 %) | 1024 × 768 |
| 1920 × 1080 | 2,25 (225 %) | 1440 × 1080 |
| 2560 × 1440 | 3,00 (300 %) | 1920 × 1440 |
| 3840 × 2160 | 4,50 (450 %) | 2880 × 2160 |

El 225 % y el cálculo adaptativo fueron confirmados por el operador en el caso Blade Runner. Los valores para otros monitores son cálculos, no pruebas verificadas. No se ha certificado el comportamiento con escalas superiores al 225 %, otras configuraciones DPI o varios monitores.

Para comprobar el factor aplicado:

```powershell
& $VBox getextradata $VM 'GUI/ScaleFactor'
```

El arranque automatizado validado utiliza `VirtualBoxVM.exe --startvm <VM> --fullscreen`, después de montar el medio y establecer el factor de escala. VirtualBox puede presentar su aviso de pantalla completa la primera vez. El lanzador no suprime globalmente estos avisos ni cambia las preferencias de otras máquinas.

## 5. Probar el cambio de discos por comandos

El lanzador automatiza estos comandos. Úsalos para diagnosticar una nueva configuración o una incidencia, no como pasos necesarios para jugar. Sustituye la ruta ilustrativa por la imagen propia correspondiente:

```powershell
& $VBox storageattach $VM --storagectl 'IDE' --port 0 --device 1 --type dvddrive --medium 'D:\MisDiscos\BLADE_1.cue'
& $VBox showvminfo $VM --machinereadable |
    Select-String '^"IDE-0-1"='
```

En Blade Runner se observó `VERR_PDM_MEDIA_LOCKED` al intentar cambiar el CD mientras la máquina estaba en ejecución. Solo cuando el juego solicitaba un cambio o no había una lectura activa, se realizó el cambio forzado:

```powershell
& $VBox storageattach $VM --storagectl 'IDE' --port 0 --device 1 --type dvddrive --medium 'D:\MisDiscos\BLADE_2.cue' --forceunmount
```

Comprueba siempre el código de salida, la imagen montada y su reconocimiento en el invitado. No fuerces el cambio durante una lectura. El lanzador pide confirmación si se detecta ese bloqueo. En Blade Runner se confirmó el montaje de los cuatro discos en caliente; en Gabriel Knight 3 se confirmó el funcionamiento con los tres discos.

## 6. Exportar y verificar la máquina específica

Después de validar la instalación, los ajustes, el arranque automático y la jugabilidad, apaga el invitado normalmente. Expulsa la imagen de CD sin eliminar la unidad:

```powershell
& $VBox storageattach $VM --storagectl 'IDE' --port 0 --device 1 --type dvddrive --medium emptydrive
& $VBox setextradata $VM 'GUI/ScaleFactor' '1'
& $VBox showvminfo $VM --machinereadable |
    Select-String '^"IDE-0-1"=|^VMState='
```

Se esperan los valores `emptydrive` y `poweroff`. Mantén la resolución del escritorio invitado que haya sido validada; el escalado del anfitrión lo establece el lanzador al arrancar. Exporta con manifiesto y a un destino nuevo, nunca sobre la OVA maestra:

```powershell
$OVA = Join-Path (Get-Location) 'PCGA_VBOX_blade-runner-jewelcase_v1.0.0.ova'
& $VBox export $VM --output $OVA --ovf20 --manifest
Get-Item $OVA | Select-Object Name, Length
Get-FileHash $OVA -Algorithm SHA256
```

El manifiesto de exportación acompaña a la OVA, pero no sustituye la verificación SHA-256 externa del archivo. En el ejemplo real se comunicaron estos valores:

| Dato | Resultado |
| --- | --- |
| OVA | PCGA_VBOX_blade-runner-jewelcase_v1.0.0.ova |
| Tamaño exacto | 1.626.071.040 bytes |
| Versión | 1.0.0 |
| SHA-256 | `9A644FDA6000DA40F1C7E9506E1C84C17186BE8816A9C22E347AE89487042313` |

Son los valores obtenidos por el operador en PowerShell; el archivo privado no está presente en la web. No se ha acreditado en esta sesión la custodia final en servidor ni su cotejo en destino. No se dispone del nombre, tamaño o SHA-256 de la OVA de juego de Gabriel Knight 3; deben registrarse antes de cerrar su expediente.

## 7. Estructura del entorno preparado y configuración JSON

Crea una carpeta por edición con esta estructura:

```text
blade-runner-jewelcase-vbox/
├── Jugar.cmd
├── PCGA-Launcher.ps1
├── juego.json
├── LEEME.md
└── maquina/
    └── PCGA_VBOX_blade-runner-jewelcase_v1.0.0.ova
```

La ruta de la OVA es relativa a la carpeta del lanzador. No incluyas `rutas.usuario.json`: contiene rutas personales que se generan en cada instalación. Tampoco incluyas las imágenes de los juegos. La OVA contiene el invitado y el videojuego instalado, por lo que queda bajo custodia privada y no se adjunta a la web. Lo autocontenido es la organización de los componentes del entorno, no la instalación del hipervisor.

Configuración de referencia de Blade Runner para v0.3.2:

```json
{
  "title": "Blade Runner",
  "edition": "Jewel Case",
  "vmName": "blade-runner-jewelcase-vbox",
  "controller": "IDE",
  "port": 0,
  "device": 1,
  "ova": "maquina/PCGA_VBOX_blade-runner-jewelcase_v1.0.0.ova",
  "discs": ["CD 1", "CD 2", "CD 3", "CD 4"],
  "display": {
    "fullscreen": true,
    "guestWidth": 640,
    "guestHeight": 480,
    "maxScale": null
  },
  "ovaBytes": 1626071040,
  "ovaSha256": "9A644FDA6000DA40F1C7E9506E1C84C17186BE8816A9C22E347AE89487042313"
}
```

Al adaptar la configuración a otro juego, sustituye el título, edición, nombre de VM, controladora/puerto/dispositivo, ruta del OVA, etiquetas de discos, modo y resolución de referencia y valores de integridad. No copies el hash de Blade Runner a otro archivo. El código de la v0.3.2 se mantiene común; el modo de juego, la configuración de Windows y la resolución son específicos de cada título.

## 8. Instalación y uso desde el lanzador

1. Descomprime o prepara el conjunto completo en una carpeta escribible del anfitrión.
2. Abre `Jugar.cmd`. Se abre el formulario de Windows Forms y una consola que se conserva como diagnóstico; no se necesita VBS. Si el sistema impide ejecutar scripts de origen descargado, revisa su procedencia y las políticas aplicables, sin desactivar el antivirus ni rebajar las protecciones globales.
3. Si la máquina no está registrada, el formulario localizará la OVA en la ruta prevista o permitirá seleccionarla. Efectúa la comprobación e importación mediante Instalar entorno. Con la OVA ya instalada no aparece ese botón.
4. Selecciona la imagen del CD 1. Jugar se habilita cuando la máquina está apagada, la unidad óptica está disponible y existe una ruta válida al disco de arranque. Puedes preparar los demás discos antes de iniciar.
5. Pulsa Jugar. Se monta el disco inicial, se configura la escala y se inicia la VM. El acceso directo de Inicio del invitado ejecuta el juego.
6. Si necesitas cambiar de disco, sal de pantalla completa (Host + F), vuelve al lanzador y pulsa Montar en el disco requerido. Vuelve a pantalla completa con la misma combinación. Confirma un montaje forzado únicamente cuando sea necesario.
7. Termina la partida y apaga normalmente Windows. La máquina registrada conserva el disco virtual y las partidas. No reimportes la OVA como rutina ni elimines la VM para iniciar una sesión nueva.

La OVA solo se verifica cuando se importa; el archivo de rutas local recuerda nombres y ubicaciones, no acredita la identidad del contenido de cada CD. Utiliza los discos correspondientes a la edición que has preparado.

## 9. Prueba de aceptación y custodia

Conserva la VM de trabajo validada. Para probar una importación limpia, prepara una copia del lanzador con otro `vmName` (por ejemplo `blade-runner-jewelcase-vbox-test`) y sin `rutas.usuario.json`. La OVA debe ser la misma que se ha verificado. Instala sin sobrescribir la VM original y comprueba:

- Importación independiente y unidad óptica presente.
- Inicio desde CD 1, arranque automático y pantalla completa.
- Reconocimiento de los demás discos y cambio durante la ejecución.
- Juego representativo, sonido, controles, guardado/carga y apagado normal.
- Segunda ejecución con rutas persistentes y partidas conservadas.
- Integridad de los archivos y traslado a la ubicación definitiva del archivo; verificar allí el tamaño y SHA-256. Registrar custodia y restauración en los registros de compatibilidad.

La prueba de importación mediante lanzador de Blade Runner fue satisfactoria según el operador. Se cerró la v0.3.2 como primera versión estable y, posteriormente, el operador confirmó que Gabriel Knight 3 funcionaba con el mismo perfil 3D y el lanzador con tres CD. No se acreditaron una repetición integral en otro equipo, todos los niveles ni todos los posibles escenarios de GPU. Mantén esos límites en el registro.

| Caso | Base | Discos | Resultado comunicado |
| --- | --- | --- | --- |
| [Blade Runner, Jewel Case](../../../juegos/blade-runner-jewelcase/) | Windows 98 SE 3D | 4 CD-ROM | Instalación completa, jugabilidad, importación, discos, arranque automático y escalado adaptativo correctos |
| [Gabriel Knight 3, Big Box](../../../juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/) | Windows 98 SE 3D | 3 CD-ROM | Funcionamiento satisfactorio y reutilización del lanzador confirmados; configuración e integridad específicas pendientes de registro |

La versión estable no es un compromiso de compatibilidad universal. Ante un nuevo juego, adapta primero los metadatos y la máquina derivada. Si aparece una incompatibilidad técnica, documenta el caso e investiga alternativas sin modificar innecesariamente la base común.

## 10. Seguridad, límites y mantenimiento

Windows 95, 98 y XP son entornos históricos. Evita conectarlos a Internet y no los uses como sistemas de trabajo cotidiano. La configuración de red de Blade Runner observada en esta sesión era NAT; si el juego no necesita red, se recomienda deshabilitarla y volver a comprobar el entorno antes de consolidarlo. Esta recomendación no se presenta como un ajuste probado. No habilites carpetas compartidas, portapapeles o acceso a datos personales por comodidad.

Mantén el software original y las licencias fuera de la publicación. El lanzador no modifica ejecutables para saltar la necesidad de los discos ni cambia preferencias globales de VirtualBox. Para títulos con necesidades no cubiertas, conserva las alternativas ya documentadas de DOSBox, ScummVM, 86Box o QEMU.

Más contexto: [De la preservación a la jugabilidad: PCGA Game Launcher](../../../novedades/pcga-game-launcher/).

Referencia de sintaxis de comandos: [Oracle VirtualBox 7.2, VBoxManage Command Reference](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html).
