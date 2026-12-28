# Preservación digital de Sam & Max Hit the Road — edición Big Box española

**Estado: adquisición digital verificada y máster custodiado con integridad comprobada.** El 25 de diciembre de 2026 se realizaron la caracterización y adquisición propia de los siete disquetes de 3,5 pulgadas HD de la edición distribuida por Erbe Software (referencia 3PC1375). Se aplicó el estándar de preservación digital v3.4 y el procedimiento de disquetes v0.20.

[Ficha de la edición](https://www.pcgamearchive.org/juegos/sam-max-hit-the-road-bigbox/) · [Estándar de preservación digital](https://www.pcgamearchive.org/documentacion/preservacion/estandar-preservacion-digital/)

## Caracterización de soportes

Los siete originales presentaban buen estado físico aparente y estaban protegidos contra escritura. La unidad USB leyó los directorios sin errores notificados. FAT y 1.457.664 bytes de capacidad lógica en cada disquete.

| Disco | Etiqueta | Serie | SAMNMAX.00N (bytes) | Libre (bytes) |
| --- | --- | --- | ---: | ---: |
| 01 | SAMNMAX_1 | 0949-15D9 | 1.330.808 | 4.608 |
| 02 | SAMNMAX_2 | 0949-15D9 | 1.457.152 | 0 |
| 03 | SAMNMAX_3 | 11F7-3A2D | 1.457.152 | 0 |
| 04 | SAMNMAX_4 | 0949-15D9 | 1.457.152 | 0 |
| 05 | SAMNMAX_5 | 0949-15D9 | 1.457.152 | 0 |
| 06 | SAMNMAX_6 | 0949-15D9 | 1.457.152 | 0 |
| 07 | SAMNMAX_7 | 0949-15D9 | 609.260 | 847.872 |

Cada disco contiene DISK.ID (24 bytes); el primero incluye además README.TXT (4.345 bytes) e INSTALL.EXE (116.442 bytes). La etiqueta y el fragmento numerado permiten identificar cada soporte. El tercero presenta un número de serie de volumen distinto, sin incidencias de lectura detectadas.

## Adquisición y verificación

Se empleó la unidad Y-E DATA USB-FDU, revisión USBSTOR declarada 5.01, VID 057B/PID 0000, y WinImage (versión de referencia 11.00 x64, comprobación independiente pendiente). Se leyeron los discos con las opciones de omitir pistas vacías y truncar parte no utilizada desactivadas; se guardaron siete imágenes IMA sin compresión. El operador confirmó la adquisición sin errores notificados. Cada imagen tiene 1.474.560 bytes; total 10.321.920 bytes. Capacidad compatible con geometría convencional de 80 cilindros, 2 caras, 18 sectores por pista y 512 bytes por sector; geometría física, flujo magnético y protección especial no evaluados.

La verificación masiva acreditó siete SHA-256 distintos, tamaños correctos y un manifiesto de integridad. La copia de trabajo independiente coincide en los siete hashes. Lectura única; reproducibilidad entre lecturas no evaluada. Los hashes permiten detectar modificaciones posteriores, no demuestran por sí solos fidelidad física.

## Huellas SHA-256

```text
3d28cf9a9cdc721e83fd637fdb6eac55bf411b31307d305d3ffea3094f7d1544 *SAMNMAX_DISCO_01.IMA
1f0d974d8bd2fc9a3e8225a4b736ba50786dbb68b05cb2685e57a4f882c77fc6 *SAMNMAX_DISCO_02.IMA
bb78e10d7bea9b4a0f199b793bc64f7720604e127dfc4c1ed510c04586aa10b2 *SAMNMAX_DISCO_03.IMA
fb40f37427e6e313ef5abac1baf24bca909267e7f90678989dac209df58c51ef *SAMNMAX_DISCO_04.IMA
d8cd803a950cac3d9109f52a23b18a760f9812cc4ff6d64b18970c3e10466d48 *SAMNMAX_DISCO_05.IMA
65dd9235f091cd9be20711f6e9cae121a658b8224d01f4565482d3636629ac2a *SAMNMAX_DISCO_06.IMA
483db3964dd4aed3da0af4cf1cac66e9a85ac5f7a4d6213cb3b7ac0a3433970a *SAMNMAX_DISCO_07.IMA
```

## Documentación original

Se extrajo el README.TXT del primer disco desde la copia de trabajo. Los requisitos impresos y los datos técnicos del README se incorporaron a la ficha, conservando la discrepancia de memoria convencional entre ambas fuentes. 

## Estado de conservación y límites

- Adquisición propia: 7/7 soportes, una lectura sectorial convencional por disco, sin errores notificados.
- Verificación local: tamaños y SHA-256 comprobados; copia de trabajo cotejada con el máster.
- Custodia: el 28 de diciembre de 2026 el operador confirmó el depósito del máster y su verificación en el servidor de conservación. No consta una copia de seguridad independiente acreditada. El máster permanece separado de la copia de trabajo.
- Compatibilidad y jugabilidad: verificadas el 28 de diciembre de 2026 mediante DOSBox Staging 0.83.0. El portable se restauró, cotejó y probó en el mismo anfitrión; su custodia e integridad en servidor se verificaron. Consulta la [guía de instalación y ejecución portable](https://www.pcgamearchive.org/documentacion/guias/sam-max-hit-the-road-bigbox-dosbox-staging-portable/). No se distribuyen las imágenes del software.
