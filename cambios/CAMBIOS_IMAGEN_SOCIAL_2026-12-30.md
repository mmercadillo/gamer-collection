# Imagen social corporativa — 30/12/2026

- Corregido el origen del problema en `generar_web.py`: las páginas sin una imagen social específica usaban `no_disponible.png` en Open Graph y Twitter Cards.
- Se reutiliza `banner_youtube_2560x1440.png`, el banner corporativo existente y sin referencias a una red social concreta, como imagen social general del sitio. Se indica su tipo PNG, dimensiones reales (2560 × 1440) y texto alternativo.
- La portada y las otras páginas HTML del ZIP que utilizaban el placeholder social quedan actualizadas; las páginas con una imagen propia mantienen sus metadatos. Las imágenes de las fichas, sus fallbacks visuales, datos estructurados y sitemaps no se modifican.
- El generador resuelve la URL absoluta a partir de la canonical y la profundidad de la página, y copia el banner cuando se usa un directorio de salida distinto.
- Pruebas: `python -m unittest TEST_IMAGEN_SOCIAL TEST_TARJETAS_PORTADA TEST_SERVICIOS TEST_FICHA_DOCUMENTAL`. Regenerar normalmente en el repositorio de despliegue, con el directorio real `juegos/` y las fotografías originales disponibles. El ZIP de proyecto sigue excluyendo ese directorio como su versión de origen.
- Tras desplegar, Threads puede seguir mostrando temporalmente la imagen anterior por caché de previsualizaciones.
