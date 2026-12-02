# /// script
# dependencies = ["numpy"]
# requires-python = ">=3.11"
# ///
"""
Cálculo de rentabilidades - Capa 0 (fundamentos matemáticos)

Implementación de referencia completa para calcular métricas de rentabilidad de
inversiones: rentabilidad ponderada por tiempo, ponderada por dinero, CAGR,
anualización, enlace de subperiodos y conversiones entre rentabilidad aritmética,
geométrica y logarítmica.

Uso:
    uv run return_calculations.py            # demo + verificación (por defecto)
    python return_calculations.py --verify   # igual que la ejecución sin argumentos
    python return_calculations.py --help     # lista las funciones disponibles

Dependencias:
    numpy
"""

import argparse
import math
import sys

import numpy as np


class Returns:
    """Calcula y convierte métricas de rentabilidad de inversiones.

    La clase ofrece métodos estáticos para todos los cálculos estándar de
    rentabilidad usados en la medición del desempeño de inversiones. Todos los
    métodos son sin estado y operan sobre las entradas recibidas.
    """

    @staticmethod
    def holding_period_return(
        begin_value: float,
        end_value: float,
        distributions: float = 0.0,
    ) -> float:
        """Calcula la rentabilidad simple del periodo de mantenimiento.

        R = (V1 - V0 + D) / V0

        Argumentos:
            begin_value: valor de la cartera al inicio del periodo (V0).
            end_value: valor de la cartera al final del periodo (V1).
            distributions: rentas recibidas durante el periodo (dividendos,
                intereses, etc.). Por defecto, 0.

        Devuelve:
            La rentabilidad del periodo en tanto por uno (por ejemplo, 0,05 para 5 %).

        Lanza:
            ValueError: si begin_value es cero.
        """
        if begin_value == 0:
            raise ValueError("begin_value no puede ser cero.")
        return (end_value - begin_value + distributions) / begin_value

    @staticmethod
    def time_weighted_return(sub_period_returns: list[float]) -> float:
        """Calcula la rentabilidad ponderada por tiempo enlazando los subperiodos.

        TWR = prod(1 + r_i) - 1

        Elimina el impacto de los flujos externos de caja, por lo que es el
        estándar para evaluar el desempeño de gestores de inversión (conforme a GIPS).

        Argumentos:
            sub_period_returns: lista de rentabilidades de subperiodo en tanto por uno.

        Devuelve:
            La rentabilidad acumulada ponderada por tiempo en tanto por uno.
        """
        product = np.prod([1.0 + r for r in sub_period_returns])
        return float(product - 1.0)

    @staticmethod
    def money_weighted_return(
        cash_flows: list[tuple[int, float]],
        guess: float = 0.1,
    ) -> float:
        """Calcula la rentabilidad ponderada por dinero (TIR) con el método de Newton.

        Encuentra la tasa r tal que:
            suma( CF_t / (1 + r)^t ) = 0

        Los flujos deben ir con signo: negativos para las aportaciones (dinero que
        entra) y positivos para las retiradas o el valor final (dinero que sale).

        Argumentos:
            cash_flows: lista de tuplas (periodo, importe_del_flujo).
                Los periodos son enteros (por ejemplo, número de días o índice del
                periodo). El primer flujo suele ser la inversión inicial (negativo)
                y el último incluye el valor final (positivo).
            guess: estimación inicial de la tasa. Por defecto, 0,1 (10 %).

        Devuelve:
            La rentabilidad ponderada por dinero (TIR) en tanto por uno.

        Lanza:
            RuntimeError: si el método de Newton no converge.
        """
        rate = guess
        max_iterations = 1000
        tolerance = 1e-10

        for _ in range(max_iterations):
            npv = 0.0
            npv_deriv = 0.0
            for t, cf in cash_flows:
                discount = (1.0 + rate) ** t
                npv += cf / discount
                if t != 0:
                    npv_deriv -= t * cf / ((1.0 + rate) ** (t + 1))

            if abs(npv) < tolerance:
                return rate

            if abs(npv_deriv) < 1e-15:
                raise RuntimeError(
                    "La derivada del método de Newton está cerca de cero; prueba "
                    "otra estimación inicial."
                )

            rate = rate - npv / npv_deriv

        raise RuntimeError(
            f"El método de Newton no convergió tras {max_iterations} iteraciones."
        )

    @staticmethod
    def cagr(begin_value: float, end_value: float, years: float) -> float:
        """Calcula la tasa de crecimiento anual compuesta (CAGR).

        CAGR = (V_fin / V_ini)^(1/n) - 1

        Argumentos:
            begin_value: valor inicial de la inversión.
            end_value: valor final de la inversión.
            years: número de años del periodo de mantenimiento.

        Devuelve:
            El CAGR en tanto por uno.

        Lanza:
            ValueError: si begin_value es cero o years es cero.
        """
        if begin_value == 0:
            raise ValueError("begin_value no puede ser cero.")
        if years == 0:
            raise ValueError("years no puede ser cero.")
        return (end_value / begin_value) ** (1.0 / years) - 1.0

    @staticmethod
    def annualize(
        total_return: float,
        periods: float,
        periods_per_year: float,
    ) -> float:
        """Anualiza una rentabilidad observada durante un número de periodos.

        R_anual = (1 + R_total)^(periodos_por_año / periodos) - 1

        Argumentos:
            total_return: rentabilidad acumulada de la ventana de observación en
                tanto por uno.
            periods: número de periodos de la ventana de observación.
            periods_per_year: número de esos periodos en un año
                (por ejemplo, 252 para días de negociación, 12 para meses, 4 para trimestres).

        Devuelve:
            La rentabilidad anualizada en tanto por uno.
        """
        return (1.0 + total_return) ** (periods_per_year / periods) - 1.0

    @staticmethod
    def link_returns(returns: list[float]) -> float:
        """Enlaza (encadena) una secuencia de rentabilidades periódicas en una acumulada.

        R_acumulada = (1 + r_1)(1 + r_2)...(1 + r_n) - 1

        Argumentos:
            returns: lista de rentabilidades periódicas en tanto por uno.

        Devuelve:
            La rentabilidad acumulada enlazada en tanto por uno.
        """
        product = np.prod([1.0 + r for r in returns])
        return float(product - 1.0)

    @staticmethod
    def arithmetic_mean(returns: list[float]) -> float:
        """Calcula la media aritmética de una serie de rentabilidades.

        R_arit = suma(r_i) / n

        La media aritmética es la mejor estimación insesgada de la rentabilidad
        esperada de un solo periodo y se usa como entrada en la optimización
        media-varianza. Sobreestima la tasa de crecimiento compuesto realizada.

        Argumentos:
            returns: lista de rentabilidades periódicas en tanto por uno.

        Devuelve:
            La rentabilidad media aritmética en tanto por uno.
        """
        return float(np.mean(returns))

    @staticmethod
    def geometric_mean(returns: list[float]) -> float:
        """Calcula la media geométrica de una serie de rentabilidades.

        R_geom = [prod(1 + r_i)]^(1/n) - 1

        La media geométrica representa la tasa real de crecimiento compuesto por
        periodo. Siempre es menor o igual que la media aritmética; la diferencia
        se aproxima a sigma^2 / 2.

        Argumentos:
            returns: lista de rentabilidades periódicas en tanto por uno.

        Devuelve:
            La rentabilidad media geométrica en tanto por uno.
        """
        n = len(returns)
        product = np.prod([1.0 + r for r in returns])
        return float(product ** (1.0 / n) - 1.0)

    @staticmethod
    def log_return(begin_value: float, end_value: float) -> float:
        """Calcula la rentabilidad logarítmica (capitalización continua).

        r_log = ln(V1 / V0)

        Las rentabilidades logarítmicas son aditivas en el tiempo pero NO entre activos.

        Argumentos:
            begin_value: valor al inicio del periodo.
            end_value: valor al final del periodo.

        Devuelve:
            La rentabilidad logarítmica en tanto por uno.

        Lanza:
            ValueError: si begin_value o end_value no son positivos.
        """
        if begin_value <= 0 or end_value <= 0:
            raise ValueError("begin_value y end_value deben ser positivos.")
        return math.log(end_value / begin_value)

    @staticmethod
    def log_to_simple(log_ret: float) -> float:
        """Convierte una rentabilidad logarítmica en simple.

        r_simple = e^(r_log) - 1

        Argumentos:
            log_ret: rentabilidad logarítmica (capitalización continua).

        Devuelve:
            La rentabilidad simple equivalente en tanto por uno.
        """
        return math.exp(log_ret) - 1.0

    @staticmethod
    def simple_to_log(simple_ret: float) -> float:
        """Convierte una rentabilidad simple en logarítmica.

        r_log = ln(1 + r_simple)

        Argumentos:
            simple_ret: rentabilidad simple en tanto por uno.

        Devuelve:
            La rentabilidad logarítmica equivalente.

        Lanza:
            ValueError: si simple_ret <= -1 (pérdida total o peor).
        """
        if simple_ret <= -1.0:
            raise ValueError("simple_ret debe ser mayor que -1.")
        return math.log(1.0 + simple_ret)


# ---------------------------------------------------------------------------
# Demostración y verificación
# ---------------------------------------------------------------------------

_FUNCTIONS_HELP = """\
Funciones disponibles (todas son métodos estáticos de la clase Returns):
  holding_period_return(begin_value, end_value, distributions=0.0)
  time_weighted_return(sub_period_returns)
  money_weighted_return(cash_flows, guess=0.1)   # TIR por el método de Newton
  cagr(begin_value, end_value, years)
  annualize(total_return, periods, periods_per_year)
  link_returns(returns)
  arithmetic_mean(returns)
  geometric_mean(returns)
  log_return(begin_value, end_value)
  log_to_simple(log_ret) / simple_to_log(simple_ret)

Uso como importación (recomendado para trabajo programático):
  from return_calculations import Returns
  Returns.cagr(10_000, 16_105.10, 5)   # -> 0.10

La ejecución sin argumentos (o con --verify) imprime una demo de cada función
y comprueba los valores de los ejemplos de SKILL.md, saliendo con código
distinto de cero si algo no coincide.
"""


def _verify() -> None:
    """Comprueba que las salidas clave coinciden con los ejemplos de SKILL.md."""
    calc = Returns()

    # Ejemplo 1 de SKILL.md: CAGR de 10.000 $ -> 16.105,10 $ en 5 años = 10 %
    cagr_val = calc.cagr(begin_value=10_000, end_value=16_105.10, years=5)
    assert abs(cagr_val - 0.10) < 1e-6, f"CAGR del ejemplo 1 no coincide: {cagr_val}"

    # Ejemplo 2 de SKILL.md: TWR de +20 % y luego -10 % = +8,0 % acumulada
    twr = calc.time_weighted_return([0.20, -0.10])
    assert abs(twr - 0.08) < 1e-12, f"TWR del ejemplo 2 no coincide: {twr}"
    twr_ann = (1.0 + twr) ** 0.5 - 1.0
    assert abs(twr_ann - 0.0392) < 5e-5, f"TWR anualizada del ejemplo 2 no coincide: {twr_ann}"

    # Ejemplo 2 de SKILL.md: MWR para (-100k, -100k, +198k) = -0,6682 % (-0,66815 %)
    mwr = calc.money_weighted_return([(0, -100_000), (1, -100_000), (2, 198_000)])
    assert abs(mwr - (-0.0066815)) < 1e-6, f"MWR del ejemplo 2 no coincide: {mwr}"

    print("\nVerificación SUPERADA: las salidas coinciden con los ejemplos de SKILL.md")
    print("  CAGR del ejemplo 1:        10,0000 %")
    print(f"  TWR del ejemplo 2 acum.:   {twr:.4%} (anualizada {twr_ann:.4%})")
    print(f"  MWR (TIR) del ejemplo 2:   {mwr:.4%}")


def _demo() -> None:
    calc = Returns()

    print("=" * 60)
    print("Cálculo de rentabilidades - Demo de la implementación de referencia")
    print("=" * 60)

    # 1. Rentabilidad del periodo de mantenimiento
    hpr = calc.holding_period_return(begin_value=100_000, end_value=108_000, distributions=2_000)
    print(f"\n1. Rentabilidad del periodo: {hpr:.4%}")
    print(f"   (Invertidos 100.000 $, termina en 108.000 $, con 2.000 $ de dividendos)")

    # 2. Rentabilidad ponderada por tiempo
    sub_returns = [0.05, -0.02, 0.03, 0.04]
    twr = calc.time_weighted_return(sub_returns)
    print(f"\n2. Rentabilidad ponderada por tiempo: {twr:.4%}")
    print(f"   Rentabilidades de subperiodo: {sub_returns}")

    # 3. Rentabilidad ponderada por dinero (TIR)
    # Invierte 100.000 $ en t=0, aporta 50.000 $ en t=1, valor final 165.000 $ en t=2
    cash_flows = [(0, -100_000), (1, -50_000), (2, 165_000)]
    mwr = calc.money_weighted_return(cash_flows)
    print(f"\n3. Rentabilidad ponderada por dinero (TIR): {mwr:.4%}")
    print(f"   Flujos de caja: {cash_flows}")

    # 4. CAGR
    cagr_val = calc.cagr(begin_value=100_000, end_value=160_000, years=5)
    print(f"\n4. CAGR (5 años, 100.000 $ -> 160.000 $): {cagr_val:.4%}")

    # 5. Anualización
    monthly_return = 0.08  # 8 % en 6 meses
    ann = calc.annualize(total_return=monthly_return, periods=6, periods_per_year=12)
    print(f"\n5. Rentabilidad anualizada (8 % en 6 meses): {ann:.4%}")

    # 6. Enlace de rentabilidades
    monthly_rets = [0.01, 0.02, -0.005, 0.015, 0.008, -0.01]
    linked = calc.link_returns(monthly_rets)
    print(f"\n6. Rentabilidad enlazada (6 meses): {linked:.4%}")
    print(f"   Rentabilidades mensuales: {monthly_rets}")

    # 7. Media aritmética frente a geométrica
    returns = [0.10, -0.05, 0.08, -0.03, 0.12]
    arith = calc.arithmetic_mean(returns)
    geom = calc.geometric_mean(returns)
    std = float(np.std(returns, ddof=0))
    print(f"\n7. Media aritmética:  {arith:.4%}")
    print(f"   Media geométrica:  {geom:.4%}")
    print(f"   Diferencia:        {arith - geom:.4%}")
    print(f"   sigma^2 / 2:       {std**2 / 2:.4%}")

    # 8. Rentabilidades logarítmicas
    log_r = calc.log_return(begin_value=100, end_value=110)
    simple_r = calc.log_to_simple(log_r)
    back_to_log = calc.simple_to_log(simple_r)
    print(f"\n8. Rentabilidad logarítmica (100 $ -> 110 $): {log_r:.6f}")
    print(f"   Convertida a simple:                       {simple_r:.6f}")
    print(f"   Convertida de nuevo a logarítmica:         {back_to_log:.6f}")

    print("\n" + "=" * 60)
    print("Todos los cálculos se completaron correctamente.")
    print("=" * 60)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Implementación de referencia del cálculo de rentabilidades de inversiones.",
        epilog=_FUNCTIONS_HELP,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="ejecuta la demo y comprueba que las salidas coinciden con los ejemplos "
        "de SKILL.md (también es el comportamiento por defecto sin argumentos)",
    )
    parser.parse_args()

    # La ejecución sin argumentos y --verify son idénticas: demo + verificación.
    _demo()
    try:
        _verify()
    except AssertionError as exc:
        print(f"\nVerificación FALLIDA: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())