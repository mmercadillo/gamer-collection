# Guía técnica maestra VirtualBox — 20/12/2026

- Una guía transversal con 13 secciones: Windows 95 OSR2, Windows 98 SE 2D y 3D, Windows XP SP3; preparación anfitrión, BCD reversible Hyper-V/AMD-V, instalación, Patcher9x, VMDisp9x, SoftGPU, Guest Additions, pruebas, OVA, SHA-256, custodia, restauración y resolución de incidencias.
- 23 capturas reales seleccionadas, sin transformación, para ilustrar pasos y resultados. No se incluyen instaladores ni OVA.
- El catálogo operativo incorpora cuatro perfiles sin sustituir los entornos previos. Tres OVA comunicadas; hash completo Win98 3D pendiente de cotejo y XP pendiente de acreditar tamaño, SHA-256 y custodia. No se declara restauración funcional. Algunos parámetros son propuestas identificadas, no mediciones del perfil de laboratorio.
- Nueva entrada de documentación y novedad destacada (184 caracteres); índices y búsqueda documental, portada y novedades generados. Una URL adicional en sitemap (2.316 URL), preservadas las 2.830 referencias originales a imágenes. Sitemap audiovisual intacto. No se modifican juegos.json, fichas, recursos de videojuegos, esquema ni generador.
- Generación aislada correcta: 1.646 juegos, 41 documentos, 56 novedades. 52 pruebas Python preexistentes y 4 regresiones nuevas superadas, búsqueda documental JavaScript superada. El test JS de servicios falla también en el ZIP de entrada (mismo archivo servicios/index.html, sin modificación); fuera de este evolutivo. Validación estática de 23 capturas, canonical, H1, navegación y sitemap correcta. Render visual en navegador y ejecución real de VMs no disponibles en este entorno.
- Se conserva el mismo alcance del ZIP de origen: no contiene el árbol privado/de imágenes juegos/. Regenerar en el proyecto completo del operador.

## Inventario SHA-256 de las capturas incluidas

| Archivo | SHA-256 |
| --- | --- |
| 01-almacenamiento.webp | `431f3ade44df43c4cc7dea5a0d828d9802f225e851939a1bdf8f8992dfc6bcec` |
| 02-placa-base.webp | `3715f17d6e021d30dfbd9f102559899696e0fb55fa2e7fa8f03ced6bfa936a07` |
| 03-patcher-menu.webp | `57a5b3cf00515f26fd6a5e81ba1f111225ac551a0b36115c084ac95a8d81397e` |
| 04-patcher-tlb.webp | `d33aaab4dc89a4d56f269e2fae5d4351187b2552a37b772125aa63f6f2652652` |
| 05-windows98-instalacion.webp | `f02d7467fb0dd7dfca6a1b069ede4b7930f4580ac83b0f7780f2699f6ba7c69d` |
| 06-vmdisp9x-disco.webp | `3cebf0072476de303f7576fda18ea8566a75f63323296fdfa3bb9349b0c1a4fd` |
| 07-cd-dos.webp | `4f7dfcd868635ad7a02df0176f764823ffe92266fce2095938215c451f3ca1d5` |
| 08-win95-ios.webp | `6e630c93ccc608da2bcdc1a8962a39494f2bf2786c52002ea4588e68cc1ec57c` |
| 09-win95-patcher.png | `939bd526cb62584a3c570914ac7ae388bf2b6a1d415a91927cfc385e93b472d4` |
| 10-win95-floppy-error.png | `1465652e9dec7d2c24125fc41cf2088fa5b2c08482bd91e86a2a905a311cdc9f` |
| 10b-win95-floppy-recursos.png | `bc069dffb3b788a2837de94e21b949cf9e59784a755d25d76f43bd7bd33ee84b` |
| 11-win95-floppy-ok.png | `35ed3c4854eef2c512e87ca4e9e339a039e6aed8d775b99f04bc9ae09da2d5a0` |
| 12-win95-resolucion.png | `3aa9bbaba40990389d5c10264e5e72be9c34d41e600395346ba38fc8db61bb79` |
| 13-win95-vmdisp9x.png | `dba762e0399269e632f897196222ab06074533a433bde8ba9ba1485a14bcf2af` |
| 14-softgpu.png | `0761e59b88d0156165fc08f8a3e5a3e2632557a8f61feb4d01f0fc3359480ccb` |
| 15-win98-3d-dxdiag.png | `e96f20a5374356734eca510236bf1f17191624f2c5a238457922d9295c613dbd` |
| 15b-win98-3d-sistema.png | `949f5c71a571b3e4acc72250b9b51c179e53c0eb2a86e65ecd0a6157da16b7b9` |
| 16-win98-opengl.webp | `6943a9753d6645bbf9b22a0738e402a359a7c50080e6fec7347a5a45f7e9d9b9` |
| 17-xp-arranque.webp | `4a81a63d46a1003a883e5c32b1dd65910641498eb317327898d03c9fbab96e45` |
| 18-xp-adaptador.webp | `d5a97d4dcdcddb34c64ea8a7a738579f97f99bdabc037f9ce9153d63de282fa0` |
| 19-xp-guest-device.webp | `975954516bede42ff365c6466353b5c1ca6843d28333e070142859c0e8108620` |
| 20-xp-dxdiag-sistema.webp | `9e3e887957de7083c670265c4d9a585c06d41dfceca354aa2ed2227eaf8c1838` |
| 21-xp-dxdiag-pantalla.webp | `e28b6291e5db34b5143d1285341b1bc727843c5b5f5f90b64ac06ebf5dc872fa` |
