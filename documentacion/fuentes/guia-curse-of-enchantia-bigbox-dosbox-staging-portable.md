# Curse of Enchantia: instalación y ejecución portable con DOSBox Staging

**Estado: funcional y portable en el mismo anfitrión.** El 29 de diciembre de 2026 instalamos esta edición española Big Box en DOSBox Staging, comprobamos su jugabilidad y configuramos un arranque directo sin necesidad de montar los disquetes durante la partida. El portable de referencia v1.0.0 se restauró, probó y verificó en el servidor.

[Ficha de la edición](https://www.pcgamearchive.org/juegos/curse-of-enchantia-bigbox/) · [Preservación digital](https://www.pcgamearchive.org/documentacion/preservacion/curse-of-enchantia-bigbox/) · [Estándar de guías de ejecución](https://www.pcgamearchive.org/documentacion/guias/estandar-guias-ejecucion-compatibilidad/)

## 1. Punto de partida y entorno

La guía corresponde a la edición española de cuatro disquetes de 3,5 pulgadas. Las copias de trabajo derivan del conjunto digital de referencia custodiado por PC Game Archive. Los discos 01, 03 y 04 proceden de nuestros originales; el disco 02 es una imagen externa contrastada con los datos legibles del original, cuya preservación propia sigue siendo parcial. Las cuatro imágenes se verificaron mediante SHA-256 antes de la instalación y al congelar el portable.

| Entorno | Configuración |
| --- | --- |
| Anfitrión probado | Windows 10 Pro 22H2 x64, compilación 19045 |
| Base PCGA | PCGA-DOS-MASTER v1.0.0 |
| Emulador | DOSBox Staging 0.83.0 (base 7b400) |
| DOS de referencia | 5.00 |
| Gráficos emulados | SVGA S3 / OpenGL |
| Memoria emulada | 16 MB |
| CPU emulada | Auto, 3000 ciclos reales / 60000 protegidos |
| Audio | Sound Blaster 16 (A220, IRQ 7, DMA 1, HDMA 5), OPL auto |
| Entrada | Ratón integrado, teclado es |

La base se verificó antes de extraer su paquete y se cotejaron 870 archivos del manifiesto sin errores. No fue necesario modificar las opciones de emulación ni aplicar parches. La revisión de Windows y el hardware exacto no se acreditaron aparte en esta prueba.

## 2. Preparar la estructura portable

Extrae una copia independiente de la base PCGA-DOS-MASTER v1.0.0 dentro de sistema/. Necesitas tu propia copia del juego y las cuatro imágenes de trabajo RAW, nunca el máster. Mantén esta estructura, con rutas relativas:

```text
curse-of-enchantia-bigbox/
├── Arrancar.bat
├── medios/
│   ├── CURSE_OF_ENCHANTIA_DISCO_01.IMA
│   ├── CURSE_OF_ENCHANTIA_DISCO_02.IMA
│   ├── CURSE_OF_ENCHANTIA_DISCO_03.IMA
│   ├── CURSE_OF_ENCHANTIA_DISCO_04.IMA
│   └── SHA256SUMS.txt (al congelar el portable)
└── sistema/
    ├── configuracion/
    │   ├── dosbox.conf
    │   └── instalacion.conf
    ├── discos/
    ├── emulador/
    └── MANIFEST-SHA256.csv (al congelar el portable)
```

Conserva los demás directorios técnicos de la base tal como están. No modifiques el paquete maestro. Verifica los hashes de las copias de trabajo y la base. El directorio sistema/discos es el disco duro virtual C:, inicialmente vacío en una instalación nueva.

## 3. Instalar desde los cuatro disquetes

Copia sistema/configuracion/dosbox.conf a sistema/configuracion/instalacion.conf. Sustituye la sección [autoexec] de la copia por este bloque. La orden imgmount debe permanecer en una sola línea.

```ini
[autoexec]
@echo off
mount c ".\discos"
imgmount a "..\medios\CURSE_OF_ENCHANTIA_DISCO_01.IMA" "..\medios\CURSE_OF_ENCHANTIA_DISCO_02.IMA" "..\medios\CURSE_OF_ENCHANTIA_DISCO_03.IMA" "..\medios\CURSE_OF_ENCHANTIA_DISCO_04.IMA" -t floppy
a:
cls
```

Desde la raíz del portable, inicia el entorno de instalación en PowerShell:

```powershell
Push-Location .\sistema
.\emulador\dosbox.exe --working-dir "." -conf "configuracion\instalacion.conf"
Pop-Location
```

En DOSBox, comprueba con DIR que el primer disco contiene INSTALL.EXE y CURSE.1. Ejecuta INSTALL.EXE y acepta la ruta que muestra el instalador, C:\CURSE.

![Ruta predeterminada C:\CURSE en el instalador original ejecutado en DOSBox Staging](./img/01-ruta-instalacion.webp)

Cuando el instalador solicite otro disco, utiliza Ctrl+F4 para avanzar al siguiente y confirma la solicitud. Respeta el orden de los cuatro medios. La instalación completa finalizó sin errores, incluido el disco 02 de referencia. El montaje se efectuó sobre copias de trabajo, sin -ro; no montar referencias maestras.

### Configuración de sonido y control

El instalador abre SETUP.EXE, que permite elegir música, efectos sonoros y dispositivo de control de forma independiente.

![Menú original SETUP.EXE con opciones de música, efectos y control, antes de configurar](./img/02-configuracion-sonido.webp)

Selecciona:

- Music Options: Adlib / Soundblaster.
- Sound Effects Options: Soundblaster.
- Control: Mouse.
- Detail toggle: mantenlo activado.
- Exit Config para finalizar.

La base ya emula una Sound Blaster 16. No se necesitaron ajustes adicionales para obtener gráficos, sonido, música y ratón funcionales. No se probaron las opciones Roland ni dispositivos MIDI externos.

En DOSBox, comprueba el arranque original:

```dos
C:
CD \CURSE
CURSE.EXE
```

Se probaron la introducción, audio, gráficos, ratón, una partida representativa y el guardado y carga. Cierra DOSBox antes de configurar el lanzador definitivo.

## 4. Arranque automático

La instalación permite jugar únicamente desde el disco duro virtual. No es necesario montar los cuatro disquetes para arrancar el juego instalado. Sustituye la sección [autoexec] de sistema/configuracion/dosbox.conf por:

```ini
[autoexec]
@echo off
mount c ".\discos"
c:
cd \CURSE
cls
CURSE.EXE
exit
```

Deja instalacion.conf separado para futuras instalaciones. Lleva Arrancar.bat a la raíz, junto a sistema/ y medios/, con el contenido validado:

```bat
@echo off
cd /d "%~dp0sistema"
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\dosbox.conf"
```

Haz doble clic en Arrancar.bat: el juego comienza automáticamente, sin solicitar comandos ni montaje de medios. El directorio de trabajo se resuelve desde el BAT, de modo que no depende de la ubicación de instalación en Windows. Para conservar partidas y configuración, respalda sistema/discos/CURSE con DOSBox cerrado. La ruta exacta de los archivos de guardado no fue registrada.

No reinstales sobre una partida existente sin respaldar previamente tus datos; si necesitas reinstalar, realiza el procedimiento de instalación en una copia separada. No se repitió una reinstalación desde el paquete congelado.

## 5. Validación funcional

| Prueba | Resultado |
| --- | --- |
| Instalación desde cuatro disquetes | Correcta, sin errores |
| Arranque e introducción | Correctos |
| Gráficos 2D, música y efectos | Correctos según la prueba realizada |
| Control mediante ratón | Correcto |
| Inicio de partida y jugabilidad representativa | Correctos |
| Guardado y carga | Correctos |
| Arranque directo sin disquetes montados y cierre | Correctos |
| Traslado a otra ubicación del mismo anfitrión | Correcto; partida y carga confirmadas |
| Restauración y arranque desde el RAR | Correctos |
| Otro equipo, campaña completa, joystick, Roland/MIDI externo | No probados |

No se han identificado incidencias de compatibilidad en el alcance probado. La fidelidad audiovisual exhaustiva no se evaluó.

## 6. Portable de referencia v1.0.0

Tras las pruebas se cerró el emulador, se verificaron otra vez las cuatro imágenes y se inventarió la carpeta mediante sistema/MANIFEST-SHA256.csv. El CSV contiene rutas relativas a la raíz, tamaños y SHA-256; excluye su propio fichero.

| Comprobación | Resultado |
| --- | --- |
| Archivos inventariados | 1.072 |
| Archivos esperados tras restauración | 1.073 (incluido el CSV) |
| Archivos encontrados | 1.073 |
| Verificación de archivos | 1.072/1.072 verificados; 0 discrepancias |
| Arranque tras restauración | Correcto |
| Tamaño del paquete | 48.567.023 bytes |
| Integridad en servidor | SHA-256 coincidente |

El paquete privado CURSE_OF_ENCHANTIA_BIGBOX_PCGAMEARCHIVE_v1.0.0.rar tiene SHA-256:

```text
90BB5B4EDF1385EB432D60AD7F9BBC59D79C8CCF74F3669EE592C06702ACBBFF
```

El paquete y su fichero .sha256 se almacenaron el 29/12/2026 y se cotejó el SHA-256 del RAR en destino. No se acreditan copias de seguridad independientes ni la verificación en otro anfitrión.

El máster de preservación y el portable congelado se mantienen separados. Para jugar, utiliza una copia mutable del portable. PC Game Archive publica esta guía, no las imágenes, el paquete ni el software protegido.
