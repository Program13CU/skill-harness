---
name: inventory-demand-planning
description: "Planifica demanda e inventario en retail multi-ubicación: elección del método de previsión por patrón de demanda, segmentación ABC/XYZ, cálculo de stock de seguridad y punto de pedido, estimación de lift promocional y del valle posterior, y calendario de rebajas y transición de temporada. Úsala con 'previsa la demanda de estos SKU', 'cuánto stock de seguridad necesito', 'planifica la promo de tres semanas' o 'qué hago con los lentos de temporada'."
category: negocios-sectoriales
tags: ["prevision-demanda", "inventario", "retail", "stock-seguridad", "promociones", "abc-xyz", "reposicion", "kpi"]
---

# Planificación de demanda e inventario

Previsión de demanda, stock de seguridad, reposición, promociones y transición de temporada para retail con varias ubicaciones.

## Cuándo usar
- Generar o revisar previsiones de SKU existentes o nuevos.
- Fijar stock de seguridad a partir de variabilidad y nivel de servicio.
- Planificar reposición de temporada, promoción o lanzamiento.
- Evaluar exactitud de la previsión y ajustar modelos o overrides.
- Decidir compras con restricciones de MOQ o cambios de plazo de proveedor.
- Decidir rebajas y retirada de productos lentos.

Si el encargo es solo contabilidad de existencias o un ERP, no es esta skill.

## Contexto y flujo de planificación
El puesto vive entre merchandising (qué se vende y a qué precio), cadena de suministro (capacidad y transporte) y finanzas (presupuesto de inventario y GMROI). El objetivo es traducir intención comercial en pedidos ejecutables minimizando roturas y exceso.

- Escala habitual: 40-200 tiendas, 300-800 SKU activos, con centros de distribución regionales.
- Sistemas: suite de planificación (Blue Yonder, Oracle Demantra, Kinaxis), ERP (SAP, Oracle), WMS para el inventario del CD, datos POS por tienda y portales de proveedor.
- El override manual del planificador se audita: cada desvío debe quedar justificado.

Ciclo de planificación:
1. Reúne señales de demanda (venta POS, pedidos, envíos) y limpia atípicos.
2. Elige el método de previsión por SKU según su clasificación ABC/XYZ y su patrón.
3. Aplica lift promocional, canibalización y factores causales externos.
4. Calcula stock de seguridad con variabilidad de demanda y de plazo, y fill rate objetivo.
5. Genera pedidos sugeridos, redondea por MOQ/EOQ y mándalos a revisión.
6. Vigila exactitud (WMAPE, sesgo) y reajusta en el ciclo siguiente.

## Selección del método y métricas de exactitud
| Patrón de demanda | Método principal | Alternativa | Disparador de revisión |
|---|---|---|---|
| Estable, alto volumen, sin estacionalidad | Media móvil ponderada 4-8 semanas | Suavizado exponencial simple | WMAPE > 25% durante 4 semanas seguidas |
| Con tendencia | Holt (doble exponencial) | Regresión sobre 26 semanas | Señal de seguimiento fuera de +-4 |
| Estacional repetitiva | Holt-Winters (multiplicativo si crece, aditivo si es estable) | STL + suavizado sobre el residuo | Correlación temporada a temporada < 0.7 |
| Intermitente (>30% de períodos en cero) | Croston o SBA | Simulación bootstrap sobre intervalos | Intervalo medio entre demandas cambia >30% |
| Impulsada por promoción | Regresión causal (base + capa de lift) | Lift de artículo análogo + base | Real posterior a la promo se desvía >40% |
| Producto nuevo (0-12 semanas) | Perfil de análogos con curva de ciclo de vida | Media de categoría que converge a lo real | El WMAPE propio baja del de los análogos |
| Dirigida por eventos (clima, actos) | Regresión con regresores externos | Override manual documentado | Correlación regresor-demanda < 0.6 o error >30% en 2 eventos comparables |

- Suavizado simple: alfa 0.1-0.3. Alfa > 0.3 persigue ruido; alfa < 0.1 reacciona tarde a un cambio de régimen. Optimiza sobre datos de retención, nunca sobre los de ajuste.
- Las medias móviles se atrasan media ventana: no las uses en artículos estacionales.
- El sesgo de sobreajuste es el mayor riesgo en modelos causales con historial de promoción escaso: regulariza con Lasso o Ridge y valida fuera de tiempo, no fuera de muestra.
- El aprendizaje automático se justifica con 1.000+ SKU y 2+ años de historia semanal, con regresores externos y equipo de ML. LightGBM o XGBoost mejoran 10-20% el WAPE en artículos promocionados e intermitentes, pero exigen reentrenamiento trimestral como mínimo.

Mide la exactitud del resultado con estas cuatro referencias:
- **MAPE**: se rompe con volúmenes bajos (división por valores casi nulos). Úsalo solo en artículos de 50+ unidades por semana.
- **WMAPE**: suma de errores absolutos entre suma de reales. Es la métrica que mira finanzas porque refleja dinero.
- **Sesgo**: error medio con signo. Positivo significa previsión alta (riesgo de exceso); negativo, baja (riesgo de rotura). Sano por debajo de +-5%; por encima de +-10% hay un problema estructural, no ruido.
- **Señal de seguimiento**: error acumulado entre MAD. Al superar +-4 el modelo se ha desviado y hay que reparametrizar o cambiar de método.

## Stock de seguridad y reposición
La fórmula de manual es `SS = Z × sigma_d × raiz(LT + RP)`, donde Z es el nivel de servicio, `sigma_d` la desviación de la demanda por período, LT el plazo y RP el período de revisión. Solo vale para demanda normal y estacionaria.

`SS = Z × raiz(LT_medio × sigma_d^2 + d_medio^2 × sigma_LT^2)` añade la variabilidad del plazo. Un proveedor con coeficiente de variación de plazo > 0.3 exige un stock 40-60% mayor de lo que sugiere la fórmula que solo mira demanda.

| Segmento | Nivel de servicio | Z | Motivo |
|---|---|---|---|
| AX (alto valor, predecible) | 97,5% | 1,96 | El valor justifica la inversión y la baja variabilidad contiene el stock |
| AY | 95% | 1,65 | Objetivo estándar |
| AZ (alto valor, errático) | 92-95% | 1,41-1,65 | Un nivel alto sería carísimo; compensa con capacidad de expeditar |
| BX/BY | 95% | 1,65 | Objetivo estándar |
| BZ | 90% | 1,28 | Se acepta algo de rotura en gama media errática |
| CX/CY | 90-92% | 1,28-1,41 | El bajo valor no justifica más inversión |
| CZ | 85% | 1,04 | Candidato a retirada, inversión mínima |

- Pasar de 95% (Z=1,65) a 99% (Z=2,33) casi duplica el stock: cuantifica el coste antes de comprometerlo.
- Demanda irregular: usa Croston (intervalo y tamaño por separado) y calcula el stock con una distribución bootstrap, no con una fórmula analítica.
- Producto nuevo: perfila 3-5 análogos en la misma etapa del ciclo y usa su variabilidad como proxy, con un colchón de 20-30% las primeras 8 semanas que se reduce conforme llega historia propia.

Reglas de reposición:
- Posición de inventario: `IP = disponible + pedido en curso - pedidos pendientes - comprometido`. Nunca repongas solo con el disponible: duplicarás pedidos en tránsito.
- Min/Max: Min = demanda media durante el plazo + stock de seguridad; Max = Min + EOQ. Adecuado para demanda estable, pero no se adapta solo.
- Punto de pedido: ROP = demanda media durante el plazo + stock de seguridad. `EOQ = raiz(2DS/H)`, con D demanda anual, S coste de pedido y H coste de mantener una unidad un año. Redondea a cajas, capas o palés del proveedor: un EOQ de 847 unidades no sirve si el proveedor sirve en cajas de 24.
- Revisión periódica (R,S): revisa cada R períodos y pide hasta S = demanda media durante (R + LT) + stock de seguridad de ese período combinado. Encaja cuando se consolidan pedidos en días fijos.
- Frecuencias por tramo de proveedor: A (top 10 por gasto) semanal, B (siguientes 20) bisemanal, C (resto) mensual.

## Planificación promocional
- Separa el volumen promocional del historial antes de ajustar la base; el lift se aplica como capa multiplicativa en las semanas de promo.
- Lift típico: 15-40% solo con reducción temporal de precio, 80-200% con precio + expositor + folleto, 300-500% o más en eventos gancho.
- Canibalización: 10-30% del volumen elevado en sustitutos cercanos. Ignórala entre categorías salvo que la promo mueva la composición de la cesta.
- Valle posterior: 1-3 semanas por debajo de la base, con magnitud del 30-50% del lift incremental concentrada en la primera semana. Por defecto modela el 40% del lift incremental repartido 60/30/10 en las tres semanas siguientes.
- Compra adelantada: un 30% de descuento en un producto de despensa con 12 meses de caducidad genera 2-4 semanas de valle; un 15% en perecedero, casi ninguno.
- Sin datos propios del SKU, usa lift de análogos ajustado por precio y marca; si la categoría es nueva, media de categoría rebajada un 20% con colchón extra.
- Pondera las tres promociones más recientes con 50/30/20 cuando exista historial propio.

## Segmentación ABC/XYZ
- **ABC por valor**: A = 20% de SKU que aportan 80% de margen; B = siguiente 30% que aporta 15%; C = 50% restante que aporta 5%. Clasifica por margen, no por ingresos, para no sobreinvertir en artículos de mucho volumen y poco margen.
- **XYZ por previsibilidad**: X con CV < 0.5, Y entre 0.5 y 1.0, Z > 1.0. Calcula sobre demanda desestacionalizada y sin promoción para no castigar lo que sí es predecible dentro de su patrón.
- **Matriz de política**: AX reposición automática con stock ajustado; AZ revisión humana cada ciclo; CX reposición automática con períodos amplios; CZ candidato a retirada o fabricación bajo pedido.

## Temporada, rebajas y retirada
- La compra de temporada se compromete 12-20 semanas antes: 60-70% del volumen esperado en la compra inicial y 30-40% reservado para reposición según la venta temprana.
- Empieza a rebajar cuando la venta acumulada cae por debajo del 60% del plan en la mitad de la temporada. Rebajas tempranas y suaves (20-30%) recuperan más margen que tardías y profundas (50-70%): cada semana de retraso cuesta 3-5 puntos de margen sobre lo que queda.
- Fija una fecha límite de liquidación 2-3 semanas antes de que llegue la temporada siguiente; lo que quede pasa a outlet, liquidación o donación.

| Venta acumulada a mitad de temporada | Acción | Margen esperado |
|---|---|---|
| >= 80% del plan | Mantén precio; repón con cautela si quedan menos de 3 semanas de cobertura | Margen completo |
| 60-79% | Rebaja del 20-25%; no repongas | 70-80% del margen original |
| 40-59% | Rebaja del 30-40% de inmediato; cancela pedidos abiertos | 50-65% |
| < 40% | Rebaja del 50% o más; explora liquidación y marca el error de compra | 30-45% |

- Retirada de lentos, evaluación trimestral. Marca para descontinuar cuando se cumplan **todas**: más de 26 semanas de cobertura al ritmo actual, velocidad de las últimas 13 semanas por debajo del 50% de las 13 primeras, ninguna promoción prevista en 8 semanas, sin obligación contractual y con sustituto disponible.
- Si se marca, rebaja del 30% durante 4 semanas; si no se mueve, 50% o liquidación, con fecha de salida 8 semanas después de la primera rebaja.

## Casos límite
- **Lanzamiento sin historia**: perfilado de análogos por precio, categoría, marca y público; compra inicial conservadora (60% de la previsión por análogos) y reposición automática semanal.
- **Pico viral**: subidas del 500-2.000% sin aviso. No persigas: cuando reaccione la cadena (4-8 semanas de plazo) el pico ya pasó. Captura lo que puedas del inventario actual, reparte asignación por ubicación y revisa la base solo si la demanda se mantiene 4+ semanas.
- **Plazo del proveedor que se duplica**: recalcula el stock ya; pide el delta por urgencia, negocia envíos parciales y busca un segundo proveedor. Avisa a merchandising de la caída temporal de servicio.
- **Inventario fantasma**: el WMS dice 200 y el conteo físico da 40. Sospecha cuando el nivel de servicio cae con existencias "suficientes" y haz conteo cíclico en todo SKU con rotura que el sistema decía imposible.
- **Conflicto de MOQ**: si el EOQ dice 150 y el proveedor exige 500, consolida con otros artículos del mismo proveedor, negocia el mínimo o acepta el exceso si el coste de mantener es menor que cambiar de proveedor.
- **Fiestas móviles**: compara por "semanas respecto a la fiesta", no por semana natural; un desplazamiento de tres semanas arruina la comparación interanual.

## Indicadores y escalado
| Indicador | Objetivo | Señal roja |
|---|---|---|
| WMAPE | < 25% | > 35% |
| Sesgo de previsión | +-5% | > +-10% durante 4+ semanas |
| Disponibilidad de artículos A | > 97% | < 94% |
| Disponibilidad global | > 95% | < 92% |
| Semanas de cobertura agregadas | 4-8 | > 12 o < 3 |
| Exceso (>26 semanas) | < 5% de SKU | > 10% |
| Stock muerto (sin venta 13+ semanas) | < 2% de SKU | > 5% |
| Fill rate de pedidos del proveedor | > 95% | < 90% |
| Exactitud de previsión promocional | < 35% | > 50% |

Escalado: rotura proyectada de un artículo A en 7 días avisa en 4 horas; subida de plazo > 25% confirmada por el proveedor, en 1 día laborable; desvío promocional > 40%, en 1 semana; exceso > 26 semanas en A o B, recomendación de rebaja en 1 semana; sesgo > +-10% durante 4 semanas, revisión de modelo en 2 semanas.

## Errores típicos
- Reponer por existencias disponibles y olvidar los pedidos en tránsito.
- Usar medias móviles en artículos estacionales y llegar tarde al cambio de tendencia.
- Medir exactitud con MAPE en artículos de bajo volumen.
- Mirar solo el error absoluto y no el sesgo, que avisa antes del exceso crónico.
- Pasar a 99% de servicio sin cuantificar el coste de inventario.
- Calcular stock de seguridad con demanda normal en artículos intermitentes.
- Ignorar el valle posterior a la promoción y acumular exceso.
- Aplicar canibalización entre categorías donde no existe.
- Negociar el precio de compra y no el envase, el MOQ ni la frecuencia de entrega.
- Rebajar tarde y fuerte en vez de pronto y suave.
- Dejar que un lento ocupe lineal y capital durante temporadas enteras.
- Comparar fiestas móviles por semana natural.

## Checklist antes de entregar
1. ¿Cada SKU tiene método asignado según su patrón y su clase ABC/XYZ?
2. ¿La previsión separa base, promoción y valle posterior?
3. ¿Los atípicos se limpiaron o se documentó por qué se mantienen?
4. ¿El stock de seguridad incluye variabilidad de plazo cuando el proveedor es irregular?
5. ¿El nivel de servicio elegido está justificado por segmento y su coste cuantificado?
6. ¿La reposición usa la posición de inventario completa, no solo el disponible?
7. ¿Los pedidos están redondeados a cajas, capas o palés del proveedor?
8. ¿Los artículos sin historia usan análogos documentados y colchón temporal?
9. ¿Están definidos los umbrales de rebaja y la fecha límite de temporada?
10. ¿Los lentos cumplen los cinco criterios de retirada antes de marcarlos?
11. ¿Los indicadores y disparadores de escalado están acordados con merchandising y finanzas?

## Continuar el trabajo
- **data-quality**
- **dashboard-builder**
- **economia-negocios-erp**
- **construir-erp**
- **crm-client-lifecycle**

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `inventory-demand-planning-1783634555357` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/inventory-demand-planning/SKILL.md