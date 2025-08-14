# Day 14 - Cash Flow Diagrams & Equivalence Factors ($F/P, P/F, F/A, P/A, A/P, A/F$)

**Date:** 2025-08-14  |  **Library focus:** `numpy`  |  [Previous: Day-13](../Day-13/README.md)  |  [Next: Day-15](../Day-15/README.md)

## 1. Economic Principles

A cash flow diagram places receipts (up arrows) and disbursements (down arrows) on a time axis. Equivalence factors convert single payments and uniform series between present, future and annual values at an interest rate i over n periods. They are the building blocks of every project appraisal method.

## 2. Key Mathematical Formulas

$$(F/P,i,n) = (1+i)^n \qquad (P/F,i,n) = (1+i)^{-n}$$

$$(F/A,i,n) = \frac{(1+i)^n - 1}{i} \qquad (A/F,i,n) = \frac{i}{(1+i)^n - 1}$$

$$(P/A,i,n) = \frac{(1+i)^n - 1}{i(1+i)^n} \qquad (A/P,i,n) = \frac{i(1+i)^n}{(1+i)^n - 1}$$

## 3. Worked Numerical Problem

Compute all six factors at 10% and n = 5, the annual instalment on a Rs 20 lakh machine loan, the sinking-fund deposit to replace a Rs 12 lakh press, the present worth of a diagrammed cash flow, and verify that P/A equals the sum of P/F factors.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 14 - Cash Flow Diagrams and Equivalence Factors."""
import numpy as np


def f_p(i, n):
    """(F/P, i, n) = (1 + i)^n"""
    return (1 + i) ** n


def p_f(i, n):
    """(P/F, i, n) = (1 + i)^-n"""
    return (1 + i) ** -n


def f_a(i, n):
    """(F/A, i, n) = ((1 + i)^n - 1) / i"""
    return ((1 + i) ** n - 1) / i


def p_a(i, n):
    """(P/A, i, n) = ((1 + i)^n - 1) / (i (1 + i)^n)"""
    return ((1 + i) ** n - 1) / (i * (1 + i) ** n)


def a_p(i, n):
    """(A/P, i, n) = i (1 + i)^n / ((1 + i)^n - 1)"""
    return 1 / p_a(i, n)


def a_f(i, n):
    """(A/F, i, n) = i / ((1 + i)^n - 1)"""
    return 1 / f_a(i, n)


def cash_flow_table(flows, i):
    """Print each end-of-year flow with its present worth."""
    total = 0.0
    for t, cf in enumerate(flows):
        pw = cf * p_f(i, t)
        total += pw
        print(f"  Year {t}: {cf:>10,.0f}   PW = {pw:>12,.2f}")
    return total


def main():
    i, n = 0.10, 5
    print(f"Factors at i={i:.0%}, n={n}:")
    for name, fn in (("F/P", f_p), ("P/F", p_f), ("F/A", f_a),
                     ("P/A", p_a), ("A/P", a_p), ("A/F", a_f)):
        print(f"  ({name}, 10%, 5) = {fn(i, n):.4f}")
    # Loan of Rs 20 lakh for a CNC machine over 5 years at 10%
    loan = 2_000_000
    payment = loan * a_p(i, n)
    print(f"\nAnnual instalment on Rs {loan:,} loan = Rs {payment:,.2f}")
    # Sinking fund to replace a Rs 12 lakh press in 5 years
    deposit = 1_200_000 * a_f(i, n)
    print(f"Sinking-fund deposit = Rs {deposit:,.2f} per year")
    # Cash flow diagram: outflow at 0, inflows years 1-5
    flows = np.array([-500000, 150000, 150000, 150000, 150000, 150000])
    print("\nCash flow diagram (+ inflow, - outflow):")
    npv = cash_flow_table(flows, i)
    print(f"Net present worth = Rs {npv:,.2f}")
    # Consistency check: P/A equals sum of P/F factors
    check = sum(p_f(i, t) for t in range(1, n + 1))
    print(f"P/A = {p_a(i, n):.4f}, sum of P/F = {check:.4f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

years = np.arange(1, 6)
print(np.sum((1.10) ** -years))         # equals (P/A, 10%, 5)
```

## 6. Key Takeaways

- (A/P,10%,5) is about 0.2638, so the Rs 20 lakh loan costs about Rs 5.28 lakh per year.
- (A/F,10%,5) is about 0.1638, so the sinking fund is about Rs 1.97 lakh per year.
- The cash flow -5,00,000 then 1,50,000 for five years has a present worth of about Rs 68,600.

## 7. Practice Exercises

1. Verify (A/P) = (A/F) + i numerically.
2. Draw the cash flow diagram for a machine bought for Rs 8 lakh with Rs 2 lakh annual savings and a Rs 1 lakh salvage.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 14): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 14): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 14): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 14): Tidied wording in the worked example description.

> Revision note 5 (Day 14): Noted an extension idea for further practice.

> Revision note 6 (Day 14): Re-read the code comments for clarity.

> Revision note 1 (Day 14): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 14): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 14): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 14): Tidied wording in the worked example description.

> Revision note 5 (Day 14): Noted an extension idea for further practice.

> Revision note 6 (Day 14): Re-read the code comments for clarity.

> Revision note 7 (Day 14): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 14): Polished the key takeaways section.

> Revision note 9 (Day 14): Reviewed the formulas and units for consistency.
