# Captación de consultas de servicios — 29/12/2026

## Objetivo

Aumentar las solicitudes de orientación técnica y preservación mediante la página `/servicios/`, conservando las cuatro líneas existentes y la identidad visual de PC Game Archive. No se amplía la oferta ni se introducen precios, cobros o donaciones.

## Cambios

- Cabecera compacta, con llamada inmediata a solicitar ayuda y acceso a los casos reales. Se conserva el cartel institucional, su imagen social y la URL canónica.
- Cuatro servicios con enlaces que preseleccionan el tipo de consulta.
- Formulario guiado en el navegador: tipo de ayuda, videojuego y edición, soporte y sistema actuales opcionales y descripción del problema. Desde una ficha del catálogo se precarga el juego validado mediante el índice existente.
- El formulario prepara un borrador de correo que el usuario puede revisar, abrir en su cliente de correo o copiar. El sitio no remite automáticamente la consulta, no tiene un backend ni guarda los datos introducidos. Se mantienen los enlaces directos de correo e Instagram/Threads, incluso sin JavaScript. No se solicitan archivos ni credenciales.
- Tres referencias documentales existentes: Curse of Enchantia (preservación), Sam & Max Hit the Road (DOSBox Staging) y Blade Runner (ScummVM). No representan encargos de clientes ni garantizan resultados equivalentes.
- Se conserva el compromiso sobre procedencia legítima de archivos y soportes, propiedad intelectual y ausencia de descargas de juegos.

## Medición GA4

Se mantienen `servicios_game_click`, `servicios_email_click` y `servicios_social_click`. Dos nuevos eventos: `servicios_consulta_preparada` (borrador preparado) y `servicios_consulta_copiada` (copia completada). Parámetros: `service_type` (categoría controlada), `source_page` y `game_slug` (solo un juego validado en el catálogo, si procede). No se incluyen textos de consulta ni datos escritos por el usuario. En modo local se respeta la desactivación de Analytics. Los eventos reflejan intención, no recepción efectiva del correo; contabilizar aparte las consultas recibidas.

## Validación

- Generación completa en directorio de pruebas, correcta: 1.648 juegos, 46 documentos y 60 novedades. El HTML de servicios y la hoja CSS entregados coinciden byte a byte con los generados.
- 16 pruebas Python (servicios, portada, fichas documentales y fecha de actualización) y pruebas JS simuladas de contexto, selección de servicio, validación, privacidad, correo, copia y GA4 opcional, correctas. Se corrige el test antiguo que exigía exactamente 1.646 juegos: esa cifra ya no es válida en la base actual.
- No se ha enviado ninguna consulta ni probado con un cliente de correo real. El entorno de trabajo no ha permitido una comprobación visual en Chromium; queda por comprobar la apariencia en el navegador de despliegue, especialmente móvil.
- Se mantienen sin cambios el catálogo, las novedades, los registros e índices documentales, el sitemap y el resto de páginas generadas de la base recibida.

## Pendiente, fuera de este cambio

- Campaña de captación en redes y actualización del prompt editorial cuando se acuerde.
- Posible incorporación de BTC y XRP, tras definir las condiciones de cobro. No se han publicado direcciones de wallets ni integrado métodos de pago.
