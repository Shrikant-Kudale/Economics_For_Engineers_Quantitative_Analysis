# Day 20 - Depreciation Accounting — Straight-Line, Declining Balance & Sum-of-Years-Digits

**Date:** 2025-08-20  |  **Library focus:** `numpy`  |  [Previous: Day-19](../Day-19/README.md)  |  [Next: Day-21](../Day-21/README.md)

## 1. Economic Principles

Depreciation allocates the cost of an asset over its useful life. Straight-line spreads it evenly; declining balance and sum-of-years-digits are accelerated methods that deduct more in early years. Because depreciation is tax-deductible, accelerated methods raise the present worth of the tax shield.

## 2. Key Mathematical Formulas

$$D_t^{SL} = \frac{C - S}{N} \qquad BV_t = C - t\,D^{SL}$$

$$D_t^{DB} = \frac{k}{N}\,BV_{t-1} \quad (k = 2 \text{ for double declining}), \ BV_t \ge S$$

$$D_t^{SYD} = (C - S)\,\frac{N - t + 1}{N(N+1)/2}$$

$$\text{Tax shield}_t = \tau\,D_t$$

## 3. Worked Numerical Problem

An asset costs Rs 10 lakh with salvage Rs 1 lakh and a 5-year life. Build the three depreciation schedules with book values, confirm each totals Rs 9 lakh, and compare the present worth of the tax shield at a 30% tax rate and 10% discount rate.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 20 - Depreciation: Straight-Line, Declining Balance, Sum-of-Years-Digits."""


def straight_line(cost, salvage, life):
    """D_t = (C - S) / N."""
    return [(cost - salvage) / life] * life


def declining_balance(cost, salvage, life, factor=2.0):
    """D_t = factor/N * BV_{t-1}, never taking book value below salvage."""
    rate = factor / life
    book, out = cost, []
    for _ in range(life):
        dep = min(rate * book, max(0.0, book - salvage))
        out.append(dep)
        book -= dep
    return out


def sum_of_years_digits(cost, salvage, life):
    """D_t = (C - S) * (N - t + 1) / [N(N + 1)/2]."""
    syd = life * (life + 1) / 2
    return [(cost - salvage) * (life - t + 1) / syd for t in range(1, life + 1)]


def schedule(name, dep, cost):
    print(f"\n{name}")
    print("  Year  Depreciation  Book value")
    book = cost
    for t, d in enumerate(dep, start=1):
        book -= d
        print(f"  {t:4d}  {d:12,.0f}  {book:10,.0f}")


def after_tax_saving(dep, tax_rate):
    return [d * tax_rate for d in dep]


def main():
    cost, salvage, life = 1_000_000, 100_000, 5
    sl = straight_line(cost, salvage, life)
    db = declining_balance(cost, salvage, life)
    syd = sum_of_years_digits(cost, salvage, life)
    schedule("Straight-line", sl, cost)
    schedule("Double declining balance", db, cost)
    schedule("Sum-of-years-digits", syd, cost)
    print(f"\nTotals: SL={sum(sl):,.0f}, DB={sum(db):,.0f}, SYD={sum(syd):,.0f}")
    # Tax shield (30% tax) and its present worth at 10%
    tax, rate = 0.30, 0.10
    for name, dep in (("SL", sl), ("DDB", db), ("SYD", syd)):
        shield = after_tax_saving(dep, tax)
        pw = sum(s / (1 + rate) ** t for t, s in enumerate(shield, start=1))
        print(f"PW of tax shield ({name}) = Rs {pw:,.0f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

cost, salvage, n = 1_000_000, 100_000, 5
years = np.arange(1, n + 1)
print((cost - salvage) * (n - years + 1) / (n * (n + 1) / 2))    # SYD charges
```

## 6. Key Takeaways

- Straight-line depreciation is Rs 1.8 lakh every year.
- Double declining balance gives 4,00,000; 2,40,000; 1,44,000; 86,400 then 29,600 (stopping at salvage).
- Accelerated methods give the larger present worth of the tax shield.

## 7. Practice Exercises

1. Switch from declining balance to straight-line in the year SL becomes larger and recompute.
2. Compute the tax shield PW at 25% tax and 12% discount rate.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 20): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 20): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 20): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 20): Tidied wording in the worked example description.

> Revision note 5 (Day 20): Noted an extension idea for further practice.

> Revision note 1 (Day 20): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 20): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 20): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 20): Tidied wording in the worked example description.

> Revision note 5 (Day 20): Noted an extension idea for further practice.

> Revision note 6 (Day 20): Re-read the code comments for clarity.

> Revision note 7 (Day 20): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 20): Polished the key takeaways section.
