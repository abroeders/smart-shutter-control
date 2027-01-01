<!-- source: 913369877a87 -->
# Cómo funciona {#how-it-works}

Cada minuto, y cada vez que cambia una entrada, la integración determina para cada persiana dónde debe estar,
y la mueve solo cuando eso cambia.

## Reglas y prioridades {#rules-and-priorities}

Cada regla puede proponer una posición. La primera propuesta por orden de prioridad gana; los *límites superiores* (*caps*) pueden reducirla; una propuesta
*definitiva* no se modifica por reglas de menor prioridad.

| Prioridad | Regla | Propone |
|---|---|---|
| 10 | tormenta | totalmente abierta o totalmente cerrada (definitiva) |
| 11 | helada | no mover (definitiva) |
| 12 | bloqueo | mantener, totalmente abierta o totalmente cerrada, según lo establecido por una automatización (definitiva) |
| 15 | límites de temperatura | cerrada por encima de *Cerrar por encima de* o por debajo de *Cerrar por debajo de* (definitiva) |
| 20 | pausa manual | deja la persiana donde se puso (definitiva) |
| 30 | dormir hasta tarde | cerrada durante las fases de rendija y día |
| 40 | protección contra el calor | como máximo la posición de protección contra el calor (límite superior / cap) |
| 41 | protección antideslumbramiento | como máximo la posición antideslumbramiento (límite superior / cap) |
| 50 | invierno | cerrada todo el día con frío intenso; al anochecer, no subir nunca una persiana cerrada (límite superior / cap) |
| 60 | horario | la posición de la fase actual |

Con el interruptor *Control automático (todas las persianas)* desactivado, no se consulta ninguna regla (tormenta incluida): el
*Motivo* es *Control automático en pausa* y nada se mueve por sí mismo.

Después, la **posición máxima** limita cualquier objetivo automático (salvo el cierre total). El sensor
*Motivo* indica qué regla tomó la decisión; su atributo `decision` enumera lo que dijo **cada** regla, en orden de prioridad:
la posición que propuso (`target`, `cap` o `final`), si fue esa la que decidió (`applied`), o por qué no
propuso nada (`why` con `values`), por ejemplo:

```yaml
- {rule: heat, priority: 40, result: none, why: too_cold, values: {outdoor: 9.5, limit: 22}}
- {rule: glare, priority: 41, result: cap, position: 40, applied: true, why: bright,
   values: {factor: 100, limit: 55}}
```

Códigos: `off`, `night`, `below_horizon`, `above_overhang`, `not_facing` (el sol no da a la
ventana), `not_sunny`, `too_cold`, `waiting` / `leaving` (segundos hasta que finaliza el retardo), `bright` /
`not_bright` (factor solar frente a *Deslumbramiento desde*), `not_day`, `phase`, `calm`, `no_frost`, `within_limits`,
`no_pause`, `not_cold`, `locked` / `unlocked` (la regla de bloqueo), y para los límites inferiores de puertas (listados como
`contacts`, antes de todas las reglas) `opened`, `opened_hold`, `tilted`, `tilted_hold` y `contacts_closed`. La tarjeta muestra la lista bajo **¿Por qué?**. El atributo no se registra en el
historial (cambia en cada evaluación).

![Una tarjeta de persiana con su lista de decisiones abierta: la protección contra el calor limita el 100 % del día al 30 %](images/card-why.png)

**Solo se mueve con los cambios.** El objetivo del horario se envía cuando empieza una fase, cuando cambia un ajuste o cuando
termina una regla superior. Una persiana que se mueva a mitad de una fase se deja allí hasta la siguiente fase.

### Qué regla gana (ejemplos) {#which-rule-wins-examples}

Las reglas se consultan desde arriba; la primera con un objetivo decide, los límites superiores solo lo reducen. `cover.living_room`
tiene *Posición máxima* 100 %, *Posición de protección contra el calor* 30 %, *Posición antideslumbramiento* 40 %. Por la noche a las 22:00 es de noche
(objetivo 0 %), la fase de día quiere 100 %.

| Situación | Propuestas | Resultado | *Motivo* |
|---|---|---|---|
| Día, soleado y 30 °C, sol en la ventana | calor: cap 30 %, horario: 100 % | 30 % | protección contra el calor |
| Lo mismo, y sol brillante (deslumbramiento 40 %) | calor cap 30 %, deslumbramiento cap 40 % | 30 %: el cap más bajo | protección contra el calor |
| Lo mismo, y tormenta (modo *extremo más cercano*) | tormenta (definitiva): las demás quieren 30 %, por debajo de 50 → extremo cerrado | 0 % | tormenta |
| Tormenta, y las demás quieren 100 % (sin sol) | tormenta: 100 es al menos 50 → extremo abierto | 100 % | tormenta |
| Pulsas el interruptor de pared a las 10:00 en mitad de una fase de calor | pausa manual (definitiva) | se queda donde la pusiste hasta la siguiente fase | manual |
| 10:00, bloqueo *Forzar abierta* establecido por una automatización, soleado y caluroso | bloqueo (definitiva) | 100 % | bloqueada |
| El mismo bloqueo, y helada | helada (definitiva, va primero) | no se mueve | helada |
| Cerrar por debajo de 5 °C, exterior 3 °C, abres la persiana a mano | límites de temperatura (15) antes que manual (20) | cerrada de nuevo en segundos | límites de temperatura |
| Día, sin sol, 15 °C, dormir hasta tarde activo | dormir hasta tarde 0 % | 0 % hasta la hora de dormir hasta tarde | dormir hasta tarde |
| Día, cap de calor 30 %, *Posición máxima* 80 % | cap de calor 30 %; el máximo solo limita hacia arriba | 30 % | protección contra el calor |
| El día quiere 100 %, *Posición máxima* 80 % | horario 100 % | 80 % | horario |
| Noche, *Posición mínima* 25 % | horario 0 % | 25 %, tras cerrar primero por completo | horario |
| Se alcanza *Cerrar por encima de*, *Calor: cerrado significa* = *Rendija* | límite de temperatura (definitiva), rendija | la rendija | límite de calor |
| Puerta abierta, *Posición antiencierro* 100 %, cap de calor 30 % | límite inferior tras las reglas | 100 % | protección antiencierro |
| Ventana oscilante, *Posición de ventilación* 50 %, cap de calor 30 % | el límite inferior tras las reglas sube 30 → 50 | 50 % | ventilación |

Un límite inferior de un contacto solo **sube**: con la persiana al 30 % y una posición de ventilación del 20 %, nada
se mueve. Un límite superior (cap) solo baja: la protección contra el calor no sube al 30 % una persiana que ya esté al 20 %.

```mermaid
flowchart LR
  I["entradas: hora, sol, FV o lux, temperaturas, viento"] --> R["reglas por prioridad"]
  R --> L["posición mínima y máxima"]
  L --> C["calibración: posición real → del módulo"]
  C --> M["cover.set_cover_position, solo cuando cambia el objetivo;<br/>totalmente abierta/cerrada mediante cover.open_cover / close_cover"]
```

## El día de una persiana {#the-day-of-a-shutter}

```mermaid
stateDiagram-v2
    [*] --> Noche
    Noche --> Rendija: hora de rendija (entre semana o fin de semana)
    Rendija --> Dia: hora de apertura
    Noche --> Dia: hora de apertura (sin fase de rendija)
    Dia --> Anochecer: atardecer + minutos de anochecer
    Anochecer --> Noche: atardecer + minutos de cierre, dentro de no antes / no después
    Dia --> Noche: (sin fase de anochecer)
```

Los fines de semana y festivos usan las horas de fin de semana. Con *No antes del amanecer*, la mañana espera al sol.
El amanecer y el atardecer se calculan a partir de tu ubicación en Home Assistant.

### Luz del día {#daylight-gate}

Con el [control por luz del día](configuration.md#daylight-gate), los cambios de la mañana, del anochecer y de la noche esperan al
nivel de luz de un sensor exterior. La hora programada es el momento más temprano; el cambio se produce cuando el nivel
se ha mantenido durante el tiempo de espera, y a más tardar a las horas fijadas en *Abrir no después de* o *Cerrar no después de*.

```mermaid
stateDiagram-v2
    [*] --> Esperando: hora programada alcanzada
    Esperando --> Liberado: nivel mantenido durante el tiempo de espera
    Esperando --> Alternativa: hora límite alcanzada
    Liberado --> [*]: día siguiente
    Alternativa --> [*]: día siguiente
```

Una vez liberado, un cambio permanece liberado para ese día: ya no se consulta el nivel de luz. Sin sensor de luz,
con un sensor no legible a la hora límite o con el control por luz del día desactivado, el horario funciona como siempre.

### Posición nocturna y recorrido de referencia {#night-position-and-reference-run}

La fase de noche va a la *Posición nocturna* (0 % = cerrada), a la rendija con *Rendija nocturna*, o a la *Posición mínima* cuando
esta es más alta. Por encima del 0 % la persiana primero se cierra por completo (*primero cerrada*), de modo que el módulo corrige su estimación de
posición cada noche.

Un módulo ejecuta las posiciones intermedias con su propia estimación del tiempo de recorrido y solo la corrige en un extremo. La
integración cuenta los comandos de posición desde que la persiana llegó por última vez a un extremo (también a mano, o con los
botones del propio módulo). Tras *Recorrido de referencia tras* movimientos (4 por defecto), el siguiente movimiento automático va primero a
un extremo y luego a su posición. El extremo es el de la ruta más corta; el extremo abierto se omite por debajo de una
*Posición máxima* del 100 % (algo puede bloquear la persiana), el extremo cerrado mientras un contacto de puerta o de ventana oscilante
la mantiene arriba. No durante la helada, una pausa manual, un bloqueo `hold` o la calibración; una tormenta va a un extremo
de todos modos. El sensor *Motivo* de la tarjeta muestra `reference_run` mientras hay uno en curso. Consulta
[Persianas que nunca llegan a un extremo](calibration.md#shutters-that-never-reach-an-end).

## Sol en la ventana {#sun-on-the-window}

La integración calcula la posición del sol (algoritmo NOAA, aproximadamente 0,1°) y el ángulo de incidencia `i`
entre el sol y la normal hacia el exterior de la ventana:

```
cos i = sin α · cos β + cos α · sin β · cos(γ − A)
```

con la elevación del sol `α`, el acimut del sol `γ`, la orientación de la ventana `A` y la inclinación de la ventana `β`. El sol está **en la
ventana** cuando se encuentra sobre el horizonte, entre la elevación mínima y máxima del sol de la persiana, y
`i` es menor que el mayor ángulo de incidencia (85°).

**Horizonte.** Los edificios y los árboles bloquean un sol bajo a diferentes alturas en distintas direcciones. Pulsa el
botón *El sol ha dejado la ventana* (en el dispositivo de la persiana, o en la tarjeta mientras la protección contra el calor o antideslumbramiento la haya bajado) en
el momento en que el sol desaparezca detrás de un obstáculo: la dirección y elevación actuales del sol se convierten en un punto del
horizonte de la ventana, y el sol deja de dar en la ventana de inmediato. Un punto a menos de 3° de dirección sustituye a uno más
antiguo. Entre puntos, el horizonte se interpola; los puntos de los extremos se extienden 15° más; en el resto solo
se aplica la *Elevación mínima del sol*. Cuenta el valor más alto de los dos. Consulta y edita los puntos en
*Volver a configurar → Horizonte*.

## ¿Hay sol? {#is-it-sunny}

El controlador base utiliza **una** fuente de sol: potencia FV o sensores de luz (lux), nunca ambas.

Ambas son una medida directa de la luz solar, pero su valor con cielo despejado depende de los paneles o del lugar donde
esté el sensor. La integración lo **aprende**: el cielo se divide en celdas según la posición del sol (10° × 5°), y para
cada celda conserva el valor diario alto (percentil 95) de los últimos 30 días. El **factor solar** es el
valor actual como proporción de esa referencia. Soleado desde el 60 %, deja de estar soleado por debajo del 45 %.

Hasta que una celda tenga un historial de 7 días:

| Fuente de sol | Entonces |
|---|---|
| Potencia FV | una curva aproximada de cielo despejado a partir de la potencia pico FV, si está configurada |
| Sensores de luz | soleado a partir de un límite fijo (30 000 lx), no soleado por debajo del 80 % de este |

La curva FV aproximada utiliza el ángulo de incidencia del sol sobre los paneles (*Inclinación de los paneles* y *Orientación de los paneles*), por lo que se espera
que un sol bajo de invierno sobre paneles inclinados rinda mucho más que sobre paneles planos. Solo modela la luz
solar directa; con el sol bajo, la mayor parte de la potencia FV es luz difusa, por lo que la curva nunca baja del valor para paneles
planos con el sol a **10°**. Mientras la referencia es reciente, el estado de la entidad meteorológica interviene: por debajo de
10° decide (`sunny` o `partlycloudy`: soleado), y a partir de 10° un cielo que no sea soleado (`cloudy`, `rainy`,
`fog`, …) veta el sol brillante. El factor se sigue mostrando; `source` es entonces `pv_peak_weather`. Por tanto, un día gris
no cuenta como sol brillante. Los atributos del factor solar
`learned_days` y `learned_days_needed` muestran hasta qué punto está aprendida la celda actual.

Sin valores (o sin fuente de sol), utiliza el estado de la entidad meteorológica y, en caso contrario, únicamente la geometría.

### Aprendizaje (las primeras semanas) {#learning-the-first-weeks}

La integración se **entrena a sí misma** en tu instalación: no sabe de antemano cuánta potencia FV o luz
dan tus sensores con cielo despejado. Lo aprende a partir de los valores que observa, por celda del cielo.

- Una celda es fiable tras **7 días** con datos. Una celda solo recibe datos mientras el sol está en ella, por lo que las
  celdas del mediodía se aprenden primero, las de primera hora de la mañana y última de la tarde más adelante, y las posiciones solares de
  otra estación solo en esa estación: el aprendizaje continúa a lo largo del año.
- Cada celda conserva los **últimos 30 días**, por lo que la referencia sigue las estaciones, paneles sucios o limpios, un árbol
  que creció o fue talado, o paneles adicionales.
- Hasta que una celda esté aprendida, la integración utiliza la curva aproximada a partir de *Potencia pico FV* (o el límite fijo en lux)
  y, a partir de 10°, el estado de la entidad meteorológica (véase más arriba). El sensor *Factor solar* muestra cuál: el atributo
  `source` es `pv_peak` o `pv_peak_weather` (sensores de luz: `lux_limit`) durante el aprendizaje, y `learned` (sensores de
  luz: `lux_learned`) después; `learned_days` y `learned_days_needed` muestran el grado de avance de la celda actual.
- La temperatura exterior media de 24 horas del modo invierno comienza en el momento de la instalación: durante el primer día abarca las
  horas transcurridas desde entonces.

Qué hacer durante el aprendizaje:

- Introduce la *Potencia pico FV* de los paneles (consulta [Configuración](configuration.md#sources)), la *Inclinación de los paneles*
  y la *Orientación de los paneles*, así como una entidad meteorológica: cuanto mejor sea la curva aproximada, mejores serán las primeras semanas.
- No ajustes *Soleado desde* o *Deslumbramiento desde* según lo que ocurra durante la primera semana: revísalo una vez que `source` sea
  `learned` en las horas del día que importen.
- No se pierde nada tras una actualización o reinicio: los valores aprendidos quedan almacenados. Eliminar el controlador base
  inicia de nuevo el aprendizaje.

Ejemplo: instalada el 1 de marzo, `cover.living_room` mira al sur. Las celdas alrededor del mediodía alcanzan sus 7 días hacia
el 8 de marzo. Una celda de la mañana por la que pasa el sol durante media hora al día en días despejados también cuenta ya con 7 días de datos
para entonces. La integración cuenta días con datos, no días soleados: los días grises apenas reducen la referencia, ya que
se trata del valor alto (percentil 95) de los días. Una celda aprendida durante una semana sin cielo despejado empieza demasiado
baja y se corrige en los siguientes días despejados. En primavera el sol está más alto cada semana, por lo que en mayo el
sol del mediodía se encuentra en celdas en las que nunca estuvo en marzo: esas se aprenden en mayo.

**Sensores de luz:** cuenta el valor más alto de los sensores del controlador base. Una persiana puede tener su propio
**sensor de luz de fachada**; ese sensor decide entonces para esa persiana, con su propia referencia aprendida. Muchos
sensores de movimiento solo miden hasta unos pocos miles de lux y no pueden distinguir el sol de una nube brillante: la página de fuentes
muestra el valor más alto de los últimos 30 días de cada sensor.

### Factor solar y límite de deslumbramiento: ejemplos {#sun-factor-and-glare-threshold-examples}

**Referencia aprendida (FV).** `sensor.pv_power` alcanzó 4000 W en los días más despejados alrededor de esta posición del sol
(la referencia). Entonces:

| `sensor.pv_power` | Factor solar | ¿Soleado? |
|---|---|---|
| 1600 W | 40 % | no |
| 2400 W | 60 % | sí, a partir de aquí |
| 2000 W | 50 % | sigue siendo sí (el estado soleado se mantiene hasta el 45 %) |
| 1700 W | 42 % | no, por debajo del 45 % (1800 W) |
| 2800 W | 70 % | sí; con *Deslumbramiento desde* al 70 % empieza la protección antideslumbramiento |
| 2200 W | 55 % | sigue habiendo deslumbramiento (se mantiene hasta 15 puntos por debajo de *Deslumbramiento desde*) |
| 2000 W | 50 % | termina el deslumbramiento |

**Referencia reciente, potencia pico FV.** Con 5 kWp, paneles a 35° orientados al sur y el sol a una elevación de 55° justo
al sur, el sol incide perpendicularmente sobre los paneles: la curva aproximada espera 0,8 × 5000 W = 4000 W. Soleado desde
2400 W. Un cielo gris de la entidad meteorológica aún lo veta a partir de 10° de elevación.

**Referencia reciente, sensor de luz.** El límite fijo de 30 000 lx corresponde a una referencia de 50 000 lx. 35 000 lx es
el 70 %, por lo que apenas alcanza *Deslumbramiento desde* al 70 %; soleado desde 30 000 lx, no soleado por debajo de 24 000 lx.

Aumenta *Deslumbramiento desde* (80 %) si la persiana baja con una luz que no te molesta; redúcelo (50 %) para que reaccione
antes.

## Protección contra el calor {#heat-protection}

Cuando el sol da a la ventana, está soleado y hace calor (temperatura exterior o de la habitación en o por encima del
límite), la persiana baja a su posición de protección contra el calor tras 5 minutos. Vuelve a subir 20 minutos después de que
cese una de estas condiciones, o de inmediato cuando el sol ha dejado atrás la ventana. El paso de nubes no hace que suba
y baje continuamente.

La protección contra el calor también se activa cuando no se dispone de temperatura exterior ni de la habitación (cuenta como caluroso).
Tras un reinicio, una persiana cuyas condiciones ya se cumplan pasa a la posición de protección contra el calor de inmediato, sin los 5 minutos.
La pausa manual, el modo de dormir hasta tarde y el bloqueo se conservan tras un reinicio.

**Día caluroso.** Con una entidad meteorológica, la integración lee la máxima de hoy de su previsión diaria al inicio
(y en cuanto la entidad meteorológica esté disponible) y cada 30 minutos. Cuando alcanza *Día caluroso desde (previsión)* (28 °C; una persiana puede usar su propio valor),
la protección contra el calor ya no espera a la temperatura exterior o de la habitación: en ese día, la persiana baja tan
pronto como el sol da en la ventana y está soleado, tras los mismos 5 minutos, incluso en una mañana fresca. Dejarlo vacío en
los ajustes base desactiva esto; sin entidad meteorológica o sin previsión diaria nada cambia.

**La posición de protección contra el calor sigue al sol.** Con *Parte inferior de la ventana sobre el suelo*, *Altura de la ventana* (o la
de la calibración) y *Sol dentro de la habitación* configurados, la protección contra el calor y antideslumbramiento bajan la persiana solo lo necesario
para mantener el sol directo dentro de esa profundidad sobre el suelo. Para una ventana vertical, con la elevación del sol `e` y `γ`
como el ángulo horizontal del sol respecto a la normal de la ventana, el ángulo de perfil es `tan φ = tan e / cos γ`; la luz a través
de la parte superior de una abertura `o` por encima del borde inferior del cristal `s` llega a `(s + o) / tan φ` en la habitación, por lo que

```
o = depth · tan φ − s          position = 100 · o / window height
```

La posición se redondea hacia abajo al 10 %, nunca por debajo de la *Posición de protección contra el calor* / *Posición antideslumbramiento* fija, y
cambia como máximo una vez cada 15 minutos. Así, un sol alto de verano deja la mayor parte de la ventana abierta; un sol bajo la
cierra hasta la posición fija. Una ventana inclinada mantiene la posición fija. *Sol en la ventana* muestra la posición
calculada como `shading_from_depth`.

## Protección antideslumbramiento {#glare-protection}

La protección contra el calor necesita calor; un sol bajo de invierno puede deslumbrar en un día frío. La **protección antideslumbramiento** (interruptor por
persiana, desactivado por defecto) baja la persiana a su **posición antideslumbramiento** tras 5 minutos cuando:

- el sol está en **esta ventana** (la misma orientación de la ventana, inclinación, mayor ángulo de incidencia y elevaciones
  del sol que en la protección contra el calor), por lo que una ventana al norte nunca reacciona a un sol en el sur;
- el sol es **brillante**: el factor solar (potencia FV o luz como proporción de su valor con cielo despejado, o el factor propio
  del sensor de luz de fachada) está en o por encima de *Deslumbramiento desde* (70 %). Sin un factor solar, decide *Soleado*;
- es la fase de **día** del horario (no rendija, anochecer o noche).

No tiene en cuenta la temperatura y también actúa en invierno. Una vez bajada, permanece así hasta que el factor solar esté 15
puntos por debajo de *Deslumbramiento desde*; vuelve a subir 20 minutos después de que una condición desaparezca, o de inmediato cuando el sol abandona
la ventana o finaliza la fase de día. Si la protección contra el calor también está activa, gana la posición más baja.

## Control manual {#manual-operation}

Un cambio de posición que la integración no haya enviado es **manual**: un interruptor de pared, un mando a distancia, la aplicación del módulo o
las entidades propias cover y *Abertura* de la integración. Con un sensor de potencia del motor, un movimiento manual se detecta en un
segundo. Esto también es aplicable mientras la propia integración está moviendo la persiana: pulsar el interruptor en contra de la
dirección de un movimiento automático, o detenerlo a mitad de camino (con un sensor de potencia), cuenta como manual, y la
integración no vuelve a enviar su posición. Entonces:

| Tras una acción manual | Efecto |
|---|---|
| pausa hasta la siguiente fase (por defecto) | el control automático no toca la persiana hasta el siguiente cambio de fase |
| pausa durante un tiempo | … durante *Pausa tras una acción manual* (120 min) |
| ignorar | sin pausa |

El control automático se **reanuda**:
- cuando termina la pausa (la persiana se mueve entonces a la posición deseada);
- con el botón *Reanudar el control automático*, o activando el interruptor *Control automático*: la persiana se mueve de inmediato;
- cuando mueves la persiana a mano a la posición que el control automático quería de todos modos.

Una acción manual también finaliza el modo de dormir hasta tarde. La tormenta sigue actuando durante una pausa, al igual que los límites de temperatura (van
antes de la pausa).

**Ejemplos** para `cover.living_room`, con la opción por defecto *pausa hasta la siguiente fase*. La fase de día comienza a las
07:00, el anochecer a las 20:00:

| Hora | Qué ocurre | Resultado |
|---|---|---|
| 09:00 | cierras la persiana desde el interruptor de pared | en pausa; la protección contra el calor y el horario no la tocan |
| 15:00 | sigue en pausa, el sol da en la ventana y hace 30 °C | permanece cerrada; sin movimiento de calor |
| 20:00 | comienza la fase de anochecer | fin de la pausa; la persiana se mueve a la posición de anochecer |

Con *pausa durante un tiempo* (120 min), el mismo interruptor a las 09:00 devuelve el control a las 11:00: la persiana se mueve
entonces a lo que se desea. Con *ignorar* no hay ninguna pausa: la siguiente evaluación (en cuestión de segundos) envía
la posición deseada de nuevo, por lo que la persiana regresa casi de inmediato. Utilízalo si quieres que el interruptor de pared solo
sirva para ajustar ligeramente, no para anular el control automático.

Si a las 09:00 la posición deseada es del 100 % y abres la persiana al 100 % a mano, la pausa termina de inmediato
(hiciste lo que el control automático deseaba).

## Bloqueos {#locks}

Una automatización puede bloquear una persiana con la [acción](actions.md) `smart_shutter_control.set_lock`, o puedes
ajustar el selector *Bloqueo* de la persiana. El bloqueo es una regla independiente, y mientras esté activo decide sobre
todo lo que esté por debajo de él. Los modos:

| Modo | La persiana |
|---|---|
| *Mantener* | no es movida por la integración; se queda donde está |
| *Forzar abierta* | se abre del todo (100 %), también por encima de la *Posición máxima*: una orden explícita, como el control manual |
| *Forzar cerrada* | se cierra del todo (0 %) |
| *Ninguno* | no está bloqueada |

**Orden.** La tormenta va primero, luego la helada y después el bloqueo: en una tormenta la persiana va a la posición de tormenta
y con helada no se mueve, diga lo que diga el bloqueo; el bloqueo vuelve a aplicarse cuando estas finalizan. Los límites de temperatura,
la pausa manual, dormir hasta tarde, la protección contra el calor y antideslumbramiento, el invierno y el horario no se utilizan mientras el
bloqueo está activo.

**Límites inferiores de puertas.** Los límites inferiores antiencierro y de ventilación se aplican después de las reglas (véase más abajo): una persiana con *Forzar cerrada*
sigue subiendo a su posición antiencierro o de ventilación mientras la puerta esté abierta o la ventana esté
oscilante, y vuelve a cerrarse después. El *Motivo* es entonces *Protección antiencierro* o *Ventilación*.

**Cómo termina un bloqueo.**

- Ha transcurrido su duración (un bloqueo establecido sin duración dura hasta que se termina).
- La acción con modo *Ninguno*, o el selector establecido en *Ninguno*.
- Cualquier acción manual sobre esa persiana (interruptor de pared, mando a distancia, aplicación, o la propia entidad cover o de abertura de la integración): el bloqueo termina y sigue el [control manual](#manual-operation) habitual.
- El botón *Reanudar el control automático*, que también termina una pausa manual.

Cuando termina un bloqueo, la persiana se mueve a lo que el control automático desee. Un nuevo bloqueo sustituye al que estuviera
activo, con su modo y hora de finalización. Con el interruptor *Control automático* de la persiana desactivado, o *Control automático
(todas las persianas)* desactivado, nada se mueve; el bloqueo se conserva y se aplica de nuevo cuando el control vuelva a estar activo, salvo que
haya expirado. Un bloqueo y su hora de finalización se conservan tras un reinicio. Mientras se ejecuta el asistente de calibración, el bloqueo espera.

El sensor *Motivo* muestra *Bloqueada*, y el registro de decisiones indica qué modo.

**Ejemplos.** `cover.living_room` tiene un horario diario y protección contra el calor:

| La automatización establece | A las 14:00, soleado y 30 °C | Resultado |
|---|---|---|
| `hold`, 120 minutos, a las 13:00 | la protección contra el calor quiere 30 % | la persiana se queda donde está hasta las 15:00; después se mueve al 30 % |
| `force_open`, sin duración | bajaría | 100 % hasta que el bloqueo se ponga en `none` |
| `force_closed` durante 60 minutos (película) | – | 0 % hasta que pase la hora; luego lo que las reglas quieran |
| `hold`, luego pulsas el interruptor de pared | – | el bloqueo termina; sigue la pausa manual habitual |
| `hold` mientras el viento supera el límite | decide la tormenta | la persiana va a la posición de tormenta; el mantenimiento se aplica de nuevo tras la tormenta |

## Protección antiencierro y ventilación {#lockout-and-ventilation}

Un contacto de abierto sube la persiana de inmediato a su posición antiencierro y la mantiene allí mientras la puerta o la
ventana esté abierta. Una pausa manual en curso termina, pero se respeta un movimiento manual mientras esté abierta. En una tormenta, el
límite inferior antiencierro significa totalmente abierta, y puede ir por encima de la posición máxima. Abierto y oscilante a la vez utilizan el
límite inferior antiencierro.

Un contacto de oscilante mantiene la persiana en la posición de ventilación, o en la rendija cuando la *Posición de ventilación*
está vacía. La ventilación es confort: la posición máxima y la tormenta se siguen aplicando.

Nada se mueve durante una helada (la persiana puede estar congelada), durante la calibración, con el interruptor *Control automático*
de la persiana desactivado o con toda la integración en pausa. Un contacto que no esté disponible conserva su último estado.

Cuando un contacto se cierra, el límite inferior continúa durante un minuto para que una breve entrada o salida no mueva la persiana.
Tras esa retención, la persiana se mueve a la posición que las reglas desean. El *Motivo* es *Protección antiencierro* o
*Ventilación* mientras el contacto la sube o la mantiene.

**Ejemplos.** `cover.living_room` tiene *Posición antiencierro* 100 %, *Posición de ventilación* 30 %, *Posición máxima* 80 %,
y el horario la ha cerrado (0 %) para la noche. `binary_sensor.terrace_door` es el contacto de abierto,
`binary_sensor.kitchen_window` el de oscilante:

| Momento | Resultado |
|---|---|
| 22:00 se abre la puerta de la terraza | la persiana sube al 100 % (por encima del máximo: la seguridad es lo primero) |
| 22:05 se cierra la puerta | se queda al 100 % durante 60 s, luego va al 0 % |
| 22:10 la puerta está cerrada y la ventana está oscilante (la propia persiana de la ventana de la cocina funciona igual) | la persiana va al 30 % y se mantiene allí |
| 22:15 tanto abierta como oscilante | 100 %: gana abierto |
| en una tormenta con la puerta de la terraza abierta | 100 %: el límite inferior antiencierro significa totalmente abierta |
| helada, puerta abierta | no se mueve: la persiana puede estar congelada |
| *Posición de ventilación* vacía | la persiana va a la rendija, la abertura más pequeña por encima de cerrada |

## ¿Llegó el movimiento? {#did-the-move-arrive}

Tras cada posición que la integración envía (automática o a través de sus propias entidades), comprueba que la
persiana haya llegado: con un sensor de potencia del motor cuando el motor se ha detenido (como muy pronto tras 10 s, de modo que una
orden que nunca arrancó el motor también se detecte), sin él tras 1,5 × el tiempo de recorrido + 30 s
(180 s cuando no se conoce el tiempo de recorrido). Consulta al módulo su posición y acepta un margen de ±2 %. Si la
persiana no está allí, la misma orden se envía **una vez más**. Si tampoco llega, el sensor binario
*Atascada* se activa y aparece un aviso de reparación en *Ajustes → Reparaciones*; ambos desaparecen con el siguiente movimiento
que llegue. Un movimiento manual intermedio (interruptor de pared, mando a distancia) cancela la comprobación. También la cancela **Parar** en la entidad cover propia de la integración: un movimiento que detuviste no se vuelve a enviar. El control automático continúa como
de costumbre: estar atascada no bloquea la siguiente decisión.

## Tormenta {#storm}

Hay tormenta mientras la velocidad del viento o las rachas estén en o por encima de su límite, hasta 15 minutos después del último valor
por encima de este. Durante una tormenta, una persiana con control automático está **únicamente totalmente abierta o totalmente cerrada**, nunca
en una posición intermedia (las lamas semiabiertas ofrecen resistencia al viento):

- *extremo más cercano* (por defecto): el extremo más próximo a lo que las demás reglas quieren en ese momento. Una persiana bloqueada abierta de día se cierra
  cuando comienza la tarde.
- *totalmente abierta* o *totalmente cerrada*: siempre ese extremo.
- Una persiana cuya posición máxima esté por debajo del 100 % se cierra.

Un movimiento manual a una posición intermedia se devuelve a un extremo en cuestión de segundos; arrastrar en la tarjeta se ajusta
a un extremo.

Una veneciana ignora *Posición de tormenta* y la posición máxima: siempre sube del todo.

| Situación | Persiana enrollable | Persiana veneciana |
|---|---|---|
| tormenta, *extremo más cercano*, máximo 100 % | extremo más cercano | 100 % |
| tormenta, máximo 80 % | 0 % | 100 % |
| tormenta, *totalmente cerrada* | 0 % | 100 % |

### Más calma de noche {#longer-calm-in-the-dark}

Una persiana o veneciana que vuelve a bajar de noche hace ruido, por eso el fin de la tormenta puede ser más
estricto mientras el sol está bajo el horizonte. Los límites nocturnos nunca inician una tormenta, solo mantienen
una en curso. Un ejemplo con *Tormenta: velocidad del viento desde* 22 km/h, *La tormenta termina tras* 10 min,
*De noche: la tormenta termina tras* 70 min y *De noche: calma por debajo de (viento)* 14 km/h:

| Hora | Viento | Resultado |
|---|---|---|
| 23:00 | 25 km/h | tormenta, totalmente arriba |
| 23:10 | 18 km/h | por debajo del límite de tormenta pero sin calma: la espera vuelve a empezar |
| 23:30 | 8 km/h | calma, la última agitación fue a las 23:10 |
| 00:20 | 8 km/h | 70 minutos después de las 23:10: la tormenta termina y vuelve la posición de noche |

De día, esos mismos 18 km/h no retrasan nada: la tormenta termina 10 minutos después del último valor de 22 km/h
o más. El atributo `until` del sensor de tormenta muestra el fin previsto.

## Persianas venecianas: las lamas {#venetian-blinds-the-slats}

(Experimental.) Cada situación tiene su propia apertura de lamas: tras la protección solar, una mañana oscura (el control
por luz del día espera), el día, el anochecer y la noche (consulta [Persianas venecianas](configuration.md#venetian-blinds)). Una vez
que la veneciana está donde debe y la situación quiere una apertura distinta de la que tienen las lamas, el control
la ajusta: con la posición de inclinación o con una subida corta. Una tormenta, la helada, un bloqueo, los contactos de ventana y una
pausa manual no dan ningún paso de lamas. Tras una subida corta, la veneciana queda unos puntos porcentuales más alta que su objetivo; el
control lo recuerda y no la vuelve a bajar, lo que cerraría las lamas. Los avisos durante el movimiento
no se toman por control manual; un movimiento hacia abajo durante el paso sí.

## Helada {#frost}

En o por debajo del límite de helada, las persianas no se mueven automáticamente: pueden estar congeladas en el marco. La helada
termina 60 minutos después de que la temperatura suba por encima del límite. La tormenta sigue actuando durante la helada.

## Invierno {#winter}

El modo invierno está activo mientras la temperatura exterior media ponderada en el tiempo de las últimas 24 horas esté por debajo de 12 °C (o
cuando el selector *Modo invierno* esté en *Activado*). En invierno:

- a o por debajo de −5 °C una persiana permanece **cerrada todo el día** como aislamiento (una acción manual lo anula);
- por la tarde, una persiana abierta pasa a la posición de anochecer y luego se cierra como de costumbre, pero una persiana que ya esté cerrada
  **permanece cerrada**;
- con sol en la ventana durante el día, el horario la abre para aprovechar el calor solar gratuito (la protección contra el calor no
  actúa con frío).

## Ausente y vacaciones {#away-and-holiday}

La casa cuenta como **ausente** cuando la entidad de presencia (una zona, persona, device tracker, grupo o sensor binario,
configurada en *Ausente y vacaciones*) ha indicado durante *Ausente tras* (15 minutos) de forma ininterrumpida que no hay nadie en casa, o
cuando el interruptor *Vacaciones* está activado. Volver a casa cuenta de inmediato. Un estado `unknown` o `unavailable` cuenta como
en casa, por lo que nada cambia si se cae un sensor. Tras un reinicio sin nadie en casa, la casa vuelve a contar como ausente
trascurridos los minutos de *Ausente tras* desde el inicio. Sin una entidad de presencia la casa nunca está ausente, salvo que sean vacaciones.
El sensor binario *Ausente* lo muestra.

Mientras estás ausente:

- La **protección contra el calor** comienza a temperaturas más bajas: ambos límites son *Ausente: protección contra el calor más baja en* (3 °C)
  más bajos, para cada persiana, incluso para una con sus propios límites. La posición de protección contra el calor, el sol, la comprobación de soleado y
  el límite de previsión de día caluroso se mantienen tal cual. Ejemplo: con los valores por defecto, una persiana protege del calor con una temperatura exterior
  de 22 °C o una temperatura de la habitación de 24 °C; mientras estás ausente, protege del calor a **19 °C o 21 °C**.
- La **protección antideslumbramiento** no hace nada. Una persiana bajada por deslumbramiento vuelve a subir mediante el retardo de apertura habitual.
- Todo lo demás (horario, invierno, tormenta, helada, bloqueos, control manual, puertas y ventanas) permanece sin cambios. Con tiempo
  fresco no hay protección adicional: la ganancia solar invernal se mantiene.

Cuando alguien vuelve a casa, en la siguiente evaluación se aplican de nuevo los límites habituales. La protección contra el calor finaliza entonces mediante
su retardo de apertura habitual, por lo que una persiana no salta hacia arriba en el instante en que se abre la puerta.

### Vacaciones: una casa habitada {#holiday-a-lived-in-house}

En vacaciones, cada hora del horario se desplaza un poco, para que las persianas no abran y cierren exactamente al mismo
minuto cada día. La mañana (rendija y apertura) se desplaza un número aleatorio de minutos, la tarde (anochecer y
cierre) otro distinto, cada uno entre −*Vacaciones: desplazamiento horario hasta* y +*Vacaciones: desplazamiento horario hasta* (30 minutos por
defecto). El orden rendija → apertura y anochecer → cierre se mantiene.

- Los desplazamientos varían por día y por persiana, pero no por reinicio: proceden de un número aleatorio generado una vez y
  almacenado, la fecha y la persiana, por lo que un reinicio o una recarga ofrece las mismas horas para el mismo día.
- El desplazamiento se aplica **después** de los límites habituales, por lo que en vacaciones una persiana puede abrir hasta 30 minutos antes del amanecer
  o cerrar hasta 30 minutos después de la hora de cierre más tardía.
- Las horas entre semana y en fin de semana siguen el calendario como de costumbre. *Dormir hasta tarde* no cambia.

Ejemplo: una persiana que abre a las 07:30 abre a las 07:12 en un día de vacaciones (desplazamiento matinal de −18) y a las 07:51 en
otro (+21). La tarde se desplaza de forma independiente: con un cierre a las 20:00 y un desplazamiento de la tarde de +21 se cierra
a las 20:21. El registro de decisiones del horario muestra los desplazamientos de hoy como `shift_morning` y `shift_evening`
(minutos). Ausente y vacaciones no añaden ningún motivo nuevo: una persiana en protección contra el calor sigue mostrando *Sol*.

La integración nunca activa *Vacaciones* por sí misma; utiliza una automatización (un calendario, una ausencia prolongada) si
así lo deseas.
