# Registro interno de compatibilidad — DreamWeb (Big Box)

## 1. Punto de partida

- Edición española Big Box, cinco disquetes, ficha `juegos/dreamweb-bigbox/`; pruebas 07/12/2026.
- Preservación: `registros_preservacion/dreamweb-bigbox.md`; conjunto consolidado mixto, cinco IMA de 1.474.560 bytes, hashes en su manifiesto. Copiadas cinco imágenes al portable y comprobados tamaños; no consta cotejo individual de hashes inmediatamente después de esa copia.
- Anfitrión Windows del laboratorio: no se volvió a registrar SO/build/hardware durante la sesión. Base PCGA-DOS-MASTER v1.0.0, DOSBox Staging 0.83.0; referencia `entornos_base/PCGA-DOS-MASTER-1.0.0.md`. Se clonó la base; no consta comprobación nueva de SHA-256 del RAR.
- Guía y código del lanzador: `documentacion/fuentes/guia-dreamweb-bigbox-dosbox-staging-portable.md`, `recursos/compatibilidad/dreamweb-bigbox/Arrancar.bat`.

## 2. Procedimiento reproducible

Montaje C: sobre `discos`, A: mediante IMGMOUNT de cinco IMA en orden, ejecución `INSTALL.EXE`, destino `C:\DREAMWEB`. Instalador español: 633 KB convencionales, 14.912 KB EMS, 256.000 KB libres; requisitos 590, 3.072 y 22.528 KB respectivamente. Cambio de soporte Ctrl+F4; instalación completa y ejecución `DREAMWEB /I7`. No se cambiaron parámetros gráficos, sonoros ni ciclos de la base. Dos configuraciones independientes, menú BAT con advertencia de reinstalación. Reorganización de copia validada: `sistema/` y `medios/` hermanos, `Arrancar.bat` en raíz, `cd /d "%~dp0sistema"`, rutas de instalación `..\medios`. Véase guía para los bloques exactos. El operador confirmó juego y acceso al instalador en distribución reorganizada. No se montaron imágenes explícitamente en modo solo lectura en la configuración probada: se emplearon copias de trabajo.

## 3. Validación funcional

| Subsistema | Estado | Evidencia |
|---|---|---|
| Instalación y cambios de soporte | Correcto | Capturas de inicio y final; operador |
| Arranque, menús, introducción y gráficos 2D | Correcto | Confirmaciones de ejecución |
| Música, efectos y ratón | Correcto | Confirmación del operador |
| Inicio y juego representativo | Correcto | Confirmación del operador |
| Guardado, cierre, segundo arranque y carga | Correcto | Confirmación del operador |
| Lanzador y retorno al menú | Correcto | Confirmación del operador |
| Reinstalación completa | Correcto | Copia temporal de estructura anterior |
| Rutas reorganizadas | Correcto | Arranque juego e instalador, cancelación |
| Cambio de nivel específico / campaña completa | No probado | Sin evidencia diferenciada |
| Gamepad / joystick | No probado | Sin evidencia |
| Gráficos 3D / multijugador | No aplicable | No forman parte del alcance |

## 4. Portable y custodia

- ID DreamWeb Big Box v1.0.0, fecha 07/12/2026; `DREAMWEB_BIGBOX_PCGAMEARCHIVE_v1.0.0.zip` (101.317.282 bytes, 96,62 MiB).
- SHA-256: `7FAFF0FBC447089870A6537753006E0B3B3081E5F51D888E9A41B0DBACA369E1` (transcripción de PowerShell del operador).
- Manifiesto `sistema/MANIFEST-SHA256.csv`: 1.851 archivos, 269.742.976 bytes, rutas relativas a la raíz; excluye el propio manifiesto. `medios/SHA256SUMS.txt` registra imágenes.
- Extracción temporal: 1.852 archivos, 1.851 cotejados por tamaño/hash, cero errores. No se acreditó arranque tras esta extracción concreta ni cotejo independiente del hash externo previo a ella. No se dispone del ZIP del juego ni del CSV en este repositorio para inspección independiente.
- Portabilidad `validado_mismo_anfitrion`: traslado de estructura de trabajo a otra ruta confirmado; configuración final validada en ubicación de distribución. Otro equipo físico, Windows 11 y traslado de la distribución final con ejecución no acreditados separadamente.
- Custodia: paquete congelado e integridad de extracción confirmados. Copia en servidor `PORTABLES/dreamweb-bigbox/`, fichero externo `.sha256`, verificación en destino y copia independiente no confirmados. No confundir empaquetado con custodia acreditada.

## 5. Cierre

Estado funcional: Funcional con emulación, sin ajustes específicos adicionales. Guía autónoma, sin software comercial. Los resultados se apoyan en capturas, salidas PowerShell y confirmaciones del operador. No se certifica fidelidad completa de originales ni conservación de partidas tras reinstalar. Restauración física fuera del alcance. Cierre técnico del juego; custodia y restauración funcional del ZIP final no acreditadas.
