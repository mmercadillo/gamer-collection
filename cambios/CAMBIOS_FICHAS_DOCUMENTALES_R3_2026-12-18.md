# Evolutivo: fichas documentales — revisión 3 (18/12/2026)

## Ajustes de presentación

- Se eliminan las etiquetas de formato/plataformas situadas bajo el título; se conservan sus metadatos y enlaces únicos en Datos de la edición.
- El bloque Introducción original se presenta inmediatamente después de la fila Galería / Datos de la edición y antes de la descripción. Su enlace de navegación contextual sigue el mismo orden. Solo aparece cuando el catálogo declara el vídeo publicado.
- En escritorio, el reproductor de la ficha tiene una anchura máxima de 400 px y se presenta junto al texto documental, con enlace a la página de reproducción individual. En móvil se apila y se adapta a la anchura disponible. No se toca el reproductor de las páginas dedicadas de vídeo.
- Se mantienen el MP4, póster, controles nativos, preload="none", atributos de medición GA4 y VideoObject originales. No se altera currentTime desde los scripts del sitio.
- Pequeño ajuste del ancho de las etiquetas catalográficas en pantalla estrecha para evitar partir "Desarrollador" por la última letra.
- No se modifica juegos.json, el esquema, el inventario de fotografías, las rutas de vídeos ni la documentación publicada.

## Reproducción local: saltos hacia delante y atrás

El usuario confirmó que la incidencia ocurre al probar con `python -m http.server`. Se comprobó con el vídeo original de Gabriel Knight 3 (MP4 de 27.687.470 bytes):
- El servidor estándar local devuelve 200 y el fichero entero ante una petición de 1.024 bytes mediante Range.
- El servidor publicado responde 206, Accept-Ranges: bytes y Content-Range: bytes 1048576-1049599/27687470 a esa misma petición.
- El código de seguimiento de vídeo lee currentTime, no lo escribe.

Se incorpora `servidor_local.py`, sin dependencias externas, pensado exclusivamente para pruebas locales. Atiende peticiones de rango único a MP4 (incluidos rangos abiertos, sufijos, 416 y If-Range) y conserva el comportamiento del servidor estándar para el resto del sitio. Solo escucha en 127.0.0.1. No es un servidor de producción ni cambia el sitio publicado.

Desde la copia aislada:
1. Mantener los directorios multimedia originales al integrar el ZIP.
2. `python generar_web.py`
3. Detener el servidor anterior con Ctrl+C.
4. `python servidor_local.py 8000`
5. Abrir http://127.0.0.1:8000/ y revisar la ficha y los controles de vídeo.
Si se sirve otro directorio de salida, indicar `--directory RUTA`.

## Validación

- Generación de 1.646 registros y 1.643 fichas HTML distintas. Comparación de las 1.643 fichas con la base original: sin pérdida de enlaces internos únicos, títulos, descripciones, datos de edición ni cambios de imagen principal, metadatos SEO o JSON-LD. sitemap.xml y robots.txt idénticos.
- 24 comprobaciones visuales/funcionales en Chromium (cuatro fichas, seis anchuras 1440, 1024, 701, 700, 390 y 320 px): orden, tamaño del reproductor y ausencia de desbordamiento de página. Se revisó visualmente el bloque en escritorio y móvil.
- Reproducción del MP4 real de Gabriel Knight 3 en Chromium con el nuevo servidor local: duración 210,83 s; saltos a 158,12 s, 42,17 s y 189,75 s (75%, 20%, 90%) correctos; respuestas HTTP 206. El fichero de vídeo de prueba no se incluye en el ZIP.
- 10 pruebas unitarias específicas completadas correctamente, incluidas las cinco nuevas pruebas HTTP y la prueba de orden/conservación del vídeo.
- Se conserva el problema preexistente de TEST_SERVICIOS.py documentado en R1: espera un número fijo de registros distinto del recibido. La base no ha cambiado.

El ZIP mantiene la misma convención de la R1/R2: proyecto completo, sin carpetas img/ de las ediciones ni MP4, y sin las fichas generadas de juegos/. Se recomienda regenerar localmente antes de publicar.
