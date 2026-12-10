# Corrección del ancho documental — 29/11/2026

Base: pcgamearchive_win95_maquetacion.zip.

Se elimina el límite de 90ch y el centrado por márgenes automáticos de párrafos, listas, citas y encabezados en `.documentation-article`. Todos estos bloques ocupan el 100% del ancho interior del artículo, alineados con código y tablas. Se conserva el ancho máximo del contenedor y el escalado proporcional de las imágenes, sin forzar su ampliación.

Validación: generación completa (1625 juegos, 39 novedades, 29 documentos), 12 pruebas de documentación correctas. Chromium: 5936 comprobaciones de bordes de bloques en 29 documentos a 1440, 768, 390 y 320 px; sin diferencias superiores a 1 px ni desbordamiento horizontal de página. La navegación directa a archivos locales fue bloqueada; se utilizó el HTML de los artículos y CSS generados, insertados en Chromium, con imágenes locales disponibles embebidas. Pendiente revisión visual en servidor local real.
