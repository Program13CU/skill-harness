# Operaciones de margen — Ejemplos resueltos

## Contenido

1. Ejemplo 1: Cálculo de los requisitos de margen y del poder de compra de una cuenta de corretaje diversificada
2. Ejemplo 2: Gestión de una secuencia de margin call desde su generación hasta su resolución
3. Ejemplo 3: Evaluación de las ventajas del margen de cartera para un operador de opciones activo

### Ejemplo 1: Cálculo de los requisitos de margen y del poder de compra de una cuenta de corretaje diversificada

**Datos:** un cliente abre una cuenta de margen nueva y deposita $150,000 en efectivo. El cliente quiere construir una cartera diversificada.

**Paso 1 — Determinar el poder de compra de la Reg T:**
- Depósito en efectivo: $150,000
- SMA: $150,000 (el depósito inicial en efectivo establece la SMA)
- Poder de compra de la Reg T: $150,000 x 2 = **$300,000**

**Paso 2 — El cliente compra una cartera diversificada:**
- $120,000 en ETF de renta variable de gran capitalización (VTI)
- $60,000 en ETF de renta variable internacional (VXUS)
- $40,000 en ETF de bonos con grado de inversión (BND)
- $30,000 en ETF de REIT (VNQ)
- Total de compras: $250,000

**Paso 3 — Estado de la cuenta después de las compras:**
- Valor de mercado: $250,000
- Saldo deudor: $250,000 - $150,000 = $100,000
- Patrimonio de la cuenta: $250,000 - $100,000 = $150,000
- Porcentaje de patrimonio: $150,000 / $250,000 = **60%** (por encima del requisito del 50% de la Reg T)
- SMA restante: $150,000 - ($250,000 x 50%) = $150,000 - $125,000 = $25,000
- Poder de compra restante: $25,000 x 2 = **$50,000**

**Paso 4 — Determinar el disparador del requerimiento de mantenimiento (suponiendo un requisito interno del 30%):**
- Mantenimiento interno (house maintenance): 30%
- Se activa un requerimiento cuando: patrimonio / valor de mercado < 30%
- De forma equivalente: el valor de mercado cae hasta saldo deudor / (1 - 0.30) = $100,000 / 0.70 = **$142,857**
- Esto representa una caída de ($250,000 - $142,857) / $250,000 = **42.9%** respecto al valor actual

**Paso 5 — Estimación del coste de los intereses de margen:**
- Saldo deudor: $100,000
- Supongamos un tipo de margen: tipo de referencia del bróker (broker call rate, 6.50%, ilustrativo — los tipos reales varían según el entorno de tipos) + 0.75% = 7.25%
- Interés anual: $100,000 x 7.25% = $7,250
- Interés mensual: aproximadamente $604
- Este coste debe compensarse con rentabilidades de la cartera superiores al 7.25% (sobre la parte prestada) para que el apalancamiento aporte valor

**Paso 6 — Impacto de una caída de mercado del 15%:**
- Nuevo valor de mercado: $250,000 x 0.85 = $212,500
- Saldo deudor sin cambios: $100,000
- Nuevo patrimonio: $212,500 - $100,000 = $112,500
- Porcentaje de patrimonio: $112,500 / $212,500 = **52.9%** (todavía por encima del requisito interno del 30%; ningún margin call)
- Nueva SMA: se mantiene en $25,000 (la SMA es una marca de máximo histórico; no disminuye cuando cae el mercado)

### Ejemplo 2: Gestión de una secuencia de margin call desde su generación hasta su resolución

**Datos:** una cuenta de margen existente con la siguiente posición antes de la caída del mercado:
- Valor de mercado: $400,000 (80% renta variable, 20% bonos)
- Saldo deudor: $160,000
- Patrimonio: $240,000 (60%)
- Requisito de mantenimiento interno de la firma: 35%

**Días 1-12 — caída progresiva, sin requerimiento:** la renta variable cae por etapas (un 18%, un 28%, un 35% y finalmente un 45% acumulado desde los $320,000 iniciales; los bonos se deslizan un 5% a la baja), llevando el porcentaje de patrimonio del 60% al 53.3%, 48.5%, 44.0% y, finalmente, al 36.5% en el día 12 — acercándose al requisito interno del 35% pero sin llegar a incumplirlo nunca.

**Día 14 — Se activa el requerimiento:**
- Renta variable con una caída total del 48%; bonos con una caída del 5%
- Nuevo valor de mercado de la renta variable: $320,000 x 0.52 = $166,400
- Nuevo valor de mercado de los bonos: $76,000
- Nuevo valor de mercado total: $166,400 + $76,000 = $242,400
- Saldo deudor: $160,000
- Nuevo patrimonio: $242,400 - $160,000 = $82,400
- Porcentaje de patrimonio: $82,400 / $242,400 = **34.0%** — **por debajo del requisito interno del 35%**
- **Se genera un house margin call** al final del día

**Cálculo del importe del margin call:**
- Patrimonio exigido: 35% x $242,400 = $84,840
- Patrimonio actual: $82,400
- **Importe del requerimiento: $84,840 - $82,400 = $2,440**

**Día 14 — Notificación y comunicación:**
- Alerta automática de margin call enviada mediante notificación del sistema y correo electrónico
- El departamento de margen llama por teléfono al cliente
- La notificación indica: $2,440 a pagar antes del día 19 (T+5 días hábiles)
- Opciones presentadas: depositar efectivo, depositar valores marginables (por su valor de préstamo) o liquidar posiciones

**Día 16 — El cliente responde:**
- El cliente deposita $5,000 en efectivo (más que el importe del requerimiento, para disponer de un colchón)
- Nuevo saldo deudor: $160,000 - $5,000 = $155,000
- Suponiendo que el mercado no cambia: patrimonio = $242,400 - $155,000 = $87,400
- Porcentaje de patrimonio: $87,400 / $242,400 = **36.1%** (por encima del 35%)
- **Margin call satisfecho**

**Resolución alternativa — Liquidación parcial:**
- Si el cliente no puede depositar, vender $7,000 del ETF de bonos
- Los ingresos reducen el saldo deudor: $160,000 - $7,000 = $153,000
- Nuevo valor de mercado: $242,400 - $7,000 = $235,400
- Nuevo patrimonio: $235,400 - $153,000 = $82,400
- Porcentaje de patrimonio: $82,400 / $235,400 = **35.0%** (justo en el requisito; requerimiento cubierto pero sin colchón)
- Mejor enfoque: vender más para crear un colchón por encima del requisito

### Ejemplo 3: Evaluación de las ventajas del margen de cartera para un operador de opciones activo

**Datos:** un operador de opciones experimentado mantiene la siguiente cartera:
- Patrimonio de la cuenta: $500,000
- Largo de 2,000 acciones de SPY a $450 = $900,000
- Largo de 20 puts de SPY con strike 420 (puts de protección, vencimiento a 3 meses), prima pagada de $8 por contrato = $16,000
- Corto de 20 calls de SPY con strike 480 (covered calls, vencimiento a 3 meses), prima recibida de $5 por contrato = $10,000
- Delta neto de la cartera: reducido de 2,000 a aproximadamente 1,400 (cubierto)

**Paso 1 — Calcular el requisito de margen de la Reg T:**
Conforme a la Reg T, el margen se calcula posición por posición:
- Largo de 2,000 acciones de SPY a $450: margen inicial del 50% = $450,000
- Largo de 20 puts de SPY 420: totalmente pagadas (no se exige margen; el coste de $16,000 ya está pagado)
- Corto de 20 calls de SPY 480: cubiertas por las acciones en cartera (no se exige margen adicional)
- **Requisito total de margen de la Reg T: $450,000**
- Patrimonio de la cuenta: $500,000
- Exceso de patrimonio: $500,000 - $450,000 = $50,000
- Los puts de protección y las covered calls reducen el riesgo, pero la Reg T no reconoce la cobertura

**Paso 2 — Calcular el requisito de margen de cartera:**
Con el margen de cartera (OCC TIMS), toda la posición se evalúa como una unidad bajo escenarios de estrés:
- El escenario de estrés clave es SPY -15% (el peor caso para esta cartera con sesgo largo):
  - SPY cae de $450 a $382.50
  - Pérdida de las acciones en largo: 2,000 x ($450 - $382.50) = -$135,000
  - Ganancia de los puts 420 en largo: los puts pasan a estar muy dentro del dinero ("in-the-money"); ganancia aproximada: 20 x 100 x ($420 - $382.50 - $8) = +$59,000
  - Ganancia de las calls 480 en corto: las calls vencen sin valor; ganancia: 20 x 100 x $5 = +$10,000
  - **Pérdida neta de la cartera en el escenario de estrés de -15%: -$135,000 + $59,000 + $10,000 = -$66,000**
- Otros escenarios de estrés (+15%, +/-5%, +/-10%) producen pérdidas menores para esta posición
- **Requisito de margen de cartera: aproximadamente $66,000** (la mayor pérdida entre todos los escenarios)

**Paso 3 — Comparar la Reg T con el margen de cartera:**

| Métrica | Reg T | Margen de cartera |
|--------|-------|-----------------|
| Requisito de margen | $450,000 | $66,000 |
| Patrimonio exigido | $450,000 | $66,000 |
| Exceso de patrimonio | $50,000 | $434,000 |
| Poder de compra adicional | $100,000 | $868,000 |
| Margen como % del valor de mercado | 50% | 7.3% |
| Ratio de apalancamiento | 1.8x | 13.6x (disponible, no necesariamente utilizado) |

**Paso 4 — Evaluar las implicaciones:**
- El margen de cartera reduce el requisito un **85%** porque reconoce los puts de protección y las covered calls como coberturas que reducen el riesgo
- El operador puede desplegar el capital excedente en estrategias adicionales o mantener un colchón de efectivo mayor
- **Consideración de riesgo:** el apalancamiento disponible de 13.6x es peligroso si se utiliza por completo. El operador debería mantener un colchón de margen autoimpuesto muy superior al mínimo — con el objetivo de no utilizar más del 50-60% de la capacidad de margen de cartera
- **Prueba de estrés más allá del modelo:** si SPY abre con un hueco a la baja del 25% (por encima del escenario de estrés del 15%), la pérdida de la cartera sería de aproximadamente $100,000 — todavía dentro del patrimonio de $500,000, pero ilustra que los escenarios del OCC TIMS no capturan el riesgo de cola. El operador debería ejecutar sus propias pruebas de estrés en niveles más extremos
- **Comprobación de elegibilidad:** la cuenta cumple el requisito de patrimonio mínimo de $100,000. El operador debe contar con la aprobación de opciones adecuada y firmar el acuerdo de margen de cartera de la firma
