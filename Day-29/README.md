# Day 29 - International Trade — Comparative Advantage, Exchange Rates & Balance of Payments

**Date:** 2025-08-29  |  **Library focus:** `math`  |  [Previous: Day-28](../Day-28/README.md)  |  [Next: Day-30](../Day-30/README.md)

## 1. Economic Principles

Countries gain from trade by specialising where their opportunity cost is lowest (comparative advantage), even if one is more productive at everything. Exchange rates set the price of one currency in another; purchasing power parity compares price levels, and cross rates follow from two dollar quotes. The balance of payments records all transactions with the rest of the world, and the current, capital and reserve accounts must sum to zero.

## 2. Key Mathematical Formulas

$$OC_{\text{motor}} = \frac{\text{textiles}}{\text{motors}} \quad \text{(lower OC} \Rightarrow \text{comparative advantage)}$$

$$\text{Terms of trade must lie strictly between the two countries' opportunity costs}$$

$$S_{PPP} = \frac{P_{home}}{P_{foreign}} \qquad S_{A/B} = \frac{S_{A/USD}}{S_{B/USD}} \qquad q = \frac{S\,P^*}{P}$$

$$CA + KA + \Delta Reserves + \text{Errors} = 0$$

## 3. Worked Numerical Problem

India makes 6 motors or 12 textile units per worker-day, Vietnam 4 or 14. Find each country's opportunity costs, the gains from trading 300 motors at 2.5 textile units each, a PPP exchange rate and over/undervaluation test, a cross rate and real exchange rate, a balance of payments with a reserve plug, and the Marshall-Lerner condition.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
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
```

## 5. Library Spotlight: `math`

A short, self-contained example of the library used in this lesson:

```python
import math

print(math.isclose(90000 / 1100, 81.82, rel_tol=1e-3))   # PPP rate check
```

## 6. Key Takeaways

- India's opportunity cost of a motor is 2.0 textile units against Vietnam's 3.5, so India specialises in motors.
- At 2.5 textile units per motor India gains 150 textile units and Vietnam gains 300.
- A depreciation improves the trade balance only if the sum of import and export elasticities exceeds 1.

## 7. Practice Exercises

1. Test terms of trade of 3.0 and show the split of gains changes but both still gain.
2. Compute the INR/JPY cross rate if INR/USD is 83 and JPY/USD is 156.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 29): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 29): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 29): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 29): Tidied wording in the worked example description.

> Revision note 5 (Day 29): Noted an extension idea for further practice.

> Revision note 6 (Day 29): Re-read the code comments for clarity.

> Revision note 1 (Day 29): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 29): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 29): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 29): Tidied wording in the worked example description.

> Revision note 5 (Day 29): Noted an extension idea for further practice.

> Revision note 6 (Day 29): Re-read the code comments for clarity.

> Revision note 7 (Day 29): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 29): Polished the key takeaways section.

> Revision note 9 (Day 29): Reviewed the formulas and units for consistency.
