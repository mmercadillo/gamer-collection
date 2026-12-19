# Preservación digital de Blade Runner — edición Big Box (4 CD-ROM)

El 19 de diciembre de 2026 se documentó la adquisición de los cuatro CD-ROM originales de Blade Runner (ficha #000004). Las cuatro imágenes BIN/CUE contienen 1.197.829 sectores de datos y 2.817.293.808 bytes de BIN. Los registros finales no indican errores de sectores de datos y la integridad de los cuatro BIN se contrastó mediante MD5 y SHA-1, registrándose también SHA-256. La fidelidad física es parcial debido a limitaciones de captura de subcanales y regiones de la sesión.

[Ficha de la edición](https://www.pcgamearchive.org/juegos/blade-runner-bigbox/) · [Estándar de preservación digital v3.2](https://www.pcgamearchive.org/documentacion/preservacion/estandar-preservacion-digital/)

## Identificación y caracterización

Edición Big Box para Windows 95/98, desarrollada por Westwood Studios y distribuida por Virgin Interactive Entertainment según catálogo. La ficha identifica mercado español/portugués, EAN 5028587010408 e idiomas español y portugués; no se han probado los idiomas de los discos ni contrastado físicamente matrices, seriales, revisión, EAN, estado superficial o limpieza durante esta sesión.

La TOC registrada presenta una pista de datos por CD, modo 1, con etiqueta ISO 9660 BLADE_1 a BLADE_4. No constan pistas CDDA. Se eligió BIN/CUE de 2.352 bytes por sector para conservar la estructura RAW de la pista, frente a una ISO de 2.048 bytes útiles por sector. Los cuatro descriptores registrados tienen TRACK 01 MODE1/2352 e INDEX 01 00:00:00 y referencian su BIN relativo.

| Disco / volumen | LBA lead-out (TOC) | Sectores BIN | BIN (bytes) |
| --- | ---: | ---: | ---: |
| 01 / BLADE_1 | 305.912 | 305.762 | 719.152.224 |
| 02 / BLADE_2 | 312.069 | 311.919 | 733.633.488 |
| 03 / BLADE_3 | 293.628 | 293.478 | 690.260.256 |
| 04 / BLADE_4 | 286.820 | 286.670 | 674.247.840 |
| **Total** | — | **1.197.829** | **2.817.293.808** |

## Hardware, herramientas y parámetros

- Unidad HL-DT-ST DVDRAM GTB0N, firmware FU03. Unidad D: en los volcados finalizados; I: en intentos del CD 1. Tipo de conexión no acreditado en esta sesión.
- Windows / PowerShell según las salidas de verificación del operador; edición y compilación del anfitrión no comprobadas específicamente en esta sesión.
- Media Preservation Frontend: 3.12.0 en el último informe del CD 1 y 3.10.0 en los CD 2–4 (identificador de build registrado: 1449d5f3f6071eb7c3ebce4980533e781d6b3133). Redumper b749; intento auxiliar Dreamdump 0.6.0-rc2 en el CD 1.
- Parámetros de la lectura final en los cuatro casos: `disc --skeleton --drive=D: --speed=2 --retries=20`. Velocidad reportada 352 KB; 2x solicitada, no rendimiento medido. Configuración GENERIC, read offset +102, C2 shift 0, pre-gap start +0, método BE y orden DATA_C2_SUB; write offset informado −102.

## Adquisición e incidencias

- CD 1: intento a 16x con timeout de semáforo; nuevo intento a 1x con imagen ya existente y registro de lanzamiento de Dreamdump. Redumper finaliza a 2x en D:. Se recibieron dos versiones del log y del informe: sus resultados y hashes coinciden; solo cambian fechas y versión de frontend informada. No acreditan dos adquisiciones independientes.
- CD 2 y CD 3: adquisición final a 2x, sin intentos fallidos previos registrados.
- CD 4: inicio a 24x sin resultado final registrado; adquisición a 2x completada. No se conoce la causa del cambio de velocidad.
- Todas las lecturas finales registran SCSI 0, C2 0 y REDUMP.INFO errors 0. Redumper no detectó protección; ello no acredita su ausencia absoluta.

En los cuatro CD la unidad no figura en la base de Redumper y se emplea perfil genérico. Aparece la advertencia `unscrambled sector read`. No se dispone de subcanales; Redumper informa corrección P/Q y reconstrucción de índices 00 a partir de la TOC. Los 150 sectores del pregap inicial (LBA −150 a −1) no están disponibles; el lead-in comienza en un sector no disponible. El índice 00 de lead-out reconstruido comprende 150 sectores anteriores a su índice 01, de ahí la diferencia entre el LBA lead-out y los sectores de pista del BIN.

| Disco | Rango BIN (LBA inclusive) | Índice 00 lead-out reconstruido | Contador Q |
| --- | --- | --- | ---: |
| 01 | 0–305761 | 305762–305911 | 305.912 |
| 02 | 0–311918 | 311919–312068 | 312.069 |
| 03 | 0–293477 | 293478–293627 | 293.628 |
| 04 | 0–286669 | 286670–286819 | 286.820 |

Los resultados no acreditan una captura física completa de subcanales, pregap ni lead-in, ni una validación independiente de la delimitación de pista. No se registraron sustituciones de datos de pista. Se acepta el contenido digital resultante para la fase de adquisición; no se repite por ahora la lectura física de los discos. Una adquisición con hardware compatible que permita leer las regiones no disponibles sería una mejora de fidelidad física, especialmente si aparecen incidencias funcionales.

## Verificación y huellas digitales

El operador contrastó el tamaño y calculó MD5, SHA-1 y SHA-256 de cada BIN mediante PowerShell. Los cuatro tamaños y los cuatro pares MD5/SHA-1 coinciden con los DAT de Redumper. CRC32 se transcribe del DAT; SHA-256 se registra a partir de la salida PowerShell. No se dispone de los BIN en el entorno documental para una comprobación directa adicional, ni de una segunda adquisición física independiente o comparación externa acreditada.

| Disco | CRC32 (Redumper) | MD5 | SHA-1 |
| --- | --- | --- | --- |
| 01 | `22141d77` | `593f4887b65aae373cdb917a935f2247` | `62c8f38660823107416b3d629ffba97eb580b4c4` |
| 02 | `48c02427` | `5ebbcb92e10876f71de0bc6ef95c985e` | `5e081b624519a2b523b1d4f4722dca514199712b` |
| 03 | `6c62984b` | `5757d6bb6203b7e5b01ad1edb123c048` | `de424d6449c443e39cc5e9e4a6ca9fe22459473e` |
| 04 | `85bde861` | `4453b24045fc39e9fa3d60ba4a2ba24b` | `ac3136df8c8a4eed85933361b14be0a6e596cf08` |

### SHA-256 de las cuatro imágenes BIN

```text
6AFD1AD7D79D8B7B7E5102349910363A3152BEF097A90B98C266D9D0C96D5FA0  BLADE_1.bin
618CEFEFC9ECF4086E5567495CAE309B4FFCB47E282BBF68E3EE612B7550B586  BLADE_2.bin
E3AA110D156639B337BDC2BB8EA2628D748254490D6A7468A20E7542F5FF980D  BLADE_3.bin
32C79FA5269D6265E9C36671C4B20DC753873798C38B1FDEDAA2D15FA7409419  BLADE_4.bin
```

## Custodia y alcance

Estado de adquisición: parcial respecto a fidelidad física (estándar 3.2). El 19/12/2026 se completó el hito de custodia conforme al estándar de preservación 3.4: el operador acreditó la coincidencia SHA-256 de los **25 archivos** del máster depositado con la evidencia de origen (4 BIN, 4 CUE, 4 SCRAM, 4 ZIP de logs y 9 informes/logs individuales). Se contrastaron los BIN con las huellas de adquisición, los informes y logs con el expediente, y los CUE, SCRAM y ZIP con las huellas del conjunto local. No se registraron discrepancias. El operador confirmó el almacenamiento del manifiesto SHA-256 completo en destino.

La preservación se cierra con el alcance documentado; no implica fidelidad física completa, restauración independiente ni compatibilidad probada. Instalación, jugabilidad y portabilidad pendientes. El máster debe mantenerse separado de cualquier copia de trabajo. No se distribuyen imágenes de software.
