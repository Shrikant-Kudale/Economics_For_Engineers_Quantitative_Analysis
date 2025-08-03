"""Day 03 - Price, Income and Cross Elasticity of Demand."""
import statistics


def point_elasticity(dq_dp, p, q):
    """E = (dQ/dP) * (P/Q)."""
    return dq_dp * p / q


def arc_elasticity(q1, q2, p1, p2):
    """Midpoint (arc) formula: %dQ / %dP using averages as bases."""
    pct_q = (q2 - q1) / ((q1 + q2) / 2)
    pct_p = (p2 - p1) / ((p1 + p2) / 2)
    return pct_q / pct_p


def classify(e):
    e = abs(e)
    if e > 1:
        return "elastic"
    if e < 1:
        return "inelastic"
    return "unit elastic"


def main():
    e_arc = arc_elasticity(1000, 800, 50, 60)
    print(f"Arc price elasticity = {e_arc:.3f} ({classify(e_arc)})")
    # Linear demand Q = 500 - 4P at P = 50 -> Q = 300
    e_pt = point_elasticity(-4, 50, 300)
    print(f"Point elasticity at P=50 = {e_pt:.3f} ({classify(e_pt)})")
    # Total revenue test for a 10% price rise
    q_new = 300 * (1 + e_pt * 0.10)
    tr_old, tr_new = 50 * 300, 55 * q_new
    print(f"Revenue: {tr_old:.0f} -> {tr_new:.0f} (rises when demand is inelastic)")
    # Income elasticity: income 40,000 -> 44,000, demand 200 -> 230
    e_inc = arc_elasticity(200, 230, 40000, 44000)
    print(f"Income elasticity = {e_inc:.3f} -> {'luxury' if e_inc > 1 else 'necessity'}")
    # Cross elasticity: price of petrol rises 20 -> 24, EV demand 100 -> 112
    e_x = arc_elasticity(100, 112, 20, 24)
    print(f"Cross elasticity = {e_x:.3f} -> {'substitute' if e_x > 0 else 'complement'}")
    # Average elasticity across observed price points
    samples = [-0.8, -1.2, -1.5, -0.6]
    print(f"Mean elasticity = {statistics.mean(samples):.3f}, "
          f"st.dev = {statistics.stdev(samples):.3f}")


if __name__ == "__main__":
    main()
