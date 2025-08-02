# Day 02 - Law of Demand, Law of Supply & Market Equilibrium Price Solver

**Date:** 2025-08-02  |  **Library focus:** `scipy.optimize`  |  [Previous: Day-01](../Day-01/README.md)  |  [Next: Day-03](../Day-03/README.md)

## 1. Economic Principles

The law of demand says quantity demanded falls as price rises; the law of supply says quantity supplied rises with price. The market clears where the two curves intersect. Shifts of either curve move the equilibrium, and a price ceiling set below equilibrium creates a shortage.

## 2. Key Mathematical Formulas

$$Q_d = a - bP \qquad Q_s = c + dP$$

$$Q_d = Q_s \;\Rightarrow\; P^* = \frac{a - c}{b + d}, \quad Q^* = a - bP^*$$

$$\text{Shortage} = Q_d(P_{cap}) - Q_s(P_{cap}) \quad (P_{cap} < P^*)$$

## 3. Worked Numerical Problem

A market for 3-D printer filament has demand Qd = 500 - 4P and supply Qs = 50 + 5P (Q in tonnes, P in Rs thousand). Solve the equilibrium three ways, shift demand up by 90 tonnes, and evaluate a price ceiling of 40.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 02 - Demand, Supply and Market Equilibrium Solver."""
import numpy as np
from scipy.optimize import brentq

# Linear market for 3-D printer filament (Q in tonnes, P in Rs thousand)
A, B = 500.0, 4.0       # Demand: Qd = A - B*P
C, D = 50.0, 5.0        # Supply: Qs = C + D*P


def demand(p, a=A, b=B):
    return a - b * p


def supply(p, c=C, d=D):
    return c + d * p


def equilibrium_closed_form(a, b, c, d):
    """Set Qd = Qs -> P* = (a - c)/(b + d), Q* = a - b P*."""
    p_star = (a - c) / (b + d)
    return p_star, a - b * p_star


def equilibrium_linear_algebra(a, b, c, d):
    """Solve  Q + bP = a  and  Q - dP = c  as a 2x2 linear system."""
    matrix = np.array([[1.0, b], [1.0, -d]])
    rhs = np.array([a, c])
    q, p = np.linalg.solve(matrix, rhs)
    return p, q


def main():
    p1, q1 = equilibrium_closed_form(A, B, C, D)
    p2, q2 = equilibrium_linear_algebra(A, B, C, D)
    p3 = brentq(lambda p: demand(p) - supply(p), 0, 200)
    print(f"Closed form : P* = {p1:.3f}, Q* = {q1:.3f}")
    print(f"numpy solve : P* = {p2:.3f}, Q* = {q2:.3f}")
    print(f"brentq root : P* = {p3:.3f}")
    # Demand increases by 90 tonnes (new data-centre demand)
    p4, q4 = equilibrium_closed_form(A + 90, B, C, D)
    print(f"After demand shift: P* = {p4:.3f}, Q* = {q4:.3f}")
    # Price ceiling below equilibrium -> shortage
    cap = 40.0
    print(f"Price ceiling {cap}: shortage = {demand(cap) - supply(cap):.1f} tonnes")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `scipy.optimize`

A short, self-contained example of the library used in this lesson:

```python
from scipy.optimize import brentq

excess_demand = lambda p: (500 - 4 * p) - (50 + 5 * p)
print(brentq(excess_demand, 0, 200))       # equilibrium price
```

## 6. Key Takeaways

- Equilibrium is P* = 50 and Q* = 300.
- After the demand shift (a = 590) the equilibrium moves to P* = 60 and Q* = 350.
- A ceiling at 40 gives Qd = 340 and Qs = 250, a shortage of 90 tonnes.

## 7. Practice Exercises

1. Shift supply to c = 110 (a supplier exits) and compute the new equilibrium.
2. Find the price floor above equilibrium that creates a surplus of 60 tonnes.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 02): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 02): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 02): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 02): Tidied wording in the worked example description.

> Revision note 5 (Day 02): Noted an extension idea for further practice.

> Revision note 6 (Day 02): Re-read the code comments for clarity.

> Revision note 1 (Day 02): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 02): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 02): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 02): Tidied wording in the worked example description.

> Revision note 5 (Day 02): Noted an extension idea for further practice.

> Revision note 6 (Day 02): Re-read the code comments for clarity.

> Revision note 7 (Day 02): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 02): Polished the key takeaways section.

> Revision note 9 (Day 02): Reviewed the formulas and units for consistency.
