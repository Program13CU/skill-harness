---
name: threat-hunting
description: "Caza de amenazas en equipo azul e ingeniería de detección: hipótesis de ataque, consultas SIEM, reglas Sigma/YARA, ajuste de falsos positivos y validación de detecciones. Actívala al buscar actividad maliciosa no detectada o al convertir IOC en detecciones."
category: seguridad
tags: ["threat-hunting", "sigma", "yara", "siem", "deteccion"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# Caza de amenazas e ingeniería de detección

## Cuándo usar

- Caza de amenazas guiada por hipótesis (hypothesis-driven).
- Ingeniería de detección con Sigma / YARA.
- Ajuste de alertas y análisis de falsos positivos.
- Con `malware-analysis/`: IOC del lado de la muestra → detección operativa en esta skill.
- Con `digital-forensics/`: artefactos del caso → caza lateral.

## Reglas de acción (ejecutar inmediatamente tras leer)

1. `NOW`: confirmar autorización de equipo azul/caza y alcance de fuentes de datos (SIEM, exportaciones EDR).
2. `NOW`: definir la hipótesis antes de consultar datos; evitar cazar alertas sin criterio.
3. `NEXT`: fijar herramientas y forma de acceso a los datos.
4. `ACT`: hipótesis → consulta → verificación → regla.

## Flujo de trabajo

### 1. Construir la hipótesis

```
Ejemplo: el atacante usa living-off-the-land para movimiento lateral
→ Fuentes de datos: Sysmon 1/3/10, Windows Security 4624/4648
→ Criterio de éxito: descubrir un proceso padre anómalo o un origen de log de cuenta poco común
```

### 2. Consulta y apilamiento (stacking)

- Línea base: franjas horarias y hosts de comportamiento normal de administradores.
- Anomalías: servicios nuevos, PowerShell codificado, salidas de red anómalas.
- Correlación: misma cuenta en varios hosts en poco tiempo.

### 3. Regla

```yaml
# El esqueleto Sigma está en malware-analysis; esta skill enfatiza:
# - superficie de falsos positivos
# - mapeo de campos de la fuente de datos
# - enlace al playbook de respuesta
```

### 4. Validación

- Pruebas atómicas (Atomic Red Team) solo en laboratorio autorizado.
- Replay de logs históricos para validar la recolección (recall).

## Cadena de herramientas

| Herramienta | Uso |
|------|------|
| Sigma CLI / sigmac | Conversión de reglas |
| YARA | Ficheros/memoria |
| SIEM (ELK/Splunk, etc.) | Consultas |
| osquery | Caza en endpoint |
| Atomic Red Team | Validación de detecciones (laboratorio) |

## Referencias

- `references/hunting-loop.md`
- `../malware-analysis/references/yara-sigma-rules.md`
- `../digital-forensics/`

## Contexto de enrutado

**Ascendente**: MASTER R27.
**Descendente**: intrusión confirmada → `forensics`; muestra maliciosa → `malware-analysis`.
**MUST NOT**: ejecutar simulación de ataque en producción sin autorización.

## Autocomprobación antes de declarar completado

- [ ] ¿Hay hipótesis y conclusión explícitas?
- [ ] ¿Las reglas indican falsos positivos y fuente de datos?
- [ ] ¿Checklist completado?

## Origen y licencia

Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/threat-hunting/SKILL.md
Licencia: MIT.
