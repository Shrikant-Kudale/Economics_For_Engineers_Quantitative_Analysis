# Day 07 - Cost Concepts — Fixed, Variable, Sunk, Marginal & Average Cost Curves

**Date:** 2025-08-07  |  **Library focus:** `math`  |  [Previous: Day-06](../Day-06/README.md)  |  [Next: Day-08](../Day-08/README.md)

## 1. Economic Principles

Fixed costs do not vary with output, variable costs do, and sunk costs are already spent and irrecoverable, so they must not influence forward-looking decisions. Marginal cost drives the output decision; average total cost is minimised where it equals marginal cost. The ratio of marginal to average cost signals economies or diseconomies of scale.

## 2. Key Mathematical Formulas

$$TC = FC + VC(q) \qquad ATC = \frac{TC}{q} = AFC + AVC$$

$$MC = \frac{dTC}{dq}$$

$$\text{At } \min ATC:\ MC = ATC \qquad \text{For } VC = vq + kq^2:\ q^* = \sqrt{FC/k}$$

$$E_C = \frac{MC}{ATC} \quad (<1 \text{ economies of scale})$$

## 3. Worked Numerical Problem

FC = Rs 20,000, VC = 40q + 0.05q^2. Tabulate costs at several outputs, minimise ATC numerically, confirm the analytic minimum, apply the marginal rule while ignoring a Rs 15,000 sunk tooling cost, and compute the cost-output elasticity at q = 300.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 07 - Cost Concepts: FC, VC, Sunk, Marginal and Average Costs."""
import math
from scipy.optimize import minimize_scalar

FIXED_COST = 20000.0      # Rs per month (lease, salaried staff)
SUNK_COST = 15000.0       # Rs already spent on tooling - ignored in decisions


def variable_cost(q):
    return 40 * q + 0.05 * q ** 2


def total_cost(q):
    return FIXED_COST + variable_cost(q)


def marginal_cost(q):
    return 40 + 0.1 * q


def average_total_cost(q):
    return total_cost(q) / q


def main():
    print("   Q       TC      AFC     AVC      ATC      MC")
    for q in (100, 200, 400, 600, 800):
        afc = FIXED_COST / q
        avc = variable_cost(q) / q
        print(f"{q:5d} {total_cost(q):9.0f} {afc:7.1f} {avc:7.1f} "
              f"{average_total_cost(q):8.1f} {marginal_cost(q):7.1f}")
    res = minimize_scalar(average_total_cost, bounds=(1, 2000), method="bounded")
    q_star = res.x
    print(f"\nMinimum ATC at Q = {q_star:.1f}, ATC = {res.fun:.2f}")
    print(f"MC at that output = {marginal_cost(q_star):.2f} (MC = ATC at minimum)")
    print(f"Analytic Q* = sqrt(FC/0.05) = {math.sqrt(FIXED_COST / 0.05):.1f}")
    # Decision rule: sunk cost must not affect the marginal decision
    extra_revenue, extra_cost = 60.0, marginal_cost(120)
    print(f"\nProduce unit 121? MR={extra_revenue}, MC={extra_cost:.1f} -> "
          f"{'yes' if extra_revenue > extra_cost else 'no'}")
    print(f"Sunk cost of Rs {SUNK_COST:,.0f} is excluded from the rule.")
    # Economies of scale via cost-output elasticity
    q = 300
    elasticity = marginal_cost(q) / average_total_cost(q)
    print(f"Cost-output elasticity at Q=300 = {elasticity:.3f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `math`

A short, self-contained example of the library used in this lesson:

```python
import math

fc, k = 20000, 0.05
print(math.sqrt(fc / k))      # output that minimises ATC
```

## 6. Key Takeaways

- ATC is minimised at q of about 632.5 with ATC and MC both near 103.25.
- The sunk Rs 15,000 does not enter the marginal decision.
- At q = 300 the cost-output elasticity is below 1, indicating economies of scale.

## 7. Practice Exercises

1. Raise FC to 40,000 and recompute the cost-minimising output.
2. Explain why a firm with a high sunk cost should still shut down if price is below AVC.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 07): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 07): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 07): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 07): Tidied wording in the worked example description.

> Revision note 5 (Day 07): Noted an extension idea for further practice.

> Revision note 1 (Day 07): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 07): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 07): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 07): Tidied wording in the worked example description.

> Revision note 5 (Day 07): Noted an extension idea for further practice.

> Revision note 6 (Day 07): Re-read the code comments for clarity.

> Revision note 7 (Day 07): Confirmed the exercises match the day's learning goals.
