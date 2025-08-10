# Day 10 - Monopoly, Price Discrimination (1st, 2nd, 3rd Degree) & Lerner Index

**Date:** 2025-08-10  |  **Library focus:** `numpy`  |  [Previous: Day-09](../Day-09/README.md)  |  [Next: Day-11](../Day-11/README.md)

## 1. Economic Principles

A monopolist faces the market demand curve, so marginal revenue lies below price and profit is maximised where MR = MC, at a higher price and lower output than competition. The Lerner index measures market power and equals the inverse of demand elasticity. Price discrimination captures more surplus by charging different prices to different buyers or for different units.

## 2. Key Mathematical Formulas

$$P = a - bQ \;\Rightarrow\; MR = a - 2bQ \qquad MR = MC \Rightarrow Q_m = \frac{a - MC}{2b}$$

$$L = \frac{P - MC}{P} = \frac{1}{|E_d|}$$

$$DWL = \tfrac{1}{2}(P_m - MC)(Q_c - Q_m)$$

$$\text{3rd degree: } MR_1 = MR_2 = MC \qquad \text{2-part tariff: fee} = CS \text{ at } P = MC$$

## 3. Worked Numerical Problem

Demand is P = 200 - 2Q with MC = 20 and FC = 500. Compute the uniform monopoly outcome, Lerner index, deadweight loss, first-degree (perfect) discrimination profit, third-degree profit with a second segment P = 120 - Q, and a two-part tariff.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 10 - Monopoly, Price Discrimination and the Lerner Index."""
MC = 20.0            # constant marginal cost (Rs)
FIXED = 500.0


def demand_price(q, a=200.0, b=2.0):
    return a - b * q


def monopoly_output(a, b, mc=MC):
    """MR = a - 2bQ = MC -> Q = (a - MC)/(2b)."""
    return (a - mc) / (2 * b)


def profit(q, price, mc=MC, fixed=FIXED):
    return (price - mc) * q - fixed


def lerner_index(price, mc=MC):
    return (price - mc) / price


def main():
    a, b = 200.0, 2.0
    q_m = monopoly_output(a, b)
    p_m = demand_price(q_m)
    print(f"Uniform monopoly: Q={q_m:.1f}, P={p_m:.1f}, profit={profit(q_m, p_m):.1f}")
    elasticity = -(1 / b) * p_m / q_m
    print(f"Lerner index = {lerner_index(p_m):.3f}; 1/|E| = {1 / abs(elasticity):.3f}")
    # Perfect competition benchmark and deadweight loss
    q_c = (a - MC) / b
    dwl = 0.5 * (p_m - MC) * (q_c - q_m)
    print(f"Competitive Q={q_c:.1f}, monopoly deadweight loss = {dwl:.1f}")
    # 1st degree: every unit sold at its reservation price
    pi_first = 0.5 * q_c * (a - MC) - FIXED
    print(f"1st-degree profit = {pi_first:.1f}")
    # 3rd degree: two segments with separate demands
    q1 = monopoly_output(200.0, 2.0)
    p1 = demand_price(q1, 200.0, 2.0)
    q2 = monopoly_output(120.0, 1.0)
    p2 = demand_price(q2, 120.0, 1.0)
    pi_third = profit(q1, p1) + (p2 - MC) * q2
    print(f"3rd degree: P1={p1:.1f}(Q={q1:.1f}), P2={p2:.1f}(Q={q2:.1f}), "
          f"profit={pi_third:.1f}")
    # 2nd degree: two-part tariff = fee equal to consumer surplus at P = MC
    fee = 0.5 * q_c * (a - MC)
    print(f"Two-part tariff: unit price {MC:.0f}, entry fee {fee:.1f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

q = np.linspace(0, 100, 1001)
profit = (200 - 2 * q - 20) * q - 500
print(q[np.argmax(profit)])          # grid search for the profit maximum
```

## 6. Key Takeaways

- Uniform monopoly: Q = 45, P = 110, profit = 3550, Lerner index about 0.818.
- Deadweight loss is 2025 and perfect discrimination lifts profit to 7600.
- Third-degree discrimination with the second segment gives profit of 6050; the two-part fee is 8100.

## 7. Practice Exercises

1. Raise MC to 40 and recompute the Lerner index and deadweight loss.
2. Why can a monopolist not use first-degree discrimination without information about buyers?

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 10): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 10): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 10): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 10): Tidied wording in the worked example description.

> Revision note 5 (Day 10): Noted an extension idea for further practice.

> Revision note 1 (Day 10): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 10): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 10): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 10): Tidied wording in the worked example description.

> Revision note 5 (Day 10): Noted an extension idea for further practice.

> Revision note 6 (Day 10): Re-read the code comments for clarity.

> Revision note 7 (Day 10): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 10): Polished the key takeaways section.
