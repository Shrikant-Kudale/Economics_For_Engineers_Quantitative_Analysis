"""Day 16 - NPV and Future Worth Comparison of Engineering Alternatives."""

MARR = 0.12


def npv(rate, flows):
    """NPV = sum CF_t / (1 + r)^t, with flows[0] at t = 0."""
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def future_worth(rate, flows):
    """FW = NPV (1 + r)^N."""
    return npv(rate, flows) * (1 + rate) ** (len(flows) - 1)


def equivalent_annual_worth(rate, flows):
    n = len(flows) - 1
    return npv(rate, flows) * rate * (1 + rate) ** n / ((1 + rate) ** n - 1)


def make_flows(invest, annual, years, salvage):
    flows = [-invest] + [annual] * years
    flows[-1] += salvage
    return flows


def repeat_flows(flows, times):
    """Repeat a project back-to-back; renewal-year flows overlap and add."""
    life = len(flows) - 1
    out = [0.0] * (life * times + 1)
    for k in range(times):
        for t, cf in enumerate(flows):
            out[k * life + t] += cf
    return out


def main():
    a = make_flows(800000, 220000, 6, 100000)
    b = make_flows(1200000, 300000, 6, 200000)
    print("Equal-life comparison at MARR = 12%")
    for name, f in (("A", a), ("B", b)):
        print(f"  {name}: NPV = {npv(MARR, f):>10,.0f}  FW = {future_worth(MARR, f):>10,.0f}"
              f"  EAW = {equivalent_annual_worth(MARR, f):>9,.0f}")
    best = "A" if npv(MARR, a) > npv(MARR, b) else "B"
    print(f"Select alternative {best} (higher NPV, both > 0)")
    # Incremental analysis B - A
    inc = [fb - fa for fa, fb in zip(a, b)]
    print(f"Incremental NPV (B - A) = {npv(MARR, inc):,.0f}")
    # Unequal lives: 3-year project C vs 6-year project A -> LCM = 6 years
    c = make_flows(450000, 190000, 3, 60000)
    c_rep = repeat_flows(c, 2)
    print(f"\nProject C repeated twice, NPV over 6 yr = {npv(MARR, c_rep):,.0f}")
    print(f"EAW of C (3-year cycle) = {equivalent_annual_worth(MARR, c):,.0f}")
    print(f"EAW of A (6-year cycle) = {equivalent_annual_worth(MARR, a):,.0f}")
    # Sensitivity of NPV(A) to MARR
    for r in (0.08, 0.12, 0.16, 0.20):
        print(f"  MARR {r:.0%}: NPV(A) = {npv(r, a):>10,.0f}")


if __name__ == "__main__":
    main()
