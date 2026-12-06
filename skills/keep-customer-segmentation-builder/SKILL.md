---
name: keep-customer-segmentation-builder
description: "Diseña un modelo de segmentación de clientes por ARR, salud de cuenta y potencial de expansión, y define el movimiento de customer success y la asignación de recursos por nivel. Úsala cuando pidan 'segmenta nuestros clientes', 'define los niveles de CS', 'cómo reparto el equipo de customer success', 'quién recibe trato alto y quién autoservicio' o 'construye un modelo de segmentación'. Incluye umbrales, puntuación de salud, potencial de expansión y reglas de promoción entre niveles."
category: marketing
tags: ["customer-success", "segmentacion", "arr", "retention", "niveles", "expansion", "b2b"]
---

# Modelo de segmentación de clientes

La segmentación alinea la intensidad del esfuerzo de customer success con el valor y el potencial de cada cuenta. Una cuenta pequeña con techo bajo no puede consumir la misma atención que la que sostiene la mitad del ARR.

## Cuándo usar
- Hay que definir niveles de cobertura y el movimiento de CS de cada uno.
- Hay que decidir cuántos CSM hacen falta y cómo repartirlos.
- Hay que revisar la salud de la cartera y detectar cuentas en riesgo o listas para expandirse.
- Hay que fijar reglas de entrada y salida de nivel para que la cartera no se degrade sola.

Si lo que falta es el proceso comercial de captación, usa `sales-practices`. Para la relación con la cuenta a lo largo del ciclo de vida, `crm-client-lifecycle`. Para generar la propuesta de valor, `proposal-generation`. Para la calidad de los datos que alimentan el modelo, `data-quality`.

## Paso 0: datos que necesitas
Busca cuentas, ingresos y señales de uso en el repositorio o en los datos que te pasen:

```bash
find . -name "*.md" -o -name "*.csv" -o -name "*.json" 2>/dev/null | xargs grep -l "ARR\|MRR\|customer\|account\|tier\|segment\|health\|NPS\|churn" 2>/dev/null | head -15
find . -name "*.md" 2>/dev/null | xargs grep -l "CSM\|customer.success\|expansion\|upsell\|NRR\|GRR" 2>/dev/null | head -10
```

Si falta información, pídela antes de inventar umbrales:
- Número total de clientes.
- Distribución de ARR: qué aspecto tiene el 20 % superior frente al 20 % inferior.
- Cuántos CSM hay disponibles.
- Movimiento actual: todo trato alto, todo automatizado o mixto.
- Objetivo de NRR (retención neta de ingresos): marca cuán agresiva debe ser la expansión.

## Paso 1: umbrales de nivel
Fija los cortes por ARR según la etapa de la empresa. La tabla siguiente es la forma, no los números:

| Nivel | Nombre | Rango de ARR | Potencial de expansión | % de cuentas | % de ARR |
|---|---|---|---|---|---|
| 1 | Estratégico | > $X | Alto | 5-10 % | 50-60 % |
| 2 | Crecimiento | $Y-$X | Medio | 20-30 % | 30-40 % |
| 3 | Escala | $Z-$Y | Bajo-medio | 30-40 % | 10-20 % |
| 4 | Cola larga | < $Z | Bajo | 30-40 % | 5-10 % |

Calibra los cortes con la distribución real: una empresa de 2 M $ de ARR no puede usar los mismos umbrales que una de 20 M $.

## Paso 2: puntuación de salud
Si no existe una puntuación de salud formal, defínela con estas señales:

| Señal | Peso | Rango |
|---|---|---|
| Uso del producto (ratio DAU/MAU) | 30 % | 0-30 |
| Adopción de funciones (usadas frente a disponibles) | 20 % | 0-20 |
| Salud de soporte (CSAT, escalados abiertos) | 20 % | 0-20 |
| Calidad de relación (acceso a dirección, campeón activo) | 15 % | 0-15 |
| NPS o señal de satisfacción | 15 % | 0-15 |

Total: 0-100.

| Puntuación | Estado | Color |
|---|---|---|
| 80-100 | Sano | Verde |
| 60-79 | Estable | Amarillo |
| 40-59 | En riesgo | Naranja |
| 0-39 | Crítico | Rojo |

## Paso 3: potencial de expansión
El potencial se mide aparte de la salud: una cuenta sana y satisfecha puede no tener recorrido.

| Factor | Indicador |
|---|---|
| Licencias usadas frente a contratadas | Más del 80 % de uso: lista para expandir |
| Peticiones de funciones en soporte | 3 o más peticiones de funciones de un nivel superior |
| Señales de crecimiento de la empresa | Ofertas de empleo, ronda, aumento de plantilla |
| Menciones de varios equipos | Usan el producto en más de un equipo |
| Picos de uso de API | La profundidad de integración apunta a potencial de plataforma |

Puntúa cada cuenta como ALTO, MEDIO o BAJO.

## Paso 4: cobertura por nivel
### Nivel 1: estratégico (trato alto)
- Ratio: 1 CSM por cada 5-8 cuentas.
- Movimiento: CSM asignado, comercial dedicado y padrino ejecutivo por parte del proveedor.
- Cadencia: revisión mensual de negocio, revisión trimestral, llamada con el ejecutivo cada seis meses.
- Canales: teléfono, Slack compartido, reunión presencial o vídeo.
- Guiones: alta completa, plan de éxito a medida, expansión proactiva, renovación plurianual.
- Escalado: el responsable de CSM y la dirección de CS tienen visibilidad directa.

### Nivel 2: crecimiento (trato medio)
- Ratio: 1 CSM por cada 15-25 cuentas.
- Movimiento: CSM de pool con cartera asignada; el comercial entra solo en llamadas de expansión.
- Cadencia: contacto cada dos meses, revisión trimestral dos veces al año.
- Canales: correo, vídeo, Slack ocasional.
- Guiones: alta con plantilla, contacto disparado por salud, expansión al superar el 70 % de uso.
- Escalado: una caída de salud abre revisión del responsable de CSM.

### Nivel 3: escala (trato digital)
- Ratio: 1 CSM por cada 50-100 cuentas.
- Movimiento: monitorización automática de salud; el CSM interviene solo ante señales.
- Cadencia: revisión trimestral por correo, avisos automáticos en la aplicación.
- Canales: correo, mensajería dentro del producto, centro de ayuda.
- Guiones: alta guiada en la aplicación, alertas de salud, expansión autoservicio.
- Escalado: salud roja o señal de expansión encola contacto del CSM.

### Nivel 4: cola larga (autoservicio)
- Ratio: ninguno; comunidad y producto.
- Movimiento: foro, base de conocimiento y guía dentro de la aplicación.
- Cadencia: correos de ciclo de vida disparados por comportamiento.
- Canales: correo, avisos en la aplicación, comunidad, chatbot.
- Guiones: secuencias automáticas de alta y avisos de mejora al llegar a los límites de uso.
- Escalado: una cuenta de ARR alto en este nivel se revisa para promoción.

## Paso 5: asignación de recursos
```
## Mapa de recursos de CS

Plantilla total de CSM: [N]
CSM de nivel 1: [N] (atienden [N] cuentas, $[X] de ARR)
CSM de nivel 2: [N] (atienden [N] cuentas, $[X] de ARR)
CSM de nivel 3: [N] (atienden [N] cuentas, $[X] de ARR)
Nivel 4: automatizado (atiende [N] cuentas, $[X] de ARR)

ARR por CSM y nivel:
Nivel 1: $[X] por CSM (objetivo < $500K para cobertura premium)
Nivel 2: $[X] por CSM (objetivo 1 M $-2 M $)
Nivel 3: $[X] por CSM (objetivo 2 M $-5 M $)
```

## Paso 6: promoción y degradación
- Promover cuando el ARR cruza el umbral en renovación o tras un evento de expansión.
- Promover cuando el potencial de expansión es ALTO durante dos trimestres consecutivos.
- Degradar cuando el ARR cae por debajo del umbral en renovación.
- Degradar de nivel 1 a 2 solo tras cuatro trimestres sin señales de expansión y con revisión previa.

## Errores típicos
- Copiar umbrales de otra empresa sin mirar la distribución de ARR propia.
- Mezclar salud y potencial de expansión en un único número.
- Asignar CSM a la cola larga y dejar el nivel estratégico sin cobertura.
- Definir niveles sin reglas de entrada y salida: la cartera se queda desactualizada.
- Poner a todos los clientes en trato alto y no sostenerlo con plantilla.
- Medir la salud solo con NPS, que llega tarde y con poca muestra.
- Ignorar el ARR por CSM y acabar con cobertura premium en cuentas de 5 K $.
- Revisar la salud cada trimestre cuando el churn se decide en semanas.
- No dejar por escrito qué señal dispara cada contacto.
- Promover cuentas por simpatía del CSM y no por umbral cruzado.

## Checklist antes de entregar
1. ¿Los umbrales están calibrados con la distribución real de ARR?
2. ¿Los cuatro niveles suman el 100 % de las cuentas y del ARR?
3. ¿La puntuación de salud suma 100 y cada señal tiene peso justificado?
4. ¿El potencial de expansión se mide aparte de la salud?
5. ¿Cada nivel tiene ratio, movimiento, cadencia, canales y guiones?
6. ¿La asignación de recursos cuadra con la plantilla disponible?
7. ¿El ARR por CSM de cada nivel entra en el objetivo?
8. ¿Las reglas de promoción y degradación son verificables?
9. ¿Está escrito qué señal dispara el contacto en los niveles 3 y 4?
10. ¿El modelo contempla el objetivo de NRR declarado?
11. ¿Queda claro qué cuentas se revisan a mano por excepción?

## Continuar el trabajo
- `sales-practices` para el proceso comercial y la cualificación de oportunidades.
- `crm-client-lifecycle` para el ciclo de vida de la cuenta y los puntos de contacto.
- `proposal-generation` para convertir el plan de éxito en propuesta formal.
- `data-quality` para asegurar que ARR, uso y salud llegan fiables al modelo.
- `negocio-tecnologia` para adaptar el modelo al negocio concreto de software.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `keep-customer-segmentation-builder` del repositorio
**jeremylongshore/claude-code-plugins-plus-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/jeremylongshore/claude-code-plugins-plus-skills/HEAD/plugins/ai-agency/tonone/bundle/revenue-team/skills/keep-segment/SKILL.md
