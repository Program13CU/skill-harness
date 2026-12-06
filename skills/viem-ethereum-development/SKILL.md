---
name: viem-ethereum-development
description: "Interactúa con Ethereum desde TypeScript con viem: clientes público, de cartera y de prueba, transportes http y custom, lectura y escritura de contratos con ABI tipada, simulación antes de enviar, conversión de unidades, utilidades de direcciones y definición de cadenas propias. Úsala con 'conecta con Ethereum en TypeScript', 'lee este contrato', 'envía una transacción', 'crea un cliente de cartera' o 'parseEther y formatEther'."
category: web3-cripto
tags: ["ethereum", "viem", "typescript", "contratos", "clientes", "abi", "rpc", "web3"]
---

# Desarrollo en Ethereum con viem

Interfaz de TypeScript para Ethereum basada en primitivas sin estado. Prioriza
experiencia de desarrollo, estabilidad, tamaño de bundle y rendimiento, con
tipado automático, módulos tree-shakables y codificación optimizada.

## Cuándo usar

- Conectar una aplicación TypeScript con Ethereum o con una red EVM compatible.
- Leer estado de un contrato o enviar una transacción.
- Necesitas clientes, transportes o acciones de viem y no recuerdas la firma.
- Hay que convertir entre wei, gwei y unidades con decimales propios.
- Toca definir una cadena que no viene en el paquete.
- Frases que la activan: "viem", "createPublicClient", "readContract",
  "parseEther", "interactúa con Ethereum desde TypeScript".

Si el encargo es un contrato inteligente en Solidity, pasa a `web3-tokens`; si es
custodia o mercado, a `criptomonedas`.

## Conceptos

Cuatro piezas: **clientes** (`PublicClient`, `WalletClient`, `TestClient`),
**transportes** (`http`, `webSocket`, `custom`), **acciones** (`getBlockNumber`,
`sendTransaction`) y **cadenas** (`mainnet`, `sepolia`, `arbitrum`).

## Constantes y utilidades

```typescript
import { maxUint256, maxUint128, maxInt256, zeroAddress, zeroHash } from "viem";

maxUint256; // 2n ** 256n - 1n
zeroAddress; // 0x0000000000000000000000000000000000000000
```

Conversión de unidades:

```typescript
import { parseEther, formatEther, parseUnits, formatUnits } from "viem";

parseEther("1"); // 1000000000000000000n
formatEther(1000000000000000000n); // "1"

parseUnits("100", 6); // 100000000n  (USDC, 6 decimales)
formatUnits(100000000n, 6); // "100"
```

ABI legible y direcciones:

```typescript
import { parseAbi, parseAbiItem } from "viem";
import { getAddress, isAddress, isAddressEqual } from "viem";

const abi = parseAbi([
  "function balanceOf(address owner) view returns (uint256)",
  "event Transfer(address indexed from, address indexed to, uint256 amount)",
]);
const item = parseAbiItem("function name() view returns (string)");

getAddress("0xabc..."); // checksum
isAddressEqual("0xAbc...", "0xabc..."); // true, sin distinguir mayusculas
```

## Clientes

Cliente público para leer:

```typescript
import { createPublicClient, http } from "viem";
import { mainnet } from "viem/chains";

const publicClient = createPublicClient({
  chain: mainnet,
  transport: http(), // o http("https://eth-mainnet.g.alchemy.com/v2/...")
});

const blockNumber = await publicClient.getBlockNumber();
const balance = await publicClient.getBalance({ address: "0x..." });
```

Cliente de cartera para firmar y enviar:

```typescript
import { createWalletClient, http } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { mainnet } from "viem/chains";

const account = privateKeyToAccount("0x...");
const walletClient = createWalletClient({ account, chain: mainnet, transport: http() });

const hash = await walletClient.sendTransaction({ to: "0x...", value: parseEther("0.1") });
```

Cartera del navegador, con transporte `custom`:

```typescript
import "viem/window";
import { createWalletClient, custom } from "viem";
import { mainnet } from "viem/chains";

const walletClient = createWalletClient({ chain: mainnet, transport: custom(window.ethereum!) });
const [address] = await walletClient.requestAddresses();
```

Combinar capacidades con `.extend(publicActions)` deja un cliente que lee y
escribe a la vez.

## Contratos

- Leer con `publicClient.readContract({ address, abi, functionName, args })`.
- Escribir con `walletClient.writeContract({ address, abi, functionName, args })`.
- Simular antes de escribir: `publicClient.simulateContract(...)` devuelve
  `request`, y ese objeto se pasa tal cual a `writeContract`. Si la simulación
  falla, la transacción habría fallado y te has ahorrado el gas.
- La ABI puede venir de `parseAbi` o declararse con `as const` para conservar el
  tipado de `functionName`, `args` y el tipo de retorno.

## Cuentas y cadenas

- Cuenta local desde clave privada con `privateKeyToAccount`, o desde mnemónico
  con `mnemonicToAccount`. Para servidor y entornos controlados.
- Cuenta JSON-RPC en navegador: `window.ethereum.request({ method:
  "eth_requestAccounts" })`, con `import "viem/window"` para los tipos.
- Cadenas incluidas: `mainnet`, `sepolia`, `arbitrum`, `optimism`, `polygon`,
  `base` desde `viem/chains`.
- Cadena propia con `defineChain({ id, name, nativeCurrency, rpcUrls,
  blockExplorers })`.

## Documentación y alcance

La documentación completa de viem se consulta con el MCP de context7, biblioteca
`/wevm/viem`, por temas: `clients`, `actions`, `accounts`, `contract`, `abi` y
`chains`. Antes de inventar una firma, se resuelve la biblioteca y se pide el tema.

## Errores típicos

- Escribir con `publicClient`: no firma y falla.
- Enviar sin simular y descubrir el fallo con gas ya gastado.
- Confundir 18 decimales con los 6 de USDC, o usar `formatEther` con valores que
  no son wei, y mover cien veces la cantidad.
- Declarar la ABI sin `as const` y perder el tipado de `functionName`.
- Usar clave privada en el navegador.
- Fijar la cadena en un cliente y consultar otra red con el mismo.
- Usar `http()` por defecto en producción sin proveedor con cuota.
- Leer un contrato con una dirección de otra red y concluir que el método no existe.

## Checklist antes de entregar

1. ¿El cliente elegido corresponde a la operación: lectura o firma?
2. ¿La cadena y el transporte están declarados de forma explícita?
3. ¿La ABI conserva el tipado (`parseAbi` o `as const`)?
4. ¿Se simuló la escritura antes de enviarla?
5. ¿Los decimales de cada token están comprobados antes de convertir?
6. ¿Las direcciones se validan y se normalizan con checksum?
7. ¿Las claves privadas viven solo en servidor?
8. ¿El proveedor RPC tiene cuota suficiente para el tráfico previsto?
9. ¿Se comprobó el hash y el recibo de la transacción, no solo el envío?
10. ¿Las firmas dudosas se contrastaron con la documentación de viem?

## Continuar el trabajo

- `web3-tokens` para el contrato y sus estándares.
- `criptomonedas` si el trabajo es de custodia, mercado o pagos.
- `estandares-typescript` para el tipado del proyecto alrededor de viem.
- `seguridad-estandares` antes de exponer cualquier operación de firma.
- `integracion-apis` para los servicios que rodean la cadena.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `viem-ethereum-development` del repositorio
**sablier-labs/plugin-marketplace** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/sablier-labs/plugin-marketplace/HEAD/plugins/web3/skills/viem/SKILL.md