# Registro interno — Gabriel Knight 3 (Big Box), 86Box

Fecha de prueba: 16/12/2026. Ficha: `juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/`.

## Punto de partida

- Expediente de adquisición: `registros_preservacion/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox.md`; tres CD-ROM BIN/CUE propios. Comparación de los seis BIN/CUE de trabajo con SHA256SUMS.txt: 6/6 coincidentes según la sesión, sin discrepancias. Las limitaciones de adquisición de subcanales y pregap permanecen en su expediente.
- Anfitrión: Windows 10 Pro 22H2 x64, compilación 19045; AMD Ryzen 5 PRO 4650U con Radeon Graphics, 16 GB RAM. No se ha registrado otro anfitrión.
- Base: PCGA-WIN98SE-86BOX-MASTER v1.0.0 (15/12/2026); emulador 86Box 6.0 build 9001. El perfil específico GK3 difiere de la base: CPU Pentium II Deschutes 233,33 MHz y Voodoo2 con 4 hilos; consultar CFG aportado.
- Configuración definitiva: `86box.cfg`. Se incluye en el directorio de evidencia una copia del fichero aportado por el operador.

## Procedimiento y ajustes

Instalación original a partir de los tres CD-ROM digitalizados. Windows 98 SE, placa ABIT BX6, 128 MiB, dynarec, S3 ViRGE/GX2 AGP 4 MB y 3dfx Voodoo2 12 MB, SB16. HDD virtual IDE 0:0 y CD-ROM ATAPI IDE 1:0. Referencias HDD y CD-ROM relativas. Arrancar.bat en raíz validado; contenido confirmado por el operador y conservado en `recursos/compatibilidad/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/Arrancar.bat`. El perfil reproducible se conserva como `86box.cfg` en ese mismo directorio; el fichero aportado original se conserva en registros_compatibilidad. Las pantallas exactas del instalador no constan.

Se eliminó `sound_output_device` por tratarse de una referencia al dispositivo de sonido del anfitrión. Se retuvo el resto de parámetros. La eliminación de esa referencia no acredita la resolución de la limitación de calidad sonora. Traslado a otra ruta: arranque, juego y recuperación de partida correctos, cambió únicamente UUID (7b3ff1aa-deab-53e9-9aea-53cceb44611f según el CFG de 1.319 bytes aportado).

## Matriz funcional

| Prueba | Estado |
|---|---|
| Instalación y arranque | Correcto |
| Introducción | Capturada el 15/12/2026 |
| Movimiento de cámara, interacción y transiciones | Correcto |
| Calidad de imagen y fluidez | Correcto: plenamente satisfactorias según el operador (16/12/2026); sin métricas instrumentales |
| Audio | Correcto con limitaciones: funciona, pero no es perfecto según el operador (16/12/2026); sin caracterización precisa ni causa aislada |
| Guardado y recuperación | Correcto |
| Arranque desde carpeta trasladada | Correcto, mismo anfitrión |
| Pruebas independientes de audio y rendimiento sostenido | No probado exhaustivamente |
| Campaña completa, todos los cambios de soporte | No probado exhaustivamente |
| Ejecución en otro anfitrión | No probado |

## Portabilidad y custodia

- Estado: validado_mismo_anfitrion. No equivale a portabilidad cruzada.
- Inventario congelado según sesión: 1.944 archivos / 10.706.704.791 bytes; manifiesto de 295.534 bytes. SHA-256 del manifiesto registrado por el operador: `93118B3357EC22EA8691180BFE53CBB5CC8B8BD7F762D7C31E37FCAB15F8ED06`. No se dispone del manifiesto original en el proyecto web.
- Empaquetado previsto: `GABRIEL_KNIGHT_3_BIGBOX_PCGAMEARCHIVE_v1.0.0.rar`, RAR5, máxima compresión, sólido y recuperación 3 %, fuera de la carpeta. Quedan sin acreditación documental el resultado de la comprobación WinRAR, el tamaño y SHA-256 del RAR, cotejo en servidor y extracción independiente del paquete. Esta ausencia documental no significa que no se haya efectuado la operación.
- Evidencias de la carpeta final: capturas del Explorador del 16/12/2026, distribución con Arrancar.bat, medios y sistema. Se conserva solo evidencia documental, no contenido comercial.

## Cierre

Funcional con limitaciones de audio mediante emulación en el alcance ensayado: visualización y fluidez plenamente satisfactorias, calidad sonora no perfecta; dependencia del anfitrión explícita. Pendientes: caracterización y diagnóstico de la limitación de audio, evaluación de rendimiento con métricas, mayor recorrido de la campaña, segundo anfitrión y acreditación de la restauración final desde el paquete congelado. Guía pública: `documentacion/fuentes/guia-gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox-86box-portable.md`.
