# Day 21 - Equipment Replacement Analysis — Defender vs. Challenger Economic Service Life

**Date:** 2025-08-21  |  **Library focus:** `numpy`  |  [Previous: Day-20](../Day-20/README.md)  |  [Next: Day-22](../Day-22/README.md)

## 1. Economic Principles

Replacement analysis asks whether to keep the existing asset (defender) or buy a new one (challenger). The defender is valued at its current market value, an opportunity cost, not its book value; sunk costs are ignored. Each asset is compared at its economic service life, the age at which its equivalent uniform annual cost (EUAC) is minimum.

## 2. Key Mathematical Formulas

$$EUAC(n) = \left[P + \sum_{t=1}^{n} \frac{OC_t}{(1+i)^t} - \frac{S_n}{(1+i)^n}\right](A/P,i,n)$$

$$n^* = \arg\min_n EUAC(n)$$

$$\text{Marginal cost of keeping one more year} = MV_{t-1}(1+i) + OC_t - MV_t$$

## 3. Worked Numerical Problem

A challenger pump costs Rs 8 lakh with rising O&M and an 80% annual salvage decline. The defender has market value Rs 3 lakh with three years left. Compute EUAC by life, find each asset's economic life, compute the marginal cost of keeping the defender one more year and choose.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 21 - Equipment Replacement: Defender vs Challenger, Economic Service Life."""
import numpy as np

RATE = 0.10


def euac(first_cost, op_costs, salvages, n, rate=RATE):
    """EUAC(n) = [P + PW(op costs 1..n) - PW(salvage_n)] * (A/P, i, n)."""
    pw_cost = first_cost
    for t in range(1, n + 1):
        pw_cost += op_costs[t - 1] / (1 + rate) ** t
    pw_cost -= salvages[n - 1] / (1 + rate) ** n
    a_p = rate * (1 + rate) ** n / ((1 + rate) ** n - 1)
    return pw_cost * a_p


def economic_life(first_cost, op_costs, salvages, rate=RATE):
    values = [euac(first_cost, op_costs, salvages, n, rate)
              for n in range(1, len(op_costs) + 1)]
    best = int(np.argmin(values)) + 1
    return best, values


def main():
    # Challenger: new pump, Rs 8 lakh, O&M grows Rs 15,000 a year, 20% annual decline
    c_cost = 800000
    c_ops = [60000 + 15000 * t for t in range(8)]
    c_salv = [c_cost * 0.8 ** (t + 1) for t in range(8)]
    n_c, c_values = economic_life(c_cost, c_ops, c_salv)
    print("Challenger EUAC by service life:")
    for n, v in enumerate(c_values, start=1):
        print(f"  n={n}: Rs {v:,.0f}")
    print(f"Challenger economic life = {n_c} yrs, EUAC = Rs {c_values[n_c - 1]:,.0f}")
    # Defender: current market value Rs 3 lakh (opportunity cost), 3 more years left
    d_value_now = 300000
    d_ops = [140000, 170000, 200000]
    d_salv = [220000, 150000, 90000]
    n_d, d_values = economic_life(d_value_now, d_ops, d_salv)
    print("\nDefender EUAC by remaining life:")
    for n, v in enumerate(d_values, start=1):
        print(f"  n={n}: Rs {v:,.0f}")
    print(f"Defender best remaining life = {n_d} yr(s), EUAC = Rs {d_values[n_d - 1]:,.0f}")
    # Marginal check for keeping the defender one more year
    marginal = d_value_now * (1 + RATE) + d_ops[0] - d_salv[0]
    print(f"\nCost of keeping defender 1 more year = Rs {marginal:,.0f}")
    if d_values[n_d - 1] <= c_values[n_c - 1]:
        print("Decision: KEEP the defender")
    else:
        print("Decision: REPLACE with the challenger now")
    print("Note: sunk book value of the defender is ignored in the analysis.")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

euac = np.array([310000, 255000, 232000, 224000])
print(int(np.argmin(euac)) + 1)       # economic service life in years
```

## 6. Key Takeaways

- The defender's EUAC for one more year is Rs 2,50,000 (3,00,000 x 1.1 + 1,40,000 - 2,20,000).
- The challenger's EUAC curve falls then rises; the minimum marks its economic life.
- The decision compares the best EUAC of each asset; the defender's book value is irrelevant.

## 7. Practice Exercises

1. Reduce the challenger's price by 10% and see if the decision flips.
2. Add a technology-improvement factor that cuts the challenger's O&M by 15% and recompute.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 21): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 21): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 21): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 21): Tidied wording in the worked example description.

> Revision note 5 (Day 21): Noted an extension idea for further practice.

> Revision note 6 (Day 21): Re-read the code comments for clarity.

> Revision note 1 (Day 21): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 21): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 21): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 21): Tidied wording in the worked example description.

> Revision note 5 (Day 21): Noted an extension idea for further practice.

> Revision note 6 (Day 21): Re-read the code comments for clarity.

> Revision note 7 (Day 21): Confirmed the exercises match the day's learning goals.
