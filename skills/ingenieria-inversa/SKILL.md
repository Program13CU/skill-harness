---
name: ingenieria-inversa
description: "Analiza binarios y aplicaciones compiladas de forma estatica y dinamica con Ghidra, objdump, radare2 y x64dbg: identificar funciones, reconstruir algoritmos, localizar checks y documentar hallazgos. Usala cuando el codigo fuente no esta disponible y hay que entender que hace realmente un ejecutable."
category: seguridad
tags: ["ghidra", "radare2", "x64dbg", "reverse engineering", "binarios", "malware"]
---

# Ingenieria inversa de aplicaciones

## Cuando usar
- Hay que entender un binario sin fuentes (PE, ELF, .so, .dll).
- Hay que localizar y entender una comprobacion (licencia, serial, integridad).
- Se analiza una muestra sospechosa de forma controlada.
- Hay que reconstruir un algoritmo para interoperar.

## Entorno recomendado
- **Ghidra** (gratis, decompilador): analisis estatico principal.
- **x64dbg** (Windows): depuracion dinamica, breakpoints, parcheo en memoria.
- **radare2 / Cutter**: rapido para triage y scripting.
- **Detect It Easy (DIE)**: que empaquetador/compilador tiene.
- **PE-bear / CFF Explorer**: cabeceras, secciones, imports.
- **Proceso aislado**: maquina virtual sin red para muestras no confiables.

## Metodologia
1. **Identifica**: `DIE` → arquitectura, compilador, packer. Si esta empaquetado (UPX,
   Themida), desempaqueta antes de analizar.
2. **Triage estatico**: `strings -n 8`, imports/symbols, entropia por seccion.
   `objdump -d` o `r2 -A` para una primera vista.
3. **Carga en Ghidra**: analisis completo, renombra `main`, `WinMain` o el entry real
   (no el stub de CRT).
4. **Mapea el flujo**: sigue el grafo de llamadas desde el entry hasta la logica de negocio;
   en apps grandes empieza por los strings interesantes (mensajes de error, URLs, claves).
5. **Dinamico**: x64dbg con breakpoints en `MessageBoxA`, `CreateFileW`, `RegOpenKey`,
   `send`/`recv`. Compara lo que ves con lo que decompilaste.
6. **Documenta**: por cada funcion relevante, nombre, firma inferida, que hace y evidencia.

## Tecnicas clave
- **Reconstruir un check**: localiza la comparacion (`cmp`/`test` + salto condicional),
  entiende que se compara y verifica con un valor conocido.
- **Algoritmos de cifrado**: busca tablas de 256 bytes y constantes magicas (AES S-box,
  CRC32, MD5 IV). Ghidra + FindCrypt o `r2` + plugins.
- **Anti-debug**: `IsDebuggerPresent`, `NtQueryInformationProcess`, `rdtsc`. Parchea la
  rama o usa la opcion de x64dbg que oculta el debugger.
- **Ofuscacion**: renombra a medida que entiendes; los nombres temporales `FUN_0040a120`
  se vuelven inmanejables.
- **.NET / Java**: usa dnSpy o jadx antes de bajar a bajo nivel.

## Ghidra en modo headless (util para lotes)
```bat
analyzeHeadless.bat <carpeta-de-trabajo>\ghidra_proj Proj -import muestra.exe ^
  -postScript ExportDecomp.java -scriptPath <carpeta-de-trabajo>\scripts -deleteProject
```
- Con `pyghidra` puedes consultar funciones y descompilados desde Python.

## Reglas
- **Nunca ejecutes una muestra desconocida fuera de una VM aislada y sin red.**
- Guarda hashes (SHA-256) y capturas de cada hallazgo: el informe debe ser reproducible.
- Distingue **observacion** (esto hace) de **inferencia** (creo que hace). Marca la confianza.
- No distribuyas parches de software de terceros; documenta el fallo y notifica.

## Documento de salida
```
Muestra: nombre, sha256, tamano, compilador/packer
Superficie: entradas, red, ficheros, registro
Hallazgos: por funcion — direccion, nombre propuesto, descripcion, evidencia
Conclusion: comportamiento resumido + riesgo
Anexos: strings relevantes, imports sospechosos, IOCs
```

## Errores tipicos
- Analizar un binario empaquetado y perderse en el stub del unpacker.
- Confundir `FUN_` renombradas a mano con simbolos reales.
- No comparar estatico con dinamico: el decompilador miente con optimizaciones.
- Ejecutar la muestra en el equipo de trabajo.

## Referencias
- Ghidra: https://ghidra-sre.org/
- x64dbg: https://x64dbg.com/
- radare2 book: https://book.radare.org/