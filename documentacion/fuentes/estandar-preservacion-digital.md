**Versión vigente:** 3.4  
**Fecha de entrada en vigor:** 19/12/2026

## Propósito

Este estándar define cómo debe abordar PC Game Archive la preservación digital de una pieza física. Su finalidad es obtener una representación verificable del soporte original y conservar evidencia suficiente para comprender, repetir y auditar el proceso en el futuro.

> La preservación no comienza eligiendo un formato de imagen. Comienza caracterizando la pieza y el soporte físico concreto.

## Principios obligatorios

- **La metodología es común; la evidencia es específica de cada pieza.** Dos ediciones del mismo juego pueden requerir tratamientos distintos.
- **Preservación y ejecución son etapas de un proceso integral, con activos y estados independientes.** El máster se crea para conservar el soporte; la copia de trabajo se utiliza para instalar, probar o adaptar el juego.
- **El máster de preservación no se modifica.** Parches, wrappers, conversiones o pruebas se realizan sobre derivados.
- **No se presupone que una ISO sea suficiente.** El resultado de la adquisición puede necesitar varios ficheros, descriptores, subcanales, datos de posición, logs u otra información auxiliar.
- **Las protecciones y características especiales forman parte de la caracterización técnica.** Deben documentarse porque pueden condicionar la lectura, la verificación y la futura reproducción.
- **La documentación digital original es una fuente primaria.** Se revisa tras asegurar el máster y se distingue de la documentación física, las pruebas propias y las fuentes externas.
- **Evidencia suficiente, sin duplicaciones.** Reutilizar los resultados y archivos automáticos ya obtenidos. Solicitar una comprobación adicional solo si cubre un dato ausente, resuelve una anomalía o acredita una transferencia distinta.
- **Toda decisión debe ser justificable.** Debe quedar registrado por qué se eligieron un método, una herramienta y un formato concretos.

## Preservación integral: flujo ordinario

1. Identificar y caracterizar cada soporte de la edición.
2. Adquirir, revisar logs y estructura, calcular SHA-256 y fijar el máster local inmutable.
3. Desde una copia de trabajo verificada, seleccionar documentación original relevante, enriquecer la ficha y revisar el registro interno y el documento público de preservación. **Cerrar la preservación como último hito:** depositar el máster completo en el almacenamiento definitivo, verificarlo en destino y registrar la custodia y la aceptación del alcance. Solo después de confirmar el cierre puede comenzar la fase de compatibilidad.
4. Seleccionar y clonar un entorno portable propio adecuado; instalar y probar exclusivamente en esa copia, sin instalar el juego ni dependencias en el anfitrión.
5. Validar funcionalidad y traslado; congelar el portable de referencia, verificar su integridad, restauración y custodia.
6. Completar el expediente y la guía pública, enlazar con la ficha y publicar los resultados comprobados.

Cada etapa admite pausa y reanudación. Una adquisición válida no pierde su estado por una limitación de ejecución. La portabilidad es el objetivo ordinario, no una obligación de emular ni motivo para inventar resultados. Una única lectura sin errores registrados y con estructura coherente es suficiente según el método definido; repetir solo ante evidencia de anomalía. Registrar una sola vez cada dato y referenciar logs, manifiestos, documentación transversal y matriz funcional en vez de copiarlos.

## Flujo normalizado

```text
PIEZA FÍSICA
    ↓
IDENTIFICACIÓN
    ↓
INSPECCIÓN Y CARACTERIZACIÓN
    ↓
SELECCIÓN DEL PROCEDIMIENTO
    ↓
ADQUISICIÓN DIGITAL
    ↓
VERIFICACIÓN
    ↓
MÁSTER DE PRESERVACIÓN
    ↓
DERIVADO / COPIA DE TRABAJO VERIFICADA
    ↓
SELECCIÓN DE DOCUMENTOS RELEVANTES
    ↓
EXTRACCIÓN Y CATALOGACIÓN DOCUMENTAL
    ↓
REVISIÓN DEL REGISTRO Y DOCUMENTO DE PRESERVACIÓN
    ↓
CUSTODIA DEL MÁSTER + VERIFICACIÓN EN DESTINO + CIERRE CONFIRMADO
    ↓
INSTALACIÓN, PRUEBAS Y COMPATIBILIDAD
    ↓
PORTABLE DE REFERENCIA / EXCEPCIÓN DOCUMENTADA
    ↓
CUSTODIA DEL PORTABLE Y DOCUMENTACIÓN FINAL
```

## 1. Identificación de la pieza

Antes de leer el soporte debe identificarse la edición concreta conservada. Reutilizar la ficha, los datos previamente confirmados y el perfil del lector; solicitar solo datos ausentes o discrepantes. Se registrará, cuando esté disponible:

- título;
- edición y variante;
- mercado o país;
- idioma;
- editor y distribuidor;
- referencia comercial;
- identificador interno de la pieza;
- número total de soportes;
- identificación física relevante, incluida matriz o ring code cuando aporte valor documental;
- relación con la ficha pública de PC Game Archive.

No debe utilizarse información de otra edición como sustituto de la observación de la pieza real.

## 2. Inspección física

Antes de cualquier adquisición se documentará el estado del soporte:

- suciedad;
- arañazos;
- deformaciones;
- daños visibles;
- etiquetas o anotaciones;
- intervenciones previas conocidas.

Cualquier limpieza o intervención que pueda influir en la lectura debe registrarse. Una confirmación del operador es suficiente para el estado general; pedir fotografías nuevas únicamente cuando documenten una particularidad, daño o identificación no acreditada.

## 3. Caracterización técnica

La caracterización determina qué información debe preservarse y qué método es adecuado. Según el soporte se comprobarán, como mínimo cuando proceda:

- tipo de medio;
- número y tipo de pistas;
- presencia de audio;
- número de sesiones;
- sistema de ficheros;
- capacidad y estructura;
- sectores problemáticos o anómalos;
- protección anticopia u otras características especiales;
- información auxiliar necesaria para representar fielmente el soporte.

La caracterización inicial debe aportar lo necesario para elegir el método; el resto se completa con los informes de adquisición. Cuando el perfil de lectura admite el análisis automático posterior de protección, no se realiza un análisis manual previo de rutina. Si una característica conocida o sospechada condiciona el método, resolverla antes de adquirir.

En soportes ópticos debe seguirse además el procedimiento [Caracterización previa de soportes ópticos](../caracterizacion-soportes-opticos/) publicado por PC Game Archive.

## 4. Selección del procedimiento

El método de adquisición se decide **después** de la caracterización.

No existe una regla del tipo «CD-ROM = ISO». Un CD de datos sencillo, un CD mixto con audio, un disco multisesión o un soporte cuya protección dependa de información adicional pueden necesitar procedimientos distintos.

Si la pieza presenta un caso todavía no cubierto por un procedimiento validado de PC Game Archive:

1. se detiene la adquisición definitiva;
2. se documenta el caso observado;
3. se estudia y valida un procedimiento específico;
4. se incorpora dicho procedimiento al estándar;
5. solo entonces se completa la preservación de la pieza.

## 5. Adquisición digital

La adquisición debe realizarse con herramientas y hardware identificados y reproducibles. El registro debe incluir:

- unidad lectora y, cuando sea relevante, firmware;
- sistema operativo;
- herramienta utilizada;
- versión exacta;
- parámetros o perfil de adquisición;
- fecha;
- resultado;
- ficheros generados;
- logs producidos por la herramienta;
- incidencias observadas.

Si la primera lectura finaliza sin errores registrados y la revisión de estructura permite utilizar la imagen, se documenta una adquisición única y se continúa con los controles de verificación. Se reconsidera una segunda lectura si el log o la estructura aportan indicios de una adquisición defectuosa o si una prueba de instalación, arranque o jugabilidad señala un posible problema de la imagen. Conservar el primer volcado y registrar cualquier nueva lectura como una operación independiente.

### Flujo optimizado para soportes ópticos (MPF)

La versión de referencia operativa es **Media Preservation Frontend (MPF.UI) 3.12.0 para Windows x64**. Se registra siempre la versión efectivamente utilizada y, por separado, el backend, su build y sus parámetros. No se presupone que versiones anteriores o todos los backends produzcan los mismos informes.

1. Confirmar identificación y estado de los discos; reutilizar datos comunes y perfiles del laboratorio. Obtener únicamente la caracterización inicial necesaria para elegir lector, backend y formato.
2. Realizar una adquisición por soporte, conservando el log del backend, el informe `!submissionInfo.txt`, el informe de protección si se genera, el DAT o los hashes registrados y todos los ficheros necesarios del máster. Aprovechar el análisis automático de protección posterior al volcado: no repetirlo manualmente si el resultado ya consta.
3. Revisar una sola vez esos informes: estructura, sectores, errores SCSI/C2 (cuando estén disponibles), protección, hashes automáticos, advertencias, regiones omitidas o reconstruidas. Consultar el listado del directorio o una herramienta independiente solo si falta información o existe una discrepancia.
4. Calcular SHA-256 del conjunto de preservación en una sola operación por lote; conservar tamaños y manifiesto. No recalcular de rutina CRC32, MD5 y SHA-1 si ya están registrados; si hace falta contrastar los archivos con el DAT, usar una sola huella disponible (preferentemente SHA-1) y no todas.
5. Si los errores, la estructura y el alcance de captura permiten continuar, aceptar la adquisición única con sus límites explícitos; no repetir la lectura física de rutina. Si aparecen indicios de defecto de la imagen durante la compatibilidad, reconsiderar solo el soporte afectado.

Una lectura sin errores de datos no implica captura completa de subcanales, pregap, lead-in u otras regiones. Una limitación conocida se registra con su alcance; no se declara fidelidad física completa ni se oculta una anomalía. Un informe automático no demuestra una segunda lectura independiente.

## 6. Verificación

Una adquisición no se considera preservada únicamente porque el software haya terminado sin error.

La verificación debe incluir, según proceda:

- revisión del log de lectura;
- comprobación de sectores con errores o comportamiento anómalo;
- comparación entre adquisiciones independientes si se ha justificado y realizado una nueva lectura;
- comprobación de la estructura esperada;
- hashes de los ficheros resultantes;
- contraste con referencias externas fiables cuando existan, sin sustituir la evidencia de la pieza propia.

La comprobación del origen, el cotejo en destino y el cotejo de una copia de trabajo nueva son controles distintos de integridad; no se suprimen. Una comprobación ya acreditada de los mismos archivos en la misma ubicación no se repite sin cambios o indicios de alteración.

Registrar el método realmente utilizado. Los hashes identifican los archivos obtenidos y permiten comprobar su integridad y la de sus copias. La reproducibilidad de la adquisición se comprueba comparando lecturas independientes.

### Hash de referencia

PC Game Archive utilizará **SHA-256** como hash mínimo de integridad para sus ficheros de preservación. Podrán conservarse hashes adicionales cuando una herramienta, una base de referencia o un procedimiento concreto los requiera.

## 7. Máster de preservación

El conjunto resultante puede contener más de un fichero. El concepto de máster comprende todos los elementos necesarios para conservar y verificar la adquisición:

```text
master/
├── datos de la adquisición
├── descriptores necesarios
├── información auxiliar necesaria
├── logs/
├── hashes.sha256
└── metadatos de preservación
```

El máster:

- no se modifica;
- no se parchea;
- no se convierte para facilitar la ejecución;
- no se utiliza como espacio de pruebas;
- debe poder verificarse posteriormente mediante sus hashes.

## 8. Copia o derivado de trabajo

Preparar y revisar el registro interno y el documento público; confirmar el cierre de la preservación en la sección 9 antes de iniciar cualquier prueba de compatibilidad. Para instalar, montar, convertir, parchear o modificar contenidos, crear una copia de trabajo derivada del máster y verificar sus hashes respecto al origen antes de utilizarla.

Debe mantenerse la trazabilidad:

```text
PIEZA → MÁSTER → DERIVADO DE TRABAJO → ENTORNO VALIDADO → GUÍA DE EJECUCIÓN
```

Una guía de compatibilidad debe indicar de qué máster o registro de preservación procede su copia de trabajo.

## 9. Almacenamiento y copias de seguridad — último hito de preservación

El estándar de PC Game Archive exige separar conceptualmente:

- el soporte físico original;
- el máster digital;
- las copias de seguridad del máster;
- las copias de trabajo.

Una vez completadas las adquisiciones, verificaciones y revisión documental de las secciones 9 bis y 9 ter, depositar el máster completo e inmutable, su manifiesto SHA-256 y evidencia asociada en PCGA-MASTER-01, bajo `MASTERS/` por slug. Verificar los archivos en destino contra el manifiesto y registrar fecha, ubicación lógica, resultado y copias de seguridad conforme a la política operativa. Mantener el máster local protegido durante la preparación; no aplazar su custodia definitiva hasta compatibilidad.

**Puerta de cierre obligatoria:** el registro debe acreditar el depósito, la integridad en destino y la aceptación explícita del alcance de preservación. Si falta alguno, la preservación permanece abierta y no se inicia instalación, ejecución ni jugabilidad. Un alcance parcial técnicamente documentado solo puede cerrarse si se acepta expresamente y se custodian y verifican todos los activos obtenidos; mantiene su estado de fidelidad parcial y nunca se presenta como captura física completa. No repetir verificaciones de custodia ya acreditadas.

La existencia de una única copia digital no constituye preservación suficiente. Los detalles de infraestructura, número de réplicas, ubicaciones y periodicidad de controles se documentarán como política operativa independiente para poder evolucionarlos sin cambiar este procedimiento.

## 9 bis. Selección de documentación digital original

Una vez constituido y verificado el máster local inmutable, antes del hito de custodia definitiva, consultar los soportes desde la copia de trabajo existente, sin modificarlo. Localizar documentos útiles para enriquecer la ficha (README, LEEME, notas técnicas, manuales, acuerdos de licencia u otros) y seleccionar solo los que puedan aportar información relevante.

No se exige inventario exhaustivo, cálculo de hashes individuales, comprobaciones adicionales de integridad, copia de los documentos ni un expediente separado: los archivos originales ya están contenidos en el máster. No repetir lecturas físicas ni la verificación de una adquisición ya acreditada para realizar esta tarea.

## 9 ter. Análisis y enriquecimiento del catálogo

Extraer únicamente datos de interés documental: requisitos mínimos y recomendados, tecnologías y dependencias, compatibilidad de hardware declarada, características técnicas, versiones y otra información histórica significativa. Incorporarlos al bloque opcional `informacion_tecnica` de la ficha con una referencia sencilla a cada fuente (nombre del documento y soporte; sección, fecha o versión cuando aporten valor).

Conservar sin cambios la transcripción física existente. Distinguir las afirmaciones de la documentación original de las pruebas propias del laboratorio; tratar discrepancias sin sobrescribir fuentes. No inventar datos ausentes ni confundir una mención con compatibilidad probada. Las instrucciones detalladas de resolución de problemas solo se incorporarán a las guías cuando aporten valor.

Si no hay información relevante, no es necesario crear campos ni registros vacíos. Los documentos que solo aparecen tras instalar pueden analizarse entonces. No publicar los documentos completos automáticamente; publicar hechos y síntesis pertinentes. Esta tarea de enriquecimiento no altera el estado técnico de preservación ni constituye una nueva adquisición.

## 10. Metadatos mínimos del registro de preservación

Cada pieza preservada deberá disponer, como mínimo, de evidencia sobre:

- identificación de la pieza;
- soporte tratado;
- estado físico observado;
- caracterización técnica;
- protección o características especiales detectadas, si existen;
- procedimiento seleccionado y justificación;
- hardware y software utilizados;
- fecha de adquisición;
- resultado de la lectura;
- incidencias;
- ficheros que componen el máster;
- hashes SHA-256;
- método de verificación;
- fecha y resultado de la verificación;
- existencia de copia de trabajo, si procede;
- si procede, referencia a la ficha enriquecida con datos de documentación original (secciones 9 bis y 9 ter); sin duplicar información ni exigir registros adicionales.

## 11. Estados de preservación

El modelo debe poder representar al menos estos estados conceptuales:

- `no_realizada`: todavía no se ha efectuado la adquisición;
- `realizada`: existe una adquisición documentada pendiente de completar su verificación;
- `verificada`: la adquisición cumple el estándar y sus controles definidos;
- `parcial`: solo ha podido preservarse parte del soporte o existe una limitación conocida;
- `no_legible`: no ha sido posible obtener una adquisición suficiente con el procedimiento empleado.

Un estado distinto de `verificada` debe conservar la explicación de la limitación o incidencia.

## 12. Definition of Done de una pieza preservada

Una pieza solo puede declararse **preservada y verificada** cuando se cumplen todos estos puntos:

- [ ] La edición concreta está identificada.
- [ ] El estado físico previo está registrado.
- [ ] El soporte ha sido caracterizado antes de elegir el método.
- [ ] Se han identificado o evaluado protecciones y características especiales relevantes.
- [ ] El procedimiento elegido está documentado y justificado.
- [ ] Hardware, software y versiones están registrados.
- [ ] La adquisición ha finalizado y se conservan sus logs.
- [ ] Se han revisado errores, anomalías e incidencias.
- [ ] Se han calculado hashes SHA-256 del conjunto de preservación.
- [ ] Se ha ejecutado el método de verificación definido para ese procedimiento.
- [ ] El máster está separado de cualquier copia de trabajo.
- [ ] Existe un registro de preservación asociado a la pieza y se ha revisado su documento público.
- [ ] Se ha completado la revisión documental pertinente.
- [ ] El hito final de custodia está acreditado: depósito del máster completo, comprobación SHA-256 en destino y cierre confirmado.

Si cualquiera de estos puntos no puede cumplirse, el registro debe reflejarlo y no presentará la pieza como `verificada`.

## 12 bis. Cierre integral y estados independientes

La calificación de adquisición de la sección 11 se conserva sin cambios. Registrar por separado funcionalidad (según la guía de ejecución), portabilidad y custodia. La integridad SHA-256 no demuestra fidelidad física ni jugabilidad. Los datos omitidos, sustituidos o reconstruidos se identifican con alcance, procedencia y método; no se califican como adquisición fiel verificada. Un derivado funcional puede conservarse con sus límites explícitos.

El cierre integral requiere adquisición documentada, funcionalidad evaluada con pruebas representativas, portable validado o excepción justificada, referencia final verificable y restaurable, custodia acreditada y documentación vinculada. Si faltan pruebas esenciales o copias independientes, registrar pendiente o cierre de alcance parcial, sin declarar cierre integral. Una excepción no equivale a portabilidad validada. Los expedientes históricos mantienen su versión original y no se recalifican automáticamente.

El enriquecimiento documental de las secciones 9 bis y 9 ter es independiente del estado técnico de adquisición; la ausencia de información relevante no bloquea el cierre de preservación.

Los criterios de construcción y prueba del portable se definen en el [Estándar de guías de ejecución y compatibilidad](../../guias/estandar-guias-ejecucion-compatibilidad/). No duplicar allí los hashes de adquisición: referenciar el registro y su manifiesto.

## 13. Qué no publica necesariamente PC Game Archive

Documentar una adquisición no implica distribuir públicamente su contenido. PC Game Archive puede publicar metodología, metadatos, hashes, logs seleccionados, incidencias y evidencia de preservación sin ofrecer descargas de software protegido.

## Versionado del estándar

El estándar es un **documento vivo y único**. PC Game Archive no crea un estándar independiente por cada pieza ni sustituye retrospectivamente el procedimiento que se utilizó en una preservación anterior.

Cada registro de preservación debe indicar de forma explícita la **versión del estándar aplicada** en el momento de realizar la adquisición. De este modo, una pieza preservada con una versión anterior conserva su contexto histórico aunque el estándar vigente evolucione.

Criterio de versionado:

- cambios editoriales, aclaraciones o correcciones que no alteren el procedimiento: no requieren cambio de versión;
- mejoras compatibles del procedimiento o de la evidencia exigida: incremento menor, por ejemplo `1.0` → `1.1`;
- cambios que alteren de forma sustancial el método, los criterios de verificación o el Definition of Done: incremento mayor, por ejemplo `1.x` → `2.0`.

Los registros ya cerrados **no se reescriben para simular que aplicaron la versión nueva**. Solo se revisarán si se realiza una nueva adquisición o una reverificación formal, que deberá quedar documentada como una nueva intervención.

## Historial de versiones

### 3.4 — 19/12/2026

- Sitúa la custodia definitiva verificada como último hito de preservación, tras el análisis documental y revisión del expediente.
- Impide iniciar compatibilidad, ejecución o jugabilidad sin cierre acreditado de la fase de preservación. Se mantienen los estados de fidelidad y el alcance histórico de las adquisiciones.

### 3.3 — 19/12/2026

- Actualiza la referencia operativa a MPF.UI 3.12.0 y utiliza los resultados automáticos del volcado, incluido el análisis posterior de protección, evitando análisis manuales redundantes.
- Agrupa SHA-256 y elimina solicitudes y comprobaciones duplicadas; mantiene la caracterización individual, la revisión de anomalías, la lectura condicionada y los controles de integridad en destino.
- Establece el uso exclusivo de entornos portables propios para nuevas pruebas de compatibilidad; no recalifica los expedientes históricos.

### 3.2 — 17/12/2026

- Simplifica la revisión documental: seleccionar fuentes útiles y extraer datos para el catálogo, sin inventarios exhaustivos ni hashes individuales.
- Introduce el bloque opcional de información técnica documentada tras el piloto de Gabriel Knight 3. No modifica la verificación del máster ni los estados de adquisición.

### 3.1 — 17/12/2026

- Añade revisión e inventario de documentación digital original y extracción de datos como últimas tareas de preservación, tras almacenar y verificar el máster.
- Fija trazabilidad, separación de fuentes y tratamiento de discrepancias y pendientes, sin modificar los criterios técnicos de adquisición ni recalificar expedientes anteriores.

### 3.0 — 01/12/2026

- Integra adquisición, compatibilidad, portabilidad y custodia en un flujo común.
- Conserva los estados técnicos de adquisición y el método de lectura condicionada de 2.0.
- Añade criterios de cierre integral sin recalificar expedientes históricos.

### 2.0 — 15/11/2026

Introduce la adquisición única cuando el log y la estructura permiten continuar, condiciona la repetición a incidencias que puedan afectar a la imagen y sitúa la documentación de preservación antes de las pruebas de compatibilidad.

### 1.0 — 05/10/2026

Primera versión formal del estándar. Validada durante el piloto de preservación de **Red Baron 3-D, edición española Big Box (ficha #000215)**. Define caracterización previa, adquisición documentada, SHA-256, verificación, separación entre máster y copia de trabajo y Definition of Done.

## Referencias técnicas de apoyo

El estándar propio se apoya, entre otras referencias, en prácticas y documentación técnica de preservación digital y adquisición de soportes ópticos:

- [Library of Congress — ISO Disk Image File Format](https://www.loc.gov/preservation/digital/formats/fdd/fdd000348.shtml)
- [Digital Preservation Coalition — Getting Started](https://www.dpconline.org/component/content/article/getting-started)
- [Redump — Disc Dumping Guide](https://wiki.redump.info/Disc_Dumping_Guide_%28MPF%29)
- [Redump — MDF/MDS Dumping Guide](https://wiki.redump.info/MDF/MDS_Dumping_Guide)

Estas referencias no sustituyen el procedimiento de PC Game Archive: sirven para fundamentar y contrastar decisiones técnicas concretas.
