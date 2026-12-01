# F19.5 — Unificación operativa

Fecha: 01/12/2026. Base: F19.3; F19.4 descartada.

## Procedimiento ordinario

1. Identificar y caracterizar cada soporte.
2. Adquirir, revisar y calcular SHA-256; conservar el máster y revisar su documentación.
3. Verificar copia de trabajo, copiar la base apropiada e instalar el juego.
4. Validar jugabilidad y traslado; cerrar emulador, conservar ZIP/RAR, calcular SHA-256 externo y verificar restauración y arranque.
5. Completar registros y guías existentes, enlazar y publicar.

Para calcular el hash del paquete: `Get-FileHash -LiteralPath 'Juego.zip' -Algorithm SHA256`. Guardar el resultado fuera del paquete, en el registro existente. Comparar antes de restaurar. No usar la referencia para jugar. Para una referencia sin comprimir, mantener inventario y hashes de archivos.

No se requiere herramienta propia, JSON por juego, estructura rígida ni documentación adicional. El lanzador BAT específico sigue siendo válido. La versión de compatibilidad 2.1 aclara el mecanismo de integridad; preservación 3.0 se mantiene. Los registros históricos no cambian. F19.6: pilotos; F19.7: integración y cierre. No se han ejecutado juegos ni regenerado la web en esta entrega.
