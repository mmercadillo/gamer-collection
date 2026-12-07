# Registro de preservación integral — DreamWeb (Big Box)

## 1. Identificación y alcance

- Ficha 000001, [dreamweb-bigbox](https://www.pcgamearchive.org/juegos/dreamweb-bigbox/); España, español, MS-DOS, Big Box; Creative Reality; Empire Interactive / Arcadia; EAN de catálogo 74478852017.
- Operaciones 04/12/2026 y consolidación 07/12/2026; operador del laboratorio PCGA. Estándar 3.0, plantilla F19. Cinco disquetes de 3,5 pulgadas; estado aparente bueno y pestañas de protección activadas. No se acredita limpieza ni inspección de toda la superficie.
- Último paso confirmado: manifiesto de cinco imágenes consolidadas. Alcance parcial de adquisición propia y preparación documental previa a ejecución.

## 2. Adquisición por soporte

Windows, unidad A:, Y-E DATA USB-FDU USB Device, VID 057B/PID 0000, revisión USBSTOR 5.01, estado PnP OK. Build exacta del anfitrión no acreditada en esta sesión. WinImage 11.00 Professional, paquete `wima64110` (x64 nominal, binario no comprobado); opciones Ignore empty tracks when reading y Truncate unused image part desactivadas. `Disk > Use drive A:` y `Disk > Read disk`, guardado IMA RAW. Geometría lógica convencional: 2.880 sectores de 512 bytes, 80 cilindros, 2 cabezas, 18 sectores por pista; DMDE confirma rango LBA. No se evaluó flujo magnético ni protección especial. Reintento único ante error; no omitir sectores en WinImage. DIR y CIM confirmaron FAT, 1.457.664 bytes de capacidad lógica, sin etiqueta, serie 3630-10FB para los cinco originales; fallos intermitentes de reconocimiento resueltos durante caracterización. Fecha CMP 17/11/1994, instalador 15/11/1994.

| Disquete | Archivos en raíz del original | Espacio libre (bytes) |
| --- | --- | ---: |
| 1 | `INSTALL.EXE` (39.869 bytes), `DREAMW_1.CMP` (1.410.000 bytes) | 7.680 |
| 2 | `DREAMW_2.CMP` (1.457.664 bytes) | 0 |
| 3 | `DREAMW_3.CMP` (1.457.664 bytes) | 0 |
| 4 | `DREAMW_4.CMP` (1.457.664 bytes) | 0 |
| 5 | `DREAMW_5.CMP` (1.428.189 bytes) | 29.184 |

| Soporte | Adquisición propia y evidencia | Estado técnico | Referencia para ejecución |
| --- | --- | --- | --- |
| 1 | WinImage: error pista 0/cabeza 0 persistente. DMDE: 2.876 sectores correctos, 4 ilegibles (LBA 13, 31, 67, 1254). | parcial | DreamWeb1.img, coincidencia de 2.876 sectores legibles |
| 2 | WinImage: lectura sin errores notificados, directorio coherente, tamaño correcto, SHA-256 registrado; sin log sectorial aportado. | verificada (sectorial convencional) | adquisición propia, SHA-256 igual a DreamWeb2.img |
| 3 | WinImage: lectura sin errores notificados, directorio coherente, tamaño correcto, SHA-256 registrado; sin log sectorial aportado. | verificada (sectorial convencional) | adquisición propia, SHA-256 igual a DreamWeb3.img |
| 4 | WinImage: error reproducible pista 62/cabeza 1 al 78 %, lectura anulada. | no_legible (adquisición completa no obtenida) | DreamWeb4.img, correspondencia inferida |
| 5 | WinImage: error pista 0/cabeza 0 y tras reposo pista 4/cabeza 0; lectura anulada. | no_legible (adquisición completa no obtenida) | DreamWeb5.img, correspondencia inferida |

DMDE 4.4.4 Free x64: origen físico solo lectura, LBA 0–2879, búfer 18 sectores, un reintento CRC y de búsqueda, ignorar errores, patrón `20444142`, salto 0, log cada 18 sectores. El archivo `DREAMWEB_DISCO_01_RECOVERY.IMA` debe conservarse con su registro original; [transcripción del log](dreamweb-bigbox/logs/disco-01-dmde-transcripcion.log). Recuperación individual LBA 13 y 31 fallida; intento configurado para 67 mostró error en 13, por lo que no se acredita lectura de 67; 1254 sin intento individual acreditado. Se suspendieron reintentos. No consta hash de la adquisición parcial. Reinicialización USB y reposo no resolvieron el fallo. No se realizaron escrituras.

Referencia externa: archivos `reference/DreamWeb1.img` a `DreamWeb5.img`, 1.474.560 bytes cada uno; procedencia comunicada en sesión: [hilo de AbandonSocios](https://www.abandonsocios.org/index.php?topic=6003.msg176320), listado de digitalizaciones de originales. No se verificó independientemente el enlace exacto de descarga ni su cadena de custodia. Comparación SHA-256 discos 2 y 3: idénticos; comparación byte a byte disco 1 excluyendo exclusivamente LBA 13, 31, 67 y 1254: 2.876 de 2.876 iguales. No se acredita identidad de los sectores excluidos ni de los discos 4 y 5 respecto a los originales. El operador decidió no realizar más adquisiciones para preparar el portable. No se reconstruyó ningún sector; se copiaron las referencias 1, 4 y 5 sin modificación.

## 3. Máster y revisión previa a la ejecución

- Conjunto digital consolidado: `DREAMWEB_DISCO_01.IMA` a `DREAMWEB_DISCO_05.IMA`, 1.474.560 bytes cada uno, total 7.372.800 bytes. [Manifiesto SHA-256](dreamweb-bigbox/SHA256SUMS.txt), confirmado por operador el 07/12/2026. Las imágenes 1, 4 y 5 proceden de referencia externa; 2 y 3 de originales. No confundir conjunto de referencia con máster fiel de los cinco soportes.
- Mantener adquisiciones propias, parcial, log y referencias separados e inmutables. Custodia en servidor y copias independientes/restauración no acreditadas.
- [Documento público](../documentacion/fuentes/preservacion-dreamweb-bigbox.md), preparado 07/12/2026; revisión del operador pendiente. Copia de trabajo aún no verificada.

## 4. Ejecución y portable

Pendientes. Base candidata `PCGA-DOS-MASTER v1.0.0`, DOSBox Staging 0.83.0. No se acredita clonación, instalación, arranque ni traslado. Restauración física posterior: propuesta, no ejecutada.

## 5. Cierre

Estado global de adquisición propia: parcial. Conjunto de referencia consolidado y hashes registrados; funcionalidad, portabilidad, custodia y revisión del operador pendientes. Próxima acción: revisar documento público antes de clonar entorno. No declarar cierre integral.
