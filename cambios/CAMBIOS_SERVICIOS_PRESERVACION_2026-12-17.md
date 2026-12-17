# Servicios de preservación y compatibilidad — 17/12/2026

- Nueva página informativa `/servicios/`, con fotografía de una incorporación real ya publicada, cuatro áreas de orientación técnica y contacto por correo, Instagram y Threads.
- Enlace desde navegación, portada, contacto y fichas con contexto de juego validado mediante el índice del catálogo. Las consultas son informativas y no se ofrecen descargas, pagos ni precios.
- Canonical, metadatos sociales, WebPage/BreadcrumbList, sitemap y diseño adaptable. Redes y email centralizados en constantes del generador.
- Eventos GA4: servicios_game_click, servicios_email_click y servicios_social_click; sin duplicar los eventos generales para esos enlaces, sin registrar mensajes ni datos personales. No se mide en localhost.
- Pruebas automáticas de generación, enlaces, canonical, sitemap y comportamiento del JavaScript en entorno simulado.
- No se modifica la ficha de ningún juego ni el esquema, ni las novedades. Se conserva la estructura del ZIP de origen que excluye juegos/ y las imágenes de fichas; regenerar con los recursos reales en el equipo de despliegue. El sitemap suministrado conserva sus imágenes y añade la nueva URL.

- Ajuste de portada: los anuncios de venta/donación y servicios comparten una cuadrícula de dos columnas antes de la presentación del archivo; una columna en móvil, con botones alineados y ambos ocultos en modo búsqueda.

- Simetría visual de los anuncios de portada: borde fino uniforme sin bisel, antetítulos con idéntico espaciado, título de servicios más breve y botones de igual anchura.

- Cierre de la campaña: cartel institucional generado para PCGA optimizado en WebP, proporción vertical intacta en escritorio y móvil; alt y metadatos sociales específicos, imagen en sitemap. Se incorpora el anuncio destacado acordado (223 caracteres) y el prompt maestro de RRSS.
