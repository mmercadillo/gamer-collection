# Preservación digital de DreamWeb — edición española Big Box

Entre el 4 y el 7 de diciembre de 2026 caracterizamos los cinco disquetes de la edición española de DreamWeb para MS-DOS y consolidamos un conjunto digital de referencia de cinco imágenes IMA sin comprimir. Cada imagen ocupa 1.474.560 bytes.

[Ficha de la edición en PC Game Archive](https://www.pcgamearchive.org/juegos/dreamweb-bigbox/) · [Estándar de preservación digital v3.0](https://www.pcgamearchive.org/documentacion/preservacion/estandar-preservacion-digital/)

## Caracterización de los originales

Los cinco soportes de 3,5 pulgadas se inspeccionaron visualmente y se protegieron contra escritura. Windows identificó volúmenes FAT sin etiqueta, con número de serie `3630-10FB` y capacidad lógica de 1.457.664 bytes. El directorio raíz de cada original pudo leerse mediante `dir A:\ /a`, con reintentos controlados cuando fue necesario.

| Disquete | Archivos en raíz del original | Espacio libre (bytes) |
| --- | --- | ---: |
| 1 | `INSTALL.EXE` (39.869 bytes), `DREAMW_1.CMP` (1.410.000 bytes) | 7.680 |
| 2 | `DREAMW_2.CMP` (1.457.664 bytes) | 0 |
| 3 | `DREAMW_3.CMP` (1.457.664 bytes) | 0 |
| 4 | `DREAMW_4.CMP` (1.457.664 bytes) | 0 |
| 5 | `DREAMW_5.CMP` (1.428.189 bytes) | 29.184 |

Los archivos CMP presentan fecha de modificación 17/11/1994; el instalador, 15/11/1994. No se han evaluado características especiales del flujo magnético ni protecciones.

## Imágenes sectoriales y verificación

El conjunto documental reúne cinco imágenes sectoriales RAW en formato IMA, correspondientes a disquetes de 3,5 pulgadas de 1,44 MB. La geometría convencional es de 80 cilindros, dos cabezas, 18 sectores por pista y 512 bytes por sector.

| Imagen | Tamaño (bytes) | Sectores | Integridad de archivo |
| --- | ---: | ---: | --- |
| `DREAMWEB_DISCO_01.IMA` | 1.474.560 | 2.880 | SHA-256 registrado |
| `DREAMWEB_DISCO_02.IMA` | 1.474.560 | 2.880 | SHA-256 registrado |
| `DREAMWEB_DISCO_03.IMA` | 1.474.560 | 2.880 | SHA-256 registrado |
| `DREAMWEB_DISCO_04.IMA` | 1.474.560 | 2.880 | SHA-256 registrado |
| `DREAMWEB_DISCO_05.IMA` | 1.474.560 | 2.880 | SHA-256 registrado |

La caracterización de los soportes se realizó con una disquetera USB Y-E DATA USB-FDU. Para la adquisición y el contraste se utilizaron WinImage 11.00 y DMDE. El conjunto incorpora adquisiciones propias y referencias externas de la edición; el detalle del contraste y la procedencia se conserva en el registro técnico interno. Los hashes identifican el contenido de cada imagen consolidada, no certifican por sí solos su identidad con cada soporte físico.

## Huellas de las imágenes consolidadas

```text
b56e18df6a230c9ce37760dc7645b53f0844dfaec316c7d1346fb3b7096b2039  DREAMWEB_DISCO_01.IMA
e76824e51481f9d1b986bc5a1c5591bd08431b622074a01b060d480102ce1f58  DREAMWEB_DISCO_02.IMA
97f9a9c98a08ca034e78426d1aa2beb288bcd45c5ac44746300d101f74493e28  DREAMWEB_DISCO_03.IMA
23b18128ef6fe3a22326f59b450b8ce88ee71c0ff981a4b125602422027c695f  DREAMWEB_DISCO_04.IMA
67fcd309fa816f8713c5d527ec1a70771fe91aeeb85c04d9b379dbd610f5ecb7  DREAMWEB_DISCO_05.IMA
```

## Alcance de la preservación

El conjunto digital suma 7.372.800 bytes y dispone de manifiesto SHA-256. El manifiesto establece una referencia de integridad para comprobar el conjunto tras cualquier copia o traslado. No se distribuyen imágenes de software desde este documento.
