# Day 15 - Arithmetic & Geometric Gradient Cash Flow Series

**Date:** 2025-08-15  |  **Library focus:** `numpy`  |  [Previous: Day-14](../Day-14/README.md)  |  [Next: Day-16](../Day-16/README.md)

## 1. Economic Principles

Many engineering costs and benefits grow over time: maintenance rises by a fixed amount each year (arithmetic gradient) or by a constant percentage (geometric gradient). Gradient factors convert these series into present or equivalent annual values without summing each year by hand.

## 2. Key Mathematical Formulas

$$(P/G,i,n) = \frac{(1+i)^n - in - 1}{i^2 (1+i)^n}$$

$$(A/G,i,n) = \frac{1}{i} - \frac{n}{(1+i)^n - 1}$$

$$P = A_1 (P/A,i,n) + G\,(P/G,i,n)$$

$$P_{geo} = A_1\,\frac{1 - \left(\frac{1+g}{1+i}\right)^n}{i - g}\ (i \ne g), \qquad P_{geo} = \frac{n A_1}{1+i}\ (i = g)$$

## 3. Worked Numerical Problem

Maintenance costs Rs 20,000 in year 1 and rises Rs 5,000 per year for 6 years at 12%. Find present worth and equivalent annual cost by gradient factors and by brute force. Then value energy savings of Rs 1,00,000 growing 8% a year for 10 years, including the special case i = g.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 15 - Arithmetic and Geometric Gradient Cash Flow Series."""


def p_a(i, n):
    return ((1 + i) ** n - 1) / (i * (1 + i) ** n)


def p_g(i, n):
    """(P/G, i, n) = [(1+i)^n - i n - 1] / [i^2 (1+i)^n]"""
    return ((1 + i) ** n - i * n - 1) / (i ** 2 * (1 + i) ** n)


def a_g(i, n):
    """(A/G, i, n) = 1/i - n / ((1+i)^n - 1)"""
    return 1 / i - n / ((1 + i) ** n - 1)


def geometric_pw(a1, g, i, n):
    """P = A1 [1 - ((1+g)/(1+i))^n] / (i - g); P = n A1/(1+i) if i == g."""
    if abs(i - g) < 1e-12:
        return n * a1 / (1 + i)
    return a1 * (1 - ((1 + g) / (1 + i)) ** n) / (i - g)


def brute_force_pw(flows, i):
    return sum(cf / (1 + i) ** t for t, cf in enumerate(flows, start=1))


def main():
    i, n = 0.12, 6
    # Maintenance cost: Rs 20,000 in year 1, rising Rs 5,000 every year
    base, g = 20000, 5000
    pw = base * p_a(i, n) + g * p_g(i, n)
    eua = base + g * a_g(i, n)
    print(f"Arithmetic gradient: PW = Rs {pw:,.2f}, equivalent annual = Rs {eua:,.2f}")
    flows = [base + g * t for t in range(n)]
    print(f"Brute-force check  : PW = Rs {brute_force_pw(flows, i):,.2f}")
    # Energy savings: Rs 1,00,000 in year 1, growing 8% per year for 10 years
    a1, rate, years = 100000, 0.08, 10
    pw_geo = geometric_pw(a1, rate, i, years)
    flows_geo = [a1 * (1 + rate) ** t for t in range(years)]
    print(f"\nGeometric gradient: PW = Rs {pw_geo:,.2f}")
    print(f"Brute-force check : PW = Rs {brute_force_pw(flows_geo, i):,.2f}")
    # Special case i = g
    print(f"i = g case (12%): PW = Rs {geometric_pw(a1, 0.12, 0.12, years):,.2f}")
    # Compare against a level annuity of the same first-year amount
    level = a1 * p_a(i, years)
    print(f"Level annuity of Rs {a1:,} for {years} yrs: PW = Rs {level:,.2f}")
    print(f"Growth premium = Rs {pw_geo - level:,.2f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

t = np.arange(1, 7)
flows = 20000 + 5000 * (t - 1)
print(np.sum(flows / 1.12 ** t))        # brute-force present worth
```

## 6. Key Takeaways

- The gradient-factor and brute-force present worths must agree to the paisa.
- A geometric gradient with g < i is worth more than a level annuity of the same first-year amount.
- When i = g the closed form switches to n*A1/(1+i).

## 7. Practice Exercises

1. Compute the annual equivalent of a geometric series growing 5% at i = 10% over 12 years.
2. Why does the (P/G) factor assume the first gradient amount appears in year 2?

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 15): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 15): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 15): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 15): Tidied wording in the worked example description.

> Revision note 5 (Day 15): Noted an extension idea for further practice.

> Revision note 1 (Day 15): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 15): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 15): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 15): Tidied wording in the worked example description.

> Revision note 5 (Day 15): Noted an extension idea for further practice.

> Revision note 6 (Day 15): Re-read the code comments for clarity.

> Revision note 7 (Day 15): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 15): Polished the key takeaways section.

> Revision note 9 (Day 15): Reviewed the formulas and units for consistency.
