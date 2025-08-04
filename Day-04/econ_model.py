"""Day 04 - Consumer Surplus, Producer Surplus and Deadweight Loss."""
# Inverse demand: P = A - B*Q ; inverse supply: P = C + D*Q
A, B = 100.0, 0.2
C, D = 20.0, 0.2


def equilibrium():
    q = (A - C) / (B + D)
    return q, A - B * q


def consumer_surplus(q, p):
    """Triangle between demand curve and price: 0.5*(A - p)*q."""
    return 0.5 * (A - p) * q


def producer_surplus(q, p):
    """Triangle between price and supply curve: 0.5*(p - C)*q."""
    return 0.5 * (p - C) * q


def taxed_market(t):
    """Per-unit tax t -> quantity falls to (A - C - t)/(B + D)."""
    q_t = (A - C - t) / (B + D)
    p_buyer = A - B * q_t
    p_seller = p_buyer - t
    return q_t, p_buyer, p_seller


def main():
    q0, p0 = equilibrium()
    cs0, ps0 = consumer_surplus(q0, p0), producer_surplus(q0, p0)
    print(f"Equilibrium: Q={q0:.0f}, P={p0:.0f}, CS={cs0:.0f}, PS={ps0:.0f}")
    tax = 20.0
    q_t, p_b, p_s = taxed_market(tax)
    cs1 = consumer_surplus(q_t, p_b)
    ps1 = producer_surplus(q_t, p_s)
    revenue = tax * q_t
    dwl = (cs0 + ps0) - (cs1 + ps1 + revenue)
    print(f"With tax {tax:.0f}: Q={q_t:.0f}, buyers pay {p_b:.0f}, sellers get {p_s:.0f}")
    print(f"CS={cs1:.0f}, PS={ps1:.0f}, tax revenue={revenue:.0f}")
    print(f"Deadweight loss = {dwl:.0f}")
    print(f"Check 0.5*t*dQ = {0.5 * tax * (q0 - q_t):.0f}")
    share_buyer = (p_b - p0) / tax
    print(f"Tax incidence: buyers {share_buyer:.0%}, sellers {1 - share_buyer:.0%}")


if __name__ == "__main__":
    main()
