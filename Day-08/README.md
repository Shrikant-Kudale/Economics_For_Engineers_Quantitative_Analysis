# Day 08 - Break-Even Analysis & Cost-Volume-Profit (CVP) Margin of Safety

**Date:** 2025-08-08  |  **Library focus:** `scipy.optimize`  |  [Previous: Day-07](../Day-07/README.md)  |  [Next: Day-09](../Day-09/README.md)

## 1. Economic Principles

Cost-volume-profit analysis links volume, cost structure and profit. The break-even point is the volume at which contribution margin covers fixed cost. Margin of safety shows how far sales can fall before losses begin, and the degree of operating leverage shows how strongly profit reacts to volume changes.

## 2. Key Mathematical Formulas

$$\pi(q) = (P - v)\,q - FC$$

$$BEP_{units} = \frac{FC}{P - v} \qquad BEP_{Rs} = \frac{FC}{CM\text{ ratio}}, \quad CM\text{ ratio} = \frac{P - v}{P}$$

$$q_{target} = \frac{FC + \pi_{target}}{P - v}$$

$$MoS = \frac{q_{actual} - q_{BEP}}{q_{actual}} \qquad DOL = \frac{(P - v)\,q}{\pi}$$

## 3. Worked Numerical Problem

Price Rs 120, variable cost Rs 70, fixed cost Rs 5,00,000. Find break-even units and sales, verify with brentq, compute margin of safety and operating leverage at 14,000 units, the volume for Rs 3,00,000 profit, a weighted-mix break-even and the effect of a 10% price cut.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 08 - Break-Even Analysis, CVP and Margin of Safety."""
from scipy.optimize import brentq

PRICE = 120.0              # selling price per unit (Rs)
VAR_COST = 70.0            # variable cost per unit (Rs)
FIXED = 500000.0           # fixed cost per period (Rs)


def profit(q, price=PRICE, vc=VAR_COST, fixed=FIXED):
    return (price - vc) * q - fixed


def break_even_units(price=PRICE, vc=VAR_COST, fixed=FIXED):
    """BEP = FC / (P - VC) = FC / contribution margin per unit."""
    return fixed / (price - vc)


def units_for_target(target, price=PRICE, vc=VAR_COST, fixed=FIXED):
    return (fixed + target) / (price - vc)


def main():
    cm = PRICE - VAR_COST
    cm_ratio = cm / PRICE
    bep = break_even_units()
    print(f"Contribution margin = Rs {cm:.0f}/unit, CM ratio = {cm_ratio:.2%}")
    print(f"Break-even = {bep:,.0f} units = Rs {bep * PRICE:,.0f} sales")
    print(f"Break-even sales via FC/CM ratio = Rs {FIXED / cm_ratio:,.0f}")
    root = brentq(profit, 1, 100000)
    print(f"brentq root of profit(q) = {root:,.1f} units")
    actual = 14000
    mos = (actual - bep) / actual
    print(f"Actual sales {actual:,} units -> margin of safety = {mos:.1%}")
    print(f"Profit at actual volume = Rs {profit(actual):,.0f}")
    dol = (cm * actual) / profit(actual)
    print(f"Degree of operating leverage = {dol:.2f}")
    target = 300000
    print(f"Units for Rs {target:,} profit = {units_for_target(target):,.0f}")
    # Multi-product sales mix: 60% Model A (CM 50), 40% Model B (CM 35)
    avg_cm = 0.6 * 50 + 0.4 * 35
    print(f"Mix break-even = {FIXED / avg_cm:,.0f} units (avg CM Rs {avg_cm:.0f})")
    # What-if: price falls 10%
    new_bep = break_even_units(price=PRICE * 0.9)
    print(f"BEP if price cut 10% = {new_bep:,.0f} units")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `scipy.optimize`

A short, self-contained example of the library used in this lesson:

```python
from scipy.optimize import brentq

profit = lambda q: 50 * q - 500000
print(brentq(profit, 1, 100000))        # break-even volume
```

## 6. Key Takeaways

- Break-even is 10,000 units (Rs 12,00,000 of sales) with a CM ratio of 41.67%.
- At 14,000 units the margin of safety is about 28.6%, profit is Rs 2,00,000 and DOL is 3.5.
- A 10% price cut raises break-even to about 13,158 units.

## 7. Practice Exercises

1. Find the volume where profit is Rs 5,00,000 if fixed cost rises 20%.
2. Add a third product to the mix calculation with CM Rs 25 and a 20% share.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 08): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 08): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 08): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 08): Tidied wording in the worked example description.

> Revision note 1 (Day 08): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 08): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 08): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 08): Tidied wording in the worked example description.

> Revision note 5 (Day 08): Noted an extension idea for further practice.

> Revision note 6 (Day 08): Re-read the code comments for clarity.

> Revision note 7 (Day 08): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 08): Polished the key takeaways section.
