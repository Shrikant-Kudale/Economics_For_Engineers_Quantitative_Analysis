"""Day 24 - Sensitivity, Scenario Analysis and Decision Trees Under Risk."""
import statistics
import numpy as np

RATE = 0.12
BASE = {"price": 120.0, "volume": 20000.0, "unit_cost": 70.0, "invest": 3_000_000.0}


def project_npv(price, volume, unit_cost, invest, years=6, rate=RATE):
    annual = (price - unit_cost) * volume
    annuity = ((1 + rate) ** years - 1) / (rate * (1 + rate) ** years)
    return -invest + annual * annuity


def one_at_a_time(change=0.20):
    base_npv = project_npv(**BASE)
    rows = []
    for key in BASE:
        low = project_npv(**{**BASE, key: BASE[key] * (1 - change)})
        high = project_npv(**{**BASE, key: BASE[key] * (1 + change)})
        rows.append((key, low - base_npv, high - base_npv))
    return base_npv, sorted(rows, key=lambda r: abs(r[2] - r[1]), reverse=True)


def main():
    base_npv, rows = one_at_a_time()
    print(f"Base-case NPV = Rs {base_npv:,.0f}")
    print("Sensitivity to +/-20% change (tornado order):")
    for key, d_low, d_high in rows:
        print(f"  {key:10s}: {d_low:>12,.0f} / {d_high:>12,.0f}")
    # Scenario analysis with probabilities
    scenarios = {"Pessimistic": (0.25, 100, 15000), "Likely": (0.50, 120, 20000),
                 "Optimistic": (0.25, 135, 24000)}
    emv = 0.0
    for name, (prob, price, vol) in scenarios.items():
        value = project_npv(price, vol, BASE["unit_cost"], BASE["invest"])
        emv += prob * value
        print(f"{name:12s} p={prob:.2f} NPV = Rs {value:>12,.0f}")
    print(f"Expected NPV = Rs {emv:,.0f}")
    # Decision tree: build now vs pilot first (pilot assumed fully informative)
    pilot_cost = 150000
    good, bad = 0.6, 0.4
    build_now = good * 4_500_000 + bad * -2_000_000
    pilot_then_build = good * (4_500_000 - pilot_cost) + bad * -pilot_cost
    print(f"\nEMV build now = Rs {build_now:,.0f}")
    print(f"EMV pilot (build only if good) = Rs {pilot_then_build:,.0f}")
    print("EMV do nothing = Rs 0")
    evpi = good * 4_500_000 - build_now
    print(f"Expected value of perfect information = Rs {evpi:,.0f}")
    # Monte Carlo simulation
    rng = np.random.default_rng(42)
    sims = [project_npv(rng.normal(120, 8), rng.normal(20000, 2500),
                        rng.normal(70, 5), BASE["invest"]) for _ in range(2000)]
    prob_loss = sum(1 for v in sims if v < 0) / len(sims)
    print(f"\nMonte Carlo mean = {statistics.mean(sims):,.0f}, "
          f"st.dev = {statistics.stdev(sims):,.0f}, P(NPV<0) = {prob_loss:.1%}")


if __name__ == "__main__":
    main()
