# PCGA — perfiles VirtualBox 1.0.0

Fecha: 20/12/2026. **Registro documental de perfiles, no certificación de restauración.** VirtualBox instalado en anfitrión: no equivale a emulador portable autónomo. La guía reúne la receta reproducible y sus límites.

Anfitrión: Windows 10 Pro 22H2 x64, compilación 19045; Ryzen 5 PRO 4650U, 16 GB. El log de la sesión acredita NEM lento antes del perfil BCD alternativo. El operador confirmó AMD-V directo y Nested Paging después; se conserva el arranque normal para QEMU-WHPX.

| Perfil | Variante | Estado |
|---|---|---|
| PCGA-VBOX-WIN95-OSR2 | VMDisp9x 2D; disquete leído tras incidencia. | Exportada y almacenada según operador; restauración pendiente |
| PCGA-VBOX-WIN98SE | VBoxVGA, 128 MB RAM, Patcher9x TLB, VMDisp9x 2D. | Exportada y almacenada según operador; restauración pendiente |
| PCGA-VBOX-WIN98SE-3D | VMSVGA, 512 MB RAM, SoftGPU 0.8.2025.53-preview, DirectDraw y Direct3D, OpenGL 4.1 SVGA3D. | Exportada y almacenada según operador; restauración pendiente |
| PCGA-VBOX-WINXP-SP3 | VBoxVGA, 2048 MB RAM, 128 MB VRAM, Guest Additions, DirectDraw y DirectSound; sin Direct3D. | Base 2D probada; exportación final no acreditada |

## OVA identificadas

- `PCGA_VBOX_WIN95_OSR2_MASTER_v1.0.0.ova`: 312844800 bytes; SHA-256 `0EC66B9C7900F420D854FF889708062C950A64977ABA13C6F1FCC96D50DBA1D0`.
- `PCGA_VBOX_WIN98SE_MASTER_v1.0.0.ova`: 395477504 bytes; SHA-256 `A2B8F85B4563F6D535583086026ED55CF4647DBC42E6A4E620E3A0DE0F243A19`.
- `PCGA_VBOX_WIN98SE_3D_MASTER_v1.0.0.ova`: 384697856 bytes; SHA-256 completo pendiente.
- `PCGA_VBOX_WINXP_SP3_MASTER_v1.0.0.ova`: nombre previsto; faltan tamaño, SHA-256 y confirmación de custodia.

Los hashes completos son datos comunicados, no verificación de archivos privados. No se dispone de las OVA en este proyecto. No se acredita arranque tras importación ni copia independiente; no se altera el estado de otros entornos.

Guía: [Windows 95, 98 SE y XP en VirtualBox](../documentacion/fuentes/tecnica-virtualbox-windows-95-98-xp.md). Los datos de perfil no recuperados se documentan como propuestas de construcción. Los discos, sistemas, claves e instaladores permanecen fuera del repositorio público.
