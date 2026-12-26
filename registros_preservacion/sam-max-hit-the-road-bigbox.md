# Registro de preservación integral — Sam & Max Hit the Road (Big Box)

## 1. Identificación y alcance

Ficha 000005, [edición](https://www.pcgamearchive.org/juegos/sam-max-hit-the-road-bigbox/), Big Box española, LucasArts / Erbe Software, castellano según catálogo, referencia de caja 3PC1375. Operaciones del 25/12/2026, operador del laboratorio PCGA. Estándar 3.4; procedimiento de disquetes 0.20. Siete disquetes 3,5 pulgadas HD, buen estado físico aparente y protección contra escritura confirmados por operador; no consta inspección de superficie ni limpieza.

## 2. Caracterización y adquisición

Unidad A:, Y-E DATA USB-FDU, revisión USBSTOR 5.01, VID 057B/PID 0000, estado PnP OK. Referencia PCGA-LAB-01 (Windows 10 Pro 22H2 x64, build 19045 según perfil; revisión efectiva de esta sesión no acreditada). Firmware y velocidad no medidos. WinImage, versión de referencia 11.00 x64; versión/build y arquitectura efectivas no acreditadas mediante captura. Ambas opciones Ignore empty tracks when reading y Truncate unused image part desmarcadas según operador.

DIR /a y CIM por soporte: FAT, capacidad lógica 1.457.664 bytes, directorios legibles sin errores notificados:

| Disco | Etiqueta | Serie | SAMNMAX.00N (bytes) | Libre (bytes) |
| --- | --- | --- | ---: | ---: |
| 01 | SAMNMAX_1 | 0949-15D9 | 1.330.808 | 4.608 |
| 02 | SAMNMAX_2 | 0949-15D9 | 1.457.152 | 0 |
| 03 | SAMNMAX_3 | 11F7-3A2D | 1.457.152 | 0 |
| 04 | SAMNMAX_4 | 0949-15D9 | 1.457.152 | 0 |
| 05 | SAMNMAX_5 | 0949-15D9 | 1.457.152 | 0 |
| 06 | SAMNMAX_6 | 0949-15D9 | 1.457.152 | 0 |
| 07 | SAMNMAX_7 | 0949-15D9 | 609.260 | 847.872 |

Cada disco contiene DISK.ID (24 bytes); disco 1 además README.TXT (4.345 bytes) e INSTALL.EXE (116.442 bytes). Fragmentos SAMNMAX.001–007 numerados; el tercero presenta una serie de volumen distinta, sin indicio de anomalía. Marca de modificación de README.TXT 11/03/1994 11:39 (formato de fechas mostrado MM/DD/YYYY); INSTALL.EXE 28/07/1992. Disquete 3 fragmento 14/03/1994, restantes 11/03/1994.

Adquisición sectorial propia: Disk > Use drive A:, Disk > Read disk, File > Save As IMA sin compresión. Operador confirmó las siete lecturas correctas; no se notificaron errores, omisiones ni reintentos. No hay logs sectoriales individuales. Geometría convencional inferida del tamaño 1.474.560 bytes por imagen, sin verificación física independiente; protección especial y flujo magnético no evaluados.

## 3. Máster local y revisión documental

Verificación PowerShell: 7/7 imágenes de 1.474.560 bytes, 10.321.920 bytes acumulados; 7 hashes SHA-256 distintos, [manifiesto transcrito de la salida de la sesión](./sam-max-hit-the-road-bigbox/SHA256SUMS.txt). Máster local separado. No repetir lectura salvo anomalía; reproducibilidad entre lecturas no evaluada. Copia de trabajo independiente cotejada 7/7 con los SHA-256 originales; sin transformaciones declaradas. [Documento público de preservación](../documentacion/fuentes/preservacion-sam-max-hit-the-road-bigbox.md) terminado y preparado para revisión por el operador; integrado en el índice documental con el estado de custodia pendiente. No se confirma despliegue. Evidencia interna: [listado de las siete imágenes](./sam-max-hit-the-road-bigbox/img/01-imagenes-ima.webp).

## 3 bis. Enriquecimiento documental

README.TXT extraído de copia verificada del disco 1, 4.345 bytes. Etiqueta física referencia 3PC1375 ([fotografía de la etiqueta](./sam-max-hit-the-road-bigbox/img/02-etiqueta-caja.webp)). Datos incorporados a requisitos_sistema e informacion_tecnica de la ficha con trazabilidad de fuentes. No se incluyen los archivos originales íntegros. Diferencia de 580 KB (caja) y 570 K (README) conservada.

## 3 ter. Custodia definitiva y cierre

El 25/12/2026, el operador comunicó que no dispone de acceso al servidor hasta el lunes 28/12/2026. La sesión queda pausada sin alterar el máster. Pendientes: revisión documental del operador, depósito en MASTERS/sam-max-hit-the-road-bigbox/ de PCGA-MASTER-01, cotejo de hashes en destino, estado de copias independientes y aceptación explícita del alcance. Cierre no confirmado. No iniciar compatibilidad.

## 4. Ejecución y portable

No probados. Copia de trabajo verificada disponible; selección de entorno pendiente.

## 5. Cierre

- [x] Identificación y caracterización de los siete disquetes.
- [x] Adquisición sectorial propia y verificación local (7/7).
- [x] Máster local separado y copia de trabajo cotejada (7/7).
- [x] Enriquecimiento de la ficha y redacción del registro y documento público.
- [ ] Revisión del operador.
- [ ] Depósito del máster, cotejo de destino y confirmación de cierre.
- [ ] Compatibilidad, jugabilidad y portabilidad (no iniciadas).

Estado técnico: adquisición propia sectorial convencional verificada (7/7). Preservación abierta hasta custodia definitiva y conformidad del operador. Reanudación prevista el 28/12/2026, paso 12, una vez disponible PCGA-MASTER-01 y revisada la documentación, sin repetir la lectura ni las comprobaciones locales. No se distribuyen imágenes de software.
