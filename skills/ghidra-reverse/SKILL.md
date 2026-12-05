---
name: ghidra-reverse
description: "Ingeniería inversa libre con Ghidra (GUI o headless): descompilación, referencias cruzadas, scripting y flujos opcionales con MCP de Ghidra cuando no hay IDA o se busca análisis por lotes. Actívala para revertir binarios con herramientas open source."
category: seguridad
tags: ["ghidra", "reverse-engineering", "headless", "descompilador"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# Ingeniería inversa con Ghidra

## Cuándo usar

- Entrada principal de reversing cuando no hay licencia de IDA.
- Análisis headless por lotes / descompilación en CI.
- Automatización con scripts de Ghidra (Java / Python Jython / PyGhidra).
- Integración con `binary-diff` / `patch-diff-exploit` mediante ghidriff.

## Reglas de acción (ejecutar inmediatamente tras leer)

1. `NOW`: leer `../field-journal/precedent-reverse.md`.
2. `NOW`: confirmar que se necesita **Ghidra** (sin IDA / preferencia open source / lotes headless).
3. `NEXT`: leer `../tool-index.md` para localizar las rutas de `ghidra` / `ghidra-mcp`.
4. `NEXT`: si falta la herramienta → bootstrap `ghidra-mcp` (si el manifest lo soporta) o instalar Ghidra manualmente según los pasos.
5. `ACT`: importar la muestra → análisis automático → exportar la descompilación de funciones clave.

## Reparto con IDA

| Necesidad | Prioridad |
|------|------|
| Deep dive con MCP de IDA ya montado | `ida-reverse/` |
| Open source / lotes / docencia | **esta skill** |
| Reconocimiento rápido solo CLI | `radare2/` |

## Flujo de trabajo

### 1. Proyecto y análisis automático

- Nuevo Project → Import del fichero → Analyze (analizadores por defecto).
- Registrar el resultado de identificación de lenguaje/compilador y la base.
- Marcar entrada, export table y xrefs de cadenas.

### 2. Funciones clave

- Remontar desde cadenas / APIs importadas.
- Restaurar el algoritmo en la ventana Decompile.
- Renombrar funciones/variables; escribir comentarios Plate.
- Si hace falta dinámico, pasar a Frida/GDB (capítulo dinámico de reverse-engineering).

### 3. Headless (lotes)

```bash
# La ruta de analyzeHeadless varía según la instalación: MUST tomarla de tool-index
analyzeHeadless /path/to/project Proj -import sample.bin -postScript ExportDecomp.py
```

### 4. MCP (si está configurado)

- Confirmar el puerto del MCP de Ghidra (habitual 8765; la referencia es `tool-index`).
- Usar las herramientas MCP para traer descompilación / xrefs; prohibido adivinar el puerto.

## Cadena de herramientas

| Herramienta | Uso | Bootstrap |
|------|------|------|
| Ghidra | Descompilador principal | Release manual / gestor de paquetes |
| ghidra-mcp | Puente para IA | capacidad de bootstrap `ghidra-mcp` |
| ghidriff | Diffing de parches | ver `patch-diff-exploit` |

## Referencias

- `references/ghidra-cheatsheet.md`
- `../ida-reverse/`, `../radare2/`, `../binary-diff/`

## Contexto de enrutado

**Ascendente**: MASTER R22.
**Descendente**: validación dinámica → Frida/GDB; explotación → `pwn-chain`.
**Hermana**: `ida-reverse` (deep dive comercial).

## Autocomprobación antes de declarar completado

- [ ] ¿Se usaron rutas reales de Ghidra/tool-index?
- [ ] ¿Se anotaron direcciones de función y renombrados?
- [ ] ¿Hay pasos reproducibles?
- [ ] ¿Checklist / journal completados?

## Origen y licencia

Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/ghidra-reverse/SKILL.md
Licencia: MIT.
