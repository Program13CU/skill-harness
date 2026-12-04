---
name: criptomonedas
description: "Analiza el ecosistema cripto con criterio: mercados y liquidez, on-chain, wallets y custodia, stablecoins, riesgo de contraparte y fiscalidad. Usala para evaluar un activo o protocolo, montar seguimiento de precios, o entender un movimiento on-chain antes de operar."
category: web3-cripto
tags: ["cripto", "bitcoin", "ethereum", "on-chain", "defi", "stablecoins", "custodia"]
---

# Criptomonedas y su ecosistema

## Cuando usar
- Evaluar un activo, protocolo o rendimiento antes de poner dinero.
- Interpretar datos on-chain o de mercado.
- Decidir custodia (exchange, wallet caliente, hardware).
- Explicar riesgo, liquidez o fiscalidad de una operacion.

## Marco de analisis en 6 preguntas
1. **Que es**: activo monetario, tokens de utilidad, gobernanza, RWA, meme. Cada uno se
   valora distinto.
2. **Liquidez real**: volumen en exchanges creibles y profundidad del libro. Un market cap
   alto con volumen de 50k diarios no es vendible.
3. **Emision y unlock**: suministro circulante vs total, calendario de desbloqueos.
   Los desbloqueos grandes preceden caidas por oferta.
4. **Concentracion**: top 10 holders, porcentaje en contratos puente, tesoreria del equipo.
5. **Riesgo de contraparte**: exchange, puente, contrato, stablecoin. Cada capa puede
   romperse aunque el activo sea bueno.
6. **Tesis y salida**: que tiene que pasar para que suba, y en que escenario pierdes.

## On-chain: que mirar
- **Bitcoin**: hash rate, dificultad, oferta en manos largas, flujos de exchanges.
- **Ethereum**: staking, fees quemadas, L2 y su TVL, uso real de bloques.
- **Stablecoins**: suministro, reservas auditadas, desvio de paridad.
- **DeFi**: TVL, rendimiento real vs incentivos, colateral y liquidaciones.
- Un TVL que sube por incentivos temporales no es crecimiento.

## Custodia (decision mas importante)
| Opcion | Riesgo principal | Cuando |
|---|---|---|
| Exchange centralizado | quiebra, hackeo, congelacion | operar, montos pequenos y temporales |
| Wallet de software | malware, phishing, firma a ciegas | uso diario, montos moderados |
| Hardware wallet | perdida de semilla, compra falsa | ahorro a largo plazo |
| Multisig | complejidad, perdida de una clave | tesoreria, equipo |
- **La semilla nunca se escribe en digital.** Papel o metal, dos copias, dos lugares.
- Verifica direcciones en el dispositivo antes de firmar: el malware cambia el portapapeles.
- Prueba siempre con un envio pequeno antes del grande.

## Errores de dinero real
- Aprobar contratos con allowance infinito a diario.
- Firmar `permit`/`approve` sin leer: es la puerta de los drainers.
- Perseguir APY sin mirar de donde sale el rendimiento.
- Dejar todo en un exchange "porque es mas comodo".
- Operar con apalancamiento sin entender la liquidacion.
- Ignorar la fiscalidad hasta que llega el requerimiento.

## Fiscalidad (orientativo, no asesoria)
- En la mayoria de jurisdicciones, cada venta o permuta es un hecho imponible: hay que
  llevar registro de fecha, importe en moneda local, comision y contraparte.
- Registrar tambien staking, airdrops y comisiones pagadas.
- Guarda los extractos de cada exchange: pedirlos despues es imposible.

## Herramientas utiles
- Datos de mercado: CoinGecko, CoinMarketCap, Kaiko (liquidez).
- On-chain: Etherscan, mempool.space, Dune, DefiLlama, Arkham.
- Alertas: precios, movimientos de wallets conocidas, desbloqueos.

## Referencias
- CoinGecko API: https://docs.coingecko.com/
- DefiLlama: https://defillama.com/
- Dune: https://docs.dune.com/