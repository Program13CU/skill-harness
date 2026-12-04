---
name: economia-negocios-erp
description: "Analiza la operacion de una empresa y su gestion: estados financieros, unit economics, flujo de caja, procesos de negocio, KPIs y eleccion de ERP. Usala para diagnosticar la salud de un negocio, montar un cuadro de mando o decidir que modulo de gestion hace falta."
category: negocios
tags: ["economia", "negocios", "erp", "kpi", "flujo de caja", "procesos", "pymes"]
---

# Economia, negocios y gestion empresarial

## Cuando usar
- Diagnosticar la salud economica de un negocio o linea de producto.
- Decidir precios, costes o inversion.
- Disenar el cuadro de mando y los procesos de gestion.
- Elegir o evaluar un ERP frente a la operacion real.

## Los cinco numeros que importan
1. **Margen bruto** = (ingresos - coste directo) / ingresos. Si es bajo, el problema es de
   producto o de precio, no de marketing.
2. **CAC** (coste de adquisicion) y **LTV** (valor de vida). Sano: LTV/CAC > 3 y
   recuperacion del CAC < 12 meses.
3. **Flujo de caja operativo**: el negocio puede ser rentable en papel y quedarse sin
   dinero. Cobrar antes de pagar es una ventaja competitiva.
4. **Punto de equilibrio**: costes fijos / margen de contribucion unitario.
5. **Rotacion de inventario y dias de cobro**: capital inmovilizado que no se ve en el P&L.

## Diagnostico en una hora
| Pregunta | Donde mirar |
|---|---|
| Gana dinero? | margen bruto por linea, no el total |
| Cobra a tiempo? | aging de cuentas por cobrar |
| Se le va el dinero? | variacion de existencias y deuda a corto |
| Es eficiente? | ingresos por empleado, coste operativo / ingresos |
| Crece sano? | crecimiento con margen estable o a costa de margen |

## Procesos que un ERP debe cubrir
```
Ventas:     cotizacion -> pedido -> albaran -> factura -> cobro
Compras:    solicitud -> orden -> recepcion -> factura -> pago
Inventario: entradas/salidas, valoracion, ajustes, trazabilidad
Contabilidad: asientos, conciliacion, impuestos, cierre mensual
RRHH:       nomina, ausencias, evaluacion (a menudo modulo aparte)
CRM:        lead -> oportunidad -> cliente -> postventa
```
- Si un proceso no esta definido en papel, el ERP lo va a congelar tal como este (mal).
  Primero se ordena el proceso, despues se automatiza.

## Elegir ERP
| Situacion | Opcion razonable |
|---|---|
| Pyme, presupuesto bajo, modulos estandar | Odoo Community / ERPNext |
| Necesidad de soporte y partners | Odoo Enterprise / SAP B1 |
| Facturacion y contabilidad locales | solucion del pais + integracion |
| Operacion muy especifica | desarrollo propio sobre un framework contable |
- Criterios de decision: coste total a 3 anos (licencia + implantacion + cambios),
  curva de aprendizaje, ecosistema de partners, exportabilidad de datos, API.
- **Pide siempre**: demo con tus datos reales, contrato de salida y formato de exportacion.

## Cuadro de mando minimo
```
Ingresos por mes y por linea | Margen bruto % | Caja disponible y runway
Cuentas por cobrar/pagar (aging) | Rotacion de inventario | Ticket medio
CAC, LTV, churn | Ocupacion de equipo | Incidencias y tiempos de proceso
```
- Cada KPI con: definicion, fuente del dato, frecuencia y **dueno**.
- Menos de 12 KPIs. Un panel con 40 numeros no se mira.

## Errores tipicos
- Confundir facturacion con cobro.
- Calcular margen sin imputar costes indirectos.
- Implantar un ERP sin limpiar datos maestros (clientes duplicados, articulos sin codigo).
- Comprar funcionalidad que nadie va a usar porque "venia en el paquete".
- Decisiones por intuicion sin mirar el flujo de caja.

## Referencias
- Odoo docs: https://www.odoo.com/documentation/18.0/
- ERPNext: https://docs.frappe.io/erpnext
- Unit economics: https://a16z.com/unit-economics/