# PCGA-WIN98SE MASTER v1.0.0

**Fecha:** 03/12/2026. **Estado:** máster formalizado, restauración de archivos y custodia confirmadas por el operador. Arranque específico tras extracción del RAR no confirmado expresamente.

## Identificación

Windows 98 Segunda edición ES 4.10.2222 A; DOSBox-X 2026.10.01 MinGW SDL2 x64 reutilizado de PCGA-WIN95 (ejecutable 25.869.824 bytes). Disco RAW FAT32 de 8.414.461.440 bytes, geometría 1023/255/63/512. Pentium MMX, 128 MB, S3 Trio32/64 PCI, escritorio 800 × 600 a 16 bits, Voodoo Graphics 3.01.00, Sound Blaster 16 PnP, DirectX 9.0c. Perfil de ejecución `core=dynamic_x86`, `cycles=max`, NE2000 deshabilitada, pantalla completa sin menú, aspecto 4:3. Perfil de mantenimiento `core=normal` con C: imagen FAT32, E: drivers, F: herramientas. Rutas relativas y dos lanzadores BAT.

Receta completa: `documentacion/fuentes/tecnica-windows-98-se-dosbox-x-portable.md`. No se distribuyen binarios ni claves; no hay juegos instalados en la base según el procedimiento seguido.

## Procedencia y puntos de recuperación

| Fichero | SHA-256 |
| --- | --- |
| WIN98SE_ES.iso (original Microsoft Windows 98 SE - Español.iso; 619.915.264 bytes) | 156A3ACADE01F1C1A5A658FC24916922EAAD3FC1E7F57B5E6D38D59556334978 |
| directx-9-0c-directx_9c_redist.exe (35.113.704 bytes, firma Microsoft válida) | F74473FA200866A193445618E64A3B15633511D4E683DA988FCD20A3213AEFF5 |
| WIN98SE_DX61A_BACKUP.img | 494E61CAAA8A0F5ED9796309BE908D6FF7B83947D7623062F4CB028CCF5A8536 |
| WIN98SE_DX90C_BACKUP.img | 09FA1D0A848ED12D35E00D0C6C69D9A036B96D03350CD97018FC373CAC02FFEA |
| discos/WIN98SE.img (congelado) | F8327FDEC4F5EEE1971CBE8636396F5D5FA8794C7B830ECC40D4857080BB766C |

Las dos copias temporales se cotejaron con el original en sus respectivos momentos y quedaron fuera de la base. La ISO se renombró sin cambiar el hash. Los CAB se conservaron en C:\WIN98. El controlador 3dfx se reutilizó de PCGA-WIN95 y se instaló mediante el INF; no se han aportado los hashes del paquete completo de controladores fuera del manifiesto.

## Validación

DirectDraw S3 y Voodoo, Direct3D Voodoo, DirectSound SB16 y DirectMusic Microsoft Synthesizer: confirmados con DX6.1a, DX9.0c y núcleo dinámico. Tras actualizar el controlador 3dfx se confirmaron DirectDraw y Direct3D de Voodoo. Glide2/3, OVL DOS y OpenGL ICD instalados con tamaños cotejados, no probados funcionalmente. DXDIAG final extraído a `evidencias/DXDIAG.TXT` (27.354 bytes), no disponible en el ZIP de código. Ambos lanzadores y traslado a otra carpeta del mismo anfitrión confirmados. No se acredita incremento cuantitativo de rendimiento.

## Congelación y custodia

- Siete subdirectorios obligatorios, `Arrancar.bat`, `Mantenimiento.bat`.
- `MANIFEST-SHA256.csv`: 189 registros, 20.881 bytes, rutas relativas; 190 archivos incluyendo el manifiesto.
- `PCGA_WIN98SE_MASTER_v1.0.0.rar`: 838.885.319 bytes.
- SHA-256 RAR: `50BF3C9F594427C72068827122A147B4AC040AB74B478817A1FFCE91FFE7417E`.
- Fichero externo: `PCGA_WIN98SE_MASTER_v1.0.0.rar.sha256`.
- Restauración: extracción y comprobación de los 189 archivos contra el manifiesto confirmadas por el operador; no se dispone del log íntegro ni confirmación separada del arranque de la copia extraída.
- Custodia: PCGA-MASTER-01, `ENTORNOS_BASE/WIN98SE/`; coincidencia de SHA-256 del RAR en destino confirmada.

Los hashes son transcripciones de los resultados del operador, no verificaciones nuevas del RAR ni del disco por el editor. Pendientes: Glide, OpenGL, CD-DA, juegos concretos, prueba en otro anfitrión, arranque específico de la restauración y copia independiente. Preservar el RAR y trabajar sobre copias. No se considera cerrado F19.6 por este registro.
