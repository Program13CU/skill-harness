---
name: chainlist-rpc-discovery
description: "Descubre cadenas EVM y sus endpoints RPC, monedas nativas, exploradores de bloques y faucets desde el registro público Chainlist a través de Nethereum.DataServices en .NET: consulta por identificador de cadena, volcado completo del registro y filtrado por testnet, moneda o características como EIP-1559. Úsala cuando pidan 'qué RPC uso para esta red', 'saca los datos de la cadena 137' o 'configura la cadena en el cliente'."
category: web3-cripto
tags: ["web3", "evm", "rpc", "chainlist", "nethereum", "csharp"]
---

# Descubrimiento de RPC con Chainlist

Chainlist es el registro público de cadenas compatibles con la EVM: identificador numérico, endpoints RPC, moneda nativa, exploradores, faucets y características soportadas. `Nethereum.DataServices` lo expone desde .NET, así que el cliente puede resolver la configuración de red sin listas escritas a mano ni valores copiados de la documentación.

## Cuándo usar

- Necesitas el identificador de cadena y los endpoints RPC de una red concreta.
- Vas a configurar un cliente EVM para una red que no conoces de memoria.
- Quieres listar todas las cadenas con una característica, una moneda o un patrón de nombre.
- Necesitas el explorador de bloques o el faucet de una testnet.
- Estás montando un selector de red y quieres datos frescos en lugar de constantes.

Si el trabajo es firmar o enviar transacciones, esto es solo el paso previo: la lógica de contrato va en otra parte. Para tokens y estándares, `web3-tokens`. Para el coste de las operaciones, `evm-gas-optimization`. Para exponer la selección de red como API propia, `integracion-apis`.

## Instalación y arranque

```bash
dotnet add package Nethereum.DataServices
```

```csharp
using Nethereum.DataServices.Chainlist;

var chainlist = new ChainlistRpcApiService();

// Volcado completo del registro
var allChains = await chainlist.GetAllChainsAsync();
Console.WriteLine($"Total EVM chains known: {allChains.Count}");

// Una cadena concreta por identificador
var ethereum = await chainlist.GetChainByIdAsync(1);
Console.WriteLine($"{ethereum.Name} (Chain ID: {ethereum.ChainId})");
Console.WriteLine($"Currency: {ethereum.NativeCurrency.Symbol}");
```

El servicio no necesita credenciales: consulta el registro público de Chainlist.

## Métodos disponibles

| Método | Devuelve | Para qué |
|---|---|---|
| `GetAllChainsAsync()` | `List<ChainlistChainInfo>` | Registro completo de cadenas EVM |
| `GetChainByIdAsync(long chainId)` | `ChainlistChainInfo` | Una cadena por su identificador numérico |

Son dos métodos con propósito distinto: usa el segundo cuando ya sabes en qué red estás, y el primero cuando necesitas buscar, filtrar o construir un catálogo.

## Modelo de datos

| Propiedad | Tipo | Contenido |
|---|---|---|
| `Name` | `string` | Nombre de la cadena, por ejemplo "Ethereum Mainnet" |
| `Chain` | `string` | Identificador corto, por ejemplo "ETH" |
| `ChainId` | `long` | Identificador numérico de cadena |
| `NetworkId` | `long` | Identificador de red |
| `Rpc` | `List<ChainlistRpc>` | Endpoints con `Url`, `Tracking` e `IsOpenSource` |
| `NativeCurrency` | `ChainlistNativeCurrency` | Nombre, símbolo y decimales |
| `Explorers` | `List<ChainlistExplorer>` | Exploradores con `Name`, `Url` y `Standard` |
| `Faucets` | `List<string>` | URLs de faucet de testnet |
| `Features` | `List<ChainlistFeature>` | Características soportadas, por ejemplo EIP-1559 |
| `InfoURL` | `string` | Página de información de la cadena |
| `ShortName` | `string` | Nombre corto para mostrar |

Los campos anidados son listas: una cadena suele traer varios endpoints RPC y más de un explorador, así que no asumas un único valor.

## Consultas por cadena

```csharp
var polygon = await chainlist.GetChainByIdAsync(137);
Console.WriteLine($"Name:     {polygon.Name}");
Console.WriteLine($"Currency: {polygon.NativeCurrency.Symbol} ({polygon.NativeCurrency.Name})");
Console.WriteLine($"Decimals: {polygon.NativeCurrency.Decimals}");
```

```csharp
var ethereum = await chainlist.GetChainByIdAsync(1);
foreach (var rpc in ethereum.Rpc)
{
    Console.WriteLine($"URL: {rpc.Url}, Tracking: {rpc.Tracking}, OpenSource: {rpc.IsOpenSource}");
}

foreach (var explorer in ethereum.Explorers)
    Console.WriteLine($"{explorer.Name}: {explorer.Url} (Standard: {explorer.Standard})");
```

`Tracking` e `IsOpenSource` son la información que el registro da sobre cada endpoint: úsala como criterio explícito al elegir, en vez de quedarte con el primero de la lista. Los decimales de la moneda nativa son obligatorios para formatear importes: asumir 18 en una cadena que no los usa da cantidades falsas.

## Filtrado del registro

```csharp
var chains = await chainlist.GetAllChainsAsync();

// Testnets por nombre
var testnets = chains
    .Where(c => c.Name.Contains("Sepolia", StringComparison.OrdinalIgnoreCase))
    .ToList();

// Cadenas con EIP-1559
var eip1559 = chains
    .Where(c => c.Features?.Any(f => f.Name == "EIP1559") == true)
    .ToList();

// Por moneda nativa
var ethChains = chains
    .Where(c => c.NativeCurrency?.Symbol == "ETH")
    .ToList();
```

- Compara nombres sin distinguir mayúsculas: los nombres del registro no siguen una convención fija.
- `Features` puede venir vacío: usa el operador condicional nulo antes de encadenar `Any`.
- Filtra por `NativeCurrency.Symbol` cuando la lógica de la aplicación dependa de la moneda, no del nombre de la red.

## Integración en la aplicación

- Resuelve la configuración de red al arrancar y guárdala en caché: el registro cambia poco y no hace falta consultarlo en cada operación.
- Guarda el `ChainId` como identificador canónico; los nombres y los nombres cortos cambian entre versiones.
- Si el usuario elige red en la interfaz, ofrece solo las cadenas que cumplen tus requisitos (por ejemplo, con EIP-1559) y muestra el explorador correspondiente.
- Antes de usar un endpoint RPC para producción, comprueba aparte que responde: el registro dice qué existe, no que esté disponible.
- Espacios de nombres: `Nethereum.DataServices.Chainlist` agrupa el servicio y los modelos de respuesta.

## Errores típicos

- Escribir a mano endpoints RPC que el registro ya publica.
- Quedarse con el primer endpoint de la lista sin mirar `Tracking` ni `IsOpenSource`.
- Asumir 18 decimales en todas las cadenas.
- Confundir `ChainId` con `NetworkId` y usarlos indistintamente.
- Encadenar `Features.Any()` sin comprobar nulos.
- Consultar el registro completo en cada operación en lugar de cachear.
- Usar el nombre de la cadena como clave de configuración.
- Suponer que un endpoint listado está operativo.
- Ignorar el campo `Standard` del explorador al generar enlaces.
- Tratar una testnet como red de producción.

## Checklist antes de entregar

1. ¿El identificador de cadena se tomó del registro y no de memoria?
2. ¿Los decimales de la moneda nativa se leen del modelo?
3. ¿La elección de endpoint RPC tiene un criterio declarado?
4. ¿El código tolera listas vacías de RPC, exploradores y características?
5. ¿Los filtros comparan nombres sin distinguir mayúsculas?
6. ¿La configuración de red se cachea en lugar de consultarse en bucle?
7. ¿Se distingue testnet de red principal en la interfaz y en los datos?
8. ¿Los enlaces a exploradores usan la URL del registro?
9. ¿La disponibilidad del endpoint se verifica antes de depender de él?
10. ¿Los identificadores se guardan como números y no como texto formateado?

## Continuar el trabajo

- `web3-tokens` para el siguiente paso: los estándares de token sobre la cadena elegida.
- `evm-gas-optimization` para el coste de las operaciones que se envíen a esa red.
- `criptomonedas` para el contexto de mercado y de custodia.
- `integracion-apis` si hay que exponer el catálogo de redes como servicio.
- `seguridad-apis` para proteger las claves y los endpoints que use el cliente.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `chainlist-rpc-discovery` del repositorio
**nethereum/nethereum** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/nethereum/nethereum/HEAD/plugins/nethereum-skills/skills/chainlist-rpc/SKILL.md