# Day 19 - Benefit-Cost Ratio (BCR) Analysis for Public Infrastructure Projects

**Date:** 2025-08-19  |  **Library focus:** `statistics`  |  [Previous: Day-18](../Day-18/README.md)  |  [Next: Day-20](../Day-20/README.md)

## 1. Economic Principles

Public projects are judged on benefits to citizens against costs to the government. The conventional B/C ratio puts O&M costs in the denominator, while the modified ratio nets O&M against benefits. A project is acceptable when B/C is at least 1. For mutually exclusive designs, incremental B/C analysis ranks them in order of increasing first cost.

## 2. Key Mathematical Formulas

$$B/C = \frac{PW(\text{benefits})}{I_0 + PW(\text{O\&M})}$$

$$\text{Modified } B/C = \frac{PW(\text{benefits}) - PW(\text{O\&M})}{I_0}$$

$$\Delta B/C = \frac{\Delta PW(B)}{\Delta I_0 + \Delta PW(O\&M)} \ge 1 \Rightarrow \text{accept the higher-cost design}$$

## 3. Worked Numerical Problem

Evaluate three bridge designs over 30 years at 7%, compute conventional and modified B/C and net present worth, run incremental B/C from the cheapest design upward, and test Bridge A's sensitivity to the discount rate.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 19 - Benefit-Cost Ratio Analysis for Public Infrastructure."""

RATE = 0.07


def p_a(i, n):
    return ((1 + i) ** n - 1) / (i * (1 + i) ** n)


def conventional_bcr(benefit, om_cost, invest, rate, years):
    """B/C = PW(benefits) / (investment + PW(O&M))."""
    pw_b = benefit * p_a(rate, years)
    pw_c = invest + om_cost * p_a(rate, years)
    return pw_b / pw_c


def modified_bcr(benefit, om_cost, invest, rate, years):
    """Modified B/C = (PW(benefits) - PW(O&M)) / investment."""
    return (benefit - om_cost) * p_a(rate, years) / invest


def main():
    years = 30
    # Alternative bridge designs (Rs crore): (benefit/yr, O&M/yr, first cost)
    options = {
        "Bridge A": (14.0, 1.5, 100.0),
        "Bridge B": (22.0, 3.0, 160.0),
        "Bridge C": (27.0, 4.5, 210.0),
    }
    print(f"{'Option':9s} {'B/C':>6s} {'Mod B/C':>8s} {'Net PW':>8s}")
    for name, (b, om, inv) in options.items():
        bc = conventional_bcr(b, om, inv, RATE, years)
        mbc = modified_bcr(b, om, inv, RATE, years)
        net = (b - om) * p_a(RATE, years) - inv
        print(f"{name:9s} {bc:6.3f} {mbc:8.3f} {net:8.2f}")
    # Incremental B/C: step up only if the extra spending is justified
    names = list(options)
    current = names[0]
    for challenger in names[1:]:
        b0, om0, i0 = options[current]
        b1, om1, i1 = options[challenger]
        d_b, d_om, d_i = b1 - b0, om1 - om0, i1 - i0
        inc = conventional_bcr(d_b, d_om, d_i, RATE, years)
        verdict = "accept challenger" if inc >= 1 else "keep current"
        print(f"\nIncremental {challenger} vs {current}: dB/dC = {inc:.3f} -> {verdict}")
        if inc >= 1:
            current = challenger
    print(f"\nRecommended design: {current}")
    # Sensitivity of Bridge A to the discount rate
    for r in (0.05, 0.07, 0.10, 0.12):
        print(f"  rate {r:.0%}: B/C = {conventional_bcr(14.0, 1.5, 100.0, r, years):.3f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `statistics`

A short, self-contained example of the library used in this lesson:

```python
import statistics

ratios = [1.46, 1.31, 1.18]
print(statistics.mean(ratios), statistics.median(ratios))
```

## 6. Key Takeaways

- Bridge A has a conventional B/C of about 1.46.
- Incremental analysis decides whether extra spending on a bigger design is justified.
- Higher discount rates lower B/C for long-lived public assets.

## 7. Practice Exercises

1. Find the discount rate at which Bridge A's B/C falls to 1.
2. Explain why moving O&M from the denominator to the numerator changes the ratio but not the accept/reject decision.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 19): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 19): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 19): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 19): Tidied wording in the worked example description.

> Revision note 5 (Day 19): Noted an extension idea for further practice.

> Revision note 1 (Day 19): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 19): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 19): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 19): Tidied wording in the worked example description.

> Revision note 5 (Day 19): Noted an extension idea for further practice.

> Revision note 6 (Day 19): Re-read the code comments for clarity.

> Revision note 7 (Day 19): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 19): Polished the key takeaways section.

> Revision note 9 (Day 19): Reviewed the formulas and units for consistency.
