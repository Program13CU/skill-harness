---
name: ataques-active-directory
description: "Seguridad autorizada de Windows y Active Directory: enumeración de identidades, Kerberoasting, AS-REP, delegación, ataques a AD CS (ESC1–ESC8), rutas de BloodHound, NTLM Relay y escalada de privilegios de dominio. Actívala en pruebas de penetración de dominio con alcance autorizado."
category: seguridad
tags: ["active-directory", "kerberos", "bloodhound", "adcs", "ntlm-relay"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# Seguridad de Windows / Active Directory

## Cuándo usar

- Pentest de dominio, Kerberoasting, AS-REP, delegación.
- Ataques de certificados AD CS (ESC1–ESC8, etc.).
- Rutas de ataque con BloodHound / SharpHound.
- NTLM Relay / autenticación forzada con Coercer.
- Escalada local hacia rutas de dominio (Potato, etc. como trampolín).

## Reglas de acción (ejecutar inmediatamente tras leer)

1. `NOW`: leer `../field-journal/precedent-pentest.md`.
2. `NOW`: **las pruebas de dominio/AD requieren alcance autorizado explícito** (incluido el DC, y si se permite envenenamiento/relay).
3. `NOW`: `case-init`; dejar por escrito `network_profile` y las acciones prohibidas.
4. `NEXT`: `tool-index` (impacket/certipy/bloodhound suelen instalarse a mano).
5. `ACT`: empezar por enumeración de identidades y grafo de BloodHound; no lanzar explotación destructiva primero.

## Relación con attack-chain

- **Multietapa desde Internet hasta el controlador de dominio** → el PRIMARY puede seguir siendo `attack-chain/`; esta skill es la **especialidad AD**.
- **Ya dentro del dominio y centrado en identidades** → PRIMARY = esta skill.

## Flujo de trabajo

### 1. Enumeración

```bash
# Ejemplos Impacket / nativo (requieren credenciales y autorización)
nxc smb <range> -u user -p pass
bloodhound-python -d domain.local -u user -p pass -c All -ns <DC>
```

### 2. Rutas habituales (primero el grafo, luego las armas)

- Kerberoast / AS-REP → cracking offline.
- Abuso de ACL (GenericAll/WriteDacl).
- Delegación (sin restricciones / restringida / basada en recursos).
- Plantillas AD CS mal configuradas → Certipy.
- Relay: LLMNR/NBT-NS + ntlmrelayx (confirmar autorización).

### 3. Credenciales y movimiento lateral

- `secretsdump` / `lsassy` / `mimikatz` (autorización estricta y limpieza posterior).
- PtH / PtT / golden ticket solo dentro del alcance de red team autorizado.
- Escribir evidencia en cada paso; las acciones de alto riesgo esperan confirmación del usuario.

## Cadena de herramientas

| Herramienta | Uso |
|------|------|
| BloodHound / SharpHound | Grafo de rutas |
| Certipy | AD CS |
| Impacket / NetExec | Movimiento lateral y enumeración |
| Rubeus / Mimikatz | Tickets y credenciales (autorizado) |
| Coercer / Responder | Autenticación forzada / envenenamiento |

## Referencias

- `references/ad-attack-paths.md`
- `../pentest-tools/references/network-attack-defense.md`
- `../attack-chain/`
- Semillas: `field-journal/seed-005_ad-certipy-esc1.md`, `seed-007_ntlm-relay-coercer.md`, `seed-013_kerberoasting-spn.md`

## Contexto de enrutado

**Ascendente**: MASTER R24.
**Descendente**: informe → `docs-generator`; investigación de EDR → `edr-bypass-re`.
**MUST NOT**: DCSync o golden ticket sin autorización contra producción.

## Autocomprobación antes de declarar completado

- [ ] ¿Primero grafo/enumeración y después explotación?
- [ ] ¿Se registraron comandos reproducibles y desensibilizados?
- [ ] ¿Se respetaron las prohibiciones del scope?
- [ ] ¿Checklist completado?

## Origen y licencia

Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/windows-ad/SKILL.md
Licencia: MIT.
