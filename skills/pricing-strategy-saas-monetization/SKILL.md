---
name: pricing-strategy-saas-monetization
description: "Diseña, audita y sube precios en SaaS: elige la métrica de valor, arma los niveles bueno-mejor-óptimo, fija el número entre la alternativa del cliente y el valor percibido, y prepara la página de precios. Úsala cuando pidan 'definir precios', 'revisar mis tarifas', 'planear una subida de precio', 'cuánto cobrar' o 'diseñar la página de precios'."
category: negocios
tags: ["saas", "precios", "monetizacion", "conversion", "niveles", "investigacion"]
---

# Estrategia de precios y monetización SaaS

El precio no es una cuenta: es posicionamiento. El número correcto no cubre costes más margen, se sitúa entre lo que cuesta la siguiente mejor alternativa del cliente y lo que ese cliente cree que recibe. La mayoría del SaaS está infravalorado.

## Cuándo usar
- Hay que fijar precios desde cero o reconstruir el modelo actual.
- La conversión es baja, la expansión está plana o los clientes sienten que pagan mal.
- Se planea una subida de precio por inflación, por mejoras o por reposicionamiento.
- Hay que diseñar o reescribir la página de precios.
- Se quiere investigar disposición a pagar con encuestas o comparativa de mercado.

Si el problema real es la retención, ataca primero la fuga: esta skill no la sustituye. Si lo que falta es el modelo financiero a varios años, usa `startup-financial-modeling`.

## Los tres ejes
Toda decisión de precio vive en tres ejes, y el orden importa:

1. **Métrica de valor**: qué se cobra, es decir, cómo escala el precio con el valor que recibe el cliente.
2. **Empaquetado**: qué entra en cada nivel.
3. **Punto de precio**: cuánto, el número.

La mayoría de los equipos salta directo al número. Es al revés: fija primero la métrica, luego el empaquetado y solo después prueba el número.

## Elección de la métrica de valor
| Métrica | Encaja bien en | Ejemplos |
| --- | --- | --- |
| Por asiento o usuario | Herramientas de colaboración, CRM | Salesforce, Notion, Linear |
| Por uso | APIs, infraestructura, IA | Stripe, Twilio, OpenAI |
| Por funcionalidad | Plataformas y complementos | Intercom, HubSpot |
| Tarifa plana | Herramientas que se sienten ilimitadas | Basecamp |
| Por resultado | Casos con ROI medible | Herramientas con comisión |
| Híbrida | Combinación de las anteriores | SaaS maduro |

Cuatro preguntas para decidir: qué hace que un cliente esté dispuesto a pagar más; si la métrica crece cuando crece su éxito; si se entiende sin explicación; y si es difícil de sortear.

Señales de alarma:
- Cobrar por asiento cuando un único usuario experto hace todo el trabajo.
- Tarifa plana cuando un cliente obtiene diez veces más valor que otro: subsidias al más intensivo.
- Cobrar por llamada de API cuando el número oscila mucho cada semana: facturas impredecibles generan fugas.

## Niveles: bueno, mejor, óptimo
Tres niveles no son tradición, son anclaje de percepción.

- **Entrada (bueno)**: retiene al segmento que se iría si costara más. Limitado por funcionalidad, uso o soporte. No es gratis: el plan gratuito es otra estrategia, no un nivel. Debe cubrir costes como mínimo.
- **Medio (mejor)**: tu nivel por defecto y el que debes empujar. Precio de 2 a 3 veces el de entrada, con todo lo que necesita una empresa en crecimiento, marcado visualmente como recomendado.
- **Superior (óptimo)**: para clientes con necesidades corporativas. Puede ser "hablemos" o precio a medida, y desbloquea SSO, registros de auditoría, SLA, soporte dedicado y contratos propios. Si hay acuerdos por encima de 1.000 USD de MRR, este nivel existe para capturarlos.

| Categoría | Entrada | Medio | Superior |
| --- | --- | --- | --- |
| Producto base | Sí, limitado | Sí, completo | Sí, completo |
| Límites de uso | Bajos | Medios | Altos o sin límite |
| Usuarios | 1-3 | 5 en adelante | Sin límite |
| Integraciones | Básicas | Completas | Completas y a medida |
| Informes | Básicos | Avanzados | A medida |
| Soporte | Correo | Prioritario | Gestor dedicado |
| Administración | — | — | SSO, auditoría, SCIM |
| SLA | — | — | Sí |

## Precio basado en valor
Ordena las referencias y coloca el precio en medio:

```
[no hacer nada] ... [siguiente mejor alternativa] ... [TU PRECIO] ... [valor percibido]
```

1. Define la siguiente mejor alternativa: qué haría el cliente sin tu producto (otro proveedor, una hoja de cálculo, hacerlo a mano, contratar a alguien) y cuánto le cuesta.
2. Estima el valor entregado: horas ahorradas por tarifa horaria, ingresos generados o protegidos, riesgo evitado. Pregunta a tus mejores clientes qué perderían si dejaras de existir mañana.
3. Fija el precio: heurística razonable, entre el 10 % y el 20 % del valor documentado. Por encima del 50 % el cliente siente que paga de más; por debajo de la alternativa, transmites que no crees en tu producto.

La conversión es una señal: por encima del 40 % de prueba a pago probablemente estás barato y toca probar una subida; entre el 15 % y el 30 % es sano; por debajo del 10 % el precio puede ser alto o el embudo tiene fricción.

## Investigación de precios
**Van Westendorp**, cuatro preguntas a clientes o al segmento objetivo:
1. ¿A qué precio sería tan barato que dudarías de su calidad?
2. ¿A qué precio sería una ganga?
3. ¿A qué precio empezaría a parecer caro pero aceptable?
4. ¿A qué precio sería demasiado caro para considerarlo?

Se dibujan las cuatro curvas: el cruce entre "demasiado barato" y "demasiado caro" da el rango aceptable; el cruce entre "ganga" y "caro" da el punto óptimo. Aplicable a SaaS B2B con 30 respuestas o más.

**MaxDiff**: se muestran conjuntos de funcionalidades y precios y se pide lo más y lo menos valorado; sirve sobre todo para decidir el empaquetado, no el número.

**Comparativa de competidores**: lista las alternativas reales, recoge sus precios publicados y qué incluye cada uno, detecta dónde entregas más y dónde menos, y sitúa el precio según el posicionamiento (premium, 20-40 % por encima del mercado; valor, igual o por debajo). No copies precios ajenos: reflejan su estructura de costes y su posicionamiento.

## Subidas de precio
| Estrategia | Cuándo usarla | Riesgo |
| --- | --- | --- |
| Solo clientes nuevos | Se espera rechazo fuerte | Bajo |
| Mantener a los antiguos con retraso | Base fiel y riesgo contractual | Medio |
| Ligada a valor entregado | Hay funcionalidad nueva clara | Bajo |
| Reestructurar los niveles | Cambio grande de empaquetado | Medio |
| Subida uniforme | Precio claramente por debajo del mercado | Medio-alto |

Ejecución:
1. Cuantifica el movimiento: calcula el nuevo MRR con retención del 100 %, 80 % y 70 % de los clientes actuales.
2. Segmenta por riesgo: contratos anuales, promotores frente a detractores, cuentas sensibles al uso.
3. Fija fecha con 60-90 días de aviso; 30 días es el mínimo.
4. Comunica el motivo concreto: nuevas funciones, costes al alza, inversión en algo concreto.
5. Ofrece una salida: bloquear el precio actual con compromiso anual o una ventana de tres meses.
6. Prepara al equipo de éxito del cliente con preguntas frecuentes, argumentario y margen de oferta aprobado.
7. Vigila 60 días: fugas, bajadas de nivel y volumen de tickets.

Referencia: una subida del 20-30 % suele costar entre un 5 % y un 15 % de fugas. Si el impacto neto en ingresos es positivo, adelante.

## Página de precios
Por encima del pliegue: nombres de plan simples, precio con conmutador mensual/anual, tres a cinco diferenciadores por plan, un botón por plan y la insignia de "más popular" en el nivel recomendado.

Por debajo: tabla comparativa completa y escaneable con marcas en lugar de párrafos; sección de preguntas frecuentes que responda a las cinco objeciones típicas (cancelación, límites, devoluciones, seguridad de los datos, cambio de plan); prueba social por nivel; sellos de seguridad si el comprador es empresa.

Conmutador anual/mensual: muestra el anual por defecto o destácalo, indica el ahorro de forma explícita ("ahorra un 20 %" o "dos meses gratis") y no escondas el precio mensual, porque ocultarlo genera desconfianza.

## Señales que conviene levantar sin que las pidan
- Conversión de prueba a pago por encima del 40 %: probar una subida del 20-30 %.
- Todos los clientes en el nivel medio: falta ruta de mejora o nivel corporativo.
- Piden funciones que no están en su nivel: hay ingresos de expansión sin capturar.
- Fuga mensual por encima del 5 %: arregla la retención antes de tocar el precio.
- Precio sin cambios en dos años o más: solo la inflación justifica un 10-15 %.
- Una sola opción de precio: sin anclaje y sin mejora; añade un tercer nivel aunque casi nadie lo compre.

## Errores típicos
- Empezar por el número y dejar la métrica de valor para después.
- Regalar un plan gratuito indefinido y llamarlo nivel de entrada.
- Poner el nivel medio al mismo precio que el superior por miedo a perder clientes.
- Cobrar por asiento en herramientas donde un solo usuario genera todo el valor.
- Copiar la tabla de precios de un competidor sin mirar su estructura de costes.
- Subir precios sin avisar con antelación suficiente.
- No calcular el efecto de la fuga antes de anunciar la subida.
- Esconder el precio mensual para forzar el anual.
- Ignorar la señal de conversión alta y mantener el precio años.
- Diseñar la página sin respuesta a las objeciones de compra.

## Checklist antes de entregar
1. ¿Está justificada la métrica de valor elegida?
2. ¿El nivel medio es claramente el recomendado y el más atractivo?
3. ¿El precio se sitúa entre la alternativa y el valor percibido?
4. ¿Hay al menos un dato de valor entregado, no solo una intuición?
5. ¿Se contrastó la disposición a pagar con clientes o prospectos?
6. ¿Se comparó con las alternativas reales y su empaquetado?
7. Si hay subida: ¿está cuantificado el efecto de la fuga?
8. ¿El aviso a los clientes actuales es de 60-90 días?
9. ¿El equipo de atención tiene argumentario y margen de oferta?
10. ¿La página responde a las cinco objeciones típicas?
11. ¿Está claro el ahorro anual y visible el precio mensual?
12. ¿Se fijó una fecha para revisar el resultado de la decisión?

## Continuar el trabajo
- `startup-financial-modeling`: para llevar los precios elegidos al modelo financiero.
- `conversion-rate-optimization`: si el embudo es el que impide convertir al precio actual.
- `product-lens`: cuando toca decidir qué funcionalidad entra en cada nivel.
- `market-research-intelligence`: para sostener la comparativa con fuentes citadas.
- `sales-practices`: si el precio se defiende en una venta asistida.
- `estudios-factibilidad-inversiones`: cuando el precio condiciona la viabilidad del proyecto.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `pricing-strategy-saas-monetization` del repositorio
**alirezarezvani/claude-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/alirezarezvani/claude-skills/HEAD/marketing-skill/skills/pricing-strategy/SKILL.md
