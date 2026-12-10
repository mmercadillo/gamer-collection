# PCGA-WIN95 — publicación de la guía técnica

Fecha: 29/11/2026. Base: `pcgamearchive.zip` aportado en el proyecto. Entrega completa, lista para regeneración y revisión antes del despliegue.

## Cambios

- Nueva guía transversal `/documentacion/tecnica/windows-95-dosbox-x-portable/`, fuente `documentacion/fuentes/tecnica-windows-95-dosbox-x-portable.md`, 19 capítulos, 17 capturas reales seleccionadas y recortadas (18 referencias, una repetida).
- Registro único en `documentacion.json`, sin asociación artificial a juegos; inclusión automática en biblioteca, buscador documental, metadatos, canonical, JSON-LD, sitemap.
- EV-06 e histórico actualizados para reflejar el MASTER cerrado y los límites de validación. No se añade novedad editorial adicional ni se cambia catálogo, schema, propiedades, novedades ni generador.
- Se conserva la totalidad de los archivos originales. No se incorporan medios, ejecutables propietarios, claves, disco virtual ni RAR maestro. Los perfiles se reproducen como bloques de texto; los hashes originales se registran sin afirmar equivalencia binaria de esos bloques.

## Evidencias y validación

- SHA-256 de ambos perfiles, DXDIAG y LOGO.BMP aportados: coinciden con las entradas del manifiesto. 191 filas, 5.024.181.170 bytes inventariados. Hash del RAR y resultados de restauración y traslado al servidor: comunicados por el laboratorio, no recalculados sobre el RAR ausente.
- Generación completa: 1.625 juegos, 39 novedades, 29 documentos. 12 pruebas de regresión de `TEST_DOCUMENTACION_TECNICA.py` superadas.
- Comprobación específica: una única URL nueva en sitemap, ninguna anterior perdida, sin duplicados; canonical, H1, descripción y dos JSON-LD presentes; 18 referencias a capturas existentes, enlaces internos absolutos resueltos, presencia en índices general/técnico y JS de búsqueda documental. Catálogo, novedades, propiedades y generador idénticos al ZIP de origen.
- Capturas seleccionadas sin pantallas de registro/licencia; se excluye el escritorio anfitrión inferior. Referencias oficiales de DOSBox-X y KB histórica Q148637 consultadas.

## Límites

No se ha desplegado en el servidor público, ejecutado una reconstrucción nueva de Windows 95 ni probado el RAR desde este entorno. Los scripts incluyen algunas comprobaciones defensivas editoriales adicionales; la receta completa no se ha ensayado independientemente como unidad. No se certifica el origen de la ISO o del instalador DirectX, la variante exacta 8.0a, ni compatibilidad universal. Se conservan las advertencias DXDIAG y pendientes de Glide/OpenGL, joystick, CD-DA directo desde unidad vacía, otros anfitriones y derivación PORTABLE. La guía describe la personalización sin redistribuir el logo de arranque ni los medios originales.

Regeneración: `python generar_web.py`. Regresión: `python TEST_DOCUMENTACION_TECNICA.py`.
