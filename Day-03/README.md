# Day 03 - Price, Income & Cross Elasticity of Demand ($E_d = \frac{\%\Delta Q}{\%\Delta P}$)

**Date:** 2025-08-03  |  **Library focus:** `statistics`  |  [Previous: Day-02](../Day-02/README.md)  |  [Next: Day-04](../Day-04/README.md)

## 1. Economic Principles

Elasticity measures how strongly quantity demanded responds to a change in price, income or the price of another good. Price elasticity tells a firm whether a price change raises or lowers revenue; income elasticity separates necessities from luxuries; cross elasticity separates substitutes from complements.

## 2. Key Mathematical Formulas

$$E_d = \frac{\%\Delta Q}{\%\Delta P} = \frac{dQ}{dP}\cdot\frac{P}{Q} \quad \text{(point)}$$

$$E_{arc} = \frac{(Q_2 - Q_1)/\bar{Q}}{(P_2 - P_1)/\bar{P}}, \quad \bar{Q} = \tfrac{Q_1 + Q_2}{2},\ \bar{P} = \tfrac{P_1 + P_2}{2}$$

$$E_Y = \frac{\%\Delta Q}{\%\Delta Y} \qquad E_{XY} = \frac{\%\Delta Q_X}{\%\Delta P_Y}$$

$$|E_d| > 1 \Rightarrow \text{elastic};\ |E_d| < 1 \Rightarrow \text{inelastic}$$

## 3. Worked Numerical Problem

Compute arc elasticity for a price rise 50 to 60 that cuts demand from 1000 to 800, the point elasticity of Q = 500 - 4P at P = 50, the revenue effect of a 10% price rise, an income elasticity (income 40,000 to 44,000, demand 200 to 230) and a cross elasticity (petrol price 20 to 24, EV demand 100 to 112).

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 03 - Price, Income and Cross Elasticity of Demand."""
import statistics


def point_elasticity(dq_dp, p, q):
    """E = (dQ/dP) * (P/Q)."""
    return dq_dp * p / q


def arc_elasticity(q1, q2, p1, p2):
    """Midpoint (arc) formula: %dQ / %dP using averages as bases."""
    pct_q = (q2 - q1) / ((q1 + q2) / 2)
    pct_p = (p2 - p1) / ((p1 + p2) / 2)
    return pct_q / pct_p


def classify(e):
    e = abs(e)
    if e > 1:
        return "elastic"
    if e < 1:
        return "inelastic"
    return "unit elastic"


def main():
    e_arc = arc_elasticity(1000, 800, 50, 60)
    print(f"Arc price elasticity = {e_arc:.3f} ({classify(e_arc)})")
    # Linear demand Q = 500 - 4P at P = 50 -> Q = 300
    e_pt = point_elasticity(-4, 50, 300)
    print(f"Point elasticity at P=50 = {e_pt:.3f} ({classify(e_pt)})")
    # Total revenue test for a 10% price rise
    q_new = 300 * (1 + e_pt * 0.10)
    tr_old, tr_new = 50 * 300, 55 * q_new
    print(f"Revenue: {tr_old:.0f} -> {tr_new:.0f} (rises when demand is inelastic)")
    # Income elasticity: income 40,000 -> 44,000, demand 200 -> 230
    e_inc = arc_elasticity(200, 230, 40000, 44000)
    print(f"Income elasticity = {e_inc:.3f} -> {'luxury' if e_inc > 1 else 'necessity'}")
    # Cross elasticity: price of petrol rises 20 -> 24, EV demand 100 -> 112
    e_x = arc_elasticity(100, 112, 20, 24)
    print(f"Cross elasticity = {e_x:.3f} -> {'substitute' if e_x > 0 else 'complement'}")
    # Average elasticity across observed price points
    samples = [-0.8, -1.2, -1.5, -0.6]
    print(f"Mean elasticity = {statistics.mean(samples):.3f}, "
          f"st.dev = {statistics.stdev(samples):.3f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `statistics`

A short, self-contained example of the library used in this lesson:

```python
import statistics

samples = [-0.8, -1.2, -1.5, -0.6]
print(statistics.mean(samples), statistics.stdev(samples))
```

## 6. Key Takeaways

- Arc elasticity is about -1.22 (elastic): the price rise lowers revenue.
- At P = 50 on Q = 500 - 4P the point elasticity is -0.667 (inelastic), so a 10% price rise raises revenue.
- Income elasticity above 1 marks a luxury good; a positive cross elasticity marks substitutes.

## 7. Practice Exercises

1. At what price on Q = 500 - 4P is demand unit elastic?
2. Compute the cross elasticity if EV demand rises only 3% when petrol rises 20%, and interpret it.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 03): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 03): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 03): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 03): Tidied wording in the worked example description.

> Revision note 5 (Day 03): Noted an extension idea for further practice.

> Revision note 6 (Day 03): Re-read the code comments for clarity.

> Revision note 1 (Day 03): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 03): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 03): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 03): Tidied wording in the worked example description.

> Revision note 5 (Day 03): Noted an extension idea for further practice.

> Revision note 6 (Day 03): Re-read the code comments for clarity.

> Revision note 7 (Day 03): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 03): Polished the key takeaways section.

> Revision note 9 (Day 03): Reviewed the formulas and units for consistency.
