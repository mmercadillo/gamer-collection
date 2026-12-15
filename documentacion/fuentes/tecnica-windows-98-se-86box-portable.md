86Box permite reproducir un PC de finales de los años noventa mediante la emulación de sus componentes. Esta guía describe la configuración de Windows 98 SE con una tarjeta S3 ViRGE/GX2 AGP y una aceleradora 3dfx Voodoo2.

## 1. Perfil de referencia

| Componente | Configuración |
| --- | --- |
| Emulador | 86Box 6.0, build 9001 |
| Invitado | Windows 98 SE español, 4.10.2222 A |
| Placa | ABIT BX6, Intel 440BX |
| CPU | Pentium II OverDrive, 233,33 MHz |
| RAM | 128 MB |
| Vídeo 2D | S3 ViRGE/GX2 AGP, 4 MB |
| Aceleradora | 3dfx Voodoo2, 12 MB |
| Audio | Sound Blaster 16; FM ymfm |
| DirectX | 6.1a |
| Disco | WIN98SE.img, IDE Primary Master |
| Unidad óptica | ATAPI, IDE Secondary Master |
| Anfitrión | AMD Ryzen 5 PRO 4650U con Radeon Graphics |

### Parámetros de configuración

| Parámetro | Valor |
| --- | --- |
| CPU / multiplicador | `pentium2_od` / 3,5 |
| Dynarec / FPU / PIT | `1` / `internal` / `1` |
| Memoria | `131072` KiB |
| S3 / BIOS / memoria | `virge_gx2_agp` / `stealth3d_4000_agp` / 4 MB |
| 3dfx | `type = 2`, framebuffer 4 MB, `texture_memory = 4` |
| SB16 | Puerto 220h, IRQ 7, DMA 1, DMA 16 bits 5 |
| Teclado / ratón | PS/2 / PS/2 |
| Disquetera | 3,5 pulgadas HD; segunda deshabilitada |
| Disco / CD | IDE 0:0 / IDE 1:0 ATAPI |
| Renderizador / aspecto | `qt_software` / `force_43 = 1` |
| Escalado DPI / redimensionado | `dpi_scale = 0` / `vid_resize = 1` |

En Voodoo2, el ajuste de textura es por unidad de texturas: 4 MB de framebuffer y dos unidades de 4 MB corresponden al perfil de 12 MB.

## 2. Preparar un entorno de trabajo

Utiliza una copia autorizada de Windows 98 SE, los controladores y las ROM correspondientes al hardware emulado. Mantén los archivos del emulador y sus ROM en versiones compatibles. Proyecto oficial: [86Box](https://86box.net/).

Organiza el entorno en carpetas separadas para el emulador, la configuración, los discos virtuales, los controladores, las herramientas y los medios de instalación.

## 3. Configurar la máquina e instalar Windows

En la configuración de 86Box selecciona ABIT BX6 y Pentium II OverDrive a 233,33 MHz; asigna 128 MB y habilita la recompilación dinámica. Crea o selecciona una imagen de disco IDE y conéctala como Primary Master; conecta CD-ROM ATAPI en Secondary Master. En la BIOS configura Secondary Master en Auto y la secuencia de arranque `CDROM,C,A` durante la instalación.

Monta un medio de instalación arrancable de Windows 98 SE o utiliza el disquete de arranque apropiado. Prepara y formatea únicamente el disco virtual vacío, ejecuta el instalador y sigue los reinicios. Retira el medio al finalizar y verifica el arranque desde el disco duro. La geometría del perfil es de 63 sectores, 16 cabezas y 16.000 cilindros (8.257.536.000 bytes de capacidad nominal con sectores de 512 bytes); selecciona el perfil de velocidad `1997_5400rpm`. Mantén el invitado aislado de Internet.

## 4. Vídeo, audio y DirectX

Configura S3 ViRGE/GX2 AGP con 4 MB como adaptador principal y habilita Voodoo2 con 12 MB como aceleradora adicional. La Voodoo2 no reemplaza la tarjeta principal para el escritorio 2D. Instala el controlador S3 FASTD3D `4.10.01.2140-3.43.01` y reinicia. Instala el controlador Voodoo2 3.03.00 (`voodoo2-30300.zip`), reinicia y comprueba el reconocimiento de ambos dispositivos.

Mantén DirectX 6.1a como base. Actualiza DirectX o los controladores únicamente si el juego lo requiere. Configura Sound Blaster 16 e instala el controlador correspondiente en el invitado. Comprueba el sonido desde Windows antes de instalar juegos.

### Configuración de vídeo y controladores

![Figura 9. Configuración de vídeo de 86Box.](./img/09-video-86box.webp)

**Figura 9.** Configuración de vídeo de 86Box.

[Abrir captura a tamaño original](./img/09-video-86box.webp).

![Figura 10. Configuración de la aceleradora 3dfx durante una fase intermedia; no equivale al perfil final.](./img/10-voodoo-perfil-intermedio.webp)

**Figura 10.** Configuración de la aceleradora 3dfx durante una fase intermedia; no equivale al perfil final.

[Abrir captura a tamaño original](./img/10-voodoo-perfil-intermedio.webp).

![Figura 11. Selección de Voodoo2 y memoria en el diálogo de configuración.](./img/11-voodoo2-configuracion.webp)

**Figura 11.** Selección de Voodoo2 y memoria en el diálogo de configuración.

[Abrir captura a tamaño original](./img/11-voodoo2-configuracion.webp).

![Figura 1. Administrador de dispositivos durante la identificación del hardware.](./img/01-administrador-dispositivos.webp)

**Figura 1.** Administrador de dispositivos durante la identificación del hardware.

[Abrir captura a tamaño original](./img/01-administrador-dispositivos.webp).

![Figura 2. Asistente de actualización del controlador: selección de fabricante y modelo (primera captura).](./img/02-seleccion-controlador-1.png)

**Figura 2.** Asistente de actualización del controlador: selección de fabricante y modelo (primera captura).

[Abrir captura a tamaño original](./img/02-seleccion-controlador-1.png).

![Figura 3. Asistente de actualización del controlador: segunda selección de fabricante y modelo.](./img/03-seleccion-controlador-2.png)

**Figura 3.** Asistente de actualización del controlador: segunda selección de fabricante y modelo.

[Abrir captura a tamaño original](./img/03-seleccion-controlador-2.png).

![Figura 4. Asistente de actualización del controlador: tercera selección de fabricante y modelo.](./img/04-seleccion-controlador-3.png)

**Figura 4.** Asistente de actualización del controlador: tercera selección de fabricante y modelo.

[Abrir captura a tamaño original](./img/04-seleccion-controlador-3.png).

![Figura 12. Conflicto de versiones de MSVCRT.DLL durante instalación de controladores.](./img/12-conflicto-msvcrt.webp)

**Figura 12.** Conflicto de versiones de MSVCRT.DLL durante instalación de controladores.

[Abrir captura a tamaño original](./img/12-conflicto-msvcrt.webp).

![Figura 13. Conflicto de versiones de RICHED20.DLL durante instalación de controladores.](./img/13-conflicto-riched20.webp)

**Figura 13.** Conflicto de versiones de RICHED20.DLL durante instalación de controladores.

[Abrir captura a tamaño original](./img/13-conflicto-riched20.webp).

Ante avisos de conflicto de versiones de DLL, comprueba las versiones instaladas y los requisitos del controlador antes de sustituir archivos del sistema.

## 5. Diagnóstico de aceleración gráfica

Ejecuta `dxdiag` desde Inicio > Ejecutar y revisa las pestañas de pantalla. Comprueba DirectDraw y Direct3D con las pruebas disponibles y registra adaptador, versión de controlador y resultado. Para Glide utiliza una aplicación de prueba apropiada a cada versión de la API. Una prueba positiva en una API no valida automáticamente otra ni todos los juegos.

| Prueba | Resultado |
| --- | --- |
| Identificación PCI S3 | 5333:8A10 |
| Identificación PCI Voodoo2 | 121A:0002 |
| DirectDraw | Satisfactoria |
| Direct3D | Satisfactoria |
| Glide 2.x | Logo 3dfx en rotación, prueba satisfactoria |
| Glide 3.x | Incidencia pendiente: `grSstWinOpen: need to use a valid window handle` |

El error de Glide 3.x indica que la aplicación no consiguió abrir el contexto con un identificador de ventana válido. La causa permanece sin determinar. La validación de Glide 2.x no implica compatibilidad con Glide 3.x. OpenGL, CD-DA y DirectInput no están validados.

### Diagnóstico gráfico y de sonido

![Figura 5. DxDiag: información del sistema invitado y versión de DirectX.](./img/05-dxdiag-sistema.webp)

**Figura 5.** DxDiag: información del sistema invitado y versión de DirectX.

[Abrir captura a tamaño original](./img/05-dxdiag-sistema.webp).

![Figura 6. DxDiag: adaptador S3 antes de la validación final de aceleración.](./img/06-dxdiag-s3-inicial.webp)

**Figura 6.** DxDiag: adaptador S3 antes de la validación final de aceleración.

[Abrir captura a tamaño original](./img/06-dxdiag-s3-inicial.webp).

![Figura 7. DxDiag: información del controlador Sound Blaster 16.](./img/07-dxdiag-sonido.webp)

**Figura 7.** DxDiag: información del controlador Sound Blaster 16.

[Abrir captura a tamaño original](./img/07-dxdiag-sonido.webp).

![Figura 8. DxDiag: puertos y dispositivos MIDI.](./img/08-dxdiag-musica.webp)

**Figura 8.** DxDiag: puertos y dispositivos MIDI.

[Abrir captura a tamaño original](./img/08-dxdiag-musica.webp).

![Figura 14. DxDiag: pantalla principal S3 y aceleración habilitada.](./img/14-dxdiag-s3.webp)

**Figura 14.** DxDiag: pantalla principal S3 y aceleración habilitada.

[Abrir captura a tamaño original](./img/14-dxdiag-s3.webp).

![Figura 15. DxDiag: dispositivo Voodoo2 Direct3D Engine y memoria indicada.](./img/15-dxdiag-voodoo2.webp)

**Figura 15.** DxDiag: dispositivo Voodoo2 Direct3D Engine y memoria indicada.

[Abrir captura a tamaño original](./img/15-dxdiag-voodoo2.webp).

![Figura 16. Utilidad de diagnóstico PCI ejecutada en una ventana MS-DOS.](./img/16-diagnostico-pci.webp)

**Figura 16.** Utilidad de diagnóstico PCI ejecutada en una ventana MS-DOS.

[Abrir captura a tamaño original](./img/16-diagnostico-pci.webp).

![Figura 17. Aplicación Glide Test mostrando el mensaje Press any Key to continue; no es una medida de rendimiento.](./img/17-glide-test.webp)

**Figura 17.** Aplicación Glide Test mostrando el mensaje Press any Key to continue; no es una medida de rendimiento.

[Abrir captura a tamaño original](./img/17-glide-test.webp).

![Figura 18. Prueba Glide: mensaje de error sobre el identificador de ventana en consola.](./img/18-glide-error-consola.webp)

**Figura 18.** Prueba Glide: mensaje de error sobre el identificador de ventana en consola.

[Abrir captura a tamaño original](./img/18-glide-error-consola.webp).

![Figura 19. Diálogo de error de Glide: se requiere un identificador de ventana válido.](./img/19-glide-error-dialogo.webp)

**Figura 19.** Diálogo de error de Glide: se requiere un identificador de ventana válido.

[Abrir captura a tamaño original](./img/19-glide-error-dialogo.webp).

![Figura 20. Consola de una prueba adicional.](./img/20-resultado-consola.webp)

**Figura 20.** Consola de una prueba adicional.

[Abrir captura a tamaño original](./img/20-resultado-consola.webp).

## 6. Optimización de fluidez

Configura los siguientes parámetros en sus secciones correspondientes de 86box.cfg:

```ini
cpu_multi = 3.5
cpu_speed = 233333333
pit_mode = 1
fm_driver = ymfm
sound_gain = 10
```

Habilita la recompilación dinámica y selecciona el renderizador `qt_software`. En el anfitrión, el plan de energía Alto rendimiento puede mejorar la fluidez, a costa de un mayor consumo. Ajusta la frecuencia de CPU emulada según el rendimiento del anfitrión y los requisitos del juego.

## 7. Portabilidad y ajustes por juego

Cierra Windows y 86Box antes de copiar o mover la máquina. Conserva la configuración y las imágenes de disco juntas y revisa las referencias a medios. La ruta `hdd_01_fn =../../PCGA_WIN98SE/discos/WIN98SE.img` debe ajustarse si cambia la ubicación del disco virtual. Comprueba que cada instancia apunta a su propia imagen de disco y no al disco original. Revisa también las rutas de CD-ROM antes de iniciar la máquina.

Ajusta CPU, vídeo, sonido y DirectX en una copia independiente cuando el título lo requiera. Comprueba el arranque, la instalación, las cinemáticas, el audio, los controles y la jugabilidad.
