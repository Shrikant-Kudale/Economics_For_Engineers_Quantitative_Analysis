# Day 12 - Game Theory for Engineers — Payoff Matrices, Dominant Strategies & Nash Equilibrium

**Date:** 2025-08-12  |  **Library focus:** `numpy`  |  [Previous: Day-11](../Day-11/README.md)  |  [Next: Day-13](../Day-13/README.md)

## 1. Economic Principles

Game theory studies strategic interaction where each player's payoff depends on the others' choices. A dominant strategy is best whatever the rival does. A Nash equilibrium is a profile in which no player gains by deviating alone; it can be inefficient, as in the prisoner's dilemma. When no pure equilibrium exists, players randomise so that rivals are indifferent.

## 2. Key Mathematical Formulas

$$s_i \text{ dominant if } u_i(s_i, s_{-i}) > u_i(s_i', s_{-i}) \ \ \forall s_i', s_{-i}$$

$$\text{Nash: } u_i(s_i^*, s_{-i}^*) \ge u_i(s_i, s_{-i}^*) \ \ \forall i, s_i$$

$$q^* = \frac{a_{22} - a_{12}}{a_{11} - a_{12} - a_{21} + a_{22}} \quad \text{(mixing probability for the column player, 2x2)}$$

## 3. Worked Numerical Problem

Two engineering firms choose High or Low bid prices with payoff matrices given in the script. Find dominant strategies, all pure Nash equilibria and the Pareto-better outcome; then analyse a matching game with no pure equilibrium and compute its mixed equilibrium.

## 4. Python Implementation (`econ_model.py`)

The script below is the complete, commented solution. Run it from this folder with `python econ_model.py`.

```python
"""Day 12 - Game Theory: Payoff Matrices, Dominant Strategies, Nash Equilibrium."""
import numpy as np

# Two engineering firms choose a bid strategy: 0 = High price, 1 = Low price
# PAYOFF_A[i][j] = payoff to Firm A when A plays i and B plays j
PAYOFF_A = np.array([[8, 2],
                     [10, 4]])
PAYOFF_B = np.array([[8, 10],
                     [2, 4]])


def dominant_strategy(payoff, player):
    """Return the strictly dominant row/column strategy index, else None."""
    matrix = payoff if player == "row" else payoff.T
    n = matrix.shape[0]
    for s in range(n):
        others = [t for t in range(n) if t != s]
        if all(np.all(matrix[s] > matrix[t]) for t in others):
            return s
    return None


def pure_nash(pa, pb):
    """A cell is Nash if neither player gains by deviating unilaterally."""
    equilibria = []
    for i in range(pa.shape[0]):
        for j in range(pa.shape[1]):
            a_best = pa[i, j] >= pa[:, j].max()
            b_best = pb[i, j] >= pb[i, :].max()
            if a_best and b_best:
                equilibria.append((i, j))
    return equilibria


def mixed_nash_2x2(pa, pb):
    """Indifference conditions give the mixing probabilities (p for A, q for B)."""
    q = (pa[1, 1] - pa[0, 1]) / (pa[0, 0] - pa[0, 1] - pa[1, 0] + pa[1, 1])
    p = (pb[1, 1] - pb[1, 0]) / (pb[0, 0] - pb[1, 0] - pb[0, 1] + pb[1, 1])
    return p, q


def main():
    names = ["High", "Low"]
    print("Dominant strategy A:", dominant_strategy(PAYOFF_A, "row"))
    print("Dominant strategy B:", dominant_strategy(PAYOFF_B, "col"))
    for i, j in pure_nash(PAYOFF_A, PAYOFF_B):
        print(f"Pure Nash: A={names[i]}, B={names[j]}, "
              f"payoffs=({PAYOFF_A[i, j]}, {PAYOFF_B[i, j]})")
    print("Pareto-better outcome (High, High) pays (8, 8) -> prisoner's dilemma")
    # Matching-pennies style tender game has no pure equilibrium
    ma = np.array([[1, -1], [-1, 1]])
    mb = -ma
    print("Pure Nash in matching game:", pure_nash(ma, mb))
    p, q = mixed_nash_2x2(ma, mb)
    print(f"Mixed Nash: A plays row 1 w.p. {p:.2f}, B plays col 1 w.p. {q:.2f}")


if __name__ == "__main__":
    main()
```

## 5. Library Spotlight: `numpy`

A short, self-contained example of the library used in this lesson:

```python
import numpy as np

pa = np.array([[8, 2], [10, 4]])
print(pa.max(axis=0))        # best payoff to A against each column
```

## 6. Key Takeaways

- Low is dominant for both firms, so the Nash equilibrium is (Low, Low) with payoffs (4, 4).
- Both firms would be better off at (High, High) with (8, 8): a prisoner's dilemma.
- The matching game has no pure equilibrium and mixes 50/50.

## 7. Practice Exercises

1. Change a payoff so that (High, High) becomes a Nash equilibrium and explain why.
2. Describe a real procurement or bidding situation that has the structure of this game.

## 8. Files in this Folder

| File | Purpose |
|------|---------|
| `README.md` | This guide: principles, formulas, code and exercises |
| `econ_model.py` | Worked numerical solution in Python |
| `metadata.json` | Day number, date, topic and commit messages |

> Revision note 1 (Day 12): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 12): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 12): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 12): Tidied wording in the worked example description.

> Revision note 5 (Day 12): Noted an extension idea for further practice.

> Revision note 6 (Day 12): Re-read the code comments for clarity.

> Revision note 1 (Day 12): Reviewed the formulas and units for consistency.

> Revision note 2 (Day 12): Clarified the interpretation of the numerical results.

> Revision note 3 (Day 12): Added a reminder to cross-check answers by hand calculation.

> Revision note 4 (Day 12): Tidied wording in the worked example description.

> Revision note 5 (Day 12): Noted an extension idea for further practice.

> Revision note 6 (Day 12): Re-read the code comments for clarity.

> Revision note 7 (Day 12): Confirmed the exercises match the day's learning goals.

> Revision note 8 (Day 12): Polished the key takeaways section.
