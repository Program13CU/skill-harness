---
name: fixed-income-municipal
description: "Analiza bonos municipales, incluidas las calculadoras de rentabilidad equivalente fiscal (TEY), la evaluación de bonos de obligación general (GO) frente a bonos de ingresos y el análisis del crédito municipal. Úsala cuando el usuario pregunte por bonos municipales, rentas exentas de impuestos, rentabilidad equivalente fiscal, bonos AMT, bonos rescatables, rentabilidad peor (yield-to-worst) en munis o calidad crediticia municipal. Actívala también cuando el usuario mencione 'muni bonds', 'tax-free bonds', 'state tax exemption', 'general obligation', 'revenue bonds', 'Build America Bonds', 'muni yield ratio', 'de minimis rule', o pregunte si los munis tienen sentido para su tramo fiscal."
---

# Renta fija — Municipal

## Conceptos clave

### Bonos de obligación general (GO)
Respaldados por la plena fe, el crédito y la capacidad impositiva del municipio emisor. El emisor se compromete a usar cualquier fuente de ingresos disponible (impuesto sobre bienes inmuebles, impuesto sobre la renta, impuesto sobre ventas) para reembolsar a los tenedores de bonos. Los bonos GO suelen requerir aprobación de los votantes y se consideran más seguros gracias al amplio compromiso impositivo.

### Bonos de ingresos
Respaldados únicamente por los ingresos generados por un proyecto o una fuente concreta: autopistas de peaje (cobro de peajes), sistemas de agua y alcantarillado (tarifas de servicios públicos), hospitales (ingresos de pacientes), aeropuertos (tasas de aterrizaje, alquileres de terminales). Los bonos de ingresos suelen ofrecer rentabilidades más altas que los bonos GO de vencimiento y calidad crediticia comparables, debido al compromiso de ingresos más estrecho.

### Rentabilidad equivalente fiscal (TEY)
El cálculo central para comparar bonos municipales con alternativas sujetas a impuestos:

Solo federal: TEY = Rentabilidad del muni / (1 - tasa_marginal_federal)

Federal + estatal (para munis del propio estado): TEY = Rentabilidad del muni / (1 - tasa_federal - tasa_estatal × (1 - tasa_federal))

Esto convierte una rentabilidad exenta de impuestos en la rentabilidad antes de impuestos que tendría que ofrecer un bono sujeto a impuestos para igualar el ingreso después de impuestos del muni.

Nota: el término tasa_estatal × (1 - tasa_federal) supone que el impuesto estatal sobre la renta es totalmente deducible frente al impuesto federal. Para contribuyentes que están en el límite de deducción SALT o por encima de él (o que toman la deducción estándar), el impuesto estatal no aporta ninguna deducción federal incremental, y la fórmula se simplifica a TEY = Rentabilidad del muni / (1 - tasa_federal - tasa_estatal); la fórmula combinada anterior subestima la ventaja del muni del propio estado para quienes detallan gastos con el límite aplicado y exagera la precisión de la comparación en general. Comprueba la situación real del cliente frente a SALT antes de elegir la fórmula.

### Impuesto mínimo alternativo (AMT)
Ciertos bonos de actividad privada generan intereses sujetos al AMT. Para los contribuyentes sujetos al AMT, la ventaja fiscal de estos bonos se reduce. Los bonos sujetos a AMT suelen cotizar con rentabilidades ligeramente superiores como compensación. Los munis no sujetos a AMT (bonos con fines gubernamentales) no se ven afectados.

### Análisis del crédito municipal
**Bonos GO:** evalúa la diversidad y las tendencias de la base imponible, los ratios de carga de deuda (deuda per cápita, deuda/valor tasado), el saldo de fondos como % de los gastos, la base económica (población, empleo) y las obligaciones de pensiones/OPEB.

**Bonos de ingresos:** evalúa el ratio de cobertura del servicio de la deuda (DSCR = ingresos netos / servicio anual de la deuda), los pactos de tarifas (rate covenants), los test de bonos adicionales, el análisis de la demanda y la adecuación del fondo de reserva.

### Regla fiscal de minimis
Los bonos con descuento adquiridos por debajo de un umbral (típicamente el nominal menos 0,25 % por año hasta el vencimiento) pueden perder la condición de exentos de impuestos sobre la parte de descuento: la ganancia tributa como renta ordinaria en lugar de quedar exenta. Esto afecta al cálculo de la rentabilidad después de impuestos de los munis con descuento.

### Ratios de rentabilidad de los munis
Rentabilidad del muni / rentabilidad del Treasury. Históricamente, este ratio promedia aproximadamente el 80 % para los munis con calificación AAA. Ratios por encima del 80-85 % sugieren que los munis están baratos en relación con los Treasuries; por debajo del 70 % sugiere que están caros. El ratio varía con la oferta y la demanda, las expectativas sobre la política fiscal y las condiciones crediticias.

### Build America Bonds (BABs)
Bonos municipales sujetos a impuestos creados con el estímulo de 2009. El gobierno federal subvenciona el 35 % del coste de los intereses. Caducaron para nuevas emisiones después de 2010, pero los BABs todavía en circulación siguen cotizando. Permitieron a los emisores acceder al mercado de bonos sujetos a impuestos, más amplio.

### Bonos prerrefinanciados/en escrow
Cuando un emisor refinancia por anticipado un bono rescatable, deposita Treasuries de EE. UU. en escrow por un importe suficiente para pagar los cupones restantes y el precio de rescate. Estos bonos liberados de deuda (defeased) son efectivamente de calidad AAA y cotizan con diferenciales muy ajustados.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| TEY (solo federal) | Rentabilidad del muni / (1 - tasa_federal) | Comparar un muni con un bono sujeto a impuestos |
| TEY (federal + estatal) | Rentabilidad del muni / (1 - tasa_fed - tasa_estatal × (1 - tasa_fed)) | Comparación de un muni del propio estado |
| DSCR | Ingresos netos / servicio anual de la deuda | Calidad crediticia de un bono de ingresos |
| Umbral de minimis | Nominal - 0,25 % × años hasta el vencimiento | Tratamiento fiscal de los munis con descuento |
| Ratio de rentabilidad del muni | Rentabilidad del muni / rentabilidad del Treasury | Evaluación del valor relativo |

## Ejemplos resueltos

### Ejemplo 1: Rentabilidad equivalente fiscal con impuesto federal y estatal
**Datos:** Rentabilidad del muni = 3,5 %, tasa marginal federal = 37 %, tasa marginal estatal = 5 %
**Calcula:** La rentabilidad equivalente fiscal para un bono del propio estado
**Solución:**
TEY = 3,5 % / (1 - 0,37 - 0,05 × (1 - 0,37))
TEY = 3,5 % / (1 - 0,37 - 0,05 × 0,63)
TEY = 3,5 % / (1 - 0,37 - 0,0315)
TEY = 3,5 % / 0,5985
TEY = 5,85 %

Un bono sujeto a impuestos tendría que rendir un 5,85 % para igualar el ingreso después de impuestos de este muni del 3,5 % para este contribuyente. El beneficio del impuesto estatal añade aproximadamente 29 pb de valor en comparación con la TEY solo federal del 5,56 %.

### Ejemplo 2: Comparación entre bono GO y bono de ingresos
**Datos:** Mismo emisor, mismo vencimiento (10 años). El bono GO rinde un 3,2 %; el bono de ingresos (agua/alcantarillado) rinde un 3,6 %. DSCR del bono de ingresos = 1,8x.
**Calcula:** ¿Qué bono ofrece mejor valor?
**Solución:**
El bono de ingresos rinde 40 pb más que el bono GO. El DSCR de 1,8x está muy por encima del mínimo típico de 1,25x para grado de inversión, lo que indica una cobertura sólida. Agua y alcantarillado es un servicio esencial con demanda estable. Los 40 pb de rentabilidad adicional compensan el compromiso de ingresos más estrecho, pero el sólido ratio de cobertura sugiere que el riesgo de crédito es moderado. Para los inversores cómodos con las estructuras de bonos de ingresos, los 40 pb adicionales pueden representar un buen valor relativo.

## Errores frecuentes
- Olvidar los beneficios del impuesto estatal para los bonos del propio estado: la TEY combinada federal+estatal puede ser notablemente superior a la solo federal
- Implicaciones del AMT para inversores de renta alta: los intereses de los bonos de actividad privada pueden generar una obligación por AMT
- La regla de minimis en los munis con descuento: las ganancias de los munis con descuento profundo pueden tributar como renta ordinaria
- Confundir las cláusulas de rescate: muchos munis son rescatables a la par después de 10 años; comprueba siempre la rentabilidad peor (yield-to-worst)

## Referencias cruzadas
- **Valor del dinero en el tiempo** (plugin core): fundamentos de valor actual y descuento
- **fixed-income-sovereign** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): contexto de la curva de rendimientos y conceptos de duración
- **Renta fija corporativa** (plugin wealth-management): comparación de los diferenciales de los munis con los diferenciales corporativos
- **Inversión fiscalmente eficiente** (plugin wealth-management): los bonos municipales como herramienta principal de gestión fiscal

## Ejecución del script

```bash
uv run scripts/fixed_income_municipal.py            # ejecuta la demo (usa dependencias inline PEP 723)
uv run scripts/fixed_income_municipal.py --verify   # comprueba las salidas de la demo contra los ejemplos resueltos (sale con 1 si no coinciden)
python3 scripts/fixed_income_municipal.py            # alternativa (requiere: pip install numpy)
```

La demo imprime los cálculos que se han cubierto más arriba; sus valores coinciden con los ejemplos resueltos de esta skill. Ejecuta `--help` para ver la lista de clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python fixed_income_municipal.py`.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
