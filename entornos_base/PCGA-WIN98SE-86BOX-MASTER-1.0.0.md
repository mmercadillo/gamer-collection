# PCGA-WIN98SE-86BOX MASTER v1.0.0

86Box permite reproducir un PC de finales de los años noventa mediante la emulación de sus componentes. PC Game Archive ha consolidado un entorno Windows 98 SE con una tarjeta S3 y una aceleradora 3dfx Voodoo2, complementario a los másteres DOSBox-X. Esta guía distingue la configuración observada, las operaciones de reconstrucción propuestas y las pruebas efectivamente registradas. El máster v1.0.0 se cerró el 15 de diciembre de 2026.

## 1. Perfil de referencia

| Componente | Configuración |
| --- | --- |
| Emulador | 86Box 6.0, build 9001 |
| Invitado | Windows 98 SE español, 4.10.2222 A |
| Placa | ABIT BX6, Intel 440BX |
| CPU | Pentium II OverDrive, 233,33 MHz en el último perfil fluido registrado |
| RAM | 128 MB |
| Vídeo 2D | S3 ViRGE/GX2 AGP, 4 MB |
| Aceleradora | 3dfx Voodoo2, 12 MB |
| Audio | Sound Blaster 16; FM ymfm |
| DirectX | 6.1a |
| Disco | WIN98SE.img, IDE Primary Master |
| Unidad óptica | ATAPI, IDE Secondary Master |
| Anfitrión | AMD Ryzen 5 PRO 4650U (CFG); edición, compilación y arquitectura de Windows pendientes de confirmación específica. |

El perfil de 333 MHz fue anterior al ajuste final de fluidez. El CFG aportado confirma CPU, RAM, vídeo, sonido y geometría IDE; no se ha cotejado directamente con el interior del RAR. Tampoco se recuperaron los tamaños y hashes individuales del disco, medios y ROM. No deben inferirse a partir del tamaño del RAR.

## Validación y custodia

DirectDraw, Direct3D y Glide 2.x satisfactorios según sesión; Glide 3.x pendiente. RAR probado, SHA-256 en servidor coincidente.

| Campo | Valor |
| --- | --- |
| Identificador de carpeta | PCGA_WIN98SE_86BOX_MASTER_v1.0.0 |
| Paquete | PCGA_WIN98_86BOX.rar |
| Tamaño | 837.499.482 bytes |
| SHA-256 | `C9D3DC854A03A10BB1458D2F7591BFC72B1505DB88D684B3DAE733D68B413576` |
| Verificador | PCGA_WIN98_86BOX.rar.sha256 |
| Custodia | HP ProLiant, confirmada por el operador |


Receta: `documentacion/fuentes/tecnica-windows-98-se-86box-portable.md`. Revisión ilustrada: 20 capturas y CFG aportados. Pendientes: cotejo del CFG con el RAR, manifiesto interno, restauración arrancada, traslado y otro anfitrión. No modificar la base.

Evidencias: `documentacion/tecnica/windows-98-se-86box-portable/img/`. Parámetros completos de referencia y advertencia de rutas relativas en la guía.
