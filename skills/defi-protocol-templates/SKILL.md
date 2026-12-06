---
name: defi-protocol-templates
description: "Plantillas Solidity de referencia para protocolos DeFi: staking con reparto de recompensas por segundo y creador de mercado automatizado de producto constante con comisión del 0,3 %, con las invariantes que sostiene cada contrato. Úsala cuando haya que 'montar un contrato de staking', 'implementar un AMM', 'repartir recompensas entre depositantes' o 'arrancar un protocolo DeFi' sobre una base sólida."
category: web3-cripto
tags: ["defi", "solidity", "staking", "amm", "recompensas", "contratos-inteligentes", "evm"]
---

# Plantillas de protocolos DeFi

Dos plantillas que cubren lo esencial de un protocolo de finanzas descentralizadas: el reparto de recompensas por tiempo y el intercambio contra reservas. Las fórmulas son lo importante; el resto es fontanería de tokens.

## Cuándo usar
- Construir una plataforma de staking con distribución de recompensas.
- Implementar un AMM de producto constante.
- Repartir recompensas proporcionales al tiempo y al saldo depositado.
- Reutilizar una base probada antes de añadir la lógica propia del protocolo.

Si el encargo es el token en sí, usa `web3-tokens`; si hay que auditar lo escrito, `solidity-smart-contract-security`; para llamar a los contratos desde TypeScript, `viem-ethereum-development`.

## Staking con recompensas por segundo

El estado guarda una recompensa acumulada por token (`rewardPerTokenStored`) y cuánto de esa cifra ya se pagó a cada cuenta (`userRewardPerTokenPaid`). Así el reparto no recorre la lista de depositantes.

```solidity
contract StakingRewards is ReentrancyGuard, Ownable {
    IERC20 public stakingToken;
    IERC20 public rewardsToken;
    uint256 public rewardRate = 100; // rewards per second
    uint256 public lastUpdateTime;
    uint256 public rewardPerTokenStored;
    mapping(address => uint256) public userRewardPerTokenPaid;
    mapping(address => uint256) public rewards;
    mapping(address => uint256) public balances;
    uint256 private _totalSupply;

    modifier updateReward(address account) {
        rewardPerTokenStored = rewardPerToken();
        lastUpdateTime = block.timestamp;
        if (account != address(0)) {
            rewards[account] = earned(account);
            userRewardPerTokenPaid[account] = rewardPerTokenStored;
        }
        _;
    }

    function rewardPerToken() public view returns (uint256) {
        if (_totalSupply == 0) return rewardPerTokenStored;
        return rewardPerTokenStored +
            ((block.timestamp - lastUpdateTime) * rewardRate * 1e18) / _totalSupply;
    }

    function earned(address account) public view returns (uint256) {
        return (balances[account] *
            (rewardPerToken() - userRewardPerTokenPaid[account])) / 1e18 + rewards[account];
    }

    function stake(uint256 amount) external nonReentrant updateReward(msg.sender) {
        require(amount > 0, "Cannot stake 0");
        _totalSupply += amount;
        balances[msg.sender] += amount;
        stakingToken.transferFrom(msg.sender, address(this), amount);
    }

    function getReward() public nonReentrant updateReward(msg.sender) {
        uint256 reward = rewards[msg.sender];
        if (reward > 0) {
            rewards[msg.sender] = 0;
            rewardsToken.transfer(msg.sender, reward);
        }
    }

    function exit() external {
        withdraw(balances[msg.sender]);
        getReward();
    }
}
```

`withdraw` repite el esqueleto de `stake` con `nonReentrant` y `updateReward(msg.sender)`: reduce `_totalSupply` y el saldo antes de transferir.

## AMM de producto constante

Con dos reservas, el precio sale de la proporción entre ellas. La primera aportación fija las participaciones con la raíz del producto; a partir de ahí se emiten según el lado más corto.

```
shares iniciales  = sqrt(amount0 * amount1)
shares siguientes = min(amount0 * totalSupply / reserve0, amount1 * totalSupply / reserve1)
amountInWithFee   = amountIn * 997 / 1000        // comision del 0,3 %
amountOut         = resOut * amountInWithFee / (resIn + amountInWithFee)
```

```solidity
contract SimpleAMM {
    IERC20 public token0;
    IERC20 public token1;
    uint256 public reserve0;
    uint256 public reserve1;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;

    function addLiquidity(uint256 amount0, uint256 amount1) external returns (uint256 shares) {
        token0.transferFrom(msg.sender, address(this), amount0);
        token1.transferFrom(msg.sender, address(this), amount1);
        if (totalSupply == 0) {
            shares = sqrt(amount0 * amount1);
        } else {
            shares = min((amount0 * totalSupply) / reserve0,
                         (amount1 * totalSupply) / reserve1);
        }
        require(shares > 0, "Shares = 0");
        _mint(msg.sender, shares);
        _update(token0.balanceOf(address(this)), token1.balanceOf(address(this)));
    }

    function swap(address tokenIn, uint256 amountIn) external returns (uint256 amountOut) {
        require(tokenIn == address(token0) || tokenIn == address(token1), "Invalid token");
        bool isToken0 = tokenIn == address(token0);
        (IERC20 tokenIn_, IERC20 tokenOut, uint256 resIn, uint256 resOut) = isToken0
            ? (token0, token1, reserve0, reserve1)
            : (token1, token0, reserve1, reserve0);
        tokenIn_.transferFrom(msg.sender, address(this), amountIn);
        uint256 amountInWithFee = (amountIn * 997) / 1000;
        amountOut = (resOut * amountInWithFee) / (resIn + amountInWithFee);
        tokenOut.transfer(msg.sender, amountOut);
        _update(token0.balanceOf(address(this)), token1.balanceOf(address(this)));
    }
}
```

Al retirar liquidez se quema la participación y se pagan las dos partes según el saldo real del contrato dividido por `totalSupply`, con `require(amount0 > 0 && amount1 > 0)` para no dejar retiradas vacías.

## Invariantes que sostienen estas plantillas
- Las reservas se recalculan siempre desde `balanceOf(address(this))`, no desde las variables anteriores: así el AMM refleja transferencias hechas fuera del flujo normal.
- `stake`, `withdraw` y `getReward` llevan `nonReentrant`; el staking hereda `ReentrancyGuard` y `Ownable` de OpenZeppelin.
- `updateReward` liquida la recompensa pendiente antes de tocar saldos; sin él, quien entra o sale se lleva una parte que no le corresponde.
- Las recompensas se comparan y acumulan escaladas por `1e18` para no perder precisión en divisiones enteras.
- El AMM solo acepta como entrada uno de los dos tokens del par.
- `getReward` pone el saldo a cero antes de transferir, para que un reintento no pague dos veces.

## Alcance de la traducción

El original nombra cuatro plantillas (staking, AMM, gobernanza y préstamos flash), pero solo desarrolla las dos primeras; el resto del catálogo vivía en un fichero de referencias ausente en esta fuente. Estas plantillas de partida no incluyen oráculo de precios, control de deslizamiento ni gobernanza: hay que diseñarlos antes de usar el contrato con dinero real.

## Errores típicos
- Calcular las reservas con las variables guardadas en vez del saldo real del contrato.
- Quitar `nonReentrant` de una función que mueve fondos.
- Actualizar saldos antes de liquidar la recompensa pendiente.
- Ignorar el valor de retorno de `transfer` y `transferFrom`.
- Emitir participaciones sin comprobar que no son cero.
- Comprobar el token de entrada después de transferirlo.
- Dejar el importe de la comisión escrito en dos sitios distintos.
- Reutilizar la plantilla en producción sin oráculo ni límites de deslizamiento.
- Desplegar sin probar el redondeo de `rewardPerToken` con totales pequeños.

## Checklist antes de entregar
1. ¿Las reservas se leen del saldo real del contrato tras cada operación?
2. ¿Todas las funciones que mueven fondos tienen `nonReentrant`?
3. ¿`updateReward` se aplica antes de cualquier cambio de saldo?
4. ¿Se comprueban los valores de retorno de las transferencias de tokens?
5. ¿La primera aportación de liquidez usa la raíz del producto y rechaza cero participaciones?
6. ¿El intercambio valida el token de entrada antes de transferir?
7. ¿La comisión se aplica dentro del importe de entrada y coincide con la documentada?
8. ¿Está claro qué añade el protocolo real: oráculo, deslizamiento, gobernanza?
9. ¿Se probaron los redondeos con importes pequeños y con reservas desequilibradas?

## Continuar el trabajo
- `web3-tokens`: para el token ERC-20 y el despliegue de estos contratos.
- `solidity-smart-contract-security`: antes de exponer el protocolo a dinero real.
- `evm-gas-optimization`: si el coste de `stake`, `swap` y las retiradas se dispara.
- `viem-ethereum-development`: para integrar los contratos desde una aplicación TypeScript.
- `criptomonedas`: para el contexto de mercado y de riesgo del producto.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `defi-protocol-templates-1766361717720` del repositorio
**wshobson/agents** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/wshobson/agents/HEAD/plugins/blockchain-web3/skills/defi-protocol-templates/SKILL.md