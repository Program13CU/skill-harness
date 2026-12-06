---
name: solidity-smart-contract-security
description: "Prácticas de seguridad en contratos inteligentes Solidity: patrón checks-effects-interactions frente a reentrancy, control de acceso en funciones sensibles, protección aritmética y documentación NatSpec para auditoría, con pruebas de seguridad en Hardhat que verifican cada defensa. Úsala cuando haya que 'escribir un contrato seguro', 'auditar un contrato', 'prevenir reentrancy' o 'preparar contratos para una auditoría profesional'."
category: web3-cripto
tags: ["solidity", "seguridad", "contratos-inteligentes", "reentrancy", "hardhat", "auditoria", "evm"]
---

# Seguridad en contratos Solidity

La seguridad se demuestra con tres cosas: un patrón de escritura que no deja huecos, un control de acceso explícito y pruebas que intentan romper el contrato antes de que lo haga otro. El original delega el catálogo detallado de patrones a un fichero de referencias; aquí quedan los tres frentes que describe y los ejemplos que los verifican.

## Cuándo usar
- Escribir contratos que custodian fondos o permisos.
- Auditar contratos existentes buscando vulnerabilidades.
- Implementar protocolos DeFi con requisitos de seguridad.
- Prevenir reentrancy, desbordamiento y fallos de control de acceso.
- Optimizar gas sin abrir un agujero de seguridad.
- Preparar el contrato para una auditoría externa.

Si el encargo es crear el token o desplegarlo, usa `web3-tokens`; si es medir y bajar el coste de gas, `evm-gas-optimization`.

## Los tres frentes

| Frente | Defensa |
|---|---|
| Reentrancy | Orden checks-effects-interactions y guardia de reentrada |
| Aritmética | Aritmética verificada de Solidity 0.8: una `transfer` con `MaxUint256` debe revertir |
| Control de acceso | `Ownable` o `AccessControl` en cada función sensible; la llamada no autorizada revierte con "Ownable: caller is not the owner" |

## Patrón checks-effects-interactions

El orden importa más que el comentario: primero se valida, después se actualiza el estado y solo al final se llama fuera.

```solidity
contract WellDocumentedContract {
    /**
     * @title Well Documented Contract
     * @dev Example of proper documentation for audits
     * @notice This contract handles user deposits and withdrawals
     */

    /// @notice Mapping of user balances
    mapping(address => uint256) public balances;

    /**
     * @dev Deposits ETH into the contract
     * @notice Anyone can deposit funds
     */
    function deposit() public payable {
        require(msg.value > 0, "Must send ETH");
        balances[msg.sender] += msg.value;
    }

    /**
     * @dev Withdraws user's balance
     * @notice Follows CEI pattern to prevent reentrancy
     * @param amount Amount to withdraw in wei
     */
    function withdraw(uint256 amount) public {
        // CHECKS
        require(amount <= balances[msg.sender], "Insufficient balance");

        // EFFECTS
        balances[msg.sender] -= amount;

        // INTERACTIONS
        (bool success, ) = msg.sender.call{value: amount}("");
        require(success, "Transfer failed");
    }
}
```

Si la llamada externa va antes de restar el saldo, el receptor puede volver a entrar y retirar dos veces. El `require(success)` también es obligatorio: una llamada que falla en silencio deja el estado descuadrado.

## Pruebas de seguridad con Hardhat

Cada defensa necesita una prueba que intente el ataque y compruebe el rechazo:

```javascript
const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("Security Tests", function () {
  it("Should prevent reentrancy attack", async function () {
    const [attacker] = await ethers.getSigners();

    const VictimBank = await ethers.getContractFactory("SecureBank");
    const bank = await VictimBank.deploy();

    const Attacker = await ethers.getContractFactory("ReentrancyAttacker");
    const attackerContract = await Attacker.deploy(bank.address);

    await bank.deposit({ value: ethers.utils.parseEther("10") });

    await expect(
      attackerContract.attack({ value: ethers.utils.parseEther("1") }),
    ).to.be.revertedWith("ReentrancyGuard: reentrant call");
  });

  it("Should prevent integer overflow", async function () {
    const Token = await ethers.getContractFactory("SecureToken");
    const token = await Token.deploy();

    await expect(token.transfer(attacker.address, ethers.constants.MaxUint256))
      .to.be.reverted;
  });

  it("Should enforce access control", async function () {
    const [owner, attacker] = await ethers.getSigners();

    const Contract = await ethers.getContractFactory("SecureContract");
    const contract = await Contract.deploy();

    await expect(contract.connect(attacker).withdraw(100)).to.be.revertedWith(
      "Ownable: caller is not the owner",
    );
  });
});
```

Las tres pruebas son el mínimo antes de desplegar: un contrato atacante que reintenta la retirada, una transferencia al máximo del tipo y una llamada desde una cuenta sin permiso.

## Preparación para la auditoría

- Documenta con NatSpec: `@title`, `@dev`, `@notice` y `@param` en cada función relevante.
- Comenta el patrón donde se aplica (`// CHECKS`, `// EFFECTS`, `// INTERACTIONS`) para que el auditor siga el razonamiento sin adivinarlo.
- Deja explícito qué funciones son sensibles y qué rol las protege.
- Nombra los mensajes de `require` de forma que la prueba pueda comprobarlos con `revertedWith`.
- Anota las invariantes del contrato: qué debe cumplirse siempre, independientemente del orden de llamadas.

## Errores típicos
- Colocar la llamada externa antes de actualizar el saldo y abrir la puerta a reentrancy.
- No comprobar el valor de retorno de `.call` y dejar pasar transferencias fallidas.
- Olvidar la guardia de reentrada en funciones que mueven fondos.
- Dar por hecho el control de acceso sin una prueba que llame desde una cuenta sin permiso.
- Dejar el contrato sin NatSpec y obligar al auditor a reconstruir la intención.
- Probar solo el camino feliz y no el ataque.
- Confundir una prueba de humo con una prueba de seguridad.
- Cambiar el orden de las operaciones al optimizar gas y romper el patrón CEI.
- Desplegar con aritmética no verificada o versiones anteriores a Solidity 0.8.

## Checklist antes de entregar
1. ¿Todas las funciones que mueven fondos o cambian permisos siguen el orden checks-effects-interactions?
2. ¿Las funciones sensibles tienen control de acceso explícito?
3. ¿La aritmética está verificada y una operación fuera de rango revierte?
4. ¿Cada llamada externa comprueba su valor de retorno?
5. ¿Existe una prueba que intente el ataque de reentrancy y verifique el rechazo?
6. ¿Existe una prueba de control de acceso desde una cuenta sin permisos?
7. ¿Existe una prueba de desbordamiento con el valor máximo del tipo?
8. ¿El contrato está documentado con NatSpec para la auditoría?
9. ¿Los mensajes de `require` permiten comprobar el motivo exacto en las pruebas?
10. ¿Se ejecutó la batería completa antes de dar por listo el contrato?

## Continuar el trabajo
- `web3-tokens`: para el desarrollo del token y su despliegue.
- `auditoria-de-codigo`: para extender la revisión más allá de Solidity.
- `evm-gas-optimization`: si hay que optimizar gas sin perder las defensas.
- `viem-ethereum-development`: para interactuar con el contrato desde TypeScript.
- `devsecops`: cuando el análisis forma parte del pipeline de integración.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `solidity-smart-contract-security-3` del repositorio
**wshobson/agents** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/wshobson/agents/HEAD/plugins/blockchain-web3/skills/solidity-security/SKILL.md
