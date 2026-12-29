# PC Game Archive — Procedimiento operativo de preservación y portabilidad de juegos en disquete

**Versión:** 0.21 (en consolidación) · 29/12/2026

**Alcance:** ediciones físicas de PC en disquetes de 3,5 pulgadas legibles mediante el laboratorio Windows. Otros formatos, geometrías especiales o soportes con errores requieren evaluación específica. Documento transversal, sin resultados de juegos concretos.

**Referencias normativas internas:** `prompts/PROMPT_MAESTRO_PRESERVACION_COMPATIBILIDAD.md` (F19.6), `documentacion/fuentes/estandar-preservacion-digital.md` (versión vigente), estándar de guías de ejecución (versión vigente), `PLANTILLA_REGISTRO_PRESERVACION.md`, `PLANTILLA_GUIA_EJECUCION.md` y diseño F19. Este procedimiento complementa, no sustituye, dichos documentos.

## Reglas de ejecución

- Revisar la ficha, los estándares, el catálogo de entornos base y registros existentes antes de operar. Reutilizar evidencia válida.
- Ejecutar una acción cada vez y comprobar su resultado antes de continuar.
- Mantener separados el procedimiento general y las evidencias específicas de cada edición, que se incorporan a sus registros existentes.
- No formatear, reparar ni escribir sobre originales. No confundir lectura del directorio con adquisición sectorial íntegra.
- No repetir adquisiciones válidas sin anomalía. Ante un caso no cubierto, detenerse, evaluar y versionar el procedimiento.
- Registrar equipo, SO, versiones reales de herramientas, parámetros, fecha, incidencias, logs y hashes cuando proceda.

## Fase 1. Caracterización de soportes

### P01. Inventario e inspección física — validado

1. Abrir la edición y contrastar el número de disquetes con la ficha y las inscripciones físicas.
2. Inspeccionar visualmente cada soporte, sin desmontarlo.
3. Registrar cantidad, identificación y estado aparente. Si se observa daño, detener la lectura de ese soporte y evaluar el caso.

**Criterio de aceptación:** inventario confirmado y ausencia de anomalías visibles que impidan la lectura. No acredita integridad magnética.

### P02. Protección contra escritura — validado

Comprobar la pestaña de cada disquete de 3,5 pulgadas: el orificio de protección abierto indica escritura bloqueada. Desplazar la pestaña si es necesario antes de insertar el soporte.

**Criterio de aceptación:** todos los soportes que se leerán están protegidos. Si no puede garantizarse el bloqueo, detenerse.

### P03. Identificación del lector — validado

Conectar la disquetera USB sin insertar un soporte. Ejecutar en PowerShell:

```powershell
Get-PnpDevice -PresentOnly |
    Where-Object {
        $_.FriendlyName -match 'Floppy|Diskette|Disquete|Y-E Data'
    } |
    Format-List Status, Class, FriendlyName, InstanceId
```

Registrar fabricante, modelo, revisión declarada, VID/PID si disponibles y estado. Referencia del laboratorio: Y-E DATA USB-FDU, revisión declarada 5.01. No asumir que sea el lector de toda sesión.

**Criterio de aceptación:** lector identificado y estado OK. Si el filtro no devuelve resultados, revisar la identificación PnP del lector antes de continuar.

**Incidencia conocida:** `Get-CimInstance Win32_FloppyDrive` puede devolver `0x80041010` (clase no válida). No usar esa consulta como método ordinario; el error no acredita avería del lector.

### P04. Caracterización lógica de cada disquete — operaciones y recuperación P04-E01 validadas en soportes legibles

Insertar el primer disquete protegido; para cada siguiente soporte, extraer el anterior e insertar el correspondiente. Confirmar la letra de la unidad (A: en el laboratorio de referencia); adaptar ambos comandos si cambia.

Ejecutar en PowerShell, primero el directorio y luego la consulta de metadatos:

```powershell
cmd /c "dir A:\ /a"

Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='A:'" |
    Format-List DeviceID, VolumeName, FileSystem, Size, FreeSpace, VolumeSerialNumber
```

Registrar por soporte: letra, etiqueta o ausencia, sistema de archivos declarado, capacidad lógica, espacio libre, número de serie, archivos y directorios de raíz (incluidos ocultos), tamaños, fechas e incidencias. No confundir capacidad lógica con tamaño de una imagen sectorial. Series iguales no acreditan contenido idéntico.

**Criterio de aceptación:** directorio legible y metadatos coherentes. Si faltan campos, mantener el soporte insertado y repetir únicamente la consulta CIM tras DIR. Si DIR indica dispositivo no listo, verificar primero la inserción y reconocimiento. Si Windows pide formatear, cancelar; ante error persistente no reparar y evaluar la adquisición alternativa.

**Justificación del orden:** la consulta CIM antes de acceder al medio ha devuelto campos vacíos; tras DIR, repetir CIM ha recuperado los metadatos. La secuencia DIR → CIM no garantiza el reconocimiento del nuevo soporte: se ha observado un error de DIR acompañado de metadatos CIM coincidentes con los del medio anterior. No aceptar CIM como evidencia independiente cuando DIR falla. No se ha demostrado la causa exacta de la incidencia.

**Incidencia P04-E01 — disco no reconocido:** si DIR devuelve «No se reconoce el disco. Es posible que no esté formateado», no formatear ni reparar. Los metadatos CIM pueden estar desactualizados; no atribuirlos al soporte actual. Con el mismo soporte insertado y la unidad en reposo, repetir una sola vez `cmd /c "dir A:\ /a"`. Si persiste el error, detener la caracterización ordinaria de ese soporte y evaluar adquisición sectorial de solo lectura. Si la repetición permite leer el directorio, registrar la recuperación y ejecutar nuevamente la consulta CIM con el mismo soporte insertado; no reutilizar los metadatos obtenidos durante el fallo. La recuperación de DIR mediante una única repetición y la posterior obtención de metadatos CIM coherentes con el directorio han sido validadas; la causa del fallo inicial no está demostrada. No presupone daño físico.

**Repetición:** aplicar P04 a cada disquete antes de pasar a la adquisición. No crear un procedimiento distinto para cada número de disco.

## Fase 2. Adquisición sectorial

### P05. Selección del método y comprobación de herramienta — en validación

Para soportes DOS convencionales con directorio legible y metadatos coherentes, seleccionar una imagen sectorial sin compresión (.IMA), utilizando WinImage 11.00 x64 (paquete wima64110), según el prompt maestro y el precedente documentado del laboratorio. No asumir que una geometría especial o un soporte con errores admite el mismo método. La capacidad lógica FAT no equivale al tamaño sectorial esperado.

Abrir WinImage y consultar Help > About WinImage (o su equivalente localizado). Registrar la versión y arquitectura efectivas antes de leer el soporte. No iniciar todavía la adquisición. Los ajustes de lectura, ubicación exclusiva por adquisición y comprobaciones se consolidarán en los siguientes pasos.

**Criterio de aceptación:** herramienta y versión identificadas, método justificado por la caracterización. La captura sectorial permanece pendiente.

### P05.1. Identificación del paquete — validada; arquitectura binaria no comprobada independientemente

Si About acredita la versión pero no el modo de 64 bits, mantener WinImage abierto y ejecutar en PowerShell de 64 bits:

```powershell
Get-Process -Name winimage,winima64 -ErrorAction SilentlyContinue |
    Select-Object ProcessName, Path
```

Registrar el ejecutable y su ruta. El nombre del ejecutable por sí solo no demuestra la arquitectura binaria; contrastarlo con el paquete instalado o verificar la cabecera PE si persiste la duda. No dar por acreditada la arquitectura a partir de una captura que no la muestra. No iniciar la adquisición hasta finalizar la comprobación.

### P05.2. Configuración de adquisición — validada en WinImage 11.00

Abrir `Options > Settings`. Comprobar los siguientes parámetros:

| Pestaña | Opción literal | Estado requerido |
|---|---|---|
| Disk | Ignore empty tracks when reading | Desmarcada |
| Image | Truncate unused image part | Desmarcada |

Si alguna está marcada, desmarcarla. Confirmar con Aceptar. Registrar el estado mediante capturas. No modificar otros parámetros sin justificación. El control Compression no determina el formato de salida si se guarda como IMA sin comprimir. Las opciones de escritura no autorizan escribir en originales.

**Criterio de aceptación:** ambas opciones desmarcadas; configuración observada antes de iniciar la lectura. No acredita por sí sola integridad sectorial.

### P06. Primera adquisición sectorial — lectura ordinaria validada

Para cada soporte convencional caracterizado, insertar el disquete correspondiente protegido contra escritura. Confirmar su identificación física y seleccionar `Disk > Use drive A:` (adaptar letra si procede). No seleccionar operaciones de escritura. La acción siguiente será `Disk > Read disk`, conforme al precedente del laboratorio; registrar cualquier error y no aceptar una lectura incompleta como máster válido. Validar cada acción antes de avanzar. Guardado IMA, cotejo y hash se detallarán posteriormente.

### P06-E01. Error sectorial durante la adquisición — reintento insuficiente en caso observado

Ante un error `Sector not found` o disco no reconocido durante `Disk > Read disk`, registrar pista, cabeza y mensaje exacto. No inferir daño físico a partir de un único fallo. Mantener el original protegido contra escritura e insertado. Una vez en reposo la unidad, pulsar **Reintentar (Retry)** una sola vez en el diálogo de WinImage. No pulsar **Omitir (Ignore)**: una imagen obtenida omitiendo errores no es un máster íntegro. Si reaparece el error, pulsar **Anular (Abort)** y detener la adquisición ordinaria para evaluar el reconocimiento del soporte y el método alternativo. No formatear ni reparar el original.

**Criterio de aceptación:** lectura completa sin sectores omitidos; si el reintento resuelve el error, registrar la incidencia y continuar con la validación de la imagen antes de guardarla. Se ha comprobado que un reintento puede devolver el mismo error. En tal caso, no repetir indefinidamente ni omitir sectores: pulsar Anular. La recuperación posterior queda pendiente de validación.

### P06-E01.3–4. Diagnóstico lógico tras la interrupción

Después de anular la adquisición, mantener el soporte insertado y ejecutar:

```powershell
cmd /c "dir A:\ /a"
```

Si falla el reconocimiento, esperar a que la unidad quede en reposo y repetir el mismo comando una sola vez (P06-E01.4), conforme a P04-E01. No iniciar una nueva adquisición hasta evaluar el resultado. Un fallo de DIR confirma que la incidencia también se manifiesta fuera de WinImage, pero no identifica su causa. Si persiste, detener las lecturas y evaluar la unidad y el soporte. Esta rama de recuperación sigue pendiente de validación.

### P06-E01.5. Reinicialización controlada de la unidad USB — pendiente de validación

Si persisten los errores de adquisición y de reconocimiento lógico tras los reintentos únicos previstos, detener las lecturas sobre el original. Con la unidad en reposo:

1. Cerrar WinImage.
2. Extraer el soporte original.
3. Desconectar físicamente la unidad lectora USB.
4. Reconectarla al mismo puerto USB, sin introducir ningún soporte.

Confirmar la operación antes de avanzar. La comprobación posterior del reconocimiento PnP y la evaluación de la lectura se realizarán como acciones independientes. La reinicialización es una medida diagnóstica, no una reparación del soporte; su eficacia permanece pendiente de validación. No atribuir el fallo a daño físico ni repetir indefinidamente las lecturas.

### P06-E01.6–7. Verificación tras reinicialización — recuperación no conseguida en caso observado

Sin soporte insertado, ejecutar el comando PnP de P03. Comprobar que los dispositivos USB y FloppyDisk muestran estado OK. Esto acredita enumeración, no capacidad de lectura. Insertar el soporte afectado protegido contra escritura, esperar a que el lector quede en reposo y ejecutar una sola vez:

```powershell
cmd /c "dir A:\ /a"
```

Si persiste el fallo, suspender las lecturas sobre ese soporte y pasar a P06-E01.8. No repetir el ciclo de reinicialización indefinidamente.

### P06-E01.8. Prueba de control con soporte independiente — pendiente de validación

Con la unidad en reposo, extraer el soporte afectado. Introducir un disquete de control previamente verificado y protegido contra escritura, preferiblemente no perteneciente a la edición en preservación y sin valor único. Ejecutar una sola vez:

```powershell
cmd /c "dir A:\ /a"
```

Si el directorio coincide con el contenido conocido, queda acreditada la lectura lógica del soporte de control, no la integridad del lector ni del soporte afectado. Si falla, detener las pruebas con originales y evaluar el lector, la conexión o un lector alternativo. Si no se dispone de soporte de control, no sustituirlo automáticamente por otro original valioso; evaluar una alternativa. No formatear ni reparar ningún original. Si se observan residuos, ruidos anómalos o daños, suspender el uso del lector antes de introducir otro soporte.

### P06-E01.9. Continuación con otro soporte previamente caracterizado — validada con restricciones

Si un soporte permanece ilegible tras las medidas anteriores, dejarlo pendiente de recuperación. Si no existen indicios de daño mecánico, residuos o contaminación del lector, y se decide continuar con otro original previamente caracterizado, no repetir la caracterización lógica: seleccionar la unidad en WinImage y ejecutar `Disk > Read disk` directamente. Esta alternativa no sustituye una prueba de control independiente. Se ha obtenido una lectura sin errores notificados con otro soporte; ello no acredita el estado del soporte fallido. Si aparecen indicios de daño mecánico o errores reiterados en otros soportes, suspender el uso del lector.

### P06.3. Guardado de imagen sectorial — validado

Tras finalizar `Disk > Read disk` sin errores notificados, cotejar el directorio mostrado en WinImage con la caracterización previa (nombres y tamaños). Seleccionar `File > Save As`, elegir el formato de imagen sin comprimir IMA y guardar con nombre inequívoco `<JUEGO>_DISCO_<NN>.IMA` en el directorio de adquisición de la edición. No sobrescribir imágenes existentes. Comprobar posteriormente el tamaño exacto esperado según geometría (1.474.560 bytes para disquete convencional de 1,44 MB) y calcular SHA-256. No dar por fijado el máster hasta completar estas comprobaciones.

### P06.4. Verificación de tamaño y SHA-256 — validado

Convención de almacenamiento del laboratorio: `C:\Users\Miguel\git\ISOs\<slug-edicion>\`. Adaptar la raíz al equipo y utilizar el identificador de la edición del catálogo. Ejecutar el siguiente script para cada imagen guardada, sustituyendo los tres parámetros iniciales por los valores correspondientes:

```powershell
$directorio = 'C:\Users\Miguel\git\ISOs\<slug-edicion>'
$nombre = '<JUEGO>_DISCO_<NN>.IMA'
$tamanoEsperado = 1474560
Set-Location -LiteralPath $directorio -ErrorAction Stop
$imagen = Get-Item -LiteralPath $nombre -ErrorAction Stop
$sha256 = Get-FileHash -LiteralPath $imagen.FullName -Algorithm SHA256 -ErrorAction Stop

[PSCustomObject]@{
    Archivo        = $imagen.Name
    TamanoBytes    = $imagen.Length
    TamanoEsperado = $tamanoEsperado
    TamanoCorrecto = ($imagen.Length -eq $tamanoEsperado)
    SHA256         = $sha256.Hash
} | Format-List
```

**Criterios de aceptación:** lectura completa sin errores notificados ni sectores omitidos, directorio coherente, formato IMA sin compresión, `TamanoCorrecto = True` y SHA-256 de 64 caracteres hexadecimales. El tamaño indicado corresponde a geometría convencional de 1,44 MB; adaptar para otras geometrías acreditadas. Registrar tamaño y hash en el registro específico de la edición. El hash fija una referencia de integridad del archivo, no demuestra por sí mismo fidelidad al original. Si falla algún criterio, no aceptar la imagen como máster válido. No repetir una adquisición aceptada salvo anomalía posterior. Continuar con P06 para el siguiente soporte previamente caracterizado. Si existe un soporte pendiente de recuperación, no cerrar la preservación del conjunto como completa.

La secuencia de guardado y cálculo ha sido validada; la parametrización anterior generaliza el script ejecutado, sin haber sido probada literalmente con variables genéricas.

### P06.4-A. Imagen con extensión IMA y contenedor ZIP — recuperación validada

Si una imagen adquirida sin errores tiene tamaño inesperado (especialmente no múltiplo de 512), comprobar primero los primeros bytes del archivo local sin releer el soporte. Si comienza por 50 4B 03 04, tratarla como posible contenedor ZIP. En la incidencia observada, WinImage 11.00 volvió a generar un archivo comprimido seleccionando explícitamente Image file (*.ima); causa no determinada. No sobrescribir ni repetir la adquisición. Copiar el archivo a nombre temporal .zip y usar Expand-Archive de PowerShell en un directorio separado. Comprobar que contiene una única imagen IMA del tamaño sectorial esperado para la geometría, verificar SHA-256 y registrar el formato inicial, su hash, el método y el resultado. Conservar evidencia de la transformación; detenerse ante error de extracción, estructura inesperada o falta de coincidencia. El hash del contenedor no identifica el RAW. La extracción independiente de las dos imágenes HD del 29/12/2026 produjo 1.474.560 bytes por imagen, sin nuevas lecturas físicas. Este caso no modifica los criterios de adquisición ordinaria ni acredita por sí solo fidelidad física.

### P06.5. Adquisición en bloque y verificación masiva — validada

Para conjuntos numerosos, realizar P06.1–P06.3 por soporte, cotejando directorio y numeración y deteniéndose ante cualquier error. Diferir P06.4 hasta guardar todas las imágenes. Comprobar los nombres esperados, tamaño individual y acumulado, calcular SHA-256 y detectar duplicados; investigar cualquier discrepancia antes de aceptar. Para geometría convencional de 720 KiB, el tamaño esperado es 737.280 bytes. La verificación masiva no sustituye la comprobación de errores durante cada lectura.

```powershell
$ErrorActionPreference = 'Stop'
$prefijo = 'JUEGO'
$cantidad = 19 # adaptar al inventario
$bytes = 737280 # adaptar a la geometría
$resultados = foreach ($i in 1..$cantidad) {
    $nombre = '{0}_DISCO_{1:D2}.IMA' -f $prefijo, $i
    $f = Get-Item -LiteralPath $nombre
    if ($f.Length -ne $bytes) { throw "Tamaño incorrecto: $nombre" }
    [PSCustomObject]@{ Archivo=$nombre; Bytes=$f.Length; SHA256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash }
}
$resultados | Format-Table -AutoSize | Out-String -Width 220
if (($resultados | Measure-Object Bytes -Sum).Sum -ne ($cantidad * $bytes)) { throw 'Total incorrecto' }
if (@($resultados | Group-Object SHA256 | Where-Object Count -gt 1).Count) { throw 'Duplicados: investigar antes de consolidar' }
$resultados | ForEach-Object { '{0} *{1}' -f $_.SHA256.ToLowerInvariant(), $_.Archivo } | Set-Content -LiteralPath '.\SHA256SUMS.txt' -Encoding ASCII
```

Ejemplo generalizado a partir de la secuencia ejecutada con éxito; no se ha ejecutado literalmente. El manifiesto se genera con los hashes obtenidos, sin repetir lecturas físicas.

### P06.6. Depósito del máster

Guardar las imágenes sin comprimir y `SHA256SUMS.txt` en `MASTERS/<slug>/` del servidor, con logs de adquisición cuando existan. No crear RAR ni hash externo del RAR para másteres de juegos. Los paquetes comprimidos y su `.sha256` externo corresponden a entornos base/portables según su estándar. Confirmar depósito y comprobar hashes en destino antes de dar por verificada la copia. Mantener el máster inmutable; usar una copia de trabajo verificada para ejecución. El depósito fue confirmado en la sesión; la comprobación en destino queda pendiente.

## P07. Recuperación de soportes problemáticos — secuencia ejecutada, recuperación no conseguida

### P07.1. Preparación
Cerrar la ronda ordinaria, anular cualquier lectura fallida y extraer el soporte con la unidad en reposo. Mantener separados los másteres aceptados y los soportes pendientes.

### P07.2. Inspección visual
Observar la zona visible de la superficie magnética desplazando suavemente la protección, sin tocar la superficie, desmontar el soporte ni forzar su giro. Ante manchas, moho, residuos, rayas o desprendimiento, suspender la lectura y evaluar conservación especializada. La ausencia de anomalías visibles no demuestra integridad magnética.

### P07.3. Intento limitado tras reposo
Cuando no haya indicios físicos de riesgo, se ha ensayado una única adquisición adicional mediante `Disk > Read disk` en WinImage tras reposo. Si aparece un error, registrar pista, cabeza y progreso; no pulsar Reintentar ni Omitir. Anular la lectura y retirar el soporte con la unidad en reposo. Este intento no ha recuperado los soportes problemáticos en la validación realizada: no convertirlo en un ciclo repetitivo ni exigirlo si ya existen fallos persistentes.

### P07.4. Cierre y escalado
Un error reproducido en la misma ubicación o desplazado a otra pista no permite distinguir por sí solo entre daño magnético, lector y problemas de reconocimiento. Si persisten errores tras los intentos limitados, suspender el método actual. No repetir adquisiciones válidas. Evaluar un lector alternativo o una herramienta de adquisición con registro de sectores fallidos y recuperación controlada; su selección y ejecución quedan pendientes de validación. No aceptar imágenes con sectores omitidos como másteres íntegros.

## P08. Adquisición alternativa con DMDE en Windows — adquisición parcial validada

### P08.1–P08.3. Preparación e identificación
Descargar DMDE Windows GUI x64 de https://dmde.com/download.html, descomprimir en el directorio de herramientas del laboratorio y ejecutar como administrador. Referencia comprobada: DMDE 4.4.4 (2026) Free Edition x64, interfaz española. Confirmar que aparece el dispositivo físico de disquete USB. Seleccionar **Copiar sectores**.

### P08.4–P08.5. Fuente y destino
Introducir el soporte protegido contra escritura. En Fuente > Disco seleccionar exclusivamente la disquetera física identificada en P03. Para geometría convencional de 1,44 MB, comprobar sector inicial 0, número de sectores 2880, sector final 2879 y 512 bytes por sector. No forzar geometrías diferentes. En Destino > Archivo seleccionar un fichero nuevo `<NOMBRE>_DISCO_<NN>_RECOVERY.IMA` en el directorio de la edición; no seleccionar Disco ni Partición, ni sobrescribir másteres. No dividir el archivo.

### P08.6. Configuración de recuperación
En Copiar sectores > Parámetros:
- Activar Archivo de registro; ruta hermana `<NOMBRE>_DISCO_<NN>_RECOVERY.log`.
- Actualizar registro cada 18 sectores; continuar y repetir sectores malos desde registro desactivados en la primera adquisición; marcha atrás y dos flujos desactivados; continuación desde sector 0; bloquear fuente al copiar activado.
- Pulsar Parámetros (E/S del disco fuente). En Errores de E/S: Ignorar errores de E/S — Siempre activado; No esperar si el dispositivo no está preparado — Siempre desactivado; reintentos CRC y búsqueda 1 cada uno; patrón de sectores defectuosos activado, `20444142`; salto después de error 0; lectura hacia atrás tras salto desactivada.
- En Adicional: búfer 18 sectores; conservar los demás valores observados: overlapped timeout 0 ms, SCSI/ATA timeout 5 s, actualizar identificador ante error activado con retraso 20 ms, actualizar lista desactivado, comprobar reconexión activado con retraso 1000 ms.
- En Interfaz: I/O FILE, RW Access desactivado, Permitir escritura desactivado, Overlapped desactivado, C:H:S desactivado; comprobar Bps y LBA. Confirmar con OK. Mantener la protección física.

Los valores de búfer e intervalo de registro son una configuración ensayada, no una optimización universal. Las opciones de continuación y recuperación selectiva pueden depender de la licencia.

### P08.7. Adquisición y aceptación provisional
Pulsar OK en Copiar sectores, comprobar en la confirmación que el origen es el dispositivo físico y el destino el archivo nuevo; confirmar Sí. Conservar evidencia del resumen final: sectores totales, leídos con éxito, errores de lectura, omitidos, errores de escritura y resto. Se ha comprobado que DMDE puede finalizar una adquisición parcial en presencia de errores con la configuración indicada. No implica recuperación íntegra ni acredita por separado el funcionamiento efectivo del bloqueo.

Si hay errores, sectores omitidos o resto, conservar la imagen como RECOVERY y su registro; no aceptar como máster íntegro ni confundir tamaño completo con integridad. El patrón de relleno no son datos originales. No sobrescribir ni modificar los másteres ya aceptados. Si se observa un comportamiento anómalo del lector o del soporte, detener la operación.

### P08.8. Análisis del registro — validado
Cerrar el resumen con OK, sin iniciar otra adquisición. Leer el registro desde PowerShell:

```powershell
Set-Location '<DIRECTORIO_EDICION>'
Get-Content -LiteralPath '.\<NOMBRE>_DISCO_<NN>_RECOVERY.log'
```

Identificar los rangos de sectores no recuperados antes de decidir una estrategia selectiva. Conservar la imagen y el registro originales. Si el registro no está disponible o no identifica los rangos, no asumirlos. La recuperación selectiva, sus requisitos de licencia y la aceptación final siguen pendientes de validación.

### P08.9. Recuperación individual — ensayada sin mejora acreditada

En DMDE Free Edition se ensayó Copiar sectores con origen Disco (lector físico), sector inicial LBA pendiente, número de sectores 1 y sector final igual al inicial. Destino Archivo nuevo `<NOMBRE>_DISCO_<NN>_LBA_<NNNN>.bin` y registro independiente del mismo nombre con extensión `.log`, actualización cada sector. Verificar de nuevo los parámetros de cada operación: no se conservan necesariamente entre copias. Mantener el resto de parámetros de P08.6 excepto ignorar errores desactivado, patrón de relleno desactivado y búfer de un sector. Mantener acceso de solo lectura y protección física. Si aparece error, pulsar Detener sin reintentos manuales. Un archivo de 512 bytes no acredita una lectura correcta: exigir resumen sin errores y correspondencia del LBA solicitado con el registro. Si el LBA indicado por el error difiere del solicitado, registrar la discrepancia y no atribuir el fallo al sector solicitado sin evidencia. No utilizar binarios de intentos fallidos ni modificar la imagen inicial.

La lectura individual no ha aportado mejoras acreditadas en el ensayo. No convertirla en una secuencia obligatoria para todos los sectores pendientes. Suspender los intentos reiterados en las mismas condiciones; considerar un lector distinto o adquisición de flujo magnético con hardware compatible con Windows, aún no validado. La adquisición parcial inicial con DMDE sigue siendo útil para rescatar datos y diagnosticar otros soportes previamente caracterizados; mantener imágenes y registros separados. No aceptar imágenes parciales como másteres íntegros. No cerrar la preservación del conjunto ni acreditar portabilidad completa mientras falten datos necesarios.

## P09. Referencias externas para completar el conjunto de ejecución

Procedimiento complementario validado para contraste de imágenes RAW y consolidación funcional, no para sustituir la evidencia de adquisición propia. Mantener el estado parcial o no legible cuando corresponda. Nunca atribuir una imagen externa al soporte propio. Registrar URL, procedencia, fecha, edición, idioma, revisión, tamaño y limitaciones. Conservar adquisiciones parciales y registros sin alterar. No reconstruir si el resultado sería idéntico a la referencia; utilizar una copia identificada de esta para ejecución. Si no se contrasta un soporte, marcar su equivalencia como inferida, no comprobada.

### P09.1–P09.2. Inventario y comparación SHA-256

Crear `reference` en el directorio de trabajo, descomprimir allí las referencias, listar archivos y tamaños. Ajustar los nombres al caso concreto.

```powershell
New-Item -ItemType Directory -Path '.\reference' -Force
Get-ChildItem -LiteralPath '.\reference' -Recurse -File | Select-Object Name, Length, FullName
$original = '.\JUEGO_DISCO_02.IMA'
$referencia = '.\reference\Disco2.img'
$h1 = (Get-FileHash -LiteralPath $original -Algorithm SHA256).Hash
$h2 = (Get-FileHash -LiteralPath $referencia -Algorithm SHA256).Hash
[PSCustomObject]@{ SHA256Original=$h1; SHA256Referencia=$h2; Coinciden=($h1 -eq $h2) }
```

### P09.3. Comparación de sectores legibles

Ajustar rutas, geometría y LBA excluidos según el registro real de la adquisición, nunca por discrepancias observadas a posteriori. Para disquete HD convencional:

```powershell
$original = [IO.File]::ReadAllBytes((Resolve-Path '.\JUEGO_DISCO_01_RECOVERY.IMA').Path)
$referencia = [IO.File]::ReadAllBytes((Resolve-Path '.\reference\Disco1.img').Path)
$tamanoSector = 512
$totalSectores = 2880
$sectoresIlegibles = @() # Rellenar exclusivamente desde el log real antes de ejecutar
if ($original.Length -ne ($totalSectores*$tamanoSector) -or $referencia.Length -ne $original.Length) { throw 'Tamaño incorrecto' }
$diferentes = @()
$comparados = 0
for ($s=0; $s -lt $totalSectores; $s++) {
    if ($sectoresIlegibles -contains $s) { continue }
    $comparados++
    $offset = $s*$tamanoSector
    for ($i=0; $i -lt $tamanoSector; $i++) {
        if ($original[$offset+$i] -ne $referencia[$offset+$i]) { $diferentes += $s; break }
    }
}
[PSCustomObject]@{ SectoresComparados=$comparados; SectoresDiferentes=$diferentes.Count; LBA_Diferentes=($diferentes -join ', '); CoincidenciaCompleta=($comparados -gt 0 -and $diferentes.Count -eq 0) }
```

### P09.4–P09.6. Consolidación y manifiesto

Copiar las referencias seleccionadas a nombres normalizados de trabajo sin sobrescribir adquisiciones. Registrar procedencia por archivo. Comprobar tamaño y hash; crear manifiesto de todo el conjunto, no de archivos parciales o auxiliares. Ejemplo genérico (adaptar prefijo y selección):

```powershell
$ErrorActionPreference = 'Stop'
$origen = '.\reference\Disco1.img'
$destino = '.\JUEGO_DISCO_01.IMA'
if (Test-Path -LiteralPath $destino) { throw 'Destino existente' }
Copy-Item -LiteralPath $origen -Destination $destino
Get-ChildItem -Filter 'JUEGO_DISCO_??.IMA' | Sort-Object Name | ForEach-Object {
    if ($_.Length -ne 1474560) { throw 'Tamaño incorrecto' }
    $hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
    '{0}  {1}' -f $hash.ToLowerInvariant(), $_.Name
} | Set-Content -LiteralPath '.\SHA256SUMS.txt' -Encoding ASCII
Get-Content -LiteralPath '.\SHA256SUMS.txt'
```

Comprobar número de imágenes y coincidencia de hashes previos. Los scripts específicos de comparación y consolidación se ejecutaron con éxito; estos ejemplos genéricos adaptados no se han ejecutado literalmente. El resultado permite avanzar a pruebas de ejecución previa revisión documental, no acreditar fidelidad física. Restauración de originales por escritura queda fuera del procedimiento de adquisición y pendiente de protocolo específico.

### P09.7. Custodia del conjunto consolidado con procedencia mixta — alcance validado localmente

Cuando exista una adquisición parcial propia y una referencia externa contrastada cuyo contenido completo se acepte para ejecución, el operador puede aceptar explícitamente un conjunto consolidado de referencia en MASTERS/<slug>/, con nombres normalizados y un manifiesto de integridad. Identificar inequívocamente en el registro qué imagen es externa, conservar separada e inmutable la adquisición parcial propia y sus logs/mapas en evidencias/, y no atribuir la imagen externa al original ni declarar preservación física completa. No sobrescribir adquisiciones ni escribir en originales. Si hay diferencias en sectores comparables, identificar sus offsets y naturaleza antes de aceptar: una diferencia administrativa documentada no equivale por sí misma a diferencias en datos de juego, y los sectores ilegibles siguen sin contrastar. Si existe mapa de adquisición de la referencia, revisar su alcance, sin asumir autenticidad independiente.

La sesión del 29/12/2026 acreditó un conjunto local con tres adquisiciones propias verificadas y una referencia externa contrastada, manifiesto de cuatro imágenes completas más evidencias; el estado del original afectado se mantiene parcial. El manifiesto de custodia puede abarcar medios y archivos de evidencia separados por sus rutas. Verificarlo en destino y cerrar el alcance aceptado antes de iniciar compatibilidad; el depósito no se acredita hasta confirmación del operador. Esta modalidad no sustituye el estándar 3.4 ni elimina el objetivo de recuperar el soporte físico.

## Fases posteriores — pendientes de consolidación operativa

Estas etapas reflejan el flujo del prompt maestro; no constituyen todavía instrucciones ejecutables validadas en esta sesión. Se incorporarán los comandos, menús, parámetros y criterios exactos a medida que se comprueben.

- Fase 2: selección del método, adquisición sectorial (WinImage 11.00 x64 como referencia para disquetes DOS convencionales), revisión de estructura y errores, SHA-256 y fijación del máster.
- Fase 3: registro interno y documento público de preservación, revisión previa a las pruebas.
- Fase 4: copia de trabajo verificada, selección y clonación del entorno base pertinente, instalación y ajustes específicos.
- Fase 5: pruebas funcionales, cambio de discos cuando proceda, validación de traslado, integridad, restauración y custodia del portable.
- Fase 6: cierre documental, enlaces a ficha y entrega del ZIP completo cuando se integre en el proyecto.

## Control de cambios

- 0.1: consolida P01–P03 y P04, con el orden DIR → CIM pendiente de confirmación. Excluye resultados particulares de cualquier juego. No modifica el estándar ni el ZIP vigente.

- 0.2: incorpora P04-E01, invalida la aceptación de metadatos CIM cuando DIR falla y establece una comprobación controlada pendiente de validación.

- 0.3: valida la recuperación del directorio mediante una única repetición de DIR en P04-E01 y explicita la renovación posterior de metadatos CIM antes de aceptar la caracterización.

- 0.4: valida el cierre de P04-E01 mediante la consulta CIM posterior a la recuperación de DIR. Mantiene la evaluación de errores persistentes como rama pendiente de validación.

- 0.5: cierra la caracterización ordinaria como etapa validada e incorpora P05 (selección del método y comprobación de versión). Ante discrepancias de identificación, comprobar primero la correspondencia física y la transcripción del resultado; no diagnosticar un fallo del soporte sin evidencia.

- 0.6: distingue versión visible en About de arquitectura efectiva; añade P05.1 como comprobación complementaria pendiente de validación.

- 0.7: valida la identificación de la ruta del ejecutable y su correspondencia nominal con el paquete de referencia; no acredita por sí sola la arquitectura PE. Incorpora P05.2, comprobación de opciones previa a la lectura, pendiente de validación.

- 0.8: valida los nombres y estados de las opciones de lectura y truncamiento mediante capturas de WinImage; añade selección de unidad P06, pendiente de ejecución.

- 0.9: incorpora P06-E01, recuperación controlada ante error sectorial durante la lectura, pendiente de validación.

- 0.10: registra que el reintento único puede resultar insuficiente y explicita la interrupción de la lectura; diagnóstico posterior pendiente.

- 0.11: añade diagnóstico lógico tras anulación y repetición controlada; recuperación pendiente de validación.

- 0.12: contempla el fallo persistente de DIR tras la interrupción de adquisición y añade P06-E01.5, reinicialización controlada del lector USB sin soporte, pendiente de validación.

- 0.13: registra que la reinicialización y la verificación PnP no garantizan la recuperación lógica; incorpora prueba de control independiente P06-E01.8, pendiente de validación.

- 0.14: valida lectura ordinaria de otro soporte previamente caracterizado tras suspender el soporte fallido, sin repetir DIR; añade guardado IMA pendiente de validación.

- 0.15: valida guardado IMA y verificación de tamaño y SHA-256; incorpora convención de directorios por slug y script reutilizable parametrizado.

- 0.16: documenta P07, inspección y ensayo limitado tras reposo sin recuperación, y criterio de escalado ante fallos persistentes o variables. Método alternativo pendiente de validación.

- 0.17: incorpora P08.1–P08.8, configuración de DMDE en Windows, adquisición parcial comprobada y análisis del registro pendiente. No acredita recuperación completa ni reanudación selectiva.

- 0.18: valida interpretación de rangos del registro de DMDE; documenta recuperación individual ensayada sin mejora acreditada, discrepancias de LBA y criterio de suspensión y escalado. Hardware alternativo pendiente de evaluación.

- 0.19: incorpora P09, contraste criptográfico y sectorial de referencias externas, consolidación sin reconstrucción redundante y manifiesto. Distingue adquisición propia de referencia funcional; restauración física pendiente.

- 0.20: incorpora verificación masiva de imágenes de 720 KiB, manifiesto y aclaración de depósito de másteres sin compresión.

- 0.21: documenta la extracción de IMA almacenadas en contenedores ZIP (causa de WinImage no determinada) y aclara la custodia de conjuntos consolidados de procedencia mixta con evidencia parcial separada, sin recalificar los estados técnicos.
