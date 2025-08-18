# Day 18 - Payback Period, Discounted Payback & Profitability Index (PI)

**Date:** 2025-08-18  |  **Library focus:** `numpy`  |  [Previous: Day-17](../Day-17/README.md)  |  [Next: Day-19](../Day-19/README.md)

## 1. Economic Principles

The payback period is the time to recover the initial investment; it measures liquidity and risk but ignores cash flows after recovery and, in its simple form, the time value of money. Discounted payback fixes the second flaw. The profitability index divides the present value of future inflows by the investment, which ranks projects when capital is rationed.

## 2. Key Mathematical Formulas

$$\text{Payback} = (k-1) + \frac{|\text{cumulative CF}_{k-1}|}{CF_k}$$

$$\text{Discounted payback: use } \frac{CF_t}{(1+r)^t} \text{ in the cumulative sum}$$

$$PI = \frac{\sum_{t=1}^{N} CF_t/(1+r)^t}{I_0} = 1 + \frac{NPV}{I_0}$$

## 3. Worked Numerical Problem

Compare three projects (solar pump, heat recovery, automation) at 10% by payback, discounted payback, NPV and PI, then pick projects by descending PI under a Rs 13 lakh capital budget.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 18 - Payback Period, Discounted Payback and Profitability Index."""
import numpy as np

RATE = 0.10


def payback(flows, discount_rate=0.0):
    """Years until cumulative (discounted) cash flow turns non-negative.
    Linear interpolation inside the recovery year."""
    cumulative = 0.0
    for t, cf in enumerate(flows):
        pv = cf / (1 + discount_rate) ** t
        previous = cumulative
        cumulative += pv
        if t > 0 and cumulative >= 0 > previous:
            return t - 1 + (-previous) / pv
    return None


def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def profitability_index(rate, flows):
    """PI = PV of future inflows / initial investment."""
    pv_future = sum(cf / (1 + rate) ** t for t, cf in enumerate(flows) if t > 0)
    return pv_future / -flows[0]


def main():
    projects = {
        "Solar pump": [-600000, 150000, 180000, 200000, 220000, 240000],
        "Heat recovery": [-400000, 90000, 110000, 130000, 150000, 170000],
        "Automation": [-900000, 100000, 200000, 300000, 400000, 500000],
    }
    print(f"{'Project':14s} {'Payback':>8s} {'Disc.PB':>8s} {'NPV':>10s} {'PI':>6s}")
    for name, flows in projects.items():
        pb = payback(flows)
        dpb = payback(flows, RATE)
        pb_text = f"{pb:.2f}" if pb is not None else "n/a"
        dpb_text = f"{dpb:.2f}" if dpb is not None else "n/a"
        print(f"{name:14s} {pb_text:>8s} {dpb_text:>8s} "
              f"{npv(RATE, flows):10,.0f} {profitability_index(RATE, flows):6.2f}")
    # Capital rationing: rank projects by PI under a Rs 13 lakh budget
    budget = 1_300_000
    ranked = sorted(projects.items(),
                    key=lambda kv: profitability_index(RATE, kv[1]), reverse=True)
    spent, chosen = 0, []
    for name, flows in ranked:
        if spent - flows[0] <= budget:
            spent -= flows[0]
            chosen.append(name)
    print(f"\nBudget Rs {budget:,}: select {chosen} (spent Rs {spent:,})")
    cum = np.cumsum(projects["Solar pump"])
    print("Cumulative cash flow (Solar pump):", cum.tolist())
    print("Payback ignores flows after recovery and the time value of money.")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

flows = [-600000, 150000, 180000, 200000, 220000, 240000]
print(np.cumsum(flows))        # cumulative cash flow shows the recovery year
```

## 6. Key Takeaways

- Simple payback ignores the time value of money, so discounted payback is always longer.
- PI above 1.0 corresponds to positive NPV.
- Ranking by PI under a budget constraint is a heuristic, not a guarantee of the best combination.

## 7. Practice Exercises

1. Show a project with a fast payback but a negative NPV.
2. Try all combinations within the Rs 13 lakh budget and compare with the greedy PI choice.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 18): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 18): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 18): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 18): Tidied wording in the worked example description.

> Revision note 5 (Day 18): Noted an extension idea for further practice.

> Revision note 6 (Day 18): Re-read the code comments for clarity.

> Revision note 1 (Day 18): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 18): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 18): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 18): Tidied wording in the worked example description.

> Revision note 5 (Day 18): Noted an extension idea for further practice.

> Revision note 6 (Day 18): Re-read the code comments for clarity.

> Revision note 7 (Day 18): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 18): Polished the key takeaways section.

> Revision note 9 (Day 18): Reviewed the formulas and units for consistency.
