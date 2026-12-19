# PC Game Archive — Registro de ejecución, portabilidad y guía reproducible (F19)

Completar solo datos específicos; referenciar expediente de preservación, perfiles y guías transversales. Este registro interno es la fuente de la guía pública, no un segundo expediente de adquisición.

## 1. Punto de partida

- Ficha / edición / fecha / responsable / registro de preservación revisado y fase cerrada (referencia a custodia e integridad en destino):
- Copia de trabajo verificada (referencia a comprobación SHA-256):
- Anfitrión: perfil, SO/build, arquitectura, hardware, vídeo/audio/periféricos relevantes y diferencias:
- Entorno portable propio, base identificada y versión/manifiesto (o motor portable justificado), runtime y versión; no instalar el juego ni sus dependencias en el anfitrión:
- Herramientas, componentes adicionales, procedencia, versión y finalidad:

## 2. Procedimiento reproducible

- Instalación inicial y resultado:
- Ajustes necesarios (problema, cambio, pasos, resultado); intentos descartados y evidencia interna:
- Secuencia final desde estado conocido, incluyendo medios y cambios de disco:
- Referencias transversales y fuentes externas diferenciadas de evidencia propia:

## 3. Validación funcional

Valores: Correcto / Correcto con limitaciones / No funcional / No probado / No aplicable. Registrar prueba representativa y evidencia. Repetir desde estado suficientemente limpio y anotar fecha; no dar por probado lo no observado.

| Subsistema | Estado | Observaciones |
|---|---|---|
| Instalación | | |
| Arranque | | |
| Menús | | |
| Vídeos/cinemáticas | | |
| Gráficos 2D | | |
| Gráficos 3D | | |
| Sonido | | |
| Música | | |
| Teclado/ratón | | |
| Gamepad/joystick | | |
| Inicio de partida | | |
| Juego representativo | | |
| Guardado | | |
| Carga | | |
| Cambio de nivel/escena | | |
| Multijugador | | |
| Cierre | | |
| Segundo arranque | | |
| Cambios de soporte | | |

## 4. Portable

- ID y versión, referencia a máster y base, cambios respecto a esta, requisitos y dependencias externas:
- Punto de entrada `Arrancar.bat` en raíz, estructura `sistema/` y `medios/` (o excepción), rutas relativas, ubicación de guardados y medios necesarios; configuración separada y confirmación de reinstalación:
- Traslado a otra ruta (espacios si viable), arranque desde otro directorio de trabajo sin acceso al origen, partida/medios/guardado/carga: resultados y evidencia:
- Otro anfitrión compatible: resultado o no probado; alcance y limitaciones:
- Estado de portabilidad (según estándar):
- Referencia limpia congelada: fecha, SHA-256 externo del paquete, inventario `sistema/MANIFEST-SHA256.csv` relativo a la raíz y cotejo tras extracción (o inventario y hashes de carpeta):
- Restauración independiente: fecha, hash del paquete y extracción sin errores (o inventario/hashes de carpeta), arranque; copias de seguridad confirmadas y evidencia:

## 5. Cierre y guía pública

- Estado funcional: No probada / Funcional / Funcional con ajustes / Parcial / No funcional.
- Limitaciones, elementos no probados, fecha de última prueba y siguiente acción:
- Guía pública: requisitos, pasos específicos, matriz, portabilidad y límites; enlazar preservación y base sin duplicar información.
- [ ] Procedimiento reproducible, matriz y evidencia suficientes para el alcance declarado.
- [ ] Portable validado o excepción/pendiente explícito; custodia y restauración con estado real.
- [ ] Guía revisada, relaciones y publicación verificadas cuando proceda.

No publicar paquetes protegidos, claves ni rutas privadas. El registro de adquisición mantiene sus propios estados.
