"""Day 18 - Payback Period, Discounted Payback and Profitability Index."""
import numpy as np

RATE = 0.10


def payback(flows, discount_rate=0.0):
    """Years until cumulative (discounted) cash flow turns non-negative.
    Linear interpolation inside the recovery year."""
    cumulative = 0.0
    for t, cf in enumerate(flows):
        pv = cf / (1 + discount_rate) ** t
        previous = cumulative
        cumulative += pv
        if t > 0 and cumulative >= 0 > previous:
            return t - 1 + (-previous) / pv
    return None


def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def profitability_index(rate, flows):
    """PI = PV of future inflows / initial investment."""
    pv_future = sum(cf / (1 + rate) ** t for t, cf in enumerate(flows) if t > 0)
    return pv_future / -flows[0]


def main():
    projects = {
        "Solar pump": [-600000, 150000, 180000, 200000, 220000, 240000],
        "Heat recovery": [-400000, 90000, 110000, 130000, 150000, 170000],
        "Automation": [-900000, 100000, 200000, 300000, 400000, 500000],
    }
    print(f"{'Project':14s} {'Payback':>8s} {'Disc.PB':>8s} {'NPV':>10s} {'PI':>6s}")
    for name, flows in projects.items():
        pb = payback(flows)
        dpb = payback(flows, RATE)
        pb_text = f"{pb:.2f}" if pb is not None else "n/a"
        dpb_text = f"{dpb:.2f}" if dpb is not None else "n/a"
        print(f"{name:14s} {pb_text:>8s} {dpb_text:>8s} "
              f"{npv(RATE, flows):10,.0f} {profitability_index(RATE, flows):6.2f}")
    # Capital rationing: rank projects by PI under a Rs 13 lakh budget
    budget = 1_300_000
    ranked = sorted(projects.items(),
                    key=lambda kv: profitability_index(RATE, kv[1]), reverse=True)
    spent, chosen = 0, []
    for name, flows in ranked:
        if spent - flows[0] <= budget:
            spent -= flows[0]
            chosen.append(name)
    print(f"\nBudget Rs {budget:,}: select {chosen} (spent Rs {spent:,})")
    cum = np.cumsum(projects["Solar pump"])
    print("Cumulative cash flow (Solar pump):", cum.tolist())
    print("Payback ignores flows after recovery and the time value of money.")


if __name__ == "__main__":
    main()
