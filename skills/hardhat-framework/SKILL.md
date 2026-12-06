---
name: hardhat-framework
description: "Ciclo completo de contratos inteligentes con Hardhat: configuración multi-red, compilación con optimizador, pruebas con ethers y Chai, fork de mainnet, scripts de despliegue y de proxy actualizable, tareas propias, TypeChain y verificación en el explorador. Actívala con 'montar Hardhat', 'desplegar el contrato en Sepolia', 'probar el contrato', 'fork de mainnet' o 'subir el proxy a la V2'."
category: web3-cripto
tags: ["hardhat", "ethereum", "solidity", "contratos", "despliegue", "testing", "web3"]
---

# Framework Hardhat

## Cuándo usar

- Hay que crear o mantener un proyecto de contratos inteligentes en Ethereum.
- Frases típicas: «montar Hardhat», «desplegar el contrato en Sepolia», «probar el contrato», «fork de mainnet», «subir el proxy a la V2».
- Se necesita tipado de contratos para el frontend con TypeChain.
- Hay que reproducir el estado de mainnet en local para probar una integración.
- Si el encargo es revisar la seguridad del contrato, usa **seguridad-estandares**; si es el token o la economía del protocolo, **web3-tokens**.

## Instalación

```bash
mkdir my-project && cd my-project
npm init -y
npm install --save-dev hardhat
npx hardhat init
npm install --save-dev @nomicfoundation/hardhat-toolbox
```

El toolbox reúne ethers, Chai, TypeChain, gas reporter, coverage y verificación. Añade solo lo que falte: `@openzeppelin/hardhat-upgrades` para proxies y `solidity-coverage` si no viene incluido.

## Configuración multi-red

```javascript
require("@nomicfoundation/hardhat-toolbox");
require("@openzeppelin/hardhat-upgrades");
require("hardhat-gas-reporter");
module.exports = {
  solidity: {
    version: "0.8.20",
    settings: { optimizer: { enabled: true, runs: 200 }, viaIR: false },
  },
  networks: {
    hardhat: { forking: { url: process.env.MAINNET_RPC_URL, blockNumber: 18000000 } },
    sepolia: { url: process.env.SEPOLIA_RPC_URL, accounts: [process.env.PRIVATE_KEY] },
    mainnet: { url: process.env.MAINNET_RPC_URL, accounts: [process.env.PRIVATE_KEY] },
  },
  etherscan: { apiKey: process.env.ETHERSCAN_API_KEY },
  gasReporter: { enabled: true, currency: "USD", coinmarketcap: process.env.COINMARKETCAP_API_KEY },
  paths: { sources: "./contracts", tests: "./test", cache: "./cache", artifacts: "./artifacts" },
};
```

- `viaIR` se deja en `false` salvo que el contrato lo exija: activa la compilación por Yul y encarece el build.
- `runs: 200` es el equilibrio habitual entre coste de despliegue y coste de llamada; bájalo si el contrato se despliega una vez y se usa mucho.
- Claves y RPC siempre por variable de entorno; `.env` fuera del control de versiones.
- En TypeScript, `hardhat.config.ts` con `HardhatUserConfig` da el mismo resultado con tipos.

## Pruebas

```javascript
const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("Token", function () {
  let token, owner, addr1;
  beforeEach(async function () {
    [owner, addr1] = await ethers.getSigners();
    const Token = await ethers.getContractFactory("Token");
    token = await Token.deploy();
    await token.waitForDeployment();
  });

  it("asigna el supply al propietario", async function () {
    expect(await token.totalSupply()).to.equal(await token.balanceOf(owner.address));
  });

  it("emite Transfer", async function () {
    await expect(token.transfer(addr1.address, 50))
      .to.emit(token, "Transfer").withArgs(owner.address, addr1.address, 50);
  });

  it("revierte sin saldo", async function () {
    await expect(token.connect(addr1).transfer(owner.address, 1))
      .to.be.revertedWith("Insufficient balance");
  });
});
```

- `await token.waitForDeployment()` sustituye al antiguo `deployed()`; sin él, las pruebas se adelantan al minado.
- Cubre siempre tres frentes: estado inicial, eventos y reversión con su mensaje.

## Fork de mainnet

```javascript
const USDC = "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48";
const WHALE = "0x47ac0Fb4F2D84898e4D9E7b4DaB3C24507a6D503";

beforeEach(async function () {
  await network.provider.request({ method: "hardhat_impersonateAccount", params: [WHALE] });
});
```

- Fija `blockNumber` en la configuración: un fork sin bloque deja pruebas que dejan de pasar solas.
- `ethers.getContractAt("IERC20", USDC)` con la interfaz mínima basta para interactuar con un contrato desplegado.

## Despliegue y actualizables

```javascript
const token = await hre.ethers.deployContract("Token");
await token.waitForDeployment();

if (hre.network.name !== "hardhat") {
  await hre.run("verify:verify", { address: await token.getAddress(), constructorArguments: [] });
}
```

- Proxy: `upgrades.deployProxy(Factory, [], { initializer: "initialize" })` y después `upgrades.upgradeProxy(PROXY_ADDRESS, TokenV2)`.
- Un contrato actualizable no lleva constructor: la inicialización va en `initialize`.
- Deja el `catch` que fija `process.exitCode = 1`; un script que falla en silencio rompe la integración continua.

## Tareas y comandos

```bash
npx hardhat compile
npx hardhat test
npx hardhat coverage
npx hardhat run scripts/deploy.js --network sepolia
npx hardhat verify --network mainnet <address>
```

| Tarea propia | Uso |
|---|---|
| `task("balance").addParam("account", ...)` | Consultar saldo con `getBalance` y `formatEther` |

## Buenas prácticas

1. TypeScript en el proyecto para tipos de contrato y de configuración.
2. Varias redes declaradas y una sola fuente de verdad para RPC y claves.
3. Variables de entorno para claves, RPC y API de explorador.
4. Gas reporting activado en local; se detecta la regresión antes del despliegue.
5. Cobertura medida en cada cambio de contrato, y verificación en el explorador como parte del despliegue.

## Errores típicos

- Claves privadas o RPC dentro de `hardhat.config.js` y subidos al repositorio.
- Fork de mainnet sin `blockNumber` fijo: la suite deja de ser reproducible.
- Olvidar `waitForDeployment()` y comprobar un contrato que aún no existe.
- Probar solo el camino feliz y no las reversiones ni los eventos.
- Desplegar un proxy sin `initialize` y quedarse con un contrato sin estado.
- Cambiar el `initializer` entre versiones del proxy y romper el almacenamiento.
- Verificar a mano después y dejar el contrato sin código en el explorador.
- Usar `viaIR` sin necesidad y duplicar el tiempo de compilación.
- Compilar sin optimizador en producción y pagar de más por el despliegue.

## Checklist antes de entregar

1. ¿El proyecto compila sin avisos relevantes de Solidity?
2. ¿Las redes están declaradas y las claves salen del entorno?
3. ¿`.env` está ignorado y hay `.env.example`?
4. ¿La versión de Solidity y el optimizador están fijados a propósito?
5. ¿Las pruebas cubren estado inicial, eventos y reversiones?
6. ¿La cobertura se ejecuta y su resultado se revisa?
7. ¿Si hay fork, el bloque está fijado y la prueba es reproducible?
8. ¿Si hay proxy, la inicialización y la actualización están probadas?
9. ¿El script de despliegue falla con código distinto de cero?
10. ¿Los tipos de TypeChain se regeneran tras cambiar el contrato?

## Continuar el trabajo

- **web3-tokens** para el diseño del token y sus estándares.
- **criptomonedas** si el trabajo toca custodia o mercados.
- **seguridad-estandares** para revisar permisos, reentradas y claves.
- **estandares-typescript** para la calidad del proyecto y de las pruebas.
- **devsecops** para integrar compilación, pruebas y despliegue en el pipeline.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `hardhat-framework` del repositorio
**a5c-ai/babysitter** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/a5c-ai/babysitter/HEAD/library/specializations/cryptography-blockchain/skills/hardhat-framework/SKILL.md