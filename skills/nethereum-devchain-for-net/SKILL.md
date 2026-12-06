---
name: nethereum-devchain-for-net
description: "Ejecuta un nodo Ethereum local en proceso desde .NET: mina al instante, no necesita Docker ni Geth, permite instantáneas y reversión, forking de mainnet, impersonación de cuentas y trazas de opcode. Úsala con 'nodo Ethereum local', 'cadena de pruebas', 'sustituir Hardhat o Anvil', 'fork de mainnet', 'devchain' o pruebas de integración con EVM."
category: web3-cripto
tags: ["ethereum", "devchain", "evm", "blockchain", "pruebas", "rpc", "dotnet"]
---

# DevChain de Nethereum

DevChain es un nodo Ethereum completo en proceso para .NET: ejecuta la EVM al día (hasta Prague), mina bloques al instante y no depende de nada externo. Sin Docker, sin Geth, sin Hardhat y sin Anvil.

## Cuándo usar
- Hace falta un nodo Ethereum local para desarrollo o pruebas.
- Se escriben pruebas de integración que necesitan ejecución real de la EVM.
- Se quiere sustituir Hardhat o Anvil por una solución nativa de .NET.
- Se requiere un fork de mainnet o de una L2 para probar en local.
- Hay que depurar una transacción a nivel de opcode.
- Se orquesta un entorno de desarrollo con Aspire.

Si el cliente es TypeScript con viem, usa `viem-ethereum-development`. Para despliegue con Hardhat, `hardhat-framework`. Para reducir gas del contrato, `evm-gas-optimization`.

## Paquetes y arranque
`dotnet add package Nethereum.DevChain` instala el nodo en proceso; `Nethereum.DevChain.Server` añade el servidor HTTP JSON-RPC.

```csharp
using Nethereum.DevChain;
using Nethereum.Web3;
using Nethereum.Web3.Accounts;

var account = new Account("0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80");
var devChain = new DevChainNode();
await devChain.StartAsync(account);   // Prefinancia 10.000 ETH

var web3 = devChain.CreateWeb3(account);   // En proceso, sin HTTP
await web3.Eth.GetEtherTransferService()
    .TransferEtherAndWaitForReceiptAsync("0x70997970C51812dc3A010C7d01b50e0d17dc79C8", 1.0m);
devChain.Dispose();
```

Las APIs habituales de Nethereum funcionan tal cual: el nodo en proceso no cambia cómo se escribe el código, solo elimina la red.

## Clases y configuración
| Clase | Paquete | Función |
| --- | --- | --- |
| `DevChainNode` | Nethereum.DevChain | Nodo principal en proceso |
| `DevChainConfig` | Nethereum.DevChain | Configuración de la cadena |
| `DevChainServerConfig` | Nethereum.DevChain.Server | Configuración del servidor HTTP |
| `DevAccountManager` | Nethereum.DevChain.Server | Gestión de carteras HD |
| `DevChainHostedService` | Nethereum.DevChain.Server | Servicio hospedado de ASP.NET Core |

```csharp
var config = new DevChainConfig
{
    ChainId = 1337,              // Por defecto 1337; preset Hardhat: 31337
    BlockGasLimit = 30_000_000,
    AutoMine = true,             // Mina al instante en cada transaccion
    InitialBalance = BigInteger.Parse("10000000000000000000000")
};
var devChain = new DevChainNode(config);
```

Presets listos: `DevChainConfig.Default` con 1337, `DevChainConfig.Hardhat` y `DevChainConfig.Anvil` con 31337.

## Instantáneas, estado y fábrica
```csharp
var devChain = await DevChainNode.CreateAndStartAsync(account);   // En una linea
var devChain = DevChainNode.CreateInMemory();                     // Sin SQLite
await devChain.StartAsync(alice, bob);                            // Varias cuentas
var accounts = await devChain.GenerateAndFundAccountsAsync(10);

var snapshot = await devChain.TakeSnapshotAsync();
await devChain.RevertToSnapshotAsync(snapshot);   // Deshace todos los cambios

await devChain.SetBalanceAsync(address, Web3.Convert.ToWei(1_000_000));
await devChain.SetNonceAsync(address, 100);
await devChain.SetCodeAsync(address, bytecode);
await devChain.SetStorageAtAsync(address, slot, value);
```

Aislar cada prueba con instantáneas evita que una contamine a la siguiente. Los métodos `Set*` equivalen por RPC a `hardhat_setBalance`, `hardhat_setCode`, `hardhat_setNonce` y `hardhat_setStorageAt`, con alias `anvil_*`.

## Fork, tiempo y trazas
```csharp
var devChain = new DevChainNode(new DevChainConfig
{
    ForkUrl = "https://eth.llamarpc.com",
    ForkBlockNumber = 19000000
});
await devChain.StartAsync(account);
```

Por línea de comandos: `nethereum-devchain -f https://eth.llamarpc.com --fork-block 19000000`. El reloj se controla sin esperas reales:

```csharp
devChain.DevConfig.AddTimeOffset(3600);                 // Avanza una hora
devChain.DevConfig.SetNextBlockTimestamp(1700000000);   // Marca exacta
await devChain.MineBlockAsync();
```

Traza de opcode para depurar una transacción que falla:

```csharp
var trace = await devChain.TraceTransactionAsync(txHash,   // Nethereum.CoreChain.Tracing
    new OpcodeTraceConfig { DisableMemory = true, DisableStack = false, DisableStorage = false });
```

## Servidor HTTP y ASP.NET
```bash
nethereum-devchain                    # Puerto 8545, 10 cuentas, minado automatico
nethereum-devchain -p 8546 -a 20     # Puerto y numero de cuentas
nethereum-devchain --persist ./data  # Almacenamiento persistente
nethereum-devchain -f <url>          # Modo fork
```

Para empotrarlo en ASP.NET Core se registra la configuración y el servicio hospedado:

```csharp
var config = new DevChainServerConfig { ChainId = 31337, Storage = "memory" };
builder.Services.AddDevChainServer(config);
builder.Services.AddHostedService<DevChainHostedService>();
```

## Pruebas de integración
```csharp
public class DevChainFixture : IAsyncLifetime
{
    public DevChainNode Node { get; private set; }
    public async Task InitializeAsync()
    {
        Node = new DevChainNode(new DevChainConfig { ChainId = 31337 });
        await Node.StartAsync(new Account("0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"));
    }
    public Task DisposeAsync() { Node?.Dispose(); return Task.CompletedTask; }
}
```

## RPC y migración
Además de los métodos estándar (`eth_*`, `net_*`, `web3_*`):
- **Dev**: `evm_mine`, `evm_snapshot`, `evm_revert`, `evm_increaseTime`, `evm_setNextBlockTimestamp`.
- **Hardhat**: `hardhat_setBalance`, `hardhat_setCode`, `hardhat_setNonce`, `hardhat_setStorageAt`, `hardhat_impersonateAccount`, `hardhat_stopImpersonatingAccount`.
- **Alias Anvil**: `anvil_setBalance`, `anvil_setCode`, `anvil_setNonce`, `anvil_setStorageAt`, `anvil_mine`, `anvil_snapshot`, `anvil_revert`.
- **Depuración**: `debug_traceTransaction`, `debug_traceCall`.

La migración desde Hardhat o Anvil no requiere tocar los scripts: mismo mnemónico por defecto (`test test test test test test test test test test test junk`), misma ruta de derivación `m/44'/60'/0'/0/{index}`, mismos métodos RPC y mismo identificador de cadena con los presets (31337). Documentación en https://docs.nethereum.com/docs/devchain/overview.

## Errores típicos
- Levantar Docker o Geth para algo que el nodo en proceso resuelve.
- Compartir un nodo entre pruebas sin instantáneas y arrastrar estado.
- Olvidar `Dispose()` y dejar memoria y puertos ocupados.
- Fijar un fork sin número de bloque y obtener resultados distintos en cada ejecución.
- Asumir que el minado automático está activo tras cambiar la configuración.
- Usar el identificador 1337 cuando el script espera 31337.
- Ignorar `SetStorageAtAsync` y reescribir el contrato para preparar un escenario.
- Persistir en disco en pruebas que deberían ser efímeras.

## Checklist antes de entregar
1. ¿El nodo arranca en proceso y no depende de servicios externos?
2. ¿Las cuentas de prueba tienen saldo suficiente y conocido?
3. ¿El identificador de cadena coincide con el que esperan los scripts?
4. ¿Cada prueba parte de una instantánea y revierte al terminar?
5. ¿El nodo se libera con `Dispose()` al acabar la suite?
6. Si hay fork: ¿está fijado el número de bloque?
7. ¿Los escenarios de estado se preparan con los métodos `Set*` o sus RPC?
8. ¿Las pruebas de tiempo usan desplazamiento o marca exacta?
9. ¿La persistencia en disco se usa solo si el escenario la necesita?
10. ¿Queda claro en el proyecto que esta cadena es solo para desarrollo?

## Continuar el trabajo
- `viem-ethereum-development`: si el cliente del proyecto es TypeScript con viem.
- `hardhat-framework`: para comparar con el flujo de despliegue en JavaScript.
- `evm-gas-optimization`: cuando el objetivo es medir y reducir el consumo de gas.
- `dotnet-moderno`: para integrar el nodo en una solución .NET actual.
- `web3-tokens`: si las pruebas giran en torno a tokens y estándares.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `nethereum-devchain-for-net` del repositorio
**nethereum/nethereum** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/nethereum/nethereum/HEAD/plugins/nethereum-skills/skills/devchain/SKILL.md