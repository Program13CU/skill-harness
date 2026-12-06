---
name: negocio-inmobiliario
description: "Analiza operaciones inmobiliarias antes de comprar: compraventa, alquiler residencial y turístico, local comercial, trasteros y garajes, suelo, reforma y reventa y gestión de inmuebles de terceros. Incluye el análisis numérico completo (gastos de adquisición, renta neta, rentabilidad bruta y neta, cap rate, cash-on-cash y TIR), financiación y DSCR, reformas, gestión del riesgo, fiscalidad a comprobar y salida. Úsala cuando pidan 'me conviene comprar este piso', 'qué rentabilidad neta me queda', 'cómo calculo el DSCR', 'alquiler tradicional o turístico' o 'cuánto puedo pagar por este inmueble'."
category: negocios-sectoriales
tags: ["inmobiliario", "alquiler", "hipoteca", "rentabilidad", "dscr", "reforma", "flipping", "kpi"]
---

# Negocio inmobiliario (compra, alquiler y gestión)

## Cuándo usar
- Hay que decidir si una operación concreta (piso, local, garaje) se compra o no.
- Hay que comparar alquiler tradicional con corta estancia, o calcular cuánto se puede pagar.
- Hay que valorar una reforma antes de vender, o revisar la financiación y su riesgo.
- Hay que gestionar inmuebles de terceros y fijar honorarios y responsabilidades.
- Frases que la activan: «me conviene comprar este piso», «qué rentabilidad neta me queda», «cómo calculo el DSCR», «cuánto puedo pagar por este inmueble».
- Si el encargo es un negocio con local comercial explotado (tienda, taller), empieza por **negocio-comercio-minorista** o **negocio-automocion**; para modelar la operación en una hoja de cálculo y el flujo de caja, usa **economia-negocios-erp**.

## Tipos de operación
| Operación | Capital necesario | Rentabilidad esperada | Riesgo | Dedicación |
|---|---|---|---|---|
| Compraventa (flipping) | 100 % del coste + reforma | 10-20 % sobre coste en 6-12 meses | sobrecoste de obra, tiempo de venta, mercado | alta y concentrada |
| Alquiler residencial largo plazo | 20-40 % del coste (entrada + gastos) | bruta 5-8 %; neta 3-5 % | impago, vacancia, derramas | baja, mensual |
| Alquiler turístico | 25-45 % del coste + mobiliario | bruta 7-12 %; neta 4-8 % | regulatorio, estacionalidad, desgaste | alta y diaria |
| Local comercial | 30-50 % del coste | bruta 6-10 %; neta 4-7 % | inquilino único: si se va, local vacío durante meses | baja |
| Trasteros y garajes | 100 % del coste (rara vez financiados) | bruta 8-15 %; neta 6-11 % | poca liquidez de reventa | baja |
| Suelo | 100 % del coste | depende del desarrollo; a largo plazo | urbanismo, plazos, cambios normativos | baja pero con hitos |
| Reforma y reventa (flipping) | ver compraventa | ver compraventa | obra y financiación | alta |
| Gestión de inmuebles de terceros | casi nulo (estructura y seguro) | 8-12 % de la renta cobrada | responsabilidad civil y laboral | media, recurrente |

- Los rangos de rentabilidad cambian mucho por ciudad y país: compáralos siempre con operaciones reales de la misma zona, no con promedios nacionales.

## Análisis de una operación (ejemplo completo)
Piso de 80 m², precio 180.000 €, reforma media, alquiler de larga estancia.

| Concepto | Importe |
|---|---|
| Precio de compra | 180.000 € |
| Impuestos y gastos de adquisición (10-12 %) | 19.800 € |
| Reforma (225 €/m²) | 18.000 € |
| **Coste total de la operación** | **217.800 €** |
| Renta mensual | 950 € |
| Renta anual bruta | 11.400 € |
| Comunidad (60 €/mes) | 720 € |
| IBI y tasas | 400 € |
| Seguros | 250 € |
| Mantenimiento y reparaciones | 600 € |
| Gestión (8 % de la renta) | 912 € |
| Vacancia (5 % del año) | 570 € |
| Impagos provisionados (2 %) | 228 € |
| **Gastos anuales** | **3.680 €** |
| **Renta neta anual (antes de impuestos y financiación)** | **7.720 €** |

- **Rentabilidad bruta** = 11.400 / 217.800 = **5,2 %**. **Rentabilidad neta sobre coste total** = 7.720 / 217.800 = **3,5 %**.
- **Cap rate** = renta neta anual / valor de mercado (en el ejemplo, suponiendo que el valor coincide con el coste) = 7.720 / 217.800 = **3,5 %**. Es el número que se compara con el mercado, sin financiación.
- Con hipoteca del 70 % del coste (152.460 €) a 25 años y 3,5 %: cuota ≈ 763 €/mes, 9.158 €/año.
- **DSCR** = 7.720 / 9.158 = **0,84**, muy por debajo del 1,2 mínimo: el alquiler no paga la deuda.
- **Flujo de caja anual** = 7.720 − 9.158 = **−1.438 €**. **Cash-on-cash** = −1.438 / 65.340 de entrada = **−2,2 %**.
- Conclusión de la operación: a este precio y esta renta, hay que financiar como máximo el 50 % del coste para que el DSCR llegue a 1,2. Alternativas: negociar el precio un 10-12 % a la baja, subir la renta con una mejora real, o poner más entrada.
- **TIR**: se calcula con los flujos anuales más la venta final menos la deuda pendiente, y se resuelve en hoja de cálculo. Una TIR alta con flujo de caja negativo significa que estás apostando a la revalorización, no al alquiler: dilo antes de comprar, no después.
- Repite el análisis con tres precios y tres rentas antes de decidir. Una sola columna de números es una opinión con decimales.

## Financiación y apalancamiento
- **Entrada** habitual del 20-30 % en vivienda, 30-40 % en inversión; **plazo** de 20-30 años; **LTV** del 70-80 % sobre tasación, no sobre precio.
- **Tipo fijo** frente a **variable** (índice + diferencial): compara la cuota en el escenario de tipo alto, no en el actual. Revisa suelo, techo, comisión de amortización parcial, subrogación y productos vinculados (seguros, planes de pensiones).
- **DSCR mínimo 1,2** (algunos bancos exigen 1,3) para financiar inversión: renta neta / servicio anual de la deuda. Por debajo, o más entrada o no hay operación.
- Gastos de hipoteca: tasación (250-500 €), apertura (0-1 %), notaría y registro, y seguros vinculados si los hay. Súmalos al efectivo invertido.
- **Cuándo el apalancamiento multiplica**: cuando la rentabilidad neta del inmueble supera el coste de la deuda (ejemplo: 5 % neto con deuda al 3,5 %). **Cuándo hunde**: cuando la renta neta es 3,5 % y la deuda cuesta 3,5 % más gastos, porque el flujo se vuelve negativo y dependes de la revalorización para no perder.

## Reforma y valor añadido
| Nivel | Coste por m² | Incluye |
|---|---|---|
| Básica | 150-350 €/m² | pintura, suelos, alicatados puntuales, puertas |
| Media | 350-600 €/m² | cocina y baño completos, instalación revisada |
| Alta | 600-1.200 €/m² | instalaciones nuevas, calidades superiores, eficiencia energética |

- Partidas de referencia: baño completo 4.000-8.000 €; cocina 4.000-10.000 €; suelo laminado o porcelánico 20-40 €/m²; pintura 8-15 €/m²; ventana 300-700 € por unidad; instalación eléctrica 40-70 €/m².
- **Qué sube más el valor o la renta**: cocina y baño al día, instalación eléctrica y fontanería en buen estado, luz natural y orden, y eficiencia energética (ventanas, aislamiento, aerotermia) que mejora la certificación.
- **Retorno por euro invertido**: en cocina, baño y pintura suele recuperarse 0,8-1,5 € por euro en el precio de venta o en rapidez de alquiler; en cambios estructurales, 0,5-0,8 €. Comprueba con comparables de la zona: hay reformas que solo te gustan a ti.
- Plazos: reforma media de 80 m² en 4-8 semanas. Presupuesta un 10-20 % de sobrecoste y 1-2 meses extra de carencia si la operación depende del alquiler.

## Alquiler tradicional frente a corta estancia
| Concepto | Larga estancia | Corta estancia |
|---|---|---|
| Ingresos (ejemplo sobre el mismo piso) | 950 €/mes = 11.400 €/año | 110 €/noche × 65 % ocupación ≈ 26.100 €/año |
| Costes | 8-12 % de la renta bruta | 30-45 % de los ingresos |
| Desglose de costes | gestión y comunidad | limpieza 20-40 € por estancia, gestión 15-25 %, suministros, comisión de plataforma 3-18 % |
| Ocupación | 12 meses con vacancia del 5-8 % | 55-75 % en ciudad; 40-60 % en costa, con estacionalidad |
| Carga de trabajo | baja: contrato, cobro y mantenimiento | alta: mensajes, entradas, incidencias y limpieza |
| Riesgo regulatorio | medio | alto: licencias, límites por zona y moratorias |
| Desgaste del inmueble | bajo | alto: mobiliario y rotación constante |

- En el ejemplo, la corta estancia deja unos 15.000-16.000 € netos frente a 11.400 € brutos del alquiler tradicional: gana en ingresos y pierde en tiempo, riesgo y normativa.
- Antes de decidir, comprueba en tu municipio si la vivienda puede destinarse a uso turístico y qué licencia o límite se aplica. Sin eso, el modelo no existe.

## Gestión y riesgo
- **Selección de inquilinos**: nómina o actividad demostrable, contrato de trabajo o cuentas, antigüedad, informe de solvencia si procede y avalista cuando el perfil es límite. La prisa por alquilar es la causa número uno de impago.
- **Fianza y garantías**: 1-2 mensualidades de fianza más garantía adicional según el mercado; el seguro de impago cuesta 3-6 % de la renta anual y suele merecer la pena en perfiles ajustados.
- **Impago**: entre abogado, rentas perdidas y tiempo, un desalojo puede costar 3.000-8.000 € y muchos meses. El procedimiento y los plazos cambian por país: comprueba el marco legal antes, no durante.
- **Mantenimiento preventivo**: reserva un 1 % del valor del inmueble al año. Cambiar lo que se rompe siempre cuesta más que mantenerlo.
- **Comunidad de propietarios**: revisa actas, derramas aprobadas y obras pendientes antes de comprar. Una derrama de 6.000 € se come dos años de renta neta.
- Vivienda vacía: seguro específico, revisión mensual, suministros mínimos y protección contra ocupación según la ley aplicable.

## Fiscalidad: qué comprobar con un asesor
- **En la compra**: impuesto de transmisiones o IVA según el tipo de inmueble y el país, notaría, registro y, si aplica, plusvalía municipal. Las cifras cambian por comunidad y por tipo de operación.
- **En el alquiler**: deducciones por gastos, reducciones por tipo de contrato y por perfil del inquilino, retenciones si eres no residente y obligaciones de información. Varían por país y por año.
- **IVA**: la vivienda suele estar exenta y el local comercial sujeto, con reglas de renuncia y deducción que hay que confirmar. No lo decidas por ti mismo.
- **En la venta**: tributación de la ganancia, posibles exenciones por reinversión o por vivienda habitual, y plusvalía municipal. Cambia radicalmente según tu residencia fiscal.
- Regla de trabajo: pide a un asesor una simulación por escrito antes de firmar. Nunca inventes tipos ni bases, y no uses cifras de un foro.

## Salida: cuándo y cómo vender
- **Cuándo vender**: cuando la rentabilidad neta cae por debajo del coste de la deuda, cuando no queda valor añadido pendiente, o cuando la revalorización ya ha recogido el beneficio y el alquiler no lo sostiene.
- **Valoración por comparables**: precio por m² de la zona ajustando estado, planta, orientación, exterior y servicios. Mira operaciones cerradas, no anuncios.
- **Valoración por renta**: valor = renta neta anual / cap rate de mercado. Con 7.720 € y un cap rate del 5 %, el valor es 154.400 €: por debajo de tu coste, la operación no se sostiene al vender.
- Tiempo de venta: 3-9 meses en mercado normal. Costes de venta del 3-7 % (comisión, notaría y cancelación registral). Súmalos antes de calcular el beneficio.

## KPIs de referencia
| KPI | Cálculo | Referencia |
|---|---|---|
| Rentabilidad bruta | renta anual bruta / coste total | 5-8 % según ciudad |
| Rentabilidad neta | renta neta anual / coste total | 3-5 % |
| Cap rate | renta neta anual / valor de mercado | 4-7 % residencial |
| Cash-on-cash | flujo antes de impuestos / efectivo invertido | > 0 y ≥ 6-8 % para apalancar |
| DSCR | renta neta anual / servicio anual de deuda | ≥ 1,2 |
| Vacancia | meses vacíos / 12 | 5-8 % |
| Días hasta alquilar | días de publicación a contrato firmado | < 30-45 días |
| Ratio de gastos | gastos anuales / renta bruta | 25-35 % |
| Precio por m² frente a la zona | tu precio / media de comparables cerrados | ≤ −5 % para tener margen |

## Errores típicos
- Calcular con ocupación del 100 % y sin vacancia ni impagos.
- Ignorar gastos e impuestos de adquisición y contar solo el precio de compra.
- Sobreapalancarse y descubrir el flujo negativo el primer mes de hipoteca.
- Arreglar lo que no sube la renta: gustos propios pagados como si fueran inversión.
- No revisar actas de la comunidad ni derramas aprobadas antes de comprar.
- Tomar el alquiler que piden en los portales en vez del alquiler firmado real de la zona.
- Contar la revalorización como rentabilidad corriente y no provisionar la venta.
- No provisionar mantenimiento ni sustitución de electrodomésticos y mobiliario.
- Firmar una hipoteca sin leer suelo, techo y comisiones de amortización parcial.
- Lanzar una corta estancia sin comprobar la normativa turística del municipio.
- Usar toda la caja disponible en la entrada y quedarse sin colchón para imprevistos.
- Gestionar inmuebles de terceros sin contrato claro de responsabilidades y seguro.

## Checklist antes de entregar
1. ¿Está calculado el coste total con impuestos, gastos y reforma, no solo el precio de compra?
2. ¿Están todos los gastos anuales listados: comunidad, IBI, seguros, mantenimiento, gestión, vacancia e impagos?
3. ¿Se ha calculado la rentabilidad bruta, la neta, el cap rate y el cash-on-cash?
4. ¿El DSCR supera 1,2 con la financiación planteada?
5. ¿Se ha probado la operación con tres precios o rentas distintas antes de decidir?
6. ¿Está cuantificado el coste de la reforma por partidas y su retorno esperado?
7. ¿Se ha comparado alquiler tradicional y corta estancia con costes y carga de trabajo?
8. ¿Está comprobada la normativa de alquiler turístico en el municipio?
9. ¿Se han revisado actas, derramas y estado del edificio antes de firmar?
10. ¿Hay procedimiento de selección de inquilinos, fianza y garantía definido?
11. ¿Un asesor ha confirmado por escrito impuestos, deducciones y obligaciones de información?
12. ¿Está previsto el escenario de salida con costes de venta y tiempo de mercado?

## Continuar el trabajo
- negocio-comercio-minorista
- economia-negocios-erp
- construir-erp
- crm-client-lifecycle
- automatizacion-procesos
- negocio-ecommerce
