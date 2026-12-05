---
name: forense-digital
description: "Forense digital y respuesta a incidentes autorizada: análisis de volcados de memoria con Volatility, líneas de tiempo de disco, investigación de PCAP y triaje de artefactos de host con preservación de evidencia. Actívala al investigar un incidente o reconstruir qué ocurrió."
category: seguridad
tags: ["forense", "volatility", "pcap", "respuesta-a-incidentes"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# Forense digital y artefactos de IR

## Cuándo usar

- Análisis de volcados de memoria (Volatility 2/3).
- Líneas de tiempo de disco / E01 / ficheros en reposo.
- Trazabilidad de PCAP y reconstrucción de protocolos (combinable con `protocol-reverse/`).
- Artefactos de host: Prefetch, Shimcache, Event Log, historial de navegador.
- Extracción de IOC en respuesta a incidentes (combinable con `malware-analysis/` y `threat-hunting/`).

## Reglas de acción (ejecutar inmediatamente tras leer)

1. `NOW`: leer `../field-journal/precedent-pentest.md` o la autorización de IR de la organización.
2. `NOW`: confirmar que es **forense/trazabilidad** y no escaneo ofensivo.
3. `NOW`: abrir el caso; priorizar copias de solo lectura de la evidencia (protección contra escritura del medio original).
4. `NEXT`: consultar `tool-index`; Volatility y similares suelen instalarse a mano.
5. `ACT`: preservar hash → línea de tiempo → artefactos clave.

## Flujo de trabajo

### 1. Preservación

- Calcular SHA256; registrar zona horaria y comandos de adquisición.
- Trabajar sobre copias; el original solo lectura.
- Anotar la cadena de custodia en la línea de tiempo.

### 2. Memoria

```bash
vol -f mem.dmp windows.info
vol -f mem.dmp windows.pslist
vol -f mem.dmp windows.netscan
vol -f mem.dmp windows.cmdline
```

### 3. Artefactos de host

- Registros de eventos: Security / PowerShell / Sysmon.
- Persistencia: claves Run, servicios, tareas programadas, WMI.
- Rastros de ejecución: Amcache, Prefetch, BAM.

### 4. Red

- Estadísticas de sesiones y DNS con `tshark`.
- Exportar flujos sospechosos → `protocol-reverse` o análisis de C2 de malware.

## Cadena de herramientas

| Herramienta | Uso |
|------|------|
| Volatility 3 | Memoria |
| Timeline Explorer / Plaso | Supertimeline |
| tshark | PCAP |
| Conjunto de herramientas de Eric Zimmerman | Artefactos Windows |
| Autopsy / FTK Imager | Disco |

## Referencias

- `references/forensics-triage.md`
- `../malware-analysis/`, `../threat-hunting/`, `../protocol-reverse/`

## Contexto de enrutado

**Ascendente**: MASTER R25.
**Descendente**: profundizar en muestras maliciosas → `malware-analysis`; reglas → `threat-hunting`.

## Autocomprobación antes de declarar completado

- [ ] ¿Se preservaron hashes y estrategia de copias?
- [ ] ¿La línea de tiempo es reproducible/verificable?
- [ ] ¿Los IOC están desensibilizados y clasificados?
- [ ] ¿Checklist completado?

## Origen y licencia

Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/digital-forensics/SKILL.md
Licencia: MIT.
