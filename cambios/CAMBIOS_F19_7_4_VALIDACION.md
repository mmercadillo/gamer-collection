# F19.7.4 — Validación de la biblioteca documental

Fecha: 03/12/2026. Base oficial: `pcgamearchive.zip`, 1.656 entradas. SHA-256: `08F200603A66B32C086BE3D96256347BFC30D9A6174AD3E1F667328462DD3F9E`.

## Resultados

- F19.7.1–F19.7.3 aceptadas por el operador.
- Generación aislada correcta: 1.630 videojuegos, 29 documentos, 40 novedades.
- 20 pruebas Python superadas; comprobación de procedencia F15 y prueba JavaScript de biblioteca (DOM simulado, 10.000 registros) correctas.
- Sitemap generado y oficial: 2.263 URL únicas en ambos, conjuntos idénticos. El sitemap oficial contiene 2.761 referencias de imágenes; la generación aislada no las recupera porque faltan las fotografías del catálogo. Se conserva el sitemap oficial sin modificación.
- Portada, videojuegos, ejecución, metodología y búsqueda: canonical correcto, un H1 por página, enlaces documentales contrastados con el sitemap (exceptuada búsqueda).
- Chromium: HTML y CSS locales cargados directamente, sin scripts, a 360, 768 y 1.440 px; las cinco páginas no presentan desbordamiento horizontal en las 15 comprobaciones. No equivale a una navegación real ni acredita imágenes o interacción en navegador: el entorno bloquea navegación HTTP local y file://. La prueba JavaScript se ejecutó por separado.

## Cierre

No se requieren cambios funcionales a partir de las comprobaciones realizadas. Se actualiza exclusivamente el seguimiento documental. Pendiente aceptación final del operador y actualización del ZIP oficial. Validar visualmente en navegador real con fotografías y recursos completos; no regenerar el sitemap en un entorno sin las imágenes. F19.6 continúa abierta para los pilotos de videojuegos. No se declaran nuevas pruebas de laboratorio.
