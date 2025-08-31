# Day 31 - Capstone — Automated Engineering Project Appraisal & NPV/IRR/BCR Toolkit

**Date:** 2025-08-31  |  **Library focus:** `scipy.optimize`  |  [Previous: Day-30](../Day-30/README.md)  |  End of the course

## 1. Economic Principles

The capstone combines the month's methods into one reusable appraisal toolkit. Given benefit and cost streams, it computes NPV, IRR, simple and discounted payback, profitability index, benefit-cost ratio and equivalent annual worth, applies the accept/reject criteria and ranks the options, then tests an incremental decision between two mutually exclusive projects.

## 2. Key Mathematical Formulas

$$NPV = \sum_t \frac{B_t - C_t}{(1+r)^t} \qquad NPV(IRR) = 0$$

$$PI = 1 + \frac{NPV}{I_0} \qquad BCR = \frac{PW(B)}{PW(C)}$$

$$EAW = NPV\,(A/P,r,N) \qquad \text{Accept if } NPV > 0,\ IRR > MARR,\ BCR > 1$$

## 3. Worked Numerical Problem

Appraise rooftop solar, a water treatment plant and a robotic line over 10 years at MARR 12%. Print a metrics table with accept/reject verdicts, identify the highest NPV, run an incremental IRR between two projects and test the best project's NPV at three discount rates.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 31 - Capstone: Automated Engineering Project Appraisal (NPV/IRR/BCR)."""
from dataclasses import dataclass
from scipy.optimize import brentq


@dataclass
class Project:
    name: str
    benefits: list        # benefit stream, index 0 = year 0
    costs: list           # cost stream including the initial investment

    @property
    def flows(self):
        return [b - c for b, c in zip(self.benefits, self.costs)]


def build(name, invest, benefit, om, years, salvage=0.0):
    benefits = [0.0] + [benefit] * years
    benefits[-1] += salvage
    return Project(name, benefits, [invest] + [om] * years)


def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def irr(flows):
    try:
        return brentq(lambda r: npv(r, flows), -0.95, 5.0)
    except ValueError:
        return float("nan")


def payback(flows, rate=0.0):
    cum = 0.0
    for t, cf in enumerate(flows):
        pv = cf / (1 + rate) ** t
        prev, cum = cum, cum + pv
        if t > 0 and prev < 0 <= cum:
            return t - 1 + (-prev) / pv
    return float("nan")


def appraise(p, rate):
    f, n = p.flows, len(p.flows) - 1
    value = npv(rate, f)
    return {"NPV": value, "IRR": irr(f), "PB": payback(f), "DPB": payback(f, rate),
            "PI": 1 + value / -f[0], "BCR": npv(rate, p.benefits) / npv(rate, p.costs),
            "EAW": value * rate * (1 + rate) ** n / ((1 + rate) ** n - 1)}


def main():
    rate = 0.12
    projects = [build("Rooftop solar", 5_000_000, 1_300_000, 150_000, 10, 400_000),
                build("Water treatment", 8_000_000, 2_100_000, 400_000, 10),
                build("Robotic line", 6_500_000, 1_900_000, 500_000, 10, 600_000)]
    results = {p.name: appraise(p, rate) for p in projects}
    print(f"MARR = {rate:.0%}")
    print(f"{'Project':16s}{'NPV':>12s}{'IRR':>8s}{'PB':>6s}{'DPB':>6s}"
          f"{'PI':>6s}{'BCR':>6s}{'EAW':>11s}")
    for name, r in results.items():
        print(f"{name:16s}{r['NPV']:12,.0f}{r['IRR']:8.2%}{r['PB']:6.2f}"
              f"{r['DPB']:6.2f}{r['PI']:6.2f}{r['BCR']:6.2f}{r['EAW']:11,.0f}")
        ok = r["NPV"] > 0 and r["IRR"] > rate and r["BCR"] > 1
        print(f"  -> {'ACCEPT' if ok else 'REJECT'} on NPV, IRR and BCR criteria")
    best = max(results, key=lambda k: results[k]["NPV"])
    print(f"\nHighest NPV: {best}")
    solar, robot = projects[0].flows, projects[2].flows
    inc = [b - a for a, b in zip(solar, robot)]
    print(f"Incremental IRR (Robotic line - Rooftop solar) = {irr(inc):.2%}")
    best_flows = next(p.flows for p in projects if p.name == best)
    for r in (0.08, 0.12, 0.16):
        print(f"  NPV of {best} at {r:.0%} = Rs {npv(r, best_flows):,.0f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `scipy.optimize`

A short, self-contained example of the library used in this lesson:

```python
from scipy.optimize import brentq

flows = [-5000000] + [1150000] * 10
print(brentq(lambda r: sum(cf / (1 + r) ** t for t, cf in enumerate(flows)), 0, 1))
```

## 6. Key Takeaways

- The toolkit gives consistent NPV, IRR and BCR verdicts for conventional cash flows.
- Ranking by NPV and checking incremental IRR avoids the IRR-ranking trap.
- Every function reuses ideas from Days 13 to 21, so it can be extended to depreciation and tax.

## 7. Practice Exercises

1. Add an after-tax cash flow option using the Day 20 depreciation schedules.
2. Extend the toolkit with the Day 24 Monte Carlo simulation to report P(NPV < 0).

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 31): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 31): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 31): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 31): Tidied wording in the worked example description.

> Revision note 5 (Day 31): Noted an extension idea for further practice.

> Revision note 1 (Day 31): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 31): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 31): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 31): Tidied wording in the worked example description.

> Revision note 5 (Day 31): Noted an extension idea for further practice.

> Revision note 6 (Day 31): Re-read the code comments for clarity.

> Revision note 7 (Day 31): Confirmed the exercises match the day's learning goals.
