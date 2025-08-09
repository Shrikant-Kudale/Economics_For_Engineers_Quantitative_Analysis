"""Day 09 - Perfect Competition: Shutdown Point and Long-Run Equilibrium."""
import math

FIXED = 200.0   # Rs per day


def total_cost(q):
    return FIXED + 4 * q + 0.01 * q ** 2


def marginal_cost(q):
    return 4 + 0.02 * q


def avc(q):
    return 4 + 0.01 * q


def profit_max_output(price):
    """P = MC -> q = (P - 4)/0.02 (zero if price is below min AVC = 4)."""
    return max(0.0, (price - 4) / 0.02)


def firm_result(price):
    q = profit_max_output(price)
    revenue = price * q
    profit = revenue - total_cost(q) if q > 0 else -FIXED
    if q == 0:
        decision = "SHUT DOWN (P < min AVC)"
    elif profit >= 0:
        decision = "operate at profit"
    else:
        decision = "operate at a loss (covers variable cost)"
    return q, profit, decision


def main():
    print("  P      q*     profit   decision")
    for p in (3.0, 5.0, 6.83, 9.0, 12.0):
        q, pi, decision = firm_result(p)
        print(f"{p:5.2f} {q:7.1f} {pi:9.1f}   {decision}")
    q_ls = math.sqrt(FIXED / 0.01)
    atc_min = total_cost(q_ls) / q_ls
    print(f"\nLong-run: min ATC at q = {q_ls:.2f}, price = {atc_min:.3f}")
    print("Shutdown price = min AVC = 4.00 (SR); break-even price = min ATC")
    # Market equilibrium with 50 identical firms: supply Q = 50*(P-4)/0.02
    n_firms = 50
    demand_a, demand_b = 9000.0, 400.0    # Qd = a - b*P
    p_mkt = (demand_a + n_firms * 4 / 0.02) / (demand_b + n_firms / 0.02)
    q_mkt = demand_a - demand_b * p_mkt
    print(f"\nSR market price = {p_mkt:.3f}, market quantity = {q_mkt:.1f}")
    pi_mkt = firm_result(p_mkt)[1]
    signal = "entry" if pi_mkt > 0 else "exit"
    print(f"Firm profit = {pi_mkt:.1f} -> signals {signal}")
    n_lr = (demand_a - demand_b * atc_min) / q_ls
    print(f"Long-run number of firms = {n_lr:.1f}")


if __name__ == "__main__":
    main()
