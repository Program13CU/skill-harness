---
name: digital-assets
description: "Analiza activos digitales, incluidos los fundamentos de las criptomonedas, la mecánica de la cadena de bloques, los protocolos DeFi y las métricas on-chain. Úsala cuando el usuario pregunte por inversión en criptomonedas, Bitcoin, Ethereum, rendimientos de staking ('staking yields'), préstamos DeFi ('DeFi lending'), pérdida impermanente ('impermanent loss') o métricas de valoración on-chain. Actívala también cuando los usuarios mencionen 'blockchain', 'proof of stake', 'proof of work', 'smart contracts', 'NFTs', 'stablecoins', 'NVT ratio', 'TVL', 'crypto portfolio allocation', 'halving', o cuando pregunten por los riesgos y las rentabilidades de las criptomonedas."
---

# Activos digitales

## Conceptos fundamentales

### Fundamentos de la cadena de bloques
Un libro contable distribuido mantenido por una red de nodos. Las transacciones se agrupan en bloques, enlazados criptográficamente en secuencia. La inmutabilidad procede de la estructura de cadena: modificar cualquier bloque exige recalcular todos los bloques posteriores. Los mecanismos de consenso determinan cómo la red se pone de acuerdo sobre el estado válido del libro contable.

### Mecanismos de consenso
**Prueba de trabajo (PoW, Proof of Work):** los mineros compiten por resolver puzles computacionales. El ganador añade el siguiente bloque y obtiene una recompensa. Alto consumo energético, pero con una seguridad contrastada (Bitcoin). La seguridad escala con la tasa de hash ('hash rate').

**Prueba de participación (PoS, Proof of Stake):** los validadores bloquean tokens como garantía ("stake"). Los proponentes de bloques se seleccionan según el peso de su participación. El recorte ('slashing') penaliza el comportamiento malicioso. Mucho más eficiente en energía que la PoW. Ethereum pasó a PoS en septiembre de 2022.

### Bitcoin
Oferta fija de 21 millones de monedas, impuesta por las reglas del protocolo. La recompensa de bloque se reduce a la mitad aproximadamente cada 4 años (ciclo de halving), lo que disminuye la emisión de nueva oferta. La recompensa de bloque es de 3,125 BTC tras el halving de abril de 2024 (el siguiente halving se espera hacia 2028, y bajaría a 1,5625 BTC). Recompensa de minería = recompensa de bloque + comisiones de transacción. La narrativa de escasez impulsa la tesis del "oro digital".

### Ethereum
La principal plataforma de contratos inteligentes. La Máquina Virtual de Ethereum (EVM, Ethereum Virtual Machine) ejecuta programas arbitrarios (contratos inteligentes). Las comisiones de gas ('gas fees') compensan a los validadores por la computación. EIP-1559 introdujo una comisión base ('base fee') que se quema (se destruye), lo que hace que ETH pueda ser deflacionario cuando el uso de la red es elevado. La fusión ('merge') a PoS (septiembre de 2022) redujo el consumo de energía en ~99,95%.

### Rendimiento del staking
Para redes de prueba de participación:

Staking Yield = (Rewards + MEV Tips - Validator Costs) / Staked Amount

Las recompensas provienen de la emisión de nuevos tokens y de las comisiones de transacción. El MEV (Maximal Extractable Value, valor máximo extraíble) aporta ingresos adicionales por el ordenamiento de las transacciones. Los costes del validador incluyen el hardware, el ancho de banda y el riesgo de recorte ('slashing'). El rendimiento real (tras tener en cuenta la inflación de la oferta de tokens) puede ser considerablemente inferior al rendimiento nominal.

### DeFi (finanzas descentralizadas)
- **Protocolos de préstamo (Aave, Compound):** los usuarios depositan activos para ganar intereses; los prestatarios aportan garantías para pedir prestado. Los tipos de interés se determinan algorítmicamente según la oferta y la demanda (tasa de utilización).
- **DEX (Uniswap, Curve):** exchanges descentralizados que usan creadores de mercado automatizados en lugar de libros de órdenes. Los proveedores de liquidez depositan pares de tokens y ganan comisiones de negociación.
- **Yield farming (agricultura de rendimiento):** desplegar capital en distintos protocolos DeFi para maximizar el rendimiento, a menudo con múltiples interacciones entre protocolos y apalancamiento.

### Creador de mercado automatizado (AMM)
La fórmula de producto constante: x * y = k

donde x e y son las reservas de dos tokens en un pool de liquidez. El precio se determina por la proporción de las reservas. Las operaciones grandes provocan deslizamiento ('slippage'), es decir, un impacto en el precio proporcional al tamaño de la operación respecto a la profundidad del pool.

### Pérdida impermanente
La pérdida que experimentan los proveedores de liquidez en relación con simplemente mantener los tokens cuando los precios cambian:

IL = 2 * sqrt(p_ratio) / (1 + p_ratio) - 1

donde p_ratio = new_price / old_price de un token respecto a otro. Con un cambio de precio de 2x, la IL es de aproximadamente el 5,7%. Con un cambio de 5x, la IL es de aproximadamente el 25,5%. Se llama "impermanente" porque la pérdida se revierte si los precios vuelven a los niveles originales, pero se vuelve permanente si el LP retira con los precios divergidos.

### Métricas on-chain
- **Ratio NVT (Network Value to Transactions):** capitalización de mercado / volumen diario de transacciones (on-chain). Análogo al PER de las acciones. Un NVT más alto sugiere sobrevaloración respecto al uso de la red.
- **Direcciones activas:** número de direcciones únicas que realizan transacciones a diario. Aproximación a la adopción de la red.
- **Tasa de hash (PoW):** potencia computacional total que asegura la red. A mayor tasa de hash, mayor seguridad.
- **TVL (Total Value Locked, valor total bloqueado):** valor total de los activos depositados en protocolos DeFi. Medida del tamaño del ecosistema DeFi.

### Tipos de stablecoin
- **Respaldadas por moneda fiduciaria (USDC, USDT):** cada token está respaldado por reservas de moneda fiduciaria o equivalentes. Emisión y custodia centralizadas.
- **Respaldadas por cripto (DAI):** sobrecolateralizadas con criptomonedas. Descentralizadas, pero ineficientes en capital.
- **Algorítmicas:** mantienen la paridad mediante mecanismos de emisión y quema sin un respaldo total en garantías. Mayor riesgo de perder la paridad ('de-peg') (p. ej., el colapso de UST/Luna en 2022).

### Valoración de tokens
No existe un modelo universalmente aceptado. Los enfoques incluyen:
- Ratio NVT (comparar con pares y con el rango histórico)
- Análisis de comisiones/ingresos (los ingresos del protocolo como aproximación a los beneficios)
- Múltiplos de TVL (capitalización de mercado / TVL)
- Valoración totalmente diluida (FDV) frente a la capitalización de la oferta circulante
- Descuento de flujos de caja sobre los ingresos por comisiones del protocolo (experimental)

### Custodia
**Autocustodia:** carteras hardware (Ledger, Trezor) o carteras software. El usuario controla las claves privadas. «Not your keys, not your coins» ("si no son tus claves, no son tus monedas"). Riesgo de pérdida si se pierden las claves.

**Custodia por terceros:** los exchanges (Coinbase, Kraken) o los custodios cualificados mantienen los activos en nombre de los usuarios. Comodidad, pero con riesgo de contraparte (p. ej., el colapso de FTX).

### Consideraciones regulatorias
El tratamiento regulatorio está en evolución. En Estados Unidos, las criptomonedas se consideran generalmente propiedad a efectos fiscales: cada venta, intercambio o uso es un hecho imponible. La clasificación como valor negociable (test de Howey) sigue siendo controvertida para muchos tokens. La claridad regulatoria está mejorando, pero varía mucho según la jurisdicción.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Rendimiento del staking | (Rewards + MEV - Costs) / Staked Amount | Rentabilidad del validador |
| Pérdida impermanente | 2*sqrt(p_ratio)/(1+p_ratio) - 1 | Pérdida del LP por divergencia de precios |
| Precio AMM | Price_x = y/x (para el token x en términos de y) | Fijación de precios en DEX |
| Ratio NVT | Market Cap / Daily On-Chain Tx Volume | Métrica de valoración de la red |
| Rendimiento real del staking | Nominal Yield - Token Inflation Rate | Rentabilidad ajustada por inflación |

## Ejemplos resueltos

### Ejemplo 1: rendimiento del staking en Ethereum
**Datos:** 32 ETH en staking (un validador), 4,5% de APR de rendimiento nominal, precio de ETH = 3.000 $
**Calcula:** recompensas anuales en ETH y en USD
**Solución:**
Recompensas anuales en ETH = 32 ETH × 4,5% = 1,44 ETH
Valor anual en USD = 1,44 ETH × 3.000 $ = 4.320 $
Valor total en staking = 32 × 3.000 $ = 96.000 $

Si la inflación de la oferta de ETH es de aproximadamente el 0,5% anual (neta de las quemas de EIP-1559), el rendimiento real del staking es de aproximadamente 4,5% - 0,5% = 4,0%. Nótese que la rentabilidad en USD depende por completo de las variaciones del precio de ETH: una caída del 10% en el precio de ETH superaría con creces el 4,5% del rendimiento del staking.

### Ejemplo 2: cálculo de la pérdida impermanente
**Datos:** un proveedor de liquidez deposita el mismo valor de ETH y USDC en un pool de Uniswap. El precio de ETH se duplica de 2.000 $ a 4.000 $.
**Calcula:** la pérdida impermanente
**Solución:**
p_ratio = 4.000 $ / 2.000 $ = 2,0
IL = 2 × sqrt(2,0) / (1 + 2,0) - 1
IL = 2 × 1,4142 / 3,0 - 1
IL = 2,8284 / 3,0 - 1
IL = 0,9428 - 1 = -0,0572 = -5,72%

La posición del LP vale un 5,72% menos que si simplemente hubiera mantenido los tokens. Si el pool ganó un 8% en comisiones de negociación durante el periodo, la rentabilidad neta es 8% - 5,72% = 2,28%, todavía positiva pero sustancialmente reducida. Si ETH se hubiera triplicado (p_ratio = 3), la IL sería de aproximadamente el 13,4%, y podría superar los ingresos por comisiones.

## Errores comunes
- Confundir APR con APY: la capitalización importa mucho con tipos de rendimiento altos (100% APR ≈ 171,8% APY)
- La pérdida impermanente puede superar los ingresos por comisiones de negociación: los LP pueden obtener rentabilidades negativas incluso en pools activos si la divergencia de precios es grande
- Riesgo de contratos inteligentes en los protocolos DeFi: errores, explotaciones y "rug pulls" pueden provocar la pérdida total de los fondos depositados
- Comparar los "rendimientos" cripto con la renta fija tradicional: perfiles de riesgo muy distintos; los rendimientos cripto compensan el riesgo de contratos inteligentes, la pérdida impermanente, la volatilidad del precio de los tokens y la incertidumbre regulatoria

## Referencias cruzadas
- **historical-risk** (plugin historical-risk del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): medición de la volatilidad y del riesgo (las criptomonedas muestran una volatilidad extrema)
- **Divisas y tipo de cambio** (currencies-and-fx, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): dinámica de las stablecoins y del intercambio entre cripto y moneda fiduciaria
- **Inversiones alternativas** (alternatives, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): las criptomonedas como clase de activo alternativa
- **Inversión fiscalmente eficiente** (tax-efficiency, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): declaración fiscal y optimización de criptomonedas

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
