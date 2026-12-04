---
name: web3-tokens
description: "Desarrolla en web3 y gestiona tokens: contratos Solidity con OpenZeppelin, ERC-20/721/1155, pruebas con Foundry o Hardhat, despliegue en testnet, verificacion y seguridad. Usala al crear un token, auditar un contrato o montar el flujo de despliegue."
category: web3-cripto
tags: ["web3", "solidity", "erc20", "nft", "foundry", "hardhat", "tokens", "auditoria"]
---

# Web3 y creacion de tokens

## Cuando usar
- Crear un token (ERC-20), una coleccion (ERC-721/1155) o un contrato propio.
- Hay que probar, desplegar y verificar contratos.
- Hay que revisar la seguridad de un contrato antes de publicarlo.
- Hay que integrar una dApp con contratos existentes.

## Stack minimo
| Pieza | Herramienta |
|---|---|
| Lenguaje | Solidity 0.8.24+ (overflow comprobado por defecto) |
| Framework | Foundry (rapido, en Solidity) o Hardhat (JS/TS) |
| Libreria | OpenZeppelin Contracts 5.x |
| Nodo/RPC | Alchemy, Infura o nodo propio |
| Verificacion | Etherscan / Blockscout API |
| Analisis | Slither, Aderyn, Mythril |

## Token ERC-20 correcto (OpenZeppelin)
```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {ERC20Burnable} from "@openzeppelin/contracts/token/ERC20/extensions/ERC20Burnable.sol";
import {ERC20Permit} from "@openzeppelin/contracts/token/ERC20/extensions/ERC20Permit.sol";
import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";

contract MiToken is ERC20, ERC20Burnable, ERC20Permit, Ownable {
    constructor(address inicial)
        ERC20("Mi Token", "MTK")
        ERC20Permit("Mi Token")
        Ownable(inicial)
    {
        _mint(inicial, 1_000_000 * 10 ** decimals());
    }
}
```
- **Decimals**: 18 por defecto; para representar unidades monetarias reales, valora 6.
- **Sin `mint` infinito**: si el propietario puede acunar sin limite, dilo en el README.
- Renuncia al ownership (`renounceOwnership`) si no hay funcion administrativa legitima.

## Pruebas (Foundry)
```solidity
function testTransfer() public {
    token.transfer(alice, 100e18);
    assertEq(token.balanceOf(alice), 100e18);
}
function testRevertSinSaldo() public {
    vm.prank(bob);
    vm.expectRevert();
    token.transfer(alice, 1e18);
}
```
```bat
forge build
forge test -vvv
forge coverage
forge fmt
```
- Prueba: transferencias, allowances, mint/burn, pausas, permisos, limites.
- **Fuzz testing** (`forge test --fuzz-runs 10000`) encuentra casos que no se te ocurren.
- Invariantes para contratos con estado complejo.

## Despliegue
```bat
forge create src/MiToken.sol:MiToken --rpc-url %RPC% --private-key %PK% --constructor-args %WALLET%
forge verify-contract <addr> src/MiToken.sol:MiToken --chain sepolia --etherscan-api-key %KEY%
```
- **Nunca** claves privadas en el repositorio ni en el historial de shell: usa
  `cast wallet import` o un keystore cifrado.
- Orden: testnet (Sepolia/Amoy) → auditoria → mainnet.
- Guarda direccion, hash de transaccion, ABI y parametros del constructor en un `deployments.json`.

## Seguridad: los fallos que cuestan dinero
| Fallo | Como evitarlo |
|---|---|
| Reentrancy | `ReentrancyGuard`, checks-effects-interactions |
| Control de acceso ausente | `onlyOwner`/`AccessControl` en cada funcion sensible |
| `tx.origin` para auth | usar `msg.sender` |
| Aritmetica sin control | Solidity >= 0.8 o `SafeMath` |
| Orden de llamadas externas | estado antes de transferir |
| Front-running | commits-reveal, slippage limits |
| Funciones `selfdestruct`/`delegatecall` | eliminar o justificar |
- Slither y Aderyn en CI; revisa avisos, no los silencies.
- Un contrato con dinero real merece una auditoria externa antes del lanzamiento.

## NFTs (ERC-721)
- `tokenURI` con metadatos en IPFS (CID inmutable), no en un servidor propio.
- `royaltyInfo` (ERC-2981) si hay regalias de mercado.
- Limita el `mint` publico con `maxPerWallet` y preventa por allowlist (Merkle).

## Errores tipicos
- Desplegar en mainnet sin probar el flujo completo en testnet.
- Contratos verificados con constructor distinto al desplegado.
- `approve` de por vida en la dApp; usa `increaseAllowance` y revoca.
- Metadatos en HTTP centralizado: si cae el servidor, los NFTs quedan vacios.
- Copiar contratos de un blog sin revisar imports ni versiones.

## Referencias
- OpenZeppelin: https://docs.openzeppelin.com/contracts/5.x/
- Foundry book: https://book.getfoundry.sh/
- Solidity: https://docs.soliditylang.org/
- EIP-20: https://eips.ethereum.org/EIPS/eip-20