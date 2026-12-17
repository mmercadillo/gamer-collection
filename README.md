# PC Game Archive

Archivo digital dedicado a la preservación, documentación y catalogación de videojuegos clásicos de PC en formato físico.

El proyecto está centrado especialmente en:

- Big Box
- CD/DVD Case
- Jewel Case
- ediciones españolas y europeas
- software clásico MS-DOS y Windows
- preservación documental y física

Sitio web oficial:

https://www.pcgamearchive.org

Instagram:

https://www.instagram.com/pc_game_archive/

---

# Objetivos del proyecto

PC Game Archive nace con el objetivo de:

- preservar ediciones físicas históricas de videojuegos para PC,
- documentar contenidos y variantes físicas,
- registrar distribuciones españolas y europeas,
- conservar información técnica y documental,
- facilitar catalogación estructurada,
- y crear un archivo digital accesible y navegable.

El proyecto NO está orientado a ROM sharing ni distribución de software protegido.

---

# Tecnologías utilizadas

El sitio está construido como una web estática generada automáticamente a partir de un catálogo JSON centralizado.

Stack actual:

- HTML5
- CSS3
- JavaScript
- Python
- GitHub Pages

Características:

- generación estática SEO-friendly,
- páginas individuales por juego,
- página institucional `/proyecto/` con propósito, conservación y roadmap,
- landing de compra/donación con explicación del tratamiento del material,
- sitemap automático,
- robots.txt automático,
- buscador integrado,
- navegación por series y formatos,
- responsive/mobile-friendly,
- preparado para futura evolución a PWA.

---

# Estructura del proyecto

```text
/
├── juegos.json
├── propiedades.json
├── novedades.json
├── documentacion.json            # Índice de metadatos del área documental
├── registros_preservacion/       # Evidencia interna por pieza preservada
├── registros_compatibilidad/     # Evidencia interna de pruebas de ejecución
├── json_schema.json
├── generar_web.py
├── validar_catalogo.py
├── sitemap.xml
├── robots.txt
├── logo.png
├── proyecto/
│   └── index.html
├── documentacion/
│   ├── fuentes/                  # Fuentes Markdown versionadas
│   ├── index.html                # Hub documental generado
│   ├── preservacion/             # Páginas de preservación generadas
│   └── guias/                    # Guías de ejecución generadas
├── registros_preservacion/       # Evidencia operativa interna por pieza
├── registros_compatibilidad/     # Evidencia interna de ejecución/compatibilidad
├── vender-videojuegos-pc-antiguos/
│   └── index.html
├── incorporaciones/              # Se genera cuando existen fechas documentadas
│   └── index.html
├── assets/
│   ├── css/
│   └── js/
├── desarrolladores/
├── distribuidores/
├── generos/
├── plataformas/
├── formatos/
└── juegos/
    ├── doom-bigbox/
    │   ├── index.html
    │   └── img/
    ├── diablo-bigbox/
    │   ├── index.html
    │   └── img/
    └── ...
```

---

## Área documental (F17)

`documentacion.json` es el índice único de metadatos de la documentación pública. Cada documento declara su categoría, fecha, URL, fuente Markdown y, cuando proceda, las piezas relacionadas mediante sus URLs canónicas de `juegos.json`. Desde F17.4 esa relación es bidireccional: el documento enlaza a las piezas relacionadas y las fichas generan automáticamente su bloque **Preservación y compatibilidad**. La relación se declara una sola vez en `documentacion.json`; nunca debe duplicarse manualmente en `juegos.json`.

### Documentación técnica transversal (28/11/2026)

La categoría `tecnica` agrupa procedimientos reutilizables independientes de una pieza. El índice completo se publica en `/documentacion/tecnica/`; los documentos viven en `/documentacion/tecnica/<slug>/`, con fuente Markdown y carpeta `img/` igual que el resto de documentación. Se mantienen las categorías y rutas anteriores, incluida `laboratorio` para los equipos de referencia.

Los documentos técnicos no llevan `juegos`. Las guías específicas pueden declarar `referencias_documentales`, una lista opcional de IDs de otros documentos de `documentacion.json`. El generador comprueba que existan y no estén duplicados ni apunten al propio documento, y crea enlaces en ambos sentidos sin asociar el procedimiento transversal a una ficha de videojuego. Las relaciones declaradas viven exclusivamente en `documentacion.json`; los enlaces editoriales de Markdown pueden remitir a las instrucciones concretas sin alterar esas relaciones. La categoría y su índice se generan automáticamente, con canonical, breadcrumbs y sitemap.

La documentación transversal no equivale a una nueva prueba del laboratorio. Debe identificar las versiones, evidencias de origen, alcance y limitaciones; una receta consolidada no se declara reconstruida desde cero si no se ha realizado esa prueba. Las guías por pieza deben conservar sus ajustes específicos y las evidencias de su propia sesión.

Desde F17.2 el cuerpo se mantiene en `documentacion/fuentes/*.md`. El generador renderiza un subconjunto controlado de Markdown (H2-H4, párrafos, listas, blockquotes, bloques de código, código inline, negrita y enlaces), sin admitir HTML crudo ni requerir librerías externas.

F17.2 publica el estándar de preservación digital y la caracterización previa de soportes ópticos. `PLANTILLA_REGISTRO_PRESERVACION.md` es la checklist operativa que debe utilizarse al abordar cada pieza real.
El estándar es único y versionado: cada registro debe conservar la versión aplicada en el momento de la adquisición para mantener trazabilidad histórica aunque el estándar evolucione.

F17.3 publica el estándar de guías de ejecución y compatibilidad. `PLANTILLA_GUIA_EJECUCION.md` es la hoja de trabajo obligatoria para documentar edición, entorno, herramientas, procedimiento, matriz funcional, limitaciones y repetición antes de declarar una guía verificada.

F17.4 integra documentación y catálogo sin añadir campos a las fichas. Cuando un documento incluye `juegos`, el generador crea automáticamente ambos sentidos de navegación. Si una pieza no tiene documentación específica asociada, su ficha no muestra bloques vacíos ni mensajes de “próximamente”.

F17.5 valida el modelo completo con **Red Baron 3-D (ficha #000215)**: preservación digital verificada mediante dos adquisiciones independientes coincidentes, copia de trabajo comprobada contra el máster y guía real de ejecución en Windows 10 Pro 22H2 con WinCDEmu 4.1. Los registros internos quedan en `registros_preservacion/` y `registros_compatibilidad/`; la información pública se mantiene en `documentacion/fuentes/`.

F17.6 cierra la fase y declara estable el **Estándar de preservación digital v1.0**. Para futuras piezas es obligatorio consultar `DISENO_FASE_17_AREA_DOCUMENTAL_PRESERVACION.md`, utilizar las plantillas correspondientes y evolucionar el estándar con trazabilidad cuando aparezca un caso no cubierto.

`PROMPT_MAESTRO_PRESERVACION_COMPATIBILIDAD.md` es el protocolo operativo de arranque obligatorio para nuevas preservaciones y pruebas de compatibilidad. Reúne el flujo paso a paso, reglas de evidencia, Definition of Done y tratamiento específico de ediciones multi-CD/multi-soporte. Debe consultarse antes de iniciar una nueva pieza.

F17.5 valida el modelo con **Red Baron 3-D, edición española Big Box (#000215)**: preservación digital verificada mediante doble adquisición coincidente y guía de ejecución real en Windows 10 Pro 22H2. La copia de trabajo BIN/CUE se montó con **WinCDEmu 4.1** y la edición funcionó de forma nativa, sin parches, wrappers, modo de compatibilidad ni elevación administrativa en el entorno probado.


# Cómo añadir un nuevo juego

## 1. Añadir entrada en `juegos.json`

Cada juego se define mediante un objeto JSON validado contra el schema oficial del proyecto.

`fecha_incorporacion` registra cuándo la edición se incorpora documentalmente a PC Game Archive y utiliza formato ISO `YYYY-MM-DD`. Para fichas históricas cuya fecha real no está documentada se mantiene como cadena vacía (`""`); no debe inferirse a partir de `num`, Instagram ni del orden del JSON.

Ejemplo:

```json
{
  "num": "000999",
  "ig": "",
  "fecha_incorporacion": "2026-09-19",
  "procedencia": {
    "tipo": "Donación",
    "nombre_publico": "",
    "redes": {
      "instagram": "https://www.instagram.com/usuario/",
      "facebook": "",
      "x": ""
    }
  },
  "titulo": "Example Game",
  "url": "juegos/example-game-bigbox/",
  "formato": "Big Box"
}
```

---

## 2. Crear carpeta del juego

```text
juegos/example-game-bigbox/
└── img/
    ├── 001.jpg
    ├── 002.jpg
    └── 003.jpg
```

---

## 3. Validar catálogo

```bash
python validar_catalogo.py
```

---

## 4. Regenerar la web

```bash
python generar_web.py
```

El generador:

- NO copia imágenes,
- NO duplica assets,
- únicamente sobrescribe:
  - HTML generado,
  - sitemap,
  - robots,
  - índices,
  - buscador,
  - vista de últimas incorporaciones cuando procede,
  - páginas de desarrolladores, distribuidores, géneros, plataformas y formatos.

---

## Modelo mínimo de preservación en `juegos.json`

Cada pieza mantiene únicamente un resumen público del resultado verificado del laboratorio:

```json
"preservacion": {
  "resumen": ""
}
```

`preservacion.resumen` debe permanecer vacío mientras la pieza no haya sido preservada o estudiada con evidencia real. No se deben anticipar protección, formato de adquisición ni compatibilidad mediante recomendaciones genéricas. Los detalles técnicos completos viven en `documentacion.json`, `documentacion/fuentes/`, `registros_preservacion/` y `registros_compatibilidad/`.

La migración desde el antiguo bloque `proteccion` se realiza con:

```bash
python migrar_preservacion_resumen.py          # simulación
python migrar_preservacion_resumen.py --apply  # aplica cambios
```

El script solo conserva automáticamente un texto legado cuando la pieza ya tiene una documentación pública de categoría `preservacion` asociada; el resto queda vacío para evitar convertir recomendaciones no verificadas en hechos.

---

# SEO y arquitectura

La web utiliza:

- páginas HTML individuales por juego,
- URLs amigables,
- Open Graph,
- metadata específica,
- sitemap XML,
- robots.txt,
- navegación enlazada,
- páginas de entidad generadas automáticamente,
- estructura optimizada para indexación.

Ejemplo de URL:

```text
https://www.pcgamearchive.org/juegos/diablo-bigbox/
```

---

# Buscador

El buscador integrado permite localizar juegos por:

- título,
- formato,
- serie,
- género,
- plataforma,
- desarrollador,
- distribuidor,
- EAN,
- tags,
- descripción,
- contenido de la edición,
- protección.

Google Analytics registra además búsquedas internas, filtros utilizados,
selección de fichas y clics de contacto. Las páginas se miden usando su URL
canónica para evitar separar métricas entre `/` y `/index.html` o entre
`/juegos/slug/` y `/juegos/slug/index.html`.

---

# URLs y SEO técnico

- La portada canónica es `https://www.pcgamearchive.org/`.
- Las fichas usan como URL canónica `https://www.pcgamearchive.org/juegos/<slug>/`.
- Los enlaces internos no incluyen `index.html`.
- `bigbox.html` se mantiene solo como compatibilidad y redirige a `juegos-pc-big-box.html`.
- `detalle.html?juego=<slug>` redirige las antiguas fichas dinámicas a la ficha estática actual.
- El sitemap publica únicamente URLs canónicas.
- No se generan fechas `lastmod` si no existe una fecha real de modificación de la ficha.
- `no_disponible.png` se usa como imagen de respaldo visual y Open Graph cuando una ficha no dispone de imágenes.

Para probar la web generada localmente con las mismas rutas que producción:

```bash
python -m http.server 8000
```

y abrir `http://localhost:8000/`.

El índice de búsqueda se genera automáticamente desde `juegos.json`.

## Entidades del catálogo

`generar_web.py` crea automáticamente índices y páginas SEO para:

- desarrolladores,
- distribuidores,
- géneros,
- plataformas,
- formatos.

Solo se crea una página indexable cuando la entidad aparece en al menos 3
fichas. Variantes puramente tipográficas (por ejemplo, diferencias de
mayúsculas o acentos) se agrupan en una única entidad. Las landings existentes
de Big Box, MS-DOS, Windows 95/98 y aventura gráfica se reutilizan para evitar
crear URLs competidoras para la misma intención.

---

# Filosofía del archivo

PC Game Archive intenta documentar:

- cajas,
- manuales,
- discos,
- variantes,
- distribuciones,
- sistemas anticopia,
- tecnologías,
- contexto histórico,
- y materiales físicos asociados.

La intención es tratar el videojuego de PC como patrimonio tecnológico y cultural.

---

# Roadmap

El roadmap público del proyecto de preservación se publica en:

```text
https://www.pcgamearchive.org/proyecto/#roadmap
```

La página diferencia de forma explícita los hitos **en funcionamiento**, **en desarrollo** y **objetivos futuros**.

## Roadmap técnico de la web

Las evoluciones técnicas se priorizan según necesidades reales del archivo. Entre las líneas posibles se mantienen:

- mejoras de búsqueda y filtros,
- estadísticas del archivo,
- evolución mobile-first,
- capacidades PWA,
- soporte multilenguaje,
- mejoras de accesibilidad y rendimiento.

---

# Fase 13 — Identidad, conservación y donaciones

La Fase 13 incorpora una nueva página pública **El proyecto** (`/proyecto/`) con:

- propósito del archivo,
- actividad actual,
- principios de conservación,
- proceso de incorporación y preservación de piezas,
- roadmap público,
- situación actual de la exposición física,
- presentación breve de las personas impulsoras del proyecto.

La landing `/vender-videojuegos-pc-antiguos/` se amplía además con información específica para donantes: procedencia, catalogación, conservación física, preservación digital y situación actual de la colección.

La navegación principal, el sitemap, las páginas generadas y los datos estructurados se actualizan automáticamente desde `generar_web.py`.

---


# Fase 14 — Últimas incorporaciones

La Fase 14 incorpora una fecha documental de entrada al archivo mediante el campo obligatorio `fecha_incorporacion`, utilizada para construir una vista de novedades sin duplicar el catálogo.

- `fecha_incorporacion` admite `YYYY-MM-DD` o cadena vacía para fichas históricas sin fecha documentada.
- El dato es independiente de `num` y de la publicación en Instagram/redes sociales.
- La portada muestra hasta 6 **Últimas incorporaciones al archivo** cuando existen fechas reales.
- `/incorporaciones/` muestra únicamente las 24 incorporaciones más recientes, sin paginación ni histórico acumulativo.
- Las incorporaciones se ordenan estrictamente por `fecha_incorporacion`, de más reciente a más antigua; a igualdad de fecha se conserva el orden de `juegos.json`.
- Las fechas futuras se excluyen de las vistas de novedades y quedan señaladas por el validador para su corrección.
- Las fichas individuales muestran **Incorporado al archivo** cuando la fecha está documentada.
- El sitemap incluye únicamente la ruta canónica `/incorporaciones/` cuando existen registros fechados.
- El validador comprueba formato ISO, fechas calendáricamente válidas y avisa si se registra una fecha futura.

Las 1.562 fichas existentes se migran con `fecha_incorporacion: ""` para no fabricar fechas históricas que el archivo no puede acreditar. A partir de esta fase, la fecha debe documentarse en las nuevas incorporaciones reales.

---


# Fase 15 — Procedencia y trazabilidad pública

La Fase 15 añade el campo obligatorio `procedencia` para documentar cómo llegó al archivo el ejemplar físico concreto y, cuando existe autorización, reconocer públicamente a la persona o entidad de origen.

- `tipo`: Compra, Donación, Cesión, Intercambio, Colección fundacional, Otro o vacío cuando no se conoce.
- `nombre_publico`: nombre, alias o denominación autorizada para publicación; puede quedar vacío.
- `redes.instagram` y `redes.x`: aceptan `@usuario`, usuario sin `@` o URL completa. `redes.facebook` acepta URL completa (recomendada) o alias simple.
- Es válido publicar una procedencia únicamente con una red social y sin nombre público.
- La ficha muestra la procedencia solo cuando existe algún dato documentado.
- Las redes se renderizan como enlaces externos seguros y no generan taxonomías ni páginas de donantes.
- Para las fichas históricas se utiliza la estructura vacía; no se inventa una procedencia.
- **Privacidad:** `juegos.json` es un fichero público. No se debe guardar en él un nombre privado para ocultarlo después con CSS o lógica de presentación. Solo se registra identidad que pueda publicarse.

Ejemplo:

```json
"procedencia": {
  "tipo": "Donación",
  "nombre_publico": "",
  "redes": {
    "instagram": "https://www.instagram.com/usuario/",
    "facebook": "",
    "x": "https://x.com/usuario"
  }
}
```

---

# Licencia

El código y estructura del proyecto pertenecen a PC Game Archive.

Las imágenes, logotipos y materiales físicos documentados pertenecen a sus respectivos propietarios y se utilizan únicamente con fines documentales, históricos y de preservación.

---

# Contacto

Web:

https://www.pcgamearchive.org

Instagram:

https://www.instagram.com/pc_game_archive/

---

# Fase 16.3 — Apoyo contextual a la conservación de piezas

La Fase 16.3 extiende la infraestructura de sostenibilidad de `/apoyar/` a todas las piezas documentadas del archivo.

- Cada ficha incorpora un bloque **Ayuda a conservar esta pieza** como segunda tarjeta independiente de la columna izquierda, justo debajo de la imagen principal y sus acciones.
- El CTA no enlaza directamente con el proveedor de pago: pasa por `/apoyar/?juego=<slug>` para mantener el contexto dentro de PC Game Archive.
- `/apoyar/` reutiliza `assets/js/search-index.js` para resolver el título real de la pieza sin duplicar datos ni añadir campos a `juegos.json`.
- Cuando existe contexto, la página de apoyo muestra **Estás apoyando la conservación de <título>** y adapta el CTA de Ko-fi.
- Se declara expresamente que las aportaciones ayudan al mantenimiento general del archivo y no quedan asignadas exclusivamente a una pieza concreta.
- GA4 añade `game_support_click` con `game_title`, `game_slug`, `game_num`, `game_format` y `source_page`.
- `support_page_view` y `support_click` conservan sus nombres para mantener continuidad analítica y añaden `support_context` y `game_slug`.
- No se modifica el modelo de datos del catálogo: el apoyo contextual es una capacidad transversal del archivo, no un atributo de cada juego.


### Biblioteca documental escalable (28/11/2026)

`/documentacion/` es el portal de acceso: áreas activas, buscador global y cinco publicaciones recientes. Cada categoría tiene su índice propio, paginación estática de 24 documentos y filtros interactivos. El buscador global (`/documentacion/buscar/`) no se indexa; los índices estáticos y sus páginas sí se incorporan al sitemap. Se conservan las URL de los documentos individuales.

Los metadatos opcionales `facetas` en `documentacion.json` contienen listas de valores documentados (por ejemplo, `tecnologias`, `herramientas`, `formatos_imagen`, `estado`, `temas`). Plataforma, soporte y año se obtienen de las fichas vinculadas cuando están informados. No se inventan datos ausentes. Los índices JavaScript y CSS se generan desde `biblioteca/`; no editar sus copias en `assets/` manualmente. No requiere backend. Los filtros necesitan JavaScript, pero los índices de categorías siguen disponibles sin él.

Validación: `python TEST_DOCUMENTACION_TECNICA.py`, `python TEST_BIBLIOTECA.py` y, con Node.js, `node TEST_BIBLIOTECA_JS.cjs`. Esta última prueba ejecuta la lógica con un DOM simulado; no sustituye la comprobación visual y de navegación en navegador real.


## Información técnica documentada (opcional)

`requisitos_sistema` conserva la transcripción física. `informacion_tecnica` admite cinco bloques opcionales:

- `requisitos`: configuraciones mínimas/recomendadas por modo, CPU (modelo, MHz), RAM, almacenamiento y memoria gráfica en MB, sistemas operativos, gráficos, color, unidad, sonido y periféricos. Omitir valores no declarados.
- `tecnologias`: categoría, nombre, versión y observación.
- `compatibilidad_hardware`: tipo de dispositivo, modelo, estado documentado y observación; distingue incompatibilidad, solo software y limitaciones.
- `caracteristicas`: nombre y valor y/o resoluciones estructuradas (ancho/alto).
- `fuentes`: identificador local, tipo, nombre, soporte, idioma, fecha del documento, versión del juego y referencia cuando se conozcan.

Cada registro de los cuatro primeros bloques debe señalar `fuente` (ID existente en `fuentes`) y puede incluir `seccion`. La fecha del documento y la versión documentada no son la fecha de lanzamiento ni la revisión física de la edición. No inventar valores. Las fichas sin datos técnicos no necesitan el bloque. El generador presenta la información en HTML y la añade al índice de búsqueda general, sin introducir filtros ni afirmar compatibilidad probada. El piloto es Gabriel Knight 3 (Big Box), a partir de Readme.txt y EULA.txt del CD 1.


## Servicios de preservación y compatibilidad

La página `/servicios/` recibe consultas y ofrece orientación sobre copias de seguridad propias, soportes antiguos, compatibilidad y entornos personalizados. No ofrece pagos, precios, descargas de juegos ni copias del máster. La evaluación de cada consulta precede a cualquier compromiso.

Accesos desde navegación, portada, contacto y fichas individuales (`/servicios/?juego=<slug>`). El contexto solo se muestra si el slug corresponde a una ficha existente, y el asunto del correo se genera a partir del título del catálogo. Los canales oficiales se configuran mediante `CONTACT_EMAIL` y `CONTACT_SOCIAL` del generador: correo, Instagram y Threads. No se publica X hasta disponer del enlace oficial.

Eventos GA4: `servicios_game_click` al acceder desde una ficha, `servicios_email_click` al pulsar el correo y `servicios_social_click` al pulsar Instagram/Threads. Se incluyen canal (cuando procede), página de origen y slug de juego si se conoce. No se registran mensajes ni datos del remitente. Las métricas son clics, no solicitudes efectivamente enviadas. En localhost no se envían estos eventos.

Pruebas: `python TEST_SERVICIOS.py`, `node TEST_SERVICIOS_JS.cjs` (después de ejecutar `python generar_web.py`). La fotografía de portada procede de una incorporación real ya publicada en el archivo.
