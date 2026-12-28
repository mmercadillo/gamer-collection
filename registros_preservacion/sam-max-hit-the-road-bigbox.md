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

Verificación PowerShell: 7/7 imágenes de 1.474.560 bytes, 10.321.920 bytes acumulados; 7 hashes SHA-256 distintos, [manifiesto transcrito de la salida de la sesión](./sam-max-hit-the-road-bigbox/SHA256SUMS.txt). Máster local separado. No repetir lectura salvo anomalía; reproducibilidad entre lecturas no evaluada. Copia de trabajo independiente cotejada 7/7 con los SHA-256 originales; sin transformaciones declaradas. [Documento público de preservación](../documentacion/fuentes/preservacion-sam-max-hit-the-road-bigbox.md) terminado y preparado para revisión por el operador; integrado en el índice documental. Custodia del máster confirmada el 28/12/2026; no se confirma despliegue. Evidencia interna: [listado de las siete imágenes](./sam-max-hit-the-road-bigbox/img/01-imagenes-ima.webp).

## 3 bis. Enriquecimiento documental

README.TXT extraído de copia verificada del disco 1, 4.345 bytes. Etiqueta física referencia 3PC1375 ([fotografía de la etiqueta](./sam-max-hit-the-road-bigbox/img/02-etiqueta-caja.webp)). Datos incorporados a requisitos_sistema e informacion_tecnica de la ficha con trazabilidad de fuentes. No se incluyen los archivos originales íntegros. Diferencia de 580 KB (caja) y 570 K (README) conservada.

## 3 ter. Custodia definitiva y cierre

El trabajo de adquisición se pausó el 25/12/2026 por falta de acceso al servidor. El operador confirmó el 28/12/2026 que el máster de los siete disquetes se encuentra almacenado y verificado en PCGA-MASTER-01, bajo `MASTERS/sam-max-hit-the-road-bigbox/`. No se repitió la lectura de los soportes. La confirmación del operador acredita la custodia y la verificación en destino; no se dispone de una nueva transcripción individual de hashes del servidor ni de acreditación de una copia de seguridad independiente.

## 4. Ejecución y portable

Instalación, compatibilidad, jugabilidad y portabilidad verificadas el 28/12/2026 en DOSBox Staging 0.83.0 sobre Windows 10 Pro 22H2 x64, compilación 19045. Lanzador directo en la raíz y entorno portable validado en otro directorio del mismo anfitrión. La referencia v1.0.0 se congeló, restauró, cotejó y probó; su integridad quedó comprobada en el servidor. Consultar el [registro de compatibilidad](../registros_compatibilidad/sam-max-hit-the-road-bigbox-dosbox-staging-portable.md) para configuración, resultados e identificadores del paquete. El máster original permanece separado e inmutable.

## 5. Cierre

- [x] Identificación y caracterización de los siete disquetes.
- [x] Adquisición sectorial propia y verificación local (7/7).
- [x] Máster local separado y copia de trabajo cotejada (7/7).
- [x] Enriquecimiento de ficha y documentación de preservación.
- [x] Depósito del máster y verificación en destino confirmados por el operador.
- [x] Compatibilidad, jugabilidad, portabilidad, restauración y custodia del portable acreditadas.
- [ ] Copia de seguridad independiente del máster y del portable no acreditada.

Estado técnico: adquisición propia sectorial convencional verificada (7/7); máster custodiado y verificado según operador. Ejecución y portable validados en el mismo anfitrión. No se certifica fidelidad física completa, segundo anfitrión, copia independiente de seguridad ni despliegue público. No se distribuyen imágenes de software.
