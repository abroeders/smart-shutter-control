<!-- source: a0b4bfb5f3ce -->
# Instalación {#installation}

## Requisitos {#requirements}

- Home Assistant 2026.3 o posterior.
- Persianas como entidades `cover` que se pueden **ajustar a una posición** (por ejemplo, módulos de persiana Z-Wave, Zigbee o Shelly). La integración no se comunica directamente con el hardware; mueve estas entidades cover.
- Un sensor de temperatura exterior.
- Recomendado: uno o más sensores de potencia FV o sensores de luz exteriores (lux), utilizados para determinar si el sol brilla realmente (un tipo, no ambos; consulta [Configuración](configuration.md)), un sensor de velocidad del viento o de rachas de viento (tormenta), y un sensor de potencia en cada módulo de persiana (para la calibración y la detección de control manual). Opcionalmente, un sensor de luz en una ventana, que determina solo para esa persiana si está soleado.

## Instalar desde el Marketplace (Home Assistant 2026.11 y posterior) {#install-from-the-marketplace-home-assistant-202611-and-later}

Smart Shutter Control está en el propio catálogo del Marketplace.

1. *Ajustes → Marketplace*, busca **Smart Shutter Control**.
2. Ábrelo y selecciona **Instalar**, comprueba la versión, **Instalar**.
3. Reinicia Home Assistant.

El Marketplace necesita una cuenta de GitHub conectada (la solicita la primera vez).

## Instalar con HACS (Home Assistant 2026.3 a 2026.10) {#install-with-hacs-home-assistant-20263-to-202610}

1. HACS → busca **Smart Shutter Control** (categoría *Integración*), *Descargar*.
2. Reinicia Home Assistant.

Instalación manual: copia `custom_components/smart_shutter_control` en tu carpeta `config/custom_components/` y reinicia.

## Añadir el controlador base {#add-the-base-controller}

*Ajustes → Dispositivos y servicios → Añadir integración → Smart Shutter Control.*

![Smart Shutter Control en la búsqueda de Añadir integración](images/ha-install-search.png)

1. **Nombre**, por ejemplo *Casa*.

    ![Nombrar el controlador base](images/ha-install-name.png)

2. **Fuentes** (consulta [Configuración](configuration.md#sources)): temperatura exterior (obligatorio), tiempo, sensores de velocidad del viento y de rachas de viento, y la fuente de sol: *Potencia FV* (sensores de potencia FV, potencia pico FV), *Sensores de luz (lux)* (sensores de luz, el límite «soleado desde») o *Ninguna*. Una segunda página muestra solo los campos de la fuente de sol elegida.

    ![Formulario Fuentes del controlador base](images/ha-install-sources.png)

El controlador base es un dispositivo propio. Contiene los ajustes compartidos por todas las persianas.

## Añadir las persianas {#add-the-shutters}

En la página de la integración: **Añadir persiana o veneciana** (una vez por persiana).

![Formulario Añadir persiana o veneciana](images/ha-install-shutter.png)

1. **Persiana**: la entidad cover existente; debe admitir el ajuste de una posición. Cada persiana solo puede tener un controlador.
2. **Orientación de la ventana** en grados: 0 = norte, 90 = este, 180 = sur, 270 = oeste. Una aplicación de brújula sostenida contra el cristal, apuntando hacia fuera, la proporciona con una precisión de pocos grados. Una ventana orientada al suroeste tiene 225°, una un poco al oeste del sur 200° (más ejemplos en [Configuración](configuration.md#window-direction-tilt-and-sun-elevations)).
3. Los demás campos tienen valores por defecto razonables; consulta [Configuración](configuration.md#a-shutter).

Cada persiana se convierte en un dispositivo dependiente del controlador base con sus propias entidades, entre ellas una nueva entidad cover. Utiliza esa en paneles y automatizaciones: muestra y admite posiciones reales (calibradas), y sus órdenes cuentan inmediatamente como manuales. Los movimientos mediante un interruptor de pared o la propia aplicación del módulo también se reconocen.

## A continuación {#then}

- [Calibra](calibration.md) cada persiana, para que las posiciones sean posiciones reales.
- Revisa el [horario base](configuration.md#schedule) (horas de la mañana y de la tarde).
- Añade la [tarjeta](card.md) a un panel.
- Desactiva las automatizaciones que ya movían estas persianas, de lo contrario entrarán en conflicto. ¿Estás cambiando persiana a persiana? Desactiva el interruptor *Control automático* para las persianas que tus automatizaciones aún muevan.
- Cuenta con un **periodo de aprendizaje**: en las primeras semanas la integración aprende cuánta radiación solar ven tus paneles FV o sensores de luz con cielo despejado (consulta [Aprendizaje](how-it-works.md#learning-the-first-weeks)). Hasta entonces realiza una estimación a partir de la *Potencia pico FV* y del tiempo, por lo que debes introducir correctamente la potencia pico de los paneles.

## Actualizar y eliminar {#update-and-remove}

- Actualizar: el Marketplace (o HACS) muestra la nueva versión en *Ajustes → Actualizaciones*; instálala y reinicia. Tras una actualización, recarga el navegador para que se utilice la nueva tarjeta.
- Eliminar: *Ajustes → Dispositivos y servicios → Smart Shutter Control → ⋮ → Eliminar*. Tus entidades cover se mantienen como están.
