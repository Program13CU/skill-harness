---
name: energy-auditor
description: "Auditoría energética de procesos industriales: mapea el consumo por sistema (vapor, electricidad, combustible, aire comprimido y agua de enfriamiento), cierra el balance energético, compara el desempeño con la mejor práctica y prioriza medidas de eficiencia por su retorno. Úsala cuando pidas 'haz una auditoría energética de la planta', 'dónde se va la energía en este proceso', 'compara nuestro consumo con la mejor práctica' o 'qué medidas de eficiencia priorizo'."
category: energia
tags: ["energia", "auditoria", "eficiencia", "industria", "vapor", "aire-comprimido", "balance-energetico", "payback"]
---

# Auditoría energética de procesos

## Cuándo usar

- Realizar una auditoría energética de una planta o de un proceso industrial.
- Identificar oportunidades de eficiencia y estimar su prioridad.
- Comparar el desempeño energético propio con la mejor práctica disponible.
- Cerrar un balance de energía por sistema y detectar dónde se pierde.
- Frases que la activan: "auditoría energética de la planta", "dónde se va la energía", "benchmark de consumo", "qué mejoras priorizo".

Si el encargo es una instalación eléctrica, autoconsumo solar o dimensionado de baterías, pasa a `electricidad-instalaciones`, `energia-solar-fotovoltaica` o `baterias-y-bms`; si es el coste energético del negocio, pasa a `negocio-manufactura` o a `economia-negocios-erp`.

## Prerrequisitos

- Datos de consumo disponibles, con su periodo y su unidad.
- Diagramas de proceso documentados.
- Especificaciones de los equipos principales conocidas.
- Costes de los suministros (vapor, electricidad, combustible, aire, agua) definidos.

Sin costes unitarios no hay forma de priorizar: una medida ahorra energía o ahorra dinero, y la decisión se toma con dinero.

## Alcance de la auditoría

La skill cubre, como mínimo:

- Mapeo del consumo de energía.
- Análisis del balance energético.
- Análisis de los sistemas de suministros.
- Comparación con la mejor práctica.
- Oportunidades de integración de calor.
- Evaluación de la eficiencia de los equipos.
- Optimización del sistema de vapor.
- Análisis del sistema de aire comprimido.
- Priorización de las mejoras.

## Niveles de auditoría

La skill admite tres niveles: recorrido (walk-through), estándar y detallado. Elige el nivel según los datos disponibles y el objetivo del encargo; un nivel detallado con datos de facturación mensual no se sostiene.

## Sistemas que se auditan

| Sistema | Foco del análisis |
|---|---|
| Vapor | generación, distribución, trampas y retorno de condensados |
| Electricidad | fuerza motriz, iluminación y consumos auxiliares |
| Combustible | hornos, calderas y equipos de combustión directa |
| Aire comprimido | fugas, presión de trabajo y tratamiento del aire |
| Agua de enfriamiento | torres, bombas y temperaturas de operación |

Configuración declarada de la skill:

```yaml
energy-auditor:
  audit-levels:
    - walk-through
    - standard
    - detailed
  systems:
    - steam
    - electricity
    - fuel
    - compressed-air
    - cooling-water
```

## Método

1. Define la frontera del balance y mantenla igual en todos los periodos comparados.
2. Normaliza el consumo por producción para poder comparar meses, líneas o plantas.
3. Verifica la calidad del dato antes de calcular: huecos, estimaciones y medidores sin calibrar.
4. Cierra el balance: energía entrante = energía útil + pérdidas + pérdidas no identificadas.
5. Cuantifica cada oportunidad de mejora en energía y en dinero.
6. Ordena las medidas por retorno y marca cuáles son de acción inmediata.

## Priorización por retorno

- Payback simple = inversión de la medida / ahorro anual estimado.
- Las medidas de operación y mantenimiento (fugas, consignas, aislamiento) suelen ir primero: inversión mínima y ahorro inmediato.
- Las medidas de capital (recuperación de calor, cambio de equipo) se ordenan por payback y por su efecto sobre el proceso.
- Una medida sin ahorro cuantificado no entra en el plan: queda como pendiente de medición.

## Entregables

- Informe de auditoría energética.
- Diagramas de Sankey del flujo de energía.
- Comparación con la mejor práctica (benchmark).
- Recomendaciones de mejora con su cuantificación.
- Análisis de retorno de cada medida.

## Errores típicos

- Comparar periodos con fronteras de balance distintas.
- No normalizar por producción y confundir menos actividad con más eficiencia.
- Dar por buenos datos de medidores sin verificar su calibración.
- Presentar ahorros en energía sin traducirlos a dinero.
- Priorizar por ahorro absoluto en lugar de por retorno de la inversión.
- Mezclar medidas de operación con proyectos de capital en la misma lista.
- Omitir el sistema de aire comprimido porque no aparece en la factura.
- Cerrar el informe sin declarar las pérdidas no identificadas.

## Checklist antes de entregar

1. ¿Está declarada la frontera del balance y es la misma para todos los periodos?
2. ¿Todos los consumos están normalizados por producción?
3. ¿Se verificó la calidad del dato y se anotaron sus limitaciones?
4. ¿El balance cierra y las pérdidas no identificadas están cuantificadas?
5. ¿Se recorrieron los cinco sistemas: vapor, electricidad, combustible, aire comprimido y agua de enfriamiento?
6. ¿Cada oportunidad tiene ahorro energético, ahorro económico y coste estimado?
7. ¿Las medidas están ordenadas por retorno y separadas por tipo?
8. ¿El benchmark contra la mejor práctica cita la referencia usada?
9. ¿Se distingue lo medido de lo estimado en todo el informe?
10. ¿Se derivó a otra skill si el encargo era de instalación, generación o negocio?

## Continuar el trabajo

- `electricidad-instalaciones` para las medidas del lado eléctrico.
- `energia-solar-fotovoltaica` cuando la medida es autoconsumo.
- `baterias-y-bms` si se plantea almacenamiento.
- `negocio-manufactura` para llevar los ahorros al coste del producto.
- `estudios-factibilidad-inversiones` para evaluar el proyecto de eficiencia completo.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `energy-auditor` del repositorio
**a5c-ai/babysitter** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/a5c-ai/babysitter/HEAD/library/specializations/domains/science/chemical-engineering/skills/energy-auditor/SKILL.md
