"""Day 07 - Cost Concepts: FC, VC, Sunk, Marginal and Average Costs."""
import math
from scipy.optimize import minimize_scalar

FIXED_COST = 20000.0      # Rs per month (lease, salaried staff)
SUNK_COST = 15000.0       # Rs already spent on tooling - ignored in decisions


def variable_cost(q):
    return 40 * q + 0.05 * q ** 2


def total_cost(q):
    return FIXED_COST + variable_cost(q)


def marginal_cost(q):
    return 40 + 0.1 * q


def average_total_cost(q):
    return total_cost(q) / q


def main():
    print("   Q       TC      AFC     AVC      ATC      MC")
    for q in (100, 200, 400, 600, 800):
        afc = FIXED_COST / q
        avc = variable_cost(q) / q
        print(f"{q:5d} {total_cost(q):9.0f} {afc:7.1f} {avc:7.1f} "
              f"{average_total_cost(q):8.1f} {marginal_cost(q):7.1f}")
    res = minimize_scalar(average_total_cost, bounds=(1, 2000), method="bounded")
    q_star = res.x
    print(f"\nMinimum ATC at Q = {q_star:.1f}, ATC = {res.fun:.2f}")
    print(f"MC at that output = {marginal_cost(q_star):.2f} (MC = ATC at minimum)")
    print(f"Analytic Q* = sqrt(FC/0.05) = {math.sqrt(FIXED_COST / 0.05):.1f}")
    # Decision rule: sunk cost must not affect the marginal decision
    extra_revenue, extra_cost = 60.0, marginal_cost(120)
    print(f"\nProduce unit 121? MR={extra_revenue}, MC={extra_cost:.1f} -> "
          f"{'yes' if extra_revenue > extra_cost else 'no'}")
    print(f"Sunk cost of Rs {SUNK_COST:,.0f} is excluded from the rule.")
    # Economies of scale via cost-output elasticity
    q = 300
    elasticity = marginal_cost(q) / average_total_cost(q)
    print(f"Cost-output elasticity at Q=300 = {elasticity:.3f}")


if __name__ == "__main__":
    main()
