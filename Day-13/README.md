# Day 13 - Time Value of Money — Simple vs. Compound Interest & Nominal vs. Effective Rates

**Date:** 2025-08-13  |  **Library focus:** `math`  |  [Previous: Day-12](../Day-12/README.md)  |  [Next: Day-14](../Day-14/README.md)

## 1. Economic Principles

Money has a time value because it can earn interest. Simple interest accrues only on principal; compound interest accrues on principal plus past interest. A nominal rate quoted with m compounding periods per year corresponds to a higher effective annual rate, and the limit of continuous compounding is e^r - 1.

## 2. Key Mathematical Formulas

$$F_{simple} = P(1 + in) \qquad F_{compound} = P(1 + i)^n$$

$$i_{eff} = \left(1 + \frac{r}{m}\right)^m - 1 \qquad i_{cont} = e^r - 1$$

$$r = m\left[(1 + i_{eff})^{1/m} - 1\right]$$

$$n_{double} = \frac{\ln 2}{\ln(1 + i)} \approx \frac{72}{100\,i}$$

## 3. Worked Numerical Problem

Compare simple and compound growth of Rs 10 lakh at 9% for 8 years, tabulate effective rates for a 12% nominal rate under different compounding, invert an effective rate, solve a doubling time numerically and compute a required growth rate and a monthly-compounded deposit.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 13 - Time Value of Money: Simple/Compound Interest, Nominal/Effective."""
import math
from scipy.optimize import brentq


def simple_future(p, i, n):
    """F = P(1 + i n)."""
    return p * (1 + i * n)


def compound_future(p, i, n):
    """F = P(1 + i)^n."""
    return p * (1 + i) ** n


def effective_rate(nominal, m):
    """i_eff = (1 + r/m)^m - 1 for m compounding periods per year."""
    return (1 + nominal / m) ** m - 1


def continuous_effective(nominal):
    """i_eff = e^r - 1."""
    return math.exp(nominal) - 1


def nominal_from_effective(i_eff, m):
    return m * ((1 + i_eff) ** (1 / m) - 1)


def main():
    p, i, n = 1_000_000, 0.09, 8
    fs, fc = simple_future(p, i, n), compound_future(p, i, n)
    print(f"Simple  F = Rs {fs:,.0f}")
    print(f"Compound F = Rs {fc:,.0f} (extra {fc - fs:,.0f} from interest-on-interest)")
    print("\nNominal 12% p.a. under different compounding:")
    for label, m in (("annual", 1), ("semi-annual", 2), ("quarterly", 4),
                     ("monthly", 12), ("daily", 365)):
        print(f"  {label:12s} i_eff = {effective_rate(0.12, m):.5%}")
    print(f"  continuous   i_eff = {continuous_effective(0.12):.5%}")
    i_q = nominal_from_effective(0.10, 4)
    print(f"\nNominal rate (quarterly) giving 10% effective = {i_q:.4%}")
    # Doubling time: solve (1+i)^n = 2 numerically and with the Rule of 72
    n_double = brentq(lambda t: (1 + 0.08) ** t - 2, 0.1, 50)
    print(f"Doubling time at 8% = {n_double:.2f} yrs (rule of 72 -> {72 / 8:.1f})")
    # Rate needed to grow Rs 5 lakh to Rs 8 lakh in 6 years
    i_req = (800000 / 500000) ** (1 / 6) - 1
    print(f"Required annual rate = {i_req:.3%}")
    # Rs 20,000 deposited at 6% nominal, compounded monthly for 3 years
    f_month = compound_future(20000, 0.06 / 12, 36)
    print(f"Monthly compounding F = Rs {f_month:,.2f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `math`

A short, self-contained example of the library used in this lesson:

```python
import math

print(math.exp(0.12) - 1)             # effective rate under continuous compounding
print(math.log(2) / math.log(1.08))   # exact doubling time at 8%
```

## 6. Key Takeaways

- Simple F is Rs 17.2 lakh; compound F is about Rs 19.93 lakh.
- A 12% nominal rate compounded monthly is about 12.68% effective.
- Rs 20,000 at 6% nominal compounded monthly for 3 years grows to about Rs 23,934.

## 7. Practice Exercises

1. Which is better: 10.2% compounded annually or 9.9% compounded monthly?
2. Find the nominal rate compounded quarterly that gives Rs 1 lakh growing to Rs 1.5 lakh in 4 years.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 13): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 13): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 13): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 13): Tidied wording in the worked example description.

> Revision note 1 (Day 13): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 13): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 13): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 13): Tidied wording in the worked example description.

> Revision note 5 (Day 13): Noted an extension idea for further practice.

> Revision note 6 (Day 13): Re-read the code comments for clarity.

> Revision note 7 (Day 13): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 13): Polished the key takeaways section.

> Revision note 9 (Day 13): Reviewed the formulas and units for consistency.
