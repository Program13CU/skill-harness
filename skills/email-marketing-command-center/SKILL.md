---
name: email-marketing-command-center
description: "Monta y opera un programa de email marketing completo: auditoría, entregabilidad, captación, segmentación, secuencias automatizadas, redacción, métricas y cumplimiento legal. Úsala con 'planifica la secuencia de lanzamiento', 'escribe la serie de bienvenida', 'segmenta mi lista', 'audita mi entregabilidad', 'mejora este correo' o 'por qué no abren mis envíos'. Está pensada para ejecutar, no para dar teoría."
category: marketing
tags: ["email-marketing", "automatizacion", "entregabilidad", "segmentacion", "secuencias", "copywriting", "metricas", "newsletter"]
---

# Centro de operaciones de email marketing

## Cuándo usar

- Hay que planificar un lanzamiento o una secuencia automatizada completa.
- Piden escribir la serie de bienvenida, el boletín o la recuperación de carrito.
- La lista no crece, no abre o se está quemando y hay que diagnosticarlo.
- Toca segmentar por comportamiento, interés o ciclo de vida.
- Se prepara el calendario de envíos, un plan de pruebas A/B o la revisión legal.

Si el canal es redes sociales y no correo, ve a redes-sociales; si el problema es posicionamiento, a auditoria-seo y gestion-seo.

## Auditoría del programa y puntuación de salud

Antes de escribir un solo correo, inventaría el estado real: dominio de envío, autenticación (SPF, DKIM, DMARC y su política), plataforma, tamaño y origen de la lista, métricas (apertura, clics, rebotes, bajas, quejas, crecimiento, ingresos), frecuencia, segmentos, automatizaciones y el mayor problema percibido.

Puntúa cinco dimensiones, 20 puntos cada una:

| Dimensión | Qué mide |
|---|---|
| Entregabilidad | SPF, DKIM y DMARC pasando, rebotes bajo 2 %, quejas bajo 0,1 % |
| Calidad de lista | Crecimiento orgánico, menos del 5 % inactivos, limpieza periódica, doble confirmación |
| Interacción | Apertura sobre 25 %, clics sobre 3 %, tendencia al alza |
| Atribución de ingresos | Trazabilidad clara, retorno positivo, ingreso por suscriptor creciendo |
| Cobertura de automatizaciones | Bienvenida, carrito, reactivación y poscompra activas |

Interpretación: 80-100 élite, optimizar y escalar; 60-79 corregir la dimensión más floja; 40-59 arreglar entregabilidad antes que interacción; 0-39 reconstruir desde autenticación y limpieza.

## Entregabilidad: lo que hay que tener antes de enviar

- SPF con los servidores de la plataforma en el TXT del DNS.
- DKIM con clave de 2048 bits generada, publicada y verificada.
- DMARC empezando en `p=none` para observar y pasando a `p=quarantine` a los 30 días.
- Dominio de envío propio; nunca el dominio compartido de la plataforma.
- IP dedicada solo por encima de 100.000 envíos al mes; por debajo, compartida.
- Baja en un clic en la cabecera (RFC 8058) y enlace visible en el pie.
- Google Postmaster Tools, alertas de MXToolbox, panel de reputación y registro en los bucles de retroalimentación de los grandes proveedores.

| Días de calentamiento | Volumen | A quién |
|---|---|---|
| 1-3 | 50/día | Solo los más implicados |
| 4-7 | 100/día | Abrieron en los últimos 30 días |
| 8-14 | 250/día | Abrieron en los últimos 60 días |
| 15-21 | 500/día | Lista implicada completa |
| 22-28 | 1.000/día | Añadir poco a poco los poco implicados |
| 29+ | Volumen normal | Vigilar dos semanas más |

## Captación, segmentación e higiene

Conversión típica del imán de captación: herramienta interactiva o calculadora 15-30 %; plantilla o fichero de ejemplos 10-20 %; lista de comprobación 8-15 %; minicurso por correo 5-12 %; libro o guía 3-8 %; suscripción al boletín 1-5 %; seminario web 5-15 %.

Coloca el formulario en todos estos puntos: ventana de salida, bloque dentro del mejor contenido, barra fija, página de aterrizaje para tráfico pagado y mejora de contenido dentro del artículo. La doble confirmación recorta la lista un 20-30 %, pero mejora entregabilidad e interacción de forma clara: úsala.

| Segmento | Criterio | Trato |
|---|---|---|
| Muy implicado | 3 o más aperturas en 14 días y algún clic | Acceso anticipado y más frecuencia |
| Implicado | Alguna apertura en 30 días | Campañas y promociones estándar |
| Tibio | Apertura entre 31 y 60 días, sin clics | Reactivación y menos frecuencia |
| Frío | Sin aperturas en 60-90 días | Secuencia de recuperación y luego baja |
| Muerto | Sin aperturas en más de 90 días tras recuperación | Fuera de la lista: perjudica la entregabilidad |
| Nuevo | Alta en los últimos 14 días | Solo bienvenida, sin promoción |
| Cliente | Ha comprado | Poscompra, venta adicional y fidelización |
| Cliente de alto valor | Más de 500 $ o 3 compras | Trato VIP y acceso anticipado |

Añade segmentos por interés (enlaces pulsados, imanes descargados, páginas visitadas) y por ciclo de vida (prueba, activo, perdido, promotor). Higiene: quitar rebotes duros y quejas tras cada envío; rebotes blandos tras tres consecutivos; reactivar fríos cada 60 días con tres correos; dar de baja a los no recuperados cada 90 días; validar la lista cada trimestre y auditar segmentos cada mes.

## Secuencias y automatizaciones

| Secuencia | Longitud | Puntos clave |
|---|---|---|
| Bienvenida | 7 correos en 14 días | El primero tiene 50-80 % de apertura: entrega el imán arriba, fija expectativas, victoria rápida y pide responder |
| Lanzamiento | 9 correos en 10 días | Anticipación (día -7, -4, -1), apertura con prueba social, historia interna, FAQ, escasez y cierre |
| Reactivación | 3 correos | Apertura al hueco, correo directo de «¿dejo de escribirte?» y aviso final con baja automática |
| Poscompra | 5 correos | Inmediato, día 2, día 5, día 14 y día 30, con caso de éxito y venta cruzada |
| Carrito abandonado | 3 correos | 1 hora sin descuento, 24 horas con objeción y prueba social, 72 horas con incentivo temporal |

Orden de construcción: bienvenida, carrito (recupera 5-15 % de carritos), poscompra, reactivación y, por último, cumpleaños, navegación abandonada e hitos.

Etiqueta cada acción relevante: origen e interés al alta, categoría de enlace al hacer clic, cliente y producto al comprar, y estado de implicación actualizado por puntuación. Ramifica según comportamiento: si abrió el primer correo, sigue la secuencia de valor; si no, reenvía con otro asunto y, si tampoco abre, etiquétalo como arranque lento y mándale una versión simplificada.

## Redacción: AIDA-P, asuntos y reglas

Estructura: **A**tención en el asunto y la primera línea, **I**nterés con el motivo para ese lector, **D**eseo con el resultado y prueba social, **A**cción con una sola llamada, y **P**osdata con el segundo gancho o la urgencia: el 79 % de los lectores la ve.

Familias de asunto que funcionan: hueco de curiosidad, especificidad con números y plazos, valor directo, urgencia moderada y tono personal.

1. Una idea por correo; si hay tres, son tres correos.
2. Escribe como hablas: léelo en voz alta.
3. Párrafos de una a tres frases y espacio en blanco.
4. Negrita en lo esencial: quien escanea debe captar el mensaje.
5. Una sola llamada a la acción, repetida arriba, en medio y abajo.
6. Escribe el asunto al final.
7. El texto de previsualización extiende la curiosidad, no repite el asunto.
8. Posdata siempre, y «tú» pesa más que «nosotros».
9. Concreto mejor que vago: cifras y plazos.

Longitud orientativa: bienvenida 150-250 palabras; boletín 300-500; historia o caso 400-700; venta 200-400; anuncio 100-200; reactivación 50-100.

## Métricas, referencias y pruebas

Semanal: altas, bajas, crecimiento neto, envíos, aperturas y clics únicos, tasa de apertura, tasa de clic, relación clic/apertura, respuestas, rebotes, quejas, ingreso atribuido, ingreso por correo y por suscriptor, finalización de bienvenida, recuperación de carrito y puntos de abandono de cada secuencia.

| Sector | Apertura media | Clic medio | Bajas medias |
|---|---|---|---|
| SaaS y tecnología | 20-25 % | 2-3 % | 0,2-0,4 % |
| Comercio electrónico | 15-20 % | 2-3 % | 0,2-0,3 % |
| Servicios profesionales | 18-22 % | 2-3 % | 0,2-0,3 % |
| Finanzas | 20-25 % | 2,5-4 % | 0,1-0,2 % |
| Educación | 22-28 % | 3-5 % | 0,1-0,2 % |

Una prueba válida cambia una sola variable, usa al menos 1.000 destinatarios por variante (500 como mínimo absoluto), espera significación (24-48 horas o más de 1.000 aperturas) y aplica el ganador de forma permanente. Orden por impacto: asunto, momento de envío, llamada a la acción, longitud, remitente, formato y personalización.

| Síntoma | Causa probable | Arreglo |
|---|---|---|
| Aperturas cayendo poco a poco | Fatiga de lista y segmento frío creciendo | Limpiar, mejorar contenido y bajar frecuencia |
| Caída brusca de aperturas | Golpe a la reputación de IP o dominio | Revisar listas negras y últimos envíos |
| Rebotes altos | Lista antigua o comprada | Validar ya e implantar doble confirmación |
| Va a spam en Gmail | Falta autenticación o contenido con disparadores | Arreglar SPF, DKIM y DMARC y reescribir |
| Cae en Promociones | Exceso de imágenes y tono publicitario | Más texto y tono conversacional |
| Pocos clics con buena apertura | Llamada débil o contenido poco relevante | Probar llamadas y mejorar segmentación |

## Cumplimiento legal

- CAN-SPAM (EE. UU.): dirección física en el pie, baja funcional y asuntos veraces.
- GDPR (UE): consentimiento explícito, derecho de supresión, portabilidad y enlace a privacidad.
- CASL (Canadá): consentimiento expreso, no solo implícito, e identificación del remitente.
- Baja procesada de inmediato, con el plazo legal de 10 días hábiles como techo y no como objetivo.
- Consentimiento registrado con fecha, origen y método; datos cifrados en reposo y acceso restringido.

## Errores típicos

- Enviar campañas antes de tener SPF, DKIM y DMARC funcionando.
- Usar el dominio compartido de la plataforma como remitente.
- Comprar listas o importar contactos sin consentimiento registrado.
- Escribir el asunto antes que el correo.
- Meter varias ideas y varias llamadas a la acción en un mismo envío.
- Mandar lo mismo a clientes, fríos y nuevos.
- No limpiar nunca la lista y sorprenderse de acabar en spam.
- Medir solo aperturas e ignorar clics por apertura e ingresos.
- Declarar ganadora una prueba A/B antes de tener significación.
- Lanzar secuencias sin punto de salida cuando el usuario compra.

## Checklist antes de entregar

1. ¿Existe auditoría del programa con la puntuación de las cinco dimensiones?
2. ¿SPF, DKIM y DMARC están publicados y verificados?
3. ¿El dominio de envío es propio y tiene plan de calentamiento?
4. ¿Está activa la doble confirmación y se registra el consentimiento?
5. ¿Los segmentos por comportamiento, interés y ciclo de vida están definidos?
6. ¿Existe calendario de higiene con limpieza y baja de inactivos?
7. ¿Están montadas bienvenida, carrito, poscompra y reactivación con sus salidas?
8. ¿Cada correo sigue la estructura con una sola llamada a la acción y posdata?
9. ¿El texto de previsualización está escrito y no repite el asunto?
10. ¿Las métricas incluyen ingreso por suscriptor y puntos de abandono?
11. ¿El plan de pruebas define variable, tamaño y criterio de significación?
12. ¿Se cumple CAN-SPAM, GDPR o CASL según los países de la lista?

## Continuar el trabajo

- redes-sociales: para reutilizar el contenido del boletín en otros canales.
- crm-client-lifecycle: si la segmentación debe vivir en el CRM y no en la plataforma.
- negocio-ecommerce: cuando la secuencia dependa del catálogo y del carrito.
- auditoria-seo: para alinear la captación con el tráfico orgánico de las páginas.
- automatizacion-procesos: si hay que conectar formularios, CRM y plataforma.
- redaccion-tecnica: cuando el contenido de referencia exija rigor y estructura.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `email-marketing-command-center` del repositorio
**leoyeai/openclaw-master-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/leoyeai/openclaw-master-skills/HEAD/skills/afrexai-email-marketing/SKILL.md
