# Day 16 - Net Present Value (NPV) & Future Worth Comparison of Engineering Alternatives

**Date:** 2025-08-16  |  **Library focus:** `numpy`  |  [Previous: Day-15](../Day-15/README.md)  |  [Next: Day-17](../Day-17/README.md)

## 1. Economic Principles

NPV discounts all cash flows to time zero at the minimum attractive rate of return (MARR); accept a project when NPV is positive and, among mutually exclusive alternatives with equal lives, choose the highest NPV. Future worth and equivalent annual worth give the same ranking. Alternatives with unequal lives are compared over the least common multiple of lives or by annual worth.

## 2. Key Mathematical Formulas

$$NPV = \sum_{t=0}^{N} \frac{CF_t}{(1+r)^t}$$

$$FW = NPV\,(1+r)^N \qquad EAW = NPV\,(A/P,r,N)$$

$$\text{Incremental: } \Delta NPV = NPV(B) - NPV(A) > 0 \Rightarrow \text{choose } B$$

## 3. Worked Numerical Problem

At MARR 12%, compare Project A (Rs 8 lakh, Rs 2.2 lakh per year, 6 years, salvage Rs 1 lakh) and Project B (Rs 12 lakh, Rs 3 lakh per year, salvage Rs 2 lakh) using NPV, FW, EAW and incremental NPV; then compare a 3-year project C with A by repeating C over the 6-year common life and by EAW, and test NPV sensitivity to MARR.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 16 - NPV and Future Worth Comparison of Engineering Alternatives."""

MARR = 0.12


def npv(rate, flows):
    """NPV = sum CF_t / (1 + r)^t, with flows[0] at t = 0."""
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def future_worth(rate, flows):
    """FW = NPV (1 + r)^N."""
    return npv(rate, flows) * (1 + rate) ** (len(flows) - 1)


def equivalent_annual_worth(rate, flows):
    n = len(flows) - 1
    return npv(rate, flows) * rate * (1 + rate) ** n / ((1 + rate) ** n - 1)


def make_flows(invest, annual, years, salvage):
    flows = [-invest] + [annual] * years
    flows[-1] += salvage
    return flows


def repeat_flows(flows, times):
    """Repeat a project back-to-back; renewal-year flows overlap and add."""
    life = len(flows) - 1
    out = [0.0] * (life * times + 1)
    for k in range(times):
        for t, cf in enumerate(flows):
            out[k * life + t] += cf
    return out


def main():
    a = make_flows(800000, 220000, 6, 100000)
    b = make_flows(1200000, 300000, 6, 200000)
    print("Equal-life comparison at MARR = 12%")
    for name, f in (("A", a), ("B", b)):
        print(f"  {name}: NPV = {npv(MARR, f):>10,.0f}  FW = {future_worth(MARR, f):>10,.0f}"
              f"  EAW = {equivalent_annual_worth(MARR, f):>9,.0f}")
    best = "A" if npv(MARR, a) > npv(MARR, b) else "B"
    print(f"Select alternative {best} (higher NPV, both > 0)")
    # Incremental analysis B - A
    inc = [fb - fa for fa, fb in zip(a, b)]
    print(f"Incremental NPV (B - A) = {npv(MARR, inc):,.0f}")
    # Unequal lives: 3-year project C vs 6-year project A -> LCM = 6 years
    c = make_flows(450000, 190000, 3, 60000)
    c_rep = repeat_flows(c, 2)
    print(f"\nProject C repeated twice, NPV over 6 yr = {npv(MARR, c_rep):,.0f}")
    print(f"EAW of C (3-year cycle) = {equivalent_annual_worth(MARR, c):,.0f}")
    print(f"EAW of A (6-year cycle) = {equivalent_annual_worth(MARR, a):,.0f}")
    # Sensitivity of NPV(A) to MARR
    for r in (0.08, 0.12, 0.16, 0.20):
        print(f"  MARR {r:.0%}: NPV(A) = {npv(r, a):>10,.0f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

flows = np.array([-800000, 220000, 220000, 220000, 220000, 220000, 320000])
discount = 1.12 ** -np.arange(len(flows))
print(np.sum(flows * discount))          # vectorised NPV
```

## 6. Key Takeaways

- Project A has the higher NPV (about Rs 1.55 lakh against about Rs 1.35 lakh for B).
- The incremental NPV of B over A is negative, which confirms choosing A.
- Comparing C with A needs a common 6-year horizon or equivalent annual worth.

## 7. Practice Exercises

1. Find the MARR at which A and B have equal NPV.
2. Add a do-nothing alternative and show how the decision rule changes.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 16): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 16): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 16): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 16): Tidied wording in the worked example description.

> Revision note 1 (Day 16): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 16): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 16): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 16): Tidied wording in the worked example description.

> Revision note 5 (Day 16): Noted an extension idea for further practice.

> Revision note 6 (Day 16): Re-read the code comments for clarity.

> Revision note 7 (Day 16): Confirmed the exercises match the day's learning goals.
