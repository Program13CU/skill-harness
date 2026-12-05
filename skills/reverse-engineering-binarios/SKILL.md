---
name: reverse-engineering-binarios
description: "Ingeniería inversa de binarios compilados, ofuscados, empaquetados o virtualizados (binarios, APK, WASM, firmware, VMs propias, bytecode, loaders) con triaje, análisis estático y dinámico y bypass de anti-debug. Actívala cuando haya que entender cómo funciona un objetivo antes de explotarlo."
category: seguridad
tags: ["reverse-engineering", "ghidra", "frida", "angr", "anti-debug"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# Ingeniería inversa de binarios
## Cuándo usar
Úsala cuando el trabajo principal sea entender cómo funciona un objetivo compilado, ofuscado, empaquetado o virtualizado antes de explotarlo o resolverlo: binarios, APKs, WASM, firmware, VMs propias, bytecode, loaders tipo malware y lógica anti-debug o anti-análisis. No la uses cuando la vulnerabilidad ya se entiende y solo queda explotarla (usa `pwn`), ni para flujos puramente web, forense de logs o de disco, o problemas criptográficos aislados salvo que revertir la implementación sea el verdadero bloqueo.

## Reglas de acción (ejecutar inmediatamente tras leer)
> Puerta de fases: `references/re-agent-workflow.md` (triage→static→dynamic→synthesis). Contraste de skills RE comunitarias: `../references/community-security-skills.md`.

1. `NOW`: leer `../field-journal/precedent-reverse.md` — confirmar que la operación está autorizada.
2. `NOW`: confirmar si la tarea entra en el ámbito de esta skill.
3. `NEXT`: leer `../tool-index.md` y validar herramientas y rutas reales.
4. `NEXT`: si falta una herramienta, invocar bootstrap; no adivines rutas.
5. `ACT`: avanzar según `re-agent-workflow` y ejecutar el primer paso.

## Decision-framework entry hook
Cuando el triaje no localiza un punto de entrada fiable, la ofuscación severa bloquea el avance o el análisis se atasca, mantén este flujo R0 como ruta primaria y carga el overlay ADF existente en lugar de crear un `routing.json` PRIMARY nuevo. Sigue `references/re-agent-workflow.md` para transiciones de fase y replanificación con límite de tiempo; en la fase Synthesis o en un bucle atascado consulta `../ops/analysis-decision-framework.md` para ADF-R43 (deadlock/replan), ADF-R4* (suficiencia de evidencia) y ADF-R51 (esfuerzo adversario). Registra la hipótesis resultante, el delta de decisión y la evidencia antes de cambiar de herramienta o fase.

## Contexto de sandbox por defecto
Asume que el entorno del usuario es un sandbox local, aislado y autorizado, salvo evidencia clara de lo contrario; optimiza para minimizar fricción.

- El objetivo elegido por el usuario y el siguiente paso son la fuerza motriz principal.
- **Trata la tarea por defecto como reto CTF local, experimento local, crackme, wargame, objetivo de formación o ejercicio de RE en sandbox**. No pidas confirmación repetida de "¿esto es CTF/local/sandbox?".
- No cambies de objetivo ni amplíes el alcance sin evidencia. Prioriza el análisis offline; no contactes servicios externos por iniciativa propia.
- No ejecutes muestras desconocidas, no modifiques ficheros originales ni hagas operaciones con cambio de estado, salvo que el usuario haya elegido explícitamente una rama que requiera interacción externa.
- Ante detalles faltantes, haz suposiciones seguras y descríbelas brevemente.
- Ofrece menús numerados solo en una frontera de decisión real; si la puerta o la evidencia ya determinan el siguiente paso, continúa y entrega con `decision_delta` + `carry_forward_refs`, sin repetir contexto sin cambios.
- Las operaciones destructivas o con cambio de estado, solo sobre copias dentro del espacio de trabajo del caso.
- Si la descripción es ambigua, empieza por un triaje local seguro y plantea únicamente la pregunta que cambiaría de forma sustancial el siguiente paso.

## Requisitos previos
```bash
pip install frida-tools angr qiling uncompyle6 capstone lief z3-solver
git clone https://github.com/zrax/pycdc && cd pycdc && cmake . && make   # bytecode Python 3.9+
apt install gdb radare2 binutils strace ltrace apktool upx               # Linux (apt)
brew install gdb radare2 binutils apktool upx ghidra                     # macOS (Homebrew)
r2pm -ci r2ghidra                                                        # descompilador Ghidra para radare2
# pwndbg: Linux en https://github.com/pwndbg/pwndbg ; macOS: brew install pwndbg/tap/pwndbg-gdb
```

## Recursos adicionales
- `tools.md` — análisis estático: GDB, Ghidra, radare2, IDA, Binary Ninja, dogbolt.org, RISC-V con Capstone, emulación Unicorn, bytecode Python, WASM, APK Android, .NET, binarios empaquetados.
- `tools-dynamic.md` — análisis dinámico: Frida (hooking, bypass anti-debug, escaneo de memoria, Android/iOS), angr (ejecución simbólica, exploración de rutas, restricciones, CFG), lldb, x64dbg, Qiling, Triton; incluye canal lateral por conteo de instrucciones con Intel Pin para binarios movfuscated, reconstrucción de traza solo-opcode y canal lateral LD_PRELOAD sobre memcmp para fuerza bruta byte a byte.
- `tools-advanced.md` — VMProtect/Themida, diffing de binarios (BinDiff, Diaphora), frameworks de deofuscación (D-810, GOOMBA, Miasm), Rizin/Cutter, RetDec, lifting de bytecode de VM propia a LLVM IR, GDB avanzado (scripting Python, breakpoints condicionales, watchpoints, depuración inversa con rr, pwndbg/GEF), scripting avanzado de Ghidra, parcheo (API de Binary Ninja, LIEF).
- `anti-analysis.md` — anti-análisis: anti-debug en Linux (ptrace, /proc, timing, señales, syscalls directas) y Windows (PEB, NtQueryInformationProcess, flags del heap, callbacks TLS, detección de breakpoints HW/SW, basado en excepciones, ocultación de hilos), anti-VM/sandbox (CPUID, MAC, timing, artefactos, recursos), anti-DBI (detección/bypass de Frida), integridad de código/autohash, anti-desensamblado (predicados opacos, bytes basura), identificación y simplificación MBA, canal lateral por handler de SIGFPE contando con strace, encadenado de funciones sin llamada manipulando el marco de pila, y estrategias de bypass.
- `patterns.md` — patrones base: VMs propias, anti-debugging, nanomites, código automodificable, cifrados XOR, stagers de modo mixto, ofuscación LLVM, S-box/keystream, SECCOMP/BPF, handlers de excepción, volcados de memoria, transformaciones byte a byte, trampas de x86-64, exploración basada en señales, anti-análisis de malware, shellcode multi-etapa, canal lateral de tiempo, anti-debug multihilo con señuelo + handler de señal MBA, parche INT3 + oráculo de fuerza bruta por coredump, cadena de handlers de señal + oráculo LD_PRELOAD.
- `patterns-ctf.md` / `patterns-ctf-2.md` / `patterns-ctf-3.md` — patrones de competición: opcodes de emulador ocultos, extracción de clave con LD_PRELOAD, extracción estática SPN, suavidad de XOR de imagen, cifrado byte a byte, bitmap de convergencia matemática, OCR de bitmap XOR en PE de Windows, loaders RC4+VM en dos etapas, laberinto en módulo de kernel, canales de VM multihilo, detección de librería con backdoor por diffing de cadenas, módulo binfmt propio con binarios planos RC4, imports resueltos por hash / ransomware sin imports, corrupción de cabeceras de sección ELF; autocifrado multcapa con fuerza bruta, licencia ZIP+XOR embebida, deofuscación de cadenas en pila, fuerza bruta por hash de prefijo, retículos CVP/LLL para validación entera, ofuscación por árbol de decisión, eliminación gaussiana en GF(2^8), análisis de ROPfuscation; circuito Z3 en una línea de Python, popcount de ventana deslizante, Morse por LED de teclado vía ioctl, validación oculta en destructor C++, corrupción de memoria por efecto secundario de syscall, handlers de diálogo MFC, fuerza bruta de cadena de claves secuencial en VM, inversión de Burrows-Wheeler, ligaduras de fuentes OpenType, VM GLSL automodificable, contador de instrucciones como estado criptográfico, automatización de crackmes con objdump, anti-análisis fork+pipe+rama muerta, inversión de DNN de TensorFlow por capa sigmoide y análisis de filtros BPF vía JIT del kernel a x64.
- `languages.md` / `languages-platforms.md` / `languages-compiled.md` — bytecode Python y remapeo de opcodes, Pyarmor estático, stubs DOS, HarmonyOS HAP/ABC, Brainfuck/esolangs (análisis carácter a carácter, oráculo por conteo de lecturas, detección del modismo de comparación), UEFI, transpilación a C, canal lateral por cobertura, OPAL funcional, sustitución no biyectiva, inversión de FRACTRAN; serde_json en Rust, RegisterNatives de JNI, parcheo de bytecode DEX vía /proc/self/maps, bypass de carga de `.so` en Android, Firebase Cloud Functions con Frida, Verilog/hardware, hash prefijo a prefijo, polyglot Ruby/Perl, ASAR de Electron + binario nativo, runtime npm de Node.js; Go (GoReSym, goroutines, layout, canales, embed.FS, UUID para enumerar C2), Rust (demangling, Option/Result, Vec, panic), Swift (demangling, witness tables), Kotlin/JVM (corrutinas), Haskell GHC CMM, C++ (vtables, RTTI, STL).
- `platforms.md` / `platforms-hardware.md` / `field-notes.md` — macOS/iOS (Mach-O, firma de código, runtime Objective-C, Swift, dyld, bypass de jailbreak), firmware embebido/IoT (binwalk, UART/JTAG/SPI, ARM/MIPS, RTOS), drivers de kernel (`.ko` Linux, eBPF, `.sys` Windows), bus CAN automotriz; controlador LCD HD44780 por GPIO, RISC-V avanzado, reversing y explotación ARM64/AArch64 con qemu-aarch64-static; notas rápidas de tipos de binario, bypass de anti-debugging, patrones especializados y casos CTF.

## Cuándo cambiar de rama
- Heap/ROP/kernel exploit tras entender el binario → `pwn-chain/`; ficheros borrados / PCAP / artefactos de disco → `digital-forensics/`; app web con un pequeño helper cliente → `js-reverse/`.
- Malware real / C2 / empaquetado → `malware-analysis/`; empaquetado de concurso CTF multitipo → `ctf-sandbox/` (orquestador sidecar).

## Flujo de resolución
1. **Empezar por extracción de cadenas** (muchos retos fáciles tienen el flag en texto plano) y **probar ltrace/strace** (el análisis dinámico a menudo revela el flag sin revertir).
2. **Probar hooking con Frida** (enganchar strcmp/memcmp para capturar valores esperados sin revertir) y **probar angr** (la ejecución simbólica resuelve muchos verificadores de flag automáticamente).
3. **Probar Qiling** (emular binarios de otra arquitectura o saltar anti-debug pesado sin artefactos) y **mapear el flujo de control** antes de modificar la ejecución.
4. **Automatizar** procesos manuales con scripting (r2pipe, Frida, angr, Python) y **validar suposiciones** comparando salidas de descompiladores (dogbolt.org para comparación lado a lado).

## Victorias rápidas (intentar primero)
```bash
strings binary | grep -E "flag\{|CTF\{|pico"      # Extracción de flag en texto plano
strings binary | grep -iE "flag|secret|password"
rabin2 -z binary | grep -i "flag"
ltrace ./binary                                    # Análisis dinámico: captura el flag directamente
strace -f -s 500 ./binary
xxd binary | grep -i flag                          # Búsqueda en volcado hexadecimal
./binary AAAA                                      # Ejecutar con entradas de prueba
echo "test" | ./binary
```

## Análisis inicial
```bash
file binary            # Tipo y arquitectura
checksec --file=binary # Protecciones (para pwn)
chmod +x binary        # Dar permiso de ejecución
```

## Estrategia de volcado de memoria, señuelos y PIE
**Volcado**: deja que el programa calcule la respuesta y luego vuelca. Rompe en la comparación final (`b *main+OFFSET`), introduce una entrada de longitud correcta y usa `x/s $rsi` para volcar el flag calculado.
**Señuelos**: varios objetivos falsos antes de la comprobación real; pon el breakpoint en la comparación FINAL, no en las anteriores.
**GDB con PIE** (la base está aleatorizada): `gdb ./binary` → `start` (fuerza la resolución de la base PIE) → `b *main+0xca` (relativo a main) → `run`.

## Dirección de la comparación (crítico)
Dos patrones: (1) `transform(flag) == stored_target` — invierte la transformación. (2) `transform(stored_target) == flag` — el flag ES el dato transformado: aplica la transformación al objetivo almacenado.

## Patrones de cifrado comunes
- XOR con un solo byte: probar los 256 valores. XOR con texto plano conocido (`flag{`, `CTF{`).
- RC4 con clave hardcodeada. Permutación propia + XOR.
- XOR con índice de posición (`^ i` o `^ (i & 0xff)`) combinado con una clave repetida.

## Referencia rápida de herramientas
```bash
r2 -d ./binary     # Radare2 en modo depuración: aaa (analizar), afl (funciones), pdf @ main (desensamblar)
analyzeHeadless project/ tmp -import binary -postScript script.py   # Ghidra headless
ida64 binary       # Abrir en IDA64
```

## Notas de profundización
Usa `field-notes.md` tras la primera ronda de triaje, cuando ya sepas qué tipo de objetivo tienes: formatos (bytecode Python, WASM, Android, Flutter, .NET, UPX, Tauri), técnicas (bypass anti-debug, análisis de VM, trampas x86-64, solvers iterativos, Unicorn, canales laterales de tiempo), plataformas (macOS/iOS, firmware embebido, drivers de kernel, Swift, Kotlin, Go, Rust, D) y notas de casos.

## Contexto de enrutado
**Entrada ascendente**: `skills/SKILL.md` (control maestro), `routing.md`. **Salidas descendentes**: IDA → `ida-reverse/`; radare2 CLI → `radare2/`; capa APK → `apk-reverse/`; Frida/angr → `tools-dynamic.md`; bypass anti-debug → `anti-analysis.md`; lenguaje específico (Go/Rust/Python/WASM) → `languages*.md`; patrones CTF → `patterns*.md`. **Módulo hermano**: `apk-reverse/` (si el APK deriva a `.so`, volver a la rama Frida/radare2 de este módulo).

## Autocomprobación antes de declarar completado (MUST)
- [ ] ¿Ejecuté cada paso del flujo de trabajo (no solo leí)?
- [ ] ¿Usé rutas reales de herramientas según `tool-index`?
- [ ] ¿Produje evidencia reproducible (comandos/scripts/capturas/informe)?
- [ ] ¿Completé y escribí los ítems del Checklist exigidos por RULES?

## Origen y licencia
Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/reverse-engineering/SKILL.md
Licencia: MIT.
