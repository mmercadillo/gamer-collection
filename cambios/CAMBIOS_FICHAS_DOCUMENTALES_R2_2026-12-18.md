# Evolutivo: fichas documentales — revisión 2 (18/12/2026)

Ajuste visual a petición del usuario tras probar la revisión 1 en una copia aislada.

- Las miniaturas pasan a una única banda horizontal inmediatamente debajo de la fotografía principal en escritorio, tablet y móvil. La banda permite desplazamiento horizontal cuando no caben todas.
- En escritorio (más de 900 px), galería y datos de edición ocupan la misma altura natural de la fila, determinada por el bloque más alto. No se fija una altura absoluta ni se alteran las proporciones de las imágenes. Se mantiene la relación de anchuras 60/40 para destacar la galería.
- Se limita la altura de la imagen principal en escritorio a 410 px y se mantienen las miniaturas compactas en escritorio/tablet; ampliación y navegación siguen funcionando como en R1.
- Hasta 900 px las tarjetas se apilan y conservan su altura natural. No se crean espacios artificiales para igualarlas.
- No se cambia el HTML de las fichas, el JavaScript de la galería, los JSON, los datos catalográficos ni las funciones SEO.

Verificación:
- Regeneración completa de 1.646 registros.
- Cuatro pruebas Python de ficha documental correctas.
- Pruebas de navegador en cuatro fichas reales (Blade Runner, Gabriel Knight 3, DreamWeb y Vampire), una sin imágenes y otra con ocho imágenes. Se comprobaron seis tamaños de ventana (1440, 1024, 901, 900, 390 y 320 px), igualdad de altura en escritorio, apilado en móvil, miniaturas horizontales, selección y ampliación, y ausencia de desbordamiento de página. Se revisó visualmente Blade Runner en escritorio y móvil. También se limita la anchura de las miniaturas de tablet.
- Se mantienen los requisitos de instalación y validación de la revisión 1. Conservar las carpetas multimedia originales y regenerar en la copia aislada con `python generar_web.py`.
