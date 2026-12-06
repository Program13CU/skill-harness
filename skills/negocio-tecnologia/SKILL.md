---
name: negocio-tecnologia
description: "Monta y hace rentable un negocio de tecnología (software a medida, servicios TI, SaaS, licencias, implantación): coste de servir y margen bruto, precios por usuario o por uso, métricas de suscripción (MRR, churn, CAC, payback, LTV), proyectos a medida, SLA y operación. Úsala cuando digas 'quiero montar una empresa de software', 'cuánto debo cobrar por mi SaaS', 'mi churn es alto', 'cuánto puedo gastar en captar un cliente', 'mis proyectos siempre se desbordan', 'qué SLA ofrezco' o 'cómo calculo el coste por usuario'."
category: negocios-sectoriales
tags: ["saas", "software a medida", "servicios ti", "mrr", "churn", "cac", "sla", "margen bruto"]
---

# Negocio de tecnología (software, servicios TI y SaaS)

Hay dos negocios distintos bajo la misma palabra: vender horas (servicios) y vender acceso
(producto). Cada uno tiene su economía, y mezclarlos sin control destruye el margen.

## Cuándo usar
- Estás decidiendo entre agencia de desarrollo, servicios gestionados o producto SaaS.
- Tienes suscripciones y no sabes si el margen bruto aguanta el crecimiento.
- El churn sube y la captación no compensa lo que se va.
- Los proyectos a medida se desbordan en horas y en plazo.
- Necesitas definir SLA, soporte y precio de mantenimiento sin regalar trabajo.
- Si el cliente es una consultora o despacho y el problema es tarifas y pipeline, mira
  negocio-servicios-profesionales. Si el software es para gestión interna, mira construir-erp.

## Formatos y qué exige cada uno
| Formato | Capital inicial | Margen bruto | Escalabilidad | Riesgo |
|---|---|---|---|---|
| Servicios a medida por proyecto | 3.000-15.000 € | 40-60 % | Media | Alcance y estimación |
| Mantenimiento y soporte | 2.000-10.000 € | 50-70 % | Alta (recurrente) | Carga oculta de incidencias |
| SaaS (suscripción) | 30.000-300.000 € | 70-85 % | Muy alta | Producto y captación |
| Producto de licencia | 20.000-150.000 € | 80-90 % | Alta | Piratería, versiones, soporte |
| Integración e implantación | 5.000-25.000 € | 45-65 % | Media | Dependencia del cliente |
| Agencia de desarrollo | 10.000-60.000 € | 35-55 % | Media | Rotación de equipo |
| Reventa de servicios en la nube | 1.000-10.000 € | 10-30 % | Alta | Márgenes finos y dependencia |
- Los servicios dan caja desde el primer mes; el producto da margen más adelante pero
  necesita financiación para llegar.
- Lo sano es financiar el producto con servicios **acotados** y con clientes que no exijan
  funcionalidades a medida.

## Coste de servir: el número que decide si el SaaS vive
- Coste de servir por cliente y mes = infraestructura + almacenamiento + APIs de terceros +
  soporte + correo y servicios auxiliares.
- **Margen bruto SaaS = (ingresos − coste de servir) ÷ ingresos**. Referencia sana: más del
  70-80 %. Por debajo del 60 % tienes un negocio de servicios disfrazado de producto.
- Coste por usuario activo: divide el coste mensual total entre usuarios activos. Si crece con cada cliente nuevo sin bajar con escala, el problema es de arquitectura, no de precio.
- Vigila los costes que escalan con el uso: consultas a APIs de terceros, envío de correo, almacenamiento de archivos, cómputo de informes y procesamiento de datos.
- Soporte: mide minutos de soporte por cliente y mes. Un cliente que consume más de 2 horas al mes no cabe en un plan barato: muévelo de plan o deja de venderlo.

| Partida | Cómo se mide | Señal de alarma |
|---|---|---|
| Infraestructura | coste mensual ÷ clientes | Sube más rápido que los ingresos |
| Almacenamiento | GB por cliente | Sin límites ni política de retención |
| APIs de terceros | coste por llamada o por usuario | Un cliente concentra el consumo |
| Correo transaccional | envíos por mes | Envíos masivos sin control |
| Soporte | horas por cliente y mes | Planes baratos con soporte intensivo |

## Precios: cómo y cuándo
| Modelo | Cuándo usarlo | Riesgo |
|---|---|---|
| Por usuario | El valor crece con las personas que lo usan | El cliente comparte cuentas o limita usuarios |
| Por uso | El coste de servir es variable (informes, envíos, cómputo) | Facturas imprevisibles que asustan |
| Por módulo | Producto con bloques independientes | Fragmentación y comparación precio a precio |
| Por valor | El ahorro o ingreso generado es medible | Difícil de sostener y de justificar |
- **Anclaje**: publica siempre un plan superior antes del que quieres vender; el del medio es
  el que más se contrata.
- Tramos con nombre y límite claro de lo incluido; evita tablas de features ilegibles.
- Descuento anual: 2 meses gratis (≈17 %) es el estándar; a cambio cobras por adelantado y
  mejoras caja.
- Prueba gratuita: su coste real es infraestructura, soporte y tiempo de venta de quien no
  convierte. Mide conversión de prueba a pago; si es menor del 10-15 %, la prueba es un
  centro de coste.
- Subidas de precio a clientes existentes: avisa con 30-90 días, mantén a los antiguos en su
  plan durante un periodo y ofrece mejora de plan en lugar de recorte de servicio.

## Métricas de suscripción
- **MRR** = suma de cuotas mensuales recurrentes; **ARR** = MRR × 12.
- **Churn de clientes** = clientes perdidos ÷ clientes al inicio del mes. En pequeña empresa,
  sano por debajo del **2 % mensual**; el 5 % anual de bajas por mes hace inviable crecer.
- **Churn de ingresos** = MRR perdido ÷ MRR inicial. Suele ser peor que el de clientes si se van los que más pagan.
- **Expansión** = MRR añadido por ampliaciones de plan o usuarios en clientes existentes.
- **Retención neta de ingresos** = (MRR inicial + expansión − bajas − contracción) ÷ MRR inicial. Por encima del 100 % creces sin captar.
- **CAC** = coste total de venta y marketing ÷ clientes nuevos.
- **Payback del CAC** = CAC ÷ margen bruto mensual por cliente. Objetivo: menos de 12-18 meses.
- **LTV** = margen bruto mensual por cliente ÷ churn mensual. Busca LTV/CAC mayor de 3.

Ejemplo: plan de 99 €/mes, coste de servir 20 € → margen bruto 79 €. CAC 900 € → payback =
900 ÷ 79 = 11,4 meses. Con churn del 2 %, LTV = 79 ÷ 0,02 = 3.950 € y LTV/CAC = 4,4. Si el
churn sube al 4 %, el LTV cae a 1.975 € y el ratio baja de 3: mismo producto, negocio distinto.

## Proyectos a medida: por qué se desbordan
- Estima por bloques de trabajo con horas y multiplica por 1,3-1,5 de contingencia. La
  estimación optimista es la causa número uno de proyectos sin margen.
- **Cobra el descubrimiento y el análisis funcional** (5-15 % del proyecto). Sin alcance
  cerrado por escrito, cualquier cambio es gratis.
- Gestión de cambios: cada petición nueva entra por escrito con impacto en horas, plazo y
  precio, y se aprueba antes de ejecutar.
- Separa del proyecto el **soporte posterior** y véndelo como contrato aparte con horas
  incluidas y tarifa por hora extra.
- SLA con tiempos de respuesta definidos, no de resolución: crítico 1-2 h, alto 4-8 h,
  normal 1-2 días laborables, en horario pactado. Todo lo demás se factura.
- Factura por hitos: 30-40 % al inicio, pagos por entrega funcional y 10-20 % al cierre.

## Equipo y capacidad
| Perfil | Coste anual orientativo (empleado) | Nota |
|---|---|---|
| Desarrollador junior | 28.000-40.000 € | Necesita supervisión, no es directamente facturable |
| Desarrollador senior | 45.000-75.000 € | El que sostiene la calidad y el producto |
| Diseño o producto | 40.000-65.000 € | Crítico si vendes producto propio |
| Soporte o servicio al cliente | 24.000-38.000 € | Escala con clientes, no con ingresos |
| Venta técnica | 35.000-60.000 € + variable | Imprescindible para vender a empresas |
- Capacidad mensual = personas × horas disponibles × factor de eficiencia real (0,7-0,8).
  Nunca prometas el 100 % de las horas: reuniones, incidencias y vacaciones existen.
- Subcontrata picos, no el núcleo: si subcontratas el producto, no tienes producto.
- Añade un 20-30 % de horas de mantenimiento interno y deuda técnica a la planificación.

## Operación y continuidad
- Entornos separados (desarrollo, pruebas, producción) y despliegue repetible; si desplegar
  da miedo, el problema es el proceso y no el equipo.
- Copias de seguridad automáticas con **restauración probada** al menos cada trimestre.
- Monitorización de disponibilidad, errores y rendimiento con alertas a alguien de guardia.
- Registro de incidencias y postmortem sin culpables: causa raíz, impacto y acción correctiva.
- Seguridad básica: actualizaciones al día, autenticación fuerte, mínimo privilegio, secretos
  fuera del código y registro de accesos.
- Protección de datos de clientes por contrato: dónde se alojan, quién accede, cuánto se
  conservan y qué pasa al terminar la relación. Prepara la **salida del cliente**: exportación
  de datos en formato utilizable y borrado verificable.

## KPIs
- MRR, ARR y crecimiento mensual.
- Churn de clientes y de ingresos; retención neta.
- Margen bruto por cliente y por plan.
- CAC, payback del CAC y LTV/CAC.
- Ocupación del equipo y porcentaje de horas facturables.
- Ingreso recurrente frente a ingreso por proyecto.
- Incidencias por cliente y mes, y tiempo medio de primera respuesta.

## Errores típicos
1. Vender funcionalidades a medida como si fueran producto: cada excepción encarece el mantenimiento.
2. Regalar soporte ilimitado y descubrir el coste dos años después.
3. Escalar ventas con margen negativo: crecer acelera la pérdida de caja.
4. No documentar la salida del cliente y quedarse cautivo de su base de datos.
5. Estimar proyectos sin contingencia ni gestión de cambios por escrito.
6. Cobrar la suscripción por usuario cuando el coste real lo marca el uso.
7. Medir solo nuevos clientes y no el churn: el cubo pierde agua por abajo.
8. Lanzar un plan barato con soporte intensivo que consume todo el margen.
9. Aceptar el primer precio del cliente enterprise sin calcular el coste de servir.
10. Depender de una sola API de terceros sin plan alternativo ni control de coste.
11. Mezclar la caja de los servicios con la inversión del producto sin separar cuentas.
12. No probar nunca la restauración de copias ni tener a nadie de guardia.

## Checklist antes de entregar
1. ¿Sé el margen bruto real por cliente y por plan?
2. ¿El coste de servir por usuario activo sube o baja al escalar?
3. ¿El modelo de precio (usuario, uso, módulo, valor) encaja con la estructura de coste?
4. ¿Tengo medidos churn de clientes, churn de ingresos y expansión?
5. ¿El payback del CAC está por debajo de 12-18 meses y el LTV/CAC por encima de 3?
6. ¿La prueba gratuita tiene conversión medida y coste conocido?
7. ¿Todo proyecto a medida tiene alcance cerrado, contingencia y control de cambios?
8. ¿El soporte posterior se factura aparte con horas incluidas?
9. ¿El SLA define tiempos de respuesta y qué queda fuera de horario?
10. ¿La capacidad mensual planificada usa un factor de eficiencia realista?
11. ¿Hay copias con restauración probada, monitorización y guardia?
12. ¿Existe procedimiento de salida con exportación de datos del cliente?

## Continuar el trabajo
- desarrollo-web-moderno
- seguridad-apis
- integracion-apis
- devsecops
- bases-de-datos
- negocio-servicios-profesionales
