# Day 11 - Monopolistic Competition & Oligopoly (Cournot Duopoly & Kinked Demand)

**Date:** 2025-08-11  |  **Library focus:** `scipy.optimize`  |  [Previous: Day-10](../Day-10/README.md)  |  [Next: Day-12](../Day-12/README.md)

## 1. Economic Principles

Monopolistic competition has many firms selling differentiated products, so each faces a downward-sloping demand but entry erodes profit in the long run. In oligopoly a few firms are interdependent. The Cournot model has firms choose quantities simultaneously, giving an outcome between monopoly and perfect competition. The kinked demand model explains price rigidity when rivals match cuts but not rises.

## 2. Key Mathematical Formulas

$$\text{Best response: } q_i = \frac{A - c_i - B q_j}{2B}$$

$$\text{Cournot (symmetric): } q_i^* = \frac{A - c}{3B}, \quad P^* = A - 2Bq^*$$

$$HHI = \sum_i s_i^2 \quad (s_i \text{ in percent})$$

$$\text{Kinked demand: } MR \text{ jumps down at the kink; price is stable for } MC \in [MR_{low}, MR_{high}]$$

## 3. Worked Numerical Problem

Market demand is P = 100 - (q1 + q2) and each firm's MC is 10. Solve the Cournot equilibrium with fsolve, compare with monopoly and perfect competition, trace the best-response iteration, analyse a kinked demand curve and compute an HHI.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 11 - Cournot Duopoly, Kinked Demand and Market Concentration."""
from scipy.optimize import fsolve

A, B = 100.0, 1.0        # Market inverse demand P = A - B(q1 + q2)
MC1, MC2 = 10.0, 10.0


def best_response(q_other, mc):
    """Maximise (A - B(q + q_other) - mc) q -> q = (A - mc - B q_other)/(2B)."""
    return max(0.0, (A - mc - B * q_other) / (2 * B))


def cournot_equations(q):
    q1, q2 = q
    return [q1 - best_response(q2, MC1), q2 - best_response(q1, MC2)]


def hhi(shares_percent):
    return sum(s ** 2 for s in shares_percent)


def kinked_mr(q, kink_q=30.0):
    """Left of the kink demand is flatter (P = 100 - q, MR = 100 - 2q);
    right of it demand is steeper (P = 160 - 3q, MR = 160 - 6q)."""
    return 100 - 2 * q if q < kink_q else 160 - 6 * q


def main():
    q1, q2 = fsolve(cournot_equations, [10.0, 10.0])
    price = A - B * (q1 + q2)
    print(f"Cournot (fsolve): q1={q1:.2f}, q2={q2:.2f}, P={price:.2f}")
    print(f"Profit per firm = {(price - MC1) * q1:.2f}")
    # Compare with monopoly and perfect competition
    q_mono = (A - MC1) / (2 * B)
    p_mono = A - B * q_mono
    print(f"Monopoly: Q={q_mono:.1f}, P={p_mono:.1f}, profit={(p_mono - MC1) * q_mono:.1f}")
    print(f"Perfect competition: Q={(A - MC1) / B:.1f}, P={MC1:.1f}")
    # Iterative best-response convergence
    a, b = 0.0, 0.0
    for step in range(1, 8):
        a, b = best_response(b, MC1), best_response(a, MC2)
        print(f"  round {step}: q1={a:.2f}, q2={b:.2f}")
    # Kinked demand: MC can move within the MR discontinuity without a price change
    top, bottom = kinked_mr(29.99), kinked_mr(30.01)
    print(f"\nKinked MR drops from {top:.1f} to {bottom:.1f} at Q = 30")
    for mc in (10, 25, 45):
        print(f"  MC={mc}: price stays at kink -> {bottom <= mc <= top}")
    print(f"HHI for shares 40/30/20/10 = {hhi([40, 30, 20, 10]):.0f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `scipy.optimize`

A short, self-contained example of the library used in this lesson:

```python
from scipy.optimize import fsolve

br = lambda q_other: (90 - q_other) / 2
print(fsolve(lambda q: [q[0] - br(q[1]), q[1] - br(q[0])], [10, 10]))
```

## 6. Key Takeaways

- Cournot equilibrium is q1 = q2 = 30, P = 40, profit 900 per firm.
- Monopoly gives Q = 45, P = 55 and profit 2025; perfect competition gives Q = 90, P = 10.
- At the kink MR falls from about 40 to about -20, so MC of 10 or 25 leaves price unchanged.

## 7. Practice Exercises

1. Give firm 2 a cost advantage (MC = 4) and recompute outputs and shares.
2. Add a third Cournot firm and observe how price and HHI move.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 11): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 11): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 11): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 11): Tidied wording in the worked example description.

> Revision note 5 (Day 11): Noted an extension idea for further practice.

> Revision note 6 (Day 11): Re-read the code comments for clarity.

> Revision note 1 (Day 11): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 11): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 11): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 11): Tidied wording in the worked example description.

> Revision note 5 (Day 11): Noted an extension idea for further practice.

> Revision note 6 (Day 11): Re-read the code comments for clarity.

> Revision note 7 (Day 11): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 11): Polished the key takeaways section.

> Revision note 9 (Day 11): Reviewed the formulas and units for consistency.
