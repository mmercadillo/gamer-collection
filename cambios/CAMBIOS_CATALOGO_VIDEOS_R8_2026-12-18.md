# R8 — Portadas de vídeo y contador en vertical

- El contador conserva la altura del bloque introductorio y presenta el número grande sobre el texto, ambos centrados.
- El generador busca por slug exacto una imagen en miniaturas-youtube (PNG, JPG, JPEG o WebP).
- Genera automáticamente versiones WebP de hasta 1280 × 720 en assets/video-posters si Pillow con WebP está disponible. Si no, copia el original sin convertir; no añade dependencias obligatorias. No modifica los originales.
- La portada se comparte entre el listado, la página individual de reproducción, la ficha documental, VideoObject y sitemap-videos.xml.
- Si no existe coincidencia exacta se conserva la imagen documental anterior. Blade Runner Jewel Case no coincide con la miniatura Big Box; no se cruzan ediciones.
- 12 de 13 introducciones con coincidencia. Las 12 portadas WebP ocupan aproximadamente 1,1 MB en total.
- 10 pruebas del catálogo audiovisual y fichas documentales superadas. Generación completa (1646 fichas) y comprobaciones en Chromium a 1440, 1024, 801, 800, 390 y 320 px.
- La prueba histórica de servicios sobre el número total de fichas ya esperaba 1645 en R7, cuando el catálogo contenía 1646; no se ha modificado ese test ni el catálogo.
