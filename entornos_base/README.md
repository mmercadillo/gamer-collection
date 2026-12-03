# PC Game Archive — Catálogo operativo de entornos base

**F19.6 · 03/12/2026.** Inventario documental; no contiene binarios ni rutas privadas. `entornos_base/catalogo.json` es la fuente de verdad de identificadores, versiones, estado y referencias. Este documento explica su uso; no requiere una ficha adicional por juego.

## Selección rápida

| Plataforma observada | Base preferente | Criterio |
|---|---|---|
| DOS | PCGA-DOS | DOSBox Staging 0.83.0; ajustar ciclos, montaje y audio solo según el título. |
| Windows 3.1 | PCGA-WIN31 | MASTER 1.0.0, Windows 3.1 ES, S3, SB16; CD-DA según necesidad; QuickTime 2.1.2 opcional. |
| Windows 95 | PCGA-WIN95 | MASTER 1.0.0; S3, Voodoo, SB16, DirectX 8.0 (4.08.00.0400); no asumir soporte universal. |
| Windows 98 SE | PCGA-WIN98SE | MASTER 1.0.0, DOSBox-X 2026.10.01, DirectX 9.0c, S3, Voodoo 3.01.00 y SB16; Glide/OpenGL/CD-DA pendientes de prueba con juegos. |
| Otra plataforma o ejecución nativa | Sin base obligatoria | Elegir por evidencia del juego; registrar runtime o requisitos reales. |

## Uso habitual por juego

1. Identificar la plataforma a partir de la copia de trabajo verificada.
2. Consultar el catálogo y localizar la versión exacta en el almacenamiento privado. Si no está formalizada, utilizar una copia de trabajo conocida y registrar versión real del runtime y procedencia, sin declarar un MASTER inexistente.
3. Verificar el SHA-256 del paquete o inventario y hashes de la base antes de extraer o copiar a una carpeta independiente. Nunca arrancar la referencia ni usar enlaces físicos a ficheros mutables.
4. Instalar el juego; conservar únicamente cambios específicos, medios de ejecución necesarios y configuración efectiva. No introducir QuickTime u otras dependencias por rutina. No eliminar componentes del perfil Win95 hasta validar el derivado.
5. Probar, trasladar y congelar el portable según los estándares vigentes. Registrar ID y versión de base (o pendiente), referencia de adquisición y diferencias en el registro de ejecución existente.

## Estructura común y custodia

El servidor PCGA-MASTER-01 conserva exclusivamente tres clases de activos definitivos: `MASTERS/` (por slug de edición, con logs de adquisición asociados), `ENTORNOS_BASE/` (DOS, WIN31, WIN95, etc.) y `PORTABLES/` (por slug de edición). No crear `TRABAJO/` ni `EVIDENCIAS/` como directorios independientes del servidor; trabajar sobre copias locales y conservar los registros en el proyecto. Cada entorno base tendrá los siete subdirectorios obligatorios `configuracion`, `discos`, `drivers`, `emulador`, `evidencias`, `herramientas`, `medios`, aunque estén vacíos; conservarlos al comprimir. Mantener `Arrancar.bat` cuando corresponda, `MANIFEST-SHA256.csv` interno y, para el paquete comprimido, su fichero externo `.sha256` junto al archivo. Respetar los nombres históricos de referencias existentes. Esta estructura obligatoria corresponde a las bases, no impone reorganizar los componentes internos de los emuladores ni todos los portables de juego.

## Formalizar una base una sola vez

- Identificar la carpeta real, runtime/build, invitado, perfil, componentes y procedencia/licencias. Retirar juegos y datos personales de la copia candidata, no de referencias anteriores.
- Cerrar el emulador, comprobar arranque, controles y funciones base pertinentes, traslado a otra carpeta y ausencia de dependencias de rutas originales. Aislar invitados antiguos de Internet.
- Congelar como paquete ZIP/RAR y registrar su SHA-256 externo; verificarlo antes de restaurar en carpeta independiente, extraer sin errores y probar arranque. Si se conserva sin empaquetar, inventariar y cotejar hashes de archivos. Usar herramientas habituales, sin scripts propios. Registrar resultado, fecha, alcance y custodia. Asignar 1.0.0 solo al completar el proceso; preservar versiones anteriores.
- Actualizar el catálogo con las referencias a evidencias, sin duplicar manifiestos ni pruebas en cada expediente. Versionar cambios incompatibles como mayor, ampliaciones compatibles como menor y correcciones como parche.

## Evidencia y límites

- DOS: MASTER 1.0.0 formalizado el 02/12/2026; ver [registro técnico](PCGA-DOS-MASTER-1.0.0.md). Traslado local, restauración funcional y custodia confirmados. Kingmaker e Indiana Jones aportan precedentes de juegos concretos, no pruebas adicionales de esta base.
- Windows 3.1: la guía transversal documenta S3, SB16, WAV y CD-DA; QuickTime es ampliación opcional. La salida MIDI Win32 depende del anfitrión; no se ha validado en otros equipos. MASTER 1.0.0 formalizado el 03/12/2026; ver [registro técnico](PCGA-WIN31-MASTER-1.0.0.md). WAV, MIDI, traslado local, restauración y custodia confirmados; CD-DA pendiente en esta base.
- Windows 95: el registro del 29/11 acredita congelación, restauración y traslado local del MASTER. El archivo comprimido y el disco virtual no están en el ZIP de código; sus hashes son transcripciones documentales, no verificaciones nuevas. La plantilla reducida propuesta aún requiere prueba propia. No se presupone compatibilidad con juegos ni otros anfitriones.

- Windows 98 SE: ver [registro técnico](PCGA-WIN98SE-MASTER-1.0.0.md). Cotejo de manifiesto tras extracción, traslado local y custodia confirmados; arranque específico tras extracción pendiente de confirmación.

Los binarios, sistemas comerciales, claves y paquetes de juegos se conservan privadamente, sujetos a derechos y licencias. No añadirlos al repositorio público. La documentación transversal existente es la receta de construcción; no se vuelve a copiar aquí.
