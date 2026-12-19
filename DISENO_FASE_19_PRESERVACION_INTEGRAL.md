# PC Game Archive — F19.1 — Diseño de preservación integral

**Fecha:** 01/12/2026 · **Estado:** diseño aceptado por el usuario el 01/12/2026; F19.2 aceptada; F19.3 aceptada provisionalmente; F19.4 descartada; F19.5 aceptada; F19.6 en curso.

**Base:** ZIP del proyecto del 01/12/2026; F17 y F18 cerradas; estándar de preservación 2.0 (15/11/2026). F19 no sustituye los resultados históricos ni modifica aún los estándares vigentes.

## 1. Objetivo y alcance

Establecer un proceso común por edición física que conserve tanto el contenido adquirido como la capacidad de ejecutar el juego. La portabilidad será el objetivo por defecto, no una condición para reconocer una adquisición válida. Se mantiene la revisión de la documentación de preservación antes de probar compatibilidad. Se aplicará también a juegos nativos, motores compatibles y plataformas futuras, sin forzar emulación cuando no aporte valor. La catalogación ordinaria de una pieza no implica que se haya preservado o probado.

## 2. Modelo y responsabilidades

| Activo | Finalidad | Regla |
|---|---|---|
| Máster del soporte | Conservar adquisición y evidencia por soporte | Inmutable; SHA-256, logs, fidelidad y límites |
| Copia de trabajo | Montaje, instalación y experimentación | Verificada antes del uso; derivaciones registradas |
| MASTER de entorno base | Plataforma reutilizable sin juego específico | Inmutable, versionada, inventariada, restaurable |
| Portable de referencia por pieza | Juego instalado y entorno configurado | Derivado de los anteriores, congelado tras validar |
| Copia de ejecución | Juego efectivo y guardados | Mutable, regenerable; nunca modifica las referencias |

PCGA-MASTER-01 custodia las referencias y evidencias; PCGA-LAB-01 realiza pruebas sobre copias. Las ubicaciones reales y derechos de acceso se registran privadamente. El nombre MASTER de un entorno no implica fidelidad física a un soporte de videojuego.

## 3. Flujo operativo unificado

1. Identificar edición, ID de ficha, soportes y estado físico; abrir expediente con versión de estándar.
2. Caracterizar individualmente los soportes, elegir método, adquirir y conservar logs, tamaños y SHA-256. Una lectura suficiente según estándar 2.0; repetir ante anomalía justificada.
3. Constituir referencia local inmutable, distinguir integridad, fidelidad y funcionalidad, revisar documentación original sobre copia verificada y preparar ambos documentos de preservación. Depositar el máster completo y verificar integridad en destino como último hito, acreditar el cierre antes de iniciar compatibilidad.
4. Confirmar copia de trabajo verificada; identificar plataforma según archivos y evidencia. Seleccionar entorno portable propio y versión o motor portable justificado; no instalar directamente en el anfitrión.
5. Clonar entorno base; instalar y configurar desde las copias verificadas. Introducir cambios de uno en uno. Registrar procedencia y versión de componentes, medios necesarios y diferencias respecto a la base.
6. Validar instalación, arranque, juego representativo, vídeo, sonido/música, controles, guardado/carga y cambios de soporte cuando proceda. Aplicar matriz vigente sin atribuir pruebas no realizadas.
7. Preparar punto de entrada único, rutas relativas, instrucciones, inventario de archivos y dependencias. Comprobar ejecución sin acceder a rutas de origen ni al máster.
8. Validar portabilidad trasladando a otro directorio (preferiblemente con espacios), ejecutar desde un directorio de trabajo distinto, comprobar guardados y medios; probar otro anfitrión compatible si está disponible y declarar alcance real.
9. Congelar referencia portable limpia, generar paquete o inventario de archivos, verificar su integridad y restauración en ubicación independiente. Custodiar y registrar copias de seguridad; jugar exclusivamente desde derivados.
10. Completar guía pública, expediente interno, relaciones en documentacion.json y novedades cuando proceda; regenerar y verificar web/sitemap. No publicar los paquetes protegidos.

Si falla una etapa se conserva lo obtenido y se registra el punto de reanudación. Si una prueba indica fallo de adquisición, reabrir ese expediente sin sobrescribir la referencia previa.

## 4. Catálogo de entornos base

Inventario operativo vigente: `entornos_base/catalogo.json` y `entornos_base/README.md` (F19.3).

| ID propuesto o existente | Tecnología | Evidencia actual | Pendiente |
|---|---|---|---|
| PCGA-DOS | DOSBox Staging 0.83.0 (7b400) | MASTER 1.0.0 restaurado y custodiado el 02/12/2026 | Audio efectivo y otros anfitriones pendientes |
| PCGA-WIN31 | Windows 3.1 ES / DOSBox Staging 0.83.0 (7b400) | MASTER 1.0.0 restaurado y custodiado el 03/12/2026; S3, WAV y MIDI validados | CD-DA y otros anfitriones pendientes |
| PCGA-WIN95 (existente) | Windows 95 OSR 2.5 / DOSBox-X 2026.10.01 | MASTER 1.0.0 congelado y restaurado según registro 29/11 | Derivación portable de juego, otros anfitriones y pruebas pendientes de la guía |

No introducir por defecto QuickTime, DirectX u otros componentes por comodidad: conservar el perfil base real y registrar dependencias específicas. DOS, Win31 y Win95 1.0.0 acreditados documentalmente; no asignar versiones sin evidencia. Cada base tiene identificador, versión, perfil, inventario, manifiesto, requisitos de anfitrión, licencia/procedencia, matriz de pruebas y limitaciones. Los perfiles de hardware y software deben quedar fijados. Cambios incompatibles incrementan versión mayor, capacidades compatibles menor y correcciones parche; las versiones publicadas internamente no se sobrescriben. Una nueva base no obliga a reconstruir portables anteriores.

## 5. Contrato lógico del portable

```text
<ID-ficha>-<slug>/
  JUGAR.bat                 # punto de entrada lógico; equivalente si procede
  README.md                 # requisitos, uso, limitaciones, guardados
  SHA256SUMS.txt            # opcional para carpeta sin empaquetar
  emulador/                 # runtime completo, si corresponde
  configuracion/            # perfiles efectivos
  discos/                   # discos virtuales, si corresponde
  medios/                   # imágenes de trabajo necesarias
  juego/                    # instalación, si no reside en disco virtual
  documentacion/            # evidencia e instrucciones internas
```

La disposición es lógica y adaptable: DOSBox Staging puede exigir drives/c y recursos junto al ejecutable; DOSBox-X conserva su organización validada. No duplicar discos ni mover componentes solo para satisfacer un esquema. Guardados pueden residir dentro de un disco virtual mutable; documentar ubicación y recuperación. Los BAT deberán resolver su ubicación propia, citar rutas y propagar errores; no modificar configuración global del anfitrión ni requerir elevación sin justificación. No descargar componentes durante el arranque normal. Mantener invitados obsoletos aislados de Internet; revisar licencias y seguridad de componentes. Una dependencia externa necesaria impide declarar el paquete autocontenido, pero no necesariamente funcional.

## 6. Manifiestos, integridad y almacenamiento

Registrar la trazabilidad en los registros Markdown existentes: pieza, versión, fecha, base, runtime, medios, cambios, pruebas y límites. No exigir esquema JSON por portable ni herramientas propias. Conservar preferentemente un ZIP o RAR cerrado, calcular su SHA-256 externo y contrastarlo antes de extraer; comprobar extracción sin errores y arranque restaurado. Si se conserva una carpeta sin paquete, inventariar y calcular hashes de sus archivos con herramientas habituales. Los hashes de copias de ejecución pueden cambiar al jugar; no compararlas como referencias congeladas.

El servidor PCGA-MASTER-01 conserva exclusivamente tres clases de activos definitivos: `MASTERS/` (por slug de edición, con logs de adquisición asociados), `ENTORNOS_BASE/` (DOS, WIN31, WIN95, etc.) y `PORTABLES/` (por slug de edición). No crear `TRABAJO/` ni `EVIDENCIAS/` como directorios independientes del servidor; trabajar sobre copias locales y conservar los registros en el proyecto. Cada entorno base tendrá los siete subdirectorios obligatorios `configuracion`, `discos`, `drivers`, `emulador`, `evidencias`, `herramientas`, `medios`, aunque estén vacíos; conservarlos al comprimir. Mantener `Arrancar.bat` cuando corresponda, `MANIFEST-SHA256.csv` interno y, para el paquete comprimido, su fichero externo `.sha256` junto al archivo. Respetar los nombres históricos de referencias existentes. Esta estructura obligatoria corresponde a las bases, no impone reorganizar los componentes internos de los emuladores ni todos los portables de juego. Vincular con EV-01 (copias independientes, integridad periódica y restauraciones) y EV-06 (bases reutilizables). No usar enlaces físicos a referencias inmutables para archivos que se modificarán. Evaluar coste de duplicación antes de automatizar deduplicación; priorizar restauración independiente y evitar dependencias de versiones no fijadas.

## 7. Estados independientes y cierre

Conservar estados de adquisición del estándar 2.0 sin reinterpretarlos. Registrar funcionalidad según plantilla vigente; añadir dimensión portable propuesta: pendiente, en preparación, validado en mismo anfitrión, validado en otro anfitrión compatible, con limitaciones, no viable, no aplicable. La dimensión de alcance del traslado y las limitaciones concretas se registrarán explícitamente incluso cuando se use un estado resumido. Custodia: pendiente, referencia congelada, restauración comprobada, copias confirmadas (registrar por separado hechos y fechas). No deducir fidelidad física del funcionamiento ni compatibilidad universal de un arranque.

Cierre integral: adquisición documentada con límites, funcionalidad evaluada conforme a matriz, portable validado o excepción justificada, referencia final e integridad verificadas, restauración comprobada, documentación enlazada y custodia acreditada. Un expediente puede cerrar preservación y dejar portabilidad pendiente sin falsear resultados. Trabajos históricos mantienen sus estándares y no se recatalogan automáticamente; migrar por oportunidad o riesgo. No declarar cierre integral si faltan pruebas esenciales o custodia; las excepciones documentadas conservan su propio estado.

## 8. Arquitectura documental y publicación

Mantener ficha como nodo y documentacion.json como fuente de relaciones. Reutilizar categorías preservación, guías y técnica; no crear duplicaciones ni enlaces a paquetes privados. No modificar juegos.json, schema, SEO ni generador en F19.1. Evaluar después si el resumen público necesita reflejar portabilidad; solo datos contrastados. No distribuir juegos, imágenes, Windows, claves ni dependencias comerciales sin derechos. Publicar recetas, configuraciones permitidas y resultados, no ubicaciones internas o secretos.

## 9. Plan de entregas y aceptación

| Subfase | Entregables y puerta de aceptación |
|---|---|
| F19.1 Diseño | Este documento y backlog; revisión del usuario |
| F19.2 Estándares | Actualizar de forma coordinada estándar de preservación (propuesta 3.0 por cambio de cierre), compatibilidad y estándar portable; reconciliar discrepancias, versionado y estados; revisión antes de activar |
| F19.3 Bases | Inventario DOS, Win31 y Win95, referencias reales, hashes, pruebas de restauración y limitaciones; no reconstruir sin necesidad |
| F19.4 Contrato y herramientas | Descartada por complejidad innecesaria; no incorporar scripts ni dependencias propias |
| F19.5 Operación | Unificar prompts, plantillas y fichas de laboratorio; flujo paso a paso sin pedir información ya acreditada; probar consistencia documental |
| F19.6 Pilotos | Un juego DOS, uno Win31 y uno Win95; reutilizar casos anteriores cuando haya evidencias; verificar traslado, arranque, guardados y restauración; registrar límites |
| F19.7 Integración y cierre | Integrar estándares y guías, validar generación, navegación, SEO y sitemap; aceptación, ZIP completo y backlog; despliegue separado |

F19.1 y F19.2 aceptadas; F19.3 aceptada provisionalmente; F19.4 descartada; F19.5 aceptada. F19.6 en curso; F19.7 reorganización implementada, pendiente de aceptación final de F19.7.4. No certificar activos no inspeccionados ni modificar registros retrospectivamente.

## Decisión aprobada: simplicidad operativa

Máximo rigor documental, mínima complejidad operativa. Cinco etapas ordinarias; documentar una vez y referenciar, usar herramientas habituales y comandos puntuales, sin scripts propios obligatorios, evitar comprobaciones redundantes y utilizar bases validadas. No imponer emulación ni una disposición física única a los portables de juego; estructura común obligatoria de siete directorios para las bases. Mantener revisión de preservación antes de ejecución y estados independientes.

## Seguimiento F19.6 — 01/12/2026

Revisión documental de los casos existentes, sin nuevas pruebas físicas ni modificación de los registros históricos:

- DOS: `registros_compatibilidad/indiana-jones-and-the-fate-of-atlantis-bigbox-windows-10-portable.md`. Cinco IMA verificadas, instalación, juego, audio, guardado/carga, lanzador, reinstalación y traslado a otro equipo confirmados. Pendiente acreditar paquete final congelado, hash, restauración y custodia; base neutra pendiente de formalización.
- Win31: `registros_compatibilidad/lode-runner-the-legend-returns-bigbox-portable.md`. Instalación, audio digital y CD-DA, guardado/carga y traslado local confirmados; sin nuevo cotejo de hashes en la sesión portable. Pendiente acreditar integridad de la copia usada, paquete final congelado, hash, restauración y custodia; base neutra pendiente de formalización. Otro equipo no probado.
- Win95: `CAMBIOS_PCGA_WIN95_2026-11-29.md`. MASTER 1.0.0 conservado y restaurado según evidencia histórica; pendiente seleccionar una edición física y ejecutar el flujo integral sobre copia independiente.

Siguiente acción: seleccionar una pieza Win95. Reutilizar evidencias DOS/Win31, completar solo las comprobaciones necesarias y mantener F19.6 abierta hasta revisión de resultados. No se declaran nuevas verificaciones ni se introducen herramientas propias.


## Revisión operativa previa al piloto F19.6 (01/12/2026)

Se consolida el prompt maestro integral en su ruta existente y se reduce el prompt de inicio a la URL y una instrucción. Se mantienen los estándares 3.0/2.1, las dos plantillas, el inventario de herramientas y la exclusión de F19.4. Pendiente de validación por el usuario y del piloto real; no acredita nuevas pruebas.

## Seguimiento F19.6 — 02/12/2026

PCGA-DOS MASTER 1.0.0 formalizado, restaurado y custodiado según confirmaciones del operador. Ver `entornos_base/PCGA-DOS-MASTER-1.0.0.md`. Se aprueba la estructura de tres directorios de custodia y siete subdirectorios de bases. Siguiente acción: consolidar PCGA-WIN31; después continuar pilotos. F19.6 sigue abierta. Los pendientes históricos de portables de juego no se consideran resueltos por la base DOS.

## Seguimiento F19.6 — 03/12/2026

PCGA-WIN31 MASTER 1.0.0 formalizado, restaurado y custodiado según confirmaciones del operador. Ver `entornos_base/PCGA-WIN31-MASTER-1.0.0.md`. Las tres bases iniciales quedan formalizadas. F19.6 continúa abierta: no se acredita por ello la custodia de portables de juego ni el piloto Win95.

## F19.7 — Reorganización de la biblioteca documental (03/12/2026)

La portada se organiza en Videojuegos, Entornos de ejecución y Preservación y metodología. Se conservan las categorías internas, los índices, las URL, el buscador y las relaciones de `documentacion.json`. F19.7.1: portada validada; F19.7.2: índice por edición validado; F19.7.3: índices por plataforma y metodología validados por el operador; F19.7.4: validación técnica y aceptación final del operador completadas; F19.7 cerrada. F19.6 continúa abierta; no se certifican pilotos pendientes. Tras cada entrega se espera la validación del operador y la actualización de `pcgamearchive.zip` antes de iniciar la siguiente.

## Ampliación de bases — 03/12/2026

PCGA-WIN98SE MASTER 1.0.0 formalizado; ver `entornos_base/PCGA-WIN98SE-MASTER-1.0.0.md`. Cuatro bases disponibles; siguiente objetivo PCGA-WINXP, pendiente de selección de tecnología y pruebas. F19.6 permanece abierta para videojuegos reales.

## Seguimiento F19.6 — 08/12/2026

PCGA-WINXP MASTER 1.0.0 formalizado, extracción cotejada sin errores y custodia de RAR y SHA-256 externo confirmada por el operador; ver `entornos_base/PCGA-WINXP-MASTER-1.0.0.md`. Cinco bases disponibles. F19.6 permanece abierta para videojuegos reales; no se acredita el cotejo del RAR en servidor, el arranque específico tras extracción ni la portabilidad a otro anfitrión.
