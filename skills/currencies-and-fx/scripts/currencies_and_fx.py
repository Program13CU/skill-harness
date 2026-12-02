# /// script
# dependencies = []
# requires-python = ">=3.11"
# ///
"""
Divisas y tipo de cambio
========================
Paridad cubierta de tipos de interés, tipos de cambio a plazo, deducción de
tipos cruzados, rentabilidades cubiertas de divisa y descomposición de la
rentabilidad internacional sin cubrir.

Forma parte de la Capa 2 (clases de activo) del marco de skills financieras.
"""

import argparse
import sys


class FXForward:
    """Cálculos de tipo de cambio a plazo y paridad de tipos de interés.

    Todos los métodos son estáticos: estas relaciones de precio basadas en
    arbitraje no necesitan estado.
    """

    @staticmethod
    def forward_rate(
        spot: float,
        domestic_rate: float,
        foreign_rate: float,
        periods: float = 1.0,
    ) -> float:
        """Calcula el tipo de cambio a plazo con la paridad cubierta de tipos de interés.

        F = S * (1 + r_d)^t / (1 + r_f)^t

        Parámetros
        ----------
        spot : float
            Tipo de cambio al contado (divisa nacional por unidad de divisa extranjera).
        domestic_rate : float
            Tipo de interés nacional (anualizado, en tanto por uno).
        foreign_rate : float
            Tipo de interés extranjero (anualizado, en tanto por uno).
        periods : float, opcional
            Tiempo hasta el vencimiento en años. Por defecto, 1,0.

        Devuelve
        -------
        float
            Tipo de cambio a plazo.
        """
        return spot * ((1.0 + domestic_rate) ** periods) / ((1.0 + foreign_rate) ** periods)

    @staticmethod
    def forward_premium(
        spot: float,
        forward: float,
    ) -> float:
        """Calcula la prima (o descuento) a plazo como fracción del contado.

        Prima a plazo = (F - S) / S

        Parámetros
        ----------
        spot : float
            Tipo de cambio al contado.
        forward : float
            Tipo de cambio a plazo.

        Devuelve
        -------
        float
            Prima a plazo (positiva) o descuento (negativo) en tanto por uno.
        """
        return (forward - spot) / spot

    @staticmethod
    def forward_premium_from_rates(
        domestic_rate: float,
        foreign_rate: float,
    ) -> float:
        """Calcula la prima a plazo directamente desde el diferencial de tipos.

        Prima a plazo = (r_d - r_f) / (1 + r_f)

        Parámetros
        ----------
        domestic_rate : float
            Tipo de interés nacional (anualizado, en tanto por uno).
        foreign_rate : float
            Tipo de interés extranjero (anualizado, en tanto por uno).

        Devuelve
        -------
        float
            Prima a plazo (en tanto por uno).
        """
        return (domestic_rate - foreign_rate) / (1.0 + foreign_rate)

    @staticmethod
    def hedging_cost(
        domestic_rate: float,
        foreign_rate: float,
    ) -> float:
        """Aproxima el coste (o beneficio) anualizado de cubrir la exposición cambiaria.

        Coste de cobertura ~ r_d - r_f

        Cuando el tipo nacional supera al extranjero, cubrir genera una
        rentabilidad positiva (beneficio). Cuando es menor, cubrir tiene un coste.

        Parámetros
        ----------
        domestic_rate : float
            Tipo de interés nacional (anualizado, en tanto por uno).
        foreign_rate : float
            Tipo de interés extranjero (anualizado, en tanto por uno).

        Devuelve
        -------
        float
            Coste aproximado de cobertura (negativo = coste, positivo = beneficio).
        """
        return domestic_rate - foreign_rate


class CrossRate:
    """Deducción de tipos cruzados a partir de cotizaciones frente a una divisa común."""

    @staticmethod
    def compute(
        rate_a_per_c: float,
        rate_b_per_c: float,
    ) -> float:
        """Deduce el tipo cruzado A/B a partir de tipos cotizados frente a una divisa común C.

        A/B = (A/C) / (B/C)

        Parámetros
        ----------
        rate_a_per_c : float
            Tipo de cambio: unidades de la divisa A por unidad de la divisa C.
        rate_b_per_c : float
            Tipo de cambio: unidades de la divisa B por unidad de la divisa C.
            Debe ser positivo.

        Devuelve
        -------
        float
            Tipo cruzado: unidades de A por unidad de B.

        Lanza
        -----
        ValueError
            Si rate_b_per_c <= 0.
        """
        if rate_b_per_c <= 0:
            raise ValueError(f"rate_b_per_c debe ser positivo, se recibió {rate_b_per_c}.")
        return rate_a_per_c / rate_b_per_c

    @staticmethod
    def triangular_arbitrage_check(
        rate_ab: float,
        rate_bc: float,
        rate_ac: float,
        tolerance: float = 1e-6,
    ) -> dict:
        """Comprueba si existe una oportunidad de arbitraje triangular.

        Si A/B * B/C != A/C (dentro de la tolerancia), existe arbitraje.

        Parámetros
        ----------
        rate_ab : float
            Tipo de cambio A por B.
        rate_bc : float
            Tipo de cambio B por C.
        rate_ac : float
            Tipo de cambio A por C.
        tolerance : float, opcional
            Desviación máxima antes de señalar arbitraje. Por defecto, 1e-6.

        Devuelve
        -------
        dict
            Claves: 'implied_ac' (float), 'actual_ac' (float),
            'deviation' (float), 'arbitrage_exists' (bool).
        """
        implied_ac = rate_ab * rate_bc
        deviation = abs(implied_ac - rate_ac)
        return {
            "implied_ac": implied_ac,
            "actual_ac": rate_ac,
            "deviation": deviation,
            "arbitrage_exists": deviation > tolerance,
        }


class InternationalReturn:
    """Descompone y cubre rentabilidades de inversiones internacionales.

    La rentabilidad de un inversor en un activo extranjero combina la
    rentabilidad del activo en divisa local y la rentabilidad de la divisa
    (variación del tipo de cambio).
    """

    @staticmethod
    def unhedged_return(
        local_return: float,
        currency_return: float,
    ) -> float:
        """Calcula la rentabilidad sin cubrir de una inversión extranjera.

        R_sin_cubrir = (1 + R_local) * (1 + R_divisa) - 1

        Parámetros
        ----------
        local_return : float
            Rentabilidad del activo en divisa local (extranjera), en tanto por uno.
        currency_return : float
            Variación del tipo de cambio: positiva significa que la divisa
            extranjera se apreció frente a la nacional (en tanto por uno).

        Devuelve
        -------
        float
            Rentabilidad sin cubrir en divisa nacional (en tanto por uno).
        """
        return (1.0 + local_return) * (1.0 + currency_return) - 1.0

    @staticmethod
    def currency_return(
        spot_begin: float,
        spot_end: float,
    ) -> float:
        """Calcula la rentabilidad de la divisa a partir de la variación del tipo al contado.

        R_divisa = (S_fin - S_ini) / S_ini

        donde S es divisa nacional por divisa extranjera.

        Parámetros
        ----------
        spot_begin : float
            Tipo al contado al inicio del periodo. Debe ser positivo.
        spot_end : float
            Tipo al contado al final del periodo.

        Devuelve
        -------
        float
            Rentabilidad de la divisa (en tanto por uno).
        """
        if spot_begin <= 0:
            raise ValueError(f"spot_begin debe ser positivo, se recibió {spot_begin}.")
        return (spot_end - spot_begin) / spot_begin

    @staticmethod
    def hedged_return(
        local_return: float,
        domestic_rate: float,
        foreign_rate: float,
    ) -> float:
        """Calcula la rentabilidad cubierta de una inversión extranjera.

        Un inversor totalmente cubierto gana la rentabilidad local del activo más
        el diferencial de tipos de interés (beneficio o coste de cobertura según la CIP).

        R_cubierta ~ R_local + (r_d - r_f)

        Parámetros
        ----------
        local_return : float
            Rentabilidad del activo en divisa local (extranjera), en tanto por uno.
        domestic_rate : float
            Tipo de interés nacional del periodo de cobertura (en tanto por uno).
        foreign_rate : float
            Tipo de interés extranjero del periodo de cobertura (en tanto por uno).

        Devuelve
        -------
        float
            Rentabilidad cubierta en divisa nacional (en tanto por uno).
        """
        return local_return + (domestic_rate - foreign_rate)

    @staticmethod
    def return_decomposition(
        local_return: float,
        currency_return: float,
    ) -> dict[str, float]:
        """Descompone la rentabilidad internacional sin cubrir en sus componentes.

        R_total = R_local + R_divisa + R_local * R_divisa

        Parámetros
        ----------
        local_return : float
            Rentabilidad del activo en divisa local (en tanto por uno).
        currency_return : float
            Rentabilidad de la divisa (en tanto por uno).

        Devuelve
        -------
        dict[str, float]
            Claves: 'local_return', 'currency_return', 'interaction_term',
            'total_return'.
        """
        interaction = local_return * currency_return
        total = local_return + currency_return + interaction
        return {
            "local_return": local_return,
            "currency_return": currency_return,
            "interaction_term": interaction,
            "total_return": total,
        }


class RealExchangeRate:
    """Cálculos de tipo de cambio real y paridad de poder adquisitivo."""

    @staticmethod
    def real_rate(
        nominal_rate: float,
        foreign_price_level: float,
        domestic_price_level: float,
    ) -> float:
        """Calcula el tipo de cambio real.

        q = e * (P* / P)

        Parámetros
        ----------
        nominal_rate : float
            Tipo de cambio nominal (nacional por extranjera).
        foreign_price_level : float
            Índice de precios extranjero. Debe ser positivo.
        domestic_price_level : float
            Índice de precios nacional. Debe ser positivo.

        Devuelve
        -------
        float
            Tipo de cambio real.
        """
        if foreign_price_level <= 0 or domestic_price_level <= 0:
            raise ValueError("Los niveles de precios deben ser positivos.")
        return nominal_rate * (foreign_price_level / domestic_price_level)

    @staticmethod
    def ppp_implied_rate(
        domestic_price_level: float,
        foreign_price_level: float,
    ) -> float:
        """Calcula el tipo de cambio implícito por la PPA.

        S_ppa = P_nacional / P_extranjero

        Parámetros
        ----------
        domestic_price_level : float
            Nivel de precios nacional. Debe ser positivo.
        foreign_price_level : float
            Nivel de precios extranjero. Debe ser positivo.

        Devuelve
        -------
        float
            Tipo de cambio implícito por la PPA (nacional por extranjera).
        """
        if foreign_price_level <= 0 or domestic_price_level <= 0:
            raise ValueError("Los niveles de precios deben ser positivos.")
        return domestic_price_level / foreign_price_level


def _demo() -> None:
    # ----------------------------------------------------------------
    # Demo: cálculos de divisas y tipos de cambio
    # ----------------------------------------------------------------
    print("=" * 60)
    print("Divisas y tipo de cambio - Demo")
    print("=" * 60)

    # --- Tipo a plazo (ejemplo USD/JPY de SKILL.md) ---
    print("\n--- Cálculo del tipo a plazo ---")
    spot_usdjpy = 150.0
    us_rate = 0.05
    jp_rate = 0.005

    # Nota: USD/JPY significa yenes por dólar. La divisa nacional es el JPY
    # al calcular F en términos de yenes.
    fwd = FXForward.forward_rate(
        spot=spot_usdjpy, domestic_rate=jp_rate, foreign_rate=us_rate, periods=1.0
    )
    print(f"USD/JPY al contado: {spot_usdjpy:.2f}")
    print(f"Tipo a 1 año en EE. UU.: {us_rate:.2%}, en Japón: {jp_rate:.2%}")
    print(f"Plazo a 1 año: {fwd:.2f} JPY/USD")
    prem = FXForward.forward_premium(spot=spot_usdjpy, forward=fwd)
    print(f"Prima a plazo (JPY): {prem:.4f} ({prem*100:.2f}%)")

    # --- Ejemplo de cobertura de un inversor en euros de SKILL.md ---
    print("\n--- Coste o beneficio de la cobertura ---")
    spot_eurusd = 1.10
    eur_rate = 0.03
    usd_rate = 0.05

    fwd_eurusd = FXForward.forward_rate(
        spot=spot_eurusd, domestic_rate=eur_rate, foreign_rate=usd_rate
    )
    print(f"EUR/USD al contado: {spot_eurusd:.4f}")
    print(f"EUR/USD a plazo: {fwd_eurusd:.4f}")
    hedge_cost = FXForward.hedging_cost(
        domestic_rate=eur_rate, foreign_rate=usd_rate
    )
    print(f"Coste de cobertura para el inversor en euros: {hedge_cost:.4f} ({hedge_cost*100:.2f}%)")
    hedge_benefit = (spot_eurusd - fwd_eurusd) / spot_eurusd
    print(f"Beneficio de la cobertura (desde el plazo): {hedge_benefit:.4f} ({hedge_benefit*100:.2f}%)")

    # --- Tipo cruzado ---
    print("\n--- Deducción del tipo cruzado ---")
    eur_usd = 1.10
    gbp_usd = 1.27
    eur_gbp = CrossRate.compute(rate_a_per_c=eur_usd, rate_b_per_c=gbp_usd)
    print(f"EUR/USD = {eur_usd}, GBP/USD = {gbp_usd}")
    print(f"EUR/GBP = {eur_gbp:.4f}")

    # Comprobación de arbitraje triangular
    arb = CrossRate.triangular_arbitrage_check(
        rate_ab=eur_usd, rate_bc=1.0 / gbp_usd, rate_ac=eur_gbp
    )
    print(f"Arbitraje triangular: desviación = {arb['deviation']:.8f}, "
          f"arbitraje = {arb['arbitrage_exists']}")

    # --- Rentabilidad internacional sin cubrir ---
    print("\n--- Descomposición de la rentabilidad internacional ---")
    local_ret = 0.08  # 8 % de rentabilidad local en renta variable
    fx_ret = -0.03    # la divisa extranjera se depreció un 3 %

    decomp = InternationalReturn.return_decomposition(
        local_return=local_ret, currency_return=fx_ret
    )
    print(f"Rentabilidad local:      {decomp['local_return']:.4f} ({decomp['local_return']*100:.2f}%)")
    print(f"Rentabilidad de divisa:  {decomp['currency_return']:.4f} ({decomp['currency_return']*100:.2f}%)")
    print(f"Término de interacción:  {decomp['interaction_term']:.4f} ({decomp['interaction_term']*100:.2f}%)")
    print(f"Total (sin cubrir):      {decomp['total_return']:.4f} ({decomp['total_return']*100:.2f}%)")

    hedged = InternationalReturn.hedged_return(
        local_return=local_ret, domestic_rate=0.05, foreign_rate=0.03
    )
    print(f"Rentabilidad cubierta:   {hedged:.4f} ({hedged*100:.2f}%)")

    # --- Tipo de cambio real ---
    print("\n--- Tipo de cambio real ---")
    nominal = 1.10  # EUR/USD nominal
    us_cpi = 310.0
    eu_cpi = 125.0  # IPCA de la eurozona
    real = RealExchangeRate.real_rate(
        nominal_rate=nominal, foreign_price_level=us_cpi, domestic_price_level=eu_cpi
    )
    print(f"EUR/USD nominal: {nominal:.2f}")
    print(f"EUR/USD real:    {real:.4f}")

    ppp = RealExchangeRate.ppp_implied_rate(
        domestic_price_level=eu_cpi, foreign_price_level=us_cpi
    )
    print(f"EUR/USD implícito por la PPA: {ppp:.4f}")
    print(f"Desviación real frente a la PPA: {((nominal / ppp) - 1)*100:.1f}%")

    print("\n" + "=" * 60)
    print("Demo completada.")
    print("=" * 60)

def _check(failures: list, name: str, actual: float, expected: float, tol: float) -> None:
    """Registra el resultado de una comprobación de verificación."""
    ok = abs(actual - expected) <= tol
    status = "OK" if ok else "FALLO"
    print(f"  [{status}] {name}: real={actual:.6g}, esperado={expected:.6g}, tol={tol:.2g}")
    if not ok:
        failures.append(name)

def _verify() -> None:
    """Comprueba las salidas clave contra los ejemplos de SKILL.md."""
    failures: list = []

    # Ejemplo 1 de SKILL.md: plazo a 1 año USD/JPY
    fwd = FXForward.forward_rate(spot=150.0, domestic_rate=0.005, foreign_rate=0.05)
    _check(failures, "Ej1 plazo 1 año JPY/USD", fwd, 143.5714, 0.01)

    # Ejemplo 2 de SKILL.md: inversor en euros que cubre dólares
    fwd_eur = FXForward.forward_rate(spot=1.10, domestic_rate=0.03, foreign_rate=0.05)
    _check(failures, "Ej2 EUR/USD a plazo", fwd_eur, 1.0790, 1e-3)
    benefit = (1.10 - fwd_eur) / 1.10
    _check(failures, "Ej2 beneficio de la cobertura", benefit, 0.019048, 1e-4)

    # Concepto básico: tipo cruzado EUR/GBP
    _check(failures, "tipo cruzado EUR/GBP", CrossRate.compute(1.10, 1.27), 0.8661, 1e-4)

    if failures:
        print(f"\n{len(failures)} comprobación(es) FALLIDA(S): {', '.join(failures)}")
        sys.exit(1)
    print("\nTodas las comprobaciones pasaron.")

def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__.strip().splitlines()[2] if __doc__ else "",
        epilog=(
            "Proporciona: FXForward, CrossRate, InternationalReturn, RealExchangeRate. "
            "Para uso programático, importa este módulo (currencies_and_fx) en lugar de ejecutarlo. "
            "La ejecución sin argumentos lanza una demo cuyos valores impresos coinciden con los "
            "ejemplos de SKILL.md; --verify comprueba esos valores y sale con código distinto de "
            "cero si no coinciden."
        ),
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="ejecuta las comprobaciones contra los valores de los ejemplos de SKILL.md",
    )
    args = parser.parse_args()
    if args.verify:
        _verify()
    else:
        _demo()


if __name__ == "__main__":
    main()