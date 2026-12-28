# Registro interno de compatibilidad — Sam & Max Hit the Road (Big Box)

## 1. Punto de partida

- Ficha 000005, `juegos/sam-max-hit-the-road-bigbox/`; edición española Big Box de LucasArts distribuida por Erbe Software, referencia 3PC1375, siete disquetes HD de 3,5 pulgadas. Pruebas y cierre de custodia el 28/12/2026, operador del laboratorio PCGA.
- Expediente [de preservación](../registros_preservacion/sam-max-hit-the-road-bigbox.md): adquisición propia el 25/12/2026, 7 IMA de 1.474.560 bytes (10.321.920 bytes totales), hashes y copia de trabajo cotejados 7/7. El operador confirmó el depósito del máster y la verificación en PCGA-MASTER-01 el 28/12/2026. La preservación del soporte original y el portable se mantienen como activos separados.
- PCGA-LAB-01: Microsoft Windows 10 Pro 22H2 x64, compilación 19045, confirmado por el operador el 28/12/2026 (DisplayVersion 22H2 comprobado mediante PowerShell). Hardware exacto y segundo anfitrión no acreditados.
- Base `PCGA_DOS_MASTER_v1.0.0.rar`, confirmada por el operador; referencia [PCGA-DOS-MASTER v1.0.0](../entornos_base/PCGA-DOS-MASTER-1.0.0.md), SHA-256 de referencia `5B5D6E6E2DFC449EFCE49F6D2A49C0073D70503B027E14C84CA02D639F7B1906`. No consta una nueva salida de cotejo del archivo de base en esta sesión. DOSBox Staging 0.83.0, DOS emulado 5.0. Ejecución exclusivamente en copia portable, no instalación en anfitrión.

## 2. Procedimiento reproducible

Montaje de C: sobre `sistema/discos` y de las siete imágenes `SAMNMAX_DISCO_01.IMA` a `SAMNMAX_DISCO_07.IMA` de `medios/` en A:, en orden, mediante `imgmount ... -t floppy`. El disco 1 contiene el instalador original `INSTALL.EXE`. Instalación finalizada en `C:\SAMNMAX`, ejecutable original `SAMNMAX.EXE` confirmado. No consta una transcripción de todas las pantallas ni la selección concreta del menú de sonido del instalador. La configuración DOSBox y el resultado funcional sí están acreditados.

Configuración efectiva de la copia extraída: OpenGL, pantalla completa estándar, SVGA S3, 16 MB RAM emulada, shader crt-auto, relación de aspecto automática, CPU auto (3000 ciclos reales/60000 protegidos), SB16 A220 IRQ 7 DMA 1 HDMA 5, OPL auto, filtro moderno, mezclador 48 kHz, MIDI port, XMS/EMS/UMB activos, DOS 5.0, teclado es y controlador DOS de ratón integrado. No se acreditaron dispositivos MIDI externos ni ajustes adicionales específicos del juego.

Se trasladó `Arrancar.bat` de `sistema/` a la raíz, ajustando la ruta de trabajo a `%~dp0sistema` sin modificar el directorio de trabajo efectivo de DOSBox. En `[autoexec]` se sustituyó el final `a:` y `cls` por la selección de C:, el directorio SAMNMAX, `cls`, `SAMNMAX.EXE` y `exit`. Se conservó el montaje de los siete disquetes de trabajo y se comprobó arranque automático, sin menú ni comandos manuales. Las imágenes se montan sin parámetro `-ro` en la configuración efectiva; no usar másteres ni originales en ese montaje.

Guía y lanzador textual: [guía reproducible](../documentacion/fuentes/guia-sam-max-hit-the-road-bigbox-dosbox-staging-portable.md), [Arrancar.bat](../recursos/compatibilidad/sam-max-hit-the-road-bigbox/Arrancar.bat). No se distribuye software comercial. La guía describe cómo aislar el arranque de instalación del de juego en una copia propia; no consta una segunda reinstalación desde la distribución congelada ni la presencia efectiva de un fichero de instalación separado en el RAR.

## 3. Validación funcional (28/12/2026)

| Subsistema | Estado | Evidencia |
|---|---|---|
| Instalación original | Correcto | Ejecutable instalado confirmado; arranque y juego funcionales |
| Arranque e introducción | Correcto | Confirmación del operador |
| Audio | Correcto | Reproducción de audio confirmada; música y efectos no cotejados exhaustivamente |
| Voces en la introducción | Correcto | Voces audibles en la introducción grabada, según operador |
| Diálogos durante la aventura | Correcto | Conversaciones mediante texto, sin voces en el tramo de juego comprobado; característica original de la edición en disquetes, no incidencia |
| Jugabilidad y controles | Correcto | Prueba representativa confirmada, sin incidencias notificadas |
| Guardado y recuperación de partida | Correcto | Confirmación global de las pruebas solicitadas; no se registró nombre de archivo |
| Lanzador directo y cierre | Correcto | Arranque automático y prueba de traslado confirmados |
| Traslado | Correcto | Ejecución satisfactoria desde otro directorio del mismo anfitrión |
| Restauración del RAR | Correcto | Extracción, cotejo de 899 archivos y funcionamiento confirmados |
| Reinstalación desde la referencia congelada | No probado | Evitar sobrescribir partidas o archivos instalados |
| Otros anfitriones, campaña completa, gamepad/joystick, MIDI externo | No probado | Sin evidencia específica |
| 3D / multijugador | No aplicable | Fuera del alcance |

**Ampliación de evidencia audiovisual (28/12/2026).** Después de grabar la introducción, el operador confirmó que esta tiene voces y que los diálogos durante la aventura se muestran mediante texto. La distinción coincide con la comparación de versiones en [MobyGames (Katakis, 19/10/2004)](https://www.mobygames.com/game/745/sam-max-hit-the-road/user-review/2681528/) y [Retro Archives](https://retroarchives.fr/sam-max-hit-the-road/), consultadas el 28/12/2026: el CD-ROM incorpora doblaje durante la aventura, a diferencia de la versión en disquetes. No se realizó una prueba del CD-ROM; no se atribuye la ausencia de voces en la partida a un fallo de emulación y no se modifica el portable v1.0.0 ni su SHA-256.

## 4. Portable, restauración y custodia

- Estado: `validado_mismo_anfitrion`. Distribución autocontenida para la edición probada; raíz `sam-max-hit-the-road-bigbox/`, `Arrancar.bat`, `sistema/` y `medios/`. Configuraciones y datos instalados bajo sistema. No se verificó independientemente el aislamiento físico del directorio original ni se probó otro ordenador.
- Referencia v1.0.0: `SAM_MAX_HIT_THE_ROAD_BIGBOX_PCGAMEARCHIVE_v1.0.0.rar`, 55.449.904 bytes; RAR5, máxima compresión, sólido y recuperación 3 % según criterio de empaquetado indicado al operador.
- SHA-256 `16FD7FD0168DA86FAF17B2BF72C6A10410704823AB3885E8FC394C338CBDD8BF`. Fichero externo `SAM_MAX_HIT_THE_ROAD_BIGBOX_PCGAMEARCHIVE_v1.0.0.sha256`, con hash y nombre del RAR.
- `sistema/MANIFEST-SHA256.csv`: 899 entradas, rutas relativas a la raíz, tamaños y SHA-256; excluye el propio manifiesto. Extracción en otra ubicación: 900 archivos esperados, 900 encontrados, 899 cotejados por tamaño y hash, 0 errores. Arranque y funcionamiento del portable extraído confirmados por operador.
- RAR y fichero externo almacenados en PCGA-MASTER-01, `PORTABLES/sam-max-hit-the-road-bigbox/`. Cotejo SHA-256 en destino: tamaño coincidente y `Integridad : True`, el 28/12/2026. No consta nueva comparación independiente del hash de cada IMA del portable contra el máster tras las pruebas; el manifiesto acredita la restauración del paquete, no sustituye al manifiesto de adquisición. No se acreditó un cotejo separado del contenido del fichero externo ni copias de seguridad independientes de los activos.
- La referencia congelada no se modifica; para jugar, utilizar una copia mutable. No se publican el RAR, las imágenes IMA ni binarios comerciales.

## 5. Cierre

Estado funcional: funcional con emulación y arranque directo. Compatibilidad, portabilidad en el mismo anfitrión, restauración funcional e integridad en servidor acreditadas por las confirmaciones y salidas PowerShell del operador. No se han certificado otros equipos, fidelidad audiovisual exhaustiva ni una copia de seguridad independiente. Guía y enlaces incorporados al proyecto; despliegue público pendiente de confirmación por el operador.
