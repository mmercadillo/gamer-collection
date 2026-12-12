# Preservación digital de Gabriel Knight 3: Blood of the Sacred, Blood of the Damned — edición Big Box

Se realizó la adquisición digital de los tres CD-ROM originales de la ficha #000003 y se verificó su depósito en el servidor de conservación. Se obtuvieron tres imágenes BIN/CUE de sectores RAW, con un total de 2.200.025.520 bytes de BIN. La integridad de los archivos está verificada; la adquisición tiene límites de fidelidad física documentados.

[Ficha de la edición](https://www.pcgamearchive.org/juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/) · [Estándar de preservación digital v3.0](https://www.pcgamearchive.org/documentacion/preservacion/estandar-preservacion-digital/)

## Identificación y caracterización

Tres CD-ROM en buen estado aparente según inspección visual. La edición Big Box para Windows 95/98 figura en catálogo bajo Sierra / Havas Interactive UK Ltd. Mercado, idioma, revisión y códigos de matriz no confirmados físicamente. Windows reconoció los tres volúmenes como CDFS, sin espacio libre, con estado Healthy; esto no acredita todos los sectores. IsoBuster 5.8 mostró una sesión y una pista de datos por disco, ISO 9660 y Joliet, sin CDDA.

| Disco / volumen | Modo | Volumen CDFS (bytes) | LBA de lead-out (TOC) | Sectores BIN | BIN (bytes) |
| --- | --- | ---: | ---: | ---: | ---: |
| 01 / GK31 | Mode 2 Form 1 | 709.013.504 | 346.500 | 346.350 | 814.615.200 |
| 02 / GK32 | Mode 1 | 561.217.536 | 274.332 | 274.182 | 644.876.064 |
| 03 / GK33 | Mode 1 | 644.511.744 | 315.003 | 314.853 | 740.534.256 |

El primer CD utiliza Mode 2 Form 1 y los restantes Mode 1. Se seleccionó BIN/CUE de 2.352 bytes por sector para conservar la estructura RAW de las pistas, en lugar de limitarse a los 2.048 bytes útiles de una ISO. Cada CUE referencia su BIN relativo, con INDEX 01 00:00:00 y MODE2/2352 para el primero, MODE1/2352 para los demás.

## Hardware, herramientas y parámetros

- Unidad HL-DT-ST DVDRAM GTB0N, firmware FU03, conexión USB, D:.
- Microsoft Windows 10 Pro 22H2, compilación 19045, 64 bits.
- IsoBuster 5.8, Media Preservation Frontend 3.12.0, Redumper b772 y PowerShell (versión no registrada).
- Redumper: `disc --skeleton --drive=D --speed=16 --retries=20`; configuración GENERIC, read offset +102, C2 shift 0, pre-gap start +0, método BE, orden DATA_C2_SUB; write offset informado −102. Velocidad reportada 2822 KB; velocidad solicitada 16x, no medida como rendimiento efectivo.

## Adquisición y límites

Se realizó una única adquisición por disco. Los registros indican SCSI 0, C2 0 y REDUMP.INFO errors 0 en los tres casos; protección no detectada por el análisis realizado, sin afirmar ausencia absoluta. Las fases de lectura registraron 5712, 4589 y 5286 segundos, respectivamente.

El lector no figura en la base de Redumper y se empleó configuración genérica. Se registró `unscrambled sector read`; el contador Q fue 346.500, 274.332 y 315.003 respectivamente. Redumper informó que no había datos de subcanal disponibles, corrigió P/Q y reconstruyó índices a partir de la TOC. El pregap inicial LBA −150 a −1 no se adquirió (150/150); el lead-in comienza en un sector no disponible. En cada caso el índice 00 del lead-out reconstruido comprende los últimos 150 sectores anteriores a su índice 01. Por ello el BIN contiene 150 sectores menos que el LBA de lead-out informado inicialmente. Esta delimitación explica el tamaño, pero no demuestra la fidelidad de los índices reconstruidos. No se acredita captura física completa de subcanales, pregap ni lead-in.

| Disco | Rango de pista BIN (LBA inclusive) | Índice 00 de lead-out reconstruido |
| --- | --- | --- |
| 1 | 0–346349 | 346350–346499 |
| 2 | 0–274181 | 274182–274331 |
| 3 | 0–314852 | 314853–315002 |

No se repitió la adquisición: los sectores de datos resultantes no presentan errores registrados y una segunda lectura con el mismo lector no resolvería necesariamente sus limitaciones. Una nueva adquisición con hardware adecuado queda como posible mejora de fidelidad física.

## Verificación y huellas

Se contrastaron MD5 y SHA-1 de los BIN almacenados con el DAT de Redumper y coincidieron los tres pares. Se calcularon SHA-256 de los 19 archivos del conjunto, se cotejaron con el manifiesto consolidado y se verificaron de nuevo en el servidor: 19 correctos y 0 incorrectos. No se realizó comparación entre adquisiciones independientes.

| Disco | CRC32 (Redumper) | MD5 | SHA-1 |
| --- | --- | --- | --- |
| 01 | `6b6eba32` | `6bff3c101aa0f4e95991b143456e6b95` | `00e35e94790128fbdaee09890768080e667e08ec` |
| 02 | `d097c687` | `5b2d830811058eba66cefefcbc944a14` | `da55bdf3485d1d06538ae46682319d792648fa83` |
| 03 | `91737a6f` | `d51c2a8ef0ee302d82dd4fda9a7d0377` | `65fd202e7fbd7719c842f40a7e298e52fce02b4d` |

### SHA-256 de BIN y CUE

```text
E29B0DE60824F6F89415FD2FAE4E17EB90ADA5D2014F676C773D7121C0B53503  DISCO_01\GABRIEL_KNIGHT_3_DISCO_01.bin
7C3883C80BA5F63609637B3A21F1721966FCB79252D1FCE33FE711F1AF27056B  DISCO_01\GABRIEL_KNIGHT_3_DISCO_01.cue
94641F43EB2A96795810E797CE05ADD082883C5E958FFE21BE06271F7380EEB8  DISCO_02\GABRIEL_KNIGHT_3_DISCO_02.bin
762609E72F33A9E496C97D7F95BDF5B37E73BCA211B3DF7DED7FCEEEA9777149  DISCO_02\GABRIEL_KNIGHT_3_DISCO_02.cue
B356059690F98867D5FEC8C3FD17AA439B74C622D339939057B7D2B87DCD04F1  DISCO_03\GABRIEL_KNIGHT_3_DISCO_03.bin
EE5668BC05CA66533C13285C054DA051EF478E44A1E7AFAE80535F22F51F6852  DISCO_03\GABRIEL_KNIGHT_3_DISCO_03.cue
```

MPF informó `Fully Matching IDs: 71177` para el CD 3, con metadatos Europe / English y versión 1.0 y edición Original pendientes de confirmar. Es una coincidencia reportada por la herramienta, no un cotejo independiente de la ficha externa ni una identificación física de toda la edición.

## Custodia y alcance

El máster se conserva separado de las pruebas, sin compresión, con tres directorios de adquisición, BIN/CUE, logs, informes disponibles y archivos SCRAM, más el manifiesto SHA256SUMS.txt. Se conservaron los SCRAM como evidencia intermedia; no se presupone que permitan recuperar subcanales ausentes. El depósito y la integridad en destino están acreditados por el operador. Copias de seguridad independientes y restauración no probadas. Adquisición de datos completada e integridad verificada, estado técnico parcial respecto a la fidelidad física (estándar 3.0). Instalación, jugabilidad y portabilidad pendientes. No se distribuyen imágenes de software.
