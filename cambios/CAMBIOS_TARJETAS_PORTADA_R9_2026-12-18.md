# R9 — Tarjetas compactas de la portada

- Tarjetas de juegos en portada con fotografía y título completo, sin género, etiquetas de formato/plataforma ni fecha adicional en el bloque de últimas incorporaciones.
- Alturas uniformes por cuadrícula; los títulos largos pueden ocupar varias líneas sin truncarse. No se modifican las fotografías.
- El HTML inicial y el JavaScript de búsqueda/scroll infinito usan el mismo modo compacto, limitado a las cuadrículas de portada señaladas con data-compact-cards.
- Las fichas, el catálogo paginado, las páginas temáticas, las últimas incorporaciones en su página propia y sus metadatos conservan el diseño y contenido originales. No se modifican juegos.json, el índice de búsqueda, los filtros ni los sitemaps.
- 15 pruebas automatizadas superadas; generación de 1646 fichas. Chromium: comprobadas siete anchuras (1440, 1024, 801, 800, 540, 390, 320), igualdad de altura, scroll de 24 a 48 tarjetas, búsqueda y página paginada, además del HTML sin JavaScript. A 320 px existe un desbordamiento de un enlace ajeno a las tarjetas, idéntico al de R8; no se modifica en esta revisión.
