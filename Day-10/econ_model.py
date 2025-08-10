"""Day 10 - Monopoly, Price Discrimination and the Lerner Index."""
MC = 20.0            # constant marginal cost (Rs)
FIXED = 500.0


def demand_price(q, a=200.0, b=2.0):
    return a - b * q


def monopoly_output(a, b, mc=MC):
    """MR = a - 2bQ = MC -> Q = (a - MC)/(2b)."""
    return (a - mc) / (2 * b)


def profit(q, price, mc=MC, fixed=FIXED):
    return (price - mc) * q - fixed


def lerner_index(price, mc=MC):
    return (price - mc) / price


def main():
    a, b = 200.0, 2.0
    q_m = monopoly_output(a, b)
    p_m = demand_price(q_m)
    print(f"Uniform monopoly: Q={q_m:.1f}, P={p_m:.1f}, profit={profit(q_m, p_m):.1f}")
    elasticity = -(1 / b) * p_m / q_m
    print(f"Lerner index = {lerner_index(p_m):.3f}; 1/|E| = {1 / abs(elasticity):.3f}")
    # Perfect competition benchmark and deadweight loss
    q_c = (a - MC) / b
    dwl = 0.5 * (p_m - MC) * (q_c - q_m)
    print(f"Competitive Q={q_c:.1f}, monopoly deadweight loss = {dwl:.1f}")
    # 1st degree: every unit sold at its reservation price
    pi_first = 0.5 * q_c * (a - MC) - FIXED
    print(f"1st-degree profit = {pi_first:.1f}")
    # 3rd degree: two segments with separate demands
    q1 = monopoly_output(200.0, 2.0)
    p1 = demand_price(q1, 200.0, 2.0)
    q2 = monopoly_output(120.0, 1.0)
    p2 = demand_price(q2, 120.0, 1.0)
    pi_third = profit(q1, p1) + (p2 - MC) * q2
    print(f"3rd degree: P1={p1:.1f}(Q={q1:.1f}), P2={p2:.1f}(Q={q2:.1f}), "
          f"profit={pi_third:.1f}")
    # 2nd degree: two-part tariff = fee equal to consumer surplus at P = MC
    fee = 0.5 * q_c * (a - MC)
    print(f"Two-part tariff: unit price {MC:.0f}, entry fee {fee:.1f}")


if __name__ == "__main__":
    main()
