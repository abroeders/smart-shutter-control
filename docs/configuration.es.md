<!-- source: c257ec2625ee -->
# Configuración {#configuration}

El **controlador base** contiene los ajustes de todas las persianas. Cada **persiana** tiene sus propios ajustes y puede
sustituir cualquier ajuste del horario base.

| Dónde | Cómo abrirlo |
|---|---|
| Fuentes | *Smart Shutter Control → ⋮ → Volver a configurar* |
| Ajustes base | *Smart Shutter Control → Configurar* (menú) |
| Una persiana | la fila de la persiana en la página de la integración → *Volver a configurar* (menú) |

## Fuentes {#sources}

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Temperatura exterior | obligatorio | helada, protección contra el calor, límites de temperatura, modo invierno |
| Tiempo | – | alternativa para «¿hay sol?» sin fuente de sol o sin sus valores |
| Fuente de sol | Potencia FV | *Potencia FV*, *Sensores de luz (lux)* o *Ninguna*: qué indica si brilla el sol (consulta [Cómo funciona](how-it-works.md#is-it-sunny)). Nunca ambos; una segunda página muestra solo los campos de la fuente elegida |
| Sensor de velocidad del viento | – | detección de tormenta |
| Sensor de rachas de viento | – | detección de tormenta |

Los sensores pueden informar en cualquier unidad que admita Home Assistant: las temperaturas (exterior, habitación,
previsión del tiempo) se convierten a °C y las velocidades del viento a km/h al leerse, por lo que un sensor en °F o mph
funciona correctamente. Un valor sin unidad cuenta como °C o km/h. Los ajustes se muestran y se introducen en tu sistema de
unidades: en °C y km/h con unidades métricas, en °F y mph con el sistema tradicional de EE. UU. (se almacenan en °C y km/h,
por lo que cambiar de sistema de unidades los conserva). Los ajustes de longitud también se muestran en tu sistema de
unidades: en cm y m con unidades métricas, en pulgadas y pies con el sistema tradicional de EE. UU. (se almacenan en cm y m).
Los valores por defecto a continuación se indican en °C y km/h.

Cambiar la fuente de sol con *Volver a configurar* omite los campos de la otra fuente: un controlador base nunca guarda
sensores FV y sensores de luz juntos. Elige la fuente y luego rellena su página.

Fuente de sol *Potencia FV*:

!!! tip "Potencia pico FV: cuenta los paneles, no el inversor"
    20 paneles de 400 Wp son **8 kWp**, incluso cuando el inversor tiene una potencia nominal de 6 kW. Con dos sistemas cuyos sensores
    se sumen (el tejado de la casa y el tejado del garaje), introduce los paneles de ambos. Un valor demasiado bajo hace
    que la potencia esperada sea demasiado baja, por lo que el factor solar alcanza el 100 % en un día brumoso y la protección
    contra el calor o antideslumbramiento se inicia con demasiada facilidad mientras la integración aún está aprendiendo.

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Sensores de potencia FV | obligatorio | uno o más, sumados |
| Potencia pico FV (kWp) | – | la potencia pico total de **los paneles** detrás de los sensores de potencia FV: la suma de sus valores en Wp, no la potencia nominal del inversor. Se usa para una curva aproximada de cielo despejado mientras la referencia aprendida aún es reciente (consulta [Aprendizaje](how-it-works.md#learning-the-first-weeks)) |
| Inclinación de los paneles | 35° | grados respecto a la horizontal (0 = plano, 90 = vertical), para esa curva |
| Orientación de los paneles | 180° | dirección hacia la que miran los paneles (0 = norte, 90 = este, 180 = sur, 270 = oeste), para esa curva |

Fuente de sol *Sensores de luz (lux)*:

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Sensores de luz | obligatorio | uno o más sensores de iluminancia; cuenta el valor más alto. La página muestra el valor más alto de cada sensor en los últimos 30 días y avisa una vez si alguno no supera los 10 000 lx (probablemente se satura) |
| Soleado desde (hasta aprender) | 30 000 lx | soleado a partir de este valor mientras la referencia aprendida aún es reciente (20 % de histéresis) |

## Ajustes base (*Configurar*) {#base-settings-configure}

### Horario {#schedule}

El horario base: cada persiana lo sigue a menos que sustituya un ajuste (consulta
[Sustituciones del horario](#schedule-overrides)).

![Base controller Schedule options](images/ha-config-schedule.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Rendija entre semana | 08:00 | inicio de la fase de rendija en días laborables |
| Abrir entre semana | 08:30 | inicio de la fase de día en días laborables |
| Rendija en fines de semana y festivos | 10:00 | lo mismo en fines de semana y festivos |
| Abrir en fines de semana y festivos | 10:30 | lo mismo en fines de semana y festivos |
| Fase de rendija | activado | desactivado: sin fase de rendija, pasa directamente de noche a día |
| No antes del amanecer | desactivado | activado: rendija y apertura esperan al amanecer (+ minutos después del amanecer) si es más tarde |
| Minutos después del amanecer | 0 | solo con *No antes del amanecer*; de −120 a 120 |
| Fase de anochecer | activado | desactivado: sin fase de anochecer, pasa directamente de día a noche |
| Anochecer: minutos después del atardecer | 0 | inicio de la fase de anochecer; de −120 a 120. Se omite un anochecer que empezaría a la hora de cierre o después |
| Posición de anochecer | 35 % | posición durante el anochecer |
| Cerrar: minutos después del atardecer | 15 | inicio de la noche; de −120 a 180 |
| Cerrar no antes de | – | la noche nunca empieza antes de esta hora |
| Cerrar no después de | – | la noche nunca empieza después de esta hora. También se usa en lugar del atardecer donde el sol no se pone (día o noche polar); sin ello, 21:00 |
| Posición abierta | 100 % | posición durante el día (nunca por encima de la posición máxima de la persiana) |
| Posición nocturna | 0 % | posición durante la fase de noche; 0 = cerrada. Si es superior a 0 % (o lo es la *Posición mínima*), la persiana primero se cierra por completo y luego va a esa posición (consulta [ejemplos](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Rendija nocturna | desactivado | activado: la noche va a la rendija en lugar de a la *Posición nocturna* |
| Rendija (posición del módulo, sin calibrar) | 20 % | la rendija para persianas que no están calibradas; una persiana calibrada usa su punto de despegue medido (consulta [Calibración](calibration.md#the-assistant)) |
| Dormir hasta tarde hasta | 12:00 | dormir hasta tarde termina como muy tarde a esta hora. Si se activa hoy después de esta hora, se aplica a mañana por la mañana |
| Tras una acción manual | pausa hasta la siguiente fase | *pausa hasta la siguiente fase*, *pausa durante un tiempo* o *ignorar* (consulta [control manual](how-it-works.md#manual-operation)) |
| Pausa tras una acción manual | 120 min | solo para *pausa durante un tiempo* |
| Posición de tormenta | extremo más cercano | *extremo más cercano*, siempre *totalmente abierta* o siempre *totalmente cerrada* durante una tormenta |
| Modo invierno | activado | desactivado: el modo invierno no se aplica |
| Invierno: cerrada todo el día a o por debajo de | −5 °C | en invierno la persiana permanece cerrada todo el día a esta temperatura exterior o por debajo; vacío: desactivado |

**Ejemplos** (valores por defecto: rendija 08:00, abrir 08:30, anochecer 0 min y cerrar 15 min después del atardecer):

| Situación | Resultado |
|---|---|
| Día laborable de verano, atardecer 21:40 | noche hasta las 08:00, rendija 08:00, día 08:30, anochecer 21:40 (35 %), noche 21:55 |
| *Cerrar no después de* 21:30, la misma tarde | la hora de cierre 21:55 pasa a ser las 21:30, que es anterior a la hora de anochecer 21:40: no hay fase de anochecer, el día pasa directamente a la noche a las 21:30 |
| Día laborable de invierno, atardecer 16:30, *Cerrar no antes de* 18:00 | día hasta el anochecer a las 16:30 (35 %), noche a las 18:00 en lugar de las 16:45 |
| *No antes del amanecer* activado, amanecer 08:10, 0 minutos | rendija 08:10 (no 08:00), día 08:30 |
| Lo mismo, amanecer 08:40 | la rendija empezaría a las 08:40, a la vez que el día: se omite la rendija, la noche pasa directamente al día a las 08:40 |
| Domingo | el horario de fin de semana: rendija 10:00, día 10:30 |

### Luz del día {#daylight-gate}

Abre por la mañana y cierra por la tarde según la luz que haya fuera, no solo por el reloj. El control por luz del día
solo **retrasa** un cambio del [horario](#schedule); nunca lo adelanta. Requiere un sensor de luz exterior (lux). Tiene dos
páginas:

![Daylight sensor page](images/ha-config-daylight-sensor.png)

![Daylight levels page](images/ha-config-daylight.png)

1. **Sensor de luz**: un sensor de iluminancia exterior. Vacío: se usan los sensores de luz de la fuente de sol
   (cuenta el valor más alto). Sin ningún sensor de luz, la segunda página no se ofrece y el horario
   funciona como antes.
2. **Luz del día** (solo con sensor de luz):

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Usar luz del día | desactivado | desactivado: el horario solo utiliza el reloj y el sol |
| Abrir desde | 400 lx | mañana: la persiana se abre cuando la luz alcanza al menos este nivel, **no antes** de la hora de apertura del horario |
| Posición de crepúsculo en o por debajo de | – | la posición de anochecer comienza cuando la luz baja a este nivel en lugar de al atardecer; vacío: atardecer como antes |
| Cerrar en o por debajo de | 200 lx | tarde: la persiana se cierra cuando la luz baja a este nivel, **no antes** de *Cerrar no antes de* |
| El nivel debe mantenerse | 10 min | el nivel debe mantenerse este tiempo, de modo que una nube pasajera no mueva la persiana |
| Abrir no después de | – | la persiana se abre a esta hora aunque todavía esté oscuro; vacío: tres horas después de la hora de apertura |

*Cerrar no después de* es la hora límite de cierre; vacío: dos horas después de la hora de cierre prevista. Si el
nivel no se alcanza para entonces, la persiana se mueve de todos modos.

Cada cambio se libera **una vez al día**: tras abrirse la persiana, una nube oscura a mediodía no vuelve a cerrarla,
y un reinicio no repite la espera. La protección contra el calor y antideslumbramiento siguen funcionando por encima del horario.

**Ejemplo** (*Abrir desde* 400 lx, mantener 10 min, hora de apertura 07:00, *Abrir no después de* 09:30):

| Situación | Resultado |
|---|---|
| 07:00, 150 lx | la persiana permanece cerrada |
| 07:38 el nivel alcanza 400 lx | 07:48: el nivel se mantuvo durante 10 minutos, la persiana se abre |
| Un día de invierno muy oscuro, nunca supera los 400 lx | la persiana se abre a las 09:30 |
| Tarde, *Cerrar en o por debajo de* 200 lx, *Cerrar no antes de* 17:30, oscurece a las 16:50 | la persiana se cierra a las 17:30 |

El sensor *Próxima acción* muestra el control en el atributo `light_gate` (`off`, `waiting`, `passed` o
`fallback`), el nivel de luz en `light_level` y las horas de liberación en `light_released`.

### Festivos {#holidays}

En fines de semana y festivos, los horarios usan sus horas de fin de semana. La página tiene dos pasos.

![Base controller Holidays options, step 1](images/ha-config-holidays.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Calendario de festivos | – | una entidad de calendario, por ejemplo de la integración *Holiday* de Home Assistant |
| Días de fin de semana | sábado, domingo | días que siempre usan las horas de fin de semana |
| Festivos del calendario que se ignoran | – | casillas de verificación con los festivos del calendario; los marcados cuentan como días normales cada año |
| Festivos adicionales | – | uno por línea: `2026-12-24` (una vez) o `12-31` (cada año), opcionalmente seguido de un nombre |
| No es festivo | – | fechas del calendario que cuentan como días normales, con el mismo formato |

El calendario se lee cuando Home Assistant se inicia, cuando el calendario pasa a estar disponible y cada noche.

Ejemplo: *Festivos adicionales* con las dos líneas siguientes convierte el 24 de diciembre de 2026 en un día libre puntual, y el 31 de diciembre
(cada año) también. *No es festivo* con `05-05` hace que el 5 de mayo sea un día laborable normal, aunque figure en el calendario.

```
2026-12-24 Christmas Eve
12-31 New Year's Eve
```

Una línea que no se pueda leer detiene la página con un error que indica los números de línea.

### Sol {#sun}

![Base controller Sun options](images/ha-config-sun.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Soleado desde | 60 % | potencia FV o luz (lux) como proporción de su valor con cielo despejado a partir de la cual se considera soleado (−15 % de histéresis). Con sensores de luz, se aplica el límite fijo *Soleado desde (hasta aprender)* en lux hasta que se aprenda el valor con cielo despejado |
| Mayor ángulo de incidencia | 85° | el sol con un ángulo mayor respecto a la ventana no se considera que incide en ella |
| Protección contra el calor desde (exterior) | 22 °C | la protección contra el calor solo actúa a esta temperatura exterior o por encima, o… |
| Protección contra el calor desde (habitación) | 24 °C | … a esta temperatura de la habitación o por encima (persianas con sensor de habitación) |
| Día caluroso desde (previsión) | 28 °C | máximo previsto a partir del cual la protección contra el calor ya no espera a la temperatura exterior o de la habitación; vacío: desactivado |
| Cerrar tras | 5 min | minutos de sol en la ventana antes de que la persiana baje |
| Abrir tras | 20 min | minutos sin sol antes de que vuelva a subir |

### Tormenta y helada {#storm-and-frost}

![Base controller Storm and frost options](images/ha-config-storm.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Tormenta: velocidad del viento desde | 50 km/h | tormenta a esta velocidad del viento o por encima; vacío: no se usa. La página muestra el valor más alto de los últimos 30 días |
| Tormenta: rachas desde | 60 km/h | lo mismo para las rachas de viento |
| La tormenta termina tras | 15 min | tras el último valor por encima de un límite |
| De noche: la tormenta termina tras | – | tiempo de calma mientras el sol está bajo el horizonte; vacío: como arriba |
| De noche: calma por debajo de (viento) | – | de noche la tormenta no termina mientras el viento alcance este valor; vacío: el límite de tormenta |
| De noche: calma por debajo de (rachas) | – | lo mismo para las rachas |
| Helada a o por debajo de | 0 °C | con helada las persianas no se mueven automáticamente |
| La helada termina tras | 60 min | después de que la temperatura suba por encima del límite |
| Cerrar por encima de | – | temperatura exterior por encima de la cual las persianas se cierran, hasta que vuelva a estar 1 °C más fresco; vacío: desactivado |
| Cerrar por debajo de | – | temperatura exterior por debajo de la cual las persianas se cierran, hasta que vuelva a estar 1 °C más cálido; vacío: desactivado |

*Cerrar por encima de* y *Cerrar por debajo de* tienen prioridad sobre una pausa manual: una persiana que abras a mano se vuelve a cerrar mientras se
aplique el límite (consulta [qué regla gana](how-it-works.md#which-rule-wins-examples)).

### Invierno {#winter}

![Base controller Winter options](images/ha-config-winter.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Invierno por debajo de (media de 24 horas) | 12 °C | el modo invierno está activo mientras la temperatura exterior media ponderada en el tiempo de las últimas 24 horas esté por debajo de este valor (1 °C de histéresis), con el selector *Modo invierno* en *Auto* |

### Ausente y vacaciones {#away-and-holiday}

Cuando no hay nadie en casa, el calor se puede bloquear antes y el deslumbramiento no importa; en vacaciones, las horas del horario
también se desplazan un poco cada día para que la casa parezca habitada. Consulta [Ausente y vacaciones](how-it-works.md#away-and-holiday).

![Base controller Away and holiday options](images/ha-config-away.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Entidad de presencia | ninguna | una `zone.home` (cuenta las personas en la zona), una entidad `person` o `device_tracker`, un `group` o un `binary_sensor` (activo: hay alguien en casa). Vacío: nunca ausente, salvo que el interruptor *Vacaciones* esté activado |
| Ausente tras | 15 min | cuánto tiempo no debe haber nadie en casa antes de que la casa cuente como ausente; volver a casa cuenta de inmediato |
| Ausente: protección contra el calor más baja en | 3 °C | ambos límites de calor (exterior y habitación) son tanto más bajos mientras estás ausente |
| Vacaciones: desplazamiento horario hasta | 30 min | el mayor desplazamiento aleatorio de las horas del horario en vacaciones; 0: sin desplazamiento |

### Idioma {#language}

![Base controller Language options](images/ha-config-language.png)

Las pantallas de ajustes, los nombres de entidades, los valores de estado y las reparaciones están disponibles en los mismos once idiomas; Home Assistant
los muestra en el idioma de tu perfil. Una variante regional utiliza el conjunto más cercano: el portugués de Brasil (`pt-BR`)
muestra portugués, el chino tradicional (`zh-Hant`) muestra chino simplificado, el alemán de Suiza muestra alemán. Cualquier otro
idioma muestra inglés.

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Idioma | Idioma del sistema | el idioma de la tarjeta y de los nombres de entidades: el del sistema o uno de once idiomas (English, Nederlands, Deutsch, Français, Español, Português, Italiano, 简体中文 (chino simplificado), 한국어 (coreano), 日本語 (japonés) y ไทย (tailandés)). Las pantallas de ajustes y los valores de estado en las tarjetas propias de Home Assistant siempre siguen el idioma de tu perfil |

## Una persiana {#a-shutter}

*Volver a configurar* abre un menú: **Ajustes**, **Sustituciones del horario**, **Restablecer al horario base**,
**Calibrar** (el asistente o una tabla de los puntos medidos; consulta [Calibración](calibration.md)),
**Luz del día (sustituciones)**, **Añadir un punto de calibración**, **Horizonte** y **Contactos de ventana y puerta**.

### Ajustes {#settings}

Añadir una persiana y *Ajustes* tienen dos páginas. La primera pregunta qué cover es y su **tipo**; la segunda
muestra los ajustes que corresponden a ese tipo.

![A shutter's Settings](images/ha-config-shutter.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Tipo | Persiana enrollable | *Persiana enrollable* o *Persiana veneciana* (experimental, consulta [Persianas venecianas](#venetian-blinds)) |
| Persiana | obligatorio | la entidad cover que mueve la persiana; debe admitir una posición |
| Nombre | el nombre de la persiana | el nombre del dispositivo de la persiana |
| Orientación de la ventana | obligatorio | grados: 0 = norte, 90 = este, 180 = sur, 270 = oeste: la dirección hacia la que mira el cristal (consulta los [ejemplos](#window-direction-tilt-and-sun-elevations)) |
| Inclinación de la ventana | 90° | grados respecto a la horizontal: 90 = vertical, 0 = plano; menos para una ventana de tejado |
| Elevación mínima del sol | 0° | por debajo de esta elevación el sol queda bloqueado (edificios, árboles); un [horizonte](#horizon) puede aumentarla por dirección. Debe estar por debajo de la máxima |
| Elevación máxima del sol | 90° | por encima de esta elevación el sol queda bloqueado (un alero, un balcón) |
| Sensor de temperatura de la habitación | – | para *Protección contra el calor desde (habitación)* |
| Sensor de potencia del motor | encontrado en el dispositivo de la persiana | indica cuándo funciona el motor: se usa en la calibración y para reconocer movimientos manuales de inmediato |
| Tiempo de recorrido | – | segundos de totalmente abierta a totalmente cerrada; medido por la calibración cuando no hay sensor de potencia del motor |
| Posición máxima | 100 % | el control automático nunca abre más la persiana; de forma manual sí se puede. Por debajo del 100 % la persiana se cierra en una tormenta (consulta los [ejemplos](#maximum-position)) |
| Posición mínima | 0 % | el control automático nunca cierra más la persiana; de forma manual sí se puede. Como mucho la *Posición máxima* (consulta los [ejemplos](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Recorrido de referencia tras | 4 movimientos | tras tantos movimientos sin llegar a un extremo, el siguiente movimiento va primero a un extremo, para que la estimación de posición del módulo no se desvíe; 0 = nunca (consulta [Persianas que nunca llegan a un extremo](calibration.md#shutters-that-never-reach-an-end)) |
| Protección contra el calor | activado | baja la persiana cuando el sol incide en la ventana y hace calor |
| Posición de protección contra el calor | 30 % | posición durante la protección contra el calor; con los tres campos de habitación siguientes es la más baja que se usa |
| Calor: cerrado significa | Cerrada | *Cerrada* o *Rendija*: adónde envían la persiana *Cerrar por encima de* y una *Posición de protección contra el calor* de 0 % |
| Parte inferior de la ventana sobre el suelo | – | cm (pulgadas con el sistema tradicional de EE. UU.); con *Altura de la ventana* y *Sol dentro de la habitación*: la [posición de protección contra el calor sigue al sol](how-it-works.md#heat-protection) |
| Altura de la ventana | la de la calibración | cm (pulgadas con el sistema tradicional de EE. UU.); la altura del cristal |
| Sol dentro de la habitación | – | m (pies con el sistema tradicional de EE. UU.); distancia máxima que el sol directo puede penetrar en el suelo |
| Protección contra el calor desde (exterior) | el valor base | sustitución para esta persiana |
| Protección contra el calor desde (habitación) | el valor base | sustitución para esta persiana |
| Día caluroso desde (previsión) | el valor base | sustitución del límite base de la previsión; vacío: el valor base |
| Protección antideslumbramiento | desactivado | baja la persiana cuando el sol brillante incide en la ventana, sea cual sea la temperatura (consulta [Protección antideslumbramiento](how-it-works.md#glare-protection)) |
| Posición antideslumbramiento | 40 % | posición durante la protección antideslumbramiento; con los campos de habitación es la más baja que se usa |
| Deslumbramiento desde | 70 % | factor solar a partir del cual el sol se considera brillante |
| Sensor de luz de fachada | – | solo con la fuente de sol *Sensores de luz*: un sensor de luz en esta ventana que decide para esta persiana si hay sol |

El formulario rechaza una persiana que no se pueda ajustar a una posición, una persiana que ya tenga un controlador de persiana,
una *Elevación mínima del sol* que no esté por debajo de la *Elevación máxima del sol* y una *Posición mínima* por encima de la
*Posición máxima*.

**Ajustes que también son entidades.** *Posición máxima*, *Posición mínima*, *Protección contra el calor*, *Posición de
protección contra el calor*, *Protección antideslumbramiento*, *Posición antideslumbramiento* y *Deslumbramiento desde* también son entidades de la persiana
(consulta [Entidades](entities.md#each-shutter)). El valor en *Ajustes* es el valor inicial de la entidad. Una vez que modificas
la entidad (en un panel de control, una automatización), se conserva el valor de la entidad y el formulario ya no lo modifica: cámbialo
a través de la entidad a partir de ese momento.

### Persianas venecianas {#venetian-blinds}

**Experimental.** La compatibilidad con persianas venecianas es nueva y se ha probado en pocas. Se irá integrando más; los
[comentarios](https://github.com/abroeders/smart-shutter-control/issues) son bienvenidos.

![La segunda página de una persiana veneciana](images/ha-config-blind.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Lamas | activado | abrir las lamas según lo ajustado para cada situación |
| Control de las lamas | lo que puede hacer el cover | *Posición de inclinación* (el cover ajusta él mismo sus lamas; el valor por defecto cuando puede) o *Subida corta* (requiere abrir y parar) |
| Apertura tras la protección solar | 50 % | con *Posición de inclinación*: tras la protección contra el calor o el deslumbramiento y *Cerrar por encima de* |
| Duración de la subida tras la protección solar | 2,5 s | con *Subida corta*: lo mismo, como el tiempo que sube la persiana, 1–10 s |

Una veneciana no tiene *Calor: cerrado significa*, rendija ni *Posición de tormenta*: en una tormenta siempre sube del todo.

Con *Lamas* activado, otra página pregunta la apertura en las demás situaciones, en % de posición de inclinación o en segundos
(0–10) de la subida corta, según lo elegido en *Control de las lamas*. 0 significa cerradas: sin paso de lamas.

![La página con las aperturas de las lamas](images/ha-config-blind-slats.png)

| Ajuste | Por defecto | Cuándo |
|---|---|---|
| Mañana oscura | 0 | desde la hora de la mañana hasta que la [luz del día](#daylight-gate) alcanza *Abrir desde* (o la hora de apertura más tardía) |
| Abierto | 0 | durante el día |
| Crepúsculo | 0 | durante la fase de crepúsculo |
| Noche | 0 | por la noche, el cierre nocturno en invierno y *Cerrar por debajo de* |

*Mañana oscura* necesita la luz del día y un sensor de luz; sin ellos no hace nada. El control manual, un
bloqueo, una tormenta, la helada y los contactos de ventana nunca dan un paso de lamas.

*Ejemplo con una subida corta:* posición de protección contra el calor 30 %, *Duración de la subida tras la protección solar* 2,5 s. El sol
incide en la ventana: la persiana baja al 30 %, sube durante 2,5 s y se detiene, en torno al 33 %. Las lamas están
abiertas. Esto no cuenta como control manual, y la persiana no se vuelve a enviar al 30 %. Si las lamas no se abren
lo suficiente, alarga el tiempo; si la persiana sube demasiado, acórtalo.

*Ejemplo de una mañana oscura:* hora de la mañana 07:00, *Abrir desde* 400 lx, *Mañana oscura* 1,5 s. A las 07:00
sigue oscuro: la persiana se queda abajo y sube durante 1,5 s, así que las lamas quedan un poco abiertas. A las 07:45 se
alcanza el nivel y la persiana sube como de costumbre.

Con una subida corta:

- después de que la persiana haya subido, el propio movimiento ha abierto las lamas: no sigue ningún paso;
- cuando una situación quiere una apertura **mayor** en la misma posición, la persiana sube la diferencia;
- cuando quiere una **menor**, se vuelve a enviar la posición, lo que cierra las lamas, y después
  sigue el paso.

Los valores por defecto son un punto de partida: pruébalos en tu persiana. Una calibración mide todo el recorrido
(no hay punto de despegue ni rendija que encontrar).

### Contactos de ventana y puerta {#window-and-door-contacts}

Todos los campos son opcionales. Los contactos evitan que la persiana se cierre ante una puerta abierta o dejan una rendija para una ventana oscilante.

![A shutter's Window and door contacts](images/ha-config-contacts.png)

| Ajuste | Por defecto | Efecto |
|---|---|---|
| Contacto de abierto | – | sensor binario; activo significa que la puerta o ventana está abierta |
| Contacto de oscilante | – | sensor binario; activo significa que la ventana está oscilante |
| Posición antiencierro | 100 % | mientras está abierta, el control automático mantiene la persiana al menos a esta altura |
| Posición de ventilación | la rendija | mientras está oscilante, el control automático mantiene la persiana al menos a esta altura (%) |

Para una persiana veneciana, ajusta tú mismo la *Posición de ventilación*: si se deja vacía usa la posición de rendija, que una veneciana
no tiene.

El comportamiento de los niveles, junto con una línea temporal, se explica en [Protección antiencierro y ventilación](how-it-works.md#lockout-and-ventilation).

### Horizonte {#horizon}

![A shutter's Horizon table](images/ha-config-horizon.png)

Una tabla con una fila por punto: *Dirección del sol (°)* (0 a 360) y *Elevación mínima (°)* (0 a 60). El botón
*El sol ha dejado la ventana* añade puntos; aquí puedes corregirlos, añadirlos o eliminarlos. Una dirección solo puede aparecer
una vez. Deja la tabla vacía para no usar un horizonte. Consulta [Sol en la ventana](how-it-works.md#sun-on-the-window) y el
[ejemplo](#horizon-profile).

### Sustituciones del horario {#schedule-overrides}

Los mismos campos que en el [horario base](#schedule). Cada campo está vacío o en *Heredar* por defecto: la persiana
sigue entonces el horario base, cuyo valor se muestra debajo del campo. Introduce un valor para sustituir ese ajuste
específico. *Restablecer al horario base* borra todas las sustituciones de la persiana.

El sensor *Próxima acción* tiene un atributo `overrides` con la lista de lo que la persiana sustituye.

### Luz del día (sustituciones) {#daylight-overrides}

![A shutter's daylight overrides](images/ha-config-shutter-daylight.png)

El [control por luz del día](#daylight-gate) para cada persiana, en dos páginas. **Sensor de luz**: un sensor propio para esta
persiana (por ejemplo, en su propia ventana); vacío significa el sensor base. Sin ningún sensor de luz en ningún sitio, la
segunda página no se ofrece. **Luz del día (sustituciones)**: *Usar luz del día* (heredar, activado o desactivado) y cada nivel de
la página base. Vacío o *Heredar* sigue los ajustes base, cuyo valor se muestra bajo el campo.

## Ejemplos {#examples}

Ejemplos prácticos para los ajustes más difíciles de configurar correctamente. Las persianas son ficticias:
`cover.living_room`, `cover.bedroom`.

### Orientación de la ventana, inclinación y elevaciones del sol {#window-direction-tilt-and-sun-elevations}

La **orientación de la ventana** es la dirección hacia la que mira el cristal: mira por la ventana, la indicación de la brújula
justo delante de ti es la dirección. Coloca una aplicación de brújula plana contra el cristal, con el borde superior apuntando hacia afuera.

| La ventana de `cover.living_room` mira hacia | Orientación de la ventana |
|---|---|
| noreste | 45° |
| sur | 180° |
| algo al oeste del sur (20°) | 200° |
| suroeste | 225° |

El sol se considera que está **en la ventana** cuando su ángulo de incidencia es inferior al *Mayor ángulo de incidencia*
(85°). Para una ventana al sur (180°) con un cristal vertical:

| Azimut solar | Elevación solar | Ángulo de incidencia | ¿En la ventana? |
|---|---|---|---|
| 150° | 30° | 41° | sí |
| 255° | 20° | 76° | sí |
| 265° | 20° | 85.3° | no, justo por encima del límite |
| 270° (hacia el oeste) | 10° | 90° | no: el sol está en el plano del cristal |

Una **ventana de tejado** en una pendiente orientada al sur con una inclinación de 40° tiene *Orientación de la ventana* 180° e *Inclinación de la ventana* 40°. El
sol a un azimut de 180° y elevación de 50° incide entonces perpendicularmente sobre el cristal (0°). (Una ventana con una inclinación distinta de 90°
usa las posiciones fijas de protección contra el calor y antideslumbramiento: la geometría de la habitación siguiente solo funciona para cristales verticales).

*Elevación mínima del sol* y *Elevación máxima del sol* bloquean el sol según su altura:

- El tejado de la casa del vecino alcanza 12° sobre el horizonte visto desde la ventana: ajusta *Elevación mínima del sol*
  a 12. Un sol por debajo de 12° no incide en la ventana, por lo que la protección contra el calor no se inicia con él.
- El balcón sobre la ventana impide que el sol dé al cristal en cuanto está a más de 55°: ajusta *Elevación máxima del sol*
  a 55.

Para un obstáculo que sea alto en una dirección y bajo en otra, utiliza el [horizonte](#horizon-profile).

### Posición máxima {#maximum-position}

`cover.bedroom` tiene una *Posición máxima* del 80 %, porque al abrirse del todo la persiana queda frenada
por una planta en el alféizar. Entonces:

| Qué solicita una posición | Resultado |
|---|---|
| el horario, *Posición abierta* 100 % | 80 % |
| protección contra el calor, *Posición de protección contra el calor* 30 % | 30 % (el máximo solo limita hacia arriba) |
| el horario cierra la persiana (noche, 0 %) | 0 %: el cierre nunca se limita |
| arrastras la tarjeta o pulsas abrir en la persiana | 100 %: de forma manual se puede abrir más |
| la acción `set_lock` con `force_open` | 100 %: una orden explícita |
| un contacto de puerta abierta con *Posición antiencierro* 100 % | 100 %: la seguridad es lo primero |
| un contacto de ventana oscilante con *Posición de ventilación* 90 % | 80 %: el confort se mantiene dentro del máximo |
| tormenta | 0 %: por debajo del 100 % la persiana se cierra en una tormenta, porque no hay un tope abierto seguro |

### Posición mínima, posición nocturna y rendija con calor {#minimum-position-night-position-and-the-slit-in-the-heat}

Tres formas de evitar que una persiana se cierre por completo. Home Assistant muestra un cover como *cerrado* solo al 0 %,
así que una persiana con mínimo nunca está *cerrada* (consulta las [preguntas frecuentes](faq.md#why-does-the-shutter-never-show-closed)).

**Posición mínima.** `cover.bedroom` tiene una *Posición mínima* del 25 %: queda un hueco abierto para algo de luz y
para el gato en el alféizar.

| Qué pide una posición | Resultado |
|---|---|
| el horario, noche (0 %) | 25 % |
| se alcanza *Cerrar por encima de*, o protección contra el calor con 0 % | 25 % |
| la rendija de la mañana | 25 %: el mínimo es el hueco real, en lugar de la rendija del módulo |
| protección contra el calor, *Posición de protección contra el calor* 30 % | 30 %: el mínimo solo limita hacia abajo |
| un contacto de puerta con *Posición antiencierro* 100 % | 100 %: la seguridad va primero |
| arrastras la tarjeta o pulsas cerrar en el cover | 0 %: a mano puede ir más lejos |
| la acción `set_lock` con `force_closed` | 0 %: una orden explícita |
| tormenta | 0 % o 100 %: en una tormenta solo los extremos son seguros, el mínimo no se aplica |
| helada | no se mueve |

Con una *Posición máxima* del 20 % y una *Posición mínima* del 25 %, gana el máximo (20 %). El formulario rechaza
esa combinación; bajar el máximo por debajo del mínimo a través de su entidad se acepta y da el mismo resultado.

**Posición nocturna.** El horario va por la noche a una posición en lugar de cerrar: *Posición nocturna* 25 % (o
*Rendija nocturna* activada, que va a la rendija; el porcentaje se ignora entonces). La protección contra el calor
durante el día aún puede cerrar la persiana por completo. El modo invierno (*cerrada todo el día*) y *Cerrar por debajo de*
siguen cerrando. Con una *Posición mínima*, la noche va a la más alta de las dos.

| Ajustes | Noche | Protección contra el calor de día |
|---|---|---|
| por defecto | cerrada | según lo ajustado |
| *Posición nocturna* 25 % | primero cerrada, luego 25 % | según lo ajustado, puede cerrar por completo |
| *Rendija nocturna* activada | primero cerrada, luego la rendija | según lo ajustado |
| *Posición mínima* 25 % | primero cerrada, luego 25 % | tampoco por debajo de 25 % |

*Primero cerrada:* cuando la fase de noche lleva una persiana a una posición superior al 0 %, primero la cierra por
completo, espera a que el cover haya llegado y después va a su posición. Así el módulo corrige su estimación de posición en el extremo
cerrado cada noche, por lo que la posición nocturna no puede hacer que la calibración se desvíe. Solo añade la distancia
desde la posición hasta el extremo y de vuelta. La persiana va directamente a su posición cuando un contacto de puerta o ventana
la mantiene arriba (antiencierro, ventilación), cuando ya está allí, y durante la helada, una pausa manual o un bloqueo.

**Rendija con calor.** *Calor: cerrado significa* = *Rendija* envía *Cerrar por encima de* y una *Posición de protección contra el calor* de
0 % a la rendija (el listón inferior sobre el alféizar, las lamas separadas) en lugar de totalmente cerrada. Una *Posición de protección contra el calor* superior a 0 %,
el límite de frío, el modo invierno, la noche y la protección antideslumbramiento no cambian. Con una *Posición mínima* superior a
0, la rendija pasa a ser el mínimo.

### Profundidad de sombreado y geometría de la habitación {#shading-depth-and-room-geometry}

La protección contra el calor y la protección antideslumbramiento normalmente se mueven a una posición fija (*Posición de protección contra el calor*, *Posición antideslumbramiento*).
Con tres medidas de la habitación solo bajan lo necesario. La sala de estar: el cristal empieza a 90 cm
del suelo (*Parte inferior de la ventana sobre el suelo* 90), tiene 150 cm de altura (*Altura de la ventana* 150), y el sol directo puede
penetrar hasta 2 m en la habitación (*Sol dentro de la habitación* 2), por ejemplo hasta el sofá. *Posición de protección contra el calor* es
30 %. Para una ventana orientada al sur con el sol justo enfrente:

| Elevación solar | Posición que mantiene el sol dentro de 2 m | Utilizada (redondeada hacia abajo al 10 %, mínimo 30 %) |
|---|---|---|
| 25° | 2 % | 30 % |
| 30° | 17 % | 30 % |
| 40° | 52 % | 50 % |
| 45° | 73 % | 70 % |
| 50° | 99 % | 90 % |
| 55° | 100 % | 100 % (la persiana permanece abierta) |

El sol que entra en ángulo recorre un camino más largo hacia el suelo: a una elevación de 40° con el sol 45° hacia
un lado, la posición es del 98 %, utilizada el 90 %. La posición cambia a lo sumo una vez cada 15 minutos. La fórmula se encuentra en
[Cómo funciona](how-it-works.md#heat-protection).

### Perfil de horizonte {#horizon-profile}

Los edificios y árboles bloquean el sol bajo a diferentes alturas según la dirección. En una tarde despejada, cuando el sol
desaparezca detrás de un obstáculo mientras la protección contra el calor o antideslumbramiento mantiene la persiana bajada, pulsa el botón *El sol
ha dejado la ventana*. La dirección del sol y su elevación (más 0,1°) se convierten en un punto. Supongamos que registras dos
puntos a lo largo de dos tardes: dirección 200° a una elevación de 25,0° (un árbol alto) y dirección 230° a 12,0° (un
tejado más bajo). *Elevación mínima del sol* es 0°:

| Dirección del sol | Horizonte utilizado | Motivo |
|---|---|---|
| 184° | ninguno (0°) | más de 15° antes del primer punto |
| 185° | 25.0° | el primer punto se aplica hasta 15° antes de sí mismo |
| 200° | 25.0° | el punto en sí |
| 215° | 18.5° | a mitad de camino entre los dos puntos: 25 − (25 − 12) × 15 / 30 |
| 230° a 245° | 12.0° | el último punto se aplica hasta 15° después |
| 246° | ninguno (0°) | más de 15° después del último punto |

Cuenta el valor más alto entre el horizonte y *Elevación mínima del sol*: con una *Elevación mínima del sol* de 15°, el sol en la
dirección 235° debe superar los 15°, no los 12°. Un nuevo punto dentro de los 3° de dirección de uno existente lo sustituye.
*Volver a configurar → Horizonte* muestra la tabla para corregirlo.
