# PC Game Archive — Catálogo operativo de entornos base

**F19.6 · 08/12/2026.** Inventario documental; no contiene binarios ni rutas privadas. `entornos_base/catalogo.json` es la fuente de verdad de identificadores, versiones, estado y referencias. Este documento explica su uso; no requiere una ficha adicional por juego.

## Selección rápida

| Plataforma observada | Base preferente | Criterio |
|---|---|---|
| DOS | PCGA-DOS | DOSBox Staging 0.83.0; ajustar ciclos, montaje y audio solo según el título. |
| Windows 3.1 | PCGA-WIN31 | MASTER 1.0.0, Windows 3.1 ES, S3, SB16; CD-DA según necesidad; QuickTime 2.1.2 opcional. |
| Windows 95 | PCGA-WIN95 | MASTER 1.0.0; S3, Voodoo, SB16, DirectX 8.0 (4.08.00.0400); no asumir soporte universal. |
| Windows 98 SE | PCGA-WIN98SE | MASTER 1.1.0 preferente como base neutra, DirectX 6.1a nativo; MASTER 1.0.0 alternativa con DirectX 9.0c. DOSBox-X 2026.10.01, S3, Voodoo 3.01.00 y SB16. |
| Windows 98 SE (alternativa de hardware emulado) | PCGA-WIN98SE-86BOX | MASTER 1.0.0, 86Box, S3 ViRGE/GX2 y Voodoo2; DirectDraw, Direct3D y Glide 2.x comprobados; Glide 3.x pendiente. |
| Windows XP | PCGA-WINXP | MASTER 1.0.0, QEMU-3dfx-arch 10.1.2-2, XP SP3 x86, QBochs y AC97; DirectDraw por software y DirectSound validados; sin aceleración 3D por hardware. |
| Otra plataforma o ejecución nativa | Sin base obligatoria | Elegir por evidencia del juego; registrar runtime o requisitos reales. |

## Uso habitual por juego

1. Identificar la plataforma a partir de la copia de trabajo verificada.
2. Consultar el catálogo y localizar la versión exacta en el almacenamiento privado. Si no está formalizada, utilizar una copia de trabajo conocida y registrar versión real del runtime y procedencia, sin declarar un MASTER inexistente.
3. Verificar el SHA-256 del paquete o inventario y hashes de la base antes de extraer o copiar a una carpeta independiente. Nunca arrancar la referencia ni usar enlaces físicos a ficheros mutables.
4. Instalar el juego; conservar únicamente cambios específicos, medios de ejecución necesarios y configuración efectiva. No introducir QuickTime u otras dependencias por rutina. No eliminar componentes del perfil Win95 hasta validar el derivado.
5. Probar, trasladar y congelar el portable según los estándares vigentes. Registrar ID y versión de base (o pendiente), referencia de adquisición y diferencias en el registro de ejecución existente.

## Estructura común y custodia

El servidor PCGA-MASTER-01 conserva exclusivamente tres clases de activos definitivos: `MASTERS/` (por slug de edición, con logs de adquisición asociados), `ENTORNOS_BASE/` (DOS, WIN31, WIN95, etc.) y `PORTABLES/` (por slug de edición). No crear `TRABAJO/` ni `EVIDENCIAS/` como directorios independientes del servidor; trabajar sobre copias locales y conservar los registros en el proyecto. Cada entorno base tendrá los siete subdirectorios obligatorios `configuracion`, `discos`, `drivers`, `emulador`, `evidencias`, `herramientas`, `medios`, aunque estén vacíos; conservarlos al comprimir. Mantener `Arrancar.bat` cuando corresponda, `MANIFEST-SHA256.csv` interno según el procedimiento de cada base y, para el paquete comprimido, su fichero externo `.sha256` junto al archivo. Excepción documentada: PCGA-WIN98SE v1.1.0 se formalizó con SHA-256 externo del RAR, sin generar un manifiesto interno nuevo. Respetar los nombres históricos de referencias existentes. Esta estructura corresponde a las bases congeladas. Los nuevos derivados aplican la arquitectura de distribución 2.2 descrita en el estándar de guías; no se modifican retrospectivamente las bases ni los portables históricos.

## Formalizar una base una sola vez

- Identificar la carpeta real, runtime/build, invitado, perfil, componentes y procedencia/licencias. Retirar juegos y datos personales de la copia candidata, no de referencias anteriores.
- Cerrar el emulador, comprobar arranque, controles y funciones base pertinentes, traslado a otra carpeta y ausencia de dependencias de rutas originales. Aislar invitados antiguos de Internet.
- Congelar como paquete ZIP/RAR y registrar su SHA-256 externo; verificarlo antes de restaurar en carpeta independiente, extraer sin errores y probar arranque. Si se conserva sin empaquetar, inventariar y cotejar hashes de archivos. Usar herramientas habituales, sin scripts propios. Registrar resultado, fecha, alcance y custodia. Asignar 1.0.0 solo al completar el proceso; preservar versiones anteriores.
- Actualizar el catálogo con las referencias a evidencias, sin duplicar manifiestos ni pruebas en cada expediente. Versionar cambios incompatibles como mayor, ampliaciones compatibles como menor y correcciones como parche.

## Evidencia y límites

- DOS: MASTER 1.0.0 formalizado el 02/12/2026; ver [registro técnico](PCGA-DOS-MASTER-1.0.0.md). Traslado local, restauración funcional y custodia confirmados. Kingmaker e Indiana Jones aportan precedentes de juegos concretos, no pruebas adicionales de esta base.
- Windows 3.1: la guía transversal documenta S3, SB16, WAV y CD-DA; QuickTime es ampliación opcional. La salida MIDI Win32 depende del anfitrión; no se ha validado en otros equipos. MASTER 1.0.0 formalizado el 03/12/2026; ver [registro técnico](PCGA-WIN31-MASTER-1.0.0.md). WAV, MIDI, traslado local, restauración y custodia confirmados; CD-DA pendiente en esta base.
- Windows 95: el registro del 29/11 acredita congelación, restauración y traslado local del MASTER. El archivo comprimido y el disco virtual no están en el ZIP de código; sus hashes son transcripciones documentales, no verificaciones nuevas. La plantilla reducida propuesta aún requiere prueba propia. No se presupone compatibilidad con juegos ni otros anfitriones.

- Windows 98 SE v1.1.0: ver [registro técnico](PCGA-WIN98SE-MASTER-1.1.0.md). DirectX nativo y cuatro pruebas multimedia confirmadas; SHA-256 en servidor coincidente. Actualizar DirectX solo en derivados. Restauración específica pendiente.

- Windows 98 SE v1.0.0 (alternativa histórica): ver [registro técnico](PCGA-WIN98SE-MASTER-1.0.0.md). Cotejo de manifiesto tras extracción, traslado local y custodia confirmados; arranque específico tras extracción pendiente de confirmación.

- Windows XP: ver [registro técnico](PCGA-WINXP-MASTER-1.0.0.md). Cotejo íntegro tras extracción, ambos lanzadores en copia trasladada y custodia de RAR y SHA-256 externo confirmados. Pendientes: cotejo de hash en servidor, arranque específico tras extracción, otro anfitrión y juegos concretos.

Los binarios, sistemas comerciales, claves y paquetes de juegos se conservan privadamente, sujetos a derechos y licencias. No añadirlos al repositorio público. La documentación transversal existente es la receta de construcción; no se vuelve a copiar aquí.

## Distribución de nuevos derivados (07/12/2026)

### Arquitectura de distribución orientada al usuario (2.2)

Para nuevos portables de juego, usar por defecto una raíz con el slug de la edición y solo tres entradas visibles: `Arrancar.bat`, `sistema/` y `medios/`. Dentro de `sistema` conservar configuración, discos/instalación, drivers, emulador, evidencias y herramientas según proceda; dentro de `medios` las copias de instalación y su manifiesto. Mantener el manifiesto global `sistema/MANIFEST-SHA256.csv` con rutas relativas a la raíz del paquete, excluyendo el propio CSV. Si no existen medios, conservar la carpeta vacía cuando el compresor lo permita. Las bases maestras congeladas y los portables históricos no se reorganizan retroactivamente; conservar la estructura interna exigida por cada motor y documentar excepciones.

El lanzador resuelve su directorio con `%~dp0` y establece `sistema` como directorio de trabajo (en DOSBox, `cd /d "%~dp0sistema"`); el acceso a medios hermanos se resuelve con `..\medios`. Separar configuración de juego e instalación cuando corresponda; menú Jugar / Instalar o reinstalar / Salir, advertencia y confirmación antes de sobrescribir datos. El usuario no debe entrar en carpetas técnicas. Usar copias de trabajo de medios y protección de escritura cuando el método lo permita. El patrón se validó con DreamWeb (DOSBox Staging 0.83.0); su aplicación a otros motores requiere comprobar las rutas y funciones afectadas.

Antes de congelar, cerrar el runtime, validar arranque desde raíz y acceso a medios, reinstalar en copia desechable si procede, comprobar traslado y cotejar tras extracción todos los tamaños y hashes (y recuento incluido el manifiesto). Registrar el SHA-256 externo y comprobarlo en destino; verificar arranque del paquete extraído y custodia por separado. Mantener copias mutables para jugar. No publicar software comercial ni claves sin autorización.

- Windows 98 SE / 86Box: [registro técnico](PCGA-WIN98SE-86BOX-MASTER-1.0.0.md). Máster congelado el 15/12/2026, hash en servidor coincidente; restauración arrancada pendiente.


## Alternativas VirtualBox (20/12/2026)

Cuatro perfiles complementarios están registrados en el catálogo, con los límites de custodia y restauración específicos de cada uno: PCGA-VBOX-WIN95-OSR2, PCGA-VBOX-WIN98SE, PCGA-VBOX-WIN98SE-3D y PCGA-VBOX-WINXP-SP3. Consulta [registro](PCGA-VBOX-PERFILES-1.0.0.md). No sustituyen a los entornos anteriores. VirtualBox requiere instalación en el anfitrión; la unidad de conservación de estos perfiles es OVA más SHA-256 externo y documentación de configuración, no un lanzador portable ni el patrón RAR de otros motores. Importar siempre una copia, revisar parámetros y validar arranque. La exportación de XP y el hash completo de Win98 3D quedan pendientes de acreditación.
