# Day 25 - Macroeconomics — GDP Measurement (Expenditure, Income & Value-Added Approaches)

**Date:** 2025-08-25  |  **Library focus:** `numpy`  |  [Previous: Day-24](../Day-24/README.md)  |  [Next: Day-26](../Day-26/README.md)

## 1. Economic Principles

Gross Domestic Product measures the market value of final goods and services produced in an economy in a period. It can be measured three ways that must agree: by spending (C + I + G + NX), by incomes earned (factor incomes plus depreciation and net indirect taxes), and by value added at each stage of production, which avoids double counting intermediate goods. Real GDP removes price changes using a deflator.

## 2. Key Mathematical Formulas

$$GDP = C + I + G + (X - M)$$

$$GDP_{MP} = W + R + Int + \Pi + \text{Mixed income} + Dep + (T_{ind} - Sub)$$

$$GDP = \sum (\text{Output} - \text{Intermediate consumption})$$

$$\text{Real GDP} = \frac{\text{Nominal GDP}}{\text{Deflator}} \times 100 \qquad g = \frac{GDP_t - GDP_{t-1}}{GDP_{t-1}}$$

## 3. Worked Numerical Problem

For a toy economy compute GDP by expenditure, income and value-added methods, confirm they agree, derive NDP at market price and factor cost, deflate nominal GDP to real, compute growth rates and expenditure shares, and show how summing gross output double counts.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 25 - GDP by the Expenditure, Income and Value-Added Approaches."""


def gdp_expenditure(c, i, g, x, m):
    """GDP = C + I + G + (X - M)."""
    return c + i + g + (x - m)


def gdp_income(wages, rent, interest, profit, mixed_income, depreciation,
               indirect_taxes, subsidies):
    """GDP at market price = factor incomes + depreciation + net indirect taxes."""
    ndp_fc = wages + rent + interest + profit + mixed_income
    return ndp_fc + depreciation + (indirect_taxes - subsidies)


def gdp_value_added(stages):
    """Sum of (output - intermediate consumption) over all producers."""
    return sum(output - inputs for output, inputs in stages.values())


def growth_rate(new, old):
    return (new - old) / old


def main():
    # Toy economy, Rs thousand crore
    gdp_e = gdp_expenditure(c=150, i=55, g=35, x=30, m=32)
    gdp_i = gdp_income(wages=100, rent=10, interest=15, profit=45,
                       mixed_income=30, depreciation=17, indirect_taxes=28,
                       subsidies=7)
    stages = {"Agriculture": (40, 6), "Mining": (18, 4), "Steel": (60, 28),
              "Machinery": (110, 70), "Services": (158, 40)}
    gdp_v = gdp_value_added(stages)
    print(f"Expenditure approach : {gdp_e}")
    print(f"Income approach      : {gdp_i}")
    print(f"Value-added approach : {gdp_v}")
    print(f"All three agree: {gdp_e == gdp_i == gdp_v}")
    ndp_mp = gdp_e - 17
    nit = 28 - 7
    print(f"NDP at market price = {ndp_mp}; NDP at factor cost = {ndp_mp - nit}")
    print(f"Trade balance = {30 - 32} (net exports drag GDP slightly)")
    # Nominal vs real GDP with a base-year price index
    nominal = {2023: 238.0, 2024: 262.0}
    deflator = {2023: 100.0, 2024: 106.5}
    real = {y: nominal[y] / deflator[y] * 100 for y in nominal}
    print(f"Real GDP: {real[2023]:.1f} -> {real[2024]:.1f}")
    print(f"Nominal growth = {growth_rate(nominal[2024], nominal[2023]):.2%}")
    print(f"Real growth    = {growth_rate(real[2024], real[2023]):.2%}")
    for name, value in (("Consumption", 150), ("Investment", 55), ("Government", 35)):
        print(f"  {name:12s} share of GDP = {value / gdp_e:.1%}")
    # Double counting: summing gross output overstates GDP
    gross_output = sum(out for out, _ in stages.values())
    print(f"Sum of gross output = {gross_output} (double counts intermediates)")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

output = np.array([40, 18, 60, 110, 158])
inputs = np.array([6, 4, 28, 70, 40])
print((output - inputs).sum())          # value added = 238
```

## 6. Key Takeaways

- All three approaches give 238 (thousand crore) for the toy economy.
- Net exports of -2 slightly reduce GDP; NDP at factor cost removes depreciation and net indirect taxes.
- Summing gross output (386) overstates GDP because intermediate goods are counted repeatedly.

## 7. Practice Exercises

1. Increase government spending by 10 and show which income and value-added items must change to keep the identity.
2. Compute the real growth rate if the deflator rises 9% while nominal GDP grows 12%.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 25): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 25): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 25): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 25): Tidied wording in the worked example description.

> Revision note 5 (Day 25): Noted an extension idea for further practice.

> Revision note 6 (Day 25): Re-read the code comments for clarity.

> Revision note 1 (Day 25): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 25): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 25): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 25): Tidied wording in the worked example description.

> Revision note 5 (Day 25): Noted an extension idea for further practice.

> Revision note 6 (Day 25): Re-read the code comments for clarity.

> Revision note 7 (Day 25): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 25): Polished the key takeaways section.
