# Registro de preservación integral — Curse of Enchantia (Big Box)

## 1. Identificación y alcance

Ficha #000006, [edición](https://www.pcgamearchive.org/juegos/curse-of-enchantia-bigbox/), Big Box española, Core Design / Proein Soft Line según catálogo, IBM PC y compatibles, MS-DOS. Operaciones: 29/12/2026, operador del laboratorio PCGA. Estándar de preservación v3.4; procedimiento de disquetes v0.20 durante la adquisición, ampliado a v0.21 tras las incidencias observadas. Cuatro disquetes originales de 3,5 pulgadas; buen estado aparente y protección contra escritura confirmados por operador. Referencia física individual no registrada. Sin limpieza ni escritura sobre los originales.

## 2. Caracterización y adquisición

Lector A:, Y-E DATA USB-FDU, USBSTOR revisión 5.01, VID 057B/PID 0000, estado PnP OK. Equipo de referencia PCGA-LAB-01; anfitrión confirmado mediante Get-ComputerInfo: Windows 10 Pro, WindowsVersion 2009, OsBuildNumber 19045, 64 bits (Windows 10 22H2, compilación 19045; revisión acumulativa no registrada). Firmware real y velocidad de lectura no medidos. WinImage 11.00 confirmado ([captura](./curse-of-enchantia-bigbox/img/01-winimage-version.webp)); paquete wima64110, ejecutable winimage.exe. Arquitectura del binario no comprobada independientemente. Configuración de lectura: Ignore empty tracks when reading y Truncate unused image part desmarcadas según operador.

DIR /a seguido de CIM por cada soporte: todos FAT, sin etiqueta, capacidad lógica 1.457.664 bytes. Directorios legibles sin errores. Fechas mostradas literalmente 11/05/1992, formato de fecha no verificado independientemente.

| Disco | Serie | Archivos en raíz (bytes) | Hora mostrada | Libre (bytes) |
| --- | --- | --- | --- | ---: |
| 01 | 153D-11E6 | INSTALL.EXE 3.167; CURSE.1 1.453.639 | 12:26 AM / 12:28 AM | 0 |
| 02 | 3F5C-11ED | CURSE.2 1.457.268 | 12:30 AM | 0 |
| 03 | 1845-11EB | CURSE.3 1.457.224 | 12:31 AM | 0 |
| 04 | 106A-11E8 | CURSE.4 1.425.675 | 12:33 AM | 31.744 |

Método: Disk > Use drive A:, Disk > Read disk, cotejo de directorio y File > Save As. Geometría lógica convencional: 2.880 sectores de 512 bytes, 80 cilindros, 2 cabezas, 18 sectores/pista. Flujo magnético y protección especial no evaluados; no se certifica fidelidad física completa. Los discos 01, 03 y 04 se leyeron sin errores notificados, una adquisición válida por soporte; no repetir sin anomalía.

### Disco 02 — recuperación parcial

WinImage falló al 78 %, pista 62, cabeza 1, Sector not found / medio no reconocido ([captura](../documentacion/preservacion/curse-of-enchantia-bigbox/img/02-winimage-error-disco-02.webp)). Un reintento no resolvió el error. Tras anular, DIR siguió mostrando CURSE.2 y la misma serie. Inspección de superficie visible sin daños aparentes según operador. Una lectura adicional de WinImage omitiendo cuatro errores produjo una imagen parcial; no consta log ni hash de esa imagen en el manifiesto definitivo, ni se acredita su custodia. No se acepta como adquisición íntegra.

DMDE 4.4.4 (2026), lectura de la unidad física, LBA 0–2879, Bps 512, destino RECOVERY.IMA, log cada 18 sectores, bloqueo de fuente, I/O FILE, acceso RW y permitir escritura desactivados según procedimiento; búfer 18, un reintento CRC y uno de búsqueda, ignorar errores para la adquisición parcial, patrón de relleno 20444142, salto 0. Se registraron 2.876 sectores leídos, 4 errores, 0 omitidos, 0 errores de escritura, 0 resto ([resumen](../documentacion/preservacion/curse-of-enchantia-bigbox/img/03-dmde-resumen.webp)). Log DMDE: 29/12/2026 14:05:56–14:07:34; [transcripción](./curse-of-enchantia-bigbox/logs/DMDE_DISCO_02_RECOVERY_transcripcion.log). La imagen mide 1.474.560 bytes; cuatro sectores (2.048 bytes) no recuperados, rellenados según configuración, no datos originales.

| LBA | Cilindro (CHS) | Cabeza | Sector (CHS, 1-based) |
| ---: | ---: | ---: | ---: |
| 2259 | 62 | 1 | 10 |
| 2295 | 63 | 1 | 10 |
| 2331 | 64 | 1 | 10 |
| 2367 | 65 | 1 | 10 |

Recuperación individual del LBA 2259 en DMDE: un sector, búfer 1, sin ignorar errores ni patrón de relleno; WinError 1785 en el mismo LBA, [captura](./curse-of-enchantia-bigbox/img/04-dmde-lectura-individual.webp). No se aceptó como dato recuperado; no se insistió con los otros sectores en las mismas condiciones. No hay segundo lector disponible. La causa física no está determinada. El operador acordó no escribir en el original; recuperar cuando se disponga de otro lector.

### Discos 03 y 04 — anomalía de formato de salida

WinImage guardó archivos con extensión IMA, pero cabecera ZIP 50 4B 03 04. Tamaños iniciales: disco 03, 1.406.846 bytes, SHA-256 E95EBEFB6A77E99E0444EB359943FA39F9CA3324111A394E2C0825A766910ABF; disco 04, 1.379.523 bytes, SHA-256 5BCE2EE4F6A270F4D28E2C7A3C3D402031823E451CD7A5A7DC5EC236E71EA762. Cabeceras declaraban un miembro de 1.474.560 bytes.

Nuevo guardado de 03 a nombre distinto seleccionando Image file (*.ima) ([captura](./curse-of-enchantia-bigbox/img/05-winimage-guardar-como.webp)): 1.406.854 bytes, anomalía persistente. Causa no determinada. Copia de los contenedores a extensión .zip, Expand-Archive en directorios separados, extracción sin error notificado de un miembro IMA de 1.474.560 bytes por disco. No se repitieron lecturas físicas ni se modificaron originales. Las imágenes RAW extraídas son las aceptadas; los hashes de los contenedores iniciales identifican artefactos intermedios, no las imágenes RAW. No consta custodia de los contenedores iniciales.

## 3. Máster local y revisión documental

Conjunto consolidado de referencia, cuatro IMA RAW de 1.474.560 bytes cada una (5.898.240 bytes de medios utilizables). Los discos 01, 03 y 04 corresponden a adquisición propia sectorial convencional verificada; el disco 02 completo procede de una imagen externa contrastada, sin atribuirla al original físico. El operador aceptó explícitamente conservar la adquisición parcial y sus logs en evidencias y utilizar la referencia externa completa para el futuro portable. Detalle de fuente, hashes, mapa y contraste: [comparación de referencia](./curse-of-enchantia-bigbox/comparacion-referencia.md).

Consolidación en master_local verificada: los cuatro hashes esperados coinciden, incluida la copia IMA de la referencia externa 02; [manifiesto transcrito de la salida PowerShell](./curse-of-enchantia-bigbox/SHA256SUMS.txt) incluye cuatro imágenes completas y tres archivos de evidencia (imagen parcial DMDE, log, mapa). Las transcripciones de los logs del expediente no son copias byte a byte de los archivos del máster; sus hashes son los declarados por el operador para los originales custodiables. El estado técnico de preservación propia sigue siendo parcial (3/4 verificados, 1/4 parcial). Conjunto digital consolidado completo a efectos de disponibilidad, no certificación de fidelidad física. El máster local debe permanecer inmutable.

[Documento público de preservación](../documentacion/fuentes/preservacion-curse-of-enchantia-bigbox.md) revisado y aceptado por el operador el 29/12/2026, antes del depósito; no se confirma despliegue. Copia de trabajo para ejecución creada y cotejada el 29/12/2026, 4/4 imágenes con los hashes del conjunto custodiado.

## 3 bis. Enriquecimiento documental

No se identificaron README.TXT, EULA.TXT ni documentos independientes en los directorios raíz de los cuatro soportes. La búsqueda de documentos durante la fase de preservación se limitó a los directorios raíz de los soportes, antes de la instalación. Durante la fase de compatibilidad se instaló el juego; no se ha aportado información de documentos adicionales. [Fotografía aportada de etiqueta de caja](./curse-of-enchantia-bigbox/img/06-etiqueta-caja.webp); transcripción únicamente en el campo requisitos_sistema de la ficha #000006, siguiendo la instrucción del operador. No se crea informacion_tecnica ni se repiten sus requisitos en el documento público de preservación.

## 3 ter. Custodia definitiva y cierre (confirmado el 29/12/2026)

Destino confirmado por el operador el 29/12/2026: PCGA-MASTER-01, MASTERS/curse-of-enchantia-bigbox/. El conjunto consolidado y las tres evidencias se trasladaron al servidor tras la revisión y aceptación documental. Se calculó SHA-256 de los siete archivos en destino mediante PowerShell; los siete resultados coincidieron con el manifiesto y con las huellas registradas en origen (4/4 imágenes completas y 3/3 evidencias, 7/7 en total). [Transcripción de la verificación de custodia](./curse-of-enchantia-bigbox/verificacion-custodia-2026-12-29.txt). Cierre de preservación confirmado con el alcance parcial aceptado por el operador, sin recalificar la fidelidad del original. Copias de seguridad independientes no acreditadas. Se habilita la siguiente fase de compatibilidad sobre copia de trabajo verificada, sin modificar el máster.

## 4. Ejecución y portable

Instalación original completada desde los cuatro disquetes (01, 03 y 04 propios y 02 de referencia contrastada), exclusivamente sobre copia de trabajo verificada. Base PCGA-DOS-MASTER v1.0.0, DOSBox Staging 0.83.0. El operador confirmó funcionamiento audiovisual, ratón, partida, guardado/carga, arranque directo sin medios montados, traslado en el mismo anfitrión y restauración funcional. Portable v1.0.0 congelado, verificado y custodiado en PCGA-MASTER-01 el 29/12/2026; SHA-256 del RAR coincidente. Consultar el [registro interno de compatibilidad](../registros_compatibilidad/curse-of-enchantia-bigbox-dosbox-staging-portable.md) para la configuración, procedimiento, matriz, tamaño, hash y alcance de custodia. El original físico 02 permanece intacto y pendiente de recuperación.

## 5. Cierre

- [x] Identificación y caracterización de cuatro soportes.
- [x] Tres adquisiciones propias verificadas, una parcial con cuatro sectores no recuperados; conjunto digital consolidado contrastado.
- [x] Máster local y manifiesto de integridad registrados.
- [x] Revisión de documentos originales accesibles y etiqueta incorporada a la ficha.
- [x] Revisión del registro y documento público, depósito y cotejo SHA-256 en destino (7/7); cierre confirmado.
- [x] Compatibilidad, portabilidad en el mismo anfitrión, restauración y custodia del portable, según pruebas documentadas.
- [ ] Copias de seguridad independientes acreditadas.
- [ ] Recuperación íntegra del soporte original 02.

Estado al 29/12/2026: preservación propia parcial; referencia digital consolidada y custodiada con integridad verificada en PCGA-MASTER-01 (7/7). Fase de preservación cerrada con el alcance parcial aceptado. Ejecución, portabilidad en el mismo anfitrión, restauración y custodia del portable v1.0.0 acreditadas. Copias de seguridad independientes y recuperación física íntegra del disco 02 pendientes; no se ha probado otro anfitrión. No se publica software preservado.
