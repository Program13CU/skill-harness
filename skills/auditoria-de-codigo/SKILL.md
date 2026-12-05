---
name: auditoria-de-codigo
description: "Auditoría de seguridad de código fuente autorizada con SAST: modelo de amenazas, Semgrep/CodeQL/Bandit/gosec, búsqueda de APIs peligrosas, inyecciones, fallos de autorización y criptografía mal usada, con verificación manual y propuesta de arreglo. Actívala al revisar un repositorio o un diff."
category: seguridad
tags: ["code-audit", "sast", "semgrep", "codeql", "revision-de-codigo"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# Auditoría de seguridad de código fuente

## Cuándo usar

- Auditoría caja blanca, revisión de seguridad de PR/diffs.
- SAST con Semgrep / CodeQL / Bandit / gosec, etc.
- APIs peligrosas, puntos de inyección, falta de autorización, uso incorrecto de criptografía.
- Reparto con `supply-chain-security/`: esta skill se centra en la **lógica del código propio**; la cadena de suministro en dependencias y pipelines.

## Reglas de acción (ejecutar inmediatamente tras leer)

1. `NOW`: leer `../field-journal/precedent-pentest.md` o la autorización de auditoría de código.
2. `NOW`: confirmar que hay **acceso a código fuente/repositorio** (sin fuente y solo binario → pasar a la skill de RE).
3. `NOW`: fijar el stack de lenguaje y el alcance (directorio/servicio/diff del PR).
4. `NEXT`: `tool-index`; semgrep y compañía.
5. `ACT`: boceto de modelo de amenazas → escaneo automático → verificación manual.

## Flujo de trabajo

### 1. Alcance y modelo de amenazas

- Fronteras de confianza: entrada de usuario, ficheros, deserialización, SSRF, middleware de autorización.
- Activos de alto valor: autenticación, pagos, panel de administración, manejo de claves.

### 2. Escaneo automático

```bash
semgrep --config auto .
# O el paquete de reglas del proyecto
semgrep --config p/owasp-top-ten .
```

### 3. Verificación manual (MUST)

- Cada hallazgo del SAST: ¿es alcanzable? ¿es explotable? ¿es falso positivo?
- Autorización: IDOR/privilegios excesivos, falta de comprobación, aislamiento multiinquilino incorrecto.
- Inyección: SQL / comandos / plantillas / LDAP.
- Criptografía: claves hardcodeadas, ECB, crypto casera.

### 4. Entregable

- Finding: ubicación + flujo de datos + PoC + recomendación de arreglo.
- Opcionalmente, numeración ATT&CK / CWE.

## Cadena de herramientas

| Herramienta | Lenguaje/escenario |
|------|-----------|
| Semgrep | Reglas rápidas multilenguaje |
| CodeQL | Flujo de datos profundo (GitHub) |
| Bandit | Python |
| gosec / staticcheck | Go |
| SpotBugs / FindSecBugs | Java |

## Referencias

- `references/sast-review-checklist.md`
- `../supply-chain-security/`, `../api-security/`, `../llm-security/` (código de agentes)

## Contexto de enrutado

**Ascendente**: MASTER R26.
**Rol**: `ops/role-map.md` cae.
**Descendente**: vulnerabilidades en dependencias → `supply-chain`; validación en runtime → `pentest-tools`.

## Autocomprobación antes de declarar completado

- [ ] ¿Se verificó manualmente en lugar de pegar solo la salida del escáner?
- [ ] ¿Incluye recomendaciones de arreglo?
- [ ] ¿Está limitado al repositorio autorizado?
- [ ] ¿Checklist completado?

## Origen y licencia

Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/code-audit/SKILL.md
Licencia: MIT.
