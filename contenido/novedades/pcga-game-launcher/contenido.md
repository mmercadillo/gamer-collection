## Preservar un videojuego es también poder volver a jugarlo

Abrir la caja de un juego de PC de los años noventa, desplegar el manual y colocar el primer CD en el lector formaba parte de una experiencia que muchos recordamos. Hoy podemos conservar todos esos elementos físicos y obtener imágenes verificadas de sus soportes; sin embargo, el ejecutable original puede no funcionar en un ordenador actual. Los instaladores de 16 bits, los cambios de sistema operativo, las antiguas API gráficas y la dependencia de los discos son solo algunos de los obstáculos.

En PC Game Archive diferenciamos dos trabajos complementarios: **preservar la edición física y sus datos, y recuperar una experiencia de juego funcional**. Una máquina virtual no sustituye al máster digital de preservación. Es un entorno de trabajo derivado, preparado para utilizar el software original sin modificar los volcados que conservamos.

El 22 de diciembre de 2026 hemos dado un paso más en esa segunda línea de trabajo con la primera versión estable de **PCGA Game Launcher (v0.3.2)**, un lanzador concebido en nuestro laboratorio para facilitar la ejecución de videojuegos clásicos de PC mediante VirtualBox.

## De los entornos individuales a una metodología común

En las anteriores experiencias del archivo hemos utilizado DOSBox para títulos de MS-DOS y distintos entornos de Windows, ScummVM para motores compatibles y también 86Box y QEMU cuando las características del juego lo justificaban. Cada herramienta tiene ventajas y limitaciones, por lo que no pretendemos reducir toda la conservación a una única solución.

Nuestro nuevo procedimiento toma como punto de partida las [máquinas maestras de Windows 95, 98 SE y XP en VirtualBox](../../documentacion/tecnica/windows-95-98-xp-virtualbox/). Son instalaciones de referencia que podemos importar para trabajar sobre una copia independiente, manteniendo la base original intacta. Para las primeras pruebas hemos elegido el perfil Windows 98 SE 3D, con los controladores y componentes gráficos preparados previamente. Será nuestra primera opción para los títulos de Windows 98 cuando resulte adecuada, sin descartar los demás perfiles.

Cada videojuego dispone de una máquina propia, identificada con el slug de la edición y el sufijo `-vbox`. En ella instalamos el título, comprobamos su funcionamiento, aplicamos los ajustes necesarios y configuramos, cuando es posible, el arranque automático. Una vez validada, exportamos la máquina en formato OVA y registramos su integridad. Así no es necesario volver a reconstruir el entorno para cada sesión.

## Un lanzador que se encarga de VirtualBox

Una de las decisiones más importantes ha sido separar la configuración específica de cada juego de la lógica que gestiona su entorno. PCGA Game Launcher utiliza un archivo JSON con los datos de la máquina virtual, el número de discos, la unidad óptica, la resolución de referencia y, si están disponibles, el tamaño y el SHA-256 de la OVA.

La aplicación, desarrollada sobre Windows PowerShell y Windows Forms, opera mediante la interfaz de comandos de VirtualBox. No es otro emulador ni una modificación del juego. Tampoco sustituye a VirtualBox, que debe estar instalado en el ordenador anfitrión.

La primera versión estable permite:

- Comprobar si el entorno ya está instalado y localizar su OVA si no lo está.
- Comprobar el tamaño y verificar el SHA-256 de la OVA antes de importarla.
- Separar la instalación inicial de la ejecución cotidiana del videojuego.
- Seleccionar las imágenes de los CD de la edición y recordar sus ubicaciones en futuras sesiones.
- Montar el primer disco, ajustar la presentación gráfica y arrancar la máquina directamente en pantalla completa.
- Cambiar de disco durante la partida sin recurrir al administrador de VirtualBox.

Durante las pruebas de desarrollo nos encontramos con un detalle especialmente relevante para los juegos multidisco: Windows 98 podía bloquear la unidad óptica virtual. El lanzador intenta el cambio normal y, si detecta ese bloqueo, pide confirmación antes de forzarlo. No se trata de eliminar comprobaciones del juego, sino de reproducir el gesto de cambiar el CD cuando corresponde.

## Una pantalla actual para una imagen de otra época

La presentación gráfica ha sido otro reto. Blade Runner arranca a 640 × 480 píxeles. En el primer intento, la imagen quedaba rodeada por grandes márgenes dentro de una ventana moderna. Al utilizar el modo escalado de VirtualBox a ventana completa, comprobamos que la imagen se estiraba horizontalmente.

La solución adoptada combina una resolución de escritorio de Windows 98 coherente con la del juego y un escalado uniforme en pantalla completa. El lanzador consulta la resolución física del monitor principal y calcula el mayor factor que permite mostrar el contenido sin deformarlo. En una pantalla de 1920 × 1080, una imagen de 640 × 480 puede ampliarse al 225 % y mostrarse a 1440 × 1080, conservando el formato 4:3. Las franjas laterales son la consecuencia de respetar la imagen original, no un defecto que haya que corregir.

## Dos videojuegos, un mismo lanzador

El primer caso de validación fue [Blade Runner, edición Jewel Case](../../juegos/blade-runner-jewelcase/), con sus cuatro CD-ROM. Partiendo de una importación limpia de Windows 98 SE 3D, realizamos la instalación completa del juego, probamos la ejecución, comprobamos el montaje de los cuatro discos y el cambio en caliente, y ajustamos el arranque automático y la presentación gráfica. La OVA resultante fue exportada y posteriormente importada desde el lanzador en una máquina de prueba independiente. El operador confirmó el funcionamiento del conjunto.

El segundo caso fue [Gabriel Knight 3: Blood of the Sacred, Blood of the Damned, edición Big Box](../../juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/). Es una aventura que plantea exigencias diferentes debido a su motor 3D y sus tres CD-ROM. La prueba con el mismo perfil de Windows 98 SE 3D y el mismo lanzador fue satisfactoria, incluida la gestión de discos. El resultado comunicado por el operador permite confirmar la reutilización del método en ambos títulos; no equivale a una certificación exhaustiva de todos los capítulos, equipos anfitriones o juegos que utilicen tecnologías similares.

Las guías anteriores de ScummVM y 86Box siguen siendo válidas en el contexto de sus respectivas pruebas. El nuevo procedimiento amplía las alternativas documentadas del archivo, no invalida el trabajo realizado hasta ahora.

## Lo que encontrará el usuario

El objetivo es que, una vez disponible su entorno preparado, la interacción cotidiana sea sencilla. El usuario abre el lanzador, instala su OVA la primera vez, selecciona las imágenes de sus propios discos y pulsa Jugar. En las siguientes sesiones se conserva la configuración y las partidas guardadas en la máquina virtual.

El entorno se organiza como una carpeta autocontenida respecto a sus archivos de configuración y la OVA. No es un VirtualBox portable: necesita el programa instalado en el anfitrión y registra allí la máquina importada. Los másteres de preservación permanecen separados. No se publican en esta web imágenes de los juegos, sistemas operativos, claves ni OVA con software propietario; la persona que prepare y utilice un entorno debe disponer de sus propios medios y licencias.

## Un punto de partida, no el final del recorrido

La v0.3.2 queda como base estable del laboratorio. A partir de ahora, las necesidades de los títulos nuevos determinarán qué evoluciones son necesarias. Seguiremos registrando las particularidades de cada edición, las limitaciones gráficas y de sonido y los resultados de las pruebas, sin equiparar el éxito de un título a la compatibilidad universal.

Para conocer los pasos de preparación, exportación, configuración y validación, consulta la [guía técnica de entornos de jugabilidad y PCGA Game Launcher](../../documentacion/tecnica/pcga-game-launcher-virtualbox/).

También puedes conocer nuestro trabajo de [asistencia para preservar y volver a jugar a tus videojuegos de PC](../../servicios/).

Preservar un videojuego es conservar su historia, sus soportes y los datos que lo hacen posible. Recuperar la posibilidad de jugarlo permite que esa historia continúe viva.
