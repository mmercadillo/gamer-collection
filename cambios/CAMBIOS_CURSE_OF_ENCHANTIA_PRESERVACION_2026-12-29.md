# Curse of Enchantia (Big Box) — preservación local y contraste de referencia (29/12/2026)

- Registro interno, evidencias específicas, transcripciones de log y mapa, manifiesto y contraste sectorial; documento público revisado y aceptado por el operador y enlazado desde la ficha mediante documentacion.json.
- Ficha #000006: transcripción de la etiqueta exclusivamente en requisitos_sistema; resumen de preservación parcial y conjunto consolidado. Sin informacion_tecnica ni novedades nuevas: custodia verificada y fase de preservación cerrada; todavía no se han realizado pruebas de ejecución.
- Procedimiento de disquetes v0.21: contenedores ZIP con extensión IMA y tratamiento documentado de conjuntos de referencia de procedencia mixta.
- No se incluyen imágenes del juego, ejecutables, archivos de partidas o paquetes de distribución. La adquisición externa sigue identificada explícitamente y la custodia en destino queda acreditada.

## Comprobaciones

- Esquema JSON de la ficha #000006 validado; únicamente se modificaron sus campos requisitos_sistema y preservacion.resumen. Novedades intactas.
- Regeneración completa correcta: 1.648 fichas, 45 documentos, 59 novedades.
- Enlace ficha ↔ documento, índice por videojuego, URL canónica y sitemap comprobados.
- Suite Python: 62/64 pruebas superadas. Las dos aserciones fallidas se reproducen sin cambios sobre el ZIP base: TEST_SAM_MAX_PORTABLE espera que video_intro sea false pese a que la base ya acredita el vídeo; TEST_SERVICIOS espera 1.646 juegos, pero el catálogo base contiene 1.648. No se modifican pruebas ni datos ajenos a esta incorporación.
- La entrega incluye todos los archivos del ZIP base y el resultado de la generación web; no se incluyen imágenes sectoriales ni otros activos de software comercial.

## Cierre de custodia (29/12/2026)

- El operador revisó y aceptó la documentación y depositó el máster consolidado. El cotejo SHA-256 posterior confirma 7/7 archivos en PCGA-MASTER-01. Se incorpora la salida transcrita, se actualizan ficha, índice y documento; el estado del soporte 02 permanece parcial. Compatibilidad y copia de seguridad independiente siguen pendientes.
- Regeneración posterior al cierre comprobada: 1.648 fichas, 45 documentos, 59 novedades; vínculos, sitemap y estado de custodia en las páginas verificados. Suite Python: 62/64, mismas dos aserciones preexistentes.
