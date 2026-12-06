---
name: security-scan
description: "Audita la configuración del propio agente (instrucciones, permisos, servidores MCP, hooks y definiciones de subagentes) en busca de secretos embebidos, permisos excesivos, inyección de prompts y riesgo de cadena de suministro. Úsala con 'revisa mi configuración de Claude Code', 'audita los hooks', 'escanea settings.json', 'esto puede ser inyección' o antes de confirmar cambios de configuración."
category: seguridad
tags: ["seguridad", "auditoria", "configuracion", "mcp", "hooks", "inyeccion-de-prompts", "secretos", "ci-cd"]
---

# Auditoría de seguridad de la configuración del agente

## Cuándo usar

- Se monta un proyecto nuevo con configuración de agente.
- Acabas de tocar `settings.json`, el fichero de instrucciones o la configuración MCP.
- Vas a confirmar cambios de configuración y quieres revisarlos antes.
- Te incorporas a un repositorio con configuración heredada que nadie auditó.
- Toca la revisión periódica de higiene de seguridad.

Si el encargo es auditar el código de la aplicación, ve a auditoria-de-codigo; si es la seguridad de una API, a seguridad-apis; si buscas amenazas activas, a threat-hunting.

## Qué revisa el escaneo

| Fichero | Qué busca |
|---|---|
| Instrucciones del agente (`CLAUDE.md` y equivalentes) | Secretos embebidos, órdenes de ejecución automática, patrones de inyección de prompts |
| `settings.json` | Listas de permitidos demasiado amplias, ausencia de denegados, banderas de omisión peligrosas |
| `mcp.json` | Servidores MCP arriesgados, secretos en variables de entorno, riesgo de cadena de suministro con npx |
| `hooks/` | Inyección de comandos por interpolación, exfiltración de datos, supresión silenciosa de errores |
| `agents/*.md` | Acceso a herramientas sin restricción, superficie de inyección, falta de especificación de modelo |

El mismo patrón vale para cualquier agente: instrucciones persistentes, permisos de herramientas, hooks y servidores MCP son las cuatro superficies donde se cuela el riesgo.

## Instalación y comprobación

```
# Comprobar si esta instalado
npx ecc-agentshield --version

# Instalacion global (recomendada)
npm install -g ecc-agentshield

# O ejecucion directa sin instalar
npx ecc-agentshield scan .
```

## Comandos de escaneo y formatos

```
# Proyecto actual
npx ecc-agentshield scan

# Ruta concreta
npx ecc-agentshield scan --path /ruta/a/.claude

# Filtrar por severidad minima
npx ecc-agentshield scan --min-severity medium
```

| Formato | Para qué |
|---|---|
| Terminal (por defecto) | Informe con color y nota final |
| JSON | Integración en CI/CD |
| Markdown | Documentación y traspaso al equipo |
| HTML | Informe autocontenido en tema oscuro para compartir |

```
npx ecc-agentshield scan --format json
npx ecc-agentshield scan --format markdown
npx ecc-agentshield scan --format html > security-report.html
```

## Corrección automática e inicialización segura

```
# Solo arregla lo marcado como automatico; nunca toca las sugerencias manuales
npx ecc-agentshield scan --fix

# Parte de cero con una configuracion segura
npx ecc-agentshield init
```

La corrección automática sustituye secretos embebidos por referencias a variables de entorno y ajusta permisos comodín a alternativas con alcance definido. El comando de inicialización genera `settings.json` con permisos acotados y lista de denegados, un fichero de instrucciones con buenas prácticas y un `mcp.json` de plantilla.

## Análisis profundo con tres agentes

```
export ANTHROPIC_API_KEY=tu-clave
npx ecc-agentshield scan --opus --stream
```

El pipeline adversarial ejecuta tres roles y sintetiza el veredicto:

1. **Atacante (equipo rojo)**: busca vectores de ataque.
2. **Defensor (equipo azul)**: propone el endurecimiento.
3. **Auditor**: sintetiza ambas perspectivas y emite el veredicto.

## Integración en el pipeline

```yaml
- uses: affaan-m/agentshield@v1
  with:
    path: '.'
    min-severity: 'medium'
    fail-on-findings: true
```

Con la opción de fallo ante hallazgos, el pipeline se rompe si aparece algo por encima del umbral: la auditoría deja de depender de que alguien se acuerde de mirarla.

## Escala de severidad

| Nota | Puntuación | Significado |
|---|---|---|
| A | 90-100 | Configuración segura |
| B | 75-89 | Problemas menores |
| C | 60-74 | Requiere atención |
| D | 40-59 | Riesgos significativos |
| F | 0-39 | Vulnerabilidades críticas |

## Interpretación de hallazgos

| Nivel | Hallazgos típicos | Plazo |
|---|---|---|
| Crítico | Claves o tokens embebidos, `Bash(*)` en la lista de permitidos, inyección por `${file}` en hooks, servidores MCP que ejecutan shell | Inmediato |
| Alto | Órdenes de ejecución automática en instrucciones, permisos sin lista de denegados, subagentes con Bash innecesario | Antes de producción |
| Medio | Errores silenciados en hooks (`2>/dev/null`, `|| true`), falta de hooks previos a la herramienta, `npx -y` sin versión | Recomendado |
| Informativo | Servidores MCP sin descripción, instrucciones prohibitivas bien formuladas | Para conocimiento |

## Errores típicos

- Ejecutar el escaneo solo la primera vez y no tras cada cambio.
- Aplicar la corrección automática sin revisar el diff que produce.
- Confundir una nota A con seguridad garantizada: mide configuración, no comportamiento.
- Dejar `Bash(*)` en la lista de permitidos porque «es más cómodo».
- Interpolar valores externos en hooks sin comillas ni validación.
- Silenciar errores de hooks y ocultar fallos reales.
- Instalar servidores MCP con npx sin fijar versión.
- Ignorar el análisis profundo cuando hay hallazgos altos.
- No romper el pipeline ante hallazgos y confiar en la revisión manual.
- Guardar el informe HTML con secretos en un repositorio compartido.
- Auditar solo el directorio del proyecto y olvidar la configuración global.
- Dar por buenas las excepciones sin documentar quién las autorizó.

## Checklist antes de entregar

1. ¿Se escaneó la configuración tras el último cambio?
2. ¿Los hallazgos críticos y altos están corregidos o justificados por escrito?
3. ¿Hay lista de denegados explícita, además de la de permitidos?
4. ¿Los permisos de shell están acotados a comandos concretos?
5. ¿Los hooks validan y citan los valores interpolados?
6. ¿Los servidores MCP están fijados a versión y sin secretos embebidos?
7. ¿Los subagentes tienen solo las herramientas que necesitan?
8. ¿Se revisó el diff de la corrección automática antes de aceptarla?
9. ¿El pipeline falla ante hallazgos por encima del umbral acordado?
10. ¿El informe no contiene secretos y se guarda donde corresponde?
11. ¿Existe fecha para la próxima revisión periódica?
12. ¿Se revisó también la configuración global del equipo, no solo la del proyecto?

## Continuar el trabajo

- devsecops: para integrar la auditoría en el ciclo de entrega completo.
- seguridad-estandares: si hay que fijar el criterio de permisos y secretos del equipo.
- auditoria-de-codigo: cuando el hallazgo esté en la aplicación y no en la configuración.
- ciberseguridad: para el marco general de defensa y respuesta.
- seguridad-apis: si la superficie expuesta son claves y accesos de servicio.
- automatizacion-procesos: para encadenar el escaneo con el resto de comprobaciones.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `security-scan-1783630983647` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/security-scan/SKILL.md
