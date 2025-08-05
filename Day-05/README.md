# Day 05 - Theory of Consumer Choice — Utility Maximization & Indifference Curves

**Date:** 2025-08-05  |  **Library focus:** `scipy.optimize`  |  [Previous: Day-04](../Day-04/README.md)  |  [Next: Day-06](../Day-06/README.md)

## 1. Economic Principles

A consumer picks the bundle on the budget line that reaches the highest indifference curve. At the optimum the marginal rate of substitution equals the price ratio, so the last rupee spent on each good yields equal marginal utility. For Cobb-Douglas preferences the optimum has a simple closed form that can be cross-checked with numerical constrained optimisation.

## 2. Key Mathematical Formulas

$$U(x,y) = x^{\alpha} y^{1-\alpha}, \qquad P_x x + P_y y = M$$

$$MRS = \frac{MU_x}{MU_y} = \frac{\alpha\, y}{(1-\alpha)\, x} = \frac{P_x}{P_y}$$

$$x^* = \frac{\alpha M}{P_x}, \qquad y^* = \frac{(1-\alpha) M}{P_y}$$

## 3. Worked Numerical Problem

A buyer with income Rs 1000 and Cobb-Douglas utility (alpha = 0.6) faces Px = 20 and Py = 10. Find the optimal bundle analytically and with scipy's SLSQP, verify MRS equals the price ratio, and tabulate an indifference curve.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 05 - Utility Maximisation and Indifference Curves."""
import numpy as np
from scipy.optimize import minimize

ALPHA = 0.6                 # Cobb-Douglas exponent on good X
PX, PY, INCOME = 20.0, 10.0, 1000.0


def utility(x, y, alpha=ALPHA):
    return (x ** alpha) * (y ** (1 - alpha))


def mrs(x, y, alpha=ALPHA):
    """MRS = MUx/MUy = alpha*y / ((1-alpha)*x)."""
    return alpha * y / ((1 - alpha) * x)


def analytic_optimum():
    """For Cobb-Douglas: x* = alpha*M/Px, y* = (1-alpha)*M/Py."""
    return ALPHA * INCOME / PX, (1 - ALPHA) * INCOME / PY


def numeric_optimum():
    cons = {"type": "eq", "fun": lambda v: PX * v[0] + PY * v[1] - INCOME}
    res = minimize(lambda v: -utility(v[0], v[1]), x0=[10.0, 10.0],
                   bounds=[(1e-6, None), (1e-6, None)], constraints=[cons],
                   method="SLSQP")
    return res.x


def indifference_curve(u_level, x_values, alpha=ALPHA):
    """Solve U = x^a y^(1-a) for y: y = (U / x^a)^(1/(1-a))."""
    return (u_level / x_values ** alpha) ** (1 / (1 - alpha))


def main():
    x_a, y_a = analytic_optimum()
    x_n, y_n = numeric_optimum()
    print(f"Analytic  : x*={x_a:.2f}, y*={y_a:.2f}, U={utility(x_a, y_a):.3f}")
    print(f"Numeric   : x*={x_n:.2f}, y*={y_n:.2f}, U={utility(x_n, y_n):.3f}")
    print(f"MRS at optimum = {mrs(x_a, y_a):.3f}; price ratio = {PX / PY:.3f}")
    xs = np.array([10.0, 20.0, 30.0, 40.0, 60.0])
    print("Indifference curve through the optimum:")
    for x, y in zip(xs, indifference_curve(utility(x_a, y_a), xs)):
        print(f"  x={x:5.1f}  y={y:7.2f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `scipy.optimize`

A short, self-contained example of the library used in this lesson:

```python
from scipy.optimize import minimize

budget = {"type": "eq", "fun": lambda v: 20 * v[0] + 10 * v[1] - 1000}
res = minimize(lambda v: -(v[0] ** 0.6) * (v[1] ** 0.4), [10, 10],
               constraints=[budget], bounds=[(1e-6, None)] * 2, method="SLSQP")
print(res.x)
```

## 6. Key Takeaways

- The optimal bundle is x* = 30 and y* = 40.
- At the optimum MRS = 0.6*40 / (0.4*30) = 2 = Px/Py.
- The numerical SLSQP answer should agree with the closed form to several decimals.

## 7. Practice Exercises

1. Raise Px to 40 and find the new bundle and the price effect on x.
2. Change alpha to 0.3 and explain the shift in the budget shares.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 05): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 05): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 05): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 05): Tidied wording in the worked example description.

> Revision note 1 (Day 05): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 05): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 05): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 05): Tidied wording in the worked example description.

> Revision note 5 (Day 05): Noted an extension idea for further practice.

> Revision note 6 (Day 05): Re-read the code comments for clarity.

> Revision note 7 (Day 05): Confirmed the exercises match the day's learning goals.
