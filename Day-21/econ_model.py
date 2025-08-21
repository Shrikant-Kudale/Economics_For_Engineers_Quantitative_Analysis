"""Day 21 - Equipment Replacement: Defender vs Challenger, Economic Service Life."""
import numpy as np

RATE = 0.10


def euac(first_cost, op_costs, salvages, n, rate=RATE):
    """EUAC(n) = [P + PW(op costs 1..n) - PW(salvage_n)] * (A/P, i, n)."""
    pw_cost = first_cost
    for t in range(1, n + 1):
        pw_cost += op_costs[t - 1] / (1 + rate) ** t
    pw_cost -= salvages[n - 1] / (1 + rate) ** n
    a_p = rate * (1 + rate) ** n / ((1 + rate) ** n - 1)
    return pw_cost * a_p


def economic_life(first_cost, op_costs, salvages, rate=RATE):
    values = [euac(first_cost, op_costs, salvages, n, rate)
              for n in range(1, len(op_costs) + 1)]
    best = int(np.argmin(values)) + 1
    return best, values


def main():
    # Challenger: new pump, Rs 8 lakh, O&M grows Rs 15,000 a year, 20% annual decline
    c_cost = 800000
    c_ops = [60000 + 15000 * t for t in range(8)]
    c_salv = [c_cost * 0.8 ** (t + 1) for t in range(8)]
    n_c, c_values = economic_life(c_cost, c_ops, c_salv)
    print("Challenger EUAC by service life:")
    for n, v in enumerate(c_values, start=1):
        print(f"  n={n}: Rs {v:,.0f}")
    print(f"Challenger economic life = {n_c} yrs, EUAC = Rs {c_values[n_c - 1]:,.0f}")
    # Defender: current market value Rs 3 lakh (opportunity cost), 3 more years left
    d_value_now = 300000
    d_ops = [140000, 170000, 200000]
    d_salv = [220000, 150000, 90000]
    n_d, d_values = economic_life(d_value_now, d_ops, d_salv)
    print("\nDefender EUAC by remaining life:")
    for n, v in enumerate(d_values, start=1):
        print(f"  n={n}: Rs {v:,.0f}")
    print(f"Defender best remaining life = {n_d} yr(s), EUAC = Rs {d_values[n_d - 1]:,.0f}")
    # Marginal check for keeping the defender one more year
    marginal = d_value_now * (1 + RATE) + d_ops[0] - d_salv[0]
    print(f"\nCost of keeping defender 1 more year = Rs {marginal:,.0f}")
    if d_values[n_d - 1] <= c_values[n_c - 1]:
        print("Decision: KEEP the defender")
    else:
        print("Decision: REPLACE with the challenger now")
    print("Note: sunk book value of the defender is ignored in the analysis.")


if __name__ == "__main__":
    main()
