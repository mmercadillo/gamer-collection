# PCGA-WIN31 MASTER v1.0.0

**Fecha:** 03/12/2026. **Estado:** referencia restaurada y custodiada, según confirmaciones del operador.

## Identificación y procedencia

- Windows 3.1 en español, recuperado de la distribución existente de DOSBox Staging para Win3.x; no se reinstaló el sistema.
- DOSBox Staging 0.83.0 (7b400), emulador y configuración de partida derivados de PCGA-DOS 1.0.0.
- Se copiaron `WINDOWS`, `DRIVERS`, `SB16`, `AUTOEXEC.BAT` y `CONFIG.SYS` del anterior disco C: a `discos/`. Se excluyeron `SIERRA` (Lode Runner) y las copias `AUTOEXEC.B~K`, `CONFIG.B~K`. Se eliminó el grupo Sierra del Administrador de programas. Se conservaron los controladores en el disco C: para respetar sus rutas internas. No se modificó la distribución de origen.

## Estructura y ejecución

Siete directorios obligatorios: `configuracion`, `discos`, `drivers`, `emulador`, `evidencias`, `herramientas`, `medios`. Mantener incluso los vacíos. `Arrancar.bat` y `Mantenimiento.bat` en la raíz.

Configuración heredada de DOS: pantalla completa, automount desactivado, teclado español, `svga_s3`, 16 MB, ciclos 3000/60000, SB16 (220/7/1/5). Se mantienen los demás ajustes heredados. No se declara una prueba de CONFIG.SYS como arranque DOS real.

`Arrancar.bat`:
```bat
@echo off
cd /d "%~dp0"
"emulador\dosbox.exe" --working-dir "." -conf "configuracion\dosbox.conf"
```

Sección final de `configuracion/dosbox.conf`:
```ini
[autoexec]
@echo off
mount c ".\discos"
c:
call AUTOEXEC.BAT
cd \WINDOWS
WIN
```

`Mantenimiento.bat` utiliza el mismo lanzador con `configuracion\mantenimiento.conf`. Este perfil sustituye las dos últimas líneas del autoexec por `cd \` y `cls`, dejando el prompt C:. El AUTOEXEC.BAT del disco conserva la inicialización de Creative (SET SOUND, BLASTER A220 I7 D1 H5 P330 T6, MIDI, DIAGNOSE, MIXERSET, SMARTDRV, PATH y TEMP).

## Validación observada

| Prueba | Resultado |
|---|---|
| Arranque automático Windows y Administrador de programas | Correcto |
| Limpieza del grupo Sierra | Confirmada |
| Vídeo | S3 964 1.41B5, 640 × 480, 256 colores |
| Audio digital | Acorde.wav y tada.wav audibles, confirmados por operador |
| MIDI | CANYON.MID audible en reproductor multimedia, confirmado por operador |
| Mantenimiento | Prompt C: correcto |
| Traslado | Ambos modos correctos en otra ubicación del mismo anfitrión |
| Restauración RAR | Siete directorios y ambos modos correctos, confirmados por operador |

## Integridad y custodia

- `MANIFEST-SHA256.csv`: 1.275 archivos inventariados, 159.605 bytes; excluye el propio manifiesto. Columnas Fichero, Bytes, SHA256; rutas relativas. Total esperado con manifiesto: 1.276 archivos.
- Paquete: `PCGA_WIN31_MASTER_v1.0.0.rar`, 47.966.520 bytes.
- SHA-256: `2BF2BA11F6F0CEE0F7B555BD069624327836568F70CE7EBF1A444518296F548D`.
- Fichero externo: `PCGA_WIN31_MASTER_v1.0.0.rar.sha256`, generado en ASCII con hash, dos espacios y nombre del paquete.
- Custodia lógica: `ENTORNOS_BASE/WIN31/` en PCGA-MASTER-01. Copia y coincidencia del SHA-256 confirmadas por el operador el 03/12/2026.
- Conservar inmutable; extraer una copia independiente para cada juego. No distribuir binarios comerciales en la web.

## Límites

CD-DA, otros anfitriones, cotejo individual de hashes del manifiesto tras restauración y copia de seguridad independiente no acreditados. MIDI comprobado en el anfitrión actual, no se presupone independencia de su dispositivo MIDI. No se certifica ausencia absoluta de restos de aplicaciones ni compatibilidad universal. La evidencia es la sesión de trabajo y las salidas y confirmaciones del operador; el RAR y su manifiesto no se han inspeccionado directamente en este proyecto. QuickTime sigue siendo una ampliación opcional, no acreditada en esta base.
