# PC Game Archive — Estrategia editorial de Threads

**Versión:** 1.0 · 07/12/2026  
**Estado:** piloto editorial aprobado en principio; ejecución y resultados pendientes.  
**Periodo piloto:** 07/12/2026–03/01/2027 (cuatro semanas completas). Revisión: 06/01/2027.

## 1. Propósito y línea base

Threads es el canal de conversación de PC Game Archive, archivo documental de ediciones físicas de videojuegos de PC. Instagram mantiene su función visual; la web es la referencia documental. La estrategia no sustituye los posts diarios de juegos, las introducciones originales ni la captación de los sábados.

Referencia del análisis GA4 realizado el 06/12/2026 (ventana disponible 06/11–05/12, 30 días, fuentes de referencia identificadas): Threads `l.threads.com / referral`: 84 sesiones, 62 con interacción (73,8 %); Instagram `l.instagram.com / referral`: 2 sesiones, 1 con interacción. Google orgánico: 824 sesiones, 508 con interacción (61,7 %). Son datos de derivación web, no de alcance social; faltan estadísticas nativas de Threads. El tráfico directo puede ocultar visitas sociales y los UTM cambiarán la atribución.

## 2. Pilares editoriales

| Pilar | Código | Propósito | Formato |
|---|---|---|---|
| Pieza diaria | juego | Descubrir una edición y recuperar su memoria | Post habitual con fotografías |
| Memoria colectiva | memoria | Experiencias personales concretas | Texto breve, una pregunta |
| Diario de preservación | preservacion | Mostrar procesos, hallazgos, límites | Texto y foto propia opcional |
| Debate | debate | Historia, tecnología, cultura del formato físico | Una comparación o cuestión |
| Participación | comunidad | Escuchar necesidades y recuerdos de la comunidad | Pregunta abierta concreta |
| Compra y donaciones | captacion | Incorporar material al archivo | Publicación habitual del sábado |
| Introducciones | intros | Memoria audiovisual | Publicación específica cuando exista vídeo autorizado |

## 3. Calendario operativo

Todos los días: pieza diaria según el prompt actual. Las publicaciones adicionales se separan varias horas de ella. Como hipótesis inicial, publicar adicionales alrededor de las 19:00 (hora peninsular); adaptar según Insights y disponibilidad. No publicar por obligación cuando no exista contenido verificable. Si hay una introducción original u otro anuncio importante, puede sustituir una publicación adicional para evitar saturación.

| Día | Actividad adicional | Prompt |
|---|---|---|
| Lunes | Memoria colectiva | `PROMPT_MAESTRO_THREADS_COMUNIDAD.md` |
| Martes | Escucha y respuestas; sin post adicional | — |
| Miércoles | Diario de preservación | `PROMPT_MAESTRO_THREADS_PRESERVACION.md` |
| Jueves | Escucha y respuestas; sin post adicional | — |
| Viernes | Debate histórico, técnico o físico | Comunidad |
| Sábado | Compra/donaciones, sin duplicar la campaña existente | `prompt_post_anuncio_threads` / prompt vigente de captación |
| Domingo | Participación de la comunidad | Comunidad |

Total previsto: 7 piezas + 4 publicaciones editoriales adicionales + 1 de captación por semana (12 si la captación se publica separadamente). Si la captación sustituye la pieza diaria, 11. No aumentar la frecuencia durante el piloto sin revisar resultados y carga.

## 4. Piloto de cuatro semanas

Las ideas son propuestas, no afirmaciones sobre experiencias personales del archivo. Consultar fuentes antes de redactar; si una actividad de preservación no está documentada, sustituirla por un caso acreditado.

| Semana | Lunes: memoria | Miércoles: preservación | Viernes: debate | Domingo: comunidad |
|---|---|---|---|---|
| 07–13 dic | Primer juego de PC comprado con dinero propio | DreamWeb: cinco imágenes consolidadas y el límite de lo que acredita un hash | ¿Qué daba más guerra, configurar sonido o memoria en DOS? | Manual que aún conservas |
| 14–20 dic | Recuerdo de cambiar disquetes durante la instalación | Lode Runner: conservar también el audio CDDA, según documentación | ¿Manual impreso o referencia digital? | Qué juego o edición falta por documentar |
| 21–27 dic | Juego de PC recibido como regalo | Indiana Jones: imágenes de disquetes y diferencia entre conservación y ejecución | Sierra frente a LucasArts: qué estilo te marcó | Qué caja física no tirarías |
| 28 dic–03 ene | Primer juego estrenado con un PC nuevo | Qué permite un entorno portable y qué no (caso documentado) | Windows 95/98: qué cambio recuerdas al pasar desde DOS | Qué guía de compatibilidad te resultaría útil |

Sábados del piloto: 12, 19, 26 de diciembre y 2 de enero, campaña habitual de captación. El calendario se desplaza si hay un hallazgo relevante, sin repetir preguntas de publicaciones recientes.

## 5. Participación diaria (10–15 minutos)

- Revisar respuestas propias y contestar las que aporten recuerdos, datos o preguntas; agradecer correcciones y verificar antes de incorporarlas al archivo.
- Buscar conversaciones relevantes sobre PC clásico, DOS/Windows, aventuras gráficas, hardware, formatos físicos y preservación. Realizar 2–3 aportaciones útiles cuando exista contexto, no como cuota de spam.
- Evitar respuestas genéricas, enlaces automáticos, autopromoción y mensajes privados no solicitados. Enlazar documentación únicamente cuando resuelva una pregunta o se solicite.
- No inventar experiencia personal. No publicar datos de donantes sin autorización; no prometer adquisiciones, compatibilidad o difusión de software sin verificar.
- Registrar preguntas recurrentes como candidatos documentales, sin copiar datos personales al registro.

## 6. Enlaces y medición

Para comunidad, no incluir enlace por defecto. Para preservación, un enlace al documento concreto si aporta valor. Para juegos e intros, conservar el criterio de sus prompts actuales. Captación: destino habitual `/vender-videojuegos-pc-antiguos/`. No acortar enlaces con servicios opacos. No modificar URLs canónicas de la web ni sitemap.

Cuando se publique un enlace medible, utilizar: `utm_source=threads&utm_medium=social&utm_campaign=threads_piloto_202612&utm_content=<pilar>_<aaaammdd>_<tema>` (minúsculas ASCII, sin espacios ni datos personales). Ejemplo real de destino:

`https://www.pcgamearchive.org/documentacion/preservacion/dreamweb-bigbox/?utm_source=threads&utm_medium=social&utm_campaign=threads_piloto_202612&utm_content=preservacion_20261209_dreamweb`

Verificar ruta exacta en el proyecto; añadir `&` si la URL ya tiene parámetros y mantener fragmentos al final. No utilizar UTM en enlaces internos de la web. El prompt debe contar el enlace completo dentro del máximo de 500 caracteres; si no cabe, abreviar el texto o prescindir del enlace si no es esencial. Comprobar tras publicar que GA4 recoge la campaña; no se ha verificado todavía la atribución real.

En GA4 consultar `threads / social` más referencias identificables de Threads (`l.threads.com / referral` y otras verificadas), evitando contar dos veces una sesión. Separar las campañas etiquetadas y no etiquetadas; no sumar métricas de usuarios únicos de distintos desgloses. Registrar el hostname y, en lo posible, excluir China y revisar otras anomalías. Comparar ventanas equivalentes o normalizar por día. La tasa de interacción es sesiones con interacción / sesiones; no equivale a tasa social de engagement.

## 7. Cuadro de seguimiento y decisiones

| Indicador | Base GA4 | Meta orientativa 30 días |
|---|---:|---:|
| Sesiones atribuidas a Threads | 84 | 150 |
| Sesiones con interacción | 62 | 110 |
| Tasa de interacción | 73,8 % | >=65 % |
| Visualizaciones en Threads | Pendiente | Establecer base |
| Respuestas, republicaciones, citas | Pendiente | Establecer base por pilar |
| Seguidores y clics de enlace | Pendiente | Establecer base |

Las metas son experimentales, no compromisos ni predicciones; alcanzar 110 sesiones con interacción sobre 150 implicaría 73,3 %. Medir tanto conversación como tráfico, sin exigir enlaces a todas las publicaciones.

Antes de comenzar, registrar seguidores y métricas de los últimos 30 días disponibles en Insights. Cada domingo registrar métricas por publicación a una edad comparable (preferentemente 7 días; las publicaciones recientes quedan pendientes) y totales semanales. Usar `SEGUIMIENTO_THREADS_PCGA.csv` como plantilla vacía. No confundir blanco con cero; las cifras de GA4 por post solo se rellenan si existe atribución verificable. Registrar esfuerzo y comentarios cualitativos. En la revisión del 6 de enero, indicar madurez incompleta de los posts finales y diferencias de atribución/periodo. Comparar medianas de respuestas y visualizaciones por pilar, no solo totales. Mantener los pilares que generan conversación útil; ajustar los que consumen tiempo sin resultados; repetir el piloto si la muestra es insuficiente. No interpretar correlación como causalidad.

## 8. Flujo de redacción y control

1. Elegir pilar y tema del calendario, consultando posts recientes y fuentes.
2. Usar el prompt correspondiente; proporcionar contexto, hechos confirmados, enlace real si procede, y estado técnico.
3. Revisar precisión, naturalidad, una única idea y longitud completa <=500 caracteres. No rellenar caracteres.
4. Publicar manualmente; añadir fotografía propia si aporta información y se puede difundir. No publicar imágenes de disco, claves, datos privados ni registros internos.
5. Responder y registrar resultados. No se automatiza publicación ni interacción con usuarios.

El nuevo prompt de comunidad amplía `prompt_engagement_threads` a tres espacios semanales; no elimina ni modifica ese archivo. Los prompts de juego diario, introducciones y captación permanecen vigentes. La documentación editorial es interna: no requiere regenerar ni desplegar la web. Si el repositorio es público, custodiar los materiales operativos y métricas en una ubicación privada antes de desplegar.
