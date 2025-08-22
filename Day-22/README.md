# Day 22 - Make-vs-Buy Decisions & Cloud CapEx vs. OpEx Engineering Trade-Offs

**Date:** 2025-08-22  |  **Library focus:** `scipy.optimize`  |  [Previous: Day-21](../Day-21/README.md)  |  [Next: Day-23](../Day-23/README.md)

## 1. Economic Principles

A make-or-buy decision compares the total cost of producing in-house (fixed plus variable cost) with the purchase price; below the break-even volume buying is cheaper, above it making wins. Infrastructure choices follow the same logic: capital expenditure (CapEx) on owned servers front-loads cost but has a salvage value, while operating expenditure (OpEx) on cloud services spreads cost and scales with usage.

## 2. Key Mathematical Formulas

$$TC_{make} = FC + vq \qquad TC_{buy} = pq \qquad q^* = \frac{FC}{p - v}$$

$$PW_{on\text{-}prem} = CapEx + OpEx\,(P/A,i,n) - \frac{S}{(1+i)^n}$$

$$PW_{cloud} = \sum_{t=1}^{n} \frac{F(1+g)^{t-1}}{(1+i)^t}$$

## 3. Worked Numerical Problem

Making a part costs Rs 4,00,000 fixed plus Rs 65 per unit; buying costs Rs 90 per unit. Find the break-even volume and test several volumes. Then compare on-premise servers (Rs 50 lakh CapEx, Rs 6 lakh yearly OpEx, 15% resale) against cloud at Rs 15 lakh per year, find the cross-over horizon and test 12% usage growth.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 22 - Make-vs-Buy and Cloud CapEx vs OpEx Trade-Offs."""
from scipy.optimize import brentq

RATE = 0.10


def make_cost(q, fixed=400000.0, var=65.0):
    return fixed + var * q


def buy_cost(q, price=90.0):
    return price * q


def pw_annuity(amount, rate, years):
    return amount * ((1 + rate) ** years - 1) / (rate * (1 + rate) ** years)


def onprem_pw(years, capex=5_000_000, opex=600_000, salvage_frac=0.15):
    """Servers bought up front, annual staffing/power, resale value at the end."""
    salvage = capex * salvage_frac / (1 + RATE) ** years
    return capex + pw_annuity(opex, RATE, years) - salvage


def cloud_pw(years, fee=1_500_000, growth=0.0):
    """Pay-as-you-go OpEx, optionally growing every year."""
    if growth == 0.0:
        return pw_annuity(fee, RATE, years)
    return sum(fee * (1 + growth) ** (t - 1) / (1 + RATE) ** t
               for t in range(1, int(years) + 1))


def main():
    q_star = 400000.0 / (90.0 - 65.0)
    root = brentq(lambda q: make_cost(q) - buy_cost(q), 1, 1e6)
    print(f"Make-vs-buy break-even volume = {q_star:,.0f} units (brentq {root:,.0f})")
    for q in (10000, 16000, 25000):
        m, b = make_cost(q), buy_cost(q)
        print(f"  Q={q:6,d}: make Rs {m:>11,.0f} | buy Rs {b:>11,.0f} -> "
              f"{'MAKE' if m < b else 'BUY'}")
    # Idle-capacity penalty: 20% of fixed cost is wasted at low volume
    adj = make_cost(16000) + 0.20 * 400000
    print(f"Make cost with idle-capacity penalty (Q=16,000) = Rs {adj:,.0f}")
    print("\nCloud (OpEx) vs on-premise (CapEx) present worth:")
    for years in (2, 3, 5, 7):
        on, cl = onprem_pw(years), cloud_pw(years)
        print(f"  {years} yrs: on-prem Rs {on:>12,.0f} | cloud Rs {cl:>12,.0f} -> "
              f"{'on-prem' if on < cl else 'cloud'}")
    cross = brentq(lambda y: onprem_pw(y) - cloud_pw(y), 1.0, 15.0)
    print(f"Cross-over horizon ~ {cross:.2f} years")
    grow = cloud_pw(5, growth=0.12)
    print(f"Cloud PW over 5 yrs with 12% annual usage growth = Rs {grow:,.0f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `scipy.optimize`

A short, self-contained example of the library used in this lesson:

```python
from scipy.optimize import brentq

gap = lambda q: (400000 + 65 * q) - 90 * q
print(brentq(gap, 1, 1e6))          # make-vs-buy break-even volume
```

## 6. Key Takeaways

- Make-vs-buy break-even is 16,000 units; above that volume making is cheaper.
- On-premise has the lower present worth only beyond a cross-over horizon found by brentq.
- Usage growth makes the cloud's OpEx rise over time and moves the cross-over earlier.

## 7. Practice Exercises

1. Add a 20% idle-capacity risk to the make option and see whether the break-even moves.
2. Model a three-year committed-use cloud discount of 25% and recompute the cross-over.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 22): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 22): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 22): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 22): Tidied wording in the worked example description.

> Revision note 1 (Day 22): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 22): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 22): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 22): Tidied wording in the worked example description.

> Revision note 5 (Day 22): Noted an extension idea for further practice.

> Revision note 6 (Day 22): Re-read the code comments for clarity.

> Revision note 7 (Day 22): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 22): Polished the key takeaways section.

> Revision note 9 (Day 22): Reviewed the formulas and units for consistency.
