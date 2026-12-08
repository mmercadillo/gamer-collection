# PCGA-WINXP MASTER v1.0.0

**Fecha:** 08/12/2026. **Estado:** máster formalizado, cotejo íntegro tras extracción y custodia de los dos artefactos confirmados por el operador. Cotejo del RAR en servidor y arranque específico tras extracción no confirmados expresamente.

## Identificación

Windows XP Professional SP3 español x86, build 2600.xpsp_sp3_qfe.111025-1623; QEMU-3dfx-arch 10.1.2-2 (01/11/2025), build 10.1.2.r612.4e6c782 UCRT64. Anfitrión Windows x64, AMD Ryzen 5 PRO 4650U. Perfil `-machine pc`, TCG, `-cpu pentium3,+sse2,+sse3,+ssse3,+sse4.1,+sse4.2,+popcnt`, 1 CPU, 1.024 MB, RTC local, SDL, VGA estándar, QBochs 1.02.0.0 x86, AC97 con DirectSound, PS/2, red deshabilitada. QCOW2 IDE 20 GiB (21.474.836.480 bytes), NTFS; DirectX 9.0c. Perfil visual de XP optimizado para rendimiento. Dos BAT con rutas relativas, ejecución a pantalla completa y mantenimiento en ventana con monitor stdio e ISO de instalación.

Receta completa: `documentacion/fuentes/tecnica-windows-xp-qemu-portable.md`. Alcance: títulos que no requieran aceleración gráfica 3D por hardware. Sin juegos instalados según la sesión; no se distribuyen binarios ni claves.

## Procedencia y puntos de recuperación

| Fichero | SHA-256 |
| --- | --- |
| medios/WinXP_PROF_SP3.iso (707.788.800 bytes) | 3753E8C1B347677B26CB295334A9BFBE0E9C22FE3E1B32DA1C313CC1E46357C4 |
| drivers/QBochs/x86/qbochs.inf | B16C6C006F8B87CC5AD2031B3C589ECB5D50DF7059C7C4531C6A07D29766A73B |
| drivers/QBochs/x86/qbochs.sys | 66D6EA7BF8B0CD3CB80B2B8CF5CE6306648F4D66D8836C67B676F7F6C4024F55 |
| medios/QBochs.iso (413.696 bytes) | E22BA375792EB7DFD5142DB352F89F70EF92E10FE2376E6F858F6040E335DDBF |
| winxp_pre_drivers.qcow2 | F1E6D80F9A3C604C7A2BF609A768DBE22A16E52A175D0F12542C8FEEBB6EE05F |
| discos/winxp.qcow2 (congelado) | 5A5B6AF7AA9A97D4FC7A9444EBD7F10701D27E56C5E782B34CEC98FFBF48AD0A |

La copia de recuperación de instalación limpia se cotejó con el original en su momento y quedó fuera del máster. Se conserva la ISO de instalación. La procedencia exacta y licencia del medio no fueron acreditadas; su huella identifica la copia examinada, no autenticidad. Se incorporaron `libngtcp2-16.dll` y `libngtcp2_crypto_ossl-0.dll` del paquete MSYS2 UCRT64 ngtcp2 1.17.0-1. Dependencies se conserva en herramientas. No se instaló deliberadamente software del runtime en el anfitrión.

## Validación

QEMU ejecutable con las dos dependencias recuperadas; arranque XP, QBochs, DirectDraw por software y DirectSound confirmados. Ambos lanzadores probados desde otra carpeta del mismo anfitrión. Mejora cualitativa de la interfaz con efectos visuales reducidos. QCOW2 comprobado sin errores estructurales. Sin aceleración gráfica 3D por hardware en el perfil final. No se acredita compatibilidad con juegos concretos ni otros equipos físicos.

## Congelación y custodia

- Siete subdirectorios obligatorios, `Arrancar.bat`, `Mantenimiento.bat`.
- `MANIFEST-SHA256.csv`: 1.055 registros, 127.010 bytes, rutas relativas; 1.056 archivos incluyendo el manifiesto. Total sin comprimir: 4.911.209.868 bytes.
- `PCGA_WINXP_MASTER_v1.0.0.rar`: 2.169.725.366 bytes (2.069,21 MiB).
- SHA-256 RAR: `B563504464F3FC7AB1E452BD7A254A5274AB7A1F427944F703F3129E3602AEF6`.
- Fichero externo: `PCGA_WINXP_MASTER_v1.0.0.rar.sha256`.
- Restauración: 1.055 esperados, 1.056 extraídos, 1.055 verificados, 0 errores, `IntegridadCorrecta=True`, según salida del operador. Arranque específico tras extracción no confirmado.
- Custodia: PCGA-MASTER-01, clase `ENTORNOS_BASE`, ambos artefactos guardados según confirmación del operador; ruta exacta y hash del RAR en servidor no aportados.

Los hashes son transcripciones de la sesión, no comprobaciones nuevas del editor. Pendientes: verificación explícita del SHA-256 en servidor, arranque específico tras extracción, otro anfitrión, juegos concretos y copia independiente. Preservar el RAR y trabajar sobre copias. F19.6 continúa abierta para pilotos de juegos.
