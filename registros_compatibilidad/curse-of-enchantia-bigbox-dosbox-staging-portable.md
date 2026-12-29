# Registro interno de compatibilidad — Curse of Enchantia (Big Box)

## 1. Punto de partida

- Ficha #000006, [edición](https://www.pcgamearchive.org/juegos/curse-of-enchantia-bigbox/), Big Box española, MS-DOS, Core Design / Proein Soft Line según catálogo; cuatro disquetes de 3,5 pulgadas. Pruebas y comprobación de custodia: 29/12/2026, operador del laboratorio PCGA.
- [Expediente de preservación](../registros_preservacion/curse-of-enchantia-bigbox.md): tres adquisiciones propias verificadas, disco 02 original parcial (cuatro sectores no recuperados). Referencia externa 02 contrastada en los sectores legibles del original, con sólo diez bytes de metadatos distintos, aceptada como medio de ejecución. Conjunto consolidado de cuatro IMA custodiado con siete SHA-256 coincidentes en destino; fase de preservación cerrada antes de iniciar la instalación.
- Copia de trabajo: cuatro IMA en medios/, 1.474.560 bytes cada una, hashes coincidentes con el máster antes de instalar (01, 03 y 04 propias, 02 de referencia externa). Los cuatro hashes volvieron a coincidir al generar el manifiesto final; no se modificó el máster.
- Anfitrión: Windows 10 Pro 22H2 x64, compilación 19045 (Get-ComputerInfo: WindowsVersion 2009, OsBuildNumber 19045, 64 bits, sesión del 29/12/2026). Perfil PCGA-LAB-01; revisión acumulativa, hardware exacto, driver de vídeo y segundo anfitrión no comprobados en esta sesión.
- Base [PCGA-DOS-MASTER v1.0.0](../entornos_base/PCGA-DOS-MASTER-1.0.0.md), DOSBox Staging 0.83.0 (build de referencia 7b400), DOS 5.00 de referencia. Paquete original PCGA_DOS_MASTER_v1.0.0.rar SHA-256 5B5D6E6E2DFC449EFCE49F6D2A49C0073D70503B027E14C84CA02D639F7B1906, cotejado antes de extraer. Manifiesto de base: 870 archivos verificados, 0 errores. Primera comprobación errónea por usar columna Ruta en vez de Fichero; corregido el script, comprobación satisfactoria sin repetir extracción. Entorno portable propio, no instalación en el anfitrión.

## 2. Procedimiento reproducible

Directorio independiente por slug, componentes de la base en sistema/, medios IMA en medios/ a nivel de raíz. Se copiaron los archivos de configuración de la base, manteniendo el original dosbox.conf para el arranque final y creando instalacion.conf aparte. Se usó el bloque autoexec de instalación que figura en la guía pública: C: sobre sistema/discos y A: con las cuatro IMA en orden, mediante imgmount -t floppy. El instalador original se inició en A: tras verificar INSTALL.EXE y CURSE.1; se aceptó la ruta C:\CURSE ([captura](../documentacion/guias/curse-of-enchantia-bigbox-dosbox-staging-portable/img/01-ruta-instalacion.webp)). El operador confirmó instalación completa desde los cuatro disquetes sin incidencias, incluido el 02 externo. Se indicó Ctrl+F4 para cambios de disco; no se conserva una transcripción de cada cambio.

SETUP.EXE mostró opciones independientes de música, efectos y control ([captura](../documentacion/guias/curse-of-enchantia-bigbox-dosbox-staging-portable/img/02-configuracion-sonido.webp), antes de seleccionar). Se indicó seleccionar Adlib / Soundblaster para música, Soundblaster para efectos, Mouse para control y mantener Detail toggle activo; salir con Exit Config. El operador confirmó que todo transcurrió sin problemas y que música, sonido, gráficos y ratón funcionaban. No se acredita la selección final mediante captura independiente ni se probaron otras opciones de audio.

Configuración efectiva de partida según base verificada: SVGA S3, 16 MB RAM emulada, salida OpenGL, CPU auto (3000 ciclos reales/60000 protegidos), SB16 A220 IRQ 7 DMA 1 HDMA 5, OPL auto, DOS 5.00, teclado es y controlador DOS de ratón integrado. La pantalla del instalador muestra 3000 cycles/ms. No se comunicaron ajustes de estos parámetros, parches ni dependencias adicionales. No se comprobó MIDI externo ni autenticidad audiovisual comparativa.

Primer arranque C:, CD \CURSE, CURSE.EXE, sin ajustes adicionales. Se comprobó jugabilidad representativa, guardado y carga. Se cambió sólo [autoexec] de dosbox.conf para montaje de C:, CD \CURSE, CURSE.EXE y exit; sin imgmount A: en el arranque ordinario. La configuración de instalación permanece separada. Se trasladó Arrancar.bat a la raíz del portátil y se modificó su directorio de trabajo a %~dp0sistema, conforme al [lanzador textual](../recursos/compatibilidad/curse-of-enchantia-bigbox/Arrancar.bat) y la [guía reproducible](../documentacion/fuentes/guia-curse-of-enchantia-bigbox-dosbox-staging-portable.md). Arranque directo confirmado sin necesidad de montar los disquetes. No se exigió reinstalar desde el RAR congelado; cualquier reinstalación debe realizarse sobre una copia separada, con respaldo de las partidas.

## 3. Validación funcional (29/12/2026)

| Subsistema | Estado | Evidencia / alcance |
| --- | --- | --- |
| Instalación original | Correcto | Cuatro disquetes; sin errores, incluido 02 de referencia |
| Arranque y menús | Correcto | Confirmación del operador; arranque directo posterior |
| Introducción y gráficos 2D | Correcto | Prueba del operador sin incidencias |
| Música y efectos sonoros | Correcto | Confirmación global del operador; sin comparación audiovisual exhaustiva |
| Ratón | Correcto | Control mediante ratón; prueba de jugabilidad |
| Teclado / joystick | No probado | Sin validación específica como control del juego |
| Inicio de partida y juego representativo | Correcto | Operador jugó satisfactoriamente |
| Guardado | Correcto | Confirmación de las pruebas solicitadas |
| Carga | Correcto | Confirmada de forma explícita también en la copia trasladada |
| Cambios de medio durante instalación | Correcto | Instalación de cuatro soportes sin incidencias; no se registró cada solicitud |
| Cierre y segundo arranque | Correcto | Confirmaciones de cierre de las pruebas y arranque de copia restaurada |
| Traslado a otra ubicación | Correcto | Mismo anfitrión; jugabilidad y carga confirmadas |
| 3D / multijugador | No aplicable | Fuera del alcance |
| Campaña completa, otro anfitrión, MIDI externo, joystick | No probado | Sin evidencia específica |

## 4. Portable, restauración y custodia

- Estado: validado_mismo_anfitrion, arranque directo autónomo respecto a los disquetes durante la partida. Estructura oficial de raíz: Arrancar.bat, sistema/, medios/. La instalación conserva los cuatro medios propios/de referencia y su SHA256SUMS.txt; en el arranque de juego no se montan. No se acredita prueba sin acceso físico al directorio original ni ejecución desde CWD externo distinto; la prueba en otra ubicación sí fue confirmada. Rutas relativas y lanzador resuelven su propia ubicación.
- Copia destinada a congelación: emulador cerrado; 1.072 archivos en sistema/MANIFEST-SHA256.csv, incluido el manifiesto de medios pero excluido el CSV global, columnas Fichero/Bytes/SHA256 relativas a la raíz. Los 4/4 hashes de medios coinciden con la preservación después de instalar. No se acredita eliminación de partidas de prueba ni ruta exacta de archivo de guardado; respaldar sistema/discos/CURSE con DOSBox cerrado.
- Referencia v1.0.0: CURSE_OF_ENCHANTIA_BIGBOX_PCGAMEARCHIVE_v1.0.0.rar, 48.567.023 bytes. Criterio de empaquetado indicado: RAR5, máxima compresión, sólido, registro de recuperación 3 %, operador confirmó creación. SHA-256 90BB5B4EDF1385EB432D60AD7F9BBC59D79C8CCF74F3669EE592C06702ACBBFF; fichero externo CURSE_OF_ENCHANTIA_BIGBOX_PCGAMEARCHIVE_v1.0.0.sha256 creado desde PowerShell.
- Restauración: extracción independiente del RAR, 1.073 archivos esperados, 1.073 encontrados, 1.072 cotejados por tamaño y SHA-256, 0 errores; arranque y funcionamiento del juego extraído confirmados por operador.
- Custodia: el operador confirmó depósito de RAR y fichero externo en PCGA-MASTER-01 el 29/12/2026. La salida PowerShell en destino muestra el RAR directamente en PORTABLES/ (no se acredita subdirectorio por slug): 48.567.023 bytes, SHA-256 90BB5B4EDF1385EB432D60AD7F9BBC59D79C8CCF74F3669EE592C06702ACBBFF, Integridad: True. Ubicación registrada según evidencia, sin publicar rutas privadas. El fichero externo no se cotejó por separado tras el traslado; no se acreditan copias de seguridad independientes.
- La referencia congelada no se modifica; utilizar copias mutables. No se publica el RAR, las imágenes de disquetes ni binarios comerciales.

## 5. Cierre

Estado funcional: funcional con DOSBox Staging y arranque directo. Compatibilidad, portabilidad en el mismo anfitrión, restauración e integridad en servidor acreditadas. Preservación propia 02 parcial y pendiente de recuperación; copia independiente y otros anfitriones no acreditados. No se certifica fidelidad física ni audiovisual completa. Registro y guía preparados y relacionados con la ficha; despliegue no confirmado.
