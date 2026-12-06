---
name: evm-gas-optimization
description: "Optimiza el consumo de gas de contratos inteligentes EVM con criterio medido: empaquetado de storage, memoria frente a calldata, aritmética sin comprobación, bucles, errores personalizados, ensamblador Yul y operaciones por lotes. Úsala cuando pidan 'reduce el gas de este contrato', 'por qué esta función cuesta 200k', 'compara el gas antes y después' o 'merece la pena bajar a assembly'."
category: web3-cripto
tags: ["solidity", "evm", "gas", "yul", "foundry", "optimizacion", "contratos"]
---

# Optimización de gas en contratos EVM

Regla de oro: primero se mide, después se optimiza. Sin una referencia de gas no hay forma de saber si el cambio sirve o solo complica el código.

## Cuándo usar

- Una función del contrato cuesta más de lo razonable y hay que abaratarla.
- Hay que decidir entre `memory` y `calldata`, o si conviene bajar a Yul en una ruta crítica.
- Se quiere comparar dos implementaciones por gas antes de elegir.
- Se prepara un despliegue donde el coste por transacción del usuario importa.
- Si el encargo es auditar seguridad y no coste, usa `auditoria-de-codigo` o `seguridad-estandares`. Si es escribir el contrato desde cero, `web3-tokens`.

## Medir antes de tocar

```bash
forge test --gas-report      # informe de gas por funcion
forge snapshot               # guarda una instantanea de gas
forge snapshot --check       # compara contra la instantanea
```

- Guarda la instantánea antes de cambiar nada; es la única referencia válida.
- Mide la ruta completa, no solo la función: el coste real incluye las llamadas que hace.
- El gas de despliegue también cuenta: empaquetar y acortar el bytecode abarata publicar el contrato.

## Empaquetado de storage

Cada slot son 32 bytes. El compilador llena slots con campos consecutivos que quepan juntos.

```solidity
// MAL: 3 slots
contract BadPacking {
    uint128 a;  // slot 0
    uint256 b;  // slot 1: no cabe con a
    uint128 c;  // slot 2
}

// BIEN: 2 slots
contract GoodPacking {
    uint128 a;  // slot 0, bytes 0-15
    uint128 c;  // slot 0, bytes 16-31
    uint256 b;  // slot 1
}
```

- Ahorro de referencia: unos 20 000 gas por cada `SSTORE` evitado.
- Un `SSTORE` en frío cuesta 20 000 gas; en caliente, 2 900 gas.
- Agrupa en una sola escritura de struct empaquetada los campos que se actualizan a la vez.
- Para consultas por clave usa un `mapping` (O(1), un `SLOAD`) en vez de recorrer un array (O(n), un `SLOAD` por iteración).

## Memoria frente a calldata

```solidity
// MAL: copia el array a memoria
function processArray(uint256[] memory data) external {}

// BIEN: lee directamente de calldata
function processArray(uint256[] calldata data) external {}
```

- Ahorro de referencia: unos 60 gas por cada 32 bytes que no se copian.
- Usa `memory` solo si necesitas modificar el contenido; para leer cadenas o bytes sin tocarlos, `calldata`.

## Aritmética y bucles

```solidity
// MAL: comprobacion de desbordamiento en cada suma
for (uint256 i = 0; i < arr.length; i++) {
    sum += arr[i];
}

// BIEN: sin comprobacion cuando el desbordamiento es imposible
uint256 length = arr.length;
for (uint256 i = 0; i < length;) {
    unchecked {
        sum += arr[i];
        ++i;
    }
}
```

- `unchecked` ahorra del orden de 40 gas por operación, pero solo si el desbordamiento es demostrablemente imposible.
- Cachea `arr.length` en una variable local: evita un `SLOAD` por iteración (100-2 100 gas según el caso).
- `++i` cuesta unos 5 gas menos por iteración que `i++`.

## Errores personalizados

```solidity
// MAL: mensaje de cadena
require(balance >= amount, "Insufficient balance");

// BIEN: error personalizado (Solidity 0.8.4+)
error InsufficientBalance(uint256 available, uint256 required);
if (balance < amount) revert InsufficientBalance(balance, amount);
```

- El selector del error personalizado cuesta un valor fijo de unos 24 gas; un mensaje de cadena añade unos 50 gas por carácter más expansión de memoria.
- Los errores personalizados además devuelven datos estructurados, útiles para el cliente.

## Ensamblador y Yul

Reserva Yul para rutas calientes y para lo que Solidity no expresa bien.

```solidity
function getBalance(address account) external view returns (uint256 bal) {
    assembly {
        bal := balance(account)
    }
}
```

- El ensamblador desactiva comprobaciones del compilador: cada línea necesita justificación y prueba.
- Nunca metas Yul en una ruta que maneje fondos sin una revisión aparte.

## Operaciones por lotes

- `multicall` (`delegatecall` por elemento) reparte el coste fijo de la transacción (21 000 gas) entre varias operaciones.
- Un `batchTransfer` reduce los `SLOAD` del estado del token frente a N transferencias sueltas.
- Ojo con el límite de gas del bloque: un lote demasiado grande falla entero.

## Resumen y herramientas

| Técnica | Ahorro de referencia | Riesgo |
|---|---|---|
| Empaquetado de storage | 20 000 gas por slot | bajo |
| `calldata` en vez de `memory` | 60 gas por 32 bytes | bajo |
| Aritmética `unchecked` | 40 gas por operación | medio |
| Errores personalizados | 50+ gas por error | bajo |
| Cachear lecturas de storage | 100-2 100 gas | bajo |
| Ensamblador / Yul | variable | alto |

- Foundry: `forge test --gas-report`, `forge snapshot` (github.com/foundry-rs/foundry).
- Hardhat Gas Reporter: informes de gas en la suite de Hardhat.
- evm.codes: coste de cada opcode.
- Optimizador de Solidity: número de pasadas y `viaIR` en la configuración del compilador.

## Errores típicos

- Optimizar sin instantánea previa y no poder demostrar la mejora.
- Usar `unchecked` en una resta donde el resultado sí puede ser negativo.
- Empaquetar campos que se escriben en transacciones distintas: el ahorro desaparece.
- Cambiar `memory` por `calldata` en una función que modifica el array.
- Meter Yul en todas partes y perder legibilidad sin ganar gas medible.
- Cambiar la semántica (por ejemplo el orden de las comprobaciones) por ahorrar gas.
- Olvidar que `delegatecall` en un `multicall` comparte contexto y storage.
- Medir con un array de longitud 1 y extrapolar a producción.

## Checklist antes de entregar

1. ¿Existe una instantánea de gas previa al cambio?
2. ¿El informe `--gas-report` muestra la mejora en la función objetivo?
3. ¿Cada `unchecked` está justificado con un argumento de rango?
4. ¿El empaquetado de storage respeta el orden real de escritura?
5. ¿Los errores personalizados sustituyen a los mensajes de cadena?
6. ¿El Yul introducido pasa los mismos tests que la versión en Solidity?
7. ¿Los tests de corrección siguen en verde después de optimizar?
8. ¿Hay un comentario por cada truco de gas no evidente?

## Continuar el trabajo

- `web3-tokens`: para el diseño del contrato y de sus estructuras de datos.
- `auditoria-de-codigo`: revisión de seguridad del contrato optimizado.
- `seguridad-estandares`: patrones que no se pueden romper por ahorrar gas.
- `criptomonedas`: contexto de costes y comisiones de red.
- `estandares-typescript`: para el cliente que consume el contrato con viem o ethers.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `evm-gas-optimization` del repositorio
**a5c-ai/babysitter** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/a5c-ai/babysitter/HEAD/library/specializations/cryptography-blockchain/skills/gas-optimization/SKILL.md