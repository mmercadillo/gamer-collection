# Evolutivo: fichas documentales — 2026-12-18

## Objetivo

Poner las fotografías de la edición física al principio de la ficha y preparar el diseño para el crecimiento de información técnica, preservación y compatibilidad sin comprometer el contenido, la identidad visual o el SEO.

## Cambios

- Título y número de ficha al inicio, seguidos de formato/plataformas y navegación contextual por anclas. Las series se conservan en Datos de la edición, sin duplicarlas en la cabecera.
- Galería documental antes que descripción y documentación; en escritorio, fotografía principal y miniaturas verticales junto a los datos catalográficos. En pantalla estrecha, miniaturas horizontales y datos debajo.
- Miniaturas seleccionables, imagen ampliable mediante un diálogo nativo, navegación anterior/siguiente, flechas de teclado, Escape y gestos táctiles. La mejora es progresiva: sin JavaScript, los enlaces permiten abrir fotografías originales en otra pestaña.
- Conservación de la imagen principal, rutas originales, alt y fallback de portada. La galería solo enumera recursos físicamente inventariados; no presupone extensiones ni cantidad de fotografías. Las miniaturas reutilizan los ficheros originales, sin generar derivados ni recortar las fotografías.
- Descripción, contenido de la edición, introducción original (si existe), requisitos, información técnica y documentación se presentan en bloques independientes. El menú solo muestra los bloques disponibles.
- Se mantienen los textos, enlaces y atributos de medición de apoyo y servicios, con ubicación inferior. También los enlaces a Instagram/catálogo y juegos relacionados.
- CSS acotado a las fichas y JavaScript exclusivo de la galería. El generador escribe ambos assets automáticamente.
- No se modifica juegos.json, json_schema.json, novedades.json, documentacion.json ni el contenido fuente. No se toca el sitemap ni sus funciones de generación.

## Instalación / revisión local

Este ZIP es el proyecto completo **con la misma convención de exclusión de recursos multimedia y fichas generadas** que el ZIP de entrada. No contiene fotografías piloto ni versiones parciales de juegos.

1. Mantener una copia de seguridad o rama Git.
2. Integrar el contenido de la carpeta pcgamearchive en el repositorio local, conservando el directorio juegos/ (incluidas las carpetas img/), los MP4 y demás recursos multimedia que no están en el ZIP. No sustituir el repositorio completo por una carpeta vacía.
3. Ejecutar desde la raíz, donde están juegos.json y las imágenes:
   `python generar_web.py`
4. Servir localmente con `python -m http.server 8000` y revisar, entre otras:
   - /juegos/blade-runner-bigbox/
   - /juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/
   - /juegos/dreamweb-bigbox/
   - /juegos/vampire-the-masquerade-redemption-bigbox/
5. Comprobar reproducción de MP4 (no incluidos en la base), imágenes, enlaces y consentimiento de despliegue. Publicar solo después de validar la versión local.

## Verificación de regresiones

- Generación completa: 1.646 registros, 1.643 fichas HTML distintas, 39 documentos y 54 novedades. La lógica existente evita sobrescribir URLs duplicadas.
- Comparación entre generador original y actualizado con el mismo inventario de imágenes de prueba: 1.643 fichas, sin diferencias de título, descripción, metadatos de edición, imagen principal, enlaces de cabecera ni enlaces únicos del contenido. Anclas internas válidas. JSON-LD y metadatos SEO idénticos.
- sitemap.xml, robots.txt, JS del catálogo e índice de búsqueda idénticos en ambas generaciones.
- Pruebas en Chromium con las fotografías originales publicadas de Blade Runner, Gabriel Knight 3, DreamWeb y Vampire, anchos de 1440, 390 y 320 px: selección, ampliación, flechas, Escape y ausencia de desbordamiento horizontal. Revisión visual en escritorio y móvil.
- Cuatro pruebas unitarias nuevas en TEST_FICHA_DOCUMENTAL.py (todas pasan), incluyendo navegación condicional, enlaces de imágenes sin JS, siete fotos y sitemap.
- Suite Python: 38 de 39 pasan. Se mantiene una prueba previa desactualizada: TEST_SERVICIOS.py espera una cantidad fija de 1.645 registros, pero la base recibida ya contiene 1.646. No se ha modificado el catálogo ni esa prueba ajena al evolutivo.
- Las pruebas no reproducen vídeos reales ni envían eventos a GA4 de producción; se han preservado los atributos de seguimiento y el marcado.
