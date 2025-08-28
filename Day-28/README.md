# Day 28 - Fiscal Policy — Government Budgeting, Multiplier Effect & Crowding Out

**Date:** 2025-08-28  |  **Library focus:** `numpy`  |  [Previous: Day-27](../Day-27/README.md)  |  [Next: Day-29](../Day-29/README.md)

## 1. Economic Principles

Fiscal policy uses government spending and taxation to influence demand. The spending multiplier magnifies an initial injection through rounds of consumption, but taxes and imports leak part of each round. Borrowing to finance spending can raise interest rates and crowd out private investment. Budget aggregates (fiscal and primary deficit) and the debt-to-GDP path summarise sustainability.

## 2. Key Mathematical Formulas

$$k = \frac{1}{1 - MPC(1 - t) + m} \qquad \Delta Y = k\,\Delta G$$

$$k_T = \frac{-MPC}{1 - MPC} \qquad k_{BB} = k + k_T = 1$$

$$\text{Fiscal deficit} = G_{total} - T_{total} \qquad \text{Primary deficit} = \text{Fiscal deficit} - \text{Interest}$$

$$b_{t+1} = \frac{b_t + d_t}{1 + g}$$

## 3. Worked Numerical Problem

With MPC = 0.8 compute the simple, leakage-adjusted, tax and balanced-budget multipliers, a Rs 20,000 crore stimulus with simplified crowding out, a toy government budget with fiscal and primary deficits, and a five-year debt-to-GDP path.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 28 - Fiscal Policy: Budgeting, Multipliers and Crowding Out."""


def spending_multiplier(mpc, tax_rate=0.0, import_rate=0.0):
    """k = 1 / (1 - MPC (1 - t) + m)."""
    return 1 / (1 - mpc * (1 - tax_rate) + import_rate)


def tax_multiplier(mpc):
    """Lump-sum tax multiplier = -MPC / (1 - MPC)."""
    return -mpc / (1 - mpc)


def crowding_out(delta_g, mpc, tax_rate, interest_sensitivity, money_sensitivity):
    """Simplified IS-LM style: higher income raises interest rates and cuts
    investment, so the net gain is gross / (1 + k*d/h)."""
    k = spending_multiplier(mpc, tax_rate)
    gross = k * delta_g
    ratio = k * interest_sensitivity / money_sensitivity
    return gross, gross / (1 + ratio)


def debt_ratio_path(debt_ratio, deficit_ratio, growth, years):
    """b_{t+1} = (b_t + deficit) / (1 + g)."""
    path = [debt_ratio]
    for _ in range(years):
        debt_ratio = (debt_ratio + deficit_ratio) / (1 + growth)
        path.append(debt_ratio)
    return path


def main():
    mpc = 0.8
    print(f"Simple multiplier = {spending_multiplier(mpc):.2f}")
    print(f"With 20% tax and 10% import leakage = "
          f"{spending_multiplier(mpc, 0.20, 0.10):.3f}")
    print(f"Lump-sum tax multiplier = {tax_multiplier(mpc):.2f}")
    print(f"Balanced-budget multiplier = {spending_multiplier(mpc) + tax_multiplier(mpc):.2f}")
    # Rs 20,000 crore infrastructure stimulus
    delta_g = 20000
    gross, net = crowding_out(delta_g, mpc, 0.20, 0.35, 1.2)
    print(f"\nStimulus Rs {delta_g:,} cr: gross GDP gain = {gross:,.0f}, "
          f"after crowding out = {net:,.0f}")
    print(f"Crowded-out amount = {gross - net:,.0f}")
    # Government budget (Rs thousand crore)
    revenue = {"Income tax": 600, "GST": 800, "Non-tax": 200}
    spending = {"Defence": 450, "Subsidies": 400, "Interest": 300, "Capex": 800}
    total_rev, total_exp = sum(revenue.values()), sum(spending.values())
    fiscal_deficit = total_exp - total_rev
    primary_deficit = fiscal_deficit - spending["Interest"]
    print(f"\nRevenue {total_rev}, expenditure {total_exp}")
    print(f"Fiscal deficit = {fiscal_deficit} ({fiscal_deficit / 15000:.1%} of GDP 15000)")
    print(f"Primary deficit = {primary_deficit}")
    path = debt_ratio_path(0.80, 0.045, 0.07, 5)
    print("Debt/GDP path:", [f"{b:.1%}" for b in path])


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

mpc = 0.8
rounds = mpc ** np.arange(0, 30)
print(rounds.sum(), 1 / (1 - mpc))      # geometric series converges to k
```

## 6. Key Takeaways

- The simple multiplier is 5, the lump-sum tax multiplier -4 and the balanced-budget multiplier 1.
- With a 20% tax rate and 10% import leakage the multiplier falls to about 2.17.
- The toy budget has a fiscal deficit of 350 and a primary deficit of 50.

## 7. Practice Exercises

1. Find the tax rate that makes the multiplier equal 2 when MPC = 0.8 and imports are zero.
2. Raise the growth rate to 9% and describe the debt-ratio path.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 28): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 28): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 28): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 28): Tidied wording in the worked example description.

> Revision note 1 (Day 28): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 28): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 28): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 28): Tidied wording in the worked example description.

> Revision note 5 (Day 28): Noted an extension idea for further practice.

> Revision note 6 (Day 28): Re-read the code comments for clarity.

> Revision note 7 (Day 28): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 28): Polished the key takeaways section.
