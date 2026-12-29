# Preservación digital de Curse of Enchantia — edición española Big Box

**Estado: preservación propia parcial; conjunto digital de referencia consolidado, custodiado e íntegro en el servidor.** El 29 de diciembre de 2026 se caracterizaron los cuatro disquetes originales de 3,5 pulgadas de la edición española de Curse of Enchantia para MS-DOS. Se aplicó el estándar de preservación digital v3.4 y el procedimiento de disquetes v0.20.

[Ficha de la edición](https://www.pcgamearchive.org/juegos/curse-of-enchantia-bigbox/) · [Estándar de preservación digital](https://www.pcgamearchive.org/documentacion/preservacion/estandar-preservacion-digital/)

## Caracterización de los soportes

Los cuatro originales presentaban buen estado físico aparente y estaban protegidos contra escritura. Sus directorios eran legibles. Volúmenes FAT sin etiqueta, cada uno con capacidad lógica de 1.457.664 bytes.

| Disco | Serie del volumen | Archivo principal (bytes) | Espacio libre (bytes) |
| --- | --- | ---: | ---: |
| 01 | 153D-11E6 | CURSE.1 — 1.453.639 | 0 |
| 02 | 3F5C-11ED | CURSE.2 — 1.457.268 | 0 |
| 03 | 1845-11EB | CURSE.3 — 1.457.224 | 0 |
| 04 | 106A-11E8 | CURSE.4 — 1.425.675 | 31.744 |

El primer disco contiene además INSTALL.EXE (3.167 bytes). Se utilizó la unidad de disquete USB Y-E DATA USB-FDU, revisión declarada 5.01, con WinImage 11.00 en Windows 10 Pro 22H2 x64, compilación 19045. No se evaluó el flujo magnético ni se certifica fidelidad física completa.

## Adquisición y anomalías

Los discos 01, 03 y 04 se adquirieron sin errores notificados. Los archivos de los dos últimos, aunque tenían extensión IMA, presentaban una cabecera ZIP y tamaño comprimido. Se extrajeron las imágenes sectoriales sin repetir las lecturas físicas ni modificar los soportes; su tamaño resultante y SHA-256 se comprobaron. No se ha determinado la causa del formato de salida.

WinImage notificó un error de lectura del disco 02 en la pista 62, cabeza 1.

![Error sectorial del disquete 02 durante la adquisición original con WinImage](./img/02-winimage-error-disco-02.webp)

La recuperación mediante DMDE 4.4.4 permitió obtener 2.876 de 2.880 sectores (99,86 %), con cuatro errores de lectura, 2.048 bytes no recuperados. Los LBA afectados fueron 2259, 2295, 2331 y 2367. Una lectura individual del primero de ellos no aportó mejora. El archivo parcial y su registro se conservaron como evidencia; el original se mantiene intacto para un futuro intento con otro lector.

![Resumen de DMDE: 2.876 sectores recuperados, cuatro errores de lectura](./img/03-dmde-resumen.webp)

## Contraste y consolidación

Se incorporó una referencia externa de la edición española para el disco 02. El mapa de la referencia, generado por GNU ddrescue 1.25, declara todos los sectores leídos. Se cotejaron los 2.876 sectores legibles del soporte propio: 2.874 idénticos (99,93 %), y dos distintos (sector de arranque y directorio FAT) con un total de diez bytes de metadatos diferentes. No se observaron diferencias en los datos de juego comparables. Los cuatro sectores no legibles no pudieron contrastarse, por lo que no se acredita equivalencia física ni identidad completa con nuestro original.

La referencia externa se conserva sin alterar y se normalizó a extensión IMA para el conjunto consolidado. No se atribuye al original físico ni se sustituyen los resultados de la adquisición parcial. Los otros tres discos del conjunto proceden exclusivamente de la adquisición propia.

| Imagen consolidada | Procedencia | Tamaño (bytes) |
| --- | --- | ---: |
| CURSE_OF_ENCHANTIA_DISCO_01.IMA | Propia, verificada | 1.474.560 |
| CURSE_OF_ENCHANTIA_DISCO_02.IMA | Referencia externa contrastada | 1.474.560 |
| CURSE_OF_ENCHANTIA_DISCO_03.IMA | Propia, verificada | 1.474.560 |
| CURSE_OF_ENCHANTIA_DISCO_04.IMA | Propia, verificada | 1.474.560 |

Los cuatro archivos y las tres evidencias de la recuperación parcial se verificaron mediante SHA-256 tanto en origen como en destino; los hashes y el detalle del contraste se registran en el expediente técnico. El conjunto ocupa 5.898.240 bytes, sin contar evidencias. El formato RAW convencional representa sectores lógicos; una imagen del tamaño esperado no garantiza por sí sola la ausencia de errores.

## Alcance y estado de custodia

La edición dispone de un conjunto digital completo de referencia para futuras pruebas, con tres discos propios verificados y un disco externo contrastado. **La preservación del soporte físico original 02 sigue siendo parcial.** El conjunto y las evidencias se depositaron en PCGA-MASTER-01 el 29 de diciembre de 2026, con coincidencia de los siete SHA-256 en destino (cuatro imágenes completas y tres archivos de evidencia) respecto al manifiesto de origen. Se ha cerrado la fase de preservación con el alcance parcial aceptado; no se ha acreditado una copia de seguridad independiente. Posteriormente, se completó la instalación desde los cuatro disquetes consolidados en DOSBox Staging, incluidos los datos del disco 02 de referencia. Se validaron gráficos, audio, ratón, jugabilidad, guardado/carga y arranque directo sin montar medios, así como traslado en el mismo anfitrión, restauración y custodia del portable v1.0.0. Véase la guía de ejecución vinculada a esta ficha. La prueba funcional no cambia el estado parcial del soporte original.

La recuperación del soporte 02 será retomada cuando se disponga de un lector alternativo. No se publican las imágenes del software.
