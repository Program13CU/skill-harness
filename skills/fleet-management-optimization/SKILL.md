---
name: fleet-management-optimization
description: "Dimensiona, costea y renueva una flota de vehículos: tamaño mínimo para cubrir la demanda, coste total de propiedad, comparación compra frente a alquiler, política de reemplazo, utilización por vehículo y plan de mantenimiento preventivo. Úsala cuando hablen de 'tamaño de flota', 'ciclo de vida del vehículo', 'utilización', 'coste total de propiedad' o 'plan de renovación'."
category: negocios-sectoriales
tags: ["flotas", "transporte", "tco", "mantenimiento", "utilizacion", "logistica", "operaciones"]
---

# Gestión y optimización de flotas

Diseño de estrategias de flota rentables: tamaño y composición, ciclo de vida del vehículo, utilización y nivel de servicio.

## Cuándo usar
- Hay que decidir cuántos vehículos hacen falta y de qué tipo.
- Se compara comprar, alquilar a largo plazo o subcontratar.
- Se analiza el coste total de propiedad por vehículo y por kilómetro.
- Se planifica la renovación de unidades envejecidas con presupuesto limitado.
- Se detectan vehículos infrautilizados o sobrecargados.
- Se organiza el mantenimiento preventivo sin romper el servicio.

Para optimizar rutas dentro de una flota ya dimensionada, esto no es la herramienta adecuada: deriva a `negocio-transporte-logistica`. Para evaluar la inversión, `estudios-factibilidad-inversiones`.

## Evaluación inicial
1. **Flota actual**: número de vehículos, tipos y antigüedad, propiedad o alquiler, y tasas de utilización reales.
2. **Requisitos del negocio**: zona de cobertura, patrón de demanda (estacional o diario), nivel de servicio exigido y proyección de crecimiento.
3. **Estructura de costes**: compra o cuota de arrendamiento, combustible, mantenimiento, seguro, mano de obra de conducción y valor residual.
4. **Restricciones operativas**: normativa (DOT, emisiones), disponibilidad de conductores, capacidad de cochera y sistemas de telemetría ya instalados.

## Dimensionado de la flota
**Método del pico de demanda.** Se planifica sobre un percentil alto y se corrige por la utilización objetivo:

```
pico        = percentil(demanda_diaria, 95)
flota       = ceil(pico / (capacidad_vehiculo * utilizacion_objetivo))   # objetivo 0,85
utilizacion_media = demanda_media / (flota * capacidad_vehiculo)
```

- Con datos diarios de 365 días y capacidad de 80 unidades por vehículo, un pico de 1.500 entregas pide unas 23 unidades, no las 15 que sugiere la media.
- Cuenta también los días en que la flota trabaja a capacidad completa: es la señal de cuánto margen real hay.

**Teoría de colas (M/M/c).** Útil cuando la demanda llega como peticiones y el servicio tiene duración variable:

```
rho = lambda / mu                     # intensidad de trafico
c_min = ceil(rho)                     # minimo de vehiculos
# se sube c hasta que P(espera) <= 1 - nivel_de_servicio
```

Con `nivel_de_servicio = 0,95` se busca el menor número de vehículos cuya probabilidad de espera con la fórmula de Erlang C no supere el 5 %. Devuelve además la utilización resultante y la longitud media de cola.

**Simulación de eventos discretos.** Cuando hay estacionalidad, jornadas laborales y duraciones de servicio con cola larga, se simula día a día (llegadas Poisson, servicio lognormal) y se prueba cada tamaño de flota hasta alcanzar el nivel de servicio objetivo. Es el método más fiable y el más costoso de montar.

## Coste total de propiedad
Componentes: adquisición (compra o cuota, matriculación, equipamiento inicial), operación (combustible, mantenimiento, neumáticos, seguro, peajes y permisos), estructura (depreciación, aparcamiento, sistemas de gestión, administración) y salida (valor residual, cargos de fin de contrato, recomercialización).

Cifras de referencia por vehículo ligero:
- Combustible: 0,35 USD por milla.
- Mantenimiento: 0,15 USD por milla.
- Seguro: 2.500 USD al año; matriculación: 500 USD al año.
- Valor residual estimado al final de la vida útil: 20 % de la compra.
- Arrendamiento: franquicia típica de 15.000 millas al año y 0,25 USD por milla excedente.

Para comparar compra y alquiler se calcula el coste por milla de cada opción con el mismo periodo y kilometraje, y se elige el menor. El alquiler gana cuando el kilometraje anual es bajo o la flexibilidad importa; la compra, cuando el vehículo se usa intensivamente y se conserva más allá del punto de depreciación fuerte.

## Renovación de vehículos
**Edad óptima de reemplazo.** Se minimiza el coste anual equivalente (EAC):

```
EAC(edad) = [compra + suma(mantenimiento_t / (1+d)^t) - residual/(1+d)^edad] * factor_anualidad
factor_anualidad = d*(1+d)^edad / ((1+d)^edad - 1)
```

Con tasa de descuento del 8 %, una compra de 50.000 USD, depreciación decreciente y mantenimiento creciente, la edad óptima se sitúa donde el EAC deja de bajar. Ampliar un año más la vida del vehículo suele ser más caro que renovarlo.

**Prioridad con presupuesto limitado.** Si no se puede renovar todo de golpe, se puntúa cada unidad:

```
score = 0,6 * (edad / 10) + 0,4 * (mantenimiento_anual / mediana_mantenimiento_flota)
```

Se ordena de mayor a menor y se van sustituyendo las unidades que caben en el presupuesto anual, envejeciendo la flota un año en cada iteración del plan. Un plan a cinco años bien hecho reparte la inversión y evita años de golpe.

## Utilización
Métricas por vehículo:

| Métrica | Cálculo |
| --- | --- |
| Utilización temporal | Días activos / días del periodo |
| Millas diarias medias | Millas totales / días activos |
| Ingreso por milla | Ingreso total / millas totales |
| Porcentaje cargado | (millas totales - millas en vacío) / millas totales |

Umbrales de decisión:
- Por debajo del 60 % de utilización temporal, el vehículo entra en la lista de candidatos a retirar o reasignar.
- Si la utilización media de la flota baja del 65 %, se reduce flota; la reducción orientativa es `unidades * (0,65 - utilizacion_media)`.
- Si más del 30 % de los vehículos supera las 250 millas diarias, hay que añadir capacidad (del orden de dos unidades).
- El porcentaje de millas en vacío por encima del 15 % indica que el programa de retornos cargados no funciona.

## Mantenimiento
- Doble disparador: por kilometraje (`kilometros_desde_servicio` contra `intervalo_de_servicio`) y por tiempo (intervalo de 180 días, seis meses).
- Se planifica sobre los próximos 90 días; prioridad alta cuando faltan 7 días o menos.
- La fecha se ajusta al día de menor carga de trabajo del vehículo dentro de una ventana de siete días antes y tres después del vencimiento: así el mantenimiento no tumba una ruta crítica.
- Un mantenimiento preventivo bien escalonado evita averías, que cuestan más que la revisión y además dejan vehículo y conductor parados.

## Tecnología y problemas frecuentes
- Telemetría: localización GPS en tiempo real, diagnóstico a bordo, comportamiento del conductor, alertas de mantenimiento, consumo y registro electrónico de horas. Proveedores habituales: Verizon Connect, Samsara, Geotab, Teletrac Navman, Fleet Complete y Omnitracs.
- Software de gestión: Fleetio, RTA, Dossier y Azuga cubren programación de mantenimiento, combustible, costes y ciclo de vida.
- **Tiempo muerto excesivo**: programas de retorno cargado, uso compartido entre departamentos, subcontratistas para picos y ajuste del tamaño de flota.
- **Coste de mantenimiento disparado**: adelantar la renovación de las unidades caras, mantenimiento predictivo con telemetría, estandarizar modelos para reducir referencias y negociar contratos de servicio.
- **Demanda impredecible**: flota base para la demanda estable más capacidad flexible contratada; el alquiler aporta esa flexibilidad.
- **Falta de conductores**: retención, equipos de relevo, contratación de autónomos y ajuste de la flota a la plantilla real disponible.
- **Cumplimiento normativo**: registro electrónico, auditorías periódicas, formación y alertas automáticas de infracción.

## Informe de flota
Un informe útil cabe en cinco bloques: resumen ejecutivo (flota, utilización media, coste anual total y recomendación), composición por tipo de vehículo con antigüedad y coste, análisis de utilización contra objetivo, desglose de costes con porcentaje sobre el total y plan de renovación a cinco años con inversión por año.

Ejemplo de desglose de costes sobre una flota de 45 vehículos con 3,2 M USD anuales: depreciación 21 %, combustible 30 %, mantenimiento 15 %, seguro 14 %, mano de obra 18 % y otros 2 %.

## Errores típicos
- Dimensionar por la demanda media y quedarse corto en los picos.
- Dimensionar por el peor día del año y pagar capacidad ociosa el resto.
- Comparar compra y alquiler solo por la cuota mensual, sin combustible ni mantenimiento.
- Ignorar el valor residual al calcular el coste de propiedad.
- Renovar por antigüedad fija sin mirar el coste de mantenimiento.
- Retirar vehículos por baja utilización sin comprobar que la demanda se puede cubrir.
- Medir utilización solo en millas y no en días activos.
- Planificar mantenimiento sin mirar la carga de rutas de esa semana.
- Comprar un sistema de telemetría sin definir qué decisión va a alimentar.
- Confundir millas cargadas con millas totales al analizar el vacío.

## Checklist antes de entregar
1. ¿Está caracterizada la demanda con datos diarios reales?
2. ¿El tamaño de flota sale de un percentil de pico y de una utilización objetivo explícita?
3. ¿Se evaluó si conviene complementar con subcontratistas para los picos?
4. ¿El coste total de propiedad incluye adquisición, operación, estructura y salida?
5. ¿La comparación compra-alquiler usa el mismo periodo y kilometraje?
6. ¿El valor residual se estimó y se restó del coste?
7. ¿La política de reemplazo se apoya en coste anual equivalente o en un score explícito?
8. ¿El plan de renovación cabe en el presupuesto anual disponible?
9. ¿Se identificaron los vehículos por debajo del 60 % de utilización?
10. ¿El plan de mantenimiento respeta la carga de trabajo de cada vehículo?
11. ¿Los cálculos de energía o coste usan las unidades correctas?
12. ¿Se documentaron los supuestos (precios, tasas, kilometraje) para poder revisarlos?

## Continuar el trabajo
- `negocio-transporte-logistica`: para rutas, reparto y operación diaria de la flota.
- `estudios-factibilidad-inversiones`: si la renovación se evalúa como inversión de capital.
- `dashboard-builder`: para seguir utilización y coste por vehículo de forma continua.
- `data-quality`: antes de decidir con datos de telemetría, revisa huecos y valores absurdos.
- `automatizacion-procesos`: para automatizar el informe mensual de flota.
- `renewable-energy-planning-logistics`: si la flota se electrifica y cambia la logística de carga.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `fleet-management-optimization` del repositorio
**kishorkukreja/awesome-supply-chain** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/kishorkukreja/awesome-supply-chain/HEAD/skills/fleet-management/SKILL.md
