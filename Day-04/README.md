# Day 04 - Consumer Surplus, Producer Surplus & Deadweight Loss of Taxation

**Date:** 2025-08-04  |  **Library focus:** `numpy`  |  [Previous: Day-03](../Day-03/README.md)  |  [Next: Day-05](../Day-05/README.md)

## 1. Economic Principles

Consumer surplus is the gap between what buyers are willing to pay and what they pay; producer surplus is the gap between the price received and the minimum acceptable price. A per-unit tax drives a wedge between buyer and seller prices, shrinks quantity, raises revenue for the government and destroys surplus that nobody recovers: the deadweight loss.

## 2. Key Mathematical Formulas

$$CS = \tfrac{1}{2}(P_{max} - P)\,Q \qquad PS = \tfrac{1}{2}(P - P_{min})\,Q$$

$$Q_t = \frac{A - C - t}{B + D}, \quad P_b = A - BQ_t, \quad P_s = P_b - t$$

$$DWL = \tfrac{1}{2}\,t\,(Q_0 - Q_t) \qquad \text{Tax revenue} = t\,Q_t$$

## 3. Worked Numerical Problem

Inverse demand is P = 100 - 0.2Q and inverse supply is P = 20 + 0.2Q. Find the free-market surplus, then impose a Rs 20 per-unit tax and compute the new prices, surpluses, revenue, deadweight loss and tax incidence.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 04 - Consumer Surplus, Producer Surplus and Deadweight Loss."""
# Inverse demand: P = A - B*Q ; inverse supply: P = C + D*Q
A, B = 100.0, 0.2
C, D = 20.0, 0.2


def equilibrium():
    q = (A - C) / (B + D)
    return q, A - B * q


def consumer_surplus(q, p):
    """Triangle between demand curve and price: 0.5*(A - p)*q."""
    return 0.5 * (A - p) * q


def producer_surplus(q, p):
    """Triangle between price and supply curve: 0.5*(p - C)*q."""
    return 0.5 * (p - C) * q


def taxed_market(t):
    """Per-unit tax t -> quantity falls to (A - C - t)/(B + D)."""
    q_t = (A - C - t) / (B + D)
    p_buyer = A - B * q_t
    p_seller = p_buyer - t
    return q_t, p_buyer, p_seller


def main():
    q0, p0 = equilibrium()
    cs0, ps0 = consumer_surplus(q0, p0), producer_surplus(q0, p0)
    print(f"Equilibrium: Q={q0:.0f}, P={p0:.0f}, CS={cs0:.0f}, PS={ps0:.0f}")
    tax = 20.0
    q_t, p_b, p_s = taxed_market(tax)
    cs1 = consumer_surplus(q_t, p_b)
    ps1 = producer_surplus(q_t, p_s)
    revenue = tax * q_t
    dwl = (cs0 + ps0) - (cs1 + ps1 + revenue)
    print(f"With tax {tax:.0f}: Q={q_t:.0f}, buyers pay {p_b:.0f}, sellers get {p_s:.0f}")
    print(f"CS={cs1:.0f}, PS={ps1:.0f}, tax revenue={revenue:.0f}")
    print(f"Deadweight loss = {dwl:.0f}")
    print(f"Check 0.5*t*dQ = {0.5 * tax * (q0 - q_t):.0f}")
    share_buyer = (p_b - p0) / tax
    print(f"Tax incidence: buyers {share_buyer:.0%}, sellers {1 - share_buyer:.0%}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

q = np.arange(0, 201, 50)
demand_price = 100 - 0.2 * q
print(demand_price)             # willingness to pay at each quantity
```

## 6. Key Takeaways

- Free market: Q = 200, P = 60, CS = 4000, PS = 4000.
- With the tax Q = 150, buyers pay 70, sellers receive 50 and revenue is 3000.
- Deadweight loss is 500, and with equal slopes the tax burden is split 50/50.

## 7. Practice Exercises

1. Double the tax to Rs 40 and show the deadweight loss rises by a factor of four.
2. Make supply steeper (slope 0.6) and report who bears more of the tax.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 04): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 04): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 04): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 04): Tidied wording in the worked example description.

> Revision note 5 (Day 04): Noted an extension idea for further practice.

> Revision note 1 (Day 04): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 04): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 04): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 04): Tidied wording in the worked example description.

> Revision note 5 (Day 04): Noted an extension idea for further practice.

> Revision note 6 (Day 04): Re-read the code comments for clarity.

> Revision note 7 (Day 04): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 04): Polished the key takeaways section.
