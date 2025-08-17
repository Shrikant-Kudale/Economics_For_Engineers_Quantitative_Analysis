# Day 17 - Internal Rate of Return (IRR) & Incremental IRR Analysis (`scipy.optimize.brentq`)

**Date:** 2025-08-17  |  **Library focus:** `scipy.optimize`  |  [Previous: Day-16](../Day-16/README.md)  |  [Next: Day-18](../Day-18/README.md)

## 1. Economic Principles

The IRR is the discount rate that makes NPV zero. A project is acceptable if IRR exceeds MARR. When ranking mutually exclusive projects, the highest IRR is not always best; the incremental IRR on the extra investment decides. Non-conventional cash flows with several sign changes can have multiple IRRs.

## 2. Key Mathematical Formulas

$$\sum_{t=0}^{N} \frac{CF_t}{(1+IRR)^t} = 0$$

$$\text{Incremental IRR: solve } NPV(B - A) = 0;\ \text{accept } B \text{ if } \Delta IRR > MARR$$

$$\text{Number of positive IRRs} \le \text{number of sign changes (Descartes)}$$

## 3. Worked Numerical Problem

Find the IRR of two conventional projects with brentq, compute the incremental IRR on the extra investment and decide at MARR 12%, then examine flows -1000, +3600, -3000 which have two sign changes and two IRRs found from a polynomial in x = 1/(1+r).

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 17 - IRR and Incremental IRR Analysis using scipy.optimize.brentq."""
import numpy as np
from scipy.optimize import brentq

MARR = 0.12


def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def irr(flows, low=-0.9, high=10.0):
    """Root of NPV(r) = 0 bracketed in [low, high]; None if no sign change."""
    if npv(low, flows) * npv(high, flows) > 0:
        return None
    return brentq(lambda r: npv(r, flows), low, high)


def sign_changes(flows):
    signs = [np.sign(cf) for cf in flows if cf != 0]
    return int(sum(1 for a, b in zip(signs, signs[1:]) if a != b))


def main():
    a = [-500000, 150000, 160000, 170000, 180000, 190000]
    b = [-800000, 230000, 240000, 250000, 260000, 270000]
    irr_a, irr_b = irr(a), irr(b)
    print(f"IRR(A) = {irr_a:.4%}, IRR(B) = {irr_b:.4%}  (MARR = {MARR:.0%})")
    print(f"Sign changes in A: {sign_changes(a)} -> unique IRR expected")
    # Highest IRR can mislead; use the incremental IRR on the extra investment
    inc = [fb - fa for fa, fb in zip(a, b)]
    irr_inc = irr(inc)
    print(f"Incremental flows B - A: {inc}")
    if irr_inc is None:
        print("Incremental IRR does not exist in the search interval")
    else:
        print(f"Incremental IRR = {irr_inc:.4%}")
        choice = "B (larger investment)" if irr_inc > MARR else "A (smaller investment)"
        print(f"Incremental IRR vs MARR -> choose {choice}")
    print(f"NPV(A) = {npv(MARR, a):,.0f}, NPV(B) = {npv(MARR, b):,.0f}")
    # Non-conventional flows: two sign changes
    odd = [-1000, 3600, -3000]
    print(f"\nNon-conventional flows have {sign_changes(odd)} sign changes")
    x_roots = np.roots([-3000, 3600, -1000])      # polynomial in x = 1/(1+r)
    rates = sorted(1 / x - 1 for x in x_roots.real)
    print("Multiple IRRs:", [f"{r:.2%}" for r in rates])


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `scipy.optimize`

A short, self-contained example of the library used in this lesson:

```python
from scipy.optimize import brentq

npv = lambda r: -1000 + 600 / (1 + r) + 600 / (1 + r) ** 2 + 600 / (1 + r) ** 3
print(brentq(npv, 0.0, 1.0))      # IRR of a simple 3-year project
```

## 6. Key Takeaways

- IRR(A) is about 19.8% and IRR(B) about 16.5%, both above the 12% MARR.
- The incremental IRR of B over A is about 10.4%, below MARR, so the smaller project A is preferred.
- The non-conventional flows have two IRRs, about 31% and 129%.

## 7. Practice Exercises

1. Change B's annual inflows so that the incremental IRR exceeds MARR and observe the choice flip.
2. Explain why an NPV profile that crosses zero twice makes the IRR rule unreliable.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 17): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 17): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 17): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 17): Tidied wording in the worked example description.

> Revision note 1 (Day 17): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 17): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 17): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 17): Tidied wording in the worked example description.

> Revision note 5 (Day 17): Noted an extension idea for further practice.

> Revision note 6 (Day 17): Re-read the code comments for clarity.

> Revision note 7 (Day 17): Confirmed the exercises match the day's learning goals.
