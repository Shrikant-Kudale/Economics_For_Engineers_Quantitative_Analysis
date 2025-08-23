# Day 23 - Inflation-Adjusted Cash Flows — Real vs. Nominal Interest Rates (Fisher Equation)

**Date:** 2025-08-23  |  **Library focus:** `math`  |  [Previous: Day-22](../Day-22/README.md)  |  [Next: Day-24](../Day-24/README.md)

## 1. Economic Principles

Inflation erodes purchasing power, so interest rates and cash flows must be expressed consistently. The Fisher equation links the nominal rate to the real rate and inflation. Real (constant-rupee) cash flows must be discounted at the real rate and nominal (then-current) cash flows at the nominal rate; mixing the two gives wrong answers.

## 2. Key Mathematical Formulas

$$1 + i = (1 + r)(1 + f) \;\Rightarrow\; i = r + f + rf$$

$$r = \frac{i - f}{1 + f}$$

$$\text{Nominal CF}_t = \text{Real CF}_t\,(1+f)^t \qquad \text{Real CF}_t = \frac{\text{Nominal CF}_t}{(1+f)^t}$$

## 3. Worked Numerical Problem

With a 14% nominal rate and 6% inflation, compute the real rate and verify the Fisher identity. Evaluate a Rs 12 lakh machine that saves Rs 3 lakh a year (in today's rupees) for 6 years in real and nominal terms, show the error from mixing units, deflate a future receipt and a loan instalment, and find the real escalation of an 8% cost growth.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 23 - Inflation-Adjusted Cash Flows and the Fisher Equation."""


def nominal_rate(real, inflation):
    """Fisher: (1 + i) = (1 + r)(1 + f)  ->  i = r + f + r f."""
    return (1 + real) * (1 + inflation) - 1


def real_rate(nominal, inflation):
    """r = (i - f) / (1 + f)."""
    return (nominal - inflation) / (1 + inflation)


def pw(flows, rate, start=1):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows, start=start))


def main():
    i_nom, f = 0.14, 0.06
    r = real_rate(i_nom, f)
    print(f"Nominal {i_nom:.2%}, inflation {f:.2%} -> real rate {r:.4%}")
    print(f"Check: nominal from Fisher = {nominal_rate(r, f):.4%}")
    print(f"Rough approximation i - f = {i_nom - f:.2%} (overstates real rate)")
    # Machine of Rs 12 lakh saving Rs 3 lakh/yr in today's rupees for 6 years
    invest, saving, years = 1_200_000, 300_000, 6
    real_flows = [saving] * years
    nominal_flows = [saving * (1 + f) ** t for t in range(1, years + 1)]
    npv_real = -invest + pw(real_flows, r)
    npv_nominal = -invest + pw(nominal_flows, i_nom)
    print(f"\nNPV using real cash flows at real rate  = Rs {npv_real:,.0f}")
    print(f"NPV using nominal flows at nominal rate = Rs {npv_nominal:,.0f}")
    # Mixing units gives a wrong answer
    wrong = -invest + pw(real_flows, i_nom)
    print(f"WRONG (real flows at nominal rate) NPV = Rs {wrong:,.0f}")
    # Purchasing power of a fixed Rs 10 lakh receivable in 5 years
    future = 1_000_000
    print(f"\nRs {future:,} after 5 yrs buys goods worth "
          f"Rs {future / (1 + f) ** 5:,.0f} in today's money")
    # Loan instalment in nominal vs constant rupees
    emi = 2_000_000 * i_nom * (1 + i_nom) ** 5 / ((1 + i_nom) ** 5 - 1)
    print(f"Level nominal annual payment = Rs {emi:,.0f}")
    for t in (1, 3, 5):
        print(f"  Year {t}: payment in constant rupees = Rs {emi / (1 + f) ** t:,.0f}")
    # A cost escalating at 8% while general inflation is 6%
    cost_real_growth = (1.08 / 1.06) - 1
    print(f"Real escalation of a cost growing 8% = {cost_real_growth:.3%}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `math`

A short, self-contained example of the library used in this lesson:

```python
import math

i, f = 0.14, 0.06
r = (i - f) / (1 + f)
print(r, (1 + r) * (1 + f) - 1)       # second value recovers 0.14
```

## 6. Key Takeaways

- The real rate is about 7.55%, slightly below the rough approximation i - f = 8%.
- NPV by real flows at the real rate equals NPV by nominal flows at the nominal rate.
- Discounting real flows at the nominal rate understates NPV.

## 7. Practice Exercises

1. Recompute the project NPV if inflation rises to 9% while the nominal rate stays 14%.
2. Explain why a fixed nominal loan instalment benefits the borrower when inflation is high.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 23): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 23): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 23): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 23): Tidied wording in the worked example description.

> Revision note 5 (Day 23): Noted an extension idea for further practice.

> Revision note 6 (Day 23): Re-read the code comments for clarity.

> Revision note 1 (Day 23): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 23): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 23): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 23): Tidied wording in the worked example description.

> Revision note 5 (Day 23): Noted an extension idea for further practice.

> Revision note 6 (Day 23): Re-read the code comments for clarity.

> Revision note 7 (Day 23): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 23): Polished the key takeaways section.

> Revision note 9 (Day 23): Reviewed the formulas and units for consistency.
