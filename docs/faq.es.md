<!-- source: 56ddeee7bd0c -->
# Preguntas frecuentes y problemas {#faq-and-troubleshooting}

## Preguntas frecuentes {#faq}

**¿Sustituye el control propio de mis módulos de persiana?**
No. Mueve tus entidades cover existentes. Los interruptores de pared y los mandos a distancia siguen funcionando; la integración lo detecta y se pausa (consulta [control manual](how-it-works.md#manual-operation)).

**¿Necesito paneles FV?**
No. Elige en su lugar sensores de luz (lux) como fuente de sol, o ninguna: entonces la integración utiliza la entidad del tiempo, y en caso contrario únicamente la geometría (la protección contra el calor actúa entonces siempre que el sol dé a la ventana y haga calor).

**¿Qué sensor de luz funciona bien?**
Uno que mida el sol directo: 50 000–100 000 lx. Muchos detectores de movimiento se quedan en unos pocos miles de lux; la página de fuentes muestra el valor más alto de cada sensor en los últimos 30 días y avisa cuando probablemente se satura.

**¿Tengo que calibrar?**
No, pero sin calibración el 50 % significa la mitad del tiempo de recorrido (que normalmente está bastante por debajo de la mitad de la ventana), y la posición de rendija utiliza una posición fija del módulo (20 %).

**¿Puede una persiana tener horarios diferentes?**
Sí: *Volver a configurar → Sustituciones del horario*. Todo lo que dejes en *Heredar* sigue el horario base.

**¿Cómo evito que la integración mueva una persiana?**
Desactiva su interruptor *Control automático*.

**¿Puedo usarlo en automatizaciones?**
Sí. Utiliza la entidad cover de la persiana proporcionada por la integración (sus movimientos cuentan como manuales), los interruptores *Control automático* y *Dormir hasta tarde*, y el botón *Reanudar el control automático*.

**¿Cómo cierro todas las persianas ante un aviso de granizo, o las dejo sin mover mientras limpio las ventanas?**
Bloquéalas desde una automatización con la acción `smart_shutter_control.set_lock`: *Forzar cerrada* durante un tiempo, *Forzar abierta*, o *Mantener* para dejarlas donde están. La tormenta y la helada siguen teniendo prioridad, y una puerta abierta sigue levantando una persiana cerrada. Consulta [Acciones](actions.md).

**¿Cómo determino la orientación de mi ventana?**
Sostén una aplicación de brújula plana contra el cristal con el borde superior apuntando hacia fuera de la ventana: la lectura es la dirección. El sur es 180°, el oeste 270°. Una ventana orientada 20° al oeste del sur es 200°. Con un valor incorrecto, el sol dará a la ventana en el momento equivocado del día: comprueba el sensor binario *Sol en la ventana* al mediodía (sur) o por la tarde (oeste). Más detalles en [Configuración](configuration.md#window-direction-tilt-and-sun-elevations).

**¿Cuál es la diferencia entre *Posición máxima* y *Posición abierta*?**
*Posición abierta* es lo que solicita el horario en la fase de día. *Posición máxima* limita cualquier objetivo automático (salvo el cierre). Con una *Posición abierta* del 100 % y una *Posición máxima* del 80 %, la persiana se abre al 80 %; con una *Posición abierta* del 60 % y una posición máxima del 80 %, al 60 %. Consulta [Posición máxima](configuration.md#maximum-position).

**Dos reglas no coinciden. ¿Cuál gana?**
La que tenga el número de prioridad más bajo, con la excepción de que la protección contra el calor y el deslumbramiento solo bajan y gana la posición más baja. Tormenta, helada, bloqueo, límites de temperatura y pausa manual van antes. Consulta [Qué regla gana](how-it-works.md#which-rule-wins-examples).

**He cambiado un valor en los Ajustes de la persiana, pero no cambia nada.**
La posición máxima, las posiciones de protección contra el calor y antideslumbramiento, *Deslumbramiento desde* y los interruptores *Protección contra el calor* y *Protección antideslumbramiento* también son entidades. Una vez que has cambiado la entidad, su valor se conserva. Modifícalo en la entidad (consulta [Entidades](entities.md#each-shutter)).

**Dormir hasta tarde: ¿qué hace?**
El interruptor *Dormir hasta tarde* mantiene la persiana cerrada en las próximas fases de rendija y día, hasta *Dormir hasta tarde hasta* (por ejemplo, las 09:00) o hasta una acción manual. Si se activa después de las 09:00, se aplica a mañana por la mañana.

**¿Por qué no se abre la persiana por completo?**
Comprueba la *Posición máxima* y la *Posición abierta* del horario. El control automático nunca supera la posición máxima; manualmente sí se puede.

<a id="why-does-the-shutter-never-show-closed"></a>
**¿Por qué la persiana nunca aparece como *cerrada*?**
Con una *Posición mínima* (o una *Posición nocturna* superior al 0 %, o *Rendija nocturna*) la persiana se queda corta del 0 %, y
Home Assistant muestra un cover como *cerrado* solo al 0 %. Una automatización que espera a *cerrado* nunca se dispara; usa en su lugar la
posición, por ejemplo *la posición actual es como mucho 25*.

**¿Por qué la persiana primero baja del todo y luego sube un poco?**
Eso es *primero cerrada*: cuando la fase de noche lleva una persiana a una posición superior al 0 %, primero la cierra por completo para que el
módulo corrija su estimación de posición y luego va a la posición. Tras *Recorrido de referencia tras* movimientos sin llegar a un extremo
ocurre lo mismo con cualquier movimiento. Pon *Recorrido de referencia tras* a 0 para desactivar el recuento (la noche sigue cerrando
primero). Consulta [Persianas que nunca llegan a un extremo](calibration.md#shutters-that-never-reach-an-end).

**Mis persianas bajaron por deslumbramiento en una mañana gris. ¿Por qué?**
En las primeras semanas la integración aún no ha aprendido la potencia FV con cielo despejado para cada posición del sol (atributo `learned_days` del factor solar por debajo de `learned_days_needed`) y utiliza una curva aproximada a partir de la potencia pico FV. Configura la *Inclinación de los paneles* y la *Orientación de los paneles* de tus paneles (vuelve a configurar el controlador base) para que esa curva se ajuste; al principio, una entidad meteorológica que informe de un cielo nublado también evita que se considere sol brillante. Si no tienes una entidad meteorológica, añade una o aumenta *Deslumbramiento desde* durante las primeras semanas.

**Detuve o invertí la persiana mientras se movía, y volvió hacia atrás. ¿Por qué?**
Desde #108, una inversión de marcha durante un movimiento automático se reconoce como control manual. Detenerla a mitad de recorrido solo se reconoce con un sensor de potencia del motor; sin él, la integración no puede distinguir una parada de un módulo lento y envía su posición una vez más. Pulsa el interruptor de nuevo, o utiliza el botón *Reanudar el control automático* después.

**¿Por qué se abrió mi persiana 20 minutos antes?**
Probablemente por el modo vacaciones: con el interruptor *Vacaciones* activado (consulta el sensor binario *Ausente* y el registro de decisiones del horario, `shift_morning` y `shift_evening`), cada hora del horario se desplaza hasta *Vacaciones: desplazamiento horario hasta* minutos (30 por defecto), de forma diferente cada día, para que la casa parezca habitada. Desactiva *Vacaciones*, o ajusta el desplazamiento a 0, para horas exactas. Consulta [Ausente y vacaciones](how-it-works.md#away-and-holiday).

**¿La integración aprende? ¿Cuánto tiempo tarda?**
Sí. Aprende el valor con cielo despejado de tu potencia FV o sensores de luz para cada posición del sol: aproximadamente una semana para las posiciones por las que el sol pasa a diario actualmente, y las posiciones de otra estación en esa estación. Hasta entonces realiza una estimación. Consulta [Aprendizaje](how-it-works.md#learning-the-first-weeks).

**¿Qué potencia pico FV introduzco: la de los paneles o la del inversor?**
La de los paneles: la suma de sus valores en Wp (20 × 400 Wp = 8 kWp), incluso cuando el inversor tenga una potencia nominal inferior, y para todos los sistemas cuyos sensores FV hayas añadido. Un valor demasiado bajo hace que el factor solar alcance el 100 % con demasiada facilidad en las primeras semanas. Modifícalo en *Volver a configurar* del controlador base.

**Hace sol y el sol da a la ventana, pero la persiana no baja. ¿Por qué?**
La protección contra el calor también necesita que haga calor: una temperatura exterior a partir de 22 °C o una temperatura de la habitación a partir de 24 °C (o una previsión de día caluroso; mientras no hay nadie en casa ambos límites son 3 °C más bajos). En un día soleado pero fresco deja la persiana abierta a propósito. Para el sol bajo y deslumbrante de otoño e invierno, activa la *Protección antideslumbramiento*. La lista de decisiones (*¿Por qué?* en la tarjeta) muestra `too_cold` con los valores correspondientes.

**Los festivos de mi calendario incluyen días como el Día de la Madre.**
Un calendario procedente de una agenda en línea suele incluir conmemoraciones además de días festivos oficiales. *Configurar → Festivos*, segundo paso: desmarca los días que sean laborables para ti.

**Mi sensor de luz parece detenerse en unos pocos miles de lux.**
Muchos detectores de movimiento miden la luz solo hasta unos pocos miles de lux: se saturan con cualquier luz diurna normal. Al elegir sensores de luz, el formulario muestra el valor más alto de cada sensor en los últimos 30 días y avisa si alguno se queda por debajo de 10 000 lx. Utiliza un sensor exterior que alcance 50 000 lx o más, o elige potencia FV.

**¿Qué sensor de viento debería utilizar?**
Un anemómetro resguardado mide por debajo de lo real. La página de tormenta muestra los valores más altos de los últimos 30 días; establece los límites a partir de ellos. El valor de rachas de un servicio meteorológico suele ser más representativo.

**Las persianas se abren o se cierran más tarde de lo que indica el horario. ¿Por qué?**
Con el [control por luz del día](configuration.md#daylight-gate) activado, un cambio espera al nivel de luz. El sensor *Próxima acción* muestra `light_gate`: `waiting` significa que aún no se ha alcanzado el nivel. Se mueve de todos modos en *Abrir no después de* o *Cerrar no después de*.

**¿Puedo utilizar el control por luz del día sin un sensor de luz?**
No. Las páginas de luz del día solo ofrecen sus ajustes con un sensor de luz, ya sea el del controlador base o uno de la persiana. Sin él, el horario funciona con el reloj y el sol.

### La veneciana sube un poco tras la protección solar {#the-blind-goes-up-a-little-after-sun-protection}

Es la *Subida corta* que abre las lamas de una persiana veneciana. Desactiva *Lamas* si quieres que se queden
cerradas, pon a 0 el tiempo de esa situación o elige uno más corto. Consulta
[Persianas venecianas](configuration.md#venetian-blinds).

### Las lamas no se abren en una mañana oscura {#the-slats-do-not-open-on-a-dark-morning}

*Mañana oscura* necesita la luz del día con un sensor de luz, un valor superior a 0 y la veneciana en la posición de
la noche. Tras una acción manual, el control automático se pausa primero. Una subida corta no da ningún paso después de que la veneciana
haya subido.

### ¿Puedo recibir una notificación con tormenta? {#can-i-get-a-notification-in-a-storm}

La integración no envía mensajes. Usa el sensor de tormenta del controlador base en una automatización (tu
entidad y tu acción de notificación pueden llamarse de otra forma):

```yaml
triggers:
  - trigger: state
    entity_id: binary_sensor.smart_shutter_control_storm
    from: "off"
    to: "on"
    id: storm
  - trigger: state
    entity_id: binary_sensor.smart_shutter_control_storm
    from: "on"
    to: "off"
    id: calm
actions:
  - action: notify.mobile_app_my_phone
    data:
      message: "{{ 'Tormenta: las persianas y venecianas suben' if trigger.id == 'storm' else 'La tormenta ha terminado' }}"
```

## Solución de problemas {#troubleshooting}

| Problema | Qué comprobar |
|---|---|
| La persiana no se mueve | sensor *Motivo*: desactivado (interruptor *Control automático*), manual (botón *Reanudar el control automático*), helada, o la persiana ya está en la posición objetivo |
| Vuelve a moverse tras haberla cambiado de posición | *Tras una acción manual* está en *ignorar*, o hay una tormenta activa, o se aplica un límite de temperatura (*Cerrar por encima de* / *Cerrar por debajo de*): van antes de la pausa manual |
| Sube y baja con las nubes | aumenta *Abrir tras*, o reduce *Soleado desde* |
| El sol bajo de invierno deslumbra dentro de la habitación | activa la *Protección antideslumbramiento* para esa persiana; define la *Posición antideslumbramiento* y *Deslumbramiento desde* |
| La protección contra el calor nunca actúa | sensor binario *Sol en la ventana* (orientación de la ventana, elevaciones); sensor *Factor solar*; los límites de calor |
| Faltan festivos | *Configurar → Festivos*: elige el calendario, el segundo paso enumera sus días. Un calendario que cargue tarde se lee de nuevo en cuanto está disponible |
| La calibración se detiene antes de tiempo o espera mucho | configura o comprueba el *Sensor de potencia del motor* (debe marcar unos 0 W en reposo), o mide el *Tiempo de recorrido* |
| La persiana se queda en *abriendo* o *cerrando* | el *Sensor de potencia del motor* se ha quedado por encima de 5 W (se perdió el aviso de 0 W). Deja de contar cuando no ha informado durante tiempo de recorrido × 1,5 + 30 s (180 s sin tiempo de recorrido), como mucho un minuto después. Ejemplo: tiempo de recorrido de 40 s, es decir, 90 s tras el último informe |
| La tarjeta no aparece en el selector de tarjetas | recarga el navegador (tras una actualización la tarjeta antigua puede quedar en caché) |
| El formulario de ajustes rechaza un valor | el mensaje indica cuál: una dirección debe ser 0–360°, la elevación mínima del sol inferior a la máxima, una posición de calibración 1–99 sin duplicados, una línea de festivo como `2026-12-24 nombre` o `12-31 nombre` |
| Nombres de entidad en el idioma incorrecto | *Configurar → Idioma*; los nombres que hayas cambiado manualmente se conservan |

**Registros (logs):** añade a `configuration.yaml` y reinicia:

```yaml
logger:
  logs:
    custom_components.smart_shutter_control: debug
```

**Diagnóstico:** *Ajustes → Dispositivos y servicios → Smart Shutter Control → ⋮ → Descargar diagnóstico* proporciona un único archivo JSON para el controlador base y cada persiana: los ajustes, los valores de sol y meteorología, y para cada persiana su posición, fase, motivo, la decisión de cada regla, la próxima acción y la última orden. Las coordenadas, el nombre de la ubicación y las entidades de personas y device trackers se sustituyen por `**REDACTED**`. Los nombres de las persianas y los demás ID de entidad permanecen en el archivo, así que ábrelo y revísalo antes de adjuntarlo a un problema (issue). El sensor *Calibración* (atributos) y el historial de *Motivo* también muestran lo que decidió la integración y por qué.
