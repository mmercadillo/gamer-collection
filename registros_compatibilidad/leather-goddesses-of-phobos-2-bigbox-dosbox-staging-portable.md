# Registro interno de compatibilidad — Leather Goddesses of Phobos! 2 (Big Box)

## 1. Punto de partida

- Ficha `juegos/leather-goddesses-of-phobos-2-bigbox/`; prueba 10/12/2026. Expediente `registros_preservacion/leather-goddesses-of-phobos-2-bigbox.md`: 19 IMA de 737.280 bytes, adquisición propia, 14.008.320 bytes. Copias de trabajo cotejadas con SHA256SUMS.txt al preparar el portable y al finalizar: 19/19, cero discrepancias.
- Anfitrión del laboratorio: Microsoft Windows 10 Pro 22H2 (64 bits), versión del SO 10.0.19045, compilación 19045, confirmado mediante Get-ComputerInfo el 10/12/2026. Hardware exacto no registrado; segundo anfitrión no probado. Base `PCGA_DOS_MASTER_v1.0.0.rar`, SHA-256 confirmado `5B5D6E6E2DFC449EFCE49F6D2A49C0073D70503B027E14C84CA02D639F7B1906`; DOSBox Staging 0.83.0. Registro de base `entornos_base/PCGA-DOS-MASTER-1.0.0.md`.
- Guía pública `documentacion/fuentes/guia-leather-goddesses-of-phobos-2-bigbox-dosbox-staging-portable.md`; lanzador textual `recursos/compatibilidad/leather-goddesses-of-phobos-2-bigbox/Arrancar.bat`. No se incorporan binarios comerciales.

## 2. Procedimiento reproducible

Instalación original versión de distribución 1.01, castellano, requisito 15 MB, destino C:\LGOP2. Montaje C: sobre discos; 19 imágenes en A: con IMGMOUNT, `-t floppy -ro`, en orden numérico. Aviso de obsolescencia de IMGMOUNT sin fallo. Cambio Ctrl+F4 y confirmación según pantalla; instalación finalizada. Música AdLib/Sound Blaster y sonido digital SoundBlaster/Thunder Board. SB16 A220 I7 D1 H5, CPU 3000/60000, SVGA S3, 16 MB, OpenGL, pantalla completa, crt-auto, DOS 5.0, teclado es. Arranque `call LGOP2.BAT`, salida automática. Configuración separada de instalación (prompt A:, ejecución manual INSTALL.EXE) y juego. Se eliminaron Windows 3.1 residual, capturas, históricos, medios vacíos redundantes, lanzador y manifiesto heredados; runtime conservado. Menú raíz con pushd a sistema y popd. Véanse bloques exactos en la guía.

Pruebas de audio: 6000 ciclos sin mejora; filtro auto sin mejora; SB2 empeora; SBPro2 y compresor no tienen resultado confirmado. Voz en off inicial con interferencias, música y voz femenina posterior correctas. Se conservó configuración original, sin atribuir causa al material original. No se emplean reseñas externas como evidencia técnica.

## 3. Validación funcional

| Subsistema | Estado | Evidencia |
|---|---|---|
| Instalación y cambios de soporte | Correcto | Instalador finalizado, arranque posterior |
| Arranque, introducción y gráficos 2D | Correcto | Capturas y confirmaciones |
| Música FM | Correcto | Operador |
| Voces | Correcto con limitaciones | Ruido inicial; voz femenina posterior correcta |
| Efectos sonoros diferenciados | No probado | Sin confirmación específica |
| Ratón, inicio y juego representativo | Correcto | Operador, partida guardada |
| Guardado, cierre, segundo arranque y carga | Correcto | Operador y G12.SAV, 141.688 bytes |
| Lanzador y retorno al menú | Correcto | Operador |
| Acceso al instalador desde menú final | Correcto | Montaje y DIR A:, sin reinstalar |
| Reinstalación completa desde menú final | No probado | Se evitó sobrescribir |
| Traslado a ruta con espacios | Correcto | Tres opciones comprobadas en copia temporal |
| Campaña completa / gamepad / joystick | No probado | Sin evidencia |
| 3D / multijugador | No aplicable | Fuera del alcance |

## 4. Portable y custodia

- Estado `validado_mismo_anfitrion`. Copia temporal bajo TEMP con espacios, lanzada desde un directorio diferente; opciones 1–3 correctas. No se aisló físicamente el origen ni se probó otro ordenador. Guardado interno en `sistema/discos/LGOP2/G12.SAV`; referencia final sin SAV de prueba.
- `LEATHER_GODDESSES_OF_PHOBOS_2_BIGBOX_PCGAMEARCHIVE_v1.0.0.rar`, 59.391.729 bytes, RAR5, máxima compresión, sólido, recuperación 3 %; `rar t` correcto según operador. SHA-256 `AC2D44B7F263F21372BE5C043B7E6667C83C386547BCB5B516B0F5251626F62A`.
- Fichero externo `LEATHER_GODDESSES_OF_PHOBOS_2_BIGBOX_PCGAMEARCHIVE_v1.0.0.sha256` (hash y nombre del RAR). Copiados ambos al ProLiant Gen8; cotejo SHA-256 en servidor: Integridad True, tamaño y hash coincidentes, 10/12/2026. Maestros de disquetes separados, sin compresión; no consta cotejo independiente en servidor de los maestros.
- `MANIFEST-SHA256.csv` en raíz (excepción al estándar 2.2, que prescribe sistema/), 694 entradas, 139.644.065 bytes; CSV 100.260 bytes, SHA-256 `5ADE81ACA75DAA6415A12034F63D4578180664B92B5A1E5AB90906C7B7609A53`; 695 archivos totales, 139.744.325 bytes. Cotejo de tamaños y hashes antes de comprimir: 694 correctos, 0 incorrectos. No se dispone del RAR ni del CSV original en este repositorio para inspección independiente.
- Pendiente: extracción independiente del RAR final, cotejo del manifiesto tras extracción y arranque de esa copia, prueba en otro anfitrión y confirmación de copia de seguridad independiente. No confundir prueba RAR o hash en destino con restauración funcional.

## 5. Cierre

Estado funcional: funcional con emulación, limitación localizada de voz en off, sin ajustes adicionales consolidados. Evidencia: capturas, salidas PowerShell y confirmaciones del operador, no verificación independiente del binario. Guía reproducible con medios propios; publicación web pendiente de despliegue. No se modifica la referencia congelada.
