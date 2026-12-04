---
name: automatizacion-procesos
description: "Automatiza procesos de trabajo de punta a punta: mapear el proceso, disenar el flujo, orquestar pasos, manejar errores y medir el ahorro. Usala al querer eliminar tareas manuales repetitivas, conectar sistemas entre si o montar un flujo con colas y reintentos."
category: datos
tags: ["automatizacion", "rpa", "n8n", "orquestacion", "colas", "webhooks", "procesos"]
---

# Automatizacion de procesos

## Cuando usar
- Hay una tarea manual que se repite (copiar datos, generar informes, enviar correos).
- Hay que conectar dos sistemas que no se hablan.
- Un flujo automatico falla y nadie se entera.
- Se quiere demostrar el ahorro de una automatizacion.

## Antes de automatizar
1. **Documenta el proceso tal como es** (pasos, quien, cuanto tarda, que puede fallar).
   Automatizar un proceso malo solo lo hace mas rapido y mas dificil de parar.
2. **Mide**: veces al mes x minutos por vez = horas. Ese es el presupuesto maximo razonable.
3. **Simplifica primero**: elimina pasos, unifica fuentes, evita aprobaciones innecesarias.
4. **Elige el punto de entrada**: cron, webhook, evento de base de datos o manual.

## Diseno del flujo
```
TRIGGER   -> hora, evento, webhook o peticion del usuario
PASOS     -> cada uno idempotente y con entrada/salida clara
ESTADO    -> donde se guarda en que paso va (tabla o cola)
ERROR     -> reintentos, dead-letter y aviso a una persona
AUDITORIA -> que paso, cuando, con que datos, que resultado
```
- **Idempotencia**: si el paso se repite, no debe duplicar el efecto (usa claves unicas).
- **Reintentos con backoff** solo en fallos transitorios; con limite y registro.
- **Punto de reanudacion**: un flujo largo debe poder retomarse sin empezar de cero.
- **Aisla el paso fragil** (una web que cambia, una API inestable) detras de una interfaz.

## Herramientas
| Necesitas | Opcion |
|---|---|
| Flujos visuales autoalojados | n8n (Node, sin Docker: `npx n8n`) |
| Pegamento con SaaS | Zapier / Make |
| Control total desde codigo | script + cron / Programador de tareas de Windows |
| Colas y trabajos pesados | Redis + worker (BullMQ, RQ) |
| Orquestacion de datos | Airflow / Prefect (Python) |
- En Windows, el Programador de tareas es suficiente para procesos diarios;
  `schtasks /create /tn "MiFlujo" /tr "..." /sc daily /st 07:00`.

## Practicas que evitan el desastre
- **Credenciales** en variables de entorno o almacen de secretos, nunca en el flujo.
- **Registro estructurado** por ejecucion (`run_id`) para poder reconstruir que paso.
- **Alertas** cuando un flujo falla dos veces seguidas, no en cada intento.
- **Limite de tiempo** por paso: un flujo colgado es peor que uno fallido.
- **Versionado**: el flujo es codigo; guardalo en el repositorio y revisalo.
- **Entorno de pruebas** con datos sinteticos; nunca pruebes contra produccion.

## Ejemplo minimo (Node + cron)
```js
async function flujo() {
  const run = crypto.randomUUID();
  log(run, 'inicio');
  const pedidos = await api.pedidosPendientes();
  for (const p of pedidos) {
    try { await procesar(p); log(run, 'ok', p.id); }
    catch (e) { log(run, 'error', p.id, e.message); await colaErrores.push(p.id); }
  }
  log(run, 'fin', pedidos.length);
}
```
- Un fallo por elemento no debe tumbar el lote entero.

## Medicion
- Tiempo ahorrado al mes, errores evitados, tiempo de deteccion de fallos.
- Coste de mantenimiento: si el flujo se rompe cada semana, no era tan automatico.

## Errores tipicos
- Automatizar sin registrar nada: cuando falla, nadie sabe por que.
- Un unico flujo monolitico imposible de depurar.
- Reintentar sin idempotencia y duplicar facturas o correos.
- Depender de que una web no cambie su HTML.
- Sin aviso de fallo: el proceso lleva tres semanas sin ejecutarse y nadie lo nota.

## Referencias
- n8n docs: https://docs.n8n.io/
- Windows Task Scheduler: https://learn.microsoft.com/windows/win32/taskschd/task-scheduler-start-page
- Enterprise Integration Patterns: https://www.enterpriseintegrationpatterns.com/