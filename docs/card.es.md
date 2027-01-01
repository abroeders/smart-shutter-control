<!-- source: 6161fc708e6a -->
# Tarjeta de Lovelace {#lovelace-card}

La integración incluye una tarjeta y la añade a cada panel: no es necesario añadir ningún recurso. Elige **Smart Shutter** en el selector de tarjetas, o añádela en YAML.

![Una persiana](images/card-light.png)

## Una persiana {#one-shutter}

```yaml
type: custom:smart-shutter-card
device_id: <el dispositivo de la persiana>
```

Para usar la tarjeta en YAML, copia el *dispositivo* de la persiana desde la dirección de la página del dispositivo o elígelo en el editor de la tarjeta.

- **Dibujo:** la persiana en su posición real (calibrada). Arrastra el tirador azul del listón inferior hacia arriba o hacia abajo: una barra sombreada muestra el objetivo; al soltar, la persiana se mueve allí. Solo el tirador mueve la persiana, por lo que desplazarse sobre el dibujo en un teléfono no hace nada. Esto cuenta como una acción manual, por lo que el control automático se pausa (consulta *Control manual*). Durante una tormenta, el objetivo se ajusta automáticamente a totalmente abierta o totalmente cerrada.
- **Teclado:** enfoca el dibujo; ↑/↓ 5 %, Re Pág/Av Pág 25 %, Inicio abierta, Fin cerrada, Enter para mover, Escape para cancelar.
- **Lamas:** se ve luz entre las lamas siempre que la persiana no esté totalmente cerrada, también en la posición de rendija (listón sobre el alféizar, huecos abiertos); solo totalmente cerrada quedan presionadas unas contra otras.

    ![La posición de rendija](images/card-slit.png)

- **La vista a través de la ventana:** un paisaje ilustrado detrás de la persiana con la luz real (noche con estrellas, crepúsculo, día), el tiempo (nubes, lluvia, nieve, niebla, rayos), el sol y la luna (con su fase) en su posición tal como se ven a través de esta ventana, las hojas de la estación y árboles que se mecen con el viento (más fuerte en una tormenta). Totalmente cerrada no se ve nada; en caso contrario, la vista se asoma a través de las ranuras y por debajo del listón inferior. Con la opción de movimiento reducido (reduced motion), todo permanece estático.
    - **Por ventana:** cada orientación de ventana tiene su propio paisaje, el cielo es más claro y cálido en el lado del sol, y un arco de puntos muestra la trayectoria del sol de hoy de este a oeste, en la medida en que esta ventana lo ve (una ventana al norte no ve ninguno en invierno).
    - **Nubes acordes con la luz:** la cantidad de nubes sigue la cobertura de nubes. Durante el día, la luz medida (potencia FV o sensores de luz, o el sensor de luz de fachada propio de la ventana) cuenta tres veces más que la entidad meteorológica, que informa para un área amplia. Un sol visible que no es brillante tiene una nube gris delante; cuando el sol se abre paso por un momento, la nube se desplaza a un lado.

| Día de verano | Tormenta de otoño | Luna llena | Nieve |
|---|---|---|---|
| ![Verano](images/card-view-summer.png) | ![Tormenta](images/card-view-storm.png) | ![Noche](images/card-view-night.png) | ![Nieve](images/card-view-snow.png) |

- **Posición máxima:** una marca naranja a la izquierda de la ventana cuando está por debajo del 100 %.
- **Posición mínima:** una marca naranja a la izquierda de la ventana cuando está por encima del 0 %.

    ![La posición mínima](images/card-minimum.png)

- **Botones:** Abrir, Parar, Cerrar.
- **Estado:** posición, por qué la persiana está donde está (sol, horario, dormir más, manual hasta …, tormenta, helada, invierno, puerta abierta, ventana oscilante), y las dos próximas acciones del horario. **¿Por qué?** despliega lo que propuso cada regla, destacando en negrita la que decidió: *Protección contra el deslumbramiento: como máximo 40 % (factor solar 100 % ≥ 55 %)*, *Protección contra el calor: sin calor (9,5 °C < 22 °C)* (temperaturas en tu sistema de unidades, p. ej. *49.1 °F < 71.6 °F*), *Contactos de ventana y puerta: como mínimo 100 % (abierta)*.
- **Interruptores y botones:** *Automático* y *Dormir más*; *Reanudar* durante una pausa manual; *El sol ha dejado la ventana* mientras el sol bajó la persiana, por protección contra el calor o antideslumbramiento (registra un punto del horizonte de la ventana).

Por debajo de 360 px de ancho, el estado pasa a situarse debajo del dibujo.

![Arrastrar](images/card-drag.png) ![Estrecha, en neerlandés](images/card-narrow.png)

## Persianas venecianas {#venetian-blinds}

Una veneciana (experimental) se dibuja con lamas separadas, abiertas o cerradas: según la posición de inclinación
cuando el cover la tiene, si no abiertas tras la subida corta que las abre. La tarjeta muestra las lamas; no las
maneja.

| Lamas abiertas | Lamas cerradas |
|---|---|
| ![Lamas abiertas](images/card-blind-open.png) | ![Lamas cerradas](images/card-blind-closed.png) |

## Todas las persianas {#all-shutters}

Elige el **controlador base** como dispositivo: una tarjeta para cada persiana con un dibujo pequeño, su posición y motivo, y abrir/parar/cerrar. Al pulsar en una tarjeta se abre el diálogo de la persiana. *Dormir más (todas)* y los avisos de tormenta y helada se encuentran en la parte superior.

```yaml
type: custom:smart-shutter-card
device_id: <el dispositivo del controlador base>
```

![Todas las persianas](images/card-overview.png)

## Idioma {#language}

| Opción | Significado |
|---|---|
| tarjeta `language: en`, `nl`, `de`, `fr`, `es`, `pt`, `it`, `zh-Hans`, `ko`, `ja` o `th` | esta tarjeta en ese idioma |
| ninguna | *Configurar → Idioma* de la integración; con *Idioma del sistema*, el idioma de tu perfil |

```yaml
type: custom:smart-shutter-card
device_id: <el dispositivo de la persiana>
language: nl
```

Una variante regional utiliza el conjunto más cercano (`pt-BR` → portugués, `zh-Hant` → chino simplificado, `de-CH` → alemán); cualquier otro idioma muestra inglés.

El ajuste de idioma de la integración también da nombre a sus entidades. Las pantallas de ajustes y los valores de estado en las tarjetas propias de Home Assistant siguen siempre el idioma de tu perfil.

## Tema oscuro {#dark-theme}

![Oscuro](images/card-dark.png)
