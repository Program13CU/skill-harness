# /// script
# dependencies = []
# requires-python = ">=3.11"
# ///
"""
Valor del dinero en el tiempo - Capa 0 (fundamentos matemáticos)

Implementación de referencia completa para valor presente, valor futuro, VAN,
TIR, anualidades, perpetuidades, tablas de amortización y convenciones de
capitalización.

Uso:
    uv run time_value_of_money.py            # demo + verificación (por defecto)
    python time_value_of_money.py --verify   # igual que la ejecución sin argumentos
    python time_value_of_money.py --help     # lista las funciones disponibles

Dependencias:
    ninguna (solo biblioteca estándar)
"""

import argparse
import math
import sys


# ---------------------------------------------------------------------------
# Funciones básicas del valor del dinero en el tiempo (TVM)
# ---------------------------------------------------------------------------

class TimeValueOfMoney:
    """Cálculos básicos del valor del dinero en el tiempo (VP/VF, VAN/TIR,
    anualidades, perpetuidades, tasas reales y capitalización continua)."""

    @staticmethod
    def present_value(future_value: float, rate: float, periods: float) -> float:
        """Calcula el valor presente de un flujo de caja futuro.

        VP = VF / (1 + r)^n

        Argumentos:
            future_value: importe del flujo de caja futuro.
            rate: tasa de descuento por periodo (en tanto por uno, por ejemplo 0,05 para 5 %).
            periods: número de periodos de capitalización.

        Devuelve:
            El valor presente.
        """
        return future_value / (1.0 + rate) ** periods


    @staticmethod
    def future_value(present_val: float, rate: float, periods: float) -> float:
        """Calcula el valor futuro de un importe presente.

        VF = VP * (1 + r)^n

        Argumentos:
            present_val: valor actual / principal.
            rate: tasa de interés por periodo (en tanto por uno).
            periods: número de periodos de capitalización.

        Devuelve:
            El valor futuro.
        """
        return present_val * (1.0 + rate) ** periods


    @staticmethod
    def npv(rate: float, cash_flows: list[float]) -> float:
        """Calcula el valor actual neto (VAN) de una serie de flujos de caja.

        VAN = suma( CF_t / (1 + r)^t )  para t = 0, 1, 2, ...

        Argumentos:
            rate: tasa de descuento por periodo (en tanto por uno).
            cash_flows: lista de flujos de caja empezando en t=0. Los valores
                negativos representan salidas (inversiones) y los positivos
                entradas.

        Devuelve:
            El valor actual neto.
        """
        total = 0.0
        for t, cf in enumerate(cash_flows):
            total += cf / (1.0 + rate) ** t
        return total


    @staticmethod
    def irr(cash_flows: list[float], guess: float = 0.1) -> float:
        """Calcula la tasa interna de rentabilidad (TIR) con el método de Newton.

        Encuentra la tasa r tal que VAN(r) = 0.

        Argumentos:
            cash_flows: lista de flujos de caja empezando en t=0. Normalmente el
                primer valor es negativo (inversión inicial) y los siguientes
                positivos (retornos).
            guess: estimación inicial de la tasa. Por defecto, 0,1 (10 %).

        Devuelve:
            La TIR en tanto por uno.

        Lanza:
            RuntimeError: si el método de Newton no converge.
        """
        rate = guess
        max_iterations = 1000
        tolerance = 1e-10

        for _ in range(max_iterations):
            npv_val = 0.0
            npv_deriv = 0.0
            for t, cf in enumerate(cash_flows):
                discount = (1.0 + rate) ** t
                npv_val += cf / discount
                if t > 0:
                    npv_deriv -= t * cf / ((1.0 + rate) ** (t + 1))

            if abs(npv_val) < tolerance:
                return rate

            if abs(npv_deriv) < 1e-15:
                raise RuntimeError(
                    "La derivada del método de Newton está cerca de cero; prueba "
                    "otra estimación inicial."
                )

            rate = rate - npv_val / npv_deriv

        raise RuntimeError(
            f"El método de Newton no convergió tras {max_iterations} iteraciones."
        )


    @staticmethod
    def annuity_pv(
        payment: float,
        rate: float,
        periods: int,
        due: bool = False,
    ) -> float:
        """Calcula el valor presente de una anualidad.

        Anualidad ordinaria (due=False):
            VP = PMT * [1 - (1 + r)^(-n)] / r

        Anualidad anticipada (due=True):
            VP = PMT * [1 - (1 + r)^(-n)] / r * (1 + r)

        Argumentos:
            payment: importe del pago periódico.
            rate: tasa de interés por periodo (en tanto por uno).
            periods: número total de periodos de pago.
            due: si es True, los pagos se realizan al principio de cada periodo
                (anualidad anticipada). Por defecto, False (anualidad ordinaria).

        Devuelve:
            El valor presente de la anualidad.
        """
        if rate == 0:
            return payment * periods * (1.0 + rate if due else 1.0)
        pv = payment * (1.0 - (1.0 + rate) ** (-periods)) / rate
        if due:
            pv *= (1.0 + rate)
        return pv


    @staticmethod
    def annuity_fv(
        payment: float,
        rate: float,
        periods: int,
        due: bool = False,
    ) -> float:
        """Calcula el valor futuro de una anualidad.

        Anualidad ordinaria (due=False):
            VF = PMT * [(1 + r)^n - 1] / r

        Anualidad anticipada (due=True):
            VF = PMT * [(1 + r)^n - 1] / r * (1 + r)

        Argumentos:
            payment: importe del pago periódico.
            rate: tasa de interés por periodo (en tanto por uno).
            periods: número total de periodos de pago.
            due: si es True, los pagos se realizan al principio de cada periodo.
                Por defecto, False.

        Devuelve:
            El valor futuro de la anualidad.
        """
        if rate == 0:
            return payment * periods * (1.0 + rate if due else 1.0)
        fv = payment * ((1.0 + rate) ** periods - 1.0) / rate
        if due:
            fv *= (1.0 + rate)
        return fv


    @staticmethod
    def growing_annuity_pv(
        payment: float,
        rate: float,
        growth_rate: float,
        periods: int,
    ) -> float:
        """Calcula el valor presente de una anualidad creciente.

        VP = PMT / (r - g) * [1 - ((1 + g) / (1 + r))^n]

        Argumentos:
            payment: importe del pago del primer periodo.
            rate: tasa de descuento por periodo (en tanto por uno).
            growth_rate: tasa de crecimiento de los pagos por periodo (en tanto por uno).
            periods: número total de periodos de pago.

        Devuelve:
            El valor presente de la anualidad creciente. Cuando la tasa iguala
            la tasa de crecimiento, la fórmula estándar no está definida
            (división por cero) y se usa el límite VP = PMT * n / (1 + r).
        """
        if abs(rate - growth_rate) < 1e-12:
            # Cuando r == g, VP = PMT * n / (1 + r)
            return payment * periods / (1.0 + rate)
        return (
            payment
            / (rate - growth_rate)
            * (1.0 - ((1.0 + growth_rate) / (1.0 + rate)) ** periods)
        )


    @staticmethod
    def perpetuity_pv(
        payment: float,
        rate: float,
        growth_rate: float = 0.0,
    ) -> float:
        """Calcula el valor presente de una perpetuidad.

        Perpetuidad constante:  VP = PMT / r
        Perpetuidad creciente:  VP = PMT / (r - g),  requiere r > g

        Argumentos:
            payment: importe del pago periódico (primer pago si es creciente).
            rate: tasa de descuento por periodo (en tanto por uno).
            growth_rate: tasa de crecimiento de los pagos (en tanto por uno). Por defecto, 0.

        Devuelve:
            El valor presente de la perpetuidad.

        Lanza:
            ValueError: si rate <= growth_rate (el VP sería infinito o negativo).
        """
        if rate <= growth_rate:
            raise ValueError(
                f"rate ({rate}) debe ser mayor que growth_rate ({growth_rate}) "
                "para que la perpetuidad tenga un valor finito."
            )
        return payment / (rate - growth_rate)


    @staticmethod
    def fisher_rate(nominal: float, inflation: float) -> float:
        """Calcula la tasa real de rentabilidad con la ecuación de Fisher.

        r_real = (1 + r_nominal) / (1 + inflación) - 1

        Argumentos:
            nominal: tasa de interés nominal (en tanto por uno).
            inflation: tasa de inflación (en tanto por uno).

        Devuelve:
            La tasa real de rentabilidad en tanto por uno.
        """
        return (1.0 + nominal) / (1.0 + inflation) - 1.0


    @staticmethod
    def continuous_compounding(rate: float, time: float) -> float:
        """Calcula el factor de crecimiento con capitalización continua.

        Factor de crecimiento = e^(r * t)

        Multiplica por el principal para obtener el valor futuro:
            VF = VP * e^(r * t)

        Argumentos:
            rate: tasa anual con capitalización continua (en tanto por uno).
            time: tiempo en años.

        Devuelve:
            El factor de crecimiento (no el valor futuro).
        """
        return math.exp(rate * time)


# ---------------------------------------------------------------------------
# Tabla de amortización
# ---------------------------------------------------------------------------

class AmortizationSchedule:
    """Genera una tabla de amortización completa para un préstamo a tipo fijo.

    El pago de cada periodo se divide en interés y principal. Al principio los
    pagos son en su mayoría interés; al final, en su mayoría principal.

    Argumentos:
        principal: importe inicial del préstamo.
        annual_rate: tasa de interés anual (en tanto por uno, por ejemplo 0,06).
        periods: número total de periodos de pago.
        periods_per_year: número de periodos de pago por año (12 por defecto,
            para pagos mensuales).
    """

    def __init__(
        self,
        principal: float,
        annual_rate: float,
        periods: int,
        periods_per_year: int = 12,
    ) -> None:
        self.principal = principal
        self.annual_rate = annual_rate
        self.periods = periods
        self.periods_per_year = periods_per_year
        self.periodic_rate = annual_rate / periods_per_year

    def _compute_payment(self) -> float:
        """Calcula el pago periódico fijo.

        PMT = VP * r / [1 - (1 + r)^(-n)]
        """
        r = self.periodic_rate
        n = self.periods
        if r == 0:
            return self.principal / n
        return self.principal * r / (1.0 - (1.0 + r) ** (-n))

    def schedule(self) -> list[dict]:
        """Genera la tabla de amortización completa.

        Devuelve:
            Una lista de diccionarios, uno por periodo, cada uno con:
                - period: int (empieza en 1)
                - payment: float
                - principal_payment: float
                - interest_payment: float
                - remaining_balance: float
        """
        payment = self._compute_payment()
        balance = self.principal
        rows: list[dict] = []

        for period_num in range(1, self.periods + 1):
            interest = balance * self.periodic_rate
            principal_pmt = payment - interest

            # Ajuste de redondeo del último periodo
            if period_num == self.periods:
                principal_pmt = balance
                payment = principal_pmt + interest

            balance -= principal_pmt

            rows.append({
                "period": period_num,
                "payment": round(payment, 2),
                "principal_payment": round(principal_pmt, 2),
                "interest_payment": round(interest, 2),
                "remaining_balance": round(max(balance, 0.0), 2),
            })

        return rows

    def total_interest(self) -> float:
        """Calcula el total de intereses pagados durante la vida del préstamo.

        Devuelve:
            La suma de todos los pagos de interés.
        """
        return sum(row["interest_payment"] for row in self.schedule())

    def total_payments(self) -> float:
        """Calcula el importe total pagado durante la vida del préstamo.

        Devuelve:
            La suma de todos los pagos (principal + interés).
        """
        return sum(row["payment"] for row in self.schedule())


# ---------------------------------------------------------------------------
# Demostración y verificación
# ---------------------------------------------------------------------------

_FUNCTIONS_HELP = """\
Funciones disponibles:
  TimeValueOfMoney.present_value(future_value, rate, periods)
  TimeValueOfMoney.future_value(present_val, rate, periods)
  TimeValueOfMoney.npv(rate, cash_flows)
  TimeValueOfMoney.irr(cash_flows, guess=0.1)               # método de Newton
  TimeValueOfMoney.annuity_pv(payment, rate, periods, due=False)
  TimeValueOfMoney.annuity_fv(payment, rate, periods, due=False)
  TimeValueOfMoney.growing_annuity_pv(payment, rate, growth_rate, periods)
  TimeValueOfMoney.perpetuity_pv(payment, rate, growth_rate=0.0)
  TimeValueOfMoney.fisher_rate(nominal, inflation)
  TimeValueOfMoney.continuous_compounding(rate, time)
  AmortizationSchedule(principal, annual_rate, periods, periods_per_year=12)
    .schedule() / .total_interest() / .total_payments()

Uso como importación (recomendado para trabajo programático):
  from time_value_of_money import TimeValueOfMoney, AmortizationSchedule
  TimeValueOfMoney.npv(0.10, [-50_000, 12_000, 15_000, 18_000, 22_000, 25_000])

La ejecución sin argumentos (o con --verify) imprime una demo de cada método y
comprueba los valores de los ejemplos de SKILL.md, saliendo con código distinto
de cero si algo no coincide.
"""


def _verify() -> None:
    """Comprueba que las salidas clave coinciden con los ejemplos de SKILL.md."""
    # Ejemplo 1 de SKILL.md: hipoteca de 300.000 $ al 6,5 % anual, 360 pagos
    # mensuales -> PMT = 1.896,20 $.
    mortgage = AmortizationSchedule(
        principal=300_000, annual_rate=0.065, periods=360, periods_per_year=12
    )
    pmt = mortgage._compute_payment()
    assert abs(pmt - 1_896.20) < 0.005, f"La cuota del ejemplo 1 no coincide: {pmt}"

    # Ejemplo 2 de SKILL.md: VAN de [-50k, 12k, 15k, 18k, 22k, 25k] al 10 %
    # = 17.378,78 $; TIR = 21,18 %.
    cfs = [-50_000, 12_000, 15_000, 18_000, 22_000, 25_000]
    npv_val = TimeValueOfMoney.npv(rate=0.10, cash_flows=cfs)
    assert abs(npv_val - 17_378.78) < 0.005, f"El VAN del ejemplo 2 no coincide: {npv_val}"
    irr_val = TimeValueOfMoney.irr(cash_flows=cfs)
    assert abs(irr_val - 0.2118) < 5e-5, f"La TIR del ejemplo 2 no coincide: {irr_val}"

    print("\nVerificación SUPERADA: las salidas coinciden con los ejemplos de SKILL.md")
    print(f"  Cuota hipotecaria del ejemplo 1: {pmt:,.2f} $")
    print(f"  VAN del ejemplo 2 al 10 %:       {npv_val:,.2f} $")
    print(f"  TIR del ejemplo 2:               {irr_val:.4%}")


def _demo() -> None:
    print("=" * 60)
    print("Valor del dinero en el tiempo - Demo de la implementación de referencia")
    print("=" * 60)

    # 1. Valor presente
    pv = TimeValueOfMoney.present_value(future_value=10_000, rate=0.05, periods=10)
    print(f"\n1. VP de 10.000 $ a 10 años al 5 %: {pv:,.2f} $")

    # 2. Valor futuro
    fv = TimeValueOfMoney.future_value(present_val=10_000, rate=0.05, periods=10)
    print(f"2. VF de 10.000 $ a 10 años al 5 %: {fv:,.2f} $")

    # 3. VAN
    cfs = [-100_000, 30_000, 35_000, 40_000, 45_000]
    npv_val = TimeValueOfMoney.npv(rate=0.10, cash_flows=cfs)
    print(f"\n3. VAN al 10 %: {npv_val:,.2f} $")
    print(f"   Flujos de caja: {cfs}")

    # 4. TIR
    irr_val = TimeValueOfMoney.irr(cash_flows=cfs)
    print(f"4. TIR: {irr_val:.4%}")
    print(f"   Comprobación del VAN en la TIR: {TimeValueOfMoney.npv(irr_val, cfs):,.6f} $")

    # 5. VP de una anualidad
    ordinary = TimeValueOfMoney.annuity_pv(payment=1_000, rate=0.05, periods=20)
    due = TimeValueOfMoney.annuity_pv(payment=1_000, rate=0.05, periods=20, due=True)
    print(f"\n5. VP de una anualidad de 1.000 $/año, 20 años, 5 %:")
    print(f"   Ordinaria:  {ordinary:,.2f} $")
    print(f"   Anticipada: {due:,.2f} $")

    # 6. VF de una anualidad
    fv_ord = TimeValueOfMoney.annuity_fv(payment=500, rate=0.06, periods=30)
    print(f"\n6. VF de una anualidad ordinaria de 500 $/año, 30 años, 6 %: {fv_ord:,.2f} $")

    # 7. Anualidad creciente
    ga = TimeValueOfMoney.growing_annuity_pv(payment=50_000, rate=0.08, growth_rate=0.03, periods=25)
    print(f"\n7. VP de una anualidad creciente (50.000 $, 3 % de crecimiento, 8 % de descuento, 25 años): {ga:,.2f} $")

    # 8. Perpetuidad
    perp = TimeValueOfMoney.perpetuity_pv(payment=10_000, rate=0.05)
    grow_perp = TimeValueOfMoney.perpetuity_pv(payment=10_000, rate=0.05, growth_rate=0.02)
    print(f"\n8. Perpetuidad (10.000 $/año al 5 %):            {perp:,.2f} $")
    print(f"   Perpetuidad creciente (2 % de crecimiento):  {grow_perp:,.2f} $")

    # 9. Ecuación de Fisher
    real = TimeValueOfMoney.fisher_rate(nominal=0.07, inflation=0.03)
    print(f"\n9. Tasa real (7 % nominal, 3 % de inflación): {real:.4%}")

    # 10. Capitalización continua
    factor = TimeValueOfMoney.continuous_compounding(rate=0.05, time=10)
    print(f"10. Factor de capitalización continua (5 %, 10 años): {factor:.6f}")
    print(f"    VF de 10.000 $: {10_000 * factor:,.2f} $")

    # 11. Tabla de amortización
    print(f"\n11. Tabla de amortización: hipoteca de 250.000 $, 6 % anual, 360 meses")
    amort = AmortizationSchedule(
        principal=250_000, annual_rate=0.06, periods=360, periods_per_year=12
    )
    sched = amort.schedule()

    print(f"    Cuota mensual:     {sched[0]['payment']:,.2f} $")
    print(f"    Intereses totales: {amort.total_interest():,.2f} $")
    print(f"    Pagos totales:     {amort.total_payments():,.2f} $")
    print(f"\n    Primeros 5 periodos:")
    print(f"    {'Periodo':>7} {'Pago':>11} {'Interés':>11} {'Principal':>11} {'Saldo':>13}")
    for row in sched[:5]:
        print(
            f"    {row['period']:>7} "
            f"{row['payment']:>11,.2f} "
            f"{row['interest_payment']:>11,.2f} "
            f"{row['principal_payment']:>11,.2f} "
            f"{row['remaining_balance']:>13,.2f}"
        )
    print(f"    ...")
    print(f"    Últimos 3 periodos:")
    for row in sched[-3:]:
        print(
            f"    {row['period']:>7} "
            f"{row['payment']:>11,.2f} "
            f"{row['interest_payment']:>11,.2f} "
            f"{row['principal_payment']:>11,.2f} "
            f"{row['remaining_balance']:>13,.2f}"
        )

    print("\n" + "=" * 60)
    print("Todos los cálculos se completaron correctamente.")
    print("=" * 60)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Implementación de referencia del valor del dinero en el tiempo.",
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