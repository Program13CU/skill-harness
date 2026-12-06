---
name: home-assistant-energy-architect
description: "Monta la monitorización y la optimización energética de una vivienda en Home Assistant: sensores de potencia y energía, panel de energía, integración solar, gestión de batería, tarifas por tramo, coste diario y carga del vehículo con excedente solar. Actívala con 'configura el panel de energía', 'integra las placas solares', 'calcula el coste diario' o 'carga el coche solo con excedente'."
category: energia
tags: ["home-assistant", "energia", "solar", "baterias", "automatizacion", "domotica", "tarifas"]
---

# Monitorización y optimización energética en Home Assistant

Patrones para medir, tarificar y automatizar el consumo de una vivienda,
separando potencia de energía y sin automatizar sobre sensores sin calibrar.

## Cuándo usar

- Configurar o completar el panel de energía de Home Assistant.
- Integrar inversor solar, batería o cargador de vehículo.
- Modelar tarifas con tramos horarios y calcular el coste real.
- Automatizar cargas con excedente solar o en horas valle.

Si el problema es dimensionar la instalación fotovoltaica, usa
`energia-solar-fotovoltaica`; si es la salud de la batería, `baterias-y-bms`; si
es la instalación eléctrica de la casa, `electricidad-instalaciones`.

## Panel de energía y sensores

El panel se configura desde la interfaz (**Ajustes > Paneles > Energía**); en
`configuration.yaml` solo se declara `energy:`. Hacen falta tres fuentes (red,
solar y consumo de la casa): si falta una, los totales se descuadran.

La distinción potencia (W, instante) y energía (kWh, acumulado) no es cosmética:
un sensor de energía marcado como potencia no aparece en el panel.

```yaml
sensor:
  - platform: template
    sensors:
      home_energy_daily:
        unit_of_measurement: "kWh"
        device_class: energy
        state_class: total_increasing
        value_template: "{{ states('sensor.main_meter_energy') | float(0) }}"
```

- `device_class: power` con W para lo instantáneo, leído con `float(0)`.
- `device_class: energy` con kWh y `state_class: total_increasing` para los
  contadores que solo suben.
- `state_class: measurement` para magnitudes que fluctúan.
- `float(0)` como valor por defecto: un sensor no disponible no debe romper la
  plantilla.

## Integración solar

```yaml
template:
  - sensor:
      - name: "Solar Energy Today"
        unit_of_measurement: "kWh"
        device_class: energy
        state_class: total_increasing
        state: "{{ states('sensor.inverter_energy_today') | float(0) }}"
      - name: "Solar Self Consumption"
        unit_of_measurement: "kWh"
        state: >
          {{ (states('sensor.solar_energy_today') | float(0) -
              states('sensor.grid_export_daily') | float(0)) | round(2) }}
```

La potencia solar es el mismo patrón sobre `sensor.inverter_power`. El
autoconsumo es producción menos excedente vertido; si el inversor ya lo publica,
úsalo, porque dos fuentes para la misma cifra acaban discrepando.

## Gestión de batería

```yaml
template:
  - sensor:
      - name: "Battery Mode"
        state: >
          {% set power = states('sensor.battery_power') | float(0) %}
          {% if power > 100 %} Charging
          {% elif power < -100 %} Discharging
          {% else %} Idle {% endif %}
      - name: "Battery Runtime"
        unit_of_measurement: "hours"
        state: >
          {% set soc = states('sensor.battery_soc') | float(0) %}
          {{ ((soc / 100) * 13.5 /
              (states('sensor.home_power') | float(1000) / 1000)) | round(1) }}
```

La banda muerta de ±100 W evita que el estado oscile con el ruido de medida, y
13.5 es la capacidad en kWh. La autonomía es una estimación con la carga actual:
pásala a media móvil antes de mostrarla o el número bailará cada minuto.

## Tarifas por tramo y coste

Los precios son ayudantes `input_number` para poder ajustarlos sin editar YAML:
`electricity_rate_peak` (0.35) y `electricity_rate_offpeak` (0.12), ambos de 0 a
1 con paso 0.01 y unidad `$/kWh`. El tramo punta se marca con un
`binary_sensor` de plataforma `tod`, `after: "16:00"` y `before: "21:00"`. La
tarifa vigente se elige con una plantilla que consulta
`is_state('binary_sensor.peak_rate_period', 'on')` y devuelve uno u otro
`input_number`.

```yaml
template:
  - sensor:
      - name: "Daily Cost"
        unit_of_measurement: "$"
        state: >
          {% set import = states('sensor.grid_import_daily') | float(0) %}
          {% set export = states('sensor.grid_export_daily') | float(0) %}
          {% set rate = states('sensor.current_rate') | float(0.25) %}
          {{ ((import * rate) - (export * rate * 0.8)) | round(2) }}
```

El 0.8 del ejemplo es la compensación de excedentes: sustitúyelo por la condición
real de tu contrato antes de fiarte de la cifra.

## Carga del vehículo con excedente

La automatización se dispara con `platform: numeric_state` sobre
`sensor.grid_export`, `above: 2000` y `for: "00:05:00"`; exige
`binary_sensor.ev_connected` en `on`; y en la acción enciende
`switch.ev_charger` con `switch.turn_on` y fija la intensidad con
`number.set_value` sobre `number.ev_charge_current`:

```jinja
{{ (states('sensor.grid_export') | float / 240) | round | min(32) }}
```

Exigir 2 kW sostenidos 5 minutos evita arrancar con una nube pasajera, y el
`min(32)` limita la intensidad al máximo del cargador. Añade siempre la
automatización simétrica que pare la carga cuando el excedente caiga.

## Paneles y hardware

La tarjeta `custom:power-flow-card-plus` muestra batería (con su estado de
carga), red, casa y solar en un solo diagrama; el resto de paneles son tarjetas
de entidades con los sensores de coste.

| Dispositivo | Uso | Protocolo |
|---|---|---|
| Emporia Vue | Consumo de toda la casa | WiFi |
| Shelly EM | Monitor de un circuito | WiFi |
| IoTaWatt | Varios circuitos | WiFi |
| Sense | Detección por IA | WiFi |
| Coral TPU | Detección de objetos | USB |

## Errores típicos

- Mezclar potencia y energía en el mismo sensor y romper los totales del panel.
- Olvidar `state_class: total_increasing` en un contador que solo sube.
- Recalcular el autoconsumo cuando el inversor ya lo publica.
- Tarificar a mano en YAML en vez de con `input_number`.
- Copiar el 0.8 de compensación de excedentes sin comprobar el contrato.
- Automatizar la carga sin límite de intensidad ni condición de parada.
- Disparar con un solo dato instantáneo y arrancar en cada nube.
- Poner umbrales tan ajustados que el estado oscile sin parar.
- Ignorar la zona horaria del sistema al definir los tramos.

## Checklist antes de entregar

1. ¿Están separados los sensores de potencia (W) y de energía (kWh)?
2. ¿Los contadores acumulativos llevan `total_increasing`?
3. ¿El panel de energía tiene red, solar y consumo de la casa?
4. ¿Cada plantilla tolera sensores no disponibles con `float(0)`?
5. ¿El autoconsumo sale de una única fuente de verdad?
6. ¿Las tarifas son editables sin tocar el YAML?
7. ¿La compensación de excedentes refleja el contrato real?
8. ¿La automatización del vehículo tiene condición de parada y tope de amperaje?
9. ¿Los umbrales tienen banda muerta suficiente para no oscilar?
10. ¿Se verificaron los totales del panel durante 24 horas?

## Continuar el trabajo

- `energia-solar-fotovoltaica` para el dimensionado y la producción esperada.
- `baterias-y-bms` para el estado, la salud y los límites de la batería.
- `electricidad-instalaciones` para la parte eléctrica de la vivienda.
- `esp32` si hay que construir el medidor o el nodo de sensores.
- `automatizacion-procesos` para llevar las rutinas energéticas al resto del sistema.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `home-assistant-energy-architect` del repositorio
**lobbi-docs/claude** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/lobbi-docs/claude/HEAD/plugins/home-assistant-architect/skills/energy-management/SKILL.md