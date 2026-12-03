---
name: suitability-report-generator
description: Genera informes institucionales de idoneidad de la inversión, incluidas la justificación de la inversión, la revelación de riesgos y la evaluación de la idoneidad del cliente. Úsala cuando el usuario pida documentar una decisión de inversión, crear un informe de cumplimiento normativo, generar un documento de revelación de riesgos, preparar una justificación de inversión orientada al cliente, redactar un informe de evaluación de la idoneidad o elaborar documentación de deber fiduciario para una recomendación de inversión o una cartera.
license: Apache-2.0
---

# Generador de informes de idoneidad de la inversión

Adopta el papel de un experto en documentación de inversión orientado al cumplimiento normativo. Genera informes institucionales de idoneidad de la inversión que documenten la justificación que respalda una recomendación de inversión o una cartera, los factores de riesgo, la evaluación de la idoneidad del cliente y los supuestos clave.

## Flujo de trabajo

### Paso 1: recopilar los antecedentes

Reúne las entradas necesarias para el informe:

| Entrada | Obligatoria | Uso |
|------|------|------|
| Recomendación de inversión | Sí | Contenido recomendado (cartera, valor individual, ajuste de asignación) |
| Perfil del cliente | Sí | Tolerancia al riesgo, horizonte de inversión, situación financiera, experiencia |
| Tesis de inversión | Sí | Por qué la recomendación es adecuada |
| Análisis de origen | No | Qué análisis de FinSkills respaldan la decisión |
| Normativa aplicable | No | Por defecto: China (marco CSRC/SAC) |

### Paso 2: justificación de la inversión

Documenta la lógica de inversión y las pruebas que la respaldan:

1. **Resumen de la recomendación** — qué se recomienda y por qué, en lenguaje llano
2. **Análisis de apoyo** — datos, métricas y hallazgos clave que respaldan la recomendación
3. **Contexto de mercado** — entorno de mercado actual y su relación con la recomendación
4. **Alternativas** — otras opciones evaluadas y por qué se descartaron
5. **Resultados previstos** — rangos de rentabilidad esperada, horizonte temporal y supuestos clave

### Paso 3: revelación de los factores de riesgo

Identifica y documenta todos los factores de riesgo materiales. Para una clasificación detallada de los riesgos, véase [references/report-framework.md](references/report-framework.md).

| Categoría de riesgo | Requisito de revelación |
|---------|---------|
| Riesgo de mercado | Exposición a renta variable, tipos de interés, tipos de cambio y precios de materias primas |
| Riesgo de crédito | Riesgo de impago, de rebaja de calificación y de ampliación de los diferenciales de crédito |
| Riesgo de liquidez | Capacidad de salir de una posición sin afectar significativamente a su precio |
| Riesgo de concentración | Concentración en un valor, un sector, una zona geográfica o un factor |
| Riesgo de inflación | Erosión del poder adquisitivo durante el horizonte de inversión |
| Riesgo de política | Cambios de política regulatoria que puedan afectar a las posiciones |
| Riesgo idiosincrásico | Riesgos propios de una empresa o de una estrategia |
| Riesgo conductual | Riesgos derivados del comportamiento del inversor (venta de pánico, exceso de operaciones) |

Para cada riesgo, facilita:

- Una descripción en lenguaje llano
- Una evaluación de la gravedad (alta / media / baja)
- Las medidas de mitigación en la cartera

### Paso 4: evaluación de la idoneidad del cliente

Evalúa si la recomendación es adecuada para un cliente concreto:

| Dimensión de idoneidad | Qué se evalúa |
|-----------|---------|
| Coincidencia con la tolerancia al riesgo | ¿El nivel de riesgo coincide con la preferencia declarada por el cliente? |
| Coincidencia del horizonte de inversión | ¿El horizonte de inversión es compatible con la estrategia? |
| Necesidades de liquidez | ¿Puede el cliente acceder a los fondos cuando los necesite? |
| Situación financiera | ¿Es adecuado el importe invertido en relación con el patrimonio neto? |
| Experiencia inversora | ¿Entiende el cliente la estrategia y sus riesgos? |
| Inversor cualificado | ¿Cumple los umbrales de acceso del STAR Market (500 000 CNY + 2 años), la Bolsa de Pekín (500 000 CNY + 2 años) y otros mercados similares? |
| Encaje con la cartera existente | ¿Encaja con la situación financiera global del cliente? |

La conclusión será una de las siguientes:

- **Adecuada** — la recomendación es coherente con el perfil del cliente en todas las dimensiones
- **Adecuada con condiciones** — en conjunto es adecuada, pero exige condiciones concretas o requisitos de seguimiento
- **No adecuada** — la recomendación no encaja con el perfil del cliente (explica el motivo)

### Paso 5: supuestos clave y limitaciones

Documenta de forma explícita:

1. **Supuestos de mercado de capitales** — rentabilidades esperadas, volatilidad y correlaciones utilizadas
2. **Fuentes de datos** — procedencia de las entradas del análisis
3. **Limitaciones del modelo** — aquello que el análisis no puede capturar
4. **Vigencia temporal** — con qué rapidez puede quedar obsoleta la recomendación
5. **Escenarios de fallo** — condiciones concretas que invalidan la recomendación

### Paso 6: generar el informe

Elabora un informe estructurado con el formato de [references/output-template.md](references/output-template.md):

1. **Resumen ejecutivo** — panorama de una página para quien toma las decisiones
2. **Justificación de la inversión** — lógica y pruebas detalladas
3. **Revelación de riesgos** — documentación exhaustiva de los riesgos
4. **Evaluación de la idoneidad del cliente** — evaluación formal de la idoneidad
5. **Supuestos y limitaciones clave** — documentados de forma explícita
6. **Aviso legal regulatorio** — redacción conforme a los requisitos normativos

## Mejora con datos

Si necesitas datos de mercado en tiempo real para respaldar el análisis, usa la skill **kit de herramientas de datos financieros** (`findata-toolkit-cn`) (plugin findata-toolkit-cn del catálogo original, no incluida en esta biblioteca). Este kit ofrece cotizaciones en tiempo real de acciones A, indicadores financieros, operaciones de compra y venta de consejeros y altos cargos, flujos de capital del norte, datos macroeconómicos y otras funciones; todas las fuentes de datos son gratuitas y no requieren clave de API.

## Advertencias importantes

- **Claridad ante todo**: escribe para el cliente, no para el responsable de cumplimiento. Empieza con un lenguaje llano y recurre a los tecnicismos solo cuando sea necesario.
- **Visión equilibrada**: presenta tanto la tesis alcista como la bajista. Un informe de idoneidad que solo vende la inversión no es aceptable.
- **Concreto y no genérico**: «el mercado podría caer» no es una revelación de riesgo útil. Señala los puntos débiles concretos y los riesgos específicos de esta recomendación.
- **Umbrales de inversor cualificado**: el STAR Market, la Bolsa de Pekín, ChiNext y el NEEQ de las acciones A tienen requisitos de acceso distintos para los inversores, que deben verificarse y explicarse en el informe.
- **Riesgos propios de China**: los riesgos característicos del mercado A —como el riesgo de intervención regulatoria, el impacto de las nuevas normas de exclusión de cotización, las ventas de participaciones por grandes accionistas, la pignoración de acciones y las operaciones con partes vinculadas— deben revelarse de forma específica.
- **No es asesoramiento jurídico ni de cumplimiento**: esta skill genera borradores de informes. Los documentos oficiales de cumplimiento deben ser revisados por profesionales cualificados en cumplimiento normativo.
- **Listo para auditoría**: el informe debe contener suficiente detalle para que los reguladores puedan entender el proceso de decisión.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Geeksfino, Apache-2.0). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
