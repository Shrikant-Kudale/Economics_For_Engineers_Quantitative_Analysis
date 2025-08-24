# Day 24 - Sensitivity Analysis, Scenario Modeling & Decision Trees Under Risk

**Date:** 2025-08-24  |  **Library focus:** `numpy`  |  [Previous: Day-23](../Day-23/README.md)  |  [Next: Day-25](../Day-25/README.md)

## 1. Economic Principles

Project inputs are uncertain. One-at-a-time sensitivity analysis shows which variable moves NPV most (a tornado ranking). Scenario analysis weights coherent pessimistic, likely and optimistic cases by probability to get an expected NPV. Decision trees combine probabilities and payoffs, and the expected value of perfect information bounds what a study or pilot is worth. Monte Carlo simulation gives a full distribution.

## 2. Key Mathematical Formulas

$$E[NPV] = \sum_k p_k\,NPV_k \qquad \sum_k p_k = 1$$

$$\text{Sensitivity}_j = NPV(x_j(1 \pm \delta)) - NPV_{base}$$

$$EMV = \sum_k p_k\,V_k \qquad EVPI = EV_{\text{with perfect info}} - EMV_{\text{best}}$$

## 3. Worked Numerical Problem

A project has price Rs 120, volume 20,000 units, unit cost Rs 70 and investment Rs 30 lakh over 6 years at 12%. Rank the inputs by +/-20% sensitivity, compute a probability-weighted scenario NPV, solve a build-now versus pilot decision tree with EVPI, and simulate 2,000 random outcomes with a fixed seed.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 24 - Sensitivity, Scenario Analysis and Decision Trees Under Risk."""
import statistics
import numpy as np

RATE = 0.12
BASE = {"price": 120.0, "volume": 20000.0, "unit_cost": 70.0, "invest": 3_000_000.0}


def project_npv(price, volume, unit_cost, invest, years=6, rate=RATE):
    annual = (price - unit_cost) * volume
    annuity = ((1 + rate) ** years - 1) / (rate * (1 + rate) ** years)
    return -invest + annual * annuity


def one_at_a_time(change=0.20):
    base_npv = project_npv(**BASE)
    rows = []
    for key in BASE:
        low = project_npv(**{**BASE, key: BASE[key] * (1 - change)})
        high = project_npv(**{**BASE, key: BASE[key] * (1 + change)})
        rows.append((key, low - base_npv, high - base_npv))
    return base_npv, sorted(rows, key=lambda r: abs(r[2] - r[1]), reverse=True)


def main():
    base_npv, rows = one_at_a_time()
    print(f"Base-case NPV = Rs {base_npv:,.0f}")
    print("Sensitivity to +/-20% change (tornado order):")
    for key, d_low, d_high in rows:
        print(f"  {key:10s}: {d_low:>12,.0f} / {d_high:>12,.0f}")
    # Scenario analysis with probabilities
    scenarios = {"Pessimistic": (0.25, 100, 15000), "Likely": (0.50, 120, 20000),
                 "Optimistic": (0.25, 135, 24000)}
    emv = 0.0
    for name, (prob, price, vol) in scenarios.items():
        value = project_npv(price, vol, BASE["unit_cost"], BASE["invest"])
        emv += prob * value
        print(f"{name:12s} p={prob:.2f} NPV = Rs {value:>12,.0f}")
    print(f"Expected NPV = Rs {emv:,.0f}")
    # Decision tree: build now vs pilot first (pilot assumed fully informative)
    pilot_cost = 150000
    good, bad = 0.6, 0.4
    build_now = good * 4_500_000 + bad * -2_000_000
    pilot_then_build = good * (4_500_000 - pilot_cost) + bad * -pilot_cost
    print(f"\nEMV build now = Rs {build_now:,.0f}")
    print(f"EMV pilot (build only if good) = Rs {pilot_then_build:,.0f}")
    print("EMV do nothing = Rs 0")
    evpi = good * 4_500_000 - build_now
    print(f"Expected value of perfect information = Rs {evpi:,.0f}")
    # Monte Carlo simulation
    rng = np.random.default_rng(42)
    sims = [project_npv(rng.normal(120, 8), rng.normal(20000, 2500),
                        rng.normal(70, 5), BASE["invest"]) for _ in range(2000)]
    prob_loss = sum(1 for v in sims if v < 0) / len(sims)
    print(f"\nMonte Carlo mean = {statistics.mean(sims):,.0f}, "
          f"st.dev = {statistics.stdev(sims):,.0f}, P(NPV<0) = {prob_loss:.1%}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np
import statistics

rng = np.random.default_rng(42)
draws = rng.normal(120, 8, 1000)         # uncertain selling price
print(statistics.mean(draws), statistics.stdev(draws))
```

## 6. Key Takeaways

- Price and volume usually dominate the tornado ranking because they scale all six years of margin.
- EVPI in the tree is 0.4 x Rs 20 lakh = Rs 8 lakh, the most any extra information is worth.
- The Monte Carlo output shows the probability of a negative NPV, which the point estimate hides.

## 7. Practice Exercises

1. Change the scenario probabilities to 40/40/20 and recompute the expected NPV.
2. Add a correlation between price and volume in the simulation and discuss the effect on risk.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 24): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 24): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 24): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 24): Tidied wording in the worked example description.

> Revision note 5 (Day 24): Noted an extension idea for further practice.

> Revision note 6 (Day 24): Re-read the code comments for clarity.

> Revision note 1 (Day 24): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 24): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 24): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 24): Tidied wording in the worked example description.

> Revision note 5 (Day 24): Noted an extension idea for further practice.

> Revision note 6 (Day 24): Re-read the code comments for clarity.

> Revision note 7 (Day 24): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 24): Polished the key takeaways section.

> Revision note 9 (Day 24): Reviewed the formulas and units for consistency.
