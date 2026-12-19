**Versión:** 2.4  
**Fecha:** 19/12/2026

## Propósito

Las guías de ejecución de PC Game Archive documentan cómo conseguir que una **edición física concreta conservada por el archivo** pueda instalarse y ejecutarse en un sistema actual de forma reproducible.

No son tutoriales genéricos sobre un título. Siempre que sea posible parten de una copia de trabajo derivada del máster de preservación de la pieza y dejan constancia del entorno exacto en el que el procedimiento ha sido validado.

> Preservar y ejecutar forman parte del mismo proceso integral, con activos y resultados independientes. El máster de preservación no se modifica para conseguir compatibilidad.

El registro interno y el documento público de preservación se preparan y revisan y la fase se cierra con la custodia verificada del máster en destino antes de iniciar las pruebas de compatibilidad. Si falta el cierre, no se comienza la instalación, ejecución ni jugabilidad. La instalación y la jugabilidad se comprueban sobre una copia de trabajo verificada.

## Principios obligatorios

### 1. La edición concreta es parte del resultado

Una guía debe identificar la edición probada. No se asumirá que otra edición, reedición, idioma o mercado se comporta igual.

Cuando una guía pueda aplicarse a más de una edición, esa equivalencia debe haberse comprobado o indicarse claramente como no verificada.

### 2. Partir de una copia de trabajo

Las pruebas de instalación, parches, wrappers, conversiones, configuraciones y demás cambios se realizarán sobre una copia o derivado de trabajo.

El máster de preservación debe permanecer inmutable y verificable. Las nuevas instalaciones, pruebas de compatibilidad y jugabilidad se realizan exclusivamente en entornos portables propios, sobre una copia de base o motor portable. El anfitrión solo soporta el entorno: no instalar directamente el juego ni sus dependencias en él. Los registros históricos conservan su alcance original.

### 3. Documentar el entorno completo

La guía debe registrar, como mínimo cuando sea relevante:

- sistema operativo anfitrión, edición, versión comercial, compilación y arquitectura (obligatorios);
- arquitectura;
- hardware que pueda condicionar el resultado;
- resolución y configuración gráfica relevante;
- dispositivos de audio o entrada relevantes;
- herramientas auxiliares y sus versiones;
- parches, actualizaciones o wrappers utilizados y su procedencia.

No debe utilizarse únicamente la expresión «Windows 11» si una versión concreta del sistema puede influir en el resultado.

### 4. Pasos exactos y ordenados

Los pasos deben poder seguirse sin conocimiento implícito del autor.

Cada acción debe indicar qué se hace, sobre qué fichero o componente, con qué herramienta y qué resultado se espera antes de continuar.

No se omitirán reinicios, cambios de ruta, opciones de instalación, montaje de soportes, parámetros o configuraciones que hayan sido necesarios durante la validación.

### 5. Registrar solo soluciones realmente probadas

Una alternativa encontrada en Internet no se convierte en parte de una guía de PC Game Archive hasta haber sido probada sobre el entorno y la edición documentados.

Las fuentes externas pueden citarse como referencia, pero deben distinguirse de la evidencia obtenida por PC Game Archive.

### 6. No ocultar las limitaciones

Una guía no se considera fallida porque exista una limitación. Debe indicar con precisión qué funciona y qué no.

Ejemplos:

- vídeo correcto pero música ausente;
- campaña funcional pero multijugador no probado;
- aceleración 3D funcional con un wrapper concreto;
- instalación realizada mediante un instalador alternativo;
- determinada resolución no disponible;
- guardado y carga correctos, pero joystick no probado.

### 7. La compatibilidad tiene fecha

Toda guía debe indicar la fecha de la última prueba completa.

Una guía que funcionó en una versión anterior del sistema operativo no debe presentarse indefinidamente como verificada para versiones posteriores sin una nueva prueba.

## Flujo de trabajo

```text
PIEZA FÍSICA
     │
     ▼
PRESERVACIÓN CERRADA: MÁSTER CUSTODIADO Y VERIFICADO EN DESTINO
     │
     ▼
COPIA / DERIVADO DE TRABAJO
     │
     ▼
ENTORNO DE PRUEBAS IDENTIFICADO
     │
     ▼
INSTALACIÓN BASE
     │
     ▼
DETECCIÓN DE INCIDENCIAS
     │
     ▼
AJUSTES / PARCHES / WRAPPERS / CONFIGURACIÓN
     │
     ▼
PRUEBA FUNCIONAL POR SUBSISTEMAS
     │
     ▼
REPETICIÓN DEL PROCEDIMIENTO
     │
     ▼
GUÍA PUBLICABLE
```

## Fase 1 — Identificación de la pieza y punto de partida

Antes de iniciar las pruebas se debe registrar:

- título;
- edición exacta;
- mercado/idioma cuando proceda;
- soporte utilizado;
- número de discos o medios necesarios;
- ficha correspondiente de PC Game Archive;
- origen de la copia de trabajo;
- referencia al registro de preservación cuando exista.

Las guías históricas que partieron de otra fuente mantienen su alcance original. En nuevas sesiones, si falta el cierre de preservación, no se inicia una guía de ejecución como trabajo validado; completar la fase previa.

## Fase 2 — Entorno anfitrión

Registrar el entorno real de prueba.

Como mínimo:

- sistema operativo;
- versión y compilación del sistema operativo (obligatorias);
- arquitectura de 32 o 64 bits;
- CPU/GPU cuando condicionen la compatibilidad;
- memoria cuando sea relevante;
- resolución y escala si afectan al resultado;
- periféricos relevantes.

Las máquinas virtuales, emuladores o capas de compatibilidad forman parte del entorno y deben identificarse con versión.

## Fase 3 — Instalación base

Primero se intentará documentar qué ocurre con la edición sin modificaciones adicionales dentro del portable seleccionado, siempre que hacerlo sea razonable y seguro para el entorno de pruebas.

Debe registrarse:

- cómo se presenta o monta la copia de trabajo;
- cómo se inicia el instalador;
- ruta utilizada;
- opciones seleccionadas;
- errores o bloqueos encontrados;
- resultado de la instalación.

Esta fase sirve para distinguir el comportamiento original de las soluciones añadidas posteriormente.

## Fase 4 — Resolución de compatibilidad

Cada intervención debe documentarse de forma independiente y justificada.

Puede incluir, según el caso:

- actualizaciones oficiales;
- modos de compatibilidad del sistema;
- instaladores alternativos;
- wrappers gráficos o de sonido;
- emuladores o entornos como DOSBox o ScummVM cuando correspondan;
- máquinas virtuales;
- configuración de resolución, audio o entrada;
- parches comunitarios compatibles con la finalidad documental del archivo.

Para cada elemento se registrará:

- nombre;
- versión;
- procedencia;
- finalidad;
- paso exacto de aplicación;
- efecto observado.

PC Game Archive documentará procedimientos de preservación y compatibilidad. La documentación pública no tendrá como finalidad distribuir software protegido ni proporcionar instrucciones cuyo objetivo sea eludir controles de acceso o licencias.

## Fase 5 — Matriz de validación funcional

No basta con comprobar que aparece el menú principal. La guía debe registrar explícitamente el estado de los subsistemas relevantes.

Utilizar, adaptando cuando proceda, la siguiente matriz:

- [ ] Instalación
- [ ] Arranque
- [ ] Menús
- [ ] Vídeos/cinemáticas
- [ ] Gráficos 2D
- [ ] Gráficos 3D
- [ ] Sonido
- [ ] Música
- [ ] Teclado/ratón
- [ ] Gamepad/joystick
- [ ] Inicio de una partida
- [ ] Juego durante un periodo representativo
- [ ] Guardado
- [ ] Carga de partida
- [ ] Cambio de nivel/escena cuando proceda
- [ ] Multijugador, si procede
- [ ] Cierre correcto

Cada elemento debe quedar marcado como:

- **Correcto**;
- **Correcto con limitaciones**;
- **No funcional**;
- **No probado**;
- **No aplicable**.

Cuando una categoría tenga limitaciones, deben describirse.

## Fase 6 — Repetición

Antes de publicar una guía debe repetirse el procedimiento desde un estado suficientemente limpio para confirmar que no depende de cambios accidentales, ficheros residuales o conocimiento no documentado.

Siempre que sea viable se comprobará que:

1. la copia de trabajo de partida es la esperada;
2. el entorno está identificado;
3. los pasos publicados son suficientes;
4. el resultado final coincide con la matriz de validación.

Si la repetición obliga a realizar un paso no documentado, la guía todavía no está terminada.

## Entorno portable: requisitos y validación

Seleccionar el entorno portable propio más simple compatible con la plataforma observada: base clonada, motor portable o emulación portable. Si no existe una vía adecuada, registrar la limitación y dejar la prueba pendiente; no recurrir a una instalación en el anfitrión. Cuando exista una base validada, utilizar una copia de su versión exacta. No reconstruir sistemas ni repetir pruebas de la base sin motivo; registrar diferencias y dependencias particulares. No atribuir versiones a bases aún no inventariadas.

El portable de referencia debe incluir o identificar:

- Identificador de edición, versión del portable, fecha, base y versión (o justificación de no usarla), referencias al máster y a la copia de trabajo.
- Runtime, configuración efectiva, medios necesarios, procedencia de componentes, requisitos del anfitrión y dependencias externas.
- Un punto de entrada único, normalmente `Arrancar.bat`, que resuelva su propia ubicación, cite rutas y no dependa del directorio actual; rutas relativas para recursos controlados por el paquete.
- Instrucciones de uso, ubicación y recuperación de guardados, limitaciones y resultados de pruebas. No exigir estructura idéntica a todos los motores.
- Referencia conservada preferentemente como ZIP/RAR con SHA-256 externo anotado en el registro. Si se conserva sin comprimir, inventario y SHA-256 de sus archivos. No se exige manifiesto JSON ni herramienta propia.

Prueba mínima: trasladar una copia a otra ruta, preferiblemente con espacios; arrancar desde un directorio de trabajo diferente y sin depender de rutas de origen ni del máster; comprobar partida representativa, medios necesarios y guardado/carga cuando proceda. No repetir toda la matriz si la prueba de traslado no afecta otros subsistemas. Si hay otro equipo compatible disponible, probarlo y registrar su configuración; si no, declarar el alcance de un único anfitrión. Una dependencia externa declarada puede permitir ejecución, pero impide calificar el paquete como autocontenido.

Cerrar el emulador y congelar una referencia limpia tras validar. Para un paquete, calcular y contrastar el SHA-256 antes de restaurar, extraer sin errores en otra ubicación y comprobar arranque. Para una carpeta sin empaquetar, contrastar inventario y hashes (faltantes, añadidos o alterados) al restaurar. Utilizar Explorador, PowerShell y compresor habitual. Registrar evidencia, fechas y copias independientes existentes. Usar copias mutables para jugar; no exigir hashes originales de archivos de guardado o discos virtuales modificados por el uso. No modificar la referencia congelada: publicar una nueva versión interna si cambia. Mantener invitados obsoletos aislados de Internet; no distribuir software, sistemas, claves ni componentes sin autorización.

### Arquitectura de distribución orientada al usuario (2.2)

Para nuevos portables de juego, usar por defecto una raíz con el slug de la edición y solo tres entradas visibles: `Arrancar.bat`, `sistema/` y `medios/`. Dentro de `sistema` conservar configuración, discos/instalación, drivers, emulador, evidencias y herramientas según proceda; dentro de `medios` las copias de instalación y su manifiesto. Mantener el manifiesto global `sistema/MANIFEST-SHA256.csv` con rutas relativas a la raíz del paquete, excluyendo el propio CSV. Si no existen medios, conservar la carpeta vacía cuando el compresor lo permita. Las bases maestras congeladas y los portables históricos no se reorganizan retroactivamente; conservar la estructura interna exigida por cada motor y documentar excepciones.

El lanzador resuelve su directorio con `%~dp0` y establece `sistema` como directorio de trabajo (en DOSBox, `cd /d "%~dp0sistema"`); el acceso a medios hermanos se resuelve con `..\medios`. Separar configuración de juego e instalación cuando corresponda; menú Jugar / Instalar o reinstalar / Salir, advertencia y confirmación antes de sobrescribir datos. El usuario no debe entrar en carpetas técnicas. Usar copias de trabajo de medios y protección de escritura cuando el método lo permita. El patrón se validó con DreamWeb (DOSBox Staging 0.83.0); su aplicación a otros motores requiere comprobar las rutas y funciones afectadas.

Antes de congelar, cerrar el runtime, validar arranque desde raíz y acceso a medios, reinstalar en copia desechable si procede, comprobar traslado y cotejar tras extracción todos los tamaños y hashes (y recuento incluido el manifiesto). Registrar el SHA-256 externo y comprobarlo en destino; verificar arranque del paquete extraído y custodia por separado. Mantener copias mutables para jugar. No publicar software comercial ni claves sin autorización.

### Estados de portabilidad y custodia

Portabilidad: `pendiente`, `en_preparacion`, `validado_mismo_anfitrion`, `validado_otro_anfitrion`, `con_limitaciones`, `no_viable`, `no_aplicable`. Registrar siempre alcance real, dependencias y limitaciones, incluso si hay un estado resumido. Custodia: registrar separadamente referencia congelada, integridad comprobada, restauración comprobada y copias independientes confirmadas, con fechas y evidencia; lo no realizado queda pendiente. No confundir un archivo comprimido con una copia de seguridad independiente.

## Estructura mínima de una guía pública

Una guía de ejecución debe contener al menos:

1. **Edición probada**.
2. **Estado de la guía y fecha de última prueba**.
3. **Entorno probado**.
4. **Punto de partida / copia de trabajo**.
5. **Requisitos y herramientas**.
6. **Procedimiento paso a paso**.
7. **Matriz de validación funcional**.
8. **Limitaciones conocidas**.
9. **Problemas y soluciones** cuando existan.
10. **Fuentes externas** utilizadas, diferenciadas de las pruebas propias.
11. **Relación con la pieza y con su preservación**.

## Estados de compatibilidad

PC Game Archive utilizará conceptualmente los siguientes estados:

### No probada

No se ha realizado una validación suficiente en un entorno actual.

### Funcional

Los elementos necesarios para una experiencia normal han sido validados sin limitaciones relevantes conocidas.

### Funcional con ajustes

La ejecución es satisfactoria, pero requiere pasos, herramientas o configuraciones adicionales que quedan documentados.

### Parcial

El juego puede ejecutarse, pero existen limitaciones relevantes que impiden considerar completa la experiencia documentada.

### No funcional

Tras las pruebas realizadas no se ha conseguido una ejecución utilizable en el entorno documentado.

El estado siempre debe interpretarse junto con la matriz funcional y la fecha de prueba.

La portabilidad se evalúa por separado según los criterios anteriores. Una guía puede ser funcional aunque el entorno portable esté pendiente. Referenciar la documentación transversal de la base en lugar de repetir su instalación.

## Criterio de actualización

Una guía debe revisarse cuando cambie cualquiera de estos elementos de forma relevante:

- sistema operativo anfitrión;
- herramienta principal de compatibilidad;
- parche o wrapper recomendado;
- procedimiento de instalación;
- evidencia obtenida sobre la edición;
- limitaciones conocidas.

Las revisiones deben actualizar la fecha del documento y la fecha de última prueba cuando se haya repetido la validación completa.

## Definition of Done de una guía

Una guía de PC Game Archive solo se considera **verificada** cuando:

- la edición concreta está identificada;
- el punto de partida está documentado;
- el entorno portable propio está descrito con precisión suficiente, incluida su base y la versión;
- todas las herramientas y versiones relevantes están registradas;
- los pasos pueden repetirse sin conocimiento implícito;
- existe una matriz funcional cumplimentada;
- las limitaciones y elementos no probados son visibles;
- el procedimiento ha sido repetido desde un estado suficientemente limpio;
- la fecha de última prueba está registrada;
- las fuentes externas están diferenciadas de las pruebas propias;
- la guía enlaza con la pieza correspondiente cuando esa integración esté disponible.

> El objetivo no es demostrar que un título «arranca», sino conservar conocimiento reproducible sobre cómo ejecutar hoy la edición física concreta que PC Game Archive conserva.
