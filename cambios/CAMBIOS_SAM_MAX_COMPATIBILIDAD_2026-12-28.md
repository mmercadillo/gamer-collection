# Sam & Max Hit the Road (Big Box) — cierre documental de compatibilidad (28/12/2026)

- Confirmación del depósito y verificación del máster de siete disquetes; actualización del expediente y documento de preservación del 25/12/2026.
- Registro interno de ejecución, guía pública reproducible y lanzador BAT textual, en su versión validada con arranque directo.
- Referencia DOSBox Staging 0.83.0, anfitrión Windows 10 Pro 22H2 x64, compilación 19045, validación funcional, traslado, restauración (900 archivos, 899 cotejados, cero errores) y custodia con SHA-256 coincidente.
- Actualización de la ficha, índice documental y entrada de novedades. No se marca una introducción en vídeo porque no se ha acreditado su publicación.
- No se incorpora el RAR interno, imágenes IMA, ejecutables comerciales ni archivos de partidas. No se afirma que se haya probado otro anfitrión o copia de seguridad independiente.

## Comprobaciones

- Regeneración completa correcta: 1.648 fichas, 44 documentos y 59 novedades.
- La ficha de Sam & Max enlaza los dos documentos; rutas, canónicas, índices y sitemap comprobados mediante regresión específica (3/3).
- Se adapta una aserción de la prueba de servicios a una novedad aislada para no depender de que una entrada histórica permanezca en la ventana móvil de las últimas noticias de portada. No se modifica la portada ni su generador.
- Suite Python: 62/63 pruebas superadas; la única pendiente es la aserción histórica de `TEST_SERVICIOS.py::test_news_and_catalog_unchanged`, que espera 1.646 juegos cuando la base suministrada ya contiene 1.648. No se modifica esa comprobación ni otros datos del catálogo.
- El validador general reproduce los resultados de la base sin cambios (798 errores, 1.696 avisos y 2 informaciones), correspondientes a datos históricos ajenos a esta incorporación; no se realiza una limpieza global del catálogo.

## Revisión documental r2

- Se incorpora la observación propia del operador: voces digitalizadas en la introducción grabada y conversaciones mediante texto en la edición española de siete disquetes.
- Guía y registro interno diferencian este comportamiento de un fallo de sonido; contraste documental con la edición CD-ROM Talkie, sin atribuir pruebas del CD-ROM al laboratorio.
- La ficha amplía `informacion_tecnica.caracteristicas` con dos entradas y fuentes diferenciadas de laboratorio y externas. Los requisitos originales de caja/README, el portable v1.0.0, su hash, las pruebas previas y la entrada de novedades permanecen sin cambios.
- Regeneración completada: 1.648 fichas, 44 documentos y 59 novedades. Pruebas específicas 4/4; validación formal del esquema y fuentes de la ficha correcta. Suite general: 63/64 superadas, con la misma aserción histórica de recuento 1.646/1.648 pendiente.
