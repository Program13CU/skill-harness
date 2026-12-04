---
name: construir-erp
description: "Disena y construye un ERP a medida profesional: modelo de datos multi-empresa, modulos, permisos, asientos, numeracion, auditoria e integraciones. Usala al planificar la arquitectura de un sistema de gestion, al definir el esquema contable o al decidir comprar frente a construir."
category: negocios
tags: ["erp", "arquitectura", "modelo de datos", "contabilidad", "multi-tenant", "laravel", "permisos"]
---

# Construir un ERP profesional

## Cuando usar
- Hay que disenar la arquitectura de un sistema de gestion.
- Hay que definir el modelo de datos (documentos, asientos, maestros).
- Hay que decidir entre ERP comercial, ERP abierto y desarrollo a medida.
- Hay que anadir modulos sin romper la contabilidad.

## Decision previa: comprar, extender o construir
| Caso | Decision |
|---|---|
| Procesos estandar (factura, stock, compras) | ERP abierto (Odoo/ERPNext) + extensiones |
| Ventaja competitiva en un proceso concreto | modulo propio integrado por API |
| Operacion pequena y muy especifica | propio, pero con contabilidad externalizada |
- Construir un ERP completo desde cero cuesta anos-persona. Construye **el nucleo que te
  diferencia** y compra el resto.

## Modelo de datos: documentos y asientos
Regla de oro: **todo movimiento es un documento con estados**, y todo impacto economico
genera un asiento.
```
maestros:    empresa, tercero (cliente/proveedor), articulo, impuesto, cuenta, almacen
documentos:  cotizacion, pedido_venta, albaran, factura_venta,
             orden_compra, recepcion, factura_compra, pago, cobro, ajuste_inventario
contabilidad: asiento (fecha, diario, referencia), apunte (cuenta, debe, haber, tercero)
estados:     borrador -> confirmado -> (anulado) ; nunca se edita un confirmado
```
- **Numeracion por serie** y sin huecos: usa una tabla de secuencias con bloqueo, no
  `MAX(id)+1`.
- **Idempotencia**: cada documento con clave externa unica si viene de una integracion.
- **Borrado prohibido** en documentos confirmados: se anulan con contra-documento.
- **Auditoria**: quien, cuando, que cambio, valor anterior y nuevo. Tabla `audit_log`
  append-only.

## Multi-empresa y permisos
- `company_id` en **todas** las tablas de negocio; el filtro por empresa va en la capa de
  acceso a datos, no en cada consulta a mano.
- Roles por funcion: administrador, contable, vendedor, almacen, auditor (solo lectura).
- Permisos por documento y estado (`puede_confirmar_factura`), no solo por pantalla.
- Separacion de funciones: quien crea la orden de pago no la aprueba.

## Modulos y orden de construccion
1. **Nucleo**: empresas, terceros, articulos, impuestos, series, numeracion, auditoria.
2. **Contabilidad**: plan de cuentas, diarios, asientos, cierre, conciliacion.
3. **Ventas**: cotizacion → pedido → albaran → factura → cobro.
4. **Compras** simetrico + recepcion.
5. **Inventario**: movimientos, valoracion (FIFO o coste medio), ajustes.
6. **Tesoreria**: cobros, pagos, conciliacion bancaria.
7. **Reportes**: balance, PyG, aging, kardex. Al final, no al principio.

## Reglas contables que no se pueden saltar
- Partida doble siempre cuadrada: `sum(debe) == sum(haber)` por asiento.
- Un asiento confirmado no se modifica: se reversa.
- Cierre de periodo bloquea escrituras con fecha anterior.
- Impuestos por linea con su base y su cuota, no un total al final.
- Redondeos centralizados en una funcion unica (2 decimales, banquero si aplica).

## Arquitectura tecnica
- API REST/JSON con OpenAPI, versionada. Nada de logica en el cliente.
- Transacciones de base de datos por operacion de negocio, no por peticion HTTP suelta.
- Trabajos en cola para envios de correo, generacion de PDF y conciliaciones.
- Ficheros (PDF, adjuntos) fuera de la base, con referencia y control de acceso.
- Registro de eventos de dominio para integraciones (outbox pattern).

## Pruebas que debe tener
- Cuadre contable tras cada flujo (crear factura → asiento correcto).
- Numeracion sin duplicados bajo concurrencia (test con 50 hilos).
- Permisos: un vendedor no ve la factura de otra empresa.
- Restauracion de copia: el sistema arranca con datos consistentes.

## Errores tipicos
- Empezar por los reportes y no por los documentos.
- Guardar importes como `float`.
- Permitir editar facturas confirmadas "solo esta vez".
- Multi-empresa resuelto con prefijos de tabla o bases separadas por cliente.
- Sin auditoria: imposible responder a una inspeccion.

## Referencias
- Odoo dev docs: https://www.odoo.com/documentation/18.0/developer.html
- ERPNext/Frappe: https://docs.frappe.io/framework
- Double-entry bookkeeping: https://en.wikipedia.org/wiki/Double-entry_bookkeeping