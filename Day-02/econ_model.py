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
