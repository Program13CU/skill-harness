---
name: carrier-relationship-management
description: "Gestiona la cartera de transportistas y negocia tarifas de carga: componentes de la tarifa (linehaul, recargo de combustible, accesorios, mínimos), scorecard de servicio, guía de ruteo, RFP de transporte, verificación de cumplimiento FMCSA y criterios de salida. Úsala con 'negocia esta tarifa', 'monta el RFP de transporte', 'por qué rechazan mis cargas' o 'este transportista ya no da el servicio'."
category: negocios-sectoriales
tags: ["transporte", "transportistas", "tarifas", "logistica", "rfp", "fmcsa", "cartera", "kpi"]
---

# Gestión de transportistas y tarifas

Ciclo completo de la relación con transportistas: captación, negociación de tarifas, RFP, guías de ruteo, seguimiento por scorecard, renovación de contratos y asignación de volumen.

## Cuándo usar
- Construir o ajustar la red de transportistas y las guías de ruteo.
- Preparar un RFP de transporte o renegociar tarifas y tablas de combustible.
- Negociar linehaul, accesorios o free time de detención.
- Montar scorecards, criterios de salida y protocolos de escalado.
- Verificar el cumplimiento regulatorio de un transportista o broker.
- Decidir cuánto volumen queda en contrato y cuánto va a mercado spot.

Si el encargo es optimizar rutas de reparto propio o gestionar almacén, no es esta skill.

## Contexto y componentes de la tarifa
El puesto vive entre compras (gasto logístico total), operaciones (que tienden carga a diario), finanzas (que paga facturas) y dirección (que fija coste y servicio). Sistemas habituales: TMS, plataformas de gestión de tarifas, portales de alta de transportistas, DAT o Greenscreens para inteligencia de mercado y FMCSA SAFER para cumplimiento.

El equilibrio es coste contra calidad de servicio, seguridad de capacidad y salud de la relación: cuando el mercado se aprieta, la disposición del transportista a cubrir tu carga depende de cómo lo trataste cuando sobraba capacidad.

Cada componente se negocia por separado; empaquetarlos oculta dónde pagas de más.

| Componente | Qué mirar |
|---|---|
| Linehaul base | Tarifa por milla o fija. En carga completa compárala con DAT o Greenscreens por carril: un transportista competitivo en un carril puede estar 15% sobre mercado en otro |
| Descuento LTL | Descuento sobre la tarifa publicada, típicamente 70-85% para cargadores de volumen medio |
| Recargo de combustible | Negocia la tabla, no el valor de hoy: precio base que equivale a 0%, incremento (por ejemplo 0,01 USD/milla por cada 0,05 USD de diésel) y rezago del índice |
| Accesorios | Detención 50-100 USD/hora tras 2 horas gratis, portón 75-150, entrega residencial 75-125, entrega interior 100+, acceso limitado 50-100, cita 0-50 |
| Recargos LTL | Repesaje y reclasificación 25-75 USD por caso, más recargo por capacidad cúbica |
| Mínimos | Por envío: en carga completa suele ser un mínimo de millas (800 USD por debajo de 200 millas); en LTL, 75-150 USD por envío |
| Contrato frente a spot | Contrato de 6-12 meses da previsibilidad; el spot está 10-30% arriba en mercado tenso y 5-20% abajo en mercado flojo |

- Una cartera sana lleva 75-85% de carga en contrato y 15-25% en spot. Más de 30% en spot significa que la guía de ruteo está fallando.
- Un linehaul bajo con una tabla de combustible agresiva puede costar más que un linehaul alto con tabla estándar indexada al DOE.
- La detención es la primera fuente de disputas de factura: negocia el free time con dureza, pero si supera el 5% de la facturación la causa suele estar en tus instalaciones, no en el transportista.

## Scorecard del transportista
Un scorecard de 20 métricas se ignora; uno de 5 se usa.

| Métrica | Objetivo | Señal roja | Nota |
|---|---|---|---|
| Entrega a tiempo (OTD) | >= 95% | < 90% | Mide recogida y entrega por separado: 98% en recogida y 88% en entrega apunta a línea o terminal, no a capacidad |
| Aceptación de tenders | >= 90% primarios | < 80% | Por debajo del 75% en un carril de contrato, la tarifa está bajo mercado |
| Ratio de reclamaciones | < 0,5% del gasto | > 1,0% | Separa frecuencia de severidad: una reclamación de 50.000 no es lo mismo que cincuenta de 1.000 |
| Exactitud de factura | >= 97% | < 93% | Por debajo del 90% procede acción correctiva |
| Puntualidad de recogida | Tolerancia de 2 horas, por ejemplo | — | Aceptar tenders y recoger tarde es un rechazo blando: retienen la carga mientras buscan algo mejor |

## Cartera y guía de ruteo
- Mezcla objetivo: 60-70% transportistas con flota propia, 20-30% brokers, 5-15% nicho o especialidad.
- Los transportistas con flota dan certeza y responsabilidad directa, pero son rígidos en precio. Los brokers dan cobertura y flexibilidad, con riesgo de contraparte (doble intermediación, calidad variable, cadena de pagos).
- Guía de ruteo de 3 niveles para carriles con más de 2 cargas por semana: primario (80%+ de aceptación), secundario (70%+ en desborde) y terciario como techo de precio, a menudo un broker. Con menos de 2 cargas por semana, guía de 2 niveles o broker regional.
- Asigna volumen suficiente para importarle al transportista: 2 cargas por semana pesan más que 2 al mes. Fija un límite aprobado de concentración por carril con respaldo probado y mantén al menos 3 transportistas activos en los 20 carriles de mayor volumen.
- Los transportistas de 10-50 camiones suelen dar mejor servicio y precio más flexible; a cambio, menos integración tecnológica, seguros más finos y techo de capacidad en picos.

## Proceso de RFP
Un RFP bien hecho lleva 8-12 semanas.

1. **Preparación**: analiza 12 meses de envíos, agrupa carriles por volumen, gasto y nivel de servicio, y marca los que superan el benchmark de mercado (DAT, Greenscreens, Chainalytics). Fija objetivos de reducción de coste, mínimos de servicio y diversidad de cartera.
2. **Diseño**: detalla origen y destino por código postal, rango de volumen, equipo requerido, manejo especial, tránsito esperado, accesorios, condiciones de pago, seguros mínimos y criterios de evaluación con pesos. Haz que se puje carril a carril: las ofertas de cartera ("5% en todo") esconden subvenciones cruzadas.
3. **Evaluación**: no adjudiques solo por precio. Pondera coste 40-50%, historial de servicio 25-30%, compromiso de capacidad 15-20% y encaje operativo 10-15%. Modela el coste esperado de fallos de servicio antes de declarar que una tarifa alta es más barata.
4. **Adjudicación e implantación**: adjudica por oleadas, primero primarios y luego secundarios; da 2-3 semanas para operar los carriles nuevos y corre 30 días de solapamiento entre guía antigua y nueva antes del corte limpio.

## Inteligencia de mercado
- DAT RateView da referencias de spot y contrato por carril a partir de transacciones reportadas por brokers; Greenscreens aporta precios por transportista y analítica predictiva. Usa DAT para dirección de mercado y Greenscreens para palanca en la negociación.
- El mercado de carga completa oscila entre favorable al cargador y favorable al transportista, con ciclos de 18-36 meses de pico a pico. Indicadores: ratio carga-camión de DAT (>6:1 indica tensión), OTRI de rechazo de tenders (>10% indica que la palanca cambia) y pedidos de camiones Clase 8 como indicador adelantado de capacidad a 6-12 meses.
- Estacionalidad: la temporada de producto fresco (abril-julio) tensa el reefer en el sureste y el oeste; el pico minorista (octubre-enero) tensa el dry van a escala nacional; la última semana de mes y de trimestre sube volumen. Adjudica contratos en la transición del ciclo, no en el pico ni en el valle.

## Verificación FMCSA
Todo transportista pasa verificación antes de su primera carga y cada trimestre.

- **Autoridad**: comprueba identidad, autoridad aplicable, seguro y estado fuera de servicio en los registros oficiales de FMCSA y SAFER. Revisa la fecha de cada registro y la operación real: un perfil antiguo no prueba por sí solo que la autoridad esté inactiva. Mira el campo de autorización: quien solo tiene "property" no puede llevar mudanzas.
- **Seguros**: los mínimos dependen de la entidad, el peso del vehículo, la carga y la autoridad; no apliques una cifra única. La categoría de 5 millones no es un requisito universal de mudanzas. Confirma alcance y exclusiones con la aseguradora por un contacto verificado de forma independiente: un certificado no prueba cobertura de carga.
- **Calificación de seguridad**: Satisfactory, Conditional o Unsatisfactory. Nunca uses uno con Unsatisfactory. Los Conditional exigen evaluación caso a caso y los "sin calificar" son la mayoría: usa los datos del SMS como un insumo más, centrado en conducción insegura, horas de servicio y mantenimiento. Un percentil alto merece revisión contextual; que un dato falte no prueba seguridad.
- **Brokers**: verifica que la fianza de 75.000 USD o el fondo fiduciario esté activo; una fianza revocada o reducida sugiere dificultad financiera. Exige también seguro de carga contingente, que te protege si la aseguradora del transportista subyacente no alcanza.

## Decisiones
- **Carril nuevo**: pregunta primero a la cartera actual; incorporar a alguien cuesta 500-1.500 USD de alta y gestión. Si nadie lo cubre, busca 3-5 candidatos: por encima de 500 millas, flota propia con domicilio a menos de 100 millas del origen; por debajo de 300 millas, transportistas regionales o flota dedicada; con menos de 1 carga por semana, un broker con buena cobertura regional. Prueba de 30 días con OTD >= 93%, aceptación >= 85% y factura exacta >= 95%: no firmes 12 meses sin validación operativa.
- **Consolidar o diversificar**: consolida si tienes más de 3 transportistas en un carril con menos de 5 cargas por semana, si el equipo está desbordado o si buscas mejor precio por concentración. Diversifica si un solo transportista mueve más del 40% de un carril crítico, si los rechazos de tender superan el 15% o si hay señales de dificultad financiera.
- **Spot o contrato**: quédate en contrato con diferenciales menores del 10%, volumen predecible o capacidad en tensión; vete a spot cuando esté más del 15% por debajo de tu tarifa, el carril sea irregular o necesites picos puntuales. Renegocia si la brecha con DAT supera el 15% durante 60 días seguidos, si la aceptación cae por debajo del 75% durante 30 días o si tu volumen cambió de forma significativa.
- **Salida**: OTD por debajo del 85% durante 60 días, aceptación bajo 70% durante 30 días sin comunicación, reclamaciones por encima del 2% del gasto en 90 días, autoridad revocada o seguro vencido, exactitud de factura bajo 88% durante 90 días tras aviso, doble intermediación confirmada o señales de dificultad financiera. Antes de sacarlo, acción correctiva documentada.

## Casos límite
- **Huracán y capacidad tensa**: el spot se triplica. No pagues cualquier cosa: activa regionales preposicionados, desvía por corredores no afectados y negocia compromisos de varias cargas para fijar un techo.
- **Doble intermediación**: si el camión que llega no es el del conocimiento de embarque, la cadena de seguros puede estar rota. No aceptes la carga si no ha salido; si está en tránsito, documenta todo y exige explicación escrita en 24 horas.
- **Caída de volumen del 40%**: las tarifas se pactaron sobre compromisos que ya no cumples. Renegocia de forma proactiva; dejar que lo descubran en la factura destruye la confianza.
- **Dificultad financiera**: pagos tardíos a conductores, cambios frecuentes de aseguradora, fianza que baja, quejas al alza. Reduce exposición de forma incremental, no esperes a la quiebra.
- **Adquisición del socio de nicho**: espera interrupción de servicio, intento de renegociación y pérdida del gestor de cuenta. Asegura capacidad alternativa antes de que cierre la integración.
- **Manipulación del recargo**: una tarifa base artificialmente baja con tabla agresiva encarece el total. Modela el coste a 3,50, 4,00 y 4,50 USD por galón.

## Indicadores y escalado
| Indicador | Objetivo | Señal roja |
|---|---|---|
| Tarifa de contrato frente a DAT | +-8% | Prima o descuento > 15% |
| Cumplimiento de la guía de ruteo | >= 85% | < 70% |
| Aceptación de tender primario | >= 90% | < 80% |
| OTD ponderado de la cartera | >= 95% | < 90% |
| Reclamaciones de la cartera | < 0,5% del gasto | > 1,0% |
| Exactitud media de factura | >= 97% | < 93% |
| Porcentaje en spot | < 20% | > 30% |
| Ciclo del RFP | <= 12 semanas | > 16 semanas |

Escalado: aceptación bajo 70% durante 2 semanas, aviso a compras y llamada en 48 horas. Autoridad o seguro vencido, suspende tenders y avisa a operaciones en 1 hora. Un transportista con más del 50% de un carril crítico exige cualificar un secundario en 2 semanas. Desvío de tarifa > 20% frente a DAT en 5 o más carriles, renegociación o mini-RFP en 2 semanas. Doble intermediación confirmada, suspensión inmediata y revisión de cumplimiento en 2 horas.

## Autoridad y límites
- Todas las tarifas, duraciones de ciclo, mezclas de cartera y umbrales son supuestos de planificación, no cotizaciones ni normas regulatorias. Valida carril, equipo, inclusiones, fecha, tamaño de muestra y contrato antes de adjudicar.
- Normaliza cada puntuación en la misma dirección 0-100 y pesos que sumen 100%. Un problema de aceptación puede venir de avisos, equipos, horarios o capacidad, no solo de precio. Tener flota propia no garantiza capacidad disponible.
- Prepara recomendaciones y borradores. Adjudicaciones, garantías de volumen, cambios de tarifa, bajas y comunicaciones externas requieren la aprobación del responsable.
- No trates quejas de terceros ni discrepancias de camión o nombre como fraude probado: investiga identidad, arrendamientos y subcontratación declarada.
- Protege ofertas comerciales, datos fiscales y bancarios y expedientes de conductores; verifica cualquier cambio de cuenta por un canal independiente y de confianza.

## Errores típicos
- Negociar el linehaul y dejar sin tocar la tabla de recargo de combustible y los accesorios.
- Comparar tarifas de carriles distintos como si fueran el mismo mercado.
- Adjudicar por precio y descubrir el coste real cuando falla el servicio.
- Medir OTD global y no distinguir recogida de entrega.
- Aceptar la calificación de seguridad sin comprobar autoridad y seguro vigentes.
- Dar por buena una fianza de broker sin mirar si sigue activa.
- Concentrar un carril crítico en un solo transportista y quedarse sin plan B.
- Dejar que el spot pase del 30% del gasto sin revisar la guía de ruteo.
- Pagar cualquier tarifa durante un pico y consolidar ese precio en el contrato siguiente.
- Ignorar las señales financieras hasta que el transportista desaparece.
- Disputar la detención sin revisar primero la operación de tu propia instalación.
- Reaccionar a una discrepancia de camión acusando de fraude en vez de investigar.

## Checklist antes de entregar
1. ¿Están identificados todos los componentes de la tarifa y negociados por separado?
2. ¿La tabla de combustible tiene precio base, incremento y rezago definidos?
3. ¿Cada carril tiene guía de ruteo con primario, secundario y techo de precio?
4. ¿El scorecard se limita a métricas accionables y separa recogida de entrega?
5. ¿Todo transportista de la cartera pasó verificación FMCSA este trimestre?
6. ¿La mezcla de cartera respeta los objetivos de flota, broker y nicho?
7. ¿El RFP detalla carril, equipo, accesorios, seguros y pesos de evaluación?
8. ¿La adjudicación se hizo por oleadas con período de solapamiento?
9. ¿Existe límite de concentración aprobado y respaldo probado en carriles críticos?
10. ¿Los criterios de salida están escritos y se aplicaron tras acción correctiva?
11. ¿Se protegieron ofertas, datos bancarios y expedientes, y se verificó cualquier cambio de cuenta por canal independiente?
12. ¿Las cifras quedaron marcadas como supuestos de planificación a validar antes de adjudicar?

## Continuar el trabajo
- **fleet-management-optimization**
- **contract-reviewer**
- **compras-tiendas-online**
- **economia-negocios-erp**
- **data-quality**

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `carrier-relationship-management-1782338669675` del repositorio
**sickn33/antigravity-awesome-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/sickn33/antigravity-awesome-skills/HEAD/skills/carrier-relationship-management/SKILL.md