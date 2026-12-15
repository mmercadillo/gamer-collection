# Requisitos del sistema — 2026-12-15

- Campo opcional `requisitos_sistema` de tipo string en `json_schema.json`.
- `juegos.json`: ejemplo en DreamWeb (`juegos/dreamweb-bigbox/`), transcrito de la etiqueta física. Se conserva la errata impresa «Joysyick» y se incluye la indicación 3.5" (HD). No se deduce el sistema operativo.
- `generar_web.py`: sección «Requisitos del sistema» antes de «Contenido de la edición», solamente si el texto no está vacío; escape HTML y adición al índice de búsqueda global existente.
- `assets/js/search-index.js`: regenerado.
- Se mantiene el alcance del ZIP original, que no incluye el directorio `juegos/`. Ejecutar `python generar_web.py` sobre el proyecto desplegable para generar las fichas.
- Prueba: generación completa de 1645 entradas; sección presente únicamente en DreamWeb; texto e índice verificados. Comparación de errores JSON Schema antes/después: 772 idénticos. El validador completo presenta 798 errores preexistentes (incluidas comprobaciones adicionales), no corregidos en este cambio.

Procedimiento: recibir nombre/URL y fotografía(s), transcribir los requisitos como un único texto, devolver el campo JSON. Sin taxonomías ni normalización técnica por ahora.
