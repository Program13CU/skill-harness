---
name: automation-audit-ops
description: "Inventaría y audita las automatizaciones vivas de un espacio de trabajo —cron, GitHub Actions, hooks locales, servidores MCP, conectores y wrappers— antes de tocar nada, con prueba concreta de cada afirmación y una recomendación por superficie: conservar, fusionar, cortar o arreglar. Úsala con 'qué automatizaciones tengo', 'qué está vivo', 'qué está roto' o 'dónde se solapan'. La salida es un inventario con evidencia, no una reescritura."
category: infraestructura
tags: ["automatizacion", "auditoria", "hooks", "mcp", "github-actions", "inventario", "devops", "solapes"]
---

# Auditoría de automatizaciones

La pregunta no es qué automatizaciones existen, sino cuáles están vivas, cuáles están rotas, cuáles se solapan y cuáles conviene consolidar. Eso se responde leyendo la superficie real, no de memoria.

## Cuándo usar

- Preguntan qué automatizaciones hay, qué está vivo, qué está roto o qué se solapa.
- El encargo abarca cron, GitHub Actions, hooks locales, servidores MCP, conectores, wrappers o integraciones de aplicación.
- Hay que saber qué se portó desde otro sistema de agentes y qué falta reconstruir.
- El espacio acumula varias formas de hacer lo mismo y hace falta una única vía canónica.

Para construir o reescribir la automatización después de la auditoría, `workflow-automation` y `automatizacion-procesos`; para el estado real del control de versiones y CI, `plugin-tool-github`; para el detalle de seguridad, `devsecops`.

## Reglas de entrada

- Empieza en solo lectura salvo que el usuario haya pedido arreglos de forma explícita.
- No fusiones ni borres superficies solapadas antes de tener la tabla de evidencia.
- No declares una herramienta viva porque un skill o un archivo de configuración la mencione.
- Si el estado es ambiguo, dilo; una auditoría incompleta presentada como completa no vale.

## Inventariar la superficie real

Lee lo que hay antes de teorizar:

- hooks del repositorio y scripts de hook locales.
- GitHub Actions y flujos programados.
- configuraciones MCP y servidores habilitados.
- integraciones respaldadas por conectores o aplicaciones.
- scripts wrapper y puntos de entrada de automatización propios del repo.

Agrupa por superficie:

| Superficie | Qué incluye |
|---|---|
| Runtime local | Hooks, scripts, tareas del agente |
| CI del repositorio | Workflows, flujos programados, bots |
| Sistemas externos conectados | Conectores, apps, servidores MCP |
| Mensajería y notificaciones | Avisos, webhooks de salida |
| Facturación y operación de clientes | Jobs de cobro, altas, soporte |
| Investigación y monitorización | Recolectores, alertas, informes |

## Clasificar por estado real

Marca cada automatización con una sola etiqueta de estado:

- configurada: existe la definición.
- autenticada: además tiene credenciales válidas.
- verificada recientemente: hay una ejecución o comprobación reciente.
- obsoleta o rota: existe pero falla o no se ejecuta desde hace tiempo.
- inexistente: se usa o se menciona, pero no está definida.

Después clasifica el problema:

- rotura activa.
- caída de autenticación.
- estado obsoleto.
- solape o redundancia.
- capacidad que falta.

Una misma superficie puede tener estado sano y problema de redundancia a la vez: son ejes distintos.

## Trazar la prueba

Cada afirmación importante necesita una fuente concreta:

- ruta de archivo.
- ejecución de workflow.
- log de hook.
- entrada de configuración.
- salida reciente de un comando.
- firma exacta del fallo.

Si no puedes citar la prueba, la afirmación baja a «sin verificar». No la maquilles con lenguaje seguro.

## Formato de salida

```text
SUPERFICIE ACTUAL
- automatizacion
- origen
- estado real
- prueba

HALLAZGOS
- rotura activa
- solape
- estado obsoleto
- capacidad que falta

RECOMENDACION
- conservar
- fusionar
- cortar
- arreglar despues

SIGUIENTE MOVIMIENTO
- skill / hook / workflow / via de aplicacion exacta que reforzar
```

## Terminar en conservar, fusionar, cortar o arreglar

Para cada superficie sospechosa o solapada, una sola decisión:

- conservar: es la vía canónica y está sana.
- fusionar: dos o más hacen lo mismo y una debe absorber a las demás.
- cortar: no aporta o duplica sin valor.
- arreglar después: aporta valor pero está roto; se anota con prioridad.

El valor está en reducir automatización ruidosa a una vía canónica, no en preservar cada camino histórico.

Prioriza siempre la rotura de alta señal antes que la redundancia de bajo valor: arreglar lo que nadie usa mientras el camino crítico está caído es un mal uso de la auditoría.

## Errores típicos

- Responder de memoria cuando el inventario se puede leer.
- Tratar «está en la configuración» como «funciona».
- Listar automatizaciones sin decir en qué estado están.
- Afirmar que algo está vivo sin una ejecución o un log que lo respalde.
- Fusionar o borrar antes de tener la tabla de evidencia.
- Arreglar redundancias menores mientras la ruta crítica sigue rota.
- Convertir una petición de inventario en una reescritura del repositorio.
- Mezclar estado y problema en una sola etiqueta.
- Omitir las automatizaciones que faltan y solo listar las que existen.
- Cerrar sin la recomendación de conservar, fusionar, cortar o arreglar.

## Checklist antes de entregar

1. ¿He leído la superficie real de cada tipo: hooks, CI, MCP, conectores y wrappers?
2. ¿Cada automatización aparece agrupada por superficie?
3. ¿Cada una lleva una única etiqueta de estado?
4. ¿Cada una lleva además su tipo de problema?
5. ¿Cada afirmación importante cita una prueba concreta?
6. ¿He marcado lo que quedó sin verificar en lugar de rellenarlo?
7. ¿Están identificadas las capacidades que faltan, no solo lo que existe?
8. ¿Cada superficie sospechosa tiene decisión de conservar, fusionar, cortar o arreglar?
9. ¿La rotura de alta señal está priorizada sobre la redundancia menor?
10. ¿He respetado el modo solo lectura si no se pidieron arreglos?
11. ¿La recomendación apunta a una sola vía canónica?
12. ¿He indicado el siguiente movimiento concreto?

## Continuar el trabajo

- `workflow-automation` para diseñar o rehacer la automatización elegida.
- `automatizacion-procesos` para el flujo de proceso y sus puntos de control.
- `plugin-tool-github` para workflows, CI y automatización del repositorio.
- `devsecops` para credenciales, permisos y exposición de los conectores.
- `descubrir-herramientas` cuando haya que localizar la herramienta adecuada antes de consolidar.
- `auditoria-de-codigo` si la raíz del fallo está en el código que ejecuta la automatización.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `automation-audit-ops-1783296138427` del repositorio
**affaan-m/everything-claude-code** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/everything-claude-code/HEAD/skills/automation-audit-ops/SKILL.md