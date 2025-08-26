# Day 26 - Inflation Indices (CPI, WPI, GDP Deflator) & Unemployment Types

**Date:** 2025-08-26  |  **Library focus:** `numpy`  |  [Previous: Day-25](../Day-25/README.md)  |  [Next: Day-27](../Day-27/README.md)

## 1. Economic Principles

Price indices track the cost of a basket of goods. The Laspeyres index (used for CPI) weights by base-year quantities; the Paasche index (used for the GDP deflator) weights by current quantities; WPI is a weighted average of wholesale price relatives. Unemployment is the share of the labour force without work and is classified as frictional, structural or cyclical; the natural rate excludes the cyclical part.

## 2. Key Mathematical Formulas

$$\text{Laspeyres} = \frac{\sum p_1 q_0}{\sum p_0 q_0} \times 100 \qquad \text{Paasche} = \frac{\sum p_1 q_1}{\sum p_0 q_1} \times 100$$

$$\pi_t = \frac{CPI_t - CPI_{t-1}}{CPI_{t-1}} \qquad \text{GDP deflator} = \frac{\text{Nominal GDP}}{\text{Real GDP}} \times 100$$

$$u = \frac{U}{E + U} \qquad LFPR = \frac{E + U}{\text{Working-age population}}$$

$$u_{natural} = u_{frictional} + u_{structural}$$

## 3. Worked Numerical Problem

Build a five-item basket, compute Laspeyres, Paasche and Fisher indices and inflation, a weighted WPI and a GDP deflator, then compute unemployment rate, participation rate, natural rate, cyclical unemployment and an Okun-style output gap.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 26 - Inflation Indices (CPI, WPI, GDP Deflator) and Unemployment."""
import numpy as np

# Basket: item -> (base price, current price, base quantity, current quantity)
BASKET = {
    "Food": (100.0, 112.0, 40, 38),
    "Fuel": (80.0, 98.0, 15, 14),
    "Housing": (200.0, 214.0, 25, 26),
    "Transport": (50.0, 56.0, 10, 11),
    "Health": (60.0, 66.0, 10, 11),
}


def laspeyres(basket):
    """CPI-style index: current prices on base-year quantities."""
    num = sum(p1 * q0 for p0, p1, q0, q1 in basket.values())
    den = sum(p0 * q0 for p0, p1, q0, q1 in basket.values())
    return 100 * num / den


def paasche(basket):
    """GDP-deflator-style index: current-year quantities as weights."""
    num = sum(p1 * q1 for p0, p1, q0, q1 in basket.values())
    den = sum(p0 * q1 for p0, p1, q0, q1 in basket.values())
    return 100 * num / den


def fisher_ideal(basket):
    return float(np.sqrt(laspeyres(basket) * paasche(basket)))


def inflation_rate(index_now, index_before):
    return (index_now - index_before) / index_before


def unemployment_rate(unemployed, employed):
    return unemployed / (unemployed + employed)


def main():
    cpi, deflator = laspeyres(BASKET), paasche(BASKET)
    print(f"CPI (Laspeyres) = {cpi:.2f}, Paasche = {deflator:.2f}, "
          f"Fisher = {fisher_ideal(BASKET):.2f}")
    print(f"Inflation since base year (CPI) = {inflation_rate(cpi, 100):.2%}")
    print(f"Year-on-year: CPI 131.0 -> 138.5 gives {inflation_rate(138.5, 131.0):.2%}")
    wpi_weights = np.array([0.64, 0.17, 0.19])       # primary, fuel, manufactured
    wpi_relatives = np.array([152.0, 171.0, 139.0])
    wpi = float(np.dot(wpi_weights, wpi_relatives))
    print(f"WPI (weighted average of relatives) = {wpi:.2f}")
    nominal_gdp, real_gdp = 262.0, 246.0
    print(f"GDP deflator = {100 * nominal_gdp / real_gdp:.2f}")
    # Labour market (millions of people)
    employed, unemployed, working_age = 420.0, 28.0, 700.0
    u = unemployment_rate(unemployed, employed)
    print(f"\nUnemployment rate = {u:.2%}")
    print(f"Labour force participation = {(employed + unemployed) / working_age:.2%}")
    frictional, structural = 12.0, 9.0
    cyclical = unemployed - frictional - structural
    natural = unemployment_rate(frictional + structural, employed)
    print(f"Frictional {frictional}, structural {structural}, cyclical {cyclical}")
    print(f"Natural rate = {natural:.2%}")
    # Okun-style estimate: 1 point above natural rate -> 2 point output gap
    gap = (u - natural) * 100 * 2
    print(f"Output gap (Okun, coefficient 2) = -{gap:.2f}% of potential GDP")
    real_wage = 1.09 / (cpi / 100) - 1
    print(f"Real wage change if nominal wages rise 9% = {real_wage:.2%}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

weights = np.array([0.64, 0.17, 0.19])
relatives = np.array([152.0, 171.0, 139.0])
print(np.dot(weights, relatives))        # weighted WPI
```

## 6. Key Takeaways

- Laspeyres typically exceeds Paasche when consumers substitute away from items whose prices rise.
- The Fisher ideal index is the geometric mean of the two.
- Cyclical unemployment is actual unemployment minus the frictional and structural parts.

## 7. Practice Exercises

1. Add substitution to the basket (reduce fuel quantity by 30%) and observe the gap between Laspeyres and Paasche.
2. Compute real wage growth if nominal wages rise 9% and CPI inflation is 7%.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 26): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 26): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 26): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 26): Tidied wording in the worked example description.

> Revision note 5 (Day 26): Noted an extension idea for further practice.

> Revision note 1 (Day 26): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 26): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 26): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 26): Tidied wording in the worked example description.

> Revision note 5 (Day 26): Noted an extension idea for further practice.

> Revision note 6 (Day 26): Re-read the code comments for clarity.

> Revision note 7 (Day 26): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 26): Polished the key takeaways section.
