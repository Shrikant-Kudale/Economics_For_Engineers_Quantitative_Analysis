# Day 01 - Scarcity, Opportunity Cost, Marginal Analysis & Production Possibility Frontier

**Date:** 2025-08-01  |  **Library focus:** `numpy`  |  Start of the course  |  [Next: Day-02](../Day-02/README.md)

## 1. Economic Principles

Resources are finite while wants are unlimited, so every engineering choice gives up the next-best alternative (the opportunity cost). Marginal analysis says: expand an activity while marginal benefit is at least marginal cost. The Production Possibility Frontier (PPF) shows the maximum combinations of two goods a plant can make; points outside are unattainable and points inside waste resources.

## 2. Key Mathematical Formulas

$$OC_X = \frac{\Delta Y}{\Delta X} \quad \text{(units of } Y \text{ forgone per extra unit of } X)$$

$$\left(\frac{x}{a}\right)^2 + \left(\frac{y}{b}\right)^2 = 1 \quad \text{(concave PPF with intercepts } a, b)$$

$$\text{Produce another unit while } MB \ge MC$$

## 3. Worked Numerical Problem

A workshop has 480 machine-hours per week. A motor needs 4 h and a pump 8 h. Find the maximum output of each, the opportunity cost along a linear PPF, points on a concave PPF, the marginal opportunity cost between two points, and apply the marginal rule.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 01 - Scarcity, Opportunity Cost, Marginal Analysis and PPF."""
import math
import numpy as np

# A workshop has 480 machine-hours per week.
HOURS = 480
HOURS_PER_MOTOR = 4      # hours to build one motor
HOURS_PER_PUMP = 8       # hours to build one pump


def opportunity_cost(give_up_units, gain_units):
    """Units of the forgone good per unit of the good gained."""
    return give_up_units / gain_units


def ppf_pumps(motors, max_motors=120, max_pumps=60):
    """Concave (elliptical) PPF: (x/a)^2 + (y/b)^2 = 1 -> y."""
    return max_pumps * math.sqrt(max(0.0, 1 - (motors / max_motors) ** 2))


def marginal_decision(marginal_benefit, marginal_cost):
    """Marginal rule: do one more unit while MB >= MC."""
    return "Produce more" if marginal_benefit >= marginal_cost else "Stop"


def main():
    max_motors = HOURS / HOURS_PER_MOTOR
    max_pumps = HOURS / HOURS_PER_PUMP
    print(f"Max motors = {max_motors:.0f}, max pumps = {max_pumps:.0f}")
    oc = opportunity_cost(max_pumps, max_motors)
    print(f"OC of 1 motor (linear PPF) = {oc:.2f} pumps")
    print("\nConcave PPF points (motors -> pumps):")
    for x in np.linspace(0, max_motors, 7):
        y = ppf_pumps(x, max_motors, max_pumps)
        print(f"  {x:6.1f} motors -> {y:6.2f} pumps")
    # Marginal opportunity cost between two points on the concave PPF
    y1 = ppf_pumps(60, max_motors, max_pumps)
    y2 = ppf_pumps(90, max_motors, max_pumps)
    moc = (y1 - y2) / (90 - 60)
    print(f"\nMarginal OC from 60->90 motors = {moc:.3f} pumps per motor")
    print("MB=Rs 900, MC=Rs 750 ->", marginal_decision(900, 750))
    print("MB=Rs 600, MC=Rs 750 ->", marginal_decision(600, 750))
    print("Point (110 motors, 40 pumps) feasible?",
          40 <= ppf_pumps(110, max_motors, max_pumps))


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

x = np.linspace(0, 120, 5)                 # motors
y = 60 * np.sqrt(1 - (x / 120) ** 2)       # pumps on the concave PPF
print(np.round(y, 2))
```

## 6. Key Takeaways

- Maximum output is 120 motors or 60 pumps, so the linear opportunity cost is 0.5 pump per motor.
- On the concave PPF the marginal opportunity cost rises as more motors are produced.
- The point (110 motors, 40 pumps) lies outside the PPF, so it is not attainable.

## 7. Practice Exercises

1. Change the hours per pump to 6 and recompute both intercepts and the opportunity cost.
2. Add a third product and discuss why a two-dimensional PPF no longer describes all trade-offs.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 01): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 01): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 01): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 01): Tidied wording in the worked example description.

> Revision note 5 (Day 01): Noted an extension idea for further practice.

> Revision note 6 (Day 01): Re-read the code comments for clarity.

> Revision note 7 (Day 01): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 01): Polished the key takeaways section.
