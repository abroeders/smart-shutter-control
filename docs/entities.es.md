<!-- source: 6a158f7affca -->
# Entidades {#entities}

Los nombres siguen el ajuste *Idioma* de la integración (o el idioma del sistema de Home Assistant).

## Controlador base {#base-controller}

![Página del dispositivo y entidades del controlador base](images/ha-device-base.png)

| Entidad | Muestra o hace |
|---|---|
| sensor *Factor solar* | potencia FV o iluminancia como % de su valor con cielo despejado aprendido para esta posición del sol; atributos `source` (`learned`, `pv_peak`, `pv_peak_weather`, `lux_learned`, `lux_limit`, `weather`, `geometry`), `sun_source`, `weather`, `cloud_coverage` (%, de la entidad meteorológica, para la tarjeta), `lux`, `sun_azimuth`, `sun_elevation`, `learned_days` (días con datos para la posición actual del sol) y `learned_days_needed` (7: a partir de entonces `source` es `learned`) |
| sensor *Máximo previsto* | temperatura máxima de hoy a partir de la previsión diaria de la entidad meteorológica; atributo `date` |
| binary_sensor *Soleado* | factor solar por encima del umbral (con histéresis) |
| binary_sensor *Día caluroso* | el máximo previsto de hoy alcanza el límite base de día caluroso; atributos `forecast_max`, `limit` |
| binary_sensor *Fin de semana o festivo* | hoy utiliza las horas de fin de semana; atributo `holiday` (su nombre) |
| binary_sensor *Tormenta* | tormenta (consulta [Cómo funciona](how-it-works.md#storm)); atributos `source` (viento o racha), `value`, `since`, `until`, `wind`, `gust` (km/h) |
| binary_sensor *Helada* | helada: sin movimientos automáticos; atributo `since` |
| binary_sensor *Invierno* | modo invierno activo; atributos `mean_24h`, `mode` |
| binary_sensor *Ausente* | activo mientras la casa cuenta como ausente: nadie en casa durante el tiempo *Ausente tras*, o vacaciones; atributo `since` (cuándo pasó a estar ausente; vacío estando en casa). Sin clase de dispositivo, ya que *Presencia* significaría lo opuesto |
| switch *Vacaciones* | activado: modo vacaciones. La casa cuenta inmediatamente como ausente y las horas del horario se desplazan al azar cada día. Solo tú o una automatización lo activan; la integración nunca lo hace por sí misma. Se conserva entre reinicios |
| select *Modo invierno* | *Auto* (según la media de 24 horas), *Activado*, *Desactivado* |
| switch *Dormir hasta tarde (todas las persianas)* | activa o desactiva dormir hasta tarde para todas las persianas |
| switch *Control automático (todas las persianas)* | desactivado: ninguna persiana se mueve por sí misma, **ni siquiera en una tormenta**; el control manual sigue funcionando. Activado de nuevo: cada persiana va inmediatamente a su posición deseada. Los interruptores *Control automático* propios de las persianas conservan su estado |

## Cada persiana {#each-shutter}

![Página del dispositivo y entidades de una persiana](images/ha-device.png)

| Entidad | Muestra o hace |
|---|---|
| cover *Persiana* (en una veneciana: *Veneciana*) | la posición real (calibrada); abrir, cerrar, detener y ajustar la posición actúan como una acción manual. *Abriendo*/*cerrando* mientras se mueve. Atributos `module_position`, `direction`, `calibrated`, `slit`, `physical_cover` (el id de entidad del cover que mueve). Una veneciana tiene la clase de dispositivo *blind* y muestra la posición de inclinación cuando su cover indica una |
| number *Abertura* | la abertura real en %; ajustarla mueve la persiana allí (manual, ignora la posición máxima) |
| number *Posición máxima* | el control automático nunca abre la persiana más allá |
| number *Posición mínima* | el control automático nunca cierra la persiana más allá |
| number *Posición de protección contra el calor* | posición durante la protección contra el calor |
| number *Posición antideslumbramiento* | posición durante la protección antideslumbramiento |
| number *Deslumbramiento desde* | factor solar (%) a partir del cual el sol cuenta como brillante para la protección antideslumbramiento |
| switch *Control automático* | desactivado: la integración no mueve esta persiana; activado: se mueve inmediatamente a la posición deseada |
| switch *Protección contra el calor* | protección contra el calor para esta persiana |
| switch *Protección antideslumbramiento* | protección antideslumbramiento para esta persiana (desactivada por defecto) |
| switch *Dormir hasta tarde* | permanece cerrada en las próximas fases de rendija y día; termina tras una acción manual o a la hora de *Dormir hasta tarde hasta*. Si se activa después de que esa hora ya haya pasado hoy, se aplica a mañana. Se conserva tras un reinicio |
| binary_sensor *Atascada* (diagnóstico) | activo cuando un movimiento no llegó a su destino, tampoco tras un segundo intento; atributos `target`, `position` (posiciones del módulo). Un problema de reparación notifica lo mismo; ambos desaparecen con el siguiente movimiento que sí llegue (consulta [Cómo funciona](how-it-works.md#did-the-move-arrive)) |
| select *Bloqueo* | *Ninguno*, *Mantener*, *Forzar abierta* o *Forzar cerrada*: muestra el bloqueo de la persiana y establece uno sin hora de finalización; atributo `until` (la hora de finalización de un bloqueo establecido con duración, de lo contrario vacío). Consulta [Bloqueos](how-it-works.md#locks) y la [acción](actions.md) |
| button *Reanudar el control automático* | finaliza una pausa manual y un bloqueo, y mueve la persiana a la posición deseada |
| button *El sol ha dejado la ventana* | registra dónde deja el sol la ventana ahora como un punto de su [horizonte](how-it-works.md#sun-on-the-window) |
| sensor *Motivo* | por qué la persiana está donde está: inactiva, control automático desactivado, control automático en pausa (todas las persianas), manual, calibrando, sol, horario, dormir hasta tarde, tormenta, helada, límite de calor, límite de frío, invierno, deslumbramiento, bloqueada, protección antiencierro, ventilación. Atributos `target_position`, `max_position`, `min_position`, `moves_since_end`, `reference_run` (hay un recorrido de referencia en curso), `slat_step` (veneciana: `pending`, `done` o `none`), `language`, `decision` (lo que propuso cada regla, consulta [Cómo funciona](how-it-works.md#rules-and-priorities)) |
| sensor *Próxima acción* | hora del próximo cambio de fase; atributos `phase`, `position`, `following` (las dos posteriores), `overrides`, y con un sensor de luz `light_gate` (`off`, `waiting`, `passed`, `fallback`), `light_level` y `light_released` (el [control por luz del día](configuration.md#daylight-gate)) |
| sensor *Fase* | noche, rendija, día o anochecer |
| sensor *Estado* | cerrada, rendija (huecos abiertos, listón sobre el alféizar), parcialmente abierta, abierta; atributos `opening`, `module_position` |
| sensor *Calibración* (diagnóstico) | calibrada o sin calibrar; los puntos, el modelo y el ajuste por dirección |
| binary_sensor *Sol en la ventana* | el sol está delante de la ventana y no está bloqueado (solo geometría); atributos `phase` y `glare_phase` (el estado de la protección contra el calor y el deslumbramiento: `open`, `pending`, `shading` o `leaving`), `window_azimuth`, `window_tilt`, `incidence`, `shading_from_depth` (con los campos de habitación), `horizon` (la elevación más baja en la dirección actual del sol, con un horizonte); con un sensor de luz de fachada también `sunny`, `sun_factor`, `lux`, `source` |
| binary_sensor *Pausa manual* | el control automático está en pausa tras una acción manual; atributos `since`, `until`, `source` |

El registro de decisiones (decision trace) incluye una línea *contacts* mientras un contacto de abierto o de oscilante aplica una posición mínima antiencierro o de ventilación, y mientras se mantiene durante un minuto tras cerrarse.

**Ajustes y entidades.** *Posición máxima*, *Posición mínima*, *Posición de protección contra el calor*, *Posición antideslumbramiento*, *Deslumbramiento desde* y los interruptores *Protección contra el calor* y *Protección antideslumbramiento* comienzan con el valor de los *Ajustes* de la persiana (*Control automático* comienza activado). Tras modificar la entidad, su valor se conserva; cambiar el campo en *Ajustes* más adelante no lo sobrescribe. Ejemplo: la *Posición máxima* está al 100 % en *Ajustes*; ajustas el número al 80 %; un cambio posterior en *Ajustes* al 90 % deja el número en el 80 %. Ajústalo en la entidad.
