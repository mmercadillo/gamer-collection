# Contraste con referencia externa — 29/12/2026

Fuente declarada por el operador: Internet Archive, https://archive.org/details/CurseOfEnchantia_Spanish_DiskImages (imágenes IMG y mapas, obtenidos por el operador). Fecha de adquisición de la referencia según mapa del disco 02: 24/01/2021; fecha del contraste: 29/12/2026. No se verificó independientemente la titularidad, autorización de distribución ni cadena de custodia de la fuente.

| Referencia | Tamaño (bytes) | SHA-256 | Contraste con soporte propio |
|---|---:|---|---|
| Disk1.img | 1474560 | 5D29CB56B801E7C5A76E44BEB2CAD9C72DEC216AB1ACCCFF5189B8606F070F88 | Hash distinto |
| Disk2.img | 1474560 | DA7BAB4B29557521661E934FE54FB69827AF316986E8888158B4612DC7403B47 | Comparación sectorial |
| Disk3.img | 1474560 | 5732F6AC5C0688BB12F7E5C3485A4949A4C8162BC8D0AE76F6C80095B8483492 | Hash distinto |
| Disk4.img | 1474560 | 72C2610947D998F57B2622BD5345C5CA988B814DE3C6CBDEF6AB482E157321FD | Hash distinto |

Los cuatro archivos MAP declarados miden 322 bytes. Solo se examinó el del disco 02. La extensión IMG se normalizó a IMA mediante copia sin transformación de bytes; el hash coincidente de la copia aceptada quedó acreditado en el manifiesto.

Original parcial DMDE frente a Disk2.img: 2.880 sectores de 512 bytes, excluyendo exclusivamente LBA 2259, 2295, 2331 y 2367, fijados a partir del log antes de comparar. 2.876 sectores comparados; 2.874 idénticos y dos distintos (0, 19). Coincidencia sectorial 99,93 % de los comparados. Diferencias exactas:

| LBA | Offset dentro del sector | Original (hex) | Referencia (hex) |
|---:|---:|---|---|
| 0 | 3 | 29 | 4D |
| 0 | 4 | 38 | 53 |
| 0 | 5 | 6F | 44 |
| 0 | 6 | 6F | 4F |
| 0 | 7 | 6A | 53 |
| 0 | 8 | 49 | 35 |
| 0 | 9 | 48 | 2E |
| 0 | 10 | 43 | 30 |
| 19 | 18 | B3 | 00 |
| 19 | 19 | 30 | 00 |

LBA 0: campo identificador OEM del sector de arranque (bytes 3–10); referencia MSDOS5.0. LBA 19: inicio del directorio raíz según geometría FAT12 convencional, offsets 18–19 de la primera entrada (fecha de último acceso en FAT posterior; reservados en implementaciones antiguas). No se acredita identidad física ni coincidencia de los cuatro sectores no legibles; no se observaron diferencias de datos de juego en las áreas comparadas. El mapa de ddrescue 1.25 registra la extensión completa 0x00168000 con estado +. El mapa es evidencia aportada de la lectura de referencia, no prueba independiente de su procedencia.

Se acepta la imagen íntegra de referencia, sin modificarla ni reconstruir datos, como disco 02 del conjunto consolidado de ejecución. La adquisición parcial propia queda separada en evidencias. No se contrastaron sector a sector los discos externos 01, 03 y 04: se utilizan las imágenes propias.
