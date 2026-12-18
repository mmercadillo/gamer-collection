# Evolutivo: catálogo audiovisual — revisión 4 (18/12/2026)

## Objetivo

Aprovechar mejor el ancho de la página de vídeos, ordenar las introducciones como pidió el usuario y preparar el catálogo para el crecimiento futuro hasta el conjunto del archivo.

## Cambios

- Cuatro columnas en escritorio (>1100 px), tres entre 801 y 1100, dos entre 521 y 800, una hasta 520 px. Tarjetas compactas; ficha y título en líneas separadas, reproductores alineados por fila y enlace directo a la página individual.
- Orden numérico ascendente de las fichas numeradas. Las #000000 (y cualquier registro sin número válido) se colocan al final en orden alfabético por título, sin distinguir acentos/mayúsculas; desempate estable por ruta. Se conserva la ficha #000000 y se cuenta su introducción publicada.
- Una introducción por ruta válida y publicada (campo video_intro=true). No se generan vídeos inexistentes ni se altera la declaración editorial del catálogo. La comprobación de la presencia física del MP4 sigue siendo responsabilidad del despliegue, pues los MP4 se distribuyen aparte del ZIP.
- Paginación estática automática de 48 vídeos por página (12 filas de cuatro en escritorio); no aparece mientras quepan todos en una página. Enlaces HTML reales, navegación superior e inferior, canonicals separados y adición de páginas paginadas al sitemap general cuando existan. Las páginas individuales de reproducción siguen siendo las del sitemap audiovisual.
- Ajuste del margen de la cabecera en móvil y reducción de texto repetido, conservando el enlace al canal de YouTube.
- Se mantienen los poster, MP4, controles nativos, preload="none", atributos de medición GA4, enlaces a fichas, URLs individuales, servidor local de R3 y todos los datos del proyecto.

## Estado actual y comprobaciones

- 13 vídeos existentes: 10 con ficha numerada, seguidos de Blade Runner, Loom y The Secret of Monkey Island (#000000, por título).
- Regeneración del catálogo completo: 1.646 registros. Los sitemaps general y audiovisual son idénticos a los de la base con el mismo inventario actual; ninguna página paginada es necesaria todavía. Se verificó por comparación normalizada que las 13 páginas individuales de vídeo y la página del catálogo de juegos no cambian.
- Prueba de escalabilidad aislada: 1.700 vídeos simulados, 36 páginas, 1.700 rutas distintas, orden correcto y máximo 48 por página.
- Navegación paginada probada en Chromium en escritorio/móvil con JavaScript desactivado; regreso a página anterior, enlaces y orden correctos.
- Comprobación en Chromium en 11 anchos (1440, 1101, 1100, 1024, 801, 800, 700, 521, 520, 390 y 320 px): columnas esperadas, orden correcto, reproductores alineados por fila, sin desbordamientos. Revisión visual con las fotografías originales en escritorio y móvil. Salto al 75 % del vídeo real de Gabriel Knight 3 desde el catálogo mediante servidor_local.py correcto.
- 14 pruebas específicas de catálogo audiovisual, ficha documental y servidor local correctas (4 nuevas). Se mantiene el fallo preexistente ajeno al evolutivo de TEST_SERVICIOS.py documentado en R1.
- No se cambian juegos.json, el esquema, novedades.json, documentación ni archivos multimedia.

## Instalación

Proyecto completo sobre revisión 3. Conservar directorios de imágenes y vídeos de la copia local. Se entrega también el índice audiovisual generado de los 13 vídeos actuales; es necesario regenerar para adaptar el inventario a los recursos reales:

`python generar_web.py`

`python servidor_local.py 8000`

Revisar http://127.0.0.1:8000/videos/ antes de desplegar.
