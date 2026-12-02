# /// script
# dependencies = ["numpy"]
# requires-python = ">=3.11"
# ///
"""
Análisis de estados financieros
===============================
Derivación de EBITDA y flujo de caja libre (FCFF/FCFE), ROIC y capital
invertido, análisis de márgenes y descomposición DuPont, métricas de calidad del
beneficio (ratio de devengos y ciclo de conversión de caja) y utilidades de
impuesto latente y base de coste para rebalanceo fiscalmente eficiente.

Implementación de referencia de la skill financial-statements.
"""

import argparse
import math
import sys

import numpy as np

DAYS_PER_YEAR: float = 365.0


class FreeCashFlow:
    """Derivación de EBITDA y flujo de caja libre (FCFF/FCFE) desde los estados."""

    @staticmethod
    def ebitda(ebit: float, depreciation_amortization: float) -> float:
        """EBITDA a partir del beneficio operativo.

        Parámetros
        ----------
        ebit : float
            Beneficio antes de intereses e impuestos (resultado operativo).
        depreciation_amortization : float
            Gasto por amortizaciones y deterioros del periodo.

        Devuelve
        -------
        float
            EBITDA = EBIT + Amortizaciones.
        """
        return float(ebit + depreciation_amortization)

    @staticmethod
    def nopat(ebit: float, tax_rate: float) -> float:
        """Beneficio operativo después de impuestos.

        Parámetros
        ----------
        ebit : float
            Beneficio antes de intereses e impuestos.
        tax_rate : float
            Tipo impositivo marginal (en tanto por uno, por ejemplo 0,25).

        Devuelve
        -------
        float
            NOPAT = EBIT * (1 - tipo_impositivo).
        """
        return float(ebit * (1.0 - tax_rate))

    @staticmethod
    def cfo_indirect(
        net_income: float,
        depreciation_amortization: float,
        change_in_nwc: float,
    ) -> float:
        """Flujo de caja de explotación por el método indirecto (simplificado).

        Parámetros
        ----------
        net_income : float
            Beneficio neto del periodo.
        depreciation_amortization : float
            Amortizaciones no monetarias que se vuelven a sumar.
        change_in_nwc : float
            Aumento del capital circulante neto (positivo = caja consumida).

        Devuelve
        -------
        float
            CFO = BN + Amortizaciones - variación del NOF.
        """
        return float(net_income + depreciation_amortization - change_in_nwc)

    @staticmethod
    def fcff_from_cfo(
        cfo: float,
        interest_expense: float,
        tax_rate: float,
        capex: float,
    ) -> float:
        """Flujo de caja libre para la empresa partiendo del CFO.

        Parámetros
        ----------
        cfo : float
            Flujo de caja de explotación.
        interest_expense : float
            Gastos financieros del periodo.
        tax_rate : float
            Tipo impositivo marginal (en tanto por uno).
        capex : float
            Inversiones en capital (capex).

        Devuelve
        -------
        float
            FCFF = CFO + intereses * (1 - tipo_impositivo) - capex.
        """
        return float(cfo + interest_expense * (1.0 - tax_rate) - capex)

    @staticmethod
    def fcff_from_ebit(
        ebit: float,
        tax_rate: float,
        depreciation_amortization: float,
        change_in_nwc: float,
        capex: float,
    ) -> float:
        """Flujo de caja libre para la empresa construido desde la cuenta de resultados.

        Parámetros
        ----------
        ebit : float
            Beneficio antes de intereses e impuestos (EBITDA - Amortizaciones).
        tax_rate : float
            Tipo impositivo marginal (en tanto por uno).
        depreciation_amortization : float
            Amortizaciones que se vuelven a sumar por no ser monetarias.
        change_in_nwc : float
            Aumento del capital circulante neto (positivo = caja consumida).
        capex : float
            Inversiones en capital (capex).

        Devuelve
        -------
        float
            FCFF = EBIT * (1 - tipo_impositivo) + Amortizaciones - variación del NOF - capex.
        """
        return float(
            ebit * (1.0 - tax_rate)
            + depreciation_amortization
            - change_in_nwc
            - capex
        )

    @staticmethod
    def fcfe_from_cfo(cfo: float, capex: float, net_borrowing: float) -> float:
        """Flujo de caja libre para el accionista partiendo del CFO.

        Parámetros
        ----------
        cfo : float
            Flujo de caja de explotación.
        capex : float
            Inversiones en capital (capex).
        net_borrowing : float
            Deuda nueva emitida menos deuda devuelta.

        Devuelve
        -------
        float
            FCFE = CFO - capex + deuda neta emitida.
        """
        return float(cfo - capex + net_borrowing)

    @staticmethod
    def fcfe_from_fcff(
        fcff: float,
        interest_expense: float,
        tax_rate: float,
        net_borrowing: float,
    ) -> float:
        """Flujo de caja libre para el accionista derivado del FCFF.

        Parámetros
        ----------
        fcff : float
            Flujo de caja libre para la empresa.
        interest_expense : float
            Gastos financieros del periodo.
        tax_rate : float
            Tipo impositivo marginal (en tanto por uno).
        net_borrowing : float
            Deuda nueva emitida menos deuda devuelta.

        Devuelve
        -------
        float
            FCFE = FCFF - intereses * (1 - tipo_impositivo) + deuda neta emitida.
        """
        return float(fcff - interest_expense * (1.0 - tax_rate) + net_borrowing)


class Profitability:
    """Márgenes, ROIC y descomposición DuPont del ROE."""

    @staticmethod
    def gross_margin(gross_profit: float, revenue: float) -> float:
        """Margen bruto = beneficio bruto / ingresos (en tanto por uno)."""
        return float(gross_profit / revenue)

    @staticmethod
    def operating_margin(ebit: float, revenue: float) -> float:
        """Margen operativo = EBIT / ingresos (en tanto por uno)."""
        return float(ebit / revenue)

    @staticmethod
    def net_margin(net_income: float, revenue: float) -> float:
        """Margen neto = beneficio neto / ingresos (en tanto por uno)."""
        return float(net_income / revenue)

    @staticmethod
    def invested_capital(
        total_debt: float,
        total_equity: float,
        excess_cash: float = 0.0,
    ) -> float:
        """Capital invertido desde el lado de financiación del balance.

        Parámetros
        ----------
        total_debt : float
            Deuda con coste a corto y largo plazo.
        total_equity : float
            Patrimonio neto total.
        excess_cash : float, opcional
            Caja no necesaria para la operación. Por defecto, 0,0.

        Devuelve
        -------
        float
            Capital invertido = deuda + patrimonio - caja excedente.
        """
        return float(total_debt + total_equity - excess_cash)

    @staticmethod
    def roic(nopat: float, invested_capital: float) -> float:
        """Rentabilidad sobre el capital invertido.

        Parámetros
        ----------
        nopat : float
            Beneficio operativo después de impuestos.
        invested_capital : float
            Capital invertido (deuda + patrimonio - caja excedente).

        Devuelve
        -------
        float
            ROIC = NOPAT / capital invertido (en tanto por uno).
        """
        if invested_capital <= 0:
            raise ValueError("invested_capital debe ser positivo.")
        return float(nopat / invested_capital)

    @staticmethod
    def roic_spread(roic: float, wacc: float) -> float:
        """Diferencial de creación de valor: ROIC - WACC (positivo = crea valor)."""
        return float(roic - wacc)

    @staticmethod
    def dupont(
        net_income: float,
        revenue: float,
        total_assets: float,
        total_equity: float,
    ) -> tuple[float, float, float, float]:
        """Descomposición DuPont del ROE en tres factores.

        Parámetros
        ----------
        net_income : float
            Beneficio neto del periodo.
        revenue : float
            Ingresos totales del periodo.
        total_assets : float
            Activo total.
        total_equity : float
            Patrimonio neto total.

        Devuelve
        -------
        tuple[float, float, float, float]
            (margen_neto, rotación_del_activo, apalancamiento, roe), donde
            ROE = margen_neto * rotación * apalancamiento.
        """
        margin = net_income / revenue
        turnover = revenue / total_assets
        leverage = total_assets / total_equity
        roe = margin * turnover * leverage
        return (float(margin), float(turnover), float(leverage), float(roe))


class EarningsQuality:
    """Diagnóstico del ratio de devengos y del ciclo de conversión de caja."""

    @staticmethod
    def accruals_ratio(
        net_income: float,
        cfo: float,
        avg_total_assets: float,
    ) -> float:
        """Ratio de devengos basado en el flujo de caja.

        Parámetros
        ----------
        net_income : float
            Beneficio neto declarado.
        cfo : float
            Flujo de caja de explotación.
        avg_total_assets : float
            Activo total medio del periodo.

        Devuelve
        -------
        float
            (beneficio_neto - cfo) / activo_total_medio. Valores positivos y
            persistentes indican que el beneficio va por delante de la caja
            (menor calidad).
        """
        if avg_total_assets <= 0:
            raise ValueError("avg_total_assets debe ser positivo.")
        return float((net_income - cfo) / avg_total_assets)

    @staticmethod
    def days_sales_outstanding(receivables: float, revenue: float) -> float:
        """DSO = cuentas a cobrar / ingresos * 365."""
        return float(receivables / revenue * DAYS_PER_YEAR)

    @staticmethod
    def days_inventory_outstanding(inventory: float, cogs: float) -> float:
        """DIO = existencias / coste de ventas * 365."""
        return float(inventory / cogs * DAYS_PER_YEAR)

    @staticmethod
    def days_payables_outstanding(payables: float, cogs: float) -> float:
        """DPO = cuentas a pagar / coste de ventas * 365."""
        return float(payables / cogs * DAYS_PER_YEAR)

    @staticmethod
    def cash_conversion_cycle(dso: float, dio: float, dpo: float) -> float:
        """CCC = DSO + DIO - DPO (días).

        Un ciclo que se alarga consume caja a medida que el negocio crece; un
        ciclo negativo significa que los clientes financian el capital circulante.
        """
        return float(dso + dio - dpo)


class TaxBasis:
    """Base de coste e impuesto latente sobre plusvalías para rebalanceo fiscal."""

    @staticmethod
    def unrealized_gain(market_value: float, cost_basis: float) -> float:
        """Plusvalía latente (o pérdida si es negativa) = valor de mercado - base de coste."""
        return float(market_value - cost_basis)

    @staticmethod
    def embedded_tax_liability(
        market_value: float,
        cost_basis: float,
        tax_rate: float,
    ) -> float:
        """Impuesto que se pagaría si la posición se vendiera hoy.

        Parámetros
        ----------
        market_value : float
            Valor de mercado actual de la posición.
        cost_basis : float
            Base de coste fiscal (precio de compra ajustado por distribuciones
            reinvertidas, devolución de capital y reglas de pérdidas por venta y
            recompra).
        tax_rate : float
            Tipo aplicable a plusvalías (en tanto por uno). El tipo federal
            máximo de largo plazo es 0,238 (20 % de plusvalía + 3,8 % de NIIT) en 2026.

        Devuelve
        -------
        float
            max(plusvalía, 0) * tipo. Las pérdidas producen aquí impuesto cero
            (la cosecha de pérdidas se trata en la skill de eficiencia fiscal).
        """
        gain = market_value - cost_basis
        return float(max(gain, 0.0) * tax_rate)

    @staticmethod
    def after_tax_liquidation_value(
        market_value: float,
        cost_basis: float,
        tax_rate: float,
    ) -> float:
        """Valor de mercado neto del impuesto latente si se liquidara hoy por completo."""
        return float(
            market_value
            - TaxBasis.embedded_tax_liability(market_value, cost_basis, tax_rate)
        )


def _demo() -> None:
    """Ejecuta los cálculos de demostración (comportamiento por defecto)."""
    print("=" * 65)
    print("Análisis de estados financieros - Demo")
    print("=" * 65)

    # --- Ejemplo 1: construcción de la cuenta de resultados, EBITDA, FCFF, FCFE ---
    print("\n--- Construcción de la cuenta de resultados (millones) ---")
    revenue, cogs, sga, dna = 500.0, 300.0, 80.0, 30.0
    interest, tax_rate = 10.0, 0.25
    gross_profit = revenue - cogs
    ebit = gross_profit - sga - dna
    ebitda = FreeCashFlow.ebitda(ebit, dna)
    pretax = ebit - interest
    net_income = pretax * (1.0 - tax_rate)
    print(f"Ingresos: {revenue:.0f} M  Beneficio bruto: {gross_profit:.0f} M "
          f"({Profitability.gross_margin(gross_profit, revenue):.1%})")
    print(f"EBIT: {ebit:.0f} M ({Profitability.operating_margin(ebit, revenue):.1%})"
          f"  EBITDA: {ebitda:.0f} M")
    print(f"Beneficio neto: {net_income:.0f} M "
          f"({Profitability.net_margin(net_income, revenue):.1%})")

    print("\n--- Puentes del flujo de caja libre (millones) ---")
    change_nwc, capex, net_borrowing = 15.0, 35.0, 5.0
    cfo = FreeCashFlow.cfo_indirect(net_income, dna, change_nwc)
    fcff_a = FreeCashFlow.fcff_from_cfo(cfo, interest, tax_rate, capex)
    fcff_b = FreeCashFlow.fcff_from_ebit(ebit, tax_rate, dna, change_nwc, capex)
    fcfe_a = FreeCashFlow.fcfe_from_cfo(cfo, capex, net_borrowing)
    fcfe_b = FreeCashFlow.fcfe_from_fcff(fcff_a, interest, tax_rate, net_borrowing)
    print(f"CFO: {cfo:.1f} M")
    print(f"FCFF (desde CFO):  {fcff_a:.1f} M")
    print(f"FCFF (desde EBIT): {fcff_b:.1f} M  (las dos rutas coinciden)")
    print(f"FCFE (desde CFO):  {fcfe_a:.1f} M")
    print(f"FCFE (desde FCFF): {fcfe_b:.1f} M  (las dos rutas coinciden)")

    # --- Ejemplo 2: ROIC frente a WACC y DuPont ---
    print("\n--- ROIC frente a WACC (millones) ---")
    nopat = FreeCashFlow.nopat(ebit, tax_rate)
    ic = Profitability.invested_capital(
        total_debt=150.0, total_equity=300.0, excess_cash=50.0,
    )
    roic = Profitability.roic(nopat, ic)
    wacc = 0.09
    print(f"NOPAT: {nopat:.1f} M  Capital invertido: {ic:.0f} M")
    print(f"ROIC: {roic:.3%}  WACC: {wacc:.1%}  "
          f"Diferencial: {Profitability.roic_spread(roic, wacc):+.3%}")

    print("\n--- Descomposición DuPont ---")
    margin, turnover, leverage, roe = Profitability.dupont(
        net_income=60.0, revenue=500.0, total_assets=600.0, total_equity=300.0,
    )
    print(f"Margen neto: {margin:.1%}  Rotación del activo: {turnover:.4f}  "
          f"Apalancamiento: {leverage:.1f}x")
    print(f"ROE = {margin:.1%} x {turnover:.4f} x {leverage:.1f} = {roe:.1%}")

    # --- Ejemplo 3: calidad del beneficio ---
    print("\n--- Ratio de devengos ---")
    acc_x = EarningsQuality.accruals_ratio(80.0, 30.0, 500.0)
    acc_y = EarningsQuality.accruals_ratio(80.0, 95.0, 500.0)
    print(f"Empresa X (BN 80 M, CFO 30 M): {acc_x:+.1%}  <- señal de alarma")
    print(f"Empresa Y (BN 80 M, CFO 95 M): {acc_y:+.1%}  <- respaldado por caja")

    print("\n--- Ciclo de conversión de caja ---")
    dso = EarningsQuality.days_sales_outstanding(75.0, 500.0)
    dio = EarningsQuality.days_inventory_outstanding(60.0, 300.0)
    dpo = EarningsQuality.days_payables_outstanding(45.0, 300.0)
    ccc = EarningsQuality.cash_conversion_cycle(dso, dio, dpo)
    print(f"DSO: {dso:.2f} días  DIO: {dio:.2f} días  DPO: {dpo:.2f} días")
    print(f"CCC: {ccc:.2f} días")

    # --- Impuesto latente para rebalancear ---
    print("\n--- Impuesto latente (base de coste) ---")
    mv, basis, ltcg = 150_000.0, 100_000.0, 0.238
    gain = TaxBasis.unrealized_gain(mv, basis)
    tax = TaxBasis.embedded_tax_liability(mv, basis, ltcg)
    after_tax = TaxBasis.after_tax_liquidation_value(mv, basis, ltcg)
    print(f"Valor de mercado: {mv:,.0f} $  Base de coste: {basis:,.0f} $")
    print(f"Plusvalía latente: {gain:,.0f} $  Impuesto al {ltcg:.1%} (en 2026): {tax:,.0f} $")
    print(f"Valor de liquidación después de impuestos: {after_tax:,.0f} $")
    print(f"Coste fiscal de vender todo: {tax / mv:.1%} del valor de la posición")

    print("\n" + "=" * 65)
    print("Demo completada.")
    print("=" * 65)


def _verify() -> None:
    """Comprueba los cálculos de la demo contra los ejemplos de SKILL.md."""
    checks: list[tuple[str, float, float]] = []

    # Ejemplo 1 de SKILL.md: EBITDA, FCFF y FCFE
    revenue, cogs, sga, dna = 500.0, 300.0, 80.0, 30.0
    interest, tax_rate = 10.0, 0.25
    gross_profit = revenue - cogs
    ebit = gross_profit - sga - dna
    net_income = (ebit - interest) * (1.0 - tax_rate)
    cfo = FreeCashFlow.cfo_indirect(net_income, dna, change_in_nwc=15.0)
    checks.append(("Ejemplo 1 EBITDA (M)", FreeCashFlow.ebitda(ebit, dna), 120.0))
    checks.append(("Ejemplo 1 beneficio neto (M)", net_income, 60.0))
    checks.append((
        "Ejemplo 1 margen bruto",
        Profitability.gross_margin(gross_profit, revenue), 0.40,
    ))
    checks.append((
        "Ejemplo 1 margen operativo",
        Profitability.operating_margin(ebit, revenue), 0.18,
    ))
    checks.append((
        "Ejemplo 1 margen neto",
        Profitability.net_margin(net_income, revenue), 0.12,
    ))
    checks.append(("Ejemplo 1 CFO (M)", cfo, 75.0))
    checks.append((
        "Ejemplo 1 FCFF desde CFO (M)",
        FreeCashFlow.fcff_from_cfo(cfo, interest, tax_rate, capex=35.0), 47.5,
    ))
    checks.append((
        "Ejemplo 1 FCFF desde EBIT (M)",
        FreeCashFlow.fcff_from_ebit(ebit, tax_rate, dna, 15.0, 35.0), 47.5,
    ))
    checks.append((
        "Ejemplo 1 FCFE desde CFO (M)",
        FreeCashFlow.fcfe_from_cfo(cfo, capex=35.0, net_borrowing=5.0), 45.0,
    ))
    checks.append((
        "Ejemplo 1 FCFE desde FCFF (M)",
        FreeCashFlow.fcfe_from_fcff(47.5, interest, tax_rate, 5.0), 45.0,
    ))

    # Ejemplo 2 de SKILL.md: ROIC frente a WACC y DuPont
    nopat = FreeCashFlow.nopat(ebit, tax_rate)
    ic = Profitability.invested_capital(150.0, 300.0, 50.0)
    checks.append(("Ejemplo 2 NOPAT (M)", nopat, 67.5))
    checks.append(("Ejemplo 2 capital invertido (M)", ic, 400.0))
    checks.append(("Ejemplo 2 ROIC", Profitability.roic(nopat, ic), 0.16875))
    margin, turnover, leverage, roe = Profitability.dupont(60.0, 500.0, 600.0, 300.0)
    checks.append(("Ejemplo 2 DuPont margen neto", margin, 0.12))
    checks.append(("Ejemplo 2 DuPont rotación del activo", turnover, 500.0 / 600.0))
    checks.append(("Ejemplo 2 DuPont apalancamiento", leverage, 2.0))
    checks.append(("Ejemplo 2 DuPont ROE", roe, 0.20))

    # Ejemplo 3 de SKILL.md: calidad del beneficio e impuesto latente
    checks.append((
        "Ejemplo 3 ratio de devengos X",
        EarningsQuality.accruals_ratio(80.0, 30.0, 500.0), 0.10,
    ))
    checks.append((
        "Ejemplo 3 ratio de devengos Y",
        EarningsQuality.accruals_ratio(80.0, 95.0, 500.0), -0.03,
    ))
    dso = EarningsQuality.days_sales_outstanding(75.0, 500.0)
    dio = EarningsQuality.days_inventory_outstanding(60.0, 300.0)
    dpo = EarningsQuality.days_payables_outstanding(45.0, 300.0)
    checks.append(("Ejemplo 3 DSO (días)", dso, 54.75))
    checks.append(("Ejemplo 3 DIO (días)", dio, 73.0))
    checks.append(("Ejemplo 3 DPO (días)", dpo, 54.75))
    checks.append((
        "Ejemplo 3 CCC (días)",
        EarningsQuality.cash_conversion_cycle(dso, dio, dpo), 73.0,
    ))
    checks.append((
        "Ejemplo 3 impuesto latente ($)",
        TaxBasis.embedded_tax_liability(150_000.0, 100_000.0, 0.238), 11_900.0,
    ))
    checks.append((
        "Ejemplo 3 valor después de impuestos ($)",
        TaxBasis.after_tax_liquidation_value(150_000.0, 100_000.0, 0.238),
        138_100.0,
    ))

    failures = 0
    for name, got, expected in checks:
        ok = math.isclose(got, expected, rel_tol=1e-3, abs_tol=1e-9)
        print(f"{'OK' if ok else 'FALLO'}: {name}: real {got:,.6g}, esperado {expected:,.6g}")
        failures += 0 if ok else 1
    if failures:
        print(f"FALLO: {failures} de {len(checks)} comprobaciones fallaron.")
        sys.exit(1)
    print(f"OK: las {len(checks)} comprobaciones pasaron.")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="financial_statements.py",
        description=(
            "Implementación de referencia del análisis de estados financieros. Clases "
            "principales: FreeCashFlow (ebitda, nopat, cfo_indirect, "
            "fcff_from_cfo, fcff_from_ebit, fcfe_from_cfo, fcfe_from_fcff), "
            "Profitability (gross_margin, operating_margin, net_margin, "
            "invested_capital, roic, roic_spread, dupont), EarningsQuality "
            "(accruals_ratio, days_sales_outstanding, "
            "days_inventory_outstanding, days_payables_outstanding, "
            "cash_conversion_cycle), TaxBasis (unrealized_gain, "
            "embedded_tax_liability, after_tax_liquidation_value)."
        ),
        epilog=(
            "Pensado principalmente para importarse como módulo: "
            "from financial_statements import FreeCashFlow, Profitability, "
            "EarningsQuality, TaxBasis. "
            "Ejecútalo sin argumentos para imprimir una demo."
        ),
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help=(
            "ejecuta los cálculos de la demo y comprueba que las salidas clave "
            "coinciden con los ejemplos de SKILL.md (sale con código distinto de "
            "cero si no coinciden)"
        ),
    )
    return parser


if __name__ == "__main__":
    args = _build_parser().parse_args()
    if args.verify:
        _verify()
    else:
        _demo()