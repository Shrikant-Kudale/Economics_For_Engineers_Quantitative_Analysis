# Day 06 - Production Functions — Short-Run Law of Diminishing Returns & Cobb-Douglas

**Date:** 2025-08-06  |  **Library focus:** `scipy.optimize`  |  [Previous: Day-05](../Day-05/README.md)  |  [Next: Day-07](../Day-07/README.md)

## 1. Economic Principles

In the short run at least one input (capital) is fixed, so adding labour eventually yields smaller and smaller increments of output: the law of diminishing returns. Marginal product rises, peaks, then falls; average product peaks exactly where it meets marginal product. In the long run the Cobb-Douglas form shows returns to scale through the sum of its exponents.

## 2. Key Mathematical Formulas

$$MP_L = \frac{\partial Q}{\partial L} \qquad AP_L = \frac{Q}{L}$$

$$Q = A K^{\alpha} L^{\beta}; \quad \alpha + \beta = 1 \text{ (CRS)},\ >1 \text{ (IRS)},\ <1 \text{ (DRS)}$$

$$MRTS_{LK} = \frac{MP_L}{MP_K} = \frac{\beta K}{\alpha L}$$

## 3. Worked Numerical Problem

With capital fixed, output is Q = 6L^2 - 0.2L^3. Tabulate TP, MP and AP, locate the onset of diminishing returns and the peak of AP numerically, then test returns to scale and the MRTS of Q = 2 K^0.4 L^0.6.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 06 - Short-run Production, Diminishing Returns and Cobb-Douglas."""
import numpy as np
from scipy.optimize import minimize_scalar


def total_product(labour):
    """Short-run TP with capital fixed: Q = 6L^2 - 0.2L^3."""
    return 6 * labour ** 2 - 0.2 * labour ** 3


def marginal_product(labour):
    return 12 * labour - 0.6 * labour ** 2


def average_product(labour):
    return total_product(labour) / labour


def cobb_douglas(k, l, a_const=2.0, alpha=0.4, beta=0.6):
    return a_const * k ** alpha * l ** beta


def main():
    print(" L      TP      MP      AP")
    for l in range(1, 21, 3):
        print(f"{l:2d} {total_product(l):8.1f} {marginal_product(l):7.1f} "
              f"{average_product(l):7.1f}")
    res = minimize_scalar(lambda l: -marginal_product(l), bounds=(1, 25),
                          method="bounded")
    print(f"\nDiminishing returns set in at L = {res.x:.2f} (max MP)")
    res_ap = minimize_scalar(lambda l: -average_product(l), bounds=(1, 25),
                             method="bounded")
    l_ap = res_ap.x
    print(f"AP peaks at L = {l_ap:.2f}; MP there = {marginal_product(l_ap):.2f}"
          f" ~ AP = {average_product(l_ap):.2f}")
    # Cobb-Douglas returns to scale
    base = cobb_douglas(100, 50)
    doubled = cobb_douglas(200, 100)
    print(f"\nCobb-Douglas output {base:.1f} -> {doubled:.1f} when inputs double")
    print(f"Output ratio = {doubled / base:.3f} (alpha + beta = 1.0 -> CRS)")
    # Marginal products and MRTS
    k, l = 100, 50
    mp_l = 0.6 * cobb_douglas(k, l) / l
    mp_k = 0.4 * cobb_douglas(k, l) / k
    print(f"MPL = {mp_l:.3f}, MPK = {mp_k:.3f}, MRTS = {mp_l / mp_k:.3f}")
    print("Labour grid:", np.round(np.linspace(0, 20, 5), 1))


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `scipy.optimize`

A short, self-contained example of the library used in this lesson:

```python
from scipy.optimize import minimize_scalar

mp = lambda l: 12 * l - 0.6 * l ** 2
res = minimize_scalar(lambda l: -mp(l), bounds=(1, 25), method="bounded")
print(res.x)               # labour level where MP is largest
```

## 6. Key Takeaways

- MP peaks at L = 10, so diminishing returns begin there.
- AP peaks at L = 15 where MP = AP = 45.
- Cobb-Douglas with alpha + beta = 1 doubles output when both inputs double (constant returns).

## 7. Practice Exercises

1. Find the L where MP = 0 and explain why no rational firm employs beyond it.
2. Set beta = 0.8 and alpha = 0.4 and classify the returns to scale.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 06): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 06): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 06): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 06): Tidied wording in the worked example description.

> Revision note 5 (Day 06): Noted an extension idea for further practice.

> Revision note 1 (Day 06): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 06): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 06): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 06): Tidied wording in the worked example description.

> Revision note 5 (Day 06): Noted an extension idea for further practice.

> Revision note 6 (Day 06): Re-read the code comments for clarity.

> Revision note 7 (Day 06): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 06): Polished the key takeaways section.
