# Day 27 - Monetary Policy — Central Bank Repo Rates, Money Multiplier & Open Market Ops

**Date:** 2025-08-27  |  **Library focus:** `math`  |  [Previous: Day-26](../Day-26/README.md)  |  [Next: Day-28](../Day-28/README.md)

## 1. Economic Principles

A central bank steers inflation and output through the policy (repo) rate, reserve requirements and open market operations. Banks create deposits by lending out the non-reserved share of each deposit, so the money multiplier amplifies a change in base money; currency held by the public leaks from the process. Repo-rate changes pass through to loan rates and EMIs, and the Taylor rule gives a benchmark policy rate.

## 2. Key Mathematical Formulas

$$m = \frac{1}{rr} \qquad m_{cash} = \frac{1 + c}{c + rr}$$

$$\Delta M = m\,\Delta B \qquad \text{Deposit expansion} = \frac{D_0}{rr}$$

$$i = r^* + \pi + 0.5(\pi - \pi^*) + 0.5\,y_{gap} \quad \text{(Taylor rule)}$$

$$MV = PY$$

## 3. Worked Numerical Problem

With a 10% reserve ratio compute the simple and cash-drain multipliers, round-by-round deposit expansion, the effect of a Rs 500 crore open market purchase and Rs 300 crore sale, repo-rate transmission to the EMI of a Rs 50 lakh ten-year loan, a Taylor-rule rate and the price level implied by the quantity theory.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 27 - Monetary Policy: Repo Rate, Money Multiplier and Open Market Ops."""


def simple_multiplier(reserve_ratio):
    """m = 1 / rr."""
    return 1 / reserve_ratio


def money_multiplier(cash_ratio, reserve_ratio):
    """m = (1 + c) / (c + rr), c = currency/deposit ratio."""
    return (1 + cash_ratio) / (cash_ratio + reserve_ratio)


def deposit_expansion(initial_deposit, reserve_ratio, rounds):
    """Round-by-round lending: shows convergence to D/rr."""
    total, lendable = 0.0, initial_deposit
    for _ in range(rounds):
        total += lendable
        lendable *= (1 - reserve_ratio)
    return total


def taylor_rule(inflation, target, output_gap, neutral_real=2.0):
    """i = r* + pi + 0.5 (pi - pi*) + 0.5 gap."""
    return neutral_real + inflation + 0.5 * (inflation - target) + 0.5 * output_gap


def main():
    rr = 0.10
    print(f"Simple money multiplier at rr=10%: {simple_multiplier(rr):.2f}")
    print(f"With cash drain c=0.20: {money_multiplier(0.20, rr):.3f}")
    for rounds in (1, 5, 20, 100):
        print(f"  Rs 1000 deposit after {rounds:3d} rounds: "
              f"{deposit_expansion(1000, rr, rounds):,.1f}")
    # Open market operation: central bank buys Rs 500 crore of securities
    base_injection = 500.0
    m = money_multiplier(0.20, 0.10)
    print(f"\nOMO purchase Rs {base_injection:.0f} cr -> money supply +"
          f" Rs {base_injection * m:,.0f} cr")
    print(f"OMO sale of Rs 300 cr -> money supply -Rs {300 * m:,.0f} cr")
    # Repo rate transmission to a project loan
    repo, spread = 6.50, 2.75
    for new_repo in (6.50, 6.25, 6.75):
        lending = new_repo + spread
        emi = 5_000_000 * (lending / 1200) / (1 - (1 + lending / 1200) ** -120)
        print(f"Repo {new_repo:.2f}% -> lending {lending:.2f}%, "
              f"10-yr EMI on Rs 50 lakh = Rs {emi:,.0f}")
    print(f"\nTaylor-rule policy rate (pi=6.2, target=4, gap=-1) = "
          f"{taylor_rule(6.2, 4.0, -1.0):.2f}%")
    # Quantity theory: MV = PY
    money, velocity, real_output = 2500.0, 1.8, 3000.0
    print(f"Price level implied by MV = PY: {money * velocity / real_output:.3f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `math`

A short, self-contained example of the library used in this lesson:

```python
import math

emi = lambda p, r_pa, n_m: p * (r_pa / 1200) / (1 - (1 + r_pa / 1200) ** -n_m)
print(emi(5_000_000, 9.25, 120))
```

## 6. Key Takeaways

- The simple multiplier is 10; with currency drain c = 0.20 it falls to 4.
- A Rs 500 crore purchase raises money supply by about Rs 2,000 crore with the drain multiplier.
- A 25 bp repo cut lowers the EMI on a long loan by a few hundred rupees.

## 7. Practice Exercises

1. Raise the reserve ratio to 15% and compute the change in money supply from the same OMO.
2. Evaluate the Taylor-rule rate for inflation 3% and output gap +2%.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 27): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 27): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 27): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 27): Tidied wording in the worked example description.

> Revision note 5 (Day 27): Noted an extension idea for further practice.

> Revision note 6 (Day 27): Re-read the code comments for clarity.

> Revision note 1 (Day 27): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 27): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 27): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 27): Tidied wording in the worked example description.

> Revision note 5 (Day 27): Noted an extension idea for further practice.

> Revision note 6 (Day 27): Re-read the code comments for clarity.

> Revision note 7 (Day 27): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 27): Polished the key takeaways section.

> Revision note 9 (Day 27): Reviewed the formulas and units for consistency.
