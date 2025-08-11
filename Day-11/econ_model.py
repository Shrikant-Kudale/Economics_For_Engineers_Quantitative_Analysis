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
