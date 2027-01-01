<!-- source: 45b718bea4ad -->
# Calibración {#calibration}

## Por qué {#why}

La mayoría de los módulos de persiana solo conocen el tiempo de recorrido entre los topes. Al «50 %» han funcionado la mitad de ese tiempo, pero la persiana queda entonces **más abajo** de la mitad, por tres razones:

1. **El rollo crece.** Cada vuelta enrolla más longitud de lamas a medida que el rollo se hace más grueso, por lo que la persiana se mueve despacio al principio y más rápido después.
2. **Huecos entre las lamas.** Desde cerrada, la primera parte del recorrido solo separa las lamas entre sí (entra luz por los huecos) antes de que el listón inferior se despegue del alféizar.
3. **Dirección.** Si el motor es más lento subiendo que bajando, la misma posición del módulo corresponde a una altura distinta en cada dirección.

Tras la calibración, la entidad cover y la tarjeta de la integración muestran la posición **real** (la altura de la abertura por debajo del listón inferior, como proporción de la ventana), y un objetivo del 50 % termina a mitad de camino, desde cualquiera de las dos direcciones. Totalmente abierta y totalmente cerrada siempre usan los propios topes del módulo (sus finales de carrera): la integración envía la orden de abrir o cerrar del módulo (las flechas), no la posición 100 o 0, para que el módulo funcione hasta detenerse en su límite, incluso si su propia estimación del tiempo de recorrido se ha desfasado.

## Dos formas {#two-ways}

*Volver a configurar → Calibrar* en la persiana ofrece:

- **Asistente:** mueve la persiana y pide mediciones (más abajo).
- **Editar tabla:** edita tú mismo los puntos medidos (consulta [Editar tabla](#edit-the-table)).

![Calibrate menu with Assistant and Edit table](images/ha-cal-menu.png)

## El asistente {#the-assistant}

Para una [veneciana](configuration.md#venetian-blinds), el asistente omite el paso 3: no hay punto de despegue
ni rendija, y la tabla no tiene campos de rendija.

*Volver a configurar → Calibrar → Asistente* en la persiana. Ten a mano una cinta métrica. El control automático de esa persiana queda en pausa mientras se ejecuta el asistente. No funciona durante una tormenta.

![Assistant start asking for the window height](images/ha-cal-start.png)

1. **Altura de la ventana** en cm, o en pulgadas con el sistema tradicional de EE. UU. (o déjala vacía e introduce las aberturas en % de la ventana). Las aberturas se miden después en la misma unidad, en pulgadas con precisión de un cuarto de pulgada.
2. La persiana **se cierra**.
3. **Punto de despegue:** la persiana sube en pasos del 2 % y pregunta *¿Se ha despegado el listón inferior del alféizar?* hasta que indiques que sí. El paso anterior es la **rendija**: todos los huecos abiertos, el listón aún sobre el alféizar.

    ![Confirming that the bottom bar has lifted](images/ha-cal-lift.png)

4. **Cuatro puntos subiendo**, repartidos a lo largo del recorrido por encima del punto de despegue. En cada punto: mide la abertura por debajo del listón inferior.

    ![Measuring an opening at a calibration point](images/ha-cal-measure.png)

5. La persiana **se abre del todo**, y luego se miden los mismos puntos **bajando**.
6. **Resultado:** la posición del módulo para el 50 % en cada dirección y el ajuste del modelo. Una diferencia de más de aproximadamente el 5 % entre las direcciones significa que el motor es más rápido en un sentido.

Con un **sensor de potencia del motor**, el asistente detecta cuándo se detiene el motor; sin él, mide primero el **tiempo de recorrido** (abrir del todo y luego cerrar del todo) y espera el tiempo previsto para cada movimiento. Mientras espera, también consulta al módulo su posición cada 5 segundos, de modo que un módulo que no informe por sí mismo igualmente se detecta al llegar, y el asistente continúa en cuanto se recibe la posición.

### Ejemplo práctico {#worked-example}

La ventana de `cover.living_room` tiene 150 cm de altura. El asistente cierra la persiana y la levanta en pasos del 2 %. Al 34 % el listón inferior se ha despegado del alféizar, por lo que el punto de despegue es el 34 % y la **rendija** es el paso anterior: el 32 %. Los cuatro puntos subiendo se reparten por el recorrido por encima del punto de despegue (el 66 %), al 15, 40, 65 y 90 % de este: posiciones del módulo 44, 60, 77 y 93. En cada uno de ellos mides la abertura por debajo del listón; por ejemplo, 18 cm al 44 %, que introduces como 18 (cm), aproximadamente el 12 % de la ventana. Bajando se vuelven a medir las mismas posiciones. El resultado puede indicar: *Se alcanza el 50 % en la posición del módulo 66 subiendo y 71 bajando*. Un objetivo del 50 % envía entonces 66 cuando la persiana viene de abajo y 71 cuando viene de arriba.

**Interpretar el resultado.** Una diferencia de aproximadamente el 2 % o menos entre las direcciones: igual de rápido. Más del 5 %: el motor es más lento en una dirección y el modelo lo compensa; revisa el ajuste mostrado para cada dirección. El ajuste es bueno cuando se mantiene dentro del 3 % de la ventana.

**Añadir un punto de calibración** mueve la persiana desde cerrada (↑) o desde abierta (↓) a la posición del módulo que elijas y pregunta por la abertura. Úsalo para mejorar una curva sin tener que medir todo de nuevo.

## Editar tabla {#edit-the-table}

*Volver a configurar → Calibrar → Editar tabla* muestra los puntos guardados como una lista de filas, listos para modificar, ampliar o eliminar. Úsalo para corregir un valor, introducir mediciones tomadas anteriormente o aplicar la misma calibración a una ventana idéntica.

![Calibration points in the table](images/ha-cal-table.png)

| Posición del módulo (%) | Subiendo: abertura (%) | Bajando: abertura (%) |
|---|---|---|
| 34 | 9 | 1 |
| 53 | 30 | 22 |
| 73 | 60 | 53 |
| 92 | 90 | 86 |

- **Posición del módulo:** la posición que indica el módulo (sigue el tiempo de recorrido).
- **Subiendo / bajando:** la abertura por debajo del listón inferior en % de la ventana, medida cuando la persiana venía de abajo (subiendo) o de arriba (bajando). Una celda puede quedar vacía.
- **Rendija subiendo / rendija bajando:** la posición del módulo con los huecos de las lamas abiertos y el listón inferior aún sobre el alféizar (opcional).

Los valores se comprueban al pulsar *Enviar*:

| Mensaje | Significado |
|---|---|
| posición del módulo fuera de rango / dos veces | una posición del módulo debe estar entre 1 y 99 y aparecer una sola vez |
| abertura fuera de rango | una abertura debe estar entre 0 y 100 (%) |
| muy pocos puntos | al menos una dirección necesita dos puntos |
| la abertura disminuye | en una dirección la abertura no puede disminuir mientras la posición del módulo aumenta |

Al menos una dirección necesita dos puntos; una dirección con menos puntos usa la otra. Para cada dirección, la abertura no puede disminuir mientras la posición del módulo aumenta. Tras *Enviar* ves el resultado (la posición del módulo para el 50 % y el ajuste por dirección); pulsar *Enviar* de nuevo lo guarda.

## Persianas que nunca llegan a un extremo {#shutters-that-never-reach-an-end}

El módulo solo corrige su estimación de posición en un final de carrera, y la calibración asigna posiciones reales
a posiciones del módulo: un error en la estimación mueve la persiana esa misma cantidad. Una persiana que visita un
extremo cada día (cerrada de noche, abierta de día) se mantiene ajustada. Una *Posición mínima* y una *Posición
máxima* juntas pueden eliminar ambas visitas, por ejemplo 25 % y 80 %. Lo rápido que se desvía un módulo depende del
módulo; aquí no se mide.

Por eso la integración cuenta por persiana los movimientos sin extremo (`moves_since_end` en los atributos del sensor
*Motivo*). Tras *Recorrido de referencia tras* movimientos (4 por defecto, 0 = nunca), el siguiente movimiento va
primero a un extremo y luego a su posición:

| Ajustes | Qué ocurre |
|---|---|
| mínimo 0 %, máximo 100 % | nada: la noche cierra del todo cada día, la cuenta se reinicia a diario |
| mínimo 25 %, máximo 100 % | noche: primero cerrada, mañana: totalmente abierta; ambos extremos cada día. En un día con muchos movimientos de protección contra el calor, el quinto movimiento pasa primero por el extremo más cercano |
| mínimo 25 %, máximo 80 % | cada noche 80 → 0 → 25 % (primero cerrada), así que la cuenta se reinicia a diario; el extremo abierto nunca se usa |
| mínimo 25 %, máximo 80 %, contacto de puerta abierto | el extremo cerrado no está permitido y el extremo abierto queda excluido: sin desvío hasta que la puerta se cierre |

Un cover sin soporte de abrir y cerrar hace el mismo desvío con `set_cover_position` 0 o 100; eso no puede demostrar
que se alcanzó el final de carrera. Un cover que ya indica el extremo que debería visitar no se envía de nuevo allí.

## El modelo {#the-model}

Para cada dirección, la abertura real `o` se obtiene a partir de la posición del módulo `m` mediante una función cuadrática acotada, `o = a·m + b·m² − c`, ajustada a tus puntos (el rollo crece linealmente con cada vuelta; `c` es la zona de huecos). Cuando eso no se ajusta dentro del 3 % de la ventana, se utiliza en su lugar una curva suave y monótona a través de los puntos. El sensor *Calibración* muestra el modelo y el ajuste para cada dirección.

Para enviar una posición real, la integración invierte la curva de la dirección en la que se moverá la persiana y elige la posición entera del módulo más cercana. Recuerda esa orden: mientras el módulo permanezca en ella (con una diferencia de como máximo 1), la persiana muestra la posición real que se envió, también tras un reinicio. Cuando la persiana se mueve a otro punto, la posición real sigue la curva de la dirección de ese movimiento; un movimiento de menos de 3 puntos de módulo no cambia la dirección.
