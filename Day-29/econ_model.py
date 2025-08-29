"""Day 29 - Comparative Advantage, Exchange Rates and Balance of Payments."""

# Output per worker-day: country -> (motors, textile units)
PRODUCTIVITY = {"India": (6.0, 12.0), "Vietnam": (4.0, 14.0)}


def opportunity_costs(motors, textiles):
    """(textile units given up per motor, motors given up per textile unit)."""
    return textiles / motors, motors / textiles


def gains_from_trade(days=100, trade_motors=300.0, terms=2.5):
    """Extra textile units each country gets by specialising and trading
    `trade_motors` motors at `terms` textile units per motor."""
    in_m, in_t = PRODUCTIVITY["India"]
    vn_m, vn_t = PRODUCTIVITY["Vietnam"]
    india_auta_t = (days - trade_motors / in_m) * in_t
    viet_auta_t = (days - trade_motors / vn_m) * vn_t
    india_trade_t = trade_motors * terms
    viet_trade_t = days * vn_t - trade_motors * terms
    return india_trade_t - india_auta_t, viet_trade_t - viet_auta_t


def ppp_rate(price_home, price_foreign):
    """Absolute PPP: S = P_home / P_foreign (home currency per foreign unit)."""
    return price_home / price_foreign


def cross_rate(a_per_usd, b_per_usd):
    return a_per_usd / b_per_usd


def main():
    for country, (m, t) in PRODUCTIVITY.items():
        oc_m, oc_t = opportunity_costs(m, t)
        print(f"{country}: 1 motor costs {oc_m:.2f} textile units; "
              f"1 textile unit costs {oc_t:.3f} motors")
    gain_in, gain_vn = gains_from_trade()
    print("Terms of trade 1 motor = 2.5 textile units (between 2.0 and 3.5)")
    print(f"Gain in textile units: India +{gain_in:.0f}, Vietnam +{gain_vn:.0f}")
    # Purchasing power parity for an engineering workstation
    s_ppp, market = ppp_rate(90000, 1100), 84.0
    state = "undervalued" if market > s_ppp else "overvalued"
    print(f"\nPPP rate = {s_ppp:.2f} INR/USD vs market {market:.2f} -> rupee {state}")
    print(f"INR per JPY cross rate = {cross_rate(84.0, 150.0):.4f}")
    print(f"Real exchange rate = {market * 1100 / 90000:.4f}")
    # Balance of payments (USD billion)
    goods, services, income, transfers = -180.0, 90.0, -25.0, 80.0
    current = goods + services + income + transfers
    capital = 55.0 + 20.0 + 10.0              # FDI + portfolio + loans
    errors = -3.0
    reserve_change = -(current + capital + errors)
    print(f"\nCurrent account = {current:.1f}, capital/financial = {capital:.1f}")
    print(f"Required change in reserves = {reserve_change:.1f} (negative = accumulation)")
    # Marshall-Lerner: depreciation helps the trade balance if |Ex| + |Em| > 1
    ex, em = 0.7, 0.6
    print(f"Marshall-Lerner satisfied: {ex + em > 1}")


if __name__ == "__main__":
    main()
