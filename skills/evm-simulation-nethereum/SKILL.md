---
name: evm-simulation-nethereum
description: "Simula transacciones de Ethereum en local con Nethereum.EVM desde .NET y C#: previsualiza cambios de estado y de saldo, decodifica el árbol de llamadas y los eventos, extrae transferencias de tokens, descifra motivos de reversión y desensambla bytecode. Actívala con 'simula esta transacción', 'por qué revertiría', 'traza las llamadas internas' o 'analiza este bytecode'."
category: web3-cripto
tags: ["ethereum", "evm", "nethereum", "csharp", "simulacion", "bytecode", "web3"]
---

# Simulación de EVM con Nethereum

Nethereum.EVM es una máquina virtual de Ethereum completa que se ejecuta dentro
del proceso .NET y ejecuta bytecode en local contra el estado real de la cadena.
Es la base de la previsualización de transacciones de la cartera, de DevChain,
de CoreChain y del depurador de Solidity.

## Cuándo usar

- Previsualizar una transacción y sus cambios de saldo antes de firmarla.
- Entender qué contratos y funciones se invocan en una transacción compleja.
- Decodificar por qué falló: errores personalizados, mensajes de `require` y
  códigos de pánico.
- Probar transferencias y aprobaciones de ERC-20, incluidos los tokens con
  comisión por transferencia.
- Ejecutar, depurar o desensamblar bytecode de EVM.

Si el objetivo es interactuar con la cadena desde TypeScript, usa
`viem-ethereum-development`; si es el coste del gas, `evm-gas-optimization`; si
es la lógica de contratos y tokens, `web3-tokens`.

## Paquetes necesarios

```bash
dotnet add package Nethereum.EVM           # simulador, ejecutor, decodificador
dotnet add package Nethereum.EVM.Contracts # simulador de contratos ERC-20
dotnet add package Nethereum.Web3          # conexion RPC para leer el estado
```

## Canalización de simulación

El patrón principal: conectar con el estado real, construir el contexto de
ejecución, ejecutar y extraer los cambios.

```csharp
var web3 = new Web3("https://mainnet.infura.io/v3/YOUR_KEY");
var blockNumber = await web3.Eth.Blocks.GetBlockNumber.SendRequestAsync();
var block = await web3.Eth.Blocks.GetBlockWithTransactionsHashesByNumber
    .SendRequestAsync(blockNumber);

var nodeDataService = new RpcNodeDataService(web3.Eth, new BlockParameter(blockNumber));
var executionState = new ExecutionStateService(nodeDataService);

var ctx = new TransactionExecutionContext
{
    Mode = ExecutionMode.Call,          // simula sin pagar gas
    Sender = "0xYourAddress",
    To = "0xContractAddress",
    Data = calldata.HexToByteArray(),
    GasLimit = 10_000_000,
    Value = BigInteger.Zero,
    GasPrice = block.BaseFeePerGas.Value + 1_000_000_000,
    MaxFeePerGas = block.BaseFeePerGas.Value + 1_000_000_000,
    MaxPriorityFeePerGas = 1_000_000_000,
    Nonce = BigInteger.Zero,
    IsEip1559 = true,
    BlockNumber = (long)blockNumber.Value,
    Timestamp = (long)block.Timestamp.Value,
    BaseFee = block.BaseFeePerGas.Value,
    BlockGasLimit = 30_000_000,
    ExecutionState = executionState,
    TraceEnabled = true
};

var executor = new TransactionExecutor(HardforkConfig.Default);
var execResult = await executor.ExecuteAsync(ctx);

var decoder = new ProgramResultDecoder(abiStorage);
var decoded = decoder.Decode(execResult, callInput, chainId);

var stateChanges = new StateChangesExtractor()
    .ExtractFromDecodedResult(decoded, executionState, "0xCurrentUserAddress");
```

Fija el número de bloque de forma explícita: simular contra el bloque actual sin
fijarlo da resultados que no se pueden reproducir diez minutos después.

## Clases clave

| Clase | Para qué |
|---|---|
| `TransactionExecutor` y `TransactionExecutionContext` | Ejecutar con la lógica completa de gas y comisiones, a partir de emisor, destino, calldata, bloque y estado. |
| `TransactionExecutionResult` | Salidas: éxito, gas usado, registros, trazas y datos de retorno. |
| `HardforkConfig` | Presets Cancun, Prague y Default. |
| `ProgramResultDecoder` y `DecodedProgramResult` | Convertir el resultado bruto en árbol de llamadas, eventos, errores y reversión. |
| `DecodedCall` y `DecodedLog` | Emisor, destino, función, parámetros, llamadas internas; contrato, evento y parámetros. |
| `StateChangesExtractor`, `StateChangesResult` y `BalanceChange` | Cambios de saldo con tipo, importe y dirección del token. |
| `EVMSimulator`, `Program` y `EVMDebuggerSession` | Bytecode, pila, memoria, almacenamiento, traza y depuración con mapas de código. |
| `ProgramInstructionsUtils` | Desensamblado y detección de firmas de función. |
| `ERC20ContractSimulator` | Simulación especializada de tokens ERC-20. |

## Decodificar el árbol de llamadas

```csharp
void PrintCallTree(DecodedCall call, int indent = 0)
{
    var prefix = new string(' ', indent * 2);
    Console.WriteLine($"{prefix}{call.CallType}: {call.GetDisplayName()} (gas: {call.GasUsed})");
    foreach (var p in call.InputParameters ?? Enumerable.Empty<Parameter>())
        Console.WriteLine($"{prefix}  {p.Parameter.Name}: {p.Result}");
    foreach (var inner in call.InnerCalls ?? Enumerable.Empty<DecodedCall>())
        PrintCallTree(inner, indent + 1);
}
PrintCallTree(decoded.RootCall);
```

El árbol es lo que revela un `approve` ilimitado escondido detrás de una llamada
que parecía inocente.

## Decodificar reversiones

```csharp
if (!execResult.Success)
{
    var decoded = decoder.Decode(execResult, callInput, chainId);
    if (decoded.RevertReason != null)
    {
        Console.WriteLine($"Error: {decoded.RevertReason.GetErrorName()}");
        Console.WriteLine($"Message: {decoded.RevertReason.GetDisplayMessage()}");
    }
}
```

Distingue los tres casos: error personalizado con ABI, mensaje de `require` y
código de pánico. Sin el ABI del contrato, el decodificador no puede poner nombre
al error y solo verás los datos crudos.

## Ejecución y desensamblado de bytecode

```csharp
var bytecode = "6004600401".HexToByteArray();   // PUSH1 4, PUSH1 4, ADD
var vm = new EVMSimulator();
var program = new Program(bytecode);
await vm.ExecuteAsync(program, traceEnabled: true);

var result = program.StackPeek();               // 0x08

var disassembly = ProgramInstructionsUtils.DisassembleToString(bytecodeHex);
var instructions = ProgramInstructionsUtils.GetProgramInstructions(bytecodeHex);
bool hasTransfer = ProgramInstructionsUtils.ContainsFunctionSignature(
    instructions, "0xa9059cbb");                // transfer(address,uint256)
```

Buscar la firma de función en el bytecode es una comprobación rápida de qué
selectores implementa un contrato sin código fuente.

## Modos de ejecución y hardforks

- `ExecutionMode.Call`: simula sin pago de gas, equivalente a `eth_call`.
- `ExecutionMode.Transaction`: ejecución completa con validación de comisiones.
- `HardforkConfig.Cancun`: solo EIP-4844, 6 blobs, precompilados 1 a 10.
- `HardforkConfig.Prague`: todas las EIP (4844, 7623, 7702), 9 blobs,
  precompilados 1 a 17.
- `HardforkConfig.Default`: igual que Prague.

Elegir un hardfork distinto al de la red objetivo cambia el resultado: un opcode
disponible en Prague puede no existir en una cadena sin actualizar.

## Cambios de saldo y validación

| Tipo | Origen | Datos clave |
|---|---|---|
| `Native` | Transferencias de valor del árbol | Importe en wei. |
| `ERC20` | Eventos `Transfer` | Importe, dirección y símbolo del token. |
| `ERC721` | Eventos `Transfer` con tokenId indexado | tokenId y dirección. |
| `ERC1155` | `TransferSingle` y `TransferBatch` | tokenId, importe y dirección. |

`BalanceValidationStatus` puede ser `NotValidated`, `Verified`, `FeeOnTransfer`,
`Rebasing`, `OwnerMismatch` o `Mismatch`. Un token con comisión por transferencia
o con rebase no se valida solo: el importe esperado no coincide con el recibido y
hay que marcarlo como tal, no como error.

## Errores típicos

- Simular contra el último bloque sin fijar el número y no poder reproducirlo.
- Usar `ExecutionMode.Call` cuando hace falta validar el pago del gas.
- Decodificar sin el ABI del contrato y leer datos crudos como si fueran texto.
- Interpretar un `FeeOnTransfer` como fallo de validación en lugar de
  comportamiento del token.
- Dar por buena una simulación sin mirar el árbol de llamadas internas.
- Ignorar el hardfork configurado frente al de la red de destino.
- Confundir el `GasUsed` de la simulación con el gas que costará en la red.
- Extraer cambios de saldo sin indicar la dirección de referencia.
- Desensamblar bytecode sin comprobar los selectores de función.
- Publicar un informe con direcciones y saldos de terceros sin necesidad.

## Checklist antes de entregar

1. ¿El número de bloque de la simulación está fijado y anotado?
2. ¿El modo de ejecución corresponde a lo que se quiere comprobar?
3. ¿El hardfork configurado coincide con la red objetivo?
4. ¿El ABI de cada contrato implicado está cargado para decodificar?
5. ¿Se recorrió el árbol de llamadas completo, no solo la raíz?
6. ¿Los cambios de saldo se extraen con la dirección del usuario correcta?
7. ¿Los estados de validación distintos de verificado están explicados?
8. ¿El motivo de reversión se clasifica entre error personalizado, `require` y
   pánico?
9. ¿Se distingue gas simulado de gas real esperado?
10. ¿El resultado se puede repetir con el mismo bloque y el mismo calldata?

## Continuar el trabajo

- `evm-gas-optimization` para reducir el coste de las transacciones.
- `viem-ethereum-development` si la integración es en TypeScript.
- `web3-tokens` para la lógica de tokens y aprobaciones.
- `criptomonedas` para el contexto de red, cuentas y comisiones.
- `chainlist-rpc-discovery` para localizar el punto de acceso RPC adecuado.
- `dotnet-moderno` y `estandares-csharp` para el estilo del código .NET.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `evm-simulation-nethereum` del repositorio
**nethereum/nethereum** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/nethereum/nethereum/HEAD/plugins/nethereum-skills/skills/evm-simulation/SKILL.md