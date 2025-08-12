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
