# Maquetación documental — 29/11/2026

Base: `pcgamearchive_win95_guia.zip`. Se modifica el generador, no únicamente el HTML generado.

- Plantilla común de los 29 documentos: clases `documentation-article-page` y `documentation-article`.
- Corrección de la asimetría causada por el límite de 900 px aplicado únicamente a párrafos alineados a la izquierda.
- Eje centrado común, envolvente de 1120 px, texto de hasta 90ch centrado, recursos técnicos de ancho disponible. Márgenes adaptativos y jerarquía tipográfica.
- Tablas con cabecera, separación de filas, padding y desplazamiento horizontal local; código con fondo neutro y desplazamiento horizontal; capturas sin deformación ni ampliación forzada.
- No se cambia el contenido Markdown, los metadatos, el catálogo, las rutas ni la biblioteca. Sitemap idéntico byte a byte.
- Generación: 1625 juegos, 39 novedades, 29 documentos. TEST_DOCUMENTACION_TECNICA.py: 12 pruebas correctas. TEST_BIBLIOTECA.py: escenarios de 1000, 3500 y 10000 documentos correctos.
- Verificación de maquetación mediante Chromium con HTML y CSS locales inyectados (navegación directa bloqueada en el entorno); no equivale a una prueba de despliegue ni de carga real de imágenes.

- Comprobaciones geométricas: 116 combinaciones documento/ancho; 0 incidencias detectadas.
