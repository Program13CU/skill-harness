---
name: pasarelas-de-pago
description: "Integra pasarelas de pago (Stripe, PayPal, MercadoPago, transferencia, cripto) con checkout, suscripciones, webhooks y conciliacion. Usala al cobrar en una app, al elegir proveedor por pais, o al depurar pagos duplicados y estados inconsistentes."
category: negocios
tags: ["pagos", "stripe", "paypal", "mercadopago", "webhooks", "suscripciones", "checkout"]
---

# Integracion de pasarelas de pago

## Cuando usar
- Hay que cobrar en una web o app (pago unico, suscripcion, donacion).
- Hay que elegir proveedor segun pais, moneda y medios de pago.
- Los estados de pago no cuadran con los pedidos.
- Hay que implementar webhooks y conciliacion.

## Eleccion por mercado
| Mercado | Opcion natural |
|---|---|
| Global, tarjeta | Stripe |
| Global, marca reconocida | PayPal / Braintree |
| LatAm, efectivo y cuotas | MercadoPago |
| Europa, SEPA | Stripe / Mollie / Adyen |
| Cripto | proveedor on-ramp + wallet propia |
- Muchas pasarelas requieren **entidad legal y cuenta bancaria del pais**; confirmalo antes
  de disenar la integracion.
- Coste: comision + fijo + conversion de divisa + contracargos. Compara el coste real
  a tu ticket medio, no solo el porcentaje.

## Flujo correcto (el mismo en casi todas)
```
cliente -> tu backend crea "intencion/pedido" -> pasarela devuelve id
cliente paga en la pasarela (redirect o elementos embebidos)
pasarela -> webhook a tu backend -> actualizas estado (fuente de verdad)
tu frontend consulta el estado del pedido (nunca confia en la URL de retorno)
```
- **La fuente de verdad es el webhook**, no la redireccion del navegador.
- El importe y la moneda se fijan en el **servidor**; nunca los manda el cliente.

## Reglas de oro
1. **Nunca** guardes numeros de tarjeta: usa tokenizacion del proveedor (PCI SAQ A).
2. **Idempotencia**: clave unica por intento de cobro; si el usuario reintenta, no se cobra
   dos veces.
3. **Verifica la firma del webhook** con el secreto y el cuerpo **crudo**.
4. **Reintentos**: la pasarela reintenta webhooks; procesa por `event.id` una sola vez.
5. **Responde 2xx rapido** y procesa en cola; si tardas, te reintentan y duplicas.
6. **Estados explicitos**: `pendiente`, `autorizado`, `pagado`, `fallido`, `reembolsado`,
   `contracargo`. Cada transicion, con fecha y motivo.
7. **Conciliacion diaria**: suma de la pasarela vs suma de tus pedidos pagados.

## Suscripciones
- La pasarela gestiona el ciclo: usa sus objetos (`subscription`, `invoice`) en vez de
  simular cobros mensuales con un cron propio.
- Controla: periodo de prueba, prorrateo, impago (dunning), cancelacion al final del periodo.
- Guarda `customer_id` del proveedor en tu tabla de cliente.
- Avisa al usuario antes de cada cobro recurrente (obligatorio en varios paises).

## Contracargos y fraude
- Cobra con 3D Secure cuando el importe o el riesgo lo justifiquen.
- Reglas de riesgo: Pais IP vs pais de la tarjeta, muchos intentos, correos desechables.
- Guarda evidencia: IP, user agent, fecha, producto entregado, aceptacion de terminos.
- Un contracargo sin evidencia se pierde siempre.

## Pruebas
- Tarjetas de prueba del proveedor para exito, rechazo, 3DS obligatorio y error de red.
- Simula: webhook duplicado, webhook fuera de orden, webhook con firma invalida.
- Prueba el flujo completo en el entorno sandbox con la misma configuracion que produccion.

## Errores tipicos
- Marcar el pedido como pagado al volver del checkout.
- Confiar en el importe que envia el frontend.
- Webhook sin verificacion de firma (cualquiera puede marcarte pedidos pagados).
- No manejar reembolsos parciales ni contracargos en el modelo de datos.
- Claves de produccion en el entorno de pruebas (o al reves).

## Referencias
- Stripe docs: https://docs.stripe.com/
- PayPal REST: https://developer.paypal.com/api/rest/
- MercadoPago: https://www.mercadopago.com/developers/es/docs
- PCI DSS (v4): https://www.pcisecuritystandards.org/