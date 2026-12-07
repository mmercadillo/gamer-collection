# PCGA-DOS — MASTER 1.0.0

**Fecha:** 02/12/2026. **Estado:** referencia congelada, restauración funcional y custodia verificadas por el operador. Registro interno; no contiene binarios.

## Identificación e integridad

| Campo | Valor |
|---|---|
| Entorno | PCGA-DOS |
| Runtime | DOSBox Staging 0.83.0 (7b400), distribución original Windows |
| DOS emulado | 5.00 |
| Paquete | `PCGA_DOS_MASTER_v1.0.0.rar` |
| Tamaño | 37.868.609 bytes |
| SHA-256 | `5B5D6E6E2DFC449EFCE49F6D2A49C0073D70503B027E14C84CA02D639F7B1906` |
| Fichero externo | `PCGA_DOS_MASTER_v1.0.0.rar.sha256` |
| Manifiesto interno | `MANIFEST-SHA256.csv`, 870 archivos, 116.091 bytes; excluye el propio manifiesto |
| Custodia lógica | PCGA-MASTER-01 / `ENTORNOS_BASE/DOS/` |

## Construcción reproducible

Crear la carpeta `PCGA_DOS` con `configuracion`, `discos`, `drivers`, `emulador`, `evidencias`, `herramientas`, `medios`, incluso si están vacíos. Extraer la distribución original completa en `emulador`. No instalar juegos. Crear `emulador/dosbox-staging.conf` vacío para el modo portable; arrancar y generar la configuración mediante `CONFIG -wc configuracion\dosbox.conf`. Se obtuvo un fichero inicial de 99.876 bytes. Mantener los valores originales salvo `fullscreen = on`, `automount = off`, `keyboard_layout = es`. En `[autoexec]` añadir:

```ini
@echo off
mount c ".\discos"
c:
cls
```

Lanzador `Arrancar.bat` en la raíz:

```bat
@echo off
cd /d "%~dp0"
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\dosbox.conf"
```

Se corrigió el nombre erróneo `dicos` a `discos` durante la prueba de montaje; el lanzador anterior es el efectivo. No introducir rutas absolutas del anfitrión. Configuración de referencia: OpenGL, SVGA S3, 16 MB, CPU auto, ciclos 3000/60000, SB16 A220 I7 D1 H5, OPL auto, XMS/EMS/UMB activos; MIDI `port` (sin acreditar independencia de dispositivos externos).

## Validación

- Arranque a pantalla completa y prompt C:; montaje de `discos` y unidad interna Z: confirmados.
- `VER`, `MEM`, `SET BLASTER` y `MOUNT`: DOS 5.00, memoria convencional 640 KB (634 KB libres), UMB 64 KB, XMS 15.360 KB, EMS 16.384 KB, BLASTER `A220 I7 D1 H5 T6`, según registro de la sesión.
- Copia a otra ubicación del mismo equipo y arranque sin cambios: correcto, confirmado por operador.
- Con el emulador cerrado se generó el CSV con rutas relativas, bytes y SHA-256 de los archivos. Comprimido en RAR conservando directorios vacíos. Restauración en otra ubicación, estructura y arranque funcional confirmados por operador.
- Copia del RAR en servidor: SHA-256 coincidente. Fichero externo generado y comprobado en servidor; formato `SHA256  nombre_del_archivo`.

## Límites

No se ha acreditado cotejo individual de los 870 hashes tras la extracción, reproducción efectiva de audio/MIDI, prueba de otro anfitrión de esta base neutra ni copia de seguridad independiente. La evidencia es la salida de PowerShell y las confirmaciones/capturas de la sesión, no una inspección independiente del RAR por el asistente. Los precedentes con juegos no sustituyen estas comprobaciones. No publicar el paquete; usar copias independientes de la referencia. La configuración de cada juego se adapta sobre su copia.

## Convención de derivados desde 07/12/2026

El MASTER 1.0.0 sigue congelado con su hash y estructura originales. Al crear un juego nuevo, preparar desde el inicio la raíz por slug, trasladar los componentes técnicos de la copia a `sistema`, disponer imágenes de trabajo en `medios` y lanzar desde `Arrancar.bat` en raíz con `cd /d "%~dp0sistema"`. Usar `..\medios` para montaje y separar configuraciones de juego/instalación. Véase estándar de ejecución 2.2 y guía DreamWeb. No se ha construido ni validado un nuevo RAR maestro.
